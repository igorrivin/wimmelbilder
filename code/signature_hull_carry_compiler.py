#!/usr/bin/env python3
"""Protected-factor-boundary contraction with exact low-rank signature indexing.

A singleton affine factor is solved against every current factor before
further summation. Its forced pivots leave the live domain exactly once.
This is a new variant; the previously audited compiler remains frozen.
"""
from fractions import Fraction
from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, parity_terms, normalize, multiply, eliminate,
    scope, preprocess, digest, affine_row,
)
from signature_hull_xor import Meter, coalesce
from carry_state_parity_compiler import WITNESS_KEYS, verify_witness, transport, source_terms as original_source_terms
from signature_hull_refresh import refresh, restrict_row


def source_terms(poly,witness,meter,*,source):
    terms,certificate = original_source_terms(poly,witness,meter,source=source)
    terms = coalesce(terms,meter)
    certificate["normalized_pieces"] = [dict(rows=list(t.rows),weight=1) for t in terms]
    return terms,certificate


def contract(nvars, records, *, factor_width, order="ascending", source="disjoint", caps=None):
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown elimination order")
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown four-piece source")
    if type(factor_width) is not int or not 0 <= factor_width <= nvars:
        raise ValueError("invalid public factor width")
    meter = Meter(caps)
    trace = []
    refresh_trace = []
    metadata = dict(variables=nvars, order=order, source=source, factor_width=factor_width,
                    caps=meter.caps, stage="input", coefficient_ring="F2",
                    refresh_trace=refresh_trace, variant="signature_hull_factor_boundary",hull_trace=meter.hull_trace,
                    signature_limits=meter.signature_limits)

    def zero(reason):
        return dict(metadata, status="complete", boundary=dict(zero=True, live=[], tracked_rows=[], terms=[]),
                    zero_reason=reason, trace=trace, work=meter.work)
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
            metadata["preprocessing"] = "inconsistent"
            return zero("inconsistent_preprocessing")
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
                return zero("empty_source_list")
            factors.append((scope(terms, meter), terms))
        live = set(prep["variables"])
        metadata["stage"] = "initial_factor_chart"
        tracked = tuple(restrict_row(1 << (i+1), prep["rows"], meter)
                        for i in range(factor_width))
        meter.tick("initial_chart_forms", factor_width)
        while True:
            metadata.pop("active_variable", None)
            metadata["stage"] = "global_affine_refresh"
            updated = refresh(factors, live, meter, tracked_rows=tracked, events=refresh_trace)
            if updated["zero"]:
                return zero("affine_refresh")
            factors, live, tracked = updated["factors"], updated["live"], updated["tracked_rows"]
            factor_live = {i for i in live if i < factor_width}
            factor_mask = sum(1 << i for i in factor_live)
            assert all(not (row >> 1) & ~factor_mask for row in tracked)
            assert all(tracked[i] == 1 << (i+1) for i in factor_live)
            meter.tick("protected_chart_checks", factor_width+len(live))
            private = live-factor_live
            if not private:
                if len(factors) <= 1:
                    metadata["stage"] = "boundary_output"
                    terms = factors[0][1] if factors else [normalize(1, (), (), meter)]
                    assert terms and all(t.weight == 1 and not t.poly for t in terms)
                    meter.tick("boundary_output_terms", len(terms))
                    meter.tick("boundary_output_bit_proxy", 1+sum(max(1,r.bit_length()) for r in tracked)
                               +sum(max(1,r.bit_length()) for t in terms for r in t.rows))
                    boundary = dict(zero=False, live=sorted(factor_live), tracked_rows=list(tracked),
                                    terms=[dict(rows=list(t.rows), weight=1) for t in terms])
                    return dict(metadata, status="complete", boundary=boundary,
                                trace=trace, work=meter.work)
                # Private elimination leaves a product of lists. Acquire its full XOR list.
                metadata["stage"] = "boundary_join"
                factors.sort(key=lambda item: (len(item[1]), item[0]))
                left, right = factors[:2]
                before = meter.work["term_products"]
                output = coalesce((multiply(a,b,meter) for a in left[1] for b in right[1]), meter)
                trace.append(dict(action="boundary_join", input_factors=len(factors),
                    left_terms=len(left[1]), right_terms=len(right[1]),
                    products=meter.work["term_products"]-before, retained_terms=len(output)))
                meter.tick("completed_boundary_joins")
                if not output:
                    return zero("boundary_join")
                factors = factors[2:]+[(scope(output,meter),output)]
                continue
            meter.tick("live_order_indices", len(private))
            variable = (max if order == "descending" else min)(private)
            metadata["active_variable"] = variable
            metadata["stage"] = "bucket_selection"
            bit = 1 << variable
            selected, rest = [], []
            for mask, terms in factors:
                meter.tick("factor_scope_tests")
                (selected if mask & bit else rest).append((mask, terms))
            if not selected:
                meter.coefficient_op(Fraction(1), Fraction(2), multiply=True)
                meter.tick("free_eliminations")
                trace.append(dict(variable=variable, bucket_factors=0,
                                  products=0, retained_terms=0, free=True))
                return zero("global_free_private_bit")
            selected.sort(key=lambda item: (len(item[1]), item[0]))
            before = meter.work["term_products"]
            combined = selected[0][1]
            joined_peak = len(combined)
            metadata["stage"] = "bucket_join"
            refresh_join = False
            for index, (_, incoming) in enumerate(selected[1:], start=1):
                combined = coalesce((multiply(a,b,meter) for a in combined for b in incoming), meter)
                joined_peak = max(joined_peak, len(combined))
                if not combined:
                    break
                if len(combined) == 1 and combined[0].rows:
                    factors = rest+[(scope(combined,meter),combined)]+selected[index+1:]
                    trace.append(dict(variable=variable, bucket_factors=len(selected),
                        joined_factors=index+1, products=meter.work["term_products"]-before,
                        joined_peak=joined_peak, retained_terms=1, action="refresh_before_elimination"))
                    meter.tick("singleton_join_refreshes")
                    refresh_join = True
                    break
            if refresh_join:
                continue
            if not combined:
                trace.append(dict(variable=variable, bucket_factors=len(selected),
                    products=meter.work["term_products"]-before, retained_terms=0, zero=True))
                return zero("bucket_join")
            metadata["stage"] = "private_elimination"
            output = coalesce((eliminate(t,variable,meter) for t in combined), meter)
            outscope = scope(output,meter)
            assert not outscope & bit
            live.remove(variable)
            meter.tick("private_eliminations")
            trace.append(dict(variable=variable, bucket_factors=len(selected),
                bucket_input_terms=sum(len(t) for _,t in selected),
                products=meter.work["term_products"]-before, joined_peak=joined_peak,
                retained_terms=len(output), outgoing_variables=outscope.bit_count(),
                outgoing_scope=outscope))
            if not output:
                return zero("private_elimination")
            rest.append((outscope,output))
            factors = rest
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error), trace=trace, work=meter.work)
