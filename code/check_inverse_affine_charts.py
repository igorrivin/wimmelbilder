#!/usr/bin/env python3
"""Predetermined bounded controls for inverse_affine_charts (no fixtures)."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import time

import inverse_affine_charts as producer


HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def literal(N, m, incoming, target):
    modulus = 1 << m
    return sum(target[0] <= (N * pow(a, -1, modulus)) % modulus < target[1]
               for a in range(*incoming) if a & 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    bindings = {name: digest(HERE / name) for name in
                ("inverse_affine_charts.py", "carry_interval_counts.py",
                 "check_inverse_affine_charts.py")}
    declaration = {
        "source_sha256": bindings,
        "caps": producer.DEFAULT_CAPS,
        "exhaustive": "m=1..3; every odd N mod2^m; every two half-open intervals",
        "grid": "m=4; every odd N; endpoints 0,1,2,4,8,12,15,16",
        "random": {"seed": 104729, "m_range": [5, 10], "cases_per_m": 64},
        "worst_case": "N=1, I=J=[0,2^(m-1)), m=4..16",
        "large": "m=2048,4096; N=2^m-159; full/half image aggregations; no factor fixtures",
        "caps_controls": "m=8 half/half; bit budgets0..255 and every97 through completion; node/trace0..20; one2048bit31-node cap",
        "development": "four prior smoke count calls only: (m,N)=(4,1),(8,77),(1,1),(5,3); one py_compile",
        "scope": "exact inverse congruence counts; no public factor readout or success-rate claim",
    }
    args.declaration.parent.mkdir(parents=True, exist_ok=True)
    args.declaration.write_text(json.dumps(declaration, indent=2) + "\n")
    started = time.perf_counter()
    decisions = Counter()
    totals = Counter()
    case_digest = hashlib.sha256()

    def check(N, m, incoming, target, category):
        result = producer.count_inverse_intervals(N, m, incoming, target)
        expected = literal(N, m, incoming, target)
        assert result["status"] == "complete", (N, m, incoming, target, result)
        assert result["count"] == expected and result["parity"] == expected % 2
        totals[category] += 1
        totals["literal_odd_words"] += sum(1 for a in range(*incoming) if a & 1)
        decisions.update(node["decision"] for node in result["trace"])
        case_digest.update(json.dumps([N, m, incoming, target, expected]).encode())
        return result

    for m in range(1, 4):
        modulus = 1 << m
        intervals = [(lo, hi) for lo in range(modulus + 1)
                     for hi in range(lo, modulus + 1)]
        for N in range(1, modulus, 2):
            for incoming in intervals:
                for target in intervals:
                    check(N, m, incoming, target, "exhaustive_cases")
    endpoints = (0, 1, 2, 4, 8, 12, 15, 16)
    intervals = [(lo, hi) for lo in endpoints for hi in endpoints if lo <= hi]
    for N in range(1, 16, 2):
        for incoming in intervals:
            for target in intervals:
                check(N, 4, incoming, target, "grid_cases")
    rng = random.Random(104729)
    for m in range(5, 11):
        modulus = 1 << m
        for _ in range(64):
            N = 2 * rng.randrange(-2 * modulus, 2 * modulus) + 1
            incoming = tuple(sorted((rng.randrange(modulus + 1), rng.randrange(modulus + 1))))
            target = tuple(sorted((rng.randrange(modulus + 1), rng.randrange(modulus + 1))))
            check(N, m, incoming, target, "random_cases")

    worst = []
    for m in range(4, 17):
        result = check(1, m, (0, 1 << (m - 1)), (0, 1 << (m - 1)), "worst_cases")
        expected_leaves = 1 << ((m + 1) // 2 - 1)
        assert result["work"]["affine_leaves"] == expected_leaves
        assert result["work"]["nodes"] == 2 * expected_leaves - 1
        worst.append({"m": m, "count": result["count"], "work": result["work"]})

    large = []
    for m in (2048, 4096):
        modulus = 1 << m
        half = (modulus // 4, 3 * modulus // 4)
        for incoming, target in (((0, modulus), half), (half, (0, modulus))):
            start = time.perf_counter()
            result = producer.count_inverse_intervals(modulus - 159, m, incoming, target)
            assert result["status"] == "complete" and result["count"] == modulus // 4
            assert result["work"]["nodes"] == 1
            large.append({"m": m, "incoming": incoming, "target": target,
                          "N": modulus - 159, "count": result["count"],
                          "work": result["work"], "wall_seconds": time.perf_counter() - start})

    base = producer.count_inverse_intervals(3, 8, (0, 128), (0, 128))
    cap_records = []
    budgets = sorted(set(range(256)) | set(range(0, base["work"]["bit_work"] + 98, 97)))
    for budget in budgets:
        result = producer.count_inverse_intervals(3, 8, (0, 128), (0, 128),
                                                  caps={"max_bit_work": budget})
        if result["status"] == "resource_limit":
            assert "count" not in result and "parity" not in result
        else:
            assert result["count"] == base["count"]
        cap_records.append({"cap": "max_bit_work", "value": budget,
                            "status": result["status"], "reason": result.get("reason"),
                            "nodes": result["work"]["nodes"]})
    for cap in ("max_nodes", "max_trace_records"):
        for budget in range(21):
            result = producer.count_inverse_intervals(3, 8, (0, 128), (0, 128), caps={cap: budget})
            if result["status"] == "resource_limit":
                assert "count" not in result and "parity" not in result
            else:
                assert result["count"] == base["count"]
            cap_records.append({"cap": cap, "value": budget, "status": result["status"],
                                "reason": result.get("reason"), "nodes": result["work"]["nodes"]})
    m = 2048
    result = producer.count_inverse_intervals(1, m, (0, 1 << (m - 1)),
                                              (0, 1 << (m - 1)), caps={"max_nodes": 31})
    assert result["status"] == "resource_limit" and "count" not in result
    cap_records.append({"cap": "large_max_nodes", "value": 31, "status": result["status"],
                        "reason": result["reason"], "work": result["work"]})
    invalid = [(2, 4, (0, 16), (0, 16)), (1, 0, (0, 1), (0, 1)),
               (1, 4, (-1, 8), (0, 16)), (1, 4, (0, 17), (0, 16))]
    for case in invalid:
        try:
            producer.count_inverse_intervals(*case)
        except ValueError:
            pass
        else:
            raise AssertionError(case)
    output = {"all_passed": True, "source_sha256": bindings,
              "declaration_sha256": digest(args.declaration), "cases": dict(totals),
              "decision_histogram": dict(decisions), "case_digest": case_digest.hexdigest(),
              "worst_case": worst, "large_aggregations": large,
              "cap_controls": cap_records, "invalid_controls": len(invalid),
              "wall_seconds": time.perf_counter() - started}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"all_passed": True, "cases": dict(totals),
                      "caps": len(cap_records), "wall_seconds": output["wall_seconds"]}))


if __name__ == "__main__":
    main()
