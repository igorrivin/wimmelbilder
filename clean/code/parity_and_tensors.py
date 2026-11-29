"""Parity-only 2-pin factor isolation, square-zero marked moments, and layered permanents.

Corresponds to:
- Lean modules: `Wimmelbilder.BooleanCarries.TwoPointIsolation`,
  `SquareZeroContraction`, `SquareZeroMarkedMoment`, `UniqueTensorImportance`.
- Manuscript: Section 5 (Boolean Circuits, Tensor Moments, and Positive Layered Contractions).
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import isqrt
from typing import Callable


def recover_factor_from_parity(N: int, parity_oracle: Callable[[dict[int, int]], int]) -> dict:
    """Recover a proper divisor of distinct odd semiprime N = p*q using at most 2*n - 1
    parity queries, each pinning at most TWO bits of the first proper factor (`TwoPointIsolation.lean`).

    Because the two proper ordered factor pairs (p, q) and (q, p) satisfy p != q, they
    differ at some bit position `b_iso` where exactly one of {p, q} has bit 1.
    1. Isolation phase (<= n queries): query unary pins {b: 1} until parity == 1.
    2. Readout phase (n - 1 queries): query 2-bit pins {b_iso: 1, j: 1} for all j != b_iso
       to read every remaining bit of that unique isolated factor!
    """
    if N < 4:
        raise ValueError("Requires composite N >= 4")
    width = N.bit_length()
    queries = 0

    isolated_bit = None
    for b in range(width):
        queries += 1
        ans = parity_oracle({b: 1})
        if ans not in (0, 1):
            raise ValueError("Parity oracle must return 0 or 1")
        if ans == 1:
            isolated_bit = b
            break

    if isolated_bit is None:
        return {"status": "no_isolating_bit", "queries": queries}

    bits = {isolated_bit: 1}
    for j in range(width):
        if j == isolated_bit:
            continue
        queries += 1
        ans = parity_oracle({isolated_bit: 1, j: 1})
        if ans not in (0, 1):
            raise ValueError("Parity oracle must return 0 or 1")
        bits[j] = ans

    assert queries <= 2 * width - 1
    candidate = sum(val << bit for bit, val in bits.items())
    if 1 < candidate < N and N % candidate == 0:
        return {
            "status": "factor",
            "factor": min(candidate, N // candidate),
            "cofactor": max(candidate, N // candidate),
            "isolated_bit": isolated_bit,
            "queries": queries,
            "query_bound": 2 * width - 1,
        }
    return {"status": "verification_failed", "candidate": candidate, "queries": queries}


def marked_moment_contraction(N: int, group_size: int = 3) -> dict:
    """Demonstrate the single marked contraction over Z / R^2 Z (`SquareZeroMarkedMoment.lean`).

    Partitions the n binary input bits of the first divisor d | N (including 1, p, q, N)
    into disjoint groups gamma, marks each group's local state by (1 + R * d_gamma) mod R^2
    where R = 2^(n + 3), and contracts across groups:
        V == sum_{d | N} prod_gamma (1 + R * d_gamma)
          == sum_{d | N} (1 + R * d)
          == 4 + R * (1 + N + p + q)  (mod R^2).
    Integer division V // R recovers sigma_1(N) = 1 + N + p + q, hence p + q and {p, q}.
    """
    n = N.bit_length()
    R = 1 << (n + 3)
    mod_r2 = R * R

    # Enumerate valid divisor states (in the external tensor network, this contraction is
    # performed without listing divisors by coarsening local multiplication-gate tables).
    divisors = [d for d in range(1, N + 1) if N % d == 0]

    # Partition bit positions 0 .. n-1 into disjoint top groups
    groups = [list(range(i, min(n, i + group_size))) for i in range(0, n, group_size)]

    V = 0
    for d in divisors:
        prod_mark = 1
        for grp in groups:
            d_gamma = sum(((d >> bit) & 1) << bit for bit in grp)
            prod_mark = (prod_mark * (1 + R * d_gamma)) % mod_r2
        V = (V + prod_mark) % mod_r2

    low_digit = V % R
    sigma1 = V // R
    s = sigma1 - N - 1  # p + q for distinct semiprime
    disc = s * s - 4 * N
    root = isqrt(disc) if disc >= 0 else -1
    if low_digit == 4 and root * root == disc and (s - root) % 2 == 0:
        p = (s - root) // 2
        q = (s + root) // 2
        if 1 < p < N and p * q == N:
            return {"status": "factor", "factor": p, "cofactor": q, "V": V, "R": R}
    return {"status": "invalid_promise", "low_digit": low_digit, "sigma1": sigma1}


def ryser_permanent(mat: list[list[Fraction]]) -> Fraction:
    """Exact permanent via Ryser's formula, using O(2^m * m^2) ring work here.

    This simple subset enumeration recomputes row sums. Gray-code updates
    would reduce the work to O(2^m * m), but are not implemented here.
    """
    m = len(mat)
    if m == 0:
        return Fraction(1)
    total = Fraction(0)
    # Enumerate non-empty column subsets grouped by cardinality.
    for size in range(1, m + 1):
        sign = Fraction(1 if (m - size) % 2 == 0 else -1)
        for cols in combinations(range(m), size):
            prod = Fraction(1)
            for row in range(m):
                prod *= sum(mat[row][c] for c in cols)
            total += sign * prod
    return total


def compound_permanent_product(
    matrices: list[list[list[Fraction]]], k: int, U: tuple[int, ...], V: tuple[int, ...]
) -> Fraction:
    """Directly compute (P_k(A_{L-1}) ... P_k(A_0))_{V, U} by expanding all (r choose k) states."""
    r = len(matrices[0])
    subsets = list(combinations(range(r), k))
    idx_map = {s: idx for idx, s in enumerate(subsets)}
    vec = [Fraction(0)] * len(subsets)
    vec[idx_map[tuple(sorted(U))]] = Fraction(1)

    for A in matrices:
        nxt = [Fraction(0)] * len(subsets)
        for s_idx, S in enumerate(subsets):
            if vec[s_idx] == 0:
                continue
            for t_idx, T in enumerate(subsets):
                sub = [[A[t][s] for s in S] for t in T]
                nxt[t_idx] += ryser_permanent(sub) * vec[s_idx]
        vec = nxt
    return vec[idx_map[tuple(sorted(V))]]


def build_layered_permanent_matrix(
    matrices: list[list[list[Fraction]]], k: int, U: tuple[int, ...], V: tuple[int, ...]
) -> list[list[Fraction]]:
    """Construct the r*(L+1) x r*(L+1) matrix M whose single permanent equals
    (P_k(A_{L-1}) ... P_k(A_0))_{V, U} without expanding (r choose k) compound states!

    Implements Manuscript Section 5.3 (`layered-positive-prefix-contraction.md`).
    """
    L = len(matrices)
    if L == 0:
        raise ValueError("Requires L >= 1")
    r = len(matrices[0])
    U_sorted = tuple(sorted(U))
    V_sorted = tuple(sorted(V))
    assert len(U_sorted) == len(V_sorted) == k
    phi = dict(zip(V_sorted, U_sorted))

    m = r * (L + 1)
    M = [[Fraction(0) for _ in range(m)] for _ in range(m)]

    def idx(layer: int, u: int) -> int:
        return layer * r + u

    for i in range(L + 1):
        for u in range(r):
            if not (i == L and u in phi):
                M[idx(i, u)][idx(i, u)] = Fraction(1)
    for i, A in enumerate(matrices):
        for u in range(r):
            for v in range(r):
                M[idx(i, u)][idx(i + 1, v)] = A[v][u]
    for v, u_dest in phi.items():
        M[idx(L, v)][idx(0, u_dest)] = Fraction(1)
    return M


def run_checks() -> dict:
    """Verify 2-pin parity factor recovery, Z/R^2Z marked contraction, and layered permanent."""
    # 1. Parity isolation across small semiprimes + adversarial noisy oracle safety check
    semiprimes = (15, 21, 35, 77, 143, 221, 323, 437, 1147)
    for N in semiprimes:
        def literal_oracle(pins: dict[int, int], mod: int = N) -> int:
            parity = 0
            for d in range(2, mod):
                if mod % d == 0 and all(((d >> b) & 1) == v for b, v in pins.items()):
                    parity ^= 1
            return parity

        res = recover_factor_from_parity(N, literal_oracle)
        assert res["status"] == "factor"
        assert res["factor"] * res["cofactor"] == N
        assert res["queries"] <= res["query_bound"]

    # Wrong oracle never produces an unverified non-factor
    bad = recover_factor_from_parity(77, lambda _pins: 1)
    assert bad["status"] == "verification_failed"

    # 2. Marked moment contraction over Z / R^2 Z
    marked_cases = 0
    for p, q in ((3, 5), (7, 19), (29, 43), (101, 113)):
        res = marked_moment_contraction(p * q, group_size=2)
        assert res["status"] == "factor" and (res["factor"], res["cofactor"]) == (p, q)
        marked_cases += 1

    # 3. Layered permanent identity per(M) == (P_k(A_{L-1}) ... P_k(A_0))_{V, U}
    A0 = [
        [Fraction(1), Fraction(2), Fraction(0)],
        [Fraction(3), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(2), Fraction(4)],
    ]
    A1 = [
        [Fraction(2), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(3), Fraction(2)],
        [Fraction(1), Fraction(0), Fraction(1)],
    ]
    perm_cases = 0
    for k, U, V in (
        (0, (), ()),
        (1, (0,), (2,)),
        (2, (0, 1), (1, 2)),
        (2, (0, 2), (0, 2)),
        (3, (0, 1, 2), (0, 1, 2)),
    ):
        M = build_layered_permanent_matrix([A0, A1], k, U, V)
        got = ryser_permanent(M)
        want = compound_permanent_product([A0, A1], k, U, V)
        assert got == want, f"Layered permanent mismatch for k={k}: {got} != {want}"
        perm_cases += 1

    return {
        "parity_isolation_cases": len(semiprimes),
        "marked_contraction_cases": marked_cases,
        "layered_permanent_cases": perm_cases,
    }


if __name__ == "__main__":
    print(run_checks())
