#!/usr/bin/env python3
"""Declared four-seed comparison of randomized balanced carry contractions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import public_random_balanced_carry_factor as algorithm
import run_parallel_coset_compiler as fixtures

HERE = Path(__file__).resolve().parent


def sources():
    names = ("run_random_balanced_carry_factor.py", "public_random_balanced_carry_factor.py",
             "random_balanced_carry_tree.py", "balanced_carry_tree.py", "common_hull_xor.py",
             "common_hull_refresh.py", "affine_boundary_moments.py", "global_affine_refresh.py",
             "carry_state_source.py", "carry_state_parity_compiler.py", "affine_parity_compiler.py",
             "parallel_coset_compiler.py", "rank_two_affine_compiler.py", "quadratic_phase_compiler.py",
             "run_parallel_coset_compiler.py", "build_quadratic_family_inputs.py",
             "adder_presentations.py", "boolean_linear_closure.py")
    return {n: sha256((HERE/n).read_bytes()).hexdigest() for n in names}


def declaration():
    baseline = HERE/"results/balanced-carry-factor-runs.json"
    return dict(schema="random-balanced-carry-factor-declaration-v1", sources=sources(),
        fixtures=fixtures.models(), compiler_sources=["disjoint", "overlap"],
        orders=["ascending", "descending"], seeds=[0, 1, 2, 3], trials=160,
        python_version=platform.python_version(),
        baseline_path=str(baseline.relative_to(HERE)),
        baseline_sha256=sha256(baseline.read_bytes()).hexdigest(),
        class_caps=algorithm.CLASS_CAPS, source_caps=algorithm.BUILD_CAPS,
        max_classes=algorithm.MAX_CLASSES, max_trial_steps=algorithm.MAX_TRIAL_STEPS,
        public_arguments=["N", "seed", "order", "source"],
        class_order="All alpha<=beta with alpha+beta in {n,n+1}, sorted by (beta-alpha,alpha,beta).",
        random_policy="Each length class resets Python random.Random(seed). At interval length m>=2, "
                      "draw b=(K-1).bit_length() bits with getrandbits, reject values >=K, "
                      "and add ceil(m/3), where K=floor(2m/3)-ceil(m/3)+1. K=1 uses no bits/proposals.",
        proposal_cap="J=(4*max(1,I-1)-1).bit_length(), fixed once from residual leaf count I. "
                     "Under ideal IID bits, probability of any sampler cap is at most 1/4. "
                     "Retain each reached proposal and any unfinished cut; no retry after a cap.",
        probability_scope="Seeds 0,1,2,3 are fixed reproducibility controls. Python PRNG seeds are not "
                          "a proof of ideal IID bits or an estimator of a general success probability. "
                          "Classes reuse the same seed; no independent-class assumption is made.",
        order_semantics="Residual leaves sorted by original source_index or reversal. "
                        "The cut is sampled in the middle third; private coordinates are summed in increasing ID.",
        accounting="Same source, class and trial caps as the midpoint baseline, including moments. "
                   "New random, incidence, plan, profile and snapshot acquisition is charged. "
                   "Source-building work is separately recorded as in the baseline.",
        incidence_policy="Sorted actual normalized leaf occurrence lists; local first/last via interval "
                         "restriction, never clipped global spans. Record exact crossing numerator/K. "
                         "Padded protected boundary coordinates are separate from coefficient incidence.",
        contraction_policy="Frozen common-hull normalizer; no post-initial global affine refresh. "
                           "Each private variable is assigned to its first/last-occurrence LCA. "
                           "Protected factor coordinates are retained for one complete boundary readout.",
        profile_policy="Record acquired T, Phi and local ratios. No Phi cap and no assumed additive mean law.",
        stop_policy="Stop a trial at the first cap; retain every declared seed, including incomplete contractions.",
        development_policy="Synthetic correctness controls precede declaration; no adaptive factor fixture calls. "
                           "Freeze source hashes before launching all 160 declared trials.")


def run(declared, output):
    assert declaration() == declared
    trials = []
    for fixture in declared["fixtures"]:
        for source in declared["compiler_sources"]:
            for order in declared["orders"]:
                for seed in declared["seeds"]:
                    result = algorithm.factor(fixture["N"], source=source, order=order, seed=seed)
                    trials.append(result)
                    output.with_suffix(".partial.json").write_text(json.dumps(dict(
                        schema="random-balanced-carry-factor-partial-v1", declaration=declared,
                        trials=trials), sort_keys=True)+"\n")
                    print(json.dumps(dict(N=result["N"], source=source, order=order, seed=seed,
                        status=result["status"], divisor=result.get("divisor"),
                        classes=result["work"]["class_calls"], steps=result["work"]["total_steps"])), flush=True)
    assert len(trials) == declared["trials"] and sources() == declared["sources"]
    summaries = {}
    for source in declared["compiler_sources"]:
        for order in declared["orders"]:
            group = [t for t in trials if t["source"] == source and t["order"] == order]
            summaries[source+":"+order] = dict(trials=len(group),
                factors=sum(t["status"] == "factor" for t in group),
                **{key: sum(t["work"][key] for t in group) for key in
                   ("class_calls", "contraction_steps", "moment_steps", "total_steps", "term_products")})
    return dict(schema="random-balanced-carry-factor-runs-v1", declaration=declared, trials=trials,
                summary=summaries, public_attempts_per_seed=1,
                development_calls="Synthetic controls and independent replay are additional.")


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
    # Preserve every record; compact whitespace avoids a large repeated-indent
    # artifact for the four-seed suite. Declarations remain easy to inspect.
    args.output.write_text(json.dumps(result, indent=2 if args.declare_only else None,
                                      sort_keys=True)+"\n")
    if "summary" in result:
        args.output.with_suffix(".partial.json").unlink()
        print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
