#!/usr/bin/env python3
"""Exhaust all sparse directions at two declared fixed arithmetic covers.

Each direction is a separate capped trial from the same acquired cover.
No successful trial changes any later trial's input. Literal factors are
used only after all public trials, to label the geometric event exactly.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import affine_case_closure as cases
import adder_presentations as presentations
import boolean_linear_closure as closure


DECLARATIONS = [(10403, 7, 7, None), (10403, 7, 7, 0)]
MAX_DIRECTIONS = 15
MAX_CALLS_PER_TRIAL = 4


def dot(a, b):
    return (a & b).bit_count() & 1


def run_catalog(N, alpha, beta, tree_seed):
    plan = presentations.compression_plan(alpha, beta, tree_seed)
    assert plan['status'] == 'complete'
    circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan)
    assert circuit['status'] == 'built'
    prefix = cases.case_closure(circuit['variables'], circuit['equations'],
                                circuit['x_variables'], degree=2,
                                caps={'max_sweeps': 0})
    cover = prefix['final_cover']
    assert cover is not None and not cover['empty']
    r = cover['dimension']
    assert r >= 2
    pivots = {row.bit_length()-2 for row in cover['equations']}
    free = [bit for bit in range(alpha) if bit not in pivots]
    assert len(free) == r
    assert len(cover['directions']) == r
    assert all(dot(1 << free[i], vector) == int(i == j)
               for j, vector in enumerate(cover['directions']) for i in range(r))
    K = r*(r+1)//2
    if K > MAX_DIRECTIONS:
        return dict(status='resource_limit', reason='direction_count', prefix=prefix,
                    direction_count=K, max_directions=MAX_DIRECTIONS)
    labels = [None]+free
    masks = [sum(1 << labels[j] for j in (i, k) if labels[j] is not None)
             for i, k in combinations(range(r+1), 2)]
    assert len(masks) == len(set(masks)) == K
    augmented = circuit['equations']+[
        closure.affine_to_polynomial(row) for row in prefix['root_affine_rows']]
    trials = []
    for mask in masks:
        result = cases.case_closure(circuit['variables'], augmented,
                                    circuit['x_variables'], split_masks=[mask], degree=2,
                                    caps={'max_sweeps': 1, 'max_calls': MAX_CALLS_PER_TRIAL})
        final = result['final_cover']
        assert final is not None
        assert result['work']['closure_calls'] <= MAX_CALLS_PER_TRIAL
        trials.append(dict(mask=mask, result=result,
                           rank_drop=final['dimension'] < r,
                           baseline_reclosure_gain=result['baseline_cover']['dimension'] < r))
    # All public direction trials are complete before this diagnostic call.
    literal = presentations.literal_pairs(N, alpha, beta, {})
    assert len(literal) == 2
    p, q = [x for x, _ in literal]
    assert cases.contains(cover, p) and cases.contains(cover, q)
    t = sum(dot(1 << i, p ^ q) for i in free)
    assert 1 <= t <= r
    good = certified = progress = 0
    for trial in trials:
        same = dot(trial['mask'], p ^ q) == 0
        good += same
        final = trial['result']['final_cover']
        assert cases.contains(final, p) and cases.contains(final, q)
        empty_halves = []
        for step in trial['result']['steps']:
            assert step['linear_mask'] == trial['mask']
            for branch in step['branches']:
                actual = [x for x, _ in literal if dot(trial['mask'], x) == branch['value']]
                assert all(cases.contains(branch['cover'], x) for x in actual)
                if branch['cover']['empty']:
                    assert not actual
                    empty_halves.append(branch['value'])
        assert not empty_halves or same
        certified += bool(empty_halves)
        progress += trial['rank_drop']
        trial['diagnostic'] = dict(same_half=same, certified_empty_halves=empty_halves,
                                   factor_values=[dot(trial['mask'], x) for x, _ in literal])
    expected = (r-t)+(t*(t-1)//2)+((r-t)*(r-t-1)//2)
    assert good == expected and 3*good >= K
    return dict(status='complete', N=N, alpha=alpha, beta=beta, tree_seed=tree_seed,
                circuit_sha256=circuit['circuit_digest'], construction_plan=plan,
                build_work=circuit['build_work'], build_caps=circuit['caps'],
                prefix=prefix, initial_cover=cover, free_observed_coordinates=free,
                initial_rank=r, max_directions=MAX_DIRECTIONS,
                max_calls_per_trial=MAX_CALLS_PER_TRIAL, trials=trials,
                literal_pairs=literal,
                exact_fixed_cover_law=dict(total_directions=K, geometric_good=good,
                                           geometric_probability=str(Fraction(good, K)),
                                           diagnostic_difference_weight=t,
                                           certified_empty_halves=certified,
                                           geometric_conditional_refutation_rate=str(Fraction(certified, good)),
                                           rank_decreasing_trials=progress,
                                           rank_progress_probability=str(Fraction(progress, K))),
                work=dict(prefix_closure_calls=prefix['work']['closure_calls'],
                          trial_closure_calls=sum(x['result']['work']['closure_calls'] for x in trials),
                          trial_term_operations=sum(x['result']['work']['term_operations'] for x in trials),
                          trial_generated_rows=sum(x['result']['work']['generated_rows'] for x in trials),
                          trial_xor_bit_work=sum(x['result']['work']['xor_bit_work'] for x in trials),
                          trial_affine_bit_work=sum(x['result']['affine_work']['bit_work_bound'] for x in trials)),
                interpretation='Exact finite law for this fixed acquired cover, refuter and caps only.')


def checks():
    records = [run_catalog(*declaration) for declaration in DECLARATIONS]
    assert all(r['status'] == 'complete' for r in records)
    source = Path(__file__)
    return dict(schema='sparse-case-catalog-v1', all_passed=True,
                source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('affine_case_closure.py', 'adder_presentations.py',
                                           'boolean_linear_closure.py')},
                declarations=DECLARATIONS, records=records,
                summary=[dict(tree_seed=r['tree_seed'], law=r['exact_fixed_cover_law'], work=r['work'])
                         for r in records])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
