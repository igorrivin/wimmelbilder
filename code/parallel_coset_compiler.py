#!/usr/bin/env python3
"""Exact positive affine counting with streaming parallel-coset coalescence.

Canonical, phase-free terms have positive integral weights. An incoming
term first absorbs an identical support, then an equal-weight parallel
support, repeating until neither exists. The new-key cap is checked only
after these exact reductions. Products are still charged before merging.
This deterministic policy need not find a minimum-size representation.
"""
from fractions import Fraction

from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, Meter, Term, parity_terms, normalize,
    multiply, eliminate, scope, preprocess, digest,
)
from rank_two_affine_compiler import UnsupportedRank, source_terms


def direction(term, meter):
    meter.tick("coset_direction_rows", len(term.rows))
    meter.tick("coset_key_bit_proxy",
               1 + sum(max(1, r.bit_length()) for r in term.rows)
               + term.weight.numerator.bit_length())
    return tuple(r >> 1 for r in term.rows), term.weight


def parallel_parent(left, right, meter):
    """Union of two distinct parallel canonical supports of equal weight."""
    if (left.poly or right.poly or left.weight != right.weight
            or left.weight <= 0 or left.weight.denominator != 1):
        raise ValueError("equal positive integral phase-free weights required")
    if direction(left, meter) != direction(right, meter) or left.rows == right.rows:
        raise ValueError("distinct parallel canonical supports required")
    delta = []
    for a, b in zip(left.rows, right.rows):
        meter.tick("coset_rhs_comparisons")
        delta.append((a ^ b) & 1)
    k = delta.index(1)
    rows = []
    for i, row in enumerate(left.rows):
        meter.tick("coset_parent_rows")
        if i != k:
            rows.append(meter.xor(row, left.rows[k]) if delta[i] else row)
    result = normalize(left.weight, rows, (), meter)
    assert result is not None and len(result.rows) + 1 == len(left.rows)
    meter.tick("parallel_coset_merges")
    return result


def coalesce(terms, meter):
    """Preserve the pointwise weighted sum; input supports must be canonical."""
    table, groups = {}, {}

    def remove(term, key):
        meter.tick("coset_index_removals")
        del table[term.rows]
        assert groups.pop(key) == term.rows

    for term in terms:
        if term is None:
            continue
        if term.poly or term.weight <= 0 or term.weight.denominator != 1:
            raise ValueError("positive integral phase-free terms required")
        meter.tick("coset_input_terms")
        meter.coefficient(term.weight)
        while True:
            key = direction(term, meter)
            meter.tick("coset_support_lookups")
            old = table.get(term.rows)
            if old is not None:
                remove(old, direction(old, meter))
                term = Term(meter.coefficient_op(old.weight, term.weight), term.rows, ())
                meter.tick("identical_coset_merges")
                continue
            meter.tick("coset_group_lookups")
            other_rows = groups.get(key)
            if other_rows is not None:
                other = table[other_rows]
                remove(other, key)
                term = parallel_parent(term, other, meter)
                continue
            meter.list_size(len(table) + 1)
            table[term.rows] = term
            groups[key] = term.rows
            meter.tick("coset_index_insertions")
            break
    # Sorting is an indexing-work proxy, not a Python wall-time or exact bit cost.
    meter.tick("coset_sort_comparison_proxy", len(table) * max(1, len(table).bit_length()))
    return tuple(table[rows] for rows in sorted(table))


def count(nvars, equations, *, order="ascending", cut=0, caps=None):
    """Count with exact streaming parallel-coset merges, or return no count."""
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown elimination order")
    if type(cut) is not int or cut not in (0, 1, 2):
        raise ValueError("cut must be 0, 1 or 2")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, order=order, caps=meter.caps, stage="input", cut=cut)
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
            return dict(metadata, status="complete", count=0, value_mod2=0,
                        preprocessing="inconsistent", trace=trace, work=meter.work)
        metadata["preprocessing"] = dict(affine_rank=len(prep["rows"]),
            free_variables=len(prep["variables"]), quadratic_equations=len(prep["polynomials"]),
            passes=prep["passes"], remaining_variables=prep["variables"],
            quadratic_digest=digest(prep["polynomials"]))
        metadata["stage"] = "source_affine_lists"
        metadata["source_certificates"] = []
        factors = []
        for poly in prep["polynomials"]:
            terms, certificate = source_terms(poly, meter, cut=cut)
            metadata["source_certificates"].append(certificate)
            terms = coalesce(terms, meter)
            if not terms:
                return dict(metadata, status="complete", count=0, value_mod2=0,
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
                continue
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
                return dict(metadata, status="complete", count=0, value_mod2=0,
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
                return dict(metadata, status="complete", count=0, value_mod2=0,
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
        return dict(metadata, status="complete", count=int(scalar),
                    value_mod2=int(scalar) % 2, trace=trace, work=meter.work)
    except UnsupportedRank as error:
        return dict(metadata, status="unsupported_source", reason=str(error),
                    trace=trace, work=meter.work)
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error),
                    trace=trace, work=meter.work)
