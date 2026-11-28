#!/usr/bin/env python3
"""Exact interval bisection on the distinct odd-semiprime promise.

The sole arithmetic input is N. All inverse-chart queries share one trial
budget. A resource exit returns no inferred factor. This deterministic
implementation has no random success law and no polynomial-time claim.
"""

from math import isqrt

from inverse_affine_charts import count_inverse_intervals


DEFAULT_CAPS = {
    "max_input_bits": 4096,
    "max_nodes": 100000,
    "max_trace_records": 100000,
    "max_bit_work": 2000000000,
}


def factor_by_inverse_intervals(N, *, caps=None):
    if type(N) is not int or N < 3 or N % 2 != 1:
        raise ValueError("an odd integer N >= 3 is required")
    limits = dict(DEFAULT_CAPS)
    if caps is not None:
        if not isinstance(caps, dict) or set(caps) - set(limits):
            raise ValueError("unknown caps")
        limits.update(caps)
    if any(type(v) is not int or v < 0 for v in limits.values()):
        raise ValueError("caps must be nonnegative integers")
    n = N.bit_length()
    work = {"bit_work": 0, "wrapper_bit_work": 0, "nodes": 0,
            "trace_records": 0, "queries": 0}
    records = []
    result = {"N": N, "input_bits": n, "caps": limits,
              "work": work, "queries": records}

    def stop(reason):
        return dict(result, status="resource_limit", reason=reason)

    def charge(amount):
        work["wrapper_bit_work"] += amount
        work["bit_work"] += amount
        return work["bit_work"] <= limits["max_bit_work"]

    if n > limits["max_input_bits"]:
        return stop("max_input_bits")
    # Conservative selected proxy for input, square root and bounds.
    if not charge(8 * (n + 1) ** 3):
        return stop("max_bit_work")
    root = isqrt(N)
    if root * root == N:
        return dict(result, status="outside_promise", reason="square")
    lo, hi = 2, root + 1
    m = n + (n + 1) // 2
    result.update(modulus_bits=m, initial_interval=[lo, hi], target=[2, N])
    while hi - lo > 1:
        if not charge(8 * (m + 1) ** 2):
            return stop("max_bit_work")
        middle = (lo + hi) // 2
        query_caps = {
            "max_word_bits": m,
            "max_input_bits": max(n, m + 1),
            "max_nodes": max(0, limits["max_nodes"] - work["nodes"]),
            "max_trace_records": max(0, limits["max_trace_records"] - work["trace_records"]),
            "max_bit_work": max(0, limits["max_bit_work"] - work["bit_work"]),
        }
        answer = count_inverse_intervals(N, m, (lo, middle), (2, N), caps=query_caps)
        work["queries"] += 1
        work["nodes"] += answer["work"]["nodes"]
        work["trace_records"] += len(answer["trace"])
        work["bit_work"] += answer["work"]["bit_work"]
        records.append({"before": [lo, hi], "queried_interval": [lo, middle],
                        "answer": answer})
        if answer["status"] != "complete":
            return stop(answer["reason"])
        count = answer["count"]
        if count not in (0, 1):
            return dict(result, status="outside_promise", reason="multiple_proper_factors")
        if count:
            hi = middle
        else:
            lo = middle
        records[-1]["after"] = [lo, hi]
    if not charge(4 * (n + 1) ** 2):
        return stop("max_bit_work")
    quotient, remainder = divmod(N, lo)
    result["final_interval"] = [lo, hi]
    if remainder == 0 and 1 < lo < N:
        return dict(result, status="factor", factor=lo, cofactor=quotient)
    return dict(result, status="outside_promise", reason="final_word_not_a_divisor")
