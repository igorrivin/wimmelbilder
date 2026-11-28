#!/usr/bin/env python3
"""Declared literal verification of the per-origin conjugated reference."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import random
from time import perf_counter

import translated_inverse_reference as producer


HERE = Path(__file__).resolve().parent


def declaration():
    names = ("translated_inverse_reference.py", "check_translated_inverse_reference.py",
             "inverse_dyadic_cancellation.py")
    return {
        "schema": "translated-inverse-reference-declaration-v1",
        "source_sha256": {name: sha256((HERE/name).read_bytes()).hexdigest() for name in names},
        "exhaustive": "Widths1..3, every odd numerator, even origin, and two ordinary intervals",
        "random": {"seed": 982451653, "widths": list(range(4, 10)), "per_width": 96},
        "caps": "N1,m8,I[1,100),J[150,230),origin6; node0..16,residual0..32; word/input caps",
        "policy": "No matched-ancestor shortcut; exact half-turn root plus residual XOR obligations",
        "prior_producer_calls": 0,
        "scope": "Generic literal parity and score reference; no factor fixtures or large acquisitions",
    }


def run(declared):
    if declared != declaration():
        raise ValueError("declaration/source drift")
    stats = Counter()
    cases = sha256()
    maps, roots = {}, {}

    def inverse_map(N, m):
        M = 1 << m
        key = (N % M, m)
        if key not in maps:
            maps[key] = {a: N*pow(a, -1, M) % M for a in range(1, M, 2)}
            stats["reference_inverse_values"] += M//2
        return maps[key]

    def square_roots(t, m):
        M = 1 << m
        key = (t % M, m)
        if key not in roots:
            roots[key] = [a for a in range(1, M, 2) if a*a % M == t % M]
            stats["reference_root_candidates"] += M//2
        return roots[key]

    def literal(N, m, left, right):
        f = inverse_map(N, m)
        words = range(left[0] | 1, left[1], 2)
        answer = sum(right[0] <= f[a] < right[1] for a in words) % 2
        stats["literal_rectangle_queries"] += 1
        return answer

    def check(N, m, left, right, v):
        out = producer.decompose_translated(N, m, left, right, v)
        stats["producer_calls"] += 1
        assert out["status"] == "complete"
        answer = out["constant_parity"]
        scores = {r: 0 for r in range(1, m)}
        for term in out["root_terms"]:
            M = 1 << term["bits"]
            vsmall = v % M
            assert term["translation"] == vsmall and term["target"] == (N+M//2) % M
            selected = 0
            for a in square_roots(term["target"], term["bits"]):
                x = (a-vsmall) % M
                selected += any(lo <= (x-1)//2 < hi for lo, hi in term["source_indices"])
            answer ^= selected % 2
            stats["root_obligations_checked"] += 1
        for term in out["residual_rectangles"]:
            k = term["bits"]
            M = 1 << k
            I = set(range(term["incoming"][0] | 1, term["incoming"][1], 2))
            J = set(range(term["target"][0] | 1, term["target"][1], 2))
            L = min(1 << ((k+1)//2-1), len(I), len(J))
            catalog = {"identity": 1, "negative": M-1,
                       "half_turn": 1+M//2, "negative_half_turn": M//2-1}
            Ds = {name: len(I ^ {u*b % M for b in J}) for name, u in catalog.items()}
            assert term["chart_leaf_bound"] == L and term["boundary_sizes"] == Ds
            score = 1+min(L, *Ds.values())
            assert term["score"] == score
            scores[k-1] += score
            answer ^= literal(N, k, term["incoming"], term["target"])
            stats["residual_obligations_checked"] += 1
        assert scores == out["level_scores"] and sum(scores.values()) == out["total_score"]
        assert answer == literal(N, m, left, right)
        by_depth = Counter(m-row["bits"] for row in out["trace"] if row["decision"] == "split")
        assert max(by_depth.values(), default=0) <= 2
        assert len(out["trace"]) <= 4*m+1
        assert out["work"]["root_calls"] == out["work"]["residual_calls"] == 0
        stats["complete_parity_checks"] += 1
        cases.update(json.dumps([N, m, left, right, v, answer, scores], sort_keys=True).encode())

    for m in range(1, 4):
        M = 1 << m
        intervals = [(a, b) for a in range(M+1) for b in range(a, M+1)]
        for N in range(1, M, 2):
            for v in range(0, M, 2):
                for left in intervals:
                    for right in intervals:
                        check(N, m, left, right, v)
    rng = random.Random(declared["random"]["seed"])
    for m in declared["random"]["widths"]:
        M = 1 << m
        for _ in range(declared["random"]["per_width"]):
            N = 2*rng.randrange(-M, M)+1
            v = 2*rng.randrange(-M, M)
            left = tuple(sorted((rng.randrange(M+1), rng.randrange(M+1))))
            right = tuple(sorted((rng.randrange(M+1), rng.randrange(M+1))))
            check(N, m, left, right, v)
    cap_records = []
    cap_cases = [(name, value) for name, upto in (("max_nodes", 17), ("max_residuals", 33))
                 for value in range(upto)] + [("max_word_bits", 7), ("max_input_bits", 7)]
    for name, value in cap_cases:
        out = producer.decompose_translated(1, 8, (1, 100), (150, 230), 6, caps={name: value})
        stats["producer_calls"] += 1
        if out["status"] == "resource_limit":
            assert "constant_parity" not in out and "total_score" not in out
            stats["resource_exits"] += 1
        else:
            assert name in ("max_nodes", "max_residuals")
            assert out["work"]["nodes"] <= out["caps"]["max_nodes"]
            assert out["work"]["residual_rectangles"] <= out["caps"]["max_residuals"]
        cap_records.append({"name": name, "value": value, "status": out["status"],
                            "reason": out.get("reason")})
    return {"schema": "translated-inverse-reference-checks-v1", "all_passed": True,
            "declaration": declared, "counts": dict(stats), "case_digest": cases.hexdigest(),
            "caps": cap_records, "scope": "Generic finite reference controls; no large or factor runs"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--declare", action="store_true")
    parser.add_argument("--declaration", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.declare:
        result = declaration()
    else:
        if args.declaration is None:
            parser.error("--declaration required")
        started = perf_counter()
        result = run(json.loads(args.declaration.read_text()))
        result["wall_seconds"] = perf_counter()-started
        result["declaration_sha256"] = sha256(args.declaration.read_bytes()).hexdigest()
        print(json.dumps({"all_passed": True, "counts": result["counts"]}))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
