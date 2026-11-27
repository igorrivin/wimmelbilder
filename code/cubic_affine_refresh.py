#!/usr/bin/env python3
"""Install the three certified cubic-pass affine rows, then one D2 refresh.

Both declared saved charts are continued, with the same 16-candidate
projected readout before and after. Prior acquisition remains charged.
No quadratic saturation or additional cubic pass is performed.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as baseline
import iterated_case_pool as previous


ROOT = Path(__file__).parent
PRIOR = ROOT/'results/batched-case-pool-checks.json'
CUBIC = ROOT/'results/cubic-affine-quotient-checks.json'
CANDIDATE_CAP = 16


def bound_record(path, source):
    data = json.loads(path.read_text())
    assert data['source_sha256'] == sha256((ROOT/source).read_bytes()).hexdigest()
    for name, digest in data['dependencies'].items():
        assert digest == sha256((ROOT/name).read_bytes()).hexdigest()
    return data


def continue_chart(prior, cubic):
    saved, circuit = prior['result'], prior['circuit']
    chart, anchors = saved['final_chart'], saved['final_anchors']
    original = [tuple(g) for g in circuit['equations']]
    installed = [tuple(g) for g in saved['installed_equations']]
    answer = cubic['result']
    assert answer['status'] == 'complete' and answer['complete_affine_space']
    assert prior['public_parameters'] == cubic['public_parameters']
    budget = previous.Budget()
    residual = previous.substitute_original(original, installed, chart, budget, 'rebuild_residual')
    assert residual['status'] == 'complete'
    assert residual['residual'] == cubic['residual_rebuild']['residual']
    generators = answer['normalized_generators']
    assert sorted(map(tuple, generators)) == sorted(map(tuple, residual['residual']))

    # Replay certificates against the actual residuals before installing rows.
    budget.start('replay_affine_certificates')
    rows = answer['verified_affine_rows']
    term_visits = sum(len(generators[index//(len(anchors)+1)])
                      for row in rows for index in row['source_indices'])
    witness_bit_charge = sum(max(1, row['witness'].bit_length())*(len(row['source_indices'])+2)
                             for row in rows)
    bit_charge = 4*max(1, len(anchors))*term_visits+witness_bit_charge
    if term_visits > budget.remaining('term_operations') or bit_charge > budget.remaining('xor_and_merge_bit_work'):
        raise previous.OuterLimit('certificate_replay')
    budget.consume(dict(term_operations=term_visits), bit_charge)
    for row in rows:
        expanded = set()
        assert row['witness'] == sum(1 << i for i in row['source_indices'])
        for index in row['source_indices']:
            gi, j = divmod(index, len(anchors)+1)
            multiplier = 0 if j == 0 else 1 << (j-1)
            for term in generators[gi]:
                product = term | multiplier
                if product in expanded:
                    expanded.remove(product)
                else:
                    expanded.add(product)
        assert sorted(expanded) == row['polynomial']
        assert baseline.affine_row(row['polynomial']) == row['affine_row']

    before = presentations.projected_divisor_readout(circuit,
        dict(expressions=chart, status=saved['status'], reason=saved['reason']),
        max_candidates=CANDIDATE_CAP)
    learned = [previous.lift_row(row['affine_row'], anchors) for row in rows]
    installed += [g for g in learned if g not in installed]
    budget.start('one_degree_two_refresh')
    refresh = baseline.linear_closure(len(anchors),
        residual['residual']+[row['polynomial'] for row in rows],
        degree=2, caps=budget.closure_caps())
    budget.consume(refresh['work'])
    composition = previous.compose_refresh(chart, anchors, refresh, installed, budget)
    assert composition['status'] == 'complete' and composition['enforces_all_installed']
    new_chart, new_anchors = composition['chart'], composition['anchors']
    after = presentations.projected_divisor_readout(circuit,
        dict(expressions=new_chart, status=refresh['status'], reason=refresh['reason']),
        max_candidates=CANDIDATE_CAP)

    # Literal factor enumeration is an after-result diagnostic only.
    p = prior['public_parameters']
    literal = presentations.literal_pairs(p['N'], p['alpha'], p['beta'], {})
    chart_checks = relation_checks = 0
    for x, y in literal:
        assignment = presentations.simulate(circuit, x, y)
        for current, current_anchors in ((chart, anchors), (new_chart, new_anchors)):
            parameter = sum(((assignment >> v) & 1) << i for i, v in enumerate(current_anchors))
            assert previous.reconstruct(current, parameter) == assignment
            chart_checks += 1
        for equation in original+installed:
            assert not baseline.evaluate(equation, assignment)
            relation_checks += 1
    if after['status'] == 'complete':
        assert sorted(after['factor_pairs']) == literal
    for key in ('generated_rows', 'term_operations', 'bitset_xors', 'xor_and_merge_bit_work'):
        assert sum(phase.get('increments', {}).get(key, 0) for phase in budget.history) == budget.used[key]
    return dict(public_parameters=p, prior_public_acquisition_work=prior['outer_budget']['used'],
        prior_public_construction_work=prior['construction_work'],
        cubic_residual_rebuild_work=cubic['residual_rebuild_budget']['used'],
        cubic_pass_work=answer['work'], continuation_budget=budget.record(),
        residual_rebuild=residual, certificate_replay=dict(rows=len(rows), term_visits=term_visits,
            witness_bit_charge=witness_bit_charge, conservative_bit_charge=bit_charge, all_exact=True),
        lifted_new_equations=[list(g) for g in learned], refresh=refresh, composition=composition,
        initial_full_dimension=len(anchors), final_full_dimension=len(new_anchors),
        before_readout=before, after_readout=after,
        readout_work_scope='Both readouts are additionally charged in their separate complete work records.',
        no_factors_supplied=True, no_additional_cubic_pass=True, no_quadratic_saturation=True,
        post_result_diagnostics=dict(literal_pairs=literal, chart_checks=chart_checks,
                                     original_and_installed_equation_checks=relation_checks))


def checks():
    prior = bound_record(PRIOR, 'batched_case_pool.py')
    cubic = bound_record(CUBIC, 'cubic_affine_quotient.py')
    assert cubic['prior_artifact']['sha256'] == sha256(PRIOR.read_bytes()).hexdigest()
    assert len(prior['arithmetic_controls']) == len(cubic['actual_controls']) == 2
    records = [continue_chart(p, c) for p, c in zip(prior['arithmetic_controls'], cubic['actual_controls'])]
    return dict(schema='cubic-affine-refresh-v1', all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        dependencies={name: sha256((ROOT/name).read_bytes()).hexdigest() for name in
            ('adder_presentations.py', 'boolean_linear_closure.py', 'iterated_case_pool.py',
             'batched_case_pool.py', 'cubic_affine_quotient.py')},
        prior_artifacts={p.name: sha256(p.read_bytes()).hexdigest() for p in (PRIOR, CUBIC)},
        candidate_cap=CANDIDATE_CAP, records=records,
        summary=[dict(tree_seed=r['public_parameters']['tree_seed'],
            full_dimension=[r['initial_full_dimension'], r['final_full_dimension']],
            projected_dimension=[r['before_readout']['projection_dimension'],
                                 r['after_readout']['projection_dimension']],
            closure_status=r['refresh']['status'], closure_reason=r['refresh']['reason'],
            readout_status=r['after_readout']['status'], factor_pairs=r['after_readout'].get('factor_pairs', []))
            for r in records])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = checks()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
