#!/usr/bin/env python3
"""Image-only star forests with exact occupancy laws and checked halving.

This is a separate implementation; it does not modify the single-collision
pool. Run `python3 code/image_collision_forest.py check` for bounded checks.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
import random


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def rational(value):
    return [value.numerator, value.denominator]


def occupancy_law(K, m, gamma_num, gamma_den):
    """Nonnegative integer DP. K/gamma are diagnostic or supplied premises.

    Hard diagnostic caps precede DP allocation and exponent construction.
    """
    integer(K, "K", 1)
    integer(m, "m")
    integer(gamma_num, "gamma_num")
    integer(gamma_den, "gamma_den", 1)
    if gamma_num > gamma_den:
        raise ValueError("gamma must lie in [0,1]")
    if m > 128 or max(K.bit_length(), gamma_num.bit_length(), gamma_den.bit_length()) > 4096:
        raise ValueError("diagnostic size cap")
    gamma = Fraction(gamma_num, gamma_den)
    a, b = gamma.numerator, gamma.denominator
    denominator_bit_bound = m * (K.bit_length() + b.bit_length()) + 1
    if denominator_bit_bound > 1_000_000:
        raise ValueError("diagnostic denominator cap")
    state_bit_bound = (m + 1) * (m + 2) * (denominator_bit_bound + 1)
    if state_bit_bound > 64_000_000:
        raise ValueError("diagnostic state cap")
    weights, counts = [[1]], [[1]]
    denominator = 1
    for j in range(m):
        next_weights = [0] * (min(j + 1, K) + 1)
        next_counts = [0] * len(next_weights)
        for d, value in enumerate(weights[-1]):
            next_weights[d] += a * d * value
            next_counts[d] += d * counts[-1][d]
            if d < K:
                next_weights[d + 1] += b * (K - d) * value
                next_counts[d + 1] += (K - d) * counts[-1][d]
        weights.append(next_weights)
        counts.append(next_counts)
        denominator *= K * b
    miss = Fraction(sum(weights[-1]), denominator)
    assert sum(counts[-1]) == K ** m
    for d, count in enumerate(counts[-1]):
        assert weights[-1][d] == count * a ** (m - d) * b ** d
    success = 1 - miss
    distinct = Fraction(counts[-1][m], K ** m) if m < len(counts[-1]) else Fraction(0)
    collision = 1 - distinct
    single = (1 - gamma) * collision
    assert single <= success <= collision
    expected_readouts = (success / (1 - gamma)) if gamma < 1 else sum(
        (Fraction(count * (m - d), K ** m) for d, count in enumerate(counts[-1])), Fraction(0))
    return dict(K=K, m=m, gamma=rational(gamma), weights=weights,
                occupancy_counts=counts, denominator=denominator,
                denominator_bit_bound=denominator_bit_bound,
                state_bit_bound=state_bit_bound,
                miss=rational(miss), success=rational(success),
                collision=rational(collision), single_success=rational(single),
                expected_readouts=rational(expected_readouts))


def image_collision_forest(N, E, m, *, seed=None, draws=None,
                           max_samples=8192, max_modulus_bits=8192,
                           max_exponent_bits=8192,
                           max_power_bit_work=50_000_000,
                           max_storage_bits=100_000_000):
    """Acquire the full pool, fix all stars from images, then read their ratios.

    Ratios are leaf/anchor, enabling one inverse per used anchor. No factor or
    image-size parameter is an input. Random range sampling has expected bit
    cost. The preflight bounds all subsequent modular arithmetic and storage.
    """
    integer(N, "N", 3)
    integer(E, "E", 1)
    integer(m, "m", 1)
    if E % 2:
        raise ValueError("E must be even")
    if seed is not None:
        integer(seed, "seed")
    caps = (max_samples, max_modulus_bits, max_exponent_bits,
            max_power_bit_work, max_storage_bits)
    for cap in caps:
        integer(cap, "cap")
    n, ell = N.bit_length(), E.bit_length()
    plan = dict(samples=m, modulus_bits=n, exponent_bits=ell,
                max_ratios=m - 1, power_exponent_bit_bound=(3 * m - 2) * ell,
                halving_squaring_bound=(m - 1) * ell,
                inverse_bound=m // 2,
                sort_comparison_bound=m * (m - 1).bit_length(),
                sort_move_bound=m * (m - 1).bit_length(),
                storage_bit_bound=(32 * m + 64) * (n + ell + m.bit_length()))
    work = dict(uniform_range_draws=0, supplied_draws_read=0, gcd_calls=0,
                modular_power_calls=0, modular_power_exponent_bits=0,
                modular_inversions=0, ratio_multiplications=0,
                sort_comparisons=0, sort_moves=0, image_scan_comparisons=0,
                halving_squarings=0, odd_part_divisions=0,
                ratio_readouts=0, factor_division_checks=0)
    out = dict(N=N, E=E, m=m, seed=seed, plan=plan, work=work, samples=[],
               sampling="scripted" if draws is not None else
               ("seeded_control" if seed is not None else "SystemRandom"))

    def finish(status, **fields):
        if status == "factor":
            work["factor_division_checks"] += 1
            f = fields["factor"]
            if not (1 < f < N and N % f == 0):
                raise AssertionError("unchecked factor")
        return dict(out, status=status, **fields)

    for excess, reason in ((m > max_samples, "samples"),
                           (n > max_modulus_bits, "modulus_bits"),
                           (ell > max_exponent_bits, "exponent_bits"),
                           (plan["power_exponent_bit_bound"] > max_power_bit_work, "power_bit_work"),
                           (plan["storage_bit_bound"] > max_storage_bits, "storage_bits")):
        if excess:
            return finish("resource_limit", reason=reason)
    if draws is not None:
        if seed is not None or not isinstance(draws, (list, tuple)) or len(draws) != m:
            raise ValueError("use an explicit length-m draw list or a seed")
        for x in draws:
            integer(x, "draw", 1)
            if x >= N:
                raise ValueError("draw outside 1..N-1")
    if N % 2 == 0:
        return finish("factor", factor=2, reason="even_input")
    rng = random.Random(seed) if seed is not None else random.SystemRandom()

    def power(x, a):
        work["modular_power_calls"] += 1
        work["modular_power_exponent_bits"] += a.bit_length()
        return pow(x, a, N)

    def common(x):
        work["gcd_calls"] += 1
        return gcd(x, N)

    for j in range(m):
        if draws is None:
            x = rng.randrange(1, N)
            work["uniform_range_draws"] += 1
        else:
            x = draws[j]
            work["supplied_draws_read"] += 1
        g = common(x)
        row = dict(index=j, value=x, gcd=g)
        out["samples"].append(row)
        if g != 1:
            return finish("factor", factor=g, reason="raw_nonunit", sample=j)
        row["image"] = power(x, E)

    current = [(row["image"], row["index"]) for row in out["samples"]]
    buffer = [None] * m
    width = 1
    while width < m:
        for start in range(0, m, 2 * width):
            middle, end = min(start + width, m), min(start + 2 * width, m)
            left, right = start, middle
            for target in range(start, end):
                if left < middle and right < end:
                    work["sort_comparisons"] += 1
                    take_left = current[left] <= current[right]
                else:
                    take_left = left < middle
                if take_left:
                    buffer[target] = current[left]
                    left += 1
                else:
                    buffer[target] = current[right]
                    right += 1
                work["sort_moves"] += 1
        current, buffer = buffer, current
        width *= 2
    out["sorted_indices"] = [j for _, j in current]
    anchor_for_leaf = [None] * m
    previous, anchor, D = None, None, 0
    for position, (image, j) in enumerate(current):
        if position:
            work["image_scan_comparisons"] += 1
        if position == 0 or image != previous:
            D += 1
            anchor = j
        else:
            anchor_for_leaf[j] = anchor
        previous = image
    # This entire forest is fixed before any inverse or ratio is examined.
    forest = [[a, j] for j, a in enumerate(anchor_for_leaf) if a is not None]
    out.update(distinct_images=D, forest=forest, inverse_cache=[], readouts=[])
    assert len(forest) == m - D
    if not forest:
        return finish("miss", reason="no_image_collision")
    twos = (E & -E).bit_length() - 1
    odd = E >> twos
    work["odd_part_divisions"] += 1  # One exact division by 2**twos.
    cache = [None] * m
    for position, (a, j) in enumerate(forest):
        if cache[a] is None:
            cache[a] = pow(out["samples"][a]["value"], -1, N)
            work["modular_inversions"] += 1
            out["inverse_cache"].append(dict(anchor=a, inverse=cache[a]))
        h = out["samples"][j]["value"] * cache[a] % N
        work["ratio_multiplications"] += 1
        work["ratio_readouts"] += 1
        readout = dict(forest_position=position, anchor=a, leaf=j, ratio=h,
                       mode="halving_only", odd_part=odd, twos=twos, squarings=0)
        out["readouts"].append(readout)
        if power(h, E) != 1:
            raise AssertionError("forest ratio failed annihilator check")
        readout["checked_residue"] = 1
        z = power(h, odd)
        readout["initial"] = z
        if z == 1:
            readout["reason"] = "odd_part_identity"
            continue
        for _ in range(twos):
            previous, z = z, z * z % N
            work["halving_squarings"] += 1
            readout["squarings"] += 1
            if z == 1:
                g = common(previous - 1)
                readout.update(previous=previous, terminal=z, gcd=g)
                if 1 < g < N:
                    readout["reason"] = "factor"
                    return finish("factor", factor=g, reason="kernel_halving", forest_position=position)
                readout["reason"] = "halving_miss"
                break
        else:
            raise AssertionError("known annihilator failed")
    return finish("miss", reason="all_forest_readouts_miss")


def literal_forest(images):
    # Independent quadratic reference, used only for bounded diagnostics.
    return [(next(i for i in range(j) if images[i] == images[j]), j)
            for j in range(len(images)) if any(images[i] == images[j] for i in range(j))]


def literal_readout(N, E, h):
    t = E
    while t % 2 == 0:
        t //= 2
    z = pow(h, t, N)
    if z == 1:
        return False
    while True:
        zz = pow(z, 2, N)
        if zz == 1:
            return 1 < gcd(z - 1, N) < N
        z = zz


def exact_unit_law(p, q, E, m):
    for name, value in (("p", p), ("q", q), ("E", E), ("m", m)):
        integer(value, name, 1)
    N = p * q
    if N > 1000 or m > 5:
        raise ValueError("diagnostic preflight cap")
    if not (3 <= p < q and p % 2 and q % 2 and E % 2 == 0):
        raise ValueError("distinct odd primes and even E required")
    if any(any(r % d == 0 for d in range(2, isqrt(r) + 1)) for r in (p, q)):
        raise ValueError("diagnostic factors not prime")
    units = [x for x in range(1, N) if gcd(x, N) == 1]
    total = len(units) ** m
    if total > 100_000:
        raise ValueError("diagnostic tuple cap")
    image = {x: pow(x, E, N) for x in units}
    kernel = {x for x in units if image[x] == 1}
    inverse = {x: pow(x, -1, N) for x in units}
    factor = {x: literal_readout(N, E, x) for x in kernel}
    K = len(set(image.values()))
    gp, gq = gcd(E, p - 1), gcd(E, q - 1)
    alpha, beta = (gp & -gp).bit_length() - 1, (gq & -gq).bit_length() - 1
    gamma = Fraction(4 ** min(alpha, beta) + 2, 3 * 2 ** (alpha + beta))
    law = occupancy_law(K, m, gamma.numerator, gamma.denominator)
    forest_cache, fibers = {}, defaultdict(Counter)
    successes, single_successes, readouts = 0, 0, 0
    for xs in product(units, repeat=m):
        ys = tuple(image[x] for x in xs)
        if ys not in forest_cache:
            forest_cache[ys] = literal_forest(ys)
        ratios = tuple(xs[j] * inverse[xs[a]] % N for a, j in forest_cache[ys])
        fibers[ys][ratios] += 1
        successes += any(factor[h] for h in ratios)
        single_successes += bool(ratios and factor[ratios[0]])
        for h in ratios:
            readouts += 1
            if factor[h]:
                break
    for ys, hist in fibers.items():
        D = len(set(ys))
        assert len(hist) == len(kernel) ** (m - D)
        assert set(hist.values()) == {len(kernel) ** D}
        assert all(all(h in kernel for h in hs) for hs in hist)
    assert rational(Fraction(successes, total)) == law["success"]
    assert rational(Fraction(single_successes, total)) == law["single_success"]
    assert rational(Fraction(readouts, total)) == law["expected_readouts"]
    w = Fraction(len(units), N - 1)
    success = Fraction(*law["success"])
    return dict(p=p, q=q, N=N, E=E, m=m, group_size=len(units),
                kernel_size=len(kernel), local_kernel_sizes=[gp, gq],
                conditioned_image_tuples=len(fibers), joint_tuple_fibers=sum(len(h) for h in fibers.values()),
                enumerated_unit_tuples=total, factor_tuples=successes,
                single_factor_tuples=single_successes, readout_count=readouts,
                occupancy=law, raw_factor_probability=rational(1 - w ** m + w ** m * success),
                raw_expected_readouts=rational(w ** m * Fraction(*law["expected_readouts"])))


def replay(row):
    N, E = row["N"], row["E"]
    if row["status"] == "factor":
        assert 1 < row["factor"] < N and N % row["factor"] == 0
    if row["status"] == "resource_limit":
        assert not any(row["work"].values())
        return
    if row["reason"] in ("raw_nonunit", "even_input"):
        return
    xs = [x["value"] for x in row["samples"]]
    ys = [pow(x, E, N) for x in xs]
    forest = literal_forest(ys)
    assert row["forest"] == [list(edge) for edge in forest]
    assert row["distinct_images"] == len(set(ys))
    assert row["sorted_indices"] == sorted(range(len(xs)), key=lambda j: (ys[j], j))
    expected = []
    for a, j in forest:
        h = xs[j] * pow(xs[a], -1, N) % N
        expected.append((a, j, h, literal_readout(N, E, h)))
        if expected[-1][-1]:
            break
    assert len(expected) == len(row["readouts"])
    for (a, j, h, hit), saved in zip(expected, row["readouts"]):
        assert (a, j, h) == (saved["anchor"], saved["leaf"], saved["ratio"])
        assert pow(h, E, N) == 1
        assert hit == (saved["reason"] == "factor")
    assert (row["status"] == "factor") == bool(expected and expected[-1][-1])
    for key, cap in (("modular_power_exponent_bits", "power_exponent_bit_bound"),
                     ("halving_squarings", "halving_squaring_bound"),
                     ("modular_inversions", "inverse_bound"),
                     ("sort_comparisons", "sort_comparison_bound"),
                     ("sort_moves", "sort_move_bound")):
        assert row["work"][key] <= row["plan"][cap]


def checks():
    models = [exact_unit_law(*params) for params in
              ((3, 5, 2, 4), (3, 5, 8, 4), (3, 7, 2, 3), (5, 7, 2, 3),
               (5, 11, 6, 2), (7, 11, 10, 2), (5, 13, 12, 2), (7, 13, 6, 2))]
    # Independent partition-count recursion for the entire finite DP grid.
    dp_controls = []
    for K in range(1, 7):
        for m in range(7):
            stirling = [[1]]
            for j in range(m):
                prior = stirling[-1]
                stirling.append([(prior[d - 1] if d else 0) +
                                 (d * prior[d] if d < len(prior) else 0)
                                 for d in range(j + 2)])
            for gamma in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
                law = occupancy_law(K, m, gamma.numerator, gamma.denominator)
                falling, miss = 1, Fraction(0)
                for d in range(min(K, m) + 1):
                    if d:
                        falling *= K - d + 1
                    miss += Fraction(falling * stirling[-1][d], K ** m) * gamma ** (m - d)
                assert rational(miss) == law["miss"]
                if m == 2:
                    assert Fraction(*law["success"]) == (1 - gamma) / K
                if m == 3:
                    assert Fraction(*law["success"]) == (1 - gamma) * (3 * K - 2 + gamma) / K ** 2
                dp_controls.append(dict(K=K, m=m, gamma=rational(gamma), miss=rational(miss)))
    scripted = []
    for name, N, E, xs in (
        ("second_leaf_rescues_first_miss", 15, 2, [2, 13, 7]),
        ("repeated_original_then_factor", 15, 2, [2, 2, 7]),
        ("all_leaf_misses", 15, 2, [2, 13, 2]),
        ("second_star_factor", 35, 2, [1, 2, 34, 12]),
        ("no_collision", 35, 2, [1, 2, 3]),
        ("single_sample", 15, 2, [2]),
        ("raw_factor", 35, 2, [2, 5, 3]),
    ):
        result = image_collision_forest(N, E, len(xs), draws=xs)
        replay(result)
        scripted.append(dict(name=name, draws=xs, result=result))
    assert scripted[0]["result"]["forest_position"] == 1
    assert scripted[0]["result"]["work"]["modular_inversions"] == 1
    assert scripted[3]["result"]["forest_position"] == 1
    assert scripted[3]["result"]["work"]["modular_inversions"] == 2
    seeded = []
    for N, E, m in ((15, 2, 4), (35, 2, 4), (77, 10, 4), (65, 12, 3)):
        for seed in (0, 1, 2):
            result = image_collision_forest(N, E, m, seed=seed)
            replay(result)
            seeded.append(dict(seed=seed, result=result))
    raw = []
    for p, q, E, m in ((3, 5, 2, 3), (3, 7, 2, 2)):
        N, factors, readouts = p * q, 0, 0
        for xs in product(range(1, N), repeat=m):
            result = image_collision_forest(N, E, m, draws=list(xs))
            replay(result)
            factors += result["status"] == "factor"
            readouts += result["work"]["ratio_readouts"]
        law = exact_unit_law(p, q, E, m)
        total = (N - 1) ** m
        assert rational(Fraction(factors, total)) == law["raw_factor_probability"]
        assert rational(Fraction(readouts, total)) == law["raw_expected_readouts"]
        raw.append(dict(law=law, raw_tuples=total, factor_tuples=factors, readout_count=readouts))
    caps = []
    for key in ("max_samples", "max_modulus_bits", "max_exponent_bits",
                "max_power_bit_work", "max_storage_bits"):
        result = image_collision_forest(77, 10, 4, seed=0, **{key: 1})
        replay(result)
        caps.append(dict(cap={key: 1}, result=result))
    return dict(all_passed=True, exact_unit_laws=models, dp_controls=dp_controls,
                scripted_controls=scripted, seeded_runs=seeded, exact_raw_laws=raw,
                resource_records=caps,
                scope="Fixed image-only stars; no general small-image guarantee or large experiment.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    check = sub.add_parser("check")
    check.add_argument("--output")
    run = sub.add_parser("run")
    run.add_argument("N", type=int)
    run.add_argument("E", type=int)
    run.add_argument("m", type=int)
    run.add_argument("--seed", type=int)
    run.add_argument("--output")
    args = parser.parse_args()
    result = checks() if args.mode == "check" else image_collision_forest(args.N, args.E, args.m, seed=args.seed)
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    if args.mode == "check":
        print(json.dumps(dict(all_passed=True,
            unit_tuples=sum(x["enumerated_unit_tuples"] for x in result["exact_unit_laws"]),
            raw_tuples=sum(x["raw_tuples"] for x in result["exact_raw_laws"]),
            dp_controls=len(result["dp_controls"]), seeded_runs=len(result["seeded_runs"]))))
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
