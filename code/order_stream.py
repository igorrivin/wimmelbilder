#!/usr/bin/env python3
"""Self-contained geometric-support and modular-stream experiment.

    python code/order_stream.py smoke
    python code/order_stream.py check-fixtures
    python code/order_stream.py large --bits 4096 --recipe geometric61 --draws 1

Smoke tests need only Python's standard library. Large streaming runs require
python-flint; the program refuses a silent slow fallback for those runs.
No function used to compile a source or run a stream receives a factor of N.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import sys
from time import perf_counter

HERE = Path(__file__).resolve().parent
RECIPES = {
    "geometric15": (15, 0),
    "translated3x5": (3, 5),
    "geometric61": (61, 0),
}


def native_type(required: bool = False):
    try:
        import flint
    except ImportError:
        if required:
            raise RuntimeError("Large mode requires python-flint; install it before running this mode.")
        return int, {"backend": "python-int", "python": sys.version.split()[0]}
    return flint.fmpz, {
        "backend": "python-flint", "python": sys.version.split()[0],
        "python_flint": flint.__version__,
        "flint": getattr(flint, "__FLINT_VERSION__", None),
    }


def integer_digest(value: int) -> str:
    """Same hexadecimal convention as the historical experiment."""
    return sha256(format(int(value), "x").encode()).hexdigest()


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 requires a positive integer")
    return (value & -value).bit_length() - 1


def support_update(S: int, Z: int, *, max_bits: int = 4096) -> dict:
    """Discard all prime support of Z already represented in positive S.

    L=bit_length(Z) exceeds every prime valuation in Z. Hence gcd(Z,S^L)
    contains the entire Z-primary part at every prime dividing S.
    """
    if any(type(x) is not int for x in (S, Z, max_bits)) or min(S, Z) < 1 or max_bits < 1:
        raise ValueError("Positive integer support, sample and bit cap required")
    if max(S.bit_length(), Z.bit_length()) > max_bits:
        return {"status": "resource_limit", "resource": "support_input_bits"}
    overlap = gcd(Z, pow(S, Z.bit_length(), Z))
    new_part = Z // overlap
    # This is an actual second gcd operation, not a presumed invariant.
    if gcd(S, new_part) != 1:
        raise AssertionError("Support removal failed")
    if S.bit_length() + new_part.bit_length() > max_bits + 1:
        return {"status": "resource_limit", "resource": "support_output_bits"}
    new_support = S * new_part
    if new_support.bit_length() > max_bits:
        return {"status": "resource_limit", "resource": "support_output_bits"}
    return {"status": "ready", "old_support": S, "sample": Z,
            "overlap": overlap, "new_part": new_part, "new_support": new_support}


def compile_source(N: int, recipe: str, *, max_input_bits: int = 4096,
                   max_candidates: int = 128, max_support_bits: int = 4096) -> dict:
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError("Odd N>=3 required")
    if recipe not in RECIPES:
        raise ValueError("Unknown declared recipe")
    if min(max_input_bits, max_candidates, max_support_bits) < 0:
        raise ValueError("Nonnegative caps required")
    A, B = RECIPES[recipe]
    count = 1 + A + (A - 1) * B
    if N.bit_length() > max_input_bits or count > max_candidates:
        return {"status": "resource_limit", "resource": "input_or_candidate_cap", "values": []}
    start = perf_counter()
    values = [2]
    outer = []
    power = 1
    for _ in range(A):
        power *= 2
        outer.append(power - 1)
        values.append(power - 1)
    for q in outer if B else []:
        if q == 1:  # Its integer-zero differences are not source values.
            continue
        power = 1
        for _ in range(B):
            power *= q
            values.append(power - 1)
    assert len(values) == count and all(Z > 0 for Z in values)
    S, factor = 1, None
    seen = {1}
    rows, updates = [], []
    for Z in values:
        g = gcd(Z, N)
        rows.append({"value": Z, "gcd": g, "duplicate": Z in seen})
        if 1 < g < N and factor is None:
            factor = g
        if Z not in seen:
            update = support_update(S, Z, max_bits=max_support_bits)
            if update["status"] != "ready":
                return {"status": "resource_limit", "resource": update["resource"],
                        "values": rows, "updates": updates}
            updates.append(update)
            S = update["new_support"]
            seen.add(Z)
    return {"status": "compiled", "recipe": recipe, "support": S,
            "support_bits": S.bit_length(), "factor": factor, "values": rows,
            "updates": updates, "seconds": perf_counter() - start,
            "work": {"chain_products": A + (A - 1) * B,
                     "subtractions": A + (A - 1) * B,
                     "candidate_gcds": len(values), "support_gcds": 2 * len(updates),
                     "support_modular_powers": len(updates),
                     "support_divisions": len(updates), "support_products": len(updates)}}


def halve_known_relation(N: int, u: int, S: int, j: int, scalar_type=int) -> dict:
    """Precondition: u^((N-1)S^j)=1 mod N. No order/factor is supplied."""
    start = perf_counter()
    a, b = v2(N - 1), v2(S)
    depth = a + j * b
    before = perf_counter()
    odd = scalar_type((N - 1) >> a) * scalar_type(S >> b) ** j
    build_seconds = perf_counter() - before
    x = pow(scalar_type(u), odd, scalar_type(N))
    initial = int(x)
    squares, factor, g = 0, None, None
    if x != 1:
        for _ in range(depth):
            y = x * x % N
            squares += 1
            if y == 1:
                g = gcd(int(x) - 1, N)
                if 1 < g < N:
                    factor = g
                break
            x = y
        else:
            raise AssertionError("The supplied exponent was not an annihilator")
    return {"factor": factor, "two_depth": depth, "initial_residue": initial,
            "last_square_input": int(x), "gcd": g, "modular_powers": 1,
            "modular_squares": squares, "gcd_calls": int(g is not None),
            "odd_exponent_materialized": True, "odd_exponent_bits": odd.bit_length(),
            "odd_exponent_build_seconds": build_seconds, "seconds": perf_counter() - start}


def order_stream(N: int, u: int, S: int, *, scalar_type=int, steps: int | None = None,
                 stop_early: bool = True, checkpoint_stride: int = 128,
                 max_bits: int = 4096, max_seconds: float = 120) -> dict:
    if any(type(x) is not int for x in (N, u, S)) or N < 3 or N % 2 == 0 or not 1 <= u < N or S < 1:
        raise ValueError("Odd N, canonical source and positive support required")
    n = N.bit_length()
    limit = n if steps is None else steps
    if type(limit) is not int or limit < 0 or checkpoint_stride < 1:
        raise ValueError("Nonnegative step cap and positive checkpoint stride required")
    out = {"N": N, "source": u, "support": S, "required_steps": n, "step_cap": limit,
           "iterations": 0, "initial_modular_powers": 0, "stream_modular_powers": 0,
           "gcd_calls": 0, "factor": None, "checkpoints": [], "halving": None,
           "final_exponent_materialized": False}
    if max(n, S.bit_length()) > max_bits:
        return dict(out, status="resource_limit", resource="input_bits", seconds=0)
    start = perf_counter()
    g = gcd(u, N)
    out.update(raw_gcd=g, gcd_calls=1)
    if g > 1:
        return dict(out, status="factor", route="raw_gcd", factor=g, seconds=perf_counter() - start)
    modulus, exponent = scalar_type(N), scalar_type(S)
    x = pow(scalar_type(u), scalar_type(N - 1), modulus)
    out["initial_modular_powers"] = 1
    trace, first_event = sha256(), None
    for j in range(min(limit, n) + 1):
        if j:
            if perf_counter() - start > max_seconds:
                out.update(status="resource_limit", resource="elapsed_between_powers")
                break
            x = pow(x, exponent, modulus)
            out["iterations"] = j
            out["stream_modular_powers"] += 1
        g = gcd(int(x) - 1, N)
        out["gcd_calls"] += 1
        trace.update((str(j) + ":" + format(int(x), "x") + ":" + str(g) + "\n").encode())
        if j % checkpoint_stride == 0 or j == min(limit, n) or g != 1:
            out["checkpoints"].append({"index": j, "residue": int(x), "gcd": g})
        if g != 1 and first_event is None:
            first_event = {"index": j, "gcd": g}
            if g < N:
                out.update(factor=g, route="stream_gcd")
            else:
                out["halving"] = halve_known_relation(N, u, S, j, scalar_type)
                out.update(factor=out["halving"]["factor"], route="first_global_halving")
            if stop_early:
                out["status"] = "factor" if out["factor"] else "global_halving_miss"
                break
    else:
        out["status"] = "factor" if out["factor"] else ("saturated_miss" if limit >= n else "iteration_cap")
    out.update(first_nonunit_event=first_event, last_residue=int(x),
               trace_sha256=trace.hexdigest(), seconds=perf_counter() - start,
               completed_saturation=out["iterations"] == n)
    if out["factor"] is not None:
        assert 1 < out["factor"] < N and N % out["factor"] == 0
    return out


def final_power(N: int, u: int, S: int, scalar_type=int, max_exponent_bits: int = 5_000_000) -> dict:
    bound = N.bit_length() * (1 + S.bit_length())
    if bound > max_exponent_bits:
        return {"status": "resource_limit", "resource": "final_exponent_bits", "bound": bound}
    start = perf_counter()
    E = scalar_type(N - 1) * scalar_type(S) ** N.bit_length()
    build = perf_counter() - start
    before = perf_counter()
    residue = pow(scalar_type(u), E, scalar_type(N))
    power_seconds = perf_counter() - before
    g = gcd(int(residue) - 1, N)
    halving = halve_known_relation(N, u, S, N.bit_length(), scalar_type) if g == N else None
    factor = g if 1 < g < N else (halving["factor"] if halving else None)
    return {"status": "checked", "final_exponent_materialized": True,
            "exponent_bits": E.bit_length(), "exponent_bit_bound": bound,
            "exponent_sha256": integer_digest(E), "residue": int(residue), "gcd": g,
            "factor": factor, "halving": halving, "exponent_build_seconds": build,
            "modular_power_seconds": power_seconds, "seconds": perf_counter() - start}


def diagnostic_probability(p: int, q: int, S: int) -> dict:
    """Known factors are diagnostic inputs here, never stream inputs."""
    N, n = p * q, (p * q).bit_length()
    initial = [(r - 1) // gcd(r - 1, N - 1) for r in (p, q)]
    H = [h // gcd(h, pow(S, n, h)) for h in initial]
    eta = Fraction(H[0] + H[1] - 1, H[0] * H[1])
    nu = Fraction(p + q - 2, N - 1)
    bound = nu + (1 - nu) * eta
    k = bound.denominator.bit_length() - bound.numerator.bit_length()
    if bound.numerator << k > bound.denominator:
        k -= 1
    return {"diagnostic_factors_used": True, "initial_image_orders": initial,
            "final_image_orders": H, "final_image_order_bits": [h.bit_length() for h in H],
            "unit_acquisition_upper": [eta.numerator, eta.denominator],
            "raw_success_upper": [bound.numerator, bound.denominator],
            "raw_upper_at_most_two_to_minus": k}


def verify_fixture_certificates(fixture: dict) -> dict:
    """Verify short Proth/Pocklington certificates, not primality heuristics."""
    scalar_type, backend = native_type()
    proved, tests = set(), 0
    for model in fixture["models"]:
        for c in model["prime_certificates"]:
            r, base = c["prime"], c["base"]
            if c["kind"] == "power_two":
                h, t = c["h"], c["t"]
                assert r == h * 2**t + 1 and h > 0 and h % 2 == 1 and h < 2**t
                assert pow(scalar_type(base), scalar_type((r - 1) // 2), scalar_type(r)) == r - 1
                tests += 1
            elif c["kind"] == "large_prime_divisor":
                f, cofactor = c["certified_divisor"], c["cofactor"]
                assert f in proved and r == f * cofactor + 1 and f * f > r
                assert pow(scalar_type(base), scalar_type(r - 1), scalar_type(r)) == 1
                assert gcd(int(pow(scalar_type(base), scalar_type(cofactor), scalar_type(r))) - 1, r) == 1
                tests += 2
            else:
                raise ValueError("Unsupported certificate")
            proved.add(r)
        p, q = model["diagnostic_factors"]
        assert p in proved and q in proved and p != q and p * q == model["N"]
        assert model["N"].bit_length() == model["bits"]
    return {"all_passed": True, "certificate_count": len(proved), "modular_power_checks": tests,
            "backend": backend, "factor_use": "fixture certification only"}


def smoke() -> dict:
    counts = Counter()
    for N in (9, 15, 35, 65, 77, 143, 225):
        for S in (2, 3, 6, 15):
            for u in range(1, N):
                stream = order_stream(N, u, S, checkpoint_stride=1)
                if gcd(u, N) > 1:
                    assert stream["factor"] == gcd(u, N)
                    counts["raw_gcd_checks"] += 1
                    continue
                fixed = final_power(N, u, S)
                if fixed["factor"] is not None:
                    assert stream["factor"] is not None
                for row in stream["checkpoints"]:
                    assert row["residue"] == pow(u, (N - 1) * S**row["index"], N)
                    counts["checkpoint_equalities"] += 1
                if stream["status"] == "global_halving_miss":
                    assert fixed["factor"] is None
                counts["unit_comparisons"] += 1
    for recipe, expected in (("geometric15", 74), ("translated3x5", 35), ("geometric61", 1158)):
        pool = compile_source(101, recipe)
        assert pool["status"] == "compiled" and pool["support_bits"] == expected
        counts["source_compilers"] += 1
    assert order_stream(77, 2, 6, steps=0)["status"] == "iteration_cap"
    assert order_stream(77, 2, 6, max_bits=1)["status"] == "resource_limit"
    assert final_power(77, 2, 6, max_exponent_bits=1)["status"] == "resource_limit"
    forced = order_stream(65, 2, 6, stop_early=False)
    assert forced["completed_saturation"] and forced["last_residue"] == pow(2, 64 * 6**7, 65)
    return {"all_passed": True, "backend": "python standard library", **counts,
            "cap_checks": 3, "forced_full_streams": 1}


def run_large(fixture: dict, historical: dict, bits: str, recipe: str,
              draws: int, compare_final: bool, steps: int | None) -> dict:
    scalar_type, backend = native_type(required=True)
    selected = [m for m in fixture["models"] if bits == "both" or str(m["bits"]) == bits]
    recipes = list(RECIPES) if recipe == "all" else [recipe]
    old = {(r["bits"], r["recipe"], d["seed"]): d for r in historical["runs"] for d in r["draws"]}
    rows = []
    for model in selected:
        N = model["N"]
        for name in recipes:
            pool = compile_source(N, name)
            assert pool["status"] == "compiled"
            for draw in model["raw_sources"][:draws]:
                if pool["factor"] is not None:
                    result = {"status": "factor", "route": "source_candidate", "factor": pool["factor"]}
                    comparison = None
                else:
                    result = order_stream(N, draw["source"], pool["support"], scalar_type=scalar_type, steps=steps)
                    comparison = final_power(N, draw["source"], pool["support"], scalar_type) if compare_final else None
                reference = old[(model["bits"], name, draw["seed"])]
                matches = None
                if result.get("completed_saturation"):
                    matches = all(result[key] == reference[key] for key in
                                  ("status", "iterations", "last_residue", "trace_sha256", "gcd_calls"))
                    assert matches
                    if comparison is not None:
                        assert comparison["residue"] == result["last_residue"]
                row = {"bits": model["bits"], "recipe": name, "seed": draw["seed"],
                       "source_pool": pool, "stream": result, "final_comparison": comparison,
                       "matches_historical_stream": matches}
                rows.append(row)
                print(json.dumps({"bits": model["bits"], "recipe": name, "seed": draw["seed"],
                                  "status": result["status"], "seconds": result.get("seconds"),
                                  "matches_historical_stream": matches}), file=sys.stderr, flush=True)
    return {"record_type": "new_portable_implementation_run", "all_checks_passed": True,
            "backend": backend, "fixture_provenance": fixture["provenance"], "runs": rows,
            "historical_timings_reused": False, "factors_used_by_stream": False}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("smoke", help="small, standard-library-only exact checks")
    sub.add_parser("check-fixtures", help="verify the constructed-input prime certificates")
    large = sub.add_parser("large", help="rerun actual large streams; requires python-flint")
    large.add_argument("--bits", choices=("2048", "4096", "both"), default="both")
    large.add_argument("--recipe", choices=tuple(RECIPES) + ("all",), default="all")
    large.add_argument("--draws", type=int, choices=(1, 2), default=2)
    large.add_argument("--compare-final", action="store_true", help="also materialize F and charge a final native power")
    large.add_argument("--steps", type=int, help="explicit incomplete-prefix cap; default is all bit_length(N) steps")
    large.add_argument("--output", type=Path, default=HERE / "results" / "orders-latest.json")
    args = parser.parse_args()
    if args.command in (None, "smoke"):
        print(json.dumps(smoke(), sort_keys=True))
        return
    fixture = json.loads((HERE / "fixtures" / "orders-inputs.json").read_text())
    if args.command == "check-fixtures":
        print(json.dumps(verify_fixture_certificates(fixture), sort_keys=True))
        return
    historical = json.loads((HERE / "results" / "orders-historical.json").read_text())
    result = run_large(fixture, historical, args.bits, args.recipe, args.draws, args.compare_final, args.steps)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_checks_passed": True, "runs": len(result["runs"]),
                      "output": str(args.output)}))


if __name__ == "__main__":
    main()
