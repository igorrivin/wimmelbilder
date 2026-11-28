#!/usr/bin/env python3
"""Positive affine-piece variant of the frozen quadratic-phase compiler.

The exact bucket schedule and caps are inherited without modifying the
published phase implementation. Source conversion is newly charged and
certified by an explicit polynomial identity. Projected multiplicities
are added, never replaced by an unweighted union.
"""
from fractions import Fraction
from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, Meter, Term, parity_terms, normalize,
    multiply, eliminate, merge, scope, affine_row, affine_polynomial,
    preprocess, digest,
)


class UnsupportedRank(Exception):
    pass


def polynomial_product(left, right, meter):
    products = []
    for a in left:
        for b in right:
            meter.tick("source_polynomial_products")
            products.append(a | b)
    return parity_terms(products, meter)


def decompose(poly, meter, *, cut=0):
    if type(cut) is not int or cut not in (0, 1, 2):
        raise ValueError("cut must be 0, 1 or 2")
    if any(type(m) is not int or m < 0 or m.bit_count() > 2 for m in poly):
        raise ValueError("invalid quadratic polynomial")
    poly = parity_terms(poly, meter)
    row = affine_row(poly)
    if row is not None:
        return dict(kind="affine", polynomial=list(poly), row=row, cut=cut)
    pivot = next(m for m in poly if m.bit_count() == 2)
    i = pivot & -pivot
    j = pivot ^ i
    a, b, remainder = [], [], []
    for monomial in poly:
        meter.tick("source_decomposition_terms")
        if monomial == pivot:
            continue
        if monomial & i:
            a.append(monomial ^ i)
        elif monomial & j:
            b.append(monomial ^ j)
        else:
            remainder.append(monomial)
    u = parity_terms([i] + b, meter)
    v = parity_terms([j] + a, meter)
    ell = parity_terms(remainder + list(polynomial_product(a, b, meter)), meter)
    if affine_row(ell) is None:
        raise UnsupportedRank("nonaffine_rank_two_remainder")
    base_u, base_v, base_ell = u, v, ell
    if cut == 1:
        u, v = v, u
    elif cut == 2:
        u, v, ell = parity_terms(u + v, meter), u, parity_terms(ell + u, meter)
    reconstructed = parity_terms(polynomial_product(u, v, meter) + ell, meter)
    if reconstructed != poly:
        raise AssertionError("source decomposition identity failed")
    meter.tick("source_identity_certificates")
    return dict(kind="rank_two", polynomial=list(poly), pivot_pair=pivot, cut=cut,
                base_u=affine_row(base_u), base_v=affine_row(base_v),
                base_ell=affine_row(base_ell),
                u=affine_row(u), v=affine_row(v), ell=affine_row(ell))


def source_terms(poly, meter, *, cut=0):
    certificate = decompose(poly, meter, cut=cut)
    if certificate["kind"] == "affine":
        terms = merge([normalize(1, (certificate["row"],), (), meter)], meter)
    else:
        u, v, ell = (certificate[k] for k in ("u", "v", "ell"))
        branches = ((u, ell), (u ^ 1, v ^ ell))
        terms = merge((normalize(1, rows, (), meter) for rows in branches), meter)
    assert all(not t.poly and t.weight > 0 and t.weight.denominator == 1 for t in terms)
    certificate["normalized_pieces"] = [
        dict(rows=list(t.rows), weight=t.weight.numerator) for t in terms]
    return terms, certificate


def count(nvars, equations, *, order="ascending", cut=0, caps=None):
    """Count with verified positive affine source pieces, or return no count."""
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
                combined = merge((multiply(a, b, meter) for a in combined for b in incoming), meter)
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
            output = merge((eliminate(t, variable, meter) for t in combined), meter)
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
