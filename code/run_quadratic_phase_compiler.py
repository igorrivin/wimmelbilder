#!/usr/bin/env python3
"""Predetermined complete-circuit controls for the capped phase compiler."""
import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

import adder_presentations as adder
import quadratic_phase_compiler as phase

HERE = Path(__file__).resolve().parent
MODELS = ((35, 3, 3), (65, 3, 4), (77, 3, 4),
          (143, 4, 4), (31, 2, 3), (49, 3, 3))
STRESS = (2491, 6, 6)
ORDERS = ("ascending", "descending")


def pin_family(alpha):
    return [list(zip(indices, values))
            for degree in range(3)
            for indices in combinations(range(1, alpha - 1), degree)
            for values in product((0, 1), repeat=degree)]


def sources():
    return {name: sha256((HERE / name).read_bytes()).hexdigest() for name in (
        "run_quadratic_phase_compiler.py", "quadratic_phase_compiler.py",
        "adder_presentations.py", "boolean_linear_closure.py")}


def declaration():
    return dict(schema="quadratic-phase-compiler-declaration-v1",
        models=[dict(N=N, alpha=a, beta=b, pins=pin_family(a)) for N,a,b in MODELS],
        orders=list(ORDERS), presentation="direct", plan_seed=None,
        stress=dict(N=STRESS[0], alpha=STRESS[1], beta=STRESS[2], pins=[[]]),
        caps=dict(phase.DEFAULT_CAPS), sources=sources(),
        scope="Exact length-class counts; incomplete cap exits never provide a parity.",
        validation="Independent audit receives records afterward; no factors supplied to the compiler.")


def decode(N, alpha, rows):
    """Recover from the acquired count table only, followed by division."""
    values = {tuple(tuple(p) for p in row["pins"]): row["result"] for row in rows}
    if any(r["status"] != "complete" for r in values.values()):
        return dict(status="inconclusive")
    total = values[()]["count"]
    if total == 0:
        return dict(status="empty")
    interior = range(1, alpha - 1)
    if total == 1:
        bits = {i: values[((i, 1),)]["count"] % 2 for i in interior}
        mode = "singleton_moments"
    elif total == 2:
        anchor = next((i for i in interior if values[((i, 1),)]["count"] % 2), None)
        if anchor is None:
            return dict(status="no_isolating_bit")
        bits = {anchor: 1}
        for i in interior:
            if i != anchor:
                key = tuple(sorted(((i, 1), (anchor, 1))))
                bits[i] = values[key]["count"] % 2
        mode = "two_pin_moments"
    else:
        return dict(status="outside_small_support_promise", count=total)
    d = 1 + (1 << (alpha - 1)) + sum(bit << i for i, bit in bits.items())
    if 1 < d < N and N % d == 0:
        return dict(status="factor", divisor=d, partner=N//d, method=mode)
    return dict(status="verification_failed", candidate=d)


def run():
    before = sources()
    runs, groups = [], []
    for stress, models in ((False, MODELS), (True, (STRESS,))):
        for N, alpha, beta in models:
            plan = adder.compression_plan(alpha, beta, None)
            assert plan["status"] == "complete"
            for order in ORDERS:
                group = []
                for pins in ([[]] if stress else pin_family(alpha)):
                    circuit = adder.build_presentation(N, alpha, beta, "direct", plan,
                                                       x_pins=dict(pins))
                    assert circuit["status"] == "built"
                    result = phase.count(circuit["variables"], circuit["equations"],
                                         order=order, caps=dict(phase.DEFAULT_CAPS))
                    row = dict(N=N, alpha=alpha, beta=beta, order=order,
                               pins=pins, stress=stress, circuit_digest=circuit["circuit_digest"],
                               variables=circuit["variables"], equations=len(circuit["equations"]),
                               source_work=circuit["build_work"], result=result)
                    runs.append(row)
                    group.append(row)
                    print(json.dumps(dict(N=N, order=order, pins=pins,
                        status=result["status"], count=result.get("count"),
                        products=result["work"]["term_products"],
                        peak=result["work"]["max_list_terms"])), flush=True)
                groups.append(dict(N=N, alpha=alpha, beta=beta, order=order, stress=stress,
                    plan_work=plan["work"],
                    readout=dict(status="not_attempted_unpinned_stress") if stress else decode(N, alpha, group)))
    assert sources() == before
    return dict(schema="quadratic-phase-compiler-runs-v1", declaration=declaration(),
        runs=runs, groups=groups,
        summary=dict(runs=len(runs),
            completed=sum(r["result"]["status"] == "complete" for r in runs),
            resource_exits=sum(r["result"]["status"] == "resource_limit" for r in runs),
            factor_readouts=sum(g["readout"]["status"] == "factor" for g in groups),
            term_products=sum(r["result"]["work"]["term_products"] for r in runs),
            peak_terms=max(r["result"]["work"]["max_list_terms"] for r in runs),
            steps=sum(r["result"]["work"]["steps"] for r in runs)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declare-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = declaration() if args.declare_only else run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    if "summary" in result:
        print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
