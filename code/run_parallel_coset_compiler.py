#!/usr/bin/env python3
"""Fixed scaling comparison and large affine-descriptor controls.

Fixture certificates are separate from the public (N, lengths, pins)
compiler calls. No seed or case is selected from counting outcomes.
"""
import argparse
from fractions import Fraction
from hashlib import sha256, shake_256
import json
from pathlib import Path

import adder_presentations as adder
import build_quadratic_family_inputs as fixtures
import rank_two_affine_compiler as baseline
import parallel_coset_compiler as compact

HERE = Path(__file__).resolve().parent
PINS = ((), ((1, 1),), ((1, 1), (2, 1)))
ORDERS = ("ascending", "descending")
CAPS = dict(compact.DEFAULT_CAPS, max_variables=4096, max_equations=8192)
BUILD_CAPS = dict(max_input_bits=32, max_variables=4096, max_equations=8192)


def sources():
    names = ("run_parallel_coset_compiler.py", "parallel_coset_compiler.py",
             "rank_two_affine_compiler.py", "quadratic_phase_compiler.py",
             "adder_presentations.py", "boolean_linear_closure.py",
             "build_quadratic_family_inputs.py")
    return {name: sha256((HERE / name).read_bytes()).hexdigest() for name in names}


def models():
    records = fixtures.build()["records"]
    result = [dict(N=r["N"], alpha=r["alpha"], beta=r["beta"],
                   certification=r["certification"], recipe=r["family"])
              for r in records]
    for width, p, q in ((12, 2053, 4093), (16, 32771, 65521)):
        assert p.bit_length() == q.bit_length() == width
        result.append(dict(N=p*q, alpha=width, beta=width,
            recipe="fixed_extension_declared_before_inference",
            certification=dict(p=p, q=q, exact_product=p*q,
                               prime_checks=[fixtures.prime_certificate(p),
                                             fixtures.prime_certificate(q)])))
    return result


def declaration():
    return dict(schema="parallel-coset-declaration-v1", models=models(),
        pins=[[list(p) for p in pins] for pins in PINS], orders=list(ORDERS),
        compilers=["identical_support", "parallel_coset"], cut=0,
        presentation="direct", plan_seed=None, plan_max_total_bits=32, plan_max_steps=200000,
        count_caps=CAPS, build_caps=BUILD_CAPS, sources=sources(),
        arithmetic_calls=120, circuit_builds=30, plans=10,
        descriptor_controls=dict(variables=[2048, 4096], rank=24,
                                 free_rhs_coordinates=4, cosets=16, weight=3),
        scope="Fixed diagnostic family; no completion-rate estimate or factor readout. "
              "Descriptor dimensions are Boolean coordinate counts, not semiprime sizes.")


def descriptor_rows(variables, rank=24):
    """Canonical full-rank rows: dense free part and distinct high pivots."""
    free = variables-rank
    mask = (1 << free)-1
    rows = []
    for i in reversed(range(rank)):
        seed = f"parallel-coset-descriptor-v1:{variables}:{i}".encode()
        low = int.from_bytes(shake_256(seed).digest((free+7)//8), "little") & mask
        rows.append(((low | (1 << (free+i))) << 1) | ((i*5+1) & 1))
    return tuple(rows)


def descriptor_control(variables):
    meter = compact.Meter(CAPS)
    rows = descriptor_rows(variables)
    # All 16 RHS choices in four coordinates; no Boolean cube enumeration.
    terms = [compact.Term(Fraction(3),
             tuple(row ^ ((s >> i) & 1) if i < 4 else row
                   for i, row in enumerate(rows)), ()) for s in range(16)]
    meter.tick("descriptor_input_bits", sum(1+r.bit_length() for t in terms for r in t.rows))
    try:
        answer = compact.coalesce(terms, meter)
        assert len(answer) == 1 and answer[0].weight == 3
        # The four varying coordinates are free; every other equation stays.
        assert answer[0].rows == rows[4:]
        return dict(variables=variables, status="complete", initial_rank=24,
            final_rank=20, initial_terms=16, final_terms=1,
            merged_weight=3, input_digest=compact.digest([t.rows for t in terms]),
            output_rows_hex=[hex(r) for r in answer[0].rows], work=meter.work)
    except compact.ResourceLimit as error:
        return dict(variables=variables, status="resource_limit", reason=str(error),
                    work=meter.work)


def run(declared):
    assert declared == declaration(), "declaration/source drift"
    runs, builds, plans = [], [], []
    for model in declared["models"]:
        N, alpha, beta = (model[k] for k in ("N", "alpha", "beta"))
        plan = adder.compression_plan(alpha, beta, None, max_total_bits=32, max_plan_steps=200000)
        assert plan["status"] == "complete"
        plans.append(dict(N=N, alpha=alpha, beta=beta, work=plan["work"]))
        for pins in declared["pins"]:
            circuit = adder.build_presentation(N, alpha, beta, "direct", plan,
                                              x_pins=dict(pins), caps=BUILD_CAPS)
            assert circuit["status"] == "built"
            builds.append(dict(N=N, pins=pins, work=circuit["build_work"],
                               circuit_digest=circuit["circuit_digest"]))
            for order in ORDERS:
                pair = []
                for name, engine in (("identical_support", baseline),
                                     ("parallel_coset", compact)):
                    result = engine.count(circuit["variables"], circuit["equations"],
                                          order=order, cut=0, caps=CAPS)
                    row = dict(N=N, alpha=alpha, beta=beta, pins=pins, order=order,
                        compiler=name, variables=circuit["variables"],
                        equations=len(circuit["equations"]),
                        circuit_digest=circuit["circuit_digest"], result=result)
                    runs.append(row)
                    pair.append(result)
                    print(json.dumps(dict(N=N, width=alpha, order=order, pins=pins,
                        compiler=name, status=result["status"], count=result.get("count"),
                        products=result["work"]["term_products"],
                        merges=result["work"].get("parallel_coset_merges", 0),
                        peak=result["work"]["max_list_terms"])), flush=True)
                if all(x["status"] == "complete" for x in pair):
                    assert pair[0]["count"] == pair[1]["count"]
    controls = [descriptor_control(v) for v in (2048, 4096)]
    assert declared["sources"] == sources()
    summary = {}
    for name in declared["compilers"]:
        rows = [r["result"] for r in runs if r["compiler"] == name]
        summary[name] = dict(calls=len(rows),
            completed=sum(r["status"] == "complete" for r in rows),
            resource_exits=sum(r["status"] == "resource_limit" for r in rows),
            steps=sum(r["work"]["steps"] for r in rows),
            products=sum(r["work"]["term_products"] for r in rows),
            parallel_merges=sum(r["work"].get("parallel_coset_merges", 0) for r in rows),
            peak=max(r["work"]["max_list_terms"] for r in rows))
    assert len(runs) == 120 and len(builds) == 30 and len(plans) == 10
    return dict(schema="parallel-coset-runs-v1", declaration=declared,
                runs=runs, builds=builds, plans=plans,
                descriptor_controls=controls, summary=summary,
                execution_history=dict(public_scaling_attempts=2,
                    arithmetic_compiler_calls=228, descriptor_calls=2,
                    initial_attempt_path="results/parallel-coset-initial-attempt.json",
                    initial_attempt_sha256=sha256((HERE / "results/parallel-coset-initial-attempt.json").read_bytes()).hexdigest(),
                    initial_attempt_compiler_calls=108,
                    initial_work_reconstructed=dict(
                        steps=sum(r["result"]["work"]["steps"] for r in runs[:108]),
                        products=sum(r["result"]["work"]["term_products"] for r in runs[:108]),
                        circuit_builds=27, attempted_plans=10),
                    audit_work="Recorded separately by independent checker."))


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
            parser.error("--declaration is required for a measured run")
        result = run(json.loads(args.declaration.read_text()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    if "summary" in result:
        print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
