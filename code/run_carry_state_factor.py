#!/usr/bin/env python3
"""Fixed adaptive trials for the sparse cubic carry-state representation."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import public_carry_state_factor as algorithm
import run_parallel_coset_compiler as fixtures

HERE = Path(__file__).resolve().parent


def sources():
    names = ("run_carry_state_factor.py", "public_carry_state_factor.py", "carry_state_source.py",
             "carry_state_parity_compiler.py", "affine_parity_compiler.py", "parallel_coset_compiler.py",
             "rank_two_affine_compiler.py", "quadratic_phase_compiler.py", "run_parallel_coset_compiler.py",
             "build_quadratic_family_inputs.py", "adder_presentations.py", "boolean_linear_closure.py")
    return {n: sha256((HERE/n).read_bytes()).hexdigest() for n in names}


def declaration():
    baseline = HERE/"results/symmetric-affine-parity-factor-runs.json"
    return dict(schema="carry-state-factor-declaration-v1", sources=sources(),
        fixtures=fixtures.models(), compiler_sources=["disjoint", "overlap"],
        orders=["ascending", "descending", "states_forward"], trials=60,
        baseline_sha256=sha256(baseline.read_bytes()).hexdigest(),
        baseline_path=str(baseline.relative_to(HERE)),
        matched_policy_trials=40, additional_states_forward_trials=20,
        class_order="All alpha<=beta with alpha+beta in {n,n+1}, sorted by (beta-alpha,alpha,beta).",
        public_arguments=["N", "order", "source"],
        count_caps=algorithm.COUNT_CAPS, source_caps=algorithm.BUILD_CAPS,
        max_queries=algorithm.MAX_QUERIES, max_trial_counting_steps=algorithm.MAX_TRIAL_STEPS,
        stop_policy="Stop at first cap; no reseeding.",
        known_query="Balanced unpinned scalar parity is zero after nonsquare check; pins acquired separately.",
        development_control=dict(N=1517, alpha=6, beta=6, pins=[[1, 1]],
            order="states_forward", source="disjoint", count_caps="compiler defaults",
            value_mod2=0, counting_steps=52111, term_products=65,
            note="One earlier sanity count and two source builds, separate from declared trials."),
        scope="Complete factor readouts with all queries/source acquisition recorded. "
              "State-first order is an additional declared policy; fixed finite trials are not a random success law.")


def run(declared, output):
    assert declaration() == declared
    trials = []
    for fixture in declared["fixtures"]:
        for source in declared["compiler_sources"]:
            for order in declared["orders"]:
                result = algorithm.factor(fixture["N"], source=source, order=order)
                trials.append(result)
                output.with_suffix(".partial.json").write_text(json.dumps(dict(
                    schema="carry-state-factor-partial-v1", declaration=declared, trials=trials),
                    sort_keys=True)+"\n")
                print(json.dumps(dict(N=result["N"], source=source, order=order,
                    status=result["status"], divisor=result.get("divisor"),
                    queries=result["work"]["query_calls"], steps=result["work"]["counting_steps"])), flush=True)
    assert len(trials) == 60 and sources() == declared["sources"]
    summary = {}
    for source in declared["compiler_sources"]:
        for order in declared["orders"]:
            group = [t for t in trials if t["source"] == source and t["order"] == order]
            summary[source+":"+order] = dict(trials=len(group),
                factors=sum(t["status"] == "factor" for t in group),
                query_calls=sum(t["work"]["query_calls"] for t in group),
                counting_steps=sum(t["work"]["counting_steps"] for t in group),
                products=sum(t["work"]["term_products"] for t in group))
    return dict(schema="carry-state-factor-runs-v1", declaration=declared,
                trials=trials, summary=summary, public_attempts=1,
                development_calls="One prior sanity count, declared separately; audit work is additional.")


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
