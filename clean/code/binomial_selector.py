"""Thin binomial boundary contractions and branch-free Lagrange binary digit selector descent.

Corresponds to:
- Lean modules: `Wimmelbilder.BinomialSelector.PublicEvenRootCover`,
  `SemiprimeThinBinomialBand`, `HalfExponentBinomialReadout`,
  `NormalizedProgressionSelector`, `SemiprimeSingularStride`, `SharedTailRecurrence`.
- Manuscript: Section 3 (Binomial Boundaries and Branch-Free Digit Descent).

Public factoring routines receive ONLY N (never p, q, or hidden zero indices).
These reference implementations use sequential polynomial products and Horner
evaluation. Both selector evaluators have O(ell) ring work; the factorial-block
routine has O(B) ring work. The manuscript's square-root bounds require fast
product trees and multipoint evaluation, which are not implemented here.
The returned `ring_ops` fields are diagnostic counters, not exact operation
counts or certificates of bit complexity.
"""
from __future__ import annotations

from math import gcd, isqrt


def public_even_root_pool(N: int) -> list[int]:
    """Construct the public O(log N) even cutoff pool guaranteed to hit [p, min(2p, q)).

    Matches `publicEvenRootPool` in `PublicEvenRootCover.lean`:
      B_j = min(2^(j+1), 2 * ((isqrt(N) + 1) // 2)) for 0 <= j <= floor(log2(N)).
    """
    if N < 4:
        raise ValueError("Requires N >= 4")
    cap = 2 * ((isqrt(N) + 1) // 2)
    seen = []
    for j in range(N.bit_length()):
        b = min(1 << (j + 1), cap)
        if not seen or seen[-1] != b:
            seen.append(b)
        if b == cap:
            break
    return seen


def thin_binomial_boundary_via_factorial_blocks(N: int, B: int) -> dict:
    """Compute Pascal boundary scalar A_N(B) = 1 - (-1)^B * C(N-1, B) mod N
    or extract a proper factor using polynomial blocks with O(B) ring work.

    Matches `SemiprimeThinBinomialBand.lean` and `BinomialFactorialReadout.lean`:
    When p <= B < min(2p, q), A_N(B) == q (mod N) and gcd(B!, N) == p.
    """
    if B <= 0:
        return {"status": "scalar", "value": 0, "ring_ops": 0}
    # Block size m = ceil(sqrt(B)) for rising product (j+1)..(j+m) mod N
    m = isqrt(B - 1) + 1
    ring_ops = 0

    # Build degree-m monic polynomial P(X) = prod_{r=1}^{m} (X + r) over Z/NZ
    poly = [1]
    for r in range(1, m + 1):
        nxt = [0] * (len(poly) + 1)
        for idx, coeff in enumerate(poly):
            nxt[idx] = (nxt[idx] + coeff * r) % N
            nxt[idx + 1] = (nxt[idx + 1] + coeff) % N
            ring_ops += 1
        poly = nxt

    def eval_poly(x: int) -> int:
        nonlocal ring_ops
        acc = 0
        for coeff in reversed(poly):
            acc = (acc * x + coeff) % N
            ring_ops += 1
        return acc

    fact = 1
    pos = 0
    while pos + m <= B:
        block_val = eval_poly(pos)
        g = gcd(block_val, N)
        if 1 < g < N:
            return {"status": "factor", "factor": g, "ring_ops": ring_ops}
        fact = (fact * block_val) % N
        ring_ops += 1
        pos += m

    for j in range(pos + 1, B + 1):
        fact = (fact * (j % N)) % N
        ring_ops += 1
        g = gcd(fact, N)
        if 1 < g < N:
            return {"status": "factor", "factor": g, "ring_ops": ring_ops}

    g = gcd(fact, N)
    if 1 < g < N:
        return {"status": "factor", "factor": g, "ring_ops": ring_ops}
    if g == N:
        return {"status": "vanished", "ring_ops": ring_ops}

    # If gcd(B!, N) == 1, then B < p, so C(N-1, B) == (-1)^B mod p and mod q -> A_N(B) = 0 mod N!
    # We still compute the exact numerator prod_{j=1}^B (N - j) = (-1)^B * B! mod N -> C_N(B) = (-1)^B.
    inv_fact = pow(fact, -1, N)
    num = fact if B % 2 == 0 else (-fact) % N
    c_val = (num * inv_fact) % N
    a_val = (1 - ((-1 if B % 2 else 1) * c_val)) % N
    return {"status": "scalar", "value": a_val, "ring_ops": ring_ops}


def selector_sum_direct(N: int, a: int, ell: int) -> dict:
    """Evaluate S_ell(a) = sum_{k=0}^{ell-1} (-2)^k C(-a, k) mod N in O(ell) ring ops
    using the division-free 3-state recurrence from Manuscript Section 3.3:
      y_{j+1} = (3j + 2a + 1)*y_j - 2j*(j + a)*y_{j-1},  y_{-1} = 0, y_0 = 1, F_0 = 1.
    """
    if ell <= 0:
        raise ValueError("Requires ell >= 1")
    y_prev, y_curr, fact = 0, 1, 1
    ops = 0
    for j in range(ell - 1):
        y_next = ((3 * j + 2 * a + 1) * y_curr - 2 * j * (j + a) * y_prev) % N
        fact = (fact * (j + 1)) % N
        y_prev, y_curr = y_curr, y_next
        ops += 4
    g = gcd(fact, N)
    if 1 < g < N:
        return {"status": "factor", "factor": g, "ring_ops": ops}
    if g != 1:
        return {"status": "nonunit_denominator", "ring_ops": ops}
    val = (y_curr * pow(fact, -1, N)) % N
    return {"status": "scalar", "value": val, "ring_ops": ops}


def _poly_mul(p: list[int], q: list[int], N: int) -> list[int]:
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] = (out[i + j] + a * b) % N
    return out


def _poly_add(p: list[int], q: list[int], N: int) -> list[int]:
    m = max(len(p), len(q))
    out = [0] * m
    for i in range(len(p)):
        out[i] = p[i]
    for i in range(len(q)):
        out[i] = (out[i] + q[i]) % N
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def _poly_eval(p: list[int], x: int, N: int) -> int:
    acc = 0
    for coeff in reversed(p):
        acc = (acc * x + coeff) % N
    return acc


def selector_sum_blocked(N: int, a: int, ell: int) -> dict:
    """Evaluate S_ell(a) mod N in O(ell) ring work via polynomial block matrices.

    Forms M_a(X + b - 1) ... M_a(X) for block size b = floor(sqrt(ell - 1)), evaluates
    the 3x3 polynomial matrix at giant steps X = 0, b, 2b, ..., and finishes any tail.
    Building the block sequentially costs O(b^2); separate Horner evaluations
    cost O(ell). Blocking alone does not give the theoretical square-root bound.
    """
    if ell <= 0:
        raise ValueError("Requires ell >= 1")
    steps = ell - 1
    if steps == 0:
        return {"status": "scalar", "value": 1 % N, "ring_ops": 0}

    b = max(1, isqrt(steps))
    # Represent 2x2 recurrence top-left block + separate 1x1 factorial polynomial:
    # Top 2x2 matrix at X + r is [[(2a + 1 + 3r) + 3X, -2(r + a)*r - 2(2r + a)X - 2X^2], [1, 0]]
    m00: list[int] = [1]
    m01: list[int] = [0]
    m10: list[int] = [0]
    m11: list[int] = [1]
    f_poly: list[int] = [1]

    for r in range(b):
        # Left-multiply M_a(X + r) * [[m00, m01], [m10, m11]]
        t_lin = [(2 * a + 1 + 3 * r) % N, 3 % N]
        t_quad = [(-2 * r * (r + a)) % N, (-2 * (2 * r + a)) % N, (-2) % N]
        new00 = _poly_add(_poly_mul(t_lin, m00, N), _poly_mul(t_quad, m10, N), N)
        new01 = _poly_add(_poly_mul(t_lin, m01, N), _poly_mul(t_quad, m11, N), N)
        m10, m11 = m00, m01
        m00, m01 = new00, new01
        f_poly = _poly_mul(f_poly, [(r + 1) % N, 1], N)

    y_curr, y_prev, fact = 1, 0, 1
    pos = 0
    ring_ops = b * b
    while pos + b <= steps:
        x = pos % N
        a00 = _poly_eval(m00, x, N)
        a01 = _poly_eval(m01, x, N)
        a10 = _poly_eval(m10, x, N)
        a11 = _poly_eval(m11, x, N)
        f_val = _poly_eval(f_poly, x, N)
        ring_ops += 5 * len(m00)

        g = gcd(f_val, N)
        if 1 < g < N:
            return {"status": "factor", "factor": g, "ring_ops": ring_ops}

        y_curr, y_prev = (a00 * y_curr + a01 * y_prev) % N, (a10 * y_curr + a11 * y_prev) % N
        fact = (fact * f_val) % N
        pos += b

    for j in range(pos, steps):
        y_next = ((3 * j + 2 * a + 1) * y_curr - 2 * j * (j + a) * y_prev) % N
        fact = (fact * (j + 1)) % N
        y_prev, y_curr = y_curr, y_next
        ring_ops += 4

    g = gcd(fact, N)
    if 1 < g < N:
        return {"status": "factor", "factor": g, "ring_ops": ring_ops}
    if g != 1:
        return {"status": "nonunit_denominator", "ring_ops": ring_ops}
    return {"status": "scalar", "value": (y_curr * pow(fact, -1, N)) % N, "ring_ops": ring_ops}


def factor_via_digit_selector(N: int, use_blocks: bool = True) -> dict:
    """Factor semiprime N via branch-free Lagrange binary digit selector descent.

    For each public cutoff B in `public_even_root_pool(N)`, initializes
    (a, L) = (2^(-1) mod N, B // 2) and descends at most log2(N) + 1 steps with
    ONE continuing child per step (`NormalizedProgressionSelector.lean`):
      - Test tail factor if L is odd;
      - Acquire delta = S_{2m}(a) mod N;
      - Test gcd(delta - 1, N) and gcd(delta + 1, N);
      - If delta is globally +1 or -1 mod N, set bit b = 0 or 1 and descend to
        ((a + b) * 2^(-1) mod N, m) without branching!
    """
    if N < 4:
        raise ValueError("Requires composite N >= 4")
    if N % 2 == 0:
        return {"factor": 2, "cofactor": N // 2, "method": "even"}
    s = isqrt(N)
    if s * s == N:
        return {"factor": s, "cofactor": s, "method": "square"}

    inv2 = (N + 1) // 2
    evaluator = selector_sum_blocked if use_blocks else selector_sum_direct
    total_ring_ops = 0
    chains_tried = 0

    for B in public_even_root_pool(N):
        chains_tried += 1
        a = inv2
        L = B // 2
        while L >= 1:
            if L == 1:
                g = gcd(a % N, N)
                if 1 < g < N:
                    return {
                        "factor": min(g, N // g),
                        "cofactor": max(g, N // g),
                        "method": "leaf_gcd",
                        "chains_tried": chains_tried,
                        "ring_ops": total_ring_ops,
                    }
                break

            if L % 2 == 1:
                g = gcd((a + L - 1) % N, N)
                if 1 < g < N:
                    return {
                        "factor": min(g, N // g),
                        "cofactor": max(g, N // g),
                        "method": "odd_tail_gcd",
                        "chains_tried": chains_tried,
                        "ring_ops": total_ring_ops,
                    }

            m = L // 2
            ell = 2 * m
            res = evaluator(N, a, ell)
            total_ring_ops += res["ring_ops"]
            if res["status"] == "factor":
                g = res["factor"]
                return {
                    "factor": min(g, N // g),
                    "cofactor": max(g, N // g),
                    "method": "factorial_gcd_during_selector",
                    "chains_tried": chains_tried,
                    "ring_ops": total_ring_ops,
                }
            if res["status"] != "scalar":
                break  # Off-promise root (B >= p*2 or B >= q): terminate only this chain

            delta = res["value"]
            for shift in (-1, 1):
                g = gcd((delta + shift) % N, N)
                if 1 < g < N:
                    return {
                        "factor": min(g, N // g),
                        "cofactor": max(g, N // g),
                        "method": "selector_sign_gcd",
                        "chains_tried": chains_tried,
                        "ring_ops": total_ring_ops,
                    }

            # Global sign case: delta is literally +1 or -1 mod N!
            if delta == 1:
                bit = 0
            elif delta == N - 1:
                bit = 1
            else:
                break  # Off-promise chain (B < p has no zero in progression)

            a = ((a + bit) * inv2) % N
            L = m

    return {"factor": None, "chains_tried": chains_tried, "ring_ops": total_ring_ops}


def run_checks() -> dict:
    """Verify thin binomial jet, singular stride, direct vs blocked selector, and descent."""
    # 1. Verify SemiprimeThinBinomialBand.lean: C(pq, k) mod pq == q * [k == p] on 0 < k < min(2p, q)
    from math import comb
    band_checks = 0
    for p, q in ((5, 11), (7, 19), (11, 23), (13, 29)):
        N = p * q
        for k in range(1, min(2 * p, q)):
            val = comb(N, k) % N
            expected = q if k == p else 0
            assert val == expected, f"Thin band failed for N={N}, k={k}: {val} != {expected}"
            band_checks += 1
        # Also verify SemiprimeSingularStride.lean: (-1)^B * C(N*t - 1, B) == 1 - t*q (mod N)
        B = p
        for t in range(1, 6):
            lhs = ((-1 if B % 2 else 1) * comb(N * t - 1, B)) % N
            rhs = (1 - t * q) % N
            assert lhs == rhs
            band_checks += 1

    # 2. Verify selector_sum_direct == selector_sum_blocked and S_ell(a) == (-1)^i_* (mod p)
    selector_checks = 0
    for p, q in ((11, 23), (17, 31), (43, 67)):
        N = p * q
        pool = public_even_root_pool(N)
        assert any(p <= B < min(2 * p, q) for B in pool)
        for a in (1, 7, (N + 1) // 2):
            for ell in (2, 6, 10):
                d1 = selector_sum_direct(N, a, ell)
                d2 = selector_sum_blocked(N, a, ell)
                assert d1["status"] == d2["status"] == "scalar"
                assert d1["value"] == d2["value"]
                selector_checks += 1
        # Check exact parity readout at separating root
        B_good = next(B for B in pool if p <= B < min(2 * p, q))
        a = (N + 1) // 2
        ell = 2 * ((B_good // 2) // 2)
        i_star = (-a) % p
        if i_star < ell:
            val = selector_sum_blocked(N, a, ell)["value"]
            assert val % p == ((-1) ** i_star) % p
            selector_checks += 1

    # 3. End-to-end public factoring via both thin-band factorial blocks and digit-selector descent
    semiprimes = [
        (3, 5), (5, 7), (7, 11), (13, 17), (41, 43),
        (101, 199), (257, 521), (1009, 2003), (4001, 4003),
    ]
    factored_count = 0
    for p, q in semiprimes:
        N = p * q
        res_sel = factor_via_digit_selector(N, use_blocks=True)
        assert (res_sel["factor"], res_sel["cofactor"]) == (p, q), f"Selector failed on {N}: {res_sel}"
        res_dir = factor_via_digit_selector(N, use_blocks=False)
        assert (res_dir["factor"], res_dir["cofactor"]) == (p, q)

        # Also check thin binomial boundary scan over public_even_root_pool(N)
        found_b = False
        for B in public_even_root_pool(N):
            out = thin_binomial_boundary_via_factorial_blocks(N, B)
            if out["status"] == "factor" and 1 < out["factor"] < N:
                found_b = True
                break
            if out["status"] == "scalar":
                g = gcd(out["value"], N)
                if 1 < g < N:
                    found_b = True
                    break
        assert found_b, f"Public boundary pool failed on {N}"
        factored_count += 1

    return {
        "thin_band_and_stride_checks": band_checks,
        "selector_identity_checks": selector_checks,
        "semiprimes_factored": factored_count,
    }


if __name__ == "__main__":
    print(run_checks())
