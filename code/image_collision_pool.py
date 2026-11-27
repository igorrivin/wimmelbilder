#!/usr/bin/env python3
"""First duplicate IMAGE selection, followed by a checked kernel halving readout.

No factors or element orders are public inputs. A full pool is acquired before
image selection; raw nonunits may exit earlier with a checked factor. The
default random source is SystemRandom. Fixed seeds/draws are diagnostic only.
Run `python3 code/image_collision_pool.py check` for bounded exact checks.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import random


def _int(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def _fraction(q):
    return [q.numerator, q.denominator]


def pool_size(image_upper_bound):
    """A public upper bound is a premise, not estimated from the input N."""
    _int(image_upper_bound, "image_upper_bound", 1)
    s = isqrt(2 * image_upper_bound)
    if s * s < 2 * image_upper_bound:
        s += 1
    return s + 1


def image_collision_pool(N, E, m, *, seed=None, draws=None,
                         max_samples=8192, max_modulus_bits=8192,
                         max_exponent_bits=8192,
                         max_power_bit_work=50_000_000,
                         max_storage_bits=100_000_000):
    """Public bounded-arithmetic attempt; no image-size promise is inferred.

    E must be positive even. Draws, when supplied, are an explicit length-m
    sequence of integers in 1..N-1, used only as deterministic controls.
    Random range generation has expected, not worst-case, bit cost.
    """
    _int(N, "N", 3)
    _int(E, "E", 1)
    _int(m, "m", 1)
    if E % 2:
        raise ValueError("E must be even for the stated halving guarantee")
    if seed is not None:
        _int(seed, "seed")
    for name, value in (("max_samples", max_samples),
                        ("max_modulus_bits", max_modulus_bits),
                        ("max_exponent_bits", max_exponent_bits),
                        ("max_power_bit_work", max_power_bit_work),
                        ("max_storage_bits", max_storage_bits)):
        _int(value, name)
    work = dict(uniform_range_draws=0, supplied_draws_read=0, gcd_calls=0,
                modular_power_calls=0, modular_power_exponent_bits=0,
                modular_inversions=0, ratio_multiplications=0,
                sort_comparisons=0, sort_moves=0,
                image_scan_comparisons=0, halving_squarings=0,
                factor_division_checks=0)
    n, ell = N.bit_length(), E.bit_length()
    sort_levels = (m - 1).bit_length()
    plan = dict(modulus_bits=n, exponent_bits=ell, samples=m,
                power_exponent_bit_bound=(m + 2) * ell,
                halving_squaring_bound=ell,
                sort_comparison_bound=m * sort_levels,
                sort_move_bound=m * sort_levels,
                storage_bit_bound=(8 * m + 32) * (n + ell + m.bit_length()))
    out = dict(N=N, E=E, m=m, seed=seed,
               sampling="scripted" if draws is not None else
               ("seeded_control" if seed is not None else "SystemRandom"),
               plan=plan, work=work, samples=[])

    def finish(status, **fields):
        if status == "factor":
            f = fields["factor"]
            work["factor_division_checks"] += 1
            if not (1 < f < N and N % f == 0):
                raise AssertionError("unchecked factor")
        return dict(out, status=status, **fields)

    for violated, reason in ((m > max_samples, "samples"),
                              (n > max_modulus_bits, "modulus_bits"),
                              (ell > max_exponent_bits, "exponent_bits"),
                              (plan["power_exponent_bit_bound"] > max_power_bit_work,
                               "power_bit_work"),
                              (plan["storage_bit_bound"] > max_storage_bits,
                               "storage_bits")):
        if violated:
            return finish("resource_limit", reason=reason)
    if draws is not None:
        if not isinstance(draws, (list, tuple)) or len(draws) != m:
            raise ValueError("draws must be an explicit length-m list")
        if seed is not None:
            raise ValueError("use draws or seed, not both")
        for x in draws:
            _int(x, "draw", 1)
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

    # Bottom-up mergesort gives an explicit worst-case comparison/move bound.
    # Its keys are only (image,index), NEVER the original unit value.
    current = [(row["image"], row["index"]) for row in out["samples"]]
    buffer = [None] * m
    width = 1
    while width < m:
        for start in range(0, m, 2 * width):
            mid, end = min(start + width, m), min(start + 2 * width, m)
            left, right = start, mid
            for target in range(start, end):
                if left < mid and right < end:
                    work["sort_comparisons"] += 1
                    take_left = current[left] <= current[right]
                else:
                    take_left = left < mid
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
    chosen = None
    for position in range(1, m):
        work["image_scan_comparisons"] += 1
        image, j = current[position]
        before, i = current[position - 1]
        if image == before and (chosen is None or j < chosen[1]):
            chosen = (i, j)
    assert work["sort_comparisons"] <= plan["sort_comparison_bound"]
    assert work["sort_moves"] <= plan["sort_move_bound"]
    if chosen is None:
        return finish("miss", reason="no_image_collision")
    i, j = chosen
    assert i < j and out["samples"][i]["image"] == out["samples"][j]["image"]
    numerator, denominator = out["samples"][i]["value"], out["samples"][j]["value"]
    inverse = pow(denominator, -1, N)
    work["modular_inversions"] += 1
    h = numerator * inverse % N
    work["ratio_multiplications"] += 1
    out["collision"] = dict(indices=[i, j], image=out["samples"][i]["image"],
                            numerator=numerator, denominator=denominator,
                            denominator_inverse=inverse, ratio=h)
    if power(h, E) != 1:
        raise AssertionError("collision ratio failed known annihilator check")
    twos = (E & -E).bit_length() - 1
    odd = E >> twos
    z = power(h, odd)
    readout = dict(mode="halving_only", odd_part=odd, twos=twos,
                   initial=z, squarings=0)
    out["readout"] = readout
    if z == 1:
        return finish("miss", reason="odd_part_identity")
    for _ in range(twos):
        previous, z = z, z * z % N
        work["halving_squarings"] += 1
        readout["squarings"] += 1
        if z == 1:
            g = common(previous - 1)
            readout.update(previous=previous, terminal=z, gcd=g)
            if 1 < g < N:
                return finish("factor", factor=g, reason="kernel_halving")
            return finish("miss", reason="halving_miss")
    raise AssertionError("known annihilator did not reach identity")


def _first_collision(images):
    for j in range(len(images)):
        for i in range(j):
            if images[i] == images[j]:
                return i, j
    return None


def _literal_halving(N, E, h):
    odd = E
    while odd % 2 == 0:
        odd //= 2
    z = pow(h, odd, N)
    if z == 1:
        return False
    while True:
        next_z = pow(z, 2, N)
        if next_z == 1:
            return 1 < gcd(z - 1, N) < N
        z = next_z


def exact_law(p, q, E, m, *, max_tuples=100_000):
    """Supplied primes are diagnostic only; enumerate independent unit lifts."""
    for name, value in (("p", p), ("q", q), ("E", E), ("m", m)):
        _int(value, name, 1)
    _int(max_tuples, "max_tuples")
    N = p * q
    if N > 10_000 or m > 8:
        raise ValueError("diagnostic domain cap before enumeration")
    if not (3 <= p < q and p % 2 and q % 2 and E % 2 == 0):
        raise ValueError("diagnostic requires distinct odd primes and even E")
    if any(any(r % d == 0 for d in range(2, isqrt(r) + 1)) for r in (p, q)):
        raise ValueError("diagnostic factors must be prime")
    units = [x for x in range(1, N) if gcd(x, N) == 1]
    if len(units) ** m > max_tuples:
        raise ValueError("diagnostic tuple cap")
    images = {u: pow(u, E, N) for u in units}
    kernel = [u for u in units if images[u] == 1]
    K = len(set(images.values()))
    gp, gq = gcd(E, p - 1), gcd(E, q - 1)
    alpha, beta = (gp & -gp).bit_length() - 1, (gq & -gq).bit_length() - 1
    gamma = Fraction(4 ** min(alpha, beta) + 2, 3 * 2 ** (alpha + beta))
    distinct = prod((Fraction(K - j, K) for j in range(m)), start=Fraction(1)) if m <= K else Fraction(0)
    collision = 1 - distinct
    successes, collisions, hist = 0, 0, defaultdict(Counter)
    for xs in product(units, repeat=m):
        ys = tuple(images[x] for x in xs)
        chosen = _first_collision(ys)
        if chosen is None:
            continue
        i, j = chosen
        h = xs[i] * pow(xs[j], -1, N) % N
        hist[ys][h] += 1
        collisions += 1
        successes += _literal_halving(N, E, h)
    for counts in hist.values():
        assert set(counts) == set(kernel)
        assert set(counts.values()) == {len(kernel) ** (m - 1)}
    total = len(units) ** m
    assert Fraction(collisions, total) == collision
    assert Fraction(successes, total) == (1 - gamma) * collision
    kernel_successes = sum(_literal_halving(N, E, h) for h in kernel)
    assert Fraction(kernel_successes, len(kernel)) == 1 - gamma
    w = Fraction(len(units), N - 1)
    return dict(p=p, q=q, N=N, E=E, m=m, group_size=len(units),
                image_size=K, kernel_size=len(kernel), local_kernel_sizes=[gp, gq],
                local_kernel_two_depths=[alpha, beta], kernel=kernel,
                kernel_halving_successes=kernel_successes,
                gamma=_fraction(gamma), collision_probability=_fraction(collision),
                factor_probability=_fraction((1 - gamma) * collision),
                raw_factor_probability=_fraction(1 - w ** m + w ** m * (1 - gamma) * collision),
                enumerated_tuples=total, collision_tuples=collisions,
                factor_tuples=successes, conditioned_image_tuples=len(hist),
                equal_count_per_ratio_per_image_tuple=len(kernel) ** (m - 1))


def checks():
    models = [exact_law(*params) for params in
              ((3, 5, 2, 3), (3, 5, 8, 3), (3, 7, 2, 3),
               (5, 7, 2, 3), (5, 11, 6, 2), (7, 11, 10, 2),
               (5, 13, 12, 2), (7, 13, 6, 2))]
    public = []
    for N, E, m in ((15, 2, 3), (35, 2, 4), (77, 10, 4), (65, 12, 3)):
        for seed in (0, 1, 2):
            public.append(dict(seed=seed, result=image_collision_pool(N, E, m, seed=seed)))
    scripts = []
    for name, N, E, xs in (
        ("same_unit_retained", 15, 2, [2, 2]),
        ("kernel_factor", 15, 2, [2, 7]),
        ("kernel_halving_miss", 15, 2, [2, 13]),
        ("no_collision", 35, 2, [1, 2, 3]),
        ("raw_factor", 35, 2, [2, 5, 3]),
        ("odd_kernel_gain_deliberately_not_used", 77, 10, [1, 36]),
    ):
        scripts.append(dict(name=name, draws=xs,
                            result=image_collision_pool(N, E, len(xs), draws=xs)))
    assert scripts[-1]["result"]["reason"] == "odd_part_identity"
    assert 1 < gcd(scripts[-1]["result"]["collision"]["ratio"] - 1, 77) < 77
    for wrapper in public + scripts:
        result = wrapper["result"]
        N, E = result["N"], result["E"]
        if result["status"] == "factor":
            assert 1 < result["factor"] < N and N % result["factor"] == 0
        if result.get("reason") == "raw_nonunit":
            assert gcd(result["samples"][-1]["value"], N) == result["factor"]
            continue
        images = [pow(row["value"], E, N) for row in result["samples"]]
        chosen = _first_collision(images)
        assert result["sorted_indices"] == sorted(range(result["m"]), key=lambda j: (images[j], j))
        if chosen is None:
            assert result["reason"] == "no_image_collision"
        else:
            assert tuple(result["collision"]["indices"]) == chosen
            h = result["collision"]["ratio"]
            assert pow(h, E, N) == 1
            assert (result["status"] == "factor") == _literal_halving(N, E, h)
        assert result["work"]["modular_power_exponent_bits"] <= result["plan"]["power_exponent_bit_bound"]
    # Every raw tuple is enumerated for two small actual modular models.
    raw = []
    for p, q, E, m in ((3, 5, 2, 2), (3, 7, 2, 2)):
        N = p * q
        factor_count = 0
        for xs in product(range(1, N), repeat=m):
            result = image_collision_pool(N, E, m, draws=list(xs))
            factor_count += result["status"] == "factor"
            if "collision" in result:
                assert tuple(result["collision"]["indices"]) == _first_collision([pow(x, E, N) for x in xs])
        law = exact_law(p, q, E, m)
        assert _fraction(Fraction(factor_count, (N - 1) ** m)) == law["raw_factor_probability"]
        raw.append(dict(law=law, raw_tuples=(N - 1) ** m, factors=factor_count))
    # Unit-aware selection can destroy the uniform-fiber conclusion.
    # For C2 -> {0}, three samples always contain an equal ORIGINAL pair.
    bad_hist = Counter()
    for xs in product(range(2), repeat=3):
        pair = next((i, j) for j in range(3) for i in range(j) if xs[i] == xs[j])
        bad_hist[(xs[pair[0]] - xs[pair[1]]) % 2] += 1
    assert bad_hist == {0: 8}
    caps = []
    for key, value in (("max_samples", 1), ("max_modulus_bits", 3),
                       ("max_exponent_bits", 1), ("max_power_bit_work", 1),
                       ("max_storage_bits", 1)):
        result = image_collision_pool(77, 10, 4, seed=0, **{key: value})
        assert result["status"] == "resource_limit" and not any(result["work"].values())
        caps.append(dict(cap={key: value}, result=result))
    size_checks = []
    for U in (1, 2, 3, 10, 100, 10 ** 6):
        m = pool_size(U)
        assert m * (m - 1) >= 2 * U
        size_checks.append(dict(image_upper_bound=U, samples=m,
                                collision_numerator=m * (m - 1)))
    return dict(all_passed=True, exact_unit_laws=models, seeded_runs=public,
                scripted_controls=scripts, exact_raw_laws=raw,
                forbidden_selector_control=dict(group="C2", samples=3,
                    selector="first equal original values", ratio_counts=dict(bad_hist)),
                resource_records=caps, sample_size_controls=size_checks,
                scope="Exact bounded laws and retained seeds; no general small-image promise proved.")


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
    result = checks() if args.mode == "check" else image_collision_pool(args.N, args.E, args.m, seed=args.seed)
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    if args.mode == "check":
        print(json.dumps(dict(all_passed=True, exact_unit_models=len(result["exact_unit_laws"]),
                              unit_tuples=sum(row["enumerated_tuples"] for row in result["exact_unit_laws"]),
                              raw_tuples=sum(row["raw_tuples"] for row in result["exact_raw_laws"]),
                              seeded_runs=len(result["seeded_runs"]))))
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
