#!/usr/bin/env python3
"""Declare, then run the ten existing public arithmetic fixtures once."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from inverse_interval_factor import DEFAULT_CAPS, factor_by_inverse_intervals
from run_parallel_coset_compiler import models


HERE = Path(__file__).resolve().parent


def declaration():
    names = ("run_inverse_interval_factor.py", "inverse_interval_factor.py",
             "inverse_affine_charts.py", "carry_interval_counts.py",
             "run_parallel_coset_compiler.py", "build_quadratic_family_inputs.py")
    return {
        "schema": "inverse-interval-factor-declaration-v1",
        "source_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest() for name in names},
        "models": models(),
        "trial_caps": DEFAULT_CAPS,
        "policy": "One deterministic trial per saved input; exact lower-half counts; one shared trial budget",
        "controls": [{"N": 15, "caps": {key: 0}} for key in ("max_nodes", "max_trace_records", "max_bit_work")],
        "development": "No calls to this wrapper before declaration; inherited chart smoke and controls recorded separately",
        "scope": "Full factor readout, small saved fixtures; no probability or large-input scaling estimate",
    }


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
        declared = json.loads(args.declaration.read_text())
        if declared != declaration():
            raise ValueError("declaration/source drift")
        runs = []
        for model in declared["models"]:
            start = perf_counter()
            answer = factor_by_inverse_intervals(model["N"], caps=declared["trial_caps"])
            runs.append(dict(answer, wall_seconds=perf_counter() - start))
            print(json.dumps({key: answer[key] for key in ("N", "status", "work")}), flush=True)
        controls = [factor_by_inverse_intervals(item["N"], caps=item["caps"])
                    for item in declared["controls"]]
        result = {"schema": "inverse-interval-factor-runs-v1", "declaration": declared,
                  "declaration_sha256": sha256(args.declaration.read_bytes()).hexdigest(),
                  "runs": runs, "controls": controls}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
