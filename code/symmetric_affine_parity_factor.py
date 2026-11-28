#!/usr/bin/env python3
"""Factor-swap variant: certify the unpinned equal-length parity without a query.

Inputs are N and a declared deterministic policy, never fixture factors.
The distinct odd-semiprime promise justifies the zero/one/two solution
readout. Every returned divisor is independently checked by division.
"""
from math import isqrt
import adder_presentations as adder
import affine_parity_compiler as compiler

COUNT_CAPS = dict(compiler.DEFAULT_CAPS, max_variables=4096, max_equations=8192)
BUILD_CAPS = dict(max_input_bits=32, max_variables=4096, max_equations=8192)
MAX_QUERIES = 96
MAX_TRIAL_STEPS = 30000000


def length_classes(N):
    n = N.bit_length()
    pairs = {(a, b) for a in range(2, n) for b in (n-a, n+1-a) if 2 <= a <= b}
    return sorted(pairs, key=lambda p: (p[1]-p[0], p[0], p[1]))


class Inconclusive(Exception):
    pass


def factor(N, *, order="ascending", source="disjoint"):
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError("odd integer N >= 3 required")
    if order not in ("ascending", "descending") or source not in ("disjoint", "overlap"):
        raise ValueError("unknown deterministic policy")
    queries, plans, decisions = [], [], []
    used_steps = 0
    cache_hits = 0

    def finish(status, **details):
        return dict(N=N, input_bits=N.bit_length(), order=order, source=source,
            status=status, queries=queries, plans=plans, decisions=decisions,
            work=dict(query_calls=len(queries), cache_hits=cache_hits,
                counting_steps=used_steps,
                term_products=sum(q.get("result", {}).get("work", {}).get("term_products", 0) for q in queries),
                cancellations=sum(q.get("result", {}).get("work", {}).get("identical_coset_cancellations", 0) for q in queries),
                parallel_merges=sum(q.get("result", {}).get("work", {}).get("parallel_coset_merges", 0) for q in queries)),
            **details)

    if N.bit_length() > BUILD_CAPS["max_input_bits"]:
        return finish("resource_limit", reason="input_bits")
    square = isqrt(N)
    if square*square == N:
        return finish("factor", divisor=square, partner=square, method="public_square_check")

    try:
        for alpha, beta in length_classes(N):
            plan = adder.compression_plan(alpha, beta, None,
                                          max_total_bits=32, max_plan_steps=200000)
            plans.append(dict(alpha=alpha, beta=beta, result=plan))
            if plan["status"] != "complete":
                raise Inconclusive("plan:"+plan["reason"])
            cache = {}

            def query(pins):
                nonlocal used_steps, cache_hits
                key = tuple(sorted(pins))
                if key in cache:
                    cache_hits += 1
                    return cache[key]
                if len(queries) >= MAX_QUERIES:
                    raise Inconclusive("trial_query_cap")
                remaining = MAX_TRIAL_STEPS-used_steps
                if remaining <= 0:
                    raise Inconclusive("trial_counting_steps")
                circuit = adder.build_presentation(N, alpha, beta, "direct", plan,
                                                   x_pins=dict(key), caps=BUILD_CAPS)
                record = dict(alpha=alpha, beta=beta, pins=[list(p) for p in key],
                              source_status=circuit["status"])
                queries.append(record)
                if circuit["status"] != "built":
                    record["source_record"] = circuit
                    raise Inconclusive("source:"+circuit.get("reason", circuit["status"]))
                record.update(circuit_digest=circuit["circuit_digest"],
                    variables=circuit["variables"], equations=len(circuit["equations"]),
                    build_work=circuit["build_work"])
                caps = dict(COUNT_CAPS, max_steps=min(COUNT_CAPS["max_steps"], remaining))
                result = compiler.count(circuit["variables"], circuit["equations"],
                                        order=order, source=source, cut=0, caps=caps)
                record["result"] = result
                used_steps += result["work"]["steps"]
                if result["status"] != "complete":
                    raise Inconclusive("query:"+result.get("reason", result["status"]))
                assert "count" not in result and result["value_mod2"] in (0, 1)
                cache[key] = result["value_mod2"]
                return cache[key]

            if alpha == beta:
                # Nonsquareness was checked above. Factor swapping is a fixed-point-free
                # involution of this unpinned class, so its exact parity is zero.
                total = 0
                decisions.append(dict(alpha=alpha, beta=beta,
                    mode="factor_swap_certified_zero", omitted_pins=[]))
            else:
                total = query(())
            interior = range(1, alpha-1)
            if total:
                bits = {i: query(((i, 1),)) for i in interior}
                method = "singleton_parity"
                decisions.append(dict(alpha=alpha, beta=beta, total_parity=1, mode=method))
            else:
                if alpha != beta:
                    decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                          mode="empty_unequal_class_under_promise"))
                    continue
                anchor = next((i for i in interior if query(((i, 1),))), None)
                if anchor is None:
                    decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                          mode="empty_equal_class_under_promise"))
                    continue
                bits = {anchor: 1}
                for i in interior:
                    if i != anchor:
                        bits[i] = query(((anchor, 1), (i, 1)))
                method = "isolated_two_pin_parity"
                decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                      mode=method, anchor=anchor))
            divisor = 1 + (1 << (alpha-1)) + sum(value << i for i, value in bits.items())
            if 1 < divisor < N and N % divisor == 0:
                return finish("factor", divisor=divisor, partner=N//divisor, method=method)
            return finish("verification_failed", candidate=divisor)
        return finish("no_factor_in_complete_classes")
    except Inconclusive as error:
        return finish("resource_limit", reason=str(error))
