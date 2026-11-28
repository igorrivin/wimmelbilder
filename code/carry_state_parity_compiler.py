#!/usr/bin/env python3
"""Exact parity contraction of witnessed cubic carry-state sources.

Witnesses are transported by the final affine parametrization and checked
coefficientwise. Equation deduplication is conjunction idempotence, not
XOR cancellation. The later weighted affine messages do use XOR.
"""
from fractions import Fraction
from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, parity_terms, normalize, multiply, eliminate,
    scope, preprocess, digest, affine_row, affine_polynomial, substitute,
)
from rank_two_affine_compiler import polynomial_product
from affine_parity_compiler import Meter, coalesce

WITNESS_KEYS = ("L", "u0", "v0", "ell0", "u1", "v1", "ell1")


def verify_witness(poly, witness, meter):
    """Check q=q0+L(q0+q1) in the Boolean polynomial ring."""
    forms = {k: affine_polynomial(witness[k]) for k in WITNESS_KEYS}
    q0 = parity_terms(polynomial_product(forms["u0"], forms["v0"], meter)+forms["ell0"], meter)
    q1 = parity_terms(polynomial_product(forms["u1"], forms["v1"], meter)+forms["ell1"], meter)
    reconstructed = parity_terms(q0+polynomial_product(forms["L"], parity_terms(q0+q1, meter), meter), meter)
    if reconstructed != poly:
        raise ValueError("invalid four-piece polynomial witness")
    meter.tick("verified_cubic_witnesses")


def transport(records, cleaned, prep, meter):
    replacements = {r.bit_length()-2: affine_polynomial(r ^ (1 << (r.bit_length()-1)))
                    for r in prep["rows"]}
    chosen = {}
    for index, (record, poly) in enumerate(zip(records, cleaned)):
        reduced = substitute(poly, replacements, meter)
        meter.tick("transported_source_rows")
        if not reduced:
            continue
        if affine_row(reduced) is not None:
            raise AssertionError("unconsumed affine source after preprocessing")
        meter.tick("transport_key_bit_proxy", 1+sum(max(1, t.bit_length()) for t in reduced))
        if reduced in chosen:
            meter.tick("deduplicated_source_witnesses")
            continue
        witness = record["witness"]
        if witness is None:
            raise ValueError("missing nonlinear source witness")
        mapped = {}
        for key in WITNESS_KEYS:
            mapped[key] = affine_row(substitute(affine_polynomial(witness[key]), replacements, meter))
            assert mapped[key] is not None
        verify_witness(reduced, mapped, meter)
        chosen[reduced] = dict(source_index=index, witness=mapped)
    if set(chosen) != set(prep["polynomials"]):
        raise AssertionError("transported polynomial keys disagree with preprocessing")
    return chosen


def source_terms(poly, witness, meter, *, source="disjoint"):
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown four-piece source")
    rows = []
    for s in (0, 1):
        cut = witness["L"] ^ s
        u, v, ell = (witness[k+str(s)] for k in ("u", "v", "ell"))
        if source == "disjoint":
            rows.extend(((cut, u, ell), (cut, u ^ 1, v ^ ell)))
        else:
            rows.extend(((cut, ell), (cut, u ^ 1, v ^ 1)))
    terms = coalesce((normalize(1, r, (), meter) for r in rows), meter)
    return terms, dict(polynomial=list(poly), witness=witness, source=source,
                       normalized_pieces=[dict(rows=list(t.rows), weight=1) for t in terms])


def count(nvars, records, *, order="ascending", source="disjoint", factor_width=None, caps=None):
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending", "states_forward"):
        raise ValueError("unknown elimination order")
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown four-piece source")
    if factor_width is not None and (type(factor_width) is not int or not 0 <= factor_width <= nvars):
        raise ValueError("invalid public factor width")
    if order == "states_forward" and factor_width is None:
        raise ValueError("states_forward requires the public factor width")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, order=order, source=source, factor_width=factor_width,
                    caps=meter.caps, stage="input", coefficient_ring="F2")
    try:
        if nvars > meter.caps["max_variables"]:
            raise ResourceLimit("input_variables")
        if len(records) > meter.caps["max_equations"]:
            raise ResourceLimit("input_equations")
        cleaned = []
        for record in records:
            poly = record["polynomial"]
            for term in poly:
                meter.tick("input_monomials")
                if type(term) is not int or term < 0 or term.bit_length() > nvars or term.bit_count() > 3:
                    raise ValueError("invalid cubic monomial")
            poly = parity_terms(poly, meter)
            witness = record["witness"]
            if witness is not None:
                if set(witness) != set(WITNESS_KEYS):
                    raise ValueError("incomplete witness keys")
                for value in witness.values():
                    meter.tick("input_witness_forms")
                    if type(value) is not int or value < 0 or value.bit_length() > nvars+1:
                        raise ValueError("invalid affine witness form")
                verify_witness(poly, witness, meter)
            elif affine_row(poly) is None:
                raise ValueError("nonlinear source needs a witness")
            cleaned.append(poly)
        metadata.update(equations=len(cleaned), equation_digest=digest(cleaned),
                        stage="affine_preprocessing")
        prep = preprocess(nvars, cleaned, meter)
        if prep is None:
            return dict(metadata, status="complete", value_mod2=0,
                        preprocessing="inconsistent", trace=trace, work=meter.work)
        metadata["preprocessing"] = dict(affine_rank=len(prep["rows"]), rows=list(prep["rows"]),
            free_variables=len(prep["variables"]), nonlinear_equations=len(prep["polynomials"]),
            passes=prep["passes"], remaining_variables=prep["variables"],
            polynomial_digest=digest(prep["polynomials"]))
        metadata["stage"] = "witness_transport"
        chosen = transport(records, cleaned, prep, meter)
        metadata["stage"] = "source_affine_lists"
        metadata["source_certificates"] = []
        factors = []
        for poly in prep["polynomials"]:
            origin = chosen[poly]
            terms, certificate = source_terms(poly, origin["witness"], meter, source=source)
            certificate["source_index"] = origin["source_index"]
            metadata["source_certificates"].append(certificate)
            if not terms:
                return dict(metadata, status="complete", value_mod2=0, trace=trace, work=meter.work)
            factors.append((scope(terms, meter), terms))
        variable_order = sorted(prep["variables"], reverse=order == "descending")
        if order == "states_forward":
            variable_order = sorted(prep["variables"], key=lambda i: (i < factor_width, i))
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
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error),
                    trace=trace, work=meter.work)
