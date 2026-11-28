#!/usr/bin/env python3
"""Separate declared large-descriptor checks after the fixed-cap exits.

These are affine supports in 2048/4096 Boolean coordinates, not arithmetic
factorization inputs. This runner never reruns the arithmetic comparison.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

import parallel_coset_compiler as compiler
import run_parallel_coset_compiler as family

HERE = Path(__file__).resolve().parent


def declaration():
    return dict(schema="affine-descriptor-declaration-v1",
        variables=[2048, 4096], rank=24, varying_rhs_coordinates=4,
        cosets=16, weight=3, step_cap_per_coordinate=4096,
        previous_record_sha256=sha256((HERE / "results/parallel-coset-runs.json").read_bytes()).hexdigest(),
        sources={p: sha256((HERE / p).read_bytes()).hexdigest() for p in
                 ("run_affine_descriptor_controls.py", "run_parallel_coset_compiler.py",
                  "parallel_coset_compiler.py", "quadratic_phase_compiler.py")},
        scope="Two additional descriptor-only calls; earlier caps retained. "
              "Polynomial-size explicit source; no semiprime factorization.")


def run(declared):
    assert declared == declaration()
    runs = []
    for variables in declared["variables"]:
        caps = dict(family.CAPS, max_steps=4096*variables)
        meter = compiler.Meter(caps)
        rows = family.descriptor_rows(variables)
        terms = [compiler.Term(Fraction(3),
            tuple(row ^ ((s >> i) & 1) if i < 4 else row
                  for i, row in enumerate(rows)), ()) for s in range(16)]
        result = dict(variables=variables, caps=caps, initial_rank=24,
                      initial_terms=16, input_digest=compiler.digest([t.rows for t in terms]))
        try:
            meter.tick("descriptor_input_bits", sum(1+r.bit_length() for t in terms for r in t.rows))
            answer = compiler.coalesce(terms, meter)
            assert len(answer) == 1 and answer[0].weight == 3
            assert answer[0].rows == rows[4:]
            result.update(status="complete", final_terms=1, final_rank=20,
                          weight=3, output_rows_hex=[hex(r) for r in answer[0].rows])
        except compiler.ResourceLimit as error:
            result.update(status="resource_limit", reason=str(error))
        result["work"] = meter.work
        runs.append(result)
    return dict(schema="affine-descriptor-runs-v1", declaration=declared,
                additional_descriptor_calls=2, runs=runs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declare-only", action="store_true")
    parser.add_argument("--declaration", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.declare_only:
        result = declaration()
    else:
        if args.declaration is None:
            parser.error("--declaration is required")
        result = run(json.loads(args.declaration.read_text()))
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    if "runs" in result:
        print(json.dumps([dict(variables=r["variables"], status=r["status"],
                              steps=r["work"]["steps"], merges=r["work"].get("parallel_coset_merges", 0))
                          for r in result["runs"]]))


if __name__ == "__main__":
    main()
