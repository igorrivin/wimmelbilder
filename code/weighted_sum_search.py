#!/usr/bin/env python3
"""Public p+q interval search; factors are used only by diagnostic checks.

The executable implements the bounded close-gap branch, not the theoretical
fifth-root fallback. All resource exits are explicit. Standard library only.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
from random import Random, SystemRandom
import sys
from time import perf_counter

HERE = Path(__file__).resolve().parent


def ceil_sqrt(x: int) -> int:
    if type(x) is not int or x < 0:
        raise ValueError("Nonnegative integer required")
    return 0 if x == 0 else 1 + isqrt(x - 1)


def _modulus(N: int) -> None:
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError("Odd integer N >= 3 required")


def _factor(N: int, d: int, method: str, **extra) -> dict:
    if not (1 < d < N and N % d == 0):
        raise AssertionError("Invalid returned factor")
    return {"status": "factor", "factor": d, "cofactor": N // d,
            "method": method, **extra}


def order_guard(N: int, base: int, m: int) -> dict:
    """First nonunit gcd, followed by a sorted usable baby table if accepted.

    The order interpretation needs N=pq with distinct primes. Every returned
    proper factor is checked even outside that promise. No order is computed.
    """
    _modulus(N)
    if type(m) is not int or m < 1 or type(base) is not int or not 0 <= base < N:
        raise ValueError("Positive table size and canonical raw residue required")
    work = Counter(raw_gcds=1)
    g = gcd(base, N)
    if 1 < g < N:
        return _factor(N, g, "raw_gcd", work=dict(work))
    if g == N:
        return {"status": "rejected", "reason": "zero_raw_residue", "work": dict(work)}
    babies, value = [(1, 0)], 1
    for i in range(1, m):
        value = value * base % N
        work["baby_products"] += 1
        g = gcd(value - 1, N)
        work["order_gcds"] += 1
        if 1 < g < N:
            return _factor(N, g, "order_guard", first_hit=i, work=dict(work))
        if g == N:
            return {"status": "rejected", "reason": "first_common_order",
                    "first_hit": i, "work": dict(work)}
        babies.append((value, i))
    babies.sort()
    work["baby_records"] = len(babies)
    # The sorting cost is charged in the mathematical bound; no expected
    # hash-table access or free parallel processor is presumed.
    return {"status": "accepted", "babies": babies, "work": dict(work)}


def factor_from_sum(N: int, S: int) -> int | None:
    """Check the quadratic certificate, including parity and multiplication."""
    disc = S * S - 4 * N
    if disc < 0:
        return None
    d = isqrt(disc)
    if d * d != disc or (S - d) % 2:
        return None
    p, q = (S - d) // 2, (S + d) // 2
    return p if 1 < p < N and p * q == N else None


def sum_interval_attempt(N: int, lower: int, width: int, base: int,
                         max_table: int | None = None) -> dict:
    """Search every integer sum in [lower, lower+width), with a supplied draw.

    A completed accepted attempt finds a factor whenever the true prime sum
    is in the interval. 'interval_miss' concerns that interval alone.
    """
    _modulus(N)
    if any(type(v) is not int or v < 1 for v in (lower, width)):
        raise ValueError("Positive integer lower endpoint and width required")
    if max_table is not None and (type(max_table) is not int or max_table < 1):
        raise ValueError("A table cap must be a positive integer")
    m = ceil_sqrt(width)
    giants = (width - 1) // m + 1
    plan = {"lower": lower, "width": width, "baby_size": m, "giant_count": giants}
    if max_table is not None and max(m, giants) > max_table:
        return {"status": "resource_limit", "resource": "table_cap", **plan, "work": {}}
    guard = order_guard(N, base, m)
    work = Counter(guard["work"])
    if guard["status"] != "accepted":
        return {**guard, **plan}
    babies = guard["babies"]
    # Negative exponents are legal: the guard has already certified a unit.
    target = pow(base, N + 1 - lower, N)
    stride = pow(base, -m, N)
    work["modular_powers"] += 2
    work["modular_inversions"] += 1 + (N + 1 < lower)
    candidates = []
    for j in range(giants):
        work["giants_visited"] += 1
        pos = bisect_left(babies, (target, -1))
        work["binary_searches"] += 1
        if pos < len(babies) and babies[pos][0] == target:
            i = babies[pos][1]
            offset = j * m + i
            # Padded tail positions are never interpreted as covered sums.
            if offset < width:
                S = lower + offset
                candidates.append(S)
                work["discriminant_checks"] += 1
                p = factor_from_sum(N, S)
                if p is not None:
                    return _factor(N, p, "sum_discriminant", sum=S, offset=offset,
                                   candidates=candidates, work=dict(work), **plan)
        if j + 1 < giants:
            target = target * stride % N
            work["giant_products"] += 1
    return {"status": "interval_miss", "candidates": candidates, "work": dict(work), **plan}


def search_sums(N: int, max_width: int, seed: int | None = None,
                max_draws_per_stage: int = 16, max_table: int | None = 1_000_000) -> dict:
    """Double widths from one, retaining every raw draw and any explicit cap.

    seed=None uses SystemRandom. A fixed seed is for reproducibility, not a
    proof of ideal independent sampling. No unknown gap is an input.
    """
    _modulus(N)
    if type(max_width) is not int or max_width < 1:
        raise ValueError("Positive maximum width required")
    if type(max_draws_per_stage) is not int or max_draws_per_stage < 1:
        raise ValueError("Positive draw cap required")
    start = perf_counter()
    rng = SystemRandom() if seed is None else Random(seed)
    lower, width = ceil_sqrt(4 * N), 1
    history, total = [], Counter()

    def finish(status: str, **extra) -> dict:
        return {"status": status, "N": N, "input_bits": N.bit_length(),
                "seed": seed, "max_width": max_width, "max_table": max_table,
                "max_draws_per_stage": max_draws_per_stage, "history": history,
                "work": dict(total), "seconds": perf_counter() - start, **extra}

    while True:
        for _ in range(max_draws_per_stage):
            base = rng.randrange(N)
            answer = sum_interval_attempt(N, lower, width, base, max_table=max_table)
            total.update(answer["work"])
            history.append({"raw_base": base, **answer})
            if answer["status"] == "factor":
                return finish("factor", factor=answer["factor"], cofactor=answer["cofactor"],
                              method=answer["method"], final_width=width)
            if answer["status"] == "resource_limit":
                return finish("resource_limit", resource=answer["resource"])
            if answer["status"] != "rejected":
                break
        else:
            return finish("resource_limit", resource="raw_draw_cap")
        if width == max_width:
            return finish("window_exhausted", searched_lower=lower,
                          searched_upper=lower + max_width - 1)
        width = min(2 * width, max_width)


def _small_order(a: int, p: int) -> int:
    """Diagnostic only: never called by the public search."""
    x = 1
    for d in range(1, p):
        x = x * a % p
        if x == 1:
            return d
    raise AssertionError("Missing diagnostic order")


def checks() -> dict:
    counts = Counter()
    primes = [3, 5, 7, 11, 13, 17, 19, 23]
    for pi, p in enumerate(primes):
        for q in primes[pi + 1:]:
            N = p * q
            orders = {a: (_small_order(a % p, p), _small_order(a % q, q))
                      for a in range(N) if gcd(a, N) == 1}
            for m in range(1, 11):
                rejects = 0
                for a in range(N):
                    result = order_guard(N, a, m)
                    if result["status"] == "rejected":
                        rejects += 1
                        assert a == 0 or orders[a][0] == orders[a][1] < m
                    elif result["status"] == "accepted":
                        assert min(orders[a]) >= m
                        assert len({v for v, _ in result["babies"]}) == m
                    else:
                        assert 1 < result["factor"] < N and N % result["factor"] == 0
                    counts["raw_guard_cases"] += 1
                expected = 1 + sum(sum(gcd(j, d) == 1 for j in range(1, d + 1)) ** 2
                                   for d in range(1, m) if gcd(p - 1, q - 1) % d == 0)
                assert rejects == expected
                counts["exact_rejection_laws"] += 1
            S, lower = p + q, ceil_sqrt(4 * N)
            # Cover the true sum at the first/last position and in a padded block.
            for lo, width in ((lower, S - lower + 1), (S, 1), (S - 3, 7), (S - 1, 3)):
                for a in range(N):
                    result = sum_interval_attempt(N, lo, width, a)
                    assert result["status"] in ("factor", "rejected")
                    if result["status"] == "factor":
                        assert sorted((result["factor"], result["cofactor"])) == [p, q]
                    counts["complete_interval_cases"] += 1
            for seed in range(4):
                result = search_sums(N, S - lower + 1, seed=seed, max_draws_per_stage=64)
                assert result["status"] == "factor"
                counts["seeded_doubling_runs"] += 1
    # Exhaustive offset coverage, including non-square widths and padded tails.
    for W in range(1, 258):
        m = ceil_sqrt(W)
        pairs = [(j, i) for j in range((W - 1) // m + 1) for i in range(m)
                 if j * m + i < W]
        assert [j * m + i for j, i in pairs] == list(range(W))
        counts["interval_partitions"] += 1
    # Invalid global equalities must be checked and skipped, not erase the row.
    adversarial = sum_interval_attempt(91, 14, 7, 10)
    assert adversarial["status"] == "factor" and adversarial["candidates"] == [14, 20]
    padded = sum_interval_attempt(91, 15, 5, 10)
    assert padded["status"] == "interval_miss" and padded["candidates"] == []
    # Whole-N short order; unequal local short orders yield a proper factor.
    assert order_guard(35, 34, 3)["status"] == "rejected"
    assert order_guard(35, 6, 2)["factor"] == 5
    assert sum_interval_attempt(77, 18, 1, 1)["factor"] == 7
    assert sum_interval_attempt(77, 19, 1, 1)["status"] == "interval_miss"
    assert sum_interval_attempt(77, 17, 100, 2, max_table=2)["status"] == "resource_limit"
    assert search_sums(87, 1, seed=1)["status"] == "window_exhausted"
    assert search_sums(87, 100, seed=1, max_table=1)["status"] == "resource_limit"
    assert search_sums(87, 1, seed=139, max_draws_per_stage=1)["resource"] == "raw_draw_cap"
    counts["named_regressions"] = 10
    invalid = [(77, 1, 0, 2), (78, 1, 1, 2), (77, 1, 1, 77), (77, 0, 1, 2)]
    for args in invalid:
        try:
            sum_interval_attempt(*args)
        except ValueError:
            counts["malformed_inputs"] += 1
        else:
            raise AssertionError("Malformed input accepted")
    return {"all_passed": True, "checks": dict(counts),
            "scope": "finite exact laws, complete interval coverage, seeds, caps; no asymptotic inference"}


def large(fixture_path: Path, max_width: int, seeds: list[int]) -> dict:
    from order_stream import verify_fixture_certificates
    fixture = json.loads(fixture_path.read_text())
    certificate_result = verify_fixture_certificates(fixture)
    runs = []
    for model in fixture["models"]:
        N = model["N"]
        for seed in seeds:
            # Public routine is passed N, the same predeclared budget and seed.
            result = search_sums(N, max_width, seed=seed)
            p, q = model["diagnostic_factors"]
            if result["status"] == "factor":
                assert sorted((result["factor"], result["cofactor"])) == sorted((p, q))
            result["diagnostic"] = {"factors_not_passed_to_public_search": True,
                                    "factor_use": "fixture certification and post-search diagnostics",
                                    "gap": abs(p - q),
                                    "true_sum_offset": p + q - ceil_sqrt(4 * N)}
            runs.append(result)
    return {"fixture": fixture_path.name, "fixture_sha256": sha256(fixture_path.read_bytes()).hexdigest(),
            "certificate_check": certificate_result, "runs": runs,
            "scope": "constructed input controls; every declared seed and outcome retained"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    small = sub.add_parser("check")
    small.add_argument("--output", type=Path)
    big = sub.add_parser("large")
    big.add_argument("--fixture", type=Path, default=HERE / "fixtures/weighted-close-inputs.json")
    big.add_argument("--max-width", type=int, default=1 << 20)
    big.add_argument("--seeds", type=int, nargs="+", default=[20261127, 20261128])
    big.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = checks() if args.command == "check" else large(args.fixture, args.max_width, args.seeds)
    result["source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    result["python"] = sys.version.split()[0]
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result if args.command == "check" else
                     {"runs": [{k: r.get(k) for k in ("input_bits", "seed", "status", "method", "seconds", "work")}
                               for r in result["runs"]]}, indent=2))


if __name__ == "__main__":
    main()
