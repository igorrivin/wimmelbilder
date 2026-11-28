#!/usr/bin/env python3
"""Exact first/last incidence schedule for the raw witnessed carry source.

This uses all variables in each polynomial and its witness, before affine
preprocessing or term normalization. It is a conservative raw schedule,
not the normalized balanced compiler's dynamically acquired leaf plan.
"""
from collections import Counter
from hashlib import sha256
from struct import pack
import carry_state_source as source


def occurrence_span(variable, alpha, beta):
    variables = alpha * beta
    if type(variable) is not int or not 0 <= variable < variables:
        raise ValueError('variable outside raw source')
    j, t = divmod(variable, alpha)
    if j == 0:
        first = max(0, t - 1)
        last = (beta - 1) * alpha + t
        if t == 0:
            last = variables
        elif t == alpha - 1:
            last = variables + 1
    else:
        first = (j - 1) * alpha + t
        last = j * alpha + (alpha - 1 if t == 0 else t)
        if j == beta - 1 and t == 0:
            last = variables + 2
    return first, last


def owner_interval(first, last, leaves):
    if not 0 <= first <= last < leaves:
        raise ValueError('invalid incidence interval')
    start, stop, depth, tests = 0, leaves, 0, 0
    while stop - start > 1:
        middle = (start + stop) // 2
        tests += 1
        if last < middle:
            stop = middle
        elif first >= middle:
            start = middle
        else:
            break
        depth += 1
    return start, stop, depth, tests


def acquire(N, alpha, beta, *, max_variables=4194304):
    source.validate(N, alpha, beta, {})
    variables, leaves = alpha * beta, alpha * beta + 3
    if variables > max_variables or leaves >= 1 << 32:
        return dict(status='resource_limit',reason='schedule_variables',visited_variables=0)
    owners, depths = Counter(), Counter()
    digest = sha256()
    work = Counter()
    midpoint = leaves // 2
    crossings = protected_crossings = 0
    examples = []
    sample_ids = sorted(set((0, alpha-1, alpha, alpha+1, variables//2,
                            min(variables-1, variables//2+alpha), variables-1)))
    for variable in range(variables):
        first, last = occurrence_span(variable, alpha, beta)
        start, stop, depth, tests = owner_interval(first, last, leaves)
        protected = variable < alpha
        cross = first < midpoint <= last
        crossings += cross
        protected_crossings += protected and cross
        if not protected:
            owners[(start, stop)] += 1
            depths[depth] += 1
        digest.update(pack('>6I', variable, first, last, start, stop, int(protected)))
        work['span_evaluations'] += 1
        work['lca_comparisons'] += tests
        work['descriptor_bytes_hashed'] += 24
        work['integer_bit_proxy'] += (8 + 6*tests) * max(1, leaves.bit_length())
        if variable in sample_ids:
            examples.append(dict(variable=variable,first=first,last=last,owner=[start,stop],
                                 depth=depth,protected=protected))
    assert sum(owners.values()) == variables-alpha
    return dict(status='complete',variables=variables,leaves=leaves,protected_variables=alpha,
                private_variables=variables-alpha,visited_variables=variables,
                root_midpoint=midpoint,root_shared_variables=crossings,
                root_shared_protected=protected_crossings,
                root_shared_private=crossings-protected_crossings,
                occupied_private_owner_nodes=len(owners),private_owner_depths=dict(sorted(depths.items())),
                owner_counts=[dict(interval=list(key),variables=value) for key,value in sorted(owners.items())],
                ownership_sha256=digest.hexdigest(),work=dict(work),examples=examples,
                scope='Exact raw witness-incidence ownership only; no affine preprocessing, message contraction, profile measurement or factor readout.')
