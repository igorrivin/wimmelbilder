#!/usr/bin/env python3
"""Declared sparse carry-source traversals at two existing input sizes.

Only public N/length fields from the saved carry-column plans enter the
source builder. This does not evaluate a factor, solution, or parity.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from time import perf_counter

import carry_state_source as source

HERE = Path(__file__).resolve().parent
INPUT = HERE / "results" / "carry-column-large.json"
SCHEMA = "carry-state-large-source-v1"


class StreamLimit(Exception):
    pass


def source_hashes():
    names = ("run_carry_state_large_sources.py", "carry_state_source.py",
             "quadratic_phase_compiler.py")
    return {name: sha256((HERE / name).read_bytes()).hexdigest() for name in names}


def declaration():
    raw = INPUT.read_bytes()
    saved = json.loads(raw)
    inputs = []
    for index, expected_bits in enumerate((2048, 4096)):
        plan = saved["records"][index]["plan"]
        N, alpha, beta = (plan[key] for key in ("N", "alpha", "beta"))
        assert type(N) is int and N.bit_length() == expected_bits
        assert alpha == beta == expected_bits // 2
        variables = alpha * beta
        rows = variables + 3
        inputs.append(dict(input_record=index, N=N, input_bits=expected_bits,
            alpha=alpha, beta=beta, variables=variables, expected_rows=rows,
            expected_carry_rows=variables, source_step_cap=1000*rows,
            max_encoded_row_bytes=8192, max_encoded_total_bytes=8192*rows,
            dense_preflight_caps=dict(max_input_bits=4096, max_variables=4096,
                max_equations=8192, max_source_steps=1000*rows)))
    return dict(schema=SCHEMA+"-declaration", sources=source_hashes(),
        input_path="code/results/carry-column-large.json",
        input_sha256=sha256(raw).hexdigest(), input_file_bytes=len(raw),
        inputs=inputs, traversals=2,
        encoding="UTF-8 json.dumps(row,sort_keys=True,separators=(',',':')) plus LF; every full row and witness included",
        source_step_multiplier=1000, resident_source_policy="one emitted row plus O(alpha) builder affine forms",
        large_algebra_replay=False, factor_diagnostics=False,
        scope="Actual sparse source acquisition and hashing only. Dense adapters must reject variables before emission. No solution, parity, or factor search.")


def canonical_bytes(row):
    return (json.dumps(row, sort_keys=True, separators=(",", ":"))+"\n").encode("utf-8")


def traverse(plan):
    meter = source.SparseMeter(plan["source_step_cap"])
    h = sha256()
    visited = encoded = max_row_bytes = 0
    kinds = Counter()
    first_row_sha = last_row_sha = None
    maximum_variable_index = -1
    interval = max(1, plan["expected_carry_rows"] // 16)
    next_report = interval
    status, reason = "complete", None
    started = perf_counter()
    try:
        for row in source.iter_rows(plan["N"], plan["alpha"], plan["beta"], meter=meter):
            if visited >= plan["expected_rows"]:
                raise StreamLimit("unexpected_extra_row")
            data = canonical_bytes(row)
            if len(data) > plan["max_encoded_row_bytes"]:
                raise StreamLimit("encoded_row_bytes")
            if encoded + len(data) > plan["max_encoded_total_bytes"]:
                raise StreamLimit("encoded_total_bytes")
            h.update(data)
            visited += 1
            encoded += len(data)
            max_row_bytes = max(max_row_bytes, len(data))
            kinds[row["kind"]] += 1
            # Metadata validation is linear in the emitted constant-size row.
            polys = [row["polynomial"]]
            if row["witness"] is not None:
                polys.extend(row["witness"].values())
            for poly in polys:
                for monomial in poly:
                    if monomial:
                        maximum_variable_index = max(maximum_variable_index, monomial[-1])
            if visited == 1:
                first_row_sha = sha256(data).hexdigest()
            if visited == plan["expected_rows"]:
                last_row_sha = sha256(data).hexdigest()
            if visited >= next_report:
                print(json.dumps(dict(event="progress", input_bits=plan["input_bits"],
                    rows=visited, expected_rows=plan["expected_rows"],
                    source_steps=meter.work["steps"], encoded_bytes=encoded,
                    elapsed_seconds=round(perf_counter()-started, 3))), flush=True)
                next_report += interval
        assert visited == plan["expected_rows"]
        assert dict(kinds) == dict(carry=plan["expected_carry_rows"], odd_a=1, leading_a=1, leading_b=1)
        assert meter.work["emitted_rows"] == visited
        assert maximum_variable_index == plan["variables"]-1
    except (source.SourceLimit, StreamLimit) as error:
        status, reason = "resource_limit", str(error)
    elapsed = perf_counter()-started
    before = perf_counter()
    dense = source.build(plan["N"], plan["alpha"], plan["beta"],
                         caps=plan["dense_preflight_caps"])
    dense_seconds = perf_counter()-before
    assert dense["status"] == "resource_limit" and dense["reason"] == "dense_variables"
    assert dense["work"]["steps"] == dense["work"]["emitted_rows"] == 0
    result = dict(input_bits=plan["input_bits"], alpha=plan["alpha"], beta=plan["beta"],
        variables=plan["variables"], status=status, rows_hashed=visited,
        kind_counts=dict(kinds), stream_sha256=h.hexdigest(),
        first_row_sha256=first_row_sha, last_row_sha256=last_row_sha,
        encoded_bytes_hashed=encoded, max_encoded_row_bytes=max_row_bytes,
        maximum_variable_index=maximum_variable_index,
        wall_seconds_including_encoding_hashing_and_metadata=elapsed,
        source_work=dict(meter.work), dense_preflight=dense,
        dense_preflight_wall_seconds=dense_seconds,
        memory_scope="No whole-source list or V-bit monomial masks in streaming path; measured maximum encoded row size is not process peak RSS.")
    if reason is not None:
        result["reason"] = reason
    return result


def run(declared, output):
    assert declared == declaration(), "declaration/source/input mismatch"
    records = []
    started = perf_counter()
    for plan in declared["inputs"]:
        records.append(traverse(plan))
        output.with_suffix(".partial.json").write_text(json.dumps(dict(
            schema=SCHEMA+"-partial", declaration=declared, records=records), sort_keys=True)+"\n")
        print(json.dumps(dict(event="input_complete", input_bits=plan["input_bits"],
            status=records[-1]["status"], rows=records[-1]["rows_hashed"],
            seconds=round(records[-1]["wall_seconds_including_encoding_hashing_and_metadata"], 3))), flush=True)
    assert declared["sources"] == source_hashes(), "source changed during traversal"
    assert declared["input_sha256"] == sha256(INPUT.read_bytes()).hexdigest(), "input changed"
    return dict(schema=SCHEMA, declaration=declared, records=records,
        all_completed=all(r["status"] == "complete" for r in records),
        summary=dict(traversals=len(records), rows_hashed=sum(r["rows_hashed"] for r in records),
            source_steps=sum(r["source_work"]["steps"] for r in records),
            encoded_bytes_hashed=sum(r["encoded_bytes_hashed"] for r in records),
            elapsed_seconds=perf_counter()-started),
        interpreter=dict(implementation=sys.implementation.name,
                         version=list(sys.version_info[:3])),
        scope=declared["scope"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declare-only", action="store_true")
    parser.add_argument("--declaration", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.declare_only:
        result = declaration()
    else:
        if args.declaration is None:
            parser.error("--declaration required")
        result = run(json.loads(args.declaration.read_text()), args.output)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    if "summary" in result:
        args.output.with_suffix(".partial.json").unlink()
        print(json.dumps(result["summary"], sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
