#!/usr/bin/env python3
"""Public factor readout with reproducible randomized balanced carry cuts."""
from math import isqrt
import carry_state_source as source_builder
import random_balanced_carry_tree as compiler
import affine_boundary_moments as moments

CLASS_CAPS = dict(compiler.DEFAULT_CAPS,max_variables=4096,max_equations=8192)
BUILD_CAPS = dict(source_builder.DEFAULT_CAPS)
MAX_CLASSES = 96
MAX_TRIAL_STEPS = 30000000


def length_classes(N):
    n = N.bit_length()
    pairs = {(a,b) for a in range(2,n) for b in (n-a,n+1-a) if 2 <= a <= b}
    return sorted(pairs,key=lambda p:(p[1]-p[0],p[0],p[1]))


def factor(N, *, seed, order="ascending", source="disjoint"):
    if type(seed) is not int:
        raise ValueError("integer seed required")
    if type(N) is not int or N < 3 or N%2 == 0:
        raise ValueError("odd integer N >= 3 required")
    if order not in ("ascending","descending") or source not in ("disjoint","overlap"):
        raise ValueError("unknown source or order policy")
    records, decisions = [],[]
    used_steps = 0

    def finish(status, **details):
        contractions = [r["contraction"]["work"] for r in records if "contraction" in r]
        readouts = [r["readout"]["work"] for r in records if "readout" in r]
        return dict(N=N,input_bits=N.bit_length(),order=order,source=source,seed=seed,status=status,
            classes=records,decisions=decisions,
            work=dict(class_calls=len(records),contraction_steps=sum(w["steps"] for w in contractions),
                moment_steps=sum(w["steps"] for w in readouts),total_steps=used_steps,
                term_products=sum(w["term_products"] for w in contractions)),
            **details)

    if N.bit_length() > BUILD_CAPS["max_input_bits"]:
        return finish("resource_limit",reason="input_bits")
    root = isqrt(N)
    if root*root == N:
        return finish("factor",divisor=root,partner=root,method="public_square_check")
    for alpha,beta in length_classes(N):
        if len(records) >= MAX_CLASSES:
            return finish("resource_limit",reason="trial_class_cap")
        remaining = MAX_TRIAL_STEPS-used_steps
        if remaining <= 0:
            return finish("resource_limit",reason="trial_total_steps")
        class_budget = min(CLASS_CAPS["max_steps"],remaining)
        built = source_builder.build(N,alpha,beta,caps=BUILD_CAPS)
        record = dict(alpha=alpha,beta=beta,source_status=built["status"])
        records.append(record)
        if built["status"] != "built":
            record["source_record"] = built
            return finish("resource_limit",reason="source:"+built.get("reason",built["status"]))
        record.update(source_digest=built["source_digest"],variables=built["variables"],
                      equations=built["equations"],build_work=built["work"])
        caps = dict(CLASS_CAPS,max_steps=class_budget)
        result = compiler.contract(built["variables"],built["rows"],factor_width=alpha,
                                   source=source,order=order,seed=seed,caps=caps)
        record["contraction"] = result
        used_steps += result["work"]["steps"]
        if result["status"] != "complete":
            return finish("resource_limit",reason="contraction:"+result.get("reason",result["status"]))
        readout_budget = class_budget-result["work"]["steps"]
        assert readout_budget >= 0
        readout = moments.readout(result["boundary"],caps=dict(CLASS_CAPS,max_steps=readout_budget))
        record["readout"] = readout
        used_steps += readout["work"]["steps"]
        if readout["status"] != "complete":
            return finish("resource_limit",reason="moments:"+readout.get("reason",readout["status"]))
        candidate = readout["candidate"]
        if candidate is None:
            decisions.append(dict(alpha=alpha,beta=beta,mode="zero_moments_empty_under_promise"))
            continue
        method = "shared_first_moment" if readout["total_parity"] else "shared_second_moment"
        decisions.append(dict(alpha=alpha,beta=beta,mode=method,anchor=readout["anchor"]))
        if 1 < candidate < N and N%candidate == 0:
            return finish("factor",divisor=candidate,partner=N//candidate,method=method)
        return finish("verification_failed",candidate=candidate)
    return finish("no_factor_in_complete_classes")
