#!/usr/bin/env python3
"""Declared factor-swap parity trials; original adaptive baseline stays frozen."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import symmetric_affine_parity_factor as algorithm
import run_parallel_coset_compiler as fixtures

HERE = Path(__file__).resolve().parent


def sources():
    return {n: sha256((HERE/n).read_bytes()).hexdigest() for n in (
        "run_symmetric_affine_parity_factor.py", "symmetric_affine_parity_factor.py", "affine_parity_compiler.py",
        "quadratic_phase_compiler.py", "rank_two_affine_compiler.py", "parallel_coset_compiler.py",
        "adder_presentations.py", "boolean_linear_closure.py", "run_parallel_coset_compiler.py",
        "build_quadratic_family_inputs.py")}


def declaration():
    return dict(schema="symmetric-affine-parity-factor-declaration-v1", sources=sources(),
        fixtures=fixtures.models(), compiler_sources=["disjoint", "overlap"],
        orders=["ascending", "descending"], cut=0, trials=40,
        class_order="All alpha<=beta with alpha+beta in {n,n+1}, sorted by (beta-alpha,alpha,beta).",
        known_query="Unpinned equal-length parity zero, certified by factor-swap after nonsquare check.",
        public_arguments=["N", "order", "source"], stop_policy="Stop at first cap; no reseeding.",
        count_caps=algorithm.COUNT_CAPS, build_caps=algorithm.BUILD_CAPS,
        plan_caps=dict(max_total_bits=32, max_plan_steps=200000),
        max_queries=algorithm.MAX_QUERIES, max_trial_counting_steps=algorithm.MAX_TRIAL_STEPS,
        baseline_sha256=sha256((HERE/"results/affine-parity-factor-runs.json").read_bytes()).hexdigest(),
        scope="Fixed deterministic policies; factor verification and all adaptive query costs included. "
              "Fixture factors certify inputs only; no random success probability inferred.")


def run(declared, output):
    assert declared == declaration()
    trials = []
    for fixture in declared["fixtures"]:
        for source in declared["compiler_sources"]:
            for order in declared["orders"]:
                result = algorithm.factor(fixture["N"], source=source, order=order)
                trials.append(result)
                # Preserve completed trials if any later source/acquisition fails.
                output.with_suffix(".partial.json").write_text(json.dumps(dict(
                    schema="symmetric-affine-parity-factor-partial-v1", declaration=declared,
                    trials=trials), sort_keys=True)+"\n")
                print(json.dumps(dict(N=fixture["N"], source=source, order=order,
                    status=result["status"], divisor=result.get("divisor"),
                    queries=result["work"]["query_calls"], steps=result["work"]["counting_steps"])), flush=True)
    assert declared["sources"] == sources() and len(trials) == 40
    summary = {source: dict(trials=20,
        factors=sum(t["status"] == "factor" for t in trials if t["source"] == source),
        queries=sum(t["work"]["query_calls"] for t in trials if t["source"] == source),
        counting_steps=sum(t["work"]["counting_steps"] for t in trials if t["source"] == source),
        products=sum(t["work"]["term_products"] for t in trials if t["source"] == source))
        for source in declared["compiler_sources"]}
    return dict(schema="symmetric-affine-parity-factor-runs-v1", declaration=declared,
                trials=trials, summary=summary, public_attempts=1,
                audit_work="Recorded separately; these are public producer calls only.")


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
        print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
