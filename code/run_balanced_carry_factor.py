#!/usr/bin/env python3
"""Predeclared balanced carry-tree acquisition and complete factor readouts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import public_balanced_carry_factor as algorithm
import run_parallel_coset_compiler as fixtures

HERE = Path(__file__).resolve().parent


def sources():
    names = ("run_balanced_carry_factor.py","public_balanced_carry_factor.py",
             "balanced_carry_tree.py","common_hull_xor.py","common_hull_refresh.py","affine_boundary_moments.py",
             "global_affine_refresh.py","carry_state_source.py","carry_state_parity_compiler.py",
             "affine_parity_compiler.py","parallel_coset_compiler.py","rank_two_affine_compiler.py",
             "quadratic_phase_compiler.py","run_parallel_coset_compiler.py",
             "build_quadratic_family_inputs.py","adder_presentations.py","boolean_linear_closure.py")
    return {n:sha256((HERE/n).read_bytes()).hexdigest() for n in names}


def declaration():
    baseline = HERE/"results/common-hull-factor-runs.json"
    return dict(schema="balanced-carry-factor-declaration-v1",sources=sources(),
        fixtures=fixtures.models(),compiler_sources=["disjoint","overlap"],
        orders=["ascending","descending"],trials=40,
        baseline_path=str(baseline.relative_to(HERE)),baseline_sha256=sha256(baseline.read_bytes()).hexdigest(),
        declared_trials=40,
        class_order="All alpha<=beta with alpha+beta in {n,n+1}, sorted by (beta-alpha,alpha,beta).",
        public_arguments=["N","order","source"],class_caps=algorithm.CLASS_CAPS,
        source_caps=algorithm.BUILD_CAPS,max_classes=algorithm.MAX_CLASSES,
        max_trial_steps=algorithm.MAX_TRIAL_STEPS,
        stop_policy="Stop at first cap; no reseeding.",
        budget_scope="Exactly matched class/trial/source caps with the common-hull baseline; "
                     "three million steps per class including moments and thirty million per trial.",
        order_semantics="Ascending/descending sorts residual leaves by their chosen original source_index. "
                        "Midpoint intervals define the tree; private variables are always summed by increasing ID. "
                        "These order names do not mean the baseline's private-variable order.",
        coalescence_policy="Frozen common-hull duplicate/parallel/rank-bucket normalizer at leaves, joins and private projections. "
                           "No eager signature index and no post-preprocessing global affine refresh.",
        boundary_policy="Global affine preprocessing and witness transport first; retain original factor reconstructions. "
                        "Acquire incidences from full normalized leaf-term scopes. Assign each private coordinate once "
                        "to the LCA of first/last occurrence; absent private coordinates belong to root. "
                        "Protected coordinates are never privately summed. Compute and charge interface/profile metadata.",
        profile_policy="Record exact normalized support volume and acquired term counts. No profile-magnitude cap "
                       "and no assumed additive recurrence; only the declared work/list/product caps apply.",
        readout_policy="One unpinned boundary per class, first moments then one selected mixed row. "
                       "Balanced scalar parity zero is not substituted for the boundary function.",
        development_control="No adaptive factor calls before declaration; independent synthetic audits are additional.",
        scope="Full public acquisition and verified-divisor readout with a balanced public contraction tree. "
              "Same forty input/source/order labels and budgets as the frozen baseline, with the explicitly changed leaf-order and contraction semantics.")


def run(declared,output):
    assert declaration() == declared
    trials = []
    for fixture in declared["fixtures"]:
        for source in declared["compiler_sources"]:
            for order in declared["orders"]:
                result = algorithm.factor(fixture["N"],source=source,order=order)
                trials.append(result)
                output.with_suffix(".partial.json").write_text(json.dumps(dict(
                    schema="balanced-carry-factor-partial-v1",declaration=declared,trials=trials),
                    sort_keys=True)+"\n")
                print(json.dumps(dict(N=result["N"],source=source,order=order,status=result["status"],
                    divisor=result.get("divisor"),classes=result["work"]["class_calls"],
                    steps=result["work"]["total_steps"])),flush=True)
    assert len(trials)==declared["trials"] and sources()==declared["sources"]
    summaries = {}
    for source in declared["compiler_sources"]:
        for order in declared["orders"]:
            group = [t for t in trials if t["source"]==source and t["order"]==order]
            summaries[source+":"+order] = dict(trials=len(group),factors=sum(t["status"]=="factor" for t in group),
                **{key:sum(t["work"][key] for t in group) for key in
                   ("class_calls","contraction_steps","moment_steps","total_steps","term_products")})
    return dict(schema="balanced-carry-factor-runs-v1",declaration=declared,trials=trials,
                summary=summaries,public_attempts=1,development_calls="Synthetic audit work is additional.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declare-only",action="store_true")
    parser.add_argument("--declaration",type=Path)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.declare_only:
        result = declaration()
    else:
        if args.declaration is None:
            parser.error("--declaration required")
        result = run(json.loads(args.declaration.read_text()),args.output)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    if "summary" in result:
        args.output.with_suffix(".partial.json").unlink()
        print(json.dumps(result["summary"],sort_keys=True))


if __name__ == "__main__":
    main()
