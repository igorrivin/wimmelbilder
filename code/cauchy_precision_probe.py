"""Bounded exact checks of information loss in the specified Cauchy jets.

This is a diagnostic polynomial calculation, not a factoring algorithm.
Only packet lengths 2, 4 and 8 are used. No source paper code is imported.
"""

from fractions import Fraction
from math import prod
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


def affine(p, t, alpha):
    """Coefficients of p(t + alpha*Z), by rational Horner evaluation."""
    out = [Fraction(0)]
    for c in reversed(p):
        out = mul(out, [Fraction(t), Fraction(alpha)])
        out[0] += c
    return trim(out)


def valuation_integer(z):
    if z == 0:
        return None
    z = abs(z)
    return (z & -z).bit_length() - 1


def valuation(q):
    q = Fraction(q)
    if q == 0:
        return None
    return valuation_integer(q.numerator) - valuation_integer(q.denominator)


def minimum_valuation(p):
    values = [valuation(x) for x in p if x]
    return min(values) if values else None


def packet(L):
    if type(L) is not int or L not in (2, 4, 8):
        raise ValueError("This diagnostic accepts only L=2,4,8.")
    a = L.bit_length() - 1
    grid = list(range(-L, L))
    denominator = prod(-q for q in grid if q)
    kernels = {}
    for difference in range(1 - L, L):
        p = [Fraction(1)]
        for q in grid:
            if q != difference:
                p = mul(p, [Fraction(-q), Fraction(1)])
        kernels[difference] = [x / denominator for x in p]
    assert kernels[0][0] == 1
    assert all(kernels[d][0] == 0 for d in kernels if d)
    assert valuation_integer(denominator) == 2 * L - a - 2
    return a, grid, denominator, kernels


def pinned_polynomial(L, j, kernels):
    """A(Y)=[Y=e_j], B(X)=[X=e_j], on all L real ports."""
    p = list(kernels[0])
    for x in range(L):
        if x == j:
            continue
        factor = [-c for c in kernels[j - x]]
        factor[0] += 1
        p = mul(p, factor)
    assert p[0] == 1
    assert len(p) - 1 <= L * (2 * L - 1) <= 120
    return p


def run():
    cases = []
    counters = {
        "packet_lengths": 3,
        "kernel_polynomials": 0,
        "kernel_local_expansions": 0,
        "pinned_polynomials": 0,
        "retained_pinned_jets": 0,
        "sharp_endpoint_witnesses": 0,
        "rational_coefficients_inspected": 0,
    }
    for L in (2, 4, 8):
        a, grid, denominator, kernels = packet(L)
        alpha = 2 * L
        counters["kernel_polynomials"] += len(kernels)
        local = {}
        for t in grid:
            if not t:
                continue
            for difference, p in kernels.items():
                q = affine(p, t, alpha)
                v = minimum_valuation(q)
                assert v is not None and v >= 0
                local[t, difference] = q
                counters["kernel_local_expansions"] += 1
                counters["rational_coefficients_inspected"] += len(q)
        records = []
        for j in range(L):
            p = pinned_polynomial(L, j, kernels)
            counters["pinned_polynomials"] += 1
            expansions = {}
            for t in grid:
                if t:
                    expansions[t] = affine(p, t, alpha)
            for u in range(1, a + 1):
                for t in grid:
                    if not t:
                        continue
                    i = valuation_integer(t)
                    if i >= u:
                        continue
                    floor = a + 1 - i
                    diagonal = local[t, 0]
                    jet = expansions[t]
                    dv = minimum_valuation(diagonal)
                    fv = minimum_valuation(jet)
                    linear_v = valuation(diagonal[1])
                    assert dv == linear_v == floor
                    assert fv is not None and fv >= floor >= 2
                    assert all(x == 0 or valuation(x) >= floor for x in jet)
                    assert floor >= a - u + 2
                    counters["retained_pinned_jets"] += 1
                    counters["rational_coefficients_inspected"] += len(jet)
                    sharp = j == 0 and t == 2 ** (u - 1)
                    if sharp:
                        assert fv == valuation(jet[1]) == a - u + 2
                        counters["sharp_endpoint_witnesses"] += 1
                    records.append({
                        "column": j, "u": u, "node": t, "node_valuation": i,
                        "coefficient_valuation_lower_bound": floor,
                        "diagonal_minimum_valuation": dv,
                        "pinned_jet_minimum_valuation": fv,
                        "pinned_jet_degree": len(jet) - 1,
                        "sharp_endpoint_witness": sharp,
                        "all_coefficients_zero_mod_four": True,
                    })
        # The two retained nonzero nodes for L=2 have explicit formulas.
        if L == 2:
            assert local[1, 0] == [0, -12, -40, -32]
            assert local[-1, 0] == [0, 4, 8, -32]
        cases.append({
            "packet_length": L, "a": a, "alpha": alpha,
            "grid": grid, "C_prime_at_zero": denominator,
            "pinned_value_at_zero": 1,
            "comparison_zero_network_value_at_zero": 0,
            "records": records,
        })
    return {
        "scope": "Exact rational polynomial diagnostic; no factor inputs or factoring claims.",
        "predeclared_lengths": [2, 4, 8],
        "all_pinned_columns_checked": True,
        "maximum_polynomial_degree": 120,
        "comparison_zero_network": "Pin X=0 and Y=e_j; its deformation is identically zero.",
        "cases": cases,
        "counts": counters,
    }


if __name__ == "__main__":
    result = run()
    destination = Path(__file__).with_name("results") / "cauchy-precision-probe-checks.json"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], sort_keys=True))
