#!/usr/bin/env python3
"""Audit saved inverse-interval factor runs without importing any producer.

Reference query counts use public literal divisibility in the nonwrapping
box. This checks the saved readout and ledger, not every chart arithmetic
operation; the chart has a separate independent audit.
"""

import argparse
from collections import Counter
import hashlib
import json
from math import isqrt
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prime_by_trial_division(p, totals):
    assert p >= 2
    for d in range(2, isqrt(p) + 1):
        totals["prime_check_divisions"] += 1
        if p % d == 0:
            return False
    return True


def audit_run(run, caps, totals, *, expected_factor):
    N = run["N"]
    n = N.bit_length()
    assert run["input_bits"] == n and run["caps"] == caps
    assert N >= 3 and N % 2 == 1 and n <= caps["max_input_bits"]
    charges = 8 * (n + 1) ** 3
    wrapper_charges = charges
    nodes = trace_records = queries = 0
    lo, hi = 2, isqrt(N) + 1
    assert isqrt(N) ** 2 != N
    m = n + (n + 1) // 2
    modulus = 1 << m
    if run["queries"] or run["status"] == "factor":
        assert run["modulus_bits"] == m
        assert run["initial_interval"] == [lo, hi] and run["target"] == [2, N]
    query_audits = []
    interrupted = False
    for position, record in enumerate(run["queries"]):
        assert not interrupted and hi - lo > 1
        assert charges <= caps["max_bit_work"]
        charges += 8 * (m + 1) ** 2
        wrapper_charges += 8 * (m + 1) ** 2
        assert charges <= caps["max_bit_work"]
        middle = (lo + hi) // 2
        assert record["before"] == [lo, hi]
        assert record["queried_interval"] == [lo, middle]
        answer = record["answer"]
        expected_caps = {
            "max_word_bits": m, "max_input_bits": max(n, m + 1),
            "max_nodes": max(0, caps["max_nodes"] - nodes),
            "max_trace_records": max(0, caps["max_trace_records"] - trace_records),
            "max_bit_work": max(0, caps["max_bit_work"] - charges),
        }
        assert answer["caps"] == expected_caps
        assert answer["work"]["nodes"] == len(answer["trace"])
        assert [row["id"] for row in answer["trace"]] == list(range(len(answer["trace"])))
        queries += 1
        nodes += answer["work"]["nodes"]
        trace_records += len(answer["trace"])
        charges += answer["work"]["bit_work"]
        totals["saved_chart_nodes"] += len(answer["trace"])
        if answer["status"] == "resource_limit":
            assert "count" not in answer and "parity" not in answer
            assert "after" not in record and position == len(run["queries"]) - 1
            assert run["status"] == "resource_limit" and run["reason"] == answer["reason"]
            interrupted = True
            query_audits.append({"before": [lo, hi], "status": "resource_limit",
                                 "reason": answer["reason"]})
            continue
        assert answer["status"] == "complete"
        assert N < modulus and (middle - 1) * (N - 1) < modulus
        expected = 0
        hits = []
        for a in range(lo | 1, middle, 2):
            b, remainder = divmod(N, a)
            totals["literal_query_divisions"] += 1
            if remainder == 0 and 2 <= b < N:
                expected += 1
                hits.append(a)
        assert answer["count"] == expected and answer["parity"] == expected % 2
        assert expected in (0, 1)
        assert all(row["decision"] != "incomplete" for row in answer["trace"])
        assert sum(row["count"] for row in answer["trace"]
                   if row["decision"] != "split") == expected
        assert len(answer["trace"]) == 2 * answer["work"]["splits"] + 1
        assert nodes <= caps["max_nodes"] and trace_records <= caps["max_trace_records"]
        assert charges <= caps["max_bit_work"]
        query_audits.append({"before": [lo, hi], "queried_interval": [lo, middle],
                             "literal_count": expected, "literal_hits": hits,
                             "nodes": answer["work"]["nodes"],
                             "bit_work": answer["work"]["bit_work"]})
        if expected:
            hi = middle
        else:
            lo = middle
        assert record["after"] == [lo, hi]
        totals["complete_queries"] += 1
    if expected_factor:
        assert run["status"] == "factor" and not interrupted and hi - lo == 1
        charges += 4 * (n + 1) ** 2
        wrapper_charges += 4 * (n + 1) ** 2
        assert charges <= caps["max_bit_work"]
        b, remainder = divmod(N, lo)
        totals["final_divisions"] += 1
        assert remainder == 0 and 1 < lo < b < N
        assert run["factor"] == lo and run["cofactor"] == b
        assert run["final_interval"] == [lo, hi]
        assert prime_by_trial_division(lo, totals) and prime_by_trial_division(b, totals)
    else:
        assert run["status"] == "resource_limit"
        assert "factor" not in run and "cofactor" not in run
        assert "count" not in run and "parity" not in run
        if not interrupted:
            assert not run["queries"] and run["reason"] == "max_bit_work"
            assert charges > caps["max_bit_work"]
    expected_work = {"bit_work": charges, "wrapper_bit_work": wrapper_charges,
                     "nodes": nodes, "trace_records": trace_records, "queries": queries}
    assert run["work"] == expected_work
    return {"N": N, "input_bits": n, "status": run["status"],
            "queries": query_audits, "work": expected_work,
            "factor": run.get("factor"), "cofactor": run.get("cofactor")}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=Path, default=HERE / "results/inverse-interval-factor-runs.json")
    parser.add_argument("--declaration", type=Path,
                        default=HERE / "results/inverse-interval-factor-declaration.json")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.perf_counter()
    saved = json.loads(args.runs.read_text())
    declaration = json.loads(args.declaration.read_text())
    assert saved["declaration"] == declaration
    assert saved["declaration_sha256"] == sha(args.declaration)
    for name, expected in declaration["source_sha256"].items():
        assert sha(HERE / name) == expected, name
    assert len(saved["runs"]) == len(declaration["models"]) == 10
    assert len(saved["controls"]) == len(declaration["controls"]) == 3
    totals = Counter()
    runs = []
    for run, model in zip(saved["runs"], declaration["models"]):
        assert run["N"] == model["N"]
        runs.append(audit_run(run, declaration["trial_caps"], totals, expected_factor=True))
    controls = []
    for run, control in zip(saved["controls"], declaration["controls"]):
        assert run["N"] == control["N"]
        caps = dict(declaration["trial_caps"], **control["caps"])
        controls.append(audit_run(run, caps, totals, expected_factor=False))
    output = {
        "all_passed": True, "auditor_sha256": sha(Path(__file__).resolve()),
        "runs_sha256": sha(args.runs), "declaration_sha256": sha(args.declaration),
        "producer_source_sha256": declaration["source_sha256"],
        "totals": dict(totals), "runs": runs, "controls": controls,
        "wall_seconds": time.perf_counter() - start,
        "scope": "No producer imports/calls. Literal nonwrapping divisibility counts, decisions, final prime factors, source bindings and shared work ledger. Chart arithmetic has a separate audit.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"all_passed": True, "totals": dict(totals),
                      "wall_seconds": output["wall_seconds"]}))


if __name__ == "__main__":
    main()
