"""Public adaptive p + q interval search and exact order-guard rejection law.

Corresponds to:
- Lean modules: `Wimmelbilder.OrderAndCost.WeightedSumCertificate`, `WeightedSumSearch`.
- Manuscript: Section 6 (Multiplicative Order Guards and Close-Prime Sum Search).
"""
from __future__ import annotations

from bisect import bisect_left
from math import gcd, isqrt
from random import Random


def ceil_sqrt(x: int) -> int:
    return 0 if x <= 0 else 1 + isqrt(x - 1)


def order_guard(N: int, base: int, m: int) -> dict:
    """Check raw gcd and build sorted baby-step table 1, base, ..., base^(m-1) mod N.

    If `base^i == 1 (mod N)` for some `1 <= i < m` without splitting N via
    `gcd(base^i - 1, N)`, then `ord_p(base) == ord_q(base) == i < m` and the draw
    is rejected; otherwise all m baby residues are distinct modulo both primes!
    """
    g = gcd(base, N)
    if 1 < g < N:
        return {"status": "factor", "factor": min(g, N // g), "cofactor": max(g, N // g)}
    if g == N:
        return {"status": "rejected", "reason": "zero_residue"}

    babies = [(1, 0)]
    val = 1
    for i in range(1, m):
        val = (val * base) % N
        g = gcd(val - 1, N)
        if 1 < g < N:
            return {"status": "factor", "factor": min(g, N // g), "cofactor": max(g, N // g)}
        if g == N:
            return {"status": "rejected", "reason": "equal_short_local_orders", "order": i}
        babies.append((val, i))
    babies.sort()
    return {"status": "accepted", "babies": babies}


def factor_from_sum(N: int, S: int) -> tuple[int, int] | None:
    disc = S * S - 4 * N
    if disc < 0:
        return None
    d = isqrt(disc)
    if d * d != disc or (S - d) % 2 != 0:
        return None
    p, q = (S - d) // 2, (S + d) // 2
    return (p, q) if 1 < p < N and p * q == N else None


def search_prime_sum_window(N: int, max_width: int, seed: int = 0) -> dict:
    """Public adaptive doubling search for S = p + q >= ceil(sqrt(4N)).

    Since base^((p-1)(q-1)) == 1 (mod N) implies base^(N + 1 - (p + q)) == 1 (mod N)
    modulo each prime whenever gcd(base, N) == 1, baby-step/giant-step in Z/NZ
    searches a width-W interval in O~(sqrt(W) + 1) group operations per draw.
    At the first covering width, sqrt(W) = O(1 + (q-p)/(sqrt(p)+sqrt(q))),
    hence O(1 + (q-p)/N^(1/4)). Guard rejections are charged separately;
    this reference routine caps draws at 32 per width and can return without a factor.
    """
    if N < 4 or N % 2 == 0:
        raise ValueError("Requires odd composite N >= 9")
    s0 = isqrt(N)
    if s0 * s0 == N:
        return {"status": "factor", "factor": s0, "cofactor": s0}

    rng = Random(seed)
    lower = ceil_sqrt(4 * N)
    width = 1

    while True:
        m = ceil_sqrt(width)
        giants = (width - 1) // m + 1
        for _ in range(32):
            base = rng.randrange(N)
            guard = order_guard(N, base, m)
            if guard["status"] == "factor":
                return guard
            if guard["status"] == "accepted":
                babies = guard["babies"]
                target = pow(base, N + 1 - lower, N)
                stride = pow(base, -m, N)
                for j in range(giants):
                    pos = bisect_left(babies, (target, -1))
                    if pos < len(babies) and babies[pos][0] == target:
                        offset = j * m + babies[pos][1]
                        if offset < width:
                            pair = factor_from_sum(N, lower + offset)
                            if pair is not None:
                                return {
                                    "status": "factor",
                                    "factor": pair[0],
                                    "cofactor": pair[1],
                                    "final_width": width,
                                }
                    if j + 1 < giants:
                        target = (target * stride) % N
                break
        else:
            return {"status": "raw_draw_cap"}

        if width >= max_width:
            return {"status": "window_exhausted", "max_width": max_width}
        width = min(2 * width, max_width)


def run_checks() -> dict:
    """Verify exact rejection-count formula and close-prime search."""
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    rejection_laws_verified = 0
    for idx, p in enumerate(primes):
        for q in primes[idx + 1:]:
            N = p * q
            common = gcd(p - 1, q - 1)
            for m in range(1, 9):
                rejects = sum(1 for a in range(N) if order_guard(N, a, m)["status"] == "rejected")
                # Exact formula (Manuscript Prop. 22): 1 (for a=0) + sum_{d | gcd(p-1, q-1), d < m} phi(d)^2
                expected = 1 + sum(
                    sum(1 for j in range(1, d + 1) if gcd(j, d) == 1) ** 2
                    for d in range(1, m)
                    if common % d == 0
                )
                assert rejects == expected
                rejection_laws_verified += 1

    # Factor medium and large-bit close-prime semiprimes
    close_pairs = (
        (101, 107),
        (10007, 10037),
        ((1 << 64) + 13, (1 << 64) + 37),  # 129-bit semiprime with close prime factors!
    )
    for p, q in close_pairs:
        N = p * q
        gap_window = (p + q) - ceil_sqrt(4 * N) + 8
        res = search_prime_sum_window(N, max_width=max(16, gap_window), seed=42)
        assert res["status"] == "factor" and (res["factor"], res["cofactor"]) == (p, q)

    return {
        "exact_rejection_laws_verified": rejection_laws_verified,
        "close_prime_semiprimes_factored": len(close_pairs),
    }


if __name__ == "__main__":
    print(run_checks())
