#!/usr/bin/env python3
"""Declared direct-multiplier controls for the same bounded iterative pool.

Only the public circuit presentation changes. Matrix degree, phase budgets,
and the three-round cap are inherited without enlargement.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as baseline
import iterated_case_pool as pool


TREES = [None, 0]


def run(seed):
    N, alpha, beta = 10403, 7, 7
    plan = presentations.compression_plan(alpha, beta, seed)
    circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan,
                                                caps=pool.PREFIX_CAPS)
    assert circuit['status'] == 'built'
    budget = pool.Budget()
    budget.start('public_direct_prefix')
    prefix = baseline.linear_closure(circuit['variables'], circuit['equations'],
                                     degree=2, caps=budget.closure_caps())
    budget.consume(prefix['work'])
    out = dict(N=N, alpha=alpha, beta=beta, tree_seed=seed, degree=2,
               presentation='direct', construction_plan=plan,
               circuit_sha256=circuit['circuit_digest'], prefix=prefix,
               build_work=circuit['build_work'], build_caps=circuit['caps'],
               public_parameters_only=True, round_cap=3)
    if prefix['status'] != 'inconclusive':
        return dict(out, status='prefix_'+prefix['status'], outer_budget=budget.record())
    assert prefix['reason'] == 'degree_stalled'
    chart, anchors = pool.chart_from_prefix(prefix)
    answer = pool.iterate([tuple(g) for g in circuit['equations']], chart, anchors,
                          circuit['x_variables'], 'sparse_observed', [], budget,
                          max_rounds=3)
    # No factor or satisfying assignment was an argument of any phase.
    literal = presentations.literal_pairs(N, alpha, beta, {})
    assert len(literal) == 2
    chart_checks = relation_checks = 0
    for x, y in literal:
        assignment = presentations.simulate(circuit, x, y)
        charts = [(answer['final_chart'], answer['final_anchors'])]
        for record in answer['rounds']:
            charts.append((record['chart_before'], record['anchors_before']))
            if 'chart_after' in record:
                charts.append((record['chart_after'], record['anchors_after']))
            for g in record.get('lifted_equations', []):
                assert not baseline.evaluate(g, assignment)
                relation_checks += 1
        for retained_chart, retained_anchors in charts:
            parameter = sum(((assignment >> v) & 1) << j for j, v in enumerate(retained_anchors))
            assert pool.reconstruct(retained_chart, parameter) == assignment
            chart_checks += 1
        assert all(not baseline.evaluate(g, assignment) for g in answer['installed_equations'])
    checked = []
    if answer['status'] == 'complete':
        for assignment in answer['solutions']:
            assert all(not baseline.evaluate(g, assignment) for g in circuit['equations'])
            x = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['x_variables']))
            y = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['y_variables']))
            assert 1 < x < N and x*y == N
            checked.append([x, y])
        assert sorted(checked) == literal
    return dict(out, status='completed_experiment', result=answer,
                checked_factor_pairs=checked, literal_pairs=literal,
                diagnostic_chart_checks=chart_checks, diagnostic_relation_checks=relation_checks,
                outer_budget=budget.record())


def checks():
    records = [run(seed) for seed in TREES]
    source = Path(__file__)
    return dict(schema='iterated-case-direct-v1', all_passed=True,
                source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('iterated_case_pool.py', 'shared_case_matrix.py',
                                           'case_split_examples.py', 'boolean_linear_closure.py',
                                           'adder_presentations.py')},
                declared_trees=TREES, records=records,
                summary=[dict(tree_seed=r['tree_seed'], status=r['status'],
                              result_status=r.get('result', {}).get('status'),
                              result_reason=r.get('result', {}).get('reason'),
                              checked_factor_pairs=r.get('checked_factor_pairs', []),
                              outer_work=r['outer_budget']['used']) for r in records])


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
