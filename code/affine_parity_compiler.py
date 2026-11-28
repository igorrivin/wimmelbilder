#!/usr/bin/env python3
"""Exact F2 counting with cancellative affine indicators.

All retained coefficients are one. This computes parity only, not an
integer count. Pins and all other factors involving a private variable
must be present before that variable is summed.
"""
from fractions import Fraction
from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, Meter as IntegerMeter, Term,
    parity_terms, normalize, multiply, eliminate, scope, preprocess, digest,
)
from rank_two_affine_compiler import UnsupportedRank, decompose
from parallel_coset_compiler import direction, parallel_parent


class Meter(IntegerMeter):
    def coefficient(self, value):
        value = Fraction(value)
        if value.denominator != 1:
            raise ValueError("parity coefficients must be integral")
        # Charge/check the small raw arithmetic result before reducing it.
        super().coefficient(value)
        return Fraction(value.numerator % 2)


def coalesce(terms, meter):
    """Pointwise XOR, with equal parallel supports replaced by their union."""
    table, groups = {}, {}
    for term in terms:
        if term is None:
            continue
        if term.poly or term.weight != 1:
            raise ValueError("phase-free unit-weight parity terms required")
        meter.coefficient(term.weight)
        meter.tick("parity_input_terms")
        while True:
            key = direction(term, meter)
            meter.tick("parity_support_lookups")
            old = table.get(term.rows)
            if old is not None:
                del table[old.rows]
                assert groups.pop(key) == old.rows
                meter.tick("identical_coset_cancellations")
                break
            meter.tick("parity_group_lookups")
            rows = groups.get(key)
            if rows is not None:
                other = table.pop(rows)
                del groups[key]
                meter.tick("parity_index_removals")
                term = parallel_parent(term, other, meter)
                continue
            meter.list_size(len(table) + 1)
            table[term.rows] = term
            groups[key] = term.rows
            meter.tick("parity_index_insertions")
            break
    meter.tick("parity_sort_comparison_proxy", len(table) * max(1, len(table).bit_length()))
    return tuple(table[rows] for rows in sorted(table))


def source_terms(poly, meter, *, cut=0, source="disjoint"):
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown parity source")
    certificate = decompose(poly, meter, cut=cut)
    certificate["source"] = source
    if certificate["kind"] == "affine":
        rows = [(certificate["row"],)]
    else:
        u, v, ell = (certificate[k] for k in ("u", "v", "ell"))
        rows = [(u, ell), (u ^ 1, v ^ ell)] if source == "disjoint" else [(ell,), (u ^ 1, v ^ 1)]
    terms = coalesce((normalize(1, r, (), meter) for r in rows), meter)
    certificate["normalized_pieces"] = [dict(rows=list(t.rows), weight=1) for t in terms]
    return terms, certificate


def count(nvars, equations, *, order="ascending", cut=0, source="disjoint", caps=None):
    """Return exact value_mod2, or an explicit inconclusive resource status."""
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown elimination order")
    if type(cut) is not int or cut not in (0, 1, 2):
        raise ValueError("cut must be 0, 1 or 2")
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown parity source")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, order=order, caps=meter.caps, stage="input", cut=cut, source=source, coefficient_ring="F2")
    try:
        if nvars > meter.caps["max_variables"]:
            raise ResourceLimit("input_variables")
        if len(equations) > meter.caps["max_equations"]:
            raise ResourceLimit("input_equations")
        cleaned = []
        for equation in equations:
            for term in equation:
                meter.tick("input_monomials")
                if type(term) is not int or term < 0 or term.bit_length() > nvars or term.bit_count() > 2:
                    raise ValueError("invalid quadratic monomial")
            cleaned.append(parity_terms(equation, meter))
        metadata["equation_digest"] = digest(cleaned)
        metadata["equations"] = len(cleaned)
        metadata["stage"] = "affine_preprocessing"
        prep = preprocess(nvars, cleaned, meter)
        if prep is None:
            return dict(metadata, status="complete", value_mod2=0,
                        preprocessing="inconsistent", trace=trace, work=meter.work)
        metadata["preprocessing"] = dict(affine_rank=len(prep["rows"]),
            free_variables=len(prep["variables"]), quadratic_equations=len(prep["polynomials"]),
            passes=prep["passes"], remaining_variables=prep["variables"],
            quadratic_digest=digest(prep["polynomials"]))
        metadata["stage"] = "source_affine_lists"
        metadata["source_certificates"] = []
        factors = []
        for poly in prep["polynomials"]:
            terms, certificate = source_terms(poly, meter, cut=cut, source=source)
            metadata["source_certificates"].append(certificate)
            if not terms:
                return dict(metadata, status="complete", value_mod2=0,
                            trace=trace, work=meter.work)
            factors.append((scope(terms, meter), terms))
        variable_order = sorted(prep["variables"], reverse=order == "descending")
        scalar = Fraction(1)
        for variable in variable_order:
            metadata["active_variable"] = variable
            metadata["stage"] = "bucket_selection"
            bit = 1 << variable
            selected, rest = [], []
            for mask, terms in factors:
                meter.tick("factor_scope_tests")
                (selected if mask & bit else rest).append((mask, terms))
            if not selected:
                scalar = meter.coefficient_op(scalar, Fraction(2), multiply=True)
                meter.tick("free_eliminations")
                trace.append(dict(variable=variable, bucket_factors=0,
                                  products=0, retained_terms=0, free=True))
                return dict(metadata, status="complete", value_mod2=0,
                            zero_reason="global_free_bit", trace=trace, work=meter.work)
            selected.sort(key=lambda item: (len(item[1]), item[0]))
            before = meter.work["term_products"]
            combined = selected[0][1]
            joined_peak = len(combined)
            metadata["stage"] = "bucket_join"
            for _, incoming in selected[1:]:
                combined = coalesce((multiply(a, b, meter) for a in combined for b in incoming), meter)
                joined_peak = max(joined_peak, len(combined))
                if not combined:
                    break
            if not combined:
                trace.append(dict(variable=variable, bucket_factors=len(selected),
                                  products=meter.work["term_products"]-before,
                                  retained_terms=0, zero=True))
                return dict(metadata, status="complete", value_mod2=0,
                            trace=trace, work=meter.work)
            metadata["stage"] = "private_elimination"
            output = coalesce((eliminate(t, variable, meter) for t in combined), meter)
            outscope = scope(output, meter)
            assert not outscope & bit
            trace.append(dict(variable=variable, bucket_factors=len(selected),
                bucket_input_terms=sum(len(t) for _, t in selected),
                products=meter.work["term_products"]-before, joined_peak=joined_peak,
                retained_terms=len(output), outgoing_variables=outscope.bit_count(),
                outgoing_scope=outscope))
            if not output:
                return dict(metadata, status="complete", value_mod2=0,
                            trace=trace, work=meter.work)
            rest.append((outscope, output))
            factors = rest
        metadata.pop("active_variable", None)
        metadata["stage"] = "scalar_readout"
        for mask, terms in factors:
            assert mask == 0
            value = Fraction(0)
            for term in terms:
                assert not term.rows and not term.poly
                value = meter.coefficient_op(value, term.weight)
            scalar = meter.coefficient_op(scalar, value, multiply=True)
        assert scalar.denominator == 1 and scalar >= 0
        return dict(metadata, status="complete", value_mod2=int(scalar) % 2, trace=trace, work=meter.work)
    except UnsupportedRank as error:
        return dict(metadata, status="unsupported_source", reason=str(error),
                    trace=trace, work=meter.work)
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error),
                    trace=trace, work=meter.work)
