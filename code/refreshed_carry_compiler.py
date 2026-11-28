#!/usr/bin/env python3
"""Witnessed carry-state parity contraction with global affine refresh.

A singleton affine factor is solved against every current factor before
further summation. Its forced pivots leave the live domain exactly once.
This is a new variant; the previously audited compiler remains frozen.
"""
from fractions import Fraction
from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, parity_terms, normalize, multiply, eliminate,
    scope, preprocess, digest, affine_row,
)
from affine_parity_compiler import Meter, coalesce
from carry_state_parity_compiler import WITNESS_KEYS, verify_witness, transport, source_terms
from global_affine_refresh import refresh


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
    refresh_trace = []
    metadata = dict(variables=nvars, order=order, source=source, factor_width=factor_width,
                    caps=meter.caps, stage="input", coefficient_ring="F2",
                    refresh_trace=refresh_trace, variant="global_affine_refresh")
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
        live = set(prep["variables"])
        while True:
            metadata.pop("active_variable", None)
            metadata["stage"] = "global_affine_refresh"
            updated = refresh(factors, live, meter, events=refresh_trace)
            if updated["zero"]:
                return dict(metadata, status="complete", value_mod2=0,
                    zero_reason="affine_refresh", trace=trace, work=meter.work)
            factors, live = updated["factors"], updated["live"]
            if not live:
                # Every consistent constant factor was consumed by refresh.
                assert not factors
                metadata["stage"] = "scalar_readout"
                return dict(metadata, status="complete", value_mod2=1,
                            trace=trace, work=meter.work)
            meter.tick("live_order_indices", len(live))
            if order == "states_forward":
                variable = min(live, key=lambda i: (i < factor_width, i))
            else:
                variable = (max if order == "descending" else min)(live)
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
                return dict(metadata, status="complete", value_mod2=0,
                    zero_reason="global_free_bit", trace=trace, work=meter.work)
            selected.sort(key=lambda item: (len(item[1]), item[0]))
            before = meter.work["term_products"]
            combined = selected[0][1]
            joined_peak = len(combined)
            metadata["stage"] = "bucket_join"
            refresh_join = False
            for index, (_, incoming) in enumerate(selected[1:], start=1):
                combined = coalesce((multiply(a, b, meter) for a in combined for b in incoming), meter)
                joined_peak = max(joined_peak, len(combined))
                if not combined:
                    break
                if len(combined) == 1 and combined[0].rows:
                    # Install the exact partial join and keep every unjoined factor.
                    # Its affine support can constrain coordinates outside this bucket.
                    factors = rest + [(scope(combined, meter), combined)] + selected[index+1:]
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
                return dict(metadata, status="complete", value_mod2=0, trace=trace, work=meter.work)
            metadata["stage"] = "private_elimination"
            output = coalesce((eliminate(t, variable, meter) for t in combined), meter)
            outscope = scope(output, meter)
            assert not outscope & bit
            live.remove(variable)
            meter.tick("private_eliminations")
            trace.append(dict(variable=variable, bucket_factors=len(selected),
                bucket_input_terms=sum(len(t) for _, t in selected),
                products=meter.work["term_products"]-before, joined_peak=joined_peak,
                retained_terms=len(output), outgoing_variables=outscope.bit_count(),
                outgoing_scope=outscope))
            if not output:
                return dict(metadata, status="complete", value_mod2=0, trace=trace, work=meter.work)
            rest.append((outscope, output))
            factors = rest
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error),
                    trace=trace, work=meter.work)
