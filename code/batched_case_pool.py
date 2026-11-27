#!/usr/bin/env python3
"""Fixed batches of at most eight inherited-case selectors, then one refresh.

Residual generators are identical across a round's batches. There is no
inter-batch feedback. Repeated base construction and the final Gaussian union
are charged to the same outer budget as preprocessing and refresh.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as baseline
import case_split_examples as examples
import iterated_case_pool as previous
import shared_case_matrix as shared


BATCH_SIZE = 8
DECLARED_TREES = [None, 0]


def sparse_catalog(chart, observed):
    basis, coordinates, sources = {}, [], []
    for bit, variable in enumerate(observed):
        row = chart[variable] >> 1
        while row:
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                coordinates.append(chart[variable])
                sources.append(dict(observed_bit=bit, original_variable=variable))
                break
            row ^= basis[pivot]
    # The current inherited matrix has at most 48 variables. Its full sparse
    # catalogue therefore has at most 1176 entries; no exponential catalogue.
    if len(coordinates) > shared.CAPS['max_variables']:
        raise previous.OuterLimit('catalogue_dimension')
    entries = [(value, dict(kind='singleton', coordinates=[i], sources=[sources[i]]))
               for i, value in enumerate(coordinates)]
    entries += [(coordinates[i] ^ coordinates[j],
                 dict(kind='pair', coordinates=[i, j], sources=[sources[i], sources[j]]))
                for i in range(len(coordinates)) for j in range(i+1, len(coordinates))]
    assert all(value >> 1 for value, _ in entries)
    return [baseline.affine_to_polynomial(value) for value, _ in entries], dict(
        independent_coordinates=len(coordinates), coordinate_sources=sources,
        full_catalogue_size=len(entries), truncated=False,
        labels=[label for _, label in entries],
        batches=[list(range(start, min(start+BATCH_SIZE, len(entries))))
                 for start in range(0, len(entries), BATCH_SIZE)])


def charged_union(row_lists, width, budget, label):
    """Gaussian row-span union, with preflighted row/XOR/bit/storage bounds."""
    budget.start(label)
    row_count = sum(len(rows) for rows in row_lists)
    bit_bound = row_count*width*width
    xor_bound = row_count*width
    storage_bound = (row_count+3*width+8)*width
    plan = dict(input_rows=row_count, width=width, xor_bound=xor_bound,
                charged_bit_bound=bit_bound, logical_storage_bit_bound=storage_bound)
    if row_count > budget.remaining('generated_rows'):
        return dict(status='resource_limit', reason='union_rows', plan=plan)
    if xor_bound > budget.remaining('bitset_xors'):
        return dict(status='resource_limit', reason='union_xor_reservation', plan=plan)
    if bit_bound > budget.remaining('xor_and_merge_bit_work'):
        return dict(status='resource_limit', reason='union_bit_reservation', plan=plan)
    if storage_bound > shared.CAPS['max_matrix_bits']:
        return dict(status='resource_limit', reason='union_storage', plan=plan)
    basis = {}
    work = dict(generated_rows=0, bitset_xors=0, xor_bit_work=0, pivot_tests=0)
    for rows in row_lists:
        for row in rows:
            if type(row) is not int or row < 0 or row.bit_length() > width:
                raise ValueError('affine row outside declared width')
            work['generated_rows'] += 1
            while row:
                work['pivot_tests'] += 1
                pivot = row.bit_length()-1
                if pivot not in basis:
                    basis[pivot] = row
                    break
                other = basis[pivot]
                work['bitset_xors'] += 1
                work['xor_bit_work'] += max(row.bit_length(), other.bit_length())
                row ^= other
    assert work['bitset_xors'] <= xor_bound and work['xor_bit_work'] <= bit_bound
    # Charge the reserved bound in the bit ledger, and actual XOR/row counts.
    budget.consume(work, bit_bound-work['xor_bit_work'])
    return dict(status='complete', affine_rows=list(basis.values()), rank=len(basis),
                work=work, plan=plan, bit_charge_uses_preflight_bound=True)


def batched_pool(variables, equations, selectors, budget, label):
    if not selectors:
        return dict(status='complete', batches=[], pooled_affine_rows=[], no_selectors=True)
    records = []
    immutable_digest = previous.digest(equations)
    try:
        for start in range(0, len(selectors), BATCH_SIZE):
            batch = selectors[start:start+BATCH_SIZE]
            assert 1 <= len(batch) <= BATCH_SIZE
            budget.start(f'{label}:batch{len(records)}')
            caps = budget.pool_caps(variables, len(batch))
            result = shared.pool(variables, equations, batch, degree=2, caps=caps)
            budget.consume(result['work'], result.get('affine_merge_bit_bound', 0))
            records.append(dict(selector_indices=list(range(start, start+len(batch))),
                                residual_equations_sha256=immutable_digest, result=result))
            assert previous.digest(equations) == immutable_digest
            if result['status'] != 'complete':
                return dict(status='resource_limit', reason='inner_pool', batches=records)
        base_digests = {record['result']['base']['digest'] for record in records}
        assert len(base_digests) == 1
        first_plan = records[0]['result']['plan']
        base_rows, pin_rows = first_plan['base_rows'], first_plan['pin_rows_per_branch']
        expected = len(records)*base_rows+2*len(selectors)*pin_rows
        actual = sum(record['result']['work']['generated_rows'] for record in records)
        assert actual == expected
        combined = charged_union([record['result']['pooled_affine_rows'] for record in records],
                                 variables+1, budget, label+':union')
        common = dict(batches=records, union=combined, matrix_generated_rows=actual,
                      repeated_base_rows=len(records)*base_rows,
                      row_formula=dict(batches=len(records), base_rows=base_rows,
                                       selectors=len(selectors), pin_rows_per_branch=pin_rows,
                                       expected_generated_rows=expected),
                      common_residual_sha256=immutable_digest, inter_batch_feedback=False)
        if combined['status'] != 'complete':
            return dict(common, status='resource_limit', reason='union')
        return dict(common, status='complete', pooled_affine_rows=combined['affine_rows'])
    except previous.OuterLimit as exc:
        return dict(status='resource_limit', reason='outer_'+exc.reason, batches=records)


def iterate_batched(original, initial_chart, initial_anchors, observed, budget, max_rounds=3):
    if type(max_rounds) is not int or not 0 <= max_rounds <= 3:
        raise ValueError('at most three declared rounds')
    chart, anchors, installed = list(initial_chart), list(initial_anchors), []
    records = []
    starting_work = dict(budget.used)

    def finish(status, reason):
        return dict(status=status, reason=reason, rounds=records,
                    initial_full_dimension=len(initial_anchors), final_full_dimension=len(anchors),
                    initial_projection=previous.projection(initial_chart, observed),
                    final_projection=previous.projection(chart, observed),
                    final_chart=chart, final_anchors=anchors,
                    installed_equations=[list(g) for g in installed],
                    iteration_work={key: budget.used[key]-starting_work[key] for key in budget.used},
                    no_count_inferred=status != 'complete')

    try:
        for round_index in range(max_rounds):
            old_chart, old_anchors = list(chart), list(anchors)
            record = dict(round=round_index, chart_before=chart, anchors_before=anchors,
                          full_dimension_before=len(anchors),
                          projection_before=previous.projection(chart, observed))
            records.append(record)
            residual = previous.substitute_original(original, installed, chart, budget,
                                                    f'round{round_index}:substitute')
            record['substitution'] = residual
            if residual['status'] != 'complete':
                return finish('resource_limit', 'substitution')
            selectors, selection = sparse_catalog(chart, observed)
            record['selection'] = selection
            record['selectors'] = [list(ell) for ell in selectors]
            if not selectors:
                return finish('inconclusive', 'no_nonconstant_selector')
            pooled = batched_pool(len(anchors), residual['residual'], selectors, budget,
                                  f'round{round_index}:pool')
            record['pool'] = pooled
            if pooled['status'] != 'complete':
                return finish('resource_limit', 'batched_pool')
            rows = pooled['pooled_affine_rows']
            record['new_relation_rank'] = len(examples.row_basis(rows))
            lifted = [previous.lift_row(row, anchors) for row in rows]
            record['lifted_equations'] = [list(g) for g in lifted]
            if not rows:
                record['full_dimension_after'] = len(anchors)
                record['projection_after'] = previous.projection(chart, observed)
                return finish('inconclusive', 'no_common_affine_gain')
            for equation in lifted:
                if equation not in installed:
                    installed.append(equation)
            budget.start(f'round{round_index}:refresh')
            refresh_equations = residual['residual']+[list(baseline.affine_to_polynomial(row)) for row in rows]
            refresh = baseline.linear_closure(len(anchors), refresh_equations, degree=2,
                                              caps=budget.closure_caps())
            budget.consume(refresh['work'])
            record['refresh'] = refresh
            if refresh.get('reason') == 'derived_contradiction':
                result = finish('complete', 'derived_contradiction')
                result.update(count=0, solutions=[])
                return result
            composition = previous.compose_refresh(chart, anchors, refresh, installed, budget)
            record['composition'] = composition
            if composition['status'] != 'complete':
                return finish('resource_limit', 'chart_composition')
            chart, anchors = composition['chart'], composition['anchors']
            record.update(chart_after=chart, anchors_after=anchors,
                          full_dimension_after=len(anchors),
                          projection_after=previous.projection(chart, observed))
            if refresh['status'] == 'resource_limit':
                return finish('resource_limit', 'refresh')
            assert composition['enforces_all_installed']
            if refresh['status'] == 'complete':
                solutions = [previous.reconstruct(old_chart, point) for point in refresh['solutions']]
                term_checks = len(solutions)*sum(len(g) for g in original+installed)
                bit_charge = 4*max(1, len(chart))*term_checks
                if term_checks > budget.remaining('term_operations'):
                    return finish('resource_limit', 'original_verification_terms')
                if bit_charge > budget.remaining('xor_and_merge_bit_work'):
                    return finish('resource_limit', 'original_verification_bits')
                budget.consume(dict(term_operations=term_checks), bit_charge)
                record['original_verification'] = dict(candidates=len(solutions),
                    term_operations=term_checks, conservative_bit_charge=bit_charge)
                assert all(not baseline.evaluate(g, point) for point in solutions for g in original+installed)
                result = finish('complete', 'verified_candidates')
                result.update(count=len(solutions), solutions=solutions)
                return result
            if len(anchors) >= len(old_anchors):
                return finish('inconclusive', 'no_full_rank_decrease')
        return finish('inconclusive', 'round_cap')
    except previous.OuterLimit as exc:
        return finish('resource_limit', 'outer_'+exc.reason)


def direct_control(seed):
    N, alpha, beta = 10403, 7, 7
    plan = presentations.compression_plan(alpha, beta, seed)
    circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan,
                                               caps=previous.PREFIX_CAPS)
    assert circuit['status'] == 'built'
    budget = previous.Budget()
    budget.start('public_direct_prefix')
    prefix = baseline.linear_closure(circuit['variables'], circuit['equations'],
                                     degree=2, caps=budget.closure_caps())
    budget.consume(prefix['work'])
    common = dict(public_parameters=dict(N=N, alpha=alpha, beta=beta, tree_seed=seed,
                                        presentation='direct', degree=2, max_rounds=3, batch_size=BATCH_SIZE),
                  construction_plan=plan, circuit=circuit, prefix=prefix,
                  construction_work=circuit['build_work'],
                  construction_caps=circuit['caps'], no_factors_supplied=True)
    if prefix['status'] != 'inconclusive':
        return dict(common, status='prefix_'+prefix['status'], outer_budget=budget.record())
    assert prefix['reason'] == 'degree_stalled'
    chart, anchors = previous.chart_from_prefix(prefix)
    assert len(anchors) == 48
    answer = iterate_batched([tuple(g) for g in circuit['equations']], chart, anchors,
                             circuit['x_variables'], budget, max_rounds=3)
    checked_pairs = []
    if answer['status'] == 'complete':
        for assignment in answer['solutions']:
            x = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['x_variables']))
            y = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['y_variables']))
            assert 1 < x < N and x*y == N
            checked_pairs.append([x, y])
    # Diagnostic factors are acquired only AFTER the production result.
    literal = presentations.literal_pairs(N, alpha, beta, {})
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
        for candidate_chart, candidate_anchors in charts:
            parameter = sum(((assignment >> v) & 1) << i for i, v in enumerate(candidate_anchors))
            assert previous.reconstruct(candidate_chart, parameter) == assignment
            chart_checks += 1
        assert all(not baseline.evaluate(g, assignment) for g in answer['installed_equations'])
    if answer['status'] == 'complete':
        assert sorted(checked_pairs) == literal
    for key in ('generated_rows', 'term_operations', 'bitset_xors', 'xor_and_merge_bit_work'):
        assert sum(phase.get('increments', {}).get(key, 0) for phase in budget.history) == budget.used[key]
    return dict(common, status='completed_experiment', result=answer,
                checked_factor_pairs=checked_pairs, outer_budget=budget.record(),
                post_result_diagnostics=dict(literal_pairs=literal, chart_checks=chart_checks,
                                             relation_checks=relation_checks))


def synthetic_equivalence():
    records = []
    for k in (1, 2):
        names, equations, _, targets, observed = examples.family(k)
        if k == 1:
            observed = list(range(len(names)))  # rank four, ten selectors
        chart = [1 << (i+1) for i in range(len(names))]
        selectors, selection = sparse_catalog(chart, observed)
        budget = previous.Budget()
        batched = batched_pool(len(names), [list(g) for g in equations], selectors, budget, f'synthetic{k}')
        assert batched['status'] == 'complete' and len(batched['batches']) == 2
        whole = shared.pool(len(names), equations, selectors, degree=2)
        assert whole['status'] == 'complete'
        assert examples.same_span(batched['pooled_affine_rows'], whole['pooled_affine_rows'])
        assert examples.same_span(batched['pooled_affine_rows'], targets)
        whole_by_selector = {tuple(split['selector']): split for split in whole['splits']}
        for batch in batched['batches']:
            for split in batch['result']['splits']:
                original = whole_by_selector[tuple(split['selector'])]
                assert examples.same_span(split['merged_affine_rows'], original['merged_affine_rows'])
                for branch, reference in zip(split['branches'], original['branches']):
                    assert branch['basis_digest'] == reference['basis_digest']
        assert batched['matrix_generated_rows']-whole['work']['generated_rows'] == whole['plan']['base_rows']
        records.append(dict(k=k, selection=selection, batched=batched, whole=whole,
                            exact_same_span=True, repeated_base_rows_charged=True,
                            outer_budget=budget.record()))
    return records


def checks():
    controls = [direct_control(seed) for seed in DECLARED_TREES]
    synthetic = synthetic_equivalence()
    cap_records = []
    names, equations, _, _, observed = examples.family(1)
    chart = [1 << (i+1) for i in range(len(names))]
    selectors, _ = sparse_catalog(chart, list(range(len(names))))
    for override in ({'max_phase_calls': 0}, {'max_generated_rows': 0},
                     {'max_term_operations': 0}, {'max_bitset_xors': 0},
                     {'max_xor_and_merge_bit_work': 0}):
        budget = previous.Budget(override)
        result = batched_pool(len(names), [list(g) for g in equations], selectors, budget, 'capped')
        assert result['status'] == 'resource_limit' and 'pooled_affine_rows' not in result
        cap_records.append(dict(overrides=override, result=result, outer_budget=budget.record()))
    # The union has its own row/XOR/bit reservations after completed batches.
    union_caps = []
    for override in ({'max_generated_rows': 0}, {'max_bitset_xors': 0},
                     {'max_xor_and_merge_bit_work': 0}):
        budget = previous.Budget(override)
        result = charged_union([[3, 5], [6]], 3, budget, 'capped_union')
        assert result['status'] == 'resource_limit' and 'affine_rows' not in result
        union_caps.append(dict(overrides=override, result=result, outer_budget=budget.record()))
    source = Path(__file__)
    return dict(schema='batched-case-pool-v1', source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('adder_presentations.py', 'boolean_linear_closure.py',
                                           'case_split_examples.py', 'iterated_case_pool.py', 'shared_case_matrix.py')},
                declared_trees=DECLARED_TREES, batch_size=BATCH_SIZE,
                arithmetic_controls=controls, synthetic_controls=synthetic,
                resource_records=cap_records, union_resource_records=union_caps,
                summary=dict(controls=[dict(tree_seed=r['public_parameters']['tree_seed'],
                                  status=r.get('result', {}).get('status', r['status']),
                                  reason=r.get('result', {}).get('reason'),
                                  rounds=len(r.get('result', {}).get('rounds', [])),
                                  full_dimension=r.get('result', {}).get('final_full_dimension'),
                                  projected_rank=r.get('result', {}).get('final_projection', {}).get('rank'),
                                  checked_factor_pairs=r.get('checked_factor_pairs', []),
                                  outer_work=r['outer_budget']['used']) for r in controls],
                             synthetic_equalities=len(synthetic), cap_controls=len(cap_records)+len(union_caps),
                             no_cap_increases=True, no_inter_batch_feedback=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
