#!/usr/bin/env python3
"""Bounded repeated inherited-D2 pools and full affine-chart refreshes.

The immutable original quadratics are resubstituted every round. All pooled
global relations are retained, including internal-wire relations. One
aggregate budget is shared by both declared arithmetic policies.
"""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import boolean_linear_closure as baseline
import case_split_examples as examples
import shared_case_matrix as shared


OUTER_CAPS = dict(max_phase_calls=20, max_generated_rows=20000,
                  max_term_operations=1000000, max_bitset_xors=1000000,
                  max_xor_and_merge_bit_work=1000000000)
PREFIX_CAPS = dict(max_variables=256, max_columns=2000, max_generated_rows=5000,
                   max_matrix_bits=5000000, max_term_operations=1000000,
                   max_bitset_xors=1000000, max_xor_bit_work=1000000000)


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class OuterLimit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Budget:
    def __init__(self, caps=None):
        self.caps = dict(OUTER_CAPS)
        if caps:
            if any(key not in self.caps for key in caps):
                raise ValueError('unknown outer cap')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('outer caps must be nonnegative integers')
        self.used = dict(phase_calls=0, generated_rows=0, term_operations=0,
                         bitset_xors=0, xor_and_merge_bit_work=0)
        self.history = []

    def start(self, label):
        if self.used['phase_calls'] >= self.caps['max_phase_calls']:
            raise OuterLimit('phase_calls')
        self.used['phase_calls'] += 1
        self.history.append(dict(phase=label, before=dict(self.used)))

    def remaining(self, key):
        return self.caps['max_'+key]-self.used[key]

    def closure_caps(self):
        caps = dict(PREFIX_CAPS)
        caps.update(max_generated_rows=min(caps['max_generated_rows'], self.remaining('generated_rows')),
                    max_term_operations=min(caps['max_term_operations'], self.remaining('term_operations')),
                    max_bitset_xors=min(caps['max_bitset_xors'], self.remaining('bitset_xors')),
                    max_xor_bit_work=min(caps['max_xor_bit_work'], self.remaining('xor_and_merge_bit_work')))
        return caps

    def pool_caps(self, variables, selector_count):
        reserve = 8*(selector_count+1)*(variables+1)**3
        if reserve > self.remaining('xor_and_merge_bit_work'):
            raise OuterLimit('affine_merge_reservation')
        caps = dict(shared.CAPS)
        caps.update(max_rows=min(caps['max_rows'], self.remaining('generated_rows')),
                    max_term_operations=min(caps['max_term_operations'], self.remaining('term_operations')),
                    max_bitset_xors=min(caps['max_bitset_xors'], self.remaining('bitset_xors')),
                    max_xor_bit_work=min(caps['max_xor_bit_work'],
                                        self.remaining('xor_and_merge_bit_work')-reserve),
                    max_affine_merge_bit_work=min(caps['max_affine_merge_bit_work'], reserve))
        return caps

    def consume(self, work, merge_bits=0):
        increments = dict(generated_rows=work.get('generated_rows', 0),
                          term_operations=work.get('term_operations', 0),
                          bitset_xors=work.get('bitset_xors', 0),
                          xor_and_merge_bit_work=work.get('xor_bit_work', 0)+merge_bits)
        for key, value in increments.items():
            if value > self.remaining(key):
                raise AssertionError('callee exceeded its remaining aggregate allowance')
            self.used[key] += value
        self.history[-1]['after'] = dict(self.used)
        accumulated = self.history[-1].setdefault('increments', {key: 0 for key in increments})
        for key, value in increments.items():
            accumulated[key] += value

    def record(self):
        return dict(caps=self.caps, used=dict(self.used), phases=self.history)


def local_chart(expressions, active):
    mapping = {old: new for new, old in enumerate(active)}
    out = []
    for expression in expressions:
        new = expression & 1
        for old in baseline.active_variables([expression]):
            if old not in mapping:
                raise AssertionError('chart contains a discarded parameter')
            new ^= 1 << (mapping[old]+1)
        out.append(new)
    return out


def chart_from_prefix(prefix):
    expressions = prefix['expressions']
    active = baseline.active_variables(expressions)
    chart = local_chart(expressions, active)
    assert all(chart[old] == 1 << (i+1) for i, old in enumerate(active))
    return chart, active


def reconstruct(chart, parameter):
    parameter = 1 | (parameter << 1)
    return sum(((expression & parameter).bit_count() & 1) << i
               for i, expression in enumerate(chart))


def projection(chart, observed):
    expressions = [chart[i] for i in observed]
    parameters = baseline.active_variables(expressions)
    directions = [sum(((expr >> (j+1)) & 1) << i for i, expr in enumerate(expressions))
                  for j in parameters]
    basis = list(examples.row_basis(directions).values())
    return dict(rank=len(basis), ambient_bits=len(observed), expressions=expressions,
                origin=sum((expr & 1) << i for i, expr in enumerate(expressions)),
                directions=basis)


def selectors_for(chart, observed, policy, fixed_variables):
    if policy == 'fixed_three':
        selected, labels, skipped = [], [], []
        for variable in fixed_variables:
            expression = chart[variable]
            if expression >> 1:
                selected.append(baseline.affine_to_polynomial(expression))
                labels.append(dict(kind='fixed_original_variable', variable=variable))
            else:
                skipped.append(dict(variable=variable, constant=expression & 1))
        return selected, dict(policy=policy, labels=labels, skipped_constants=skipped,
                              truncated=False, full_family_size=len(selected))
    if policy != 'sparse_observed':
        raise ValueError('unknown declared policy')
    # Greedy linear independence of original observed-bit restrictions.
    basis, coordinates, labels = {}, [], []
    for bit, variable in enumerate(observed):
        row = chart[variable] >> 1
        reduced = row
        while reduced:
            pivot = reduced.bit_length()-1
            if pivot not in basis:
                basis[pivot] = reduced
                coordinates.append(chart[variable])
                labels.append(dict(observed_bit=bit, variable=variable))
                break
            reduced ^= basis[pivot]
    forms = [(coordinate, dict(kind='singleton', coordinate=i, source=labels[i]))
             for i, coordinate in enumerate(coordinates)]
    forms += [(coordinates[i] ^ coordinates[j], dict(kind='pair', coordinates=[i, j],
                                                     sources=[labels[i], labels[j]]))
              for i in range(len(coordinates)) for j in range(i+1, len(coordinates))]
    full_size = len(forms)
    forms = forms[:16]
    assert all(expression >> 1 for expression, _ in forms)
    return ([baseline.affine_to_polynomial(expression) for expression, _ in forms],
            dict(policy=policy, independent_coordinate_count=len(coordinates),
                 coordinate_sources=labels, labels=[label for _, label in forms],
                 truncated=full_size > 16, full_family_size=full_size,
                 selected_count=len(forms)))


def substitute_original(original, installed, chart, budget, phase):
    budget.start(phase)
    meter = baseline.Meter(dict(baseline.DEFAULT_CAPS, **budget.closure_caps()))
    try:
        residual = sorted({baseline.substitute_equation(g, chart, meter) for g in original}-{()})
        for equation in installed:
            if baseline.substitute_equation(equation, chart, meter):
                raise AssertionError('retained chart forgot an installed relation')
        budget.consume(meter.work)
        return dict(status='complete', residual=[list(g) for g in residual], work=meter.work,
                    installed_relations_checked=len(installed))
    except baseline.ResourceLimit as exc:
        budget.consume(meter.work)
        return dict(status='resource_limit', reason=exc.reason, work=meter.work)


def lift_row(row, anchors):
    terms = [0] if row & 1 else []
    terms.extend(1 << original for i, original in enumerate(anchors) if row >> (i+1) & 1)
    return tuple(sorted(terms))


def compose_refresh(chart, anchors, refresh, installed, budget):
    local = refresh.get('expressions')
    if local is None:
        return dict(status='resource_limit', reason='refresh_has_no_retained_chart')
    active = baseline.active_variables(local)
    reduced = local_chart(local, active)
    new_anchors = [anchors[i] for i in active]
    meter = baseline.Meter(dict(baseline.DEFAULT_CAPS, **budget.closure_caps()))
    try:
        composed = []
        for expression in chart:
            value = expression & 1
            for i in baseline.active_variables([expression]):
                value = meter.xor(value, reduced[i])
            composed.append(value)
        assert all(composed[old] == 1 << (i+1) for i, old in enumerate(new_anchors))
        enforced = all(not baseline.substitute_equation(g, composed, meter) for g in installed)
        budget.consume(meter.work)
        return dict(status='complete', chart=composed, anchors=new_anchors,
                    enforces_all_installed=enforced, work=meter.work,
                    refresh_local_chart=reduced)
    except baseline.ResourceLimit as exc:
        budget.consume(meter.work)
        return dict(status='resource_limit', reason=exc.reason, work=meter.work)


def iterate(original, initial_chart, initial_anchors, observed, policy, fixed_variables,
            budget, *, max_rounds=3):
    if type(max_rounds) is not int or not 0 <= max_rounds <= 3:
        raise ValueError('declared round cap is at most three')
    chart, anchors, installed = list(initial_chart), list(initial_anchors), []
    records = []
    starting_work = dict(budget.used)

    def finish(status, reason):
        return dict(status=status, reason=reason, policy=policy, rounds=records,
                    initial_full_dimension=len(initial_anchors),
                    final_full_dimension=len(anchors), final_chart=chart,
                    final_anchors=anchors, installed_equations=[list(g) for g in installed],
                    initial_projection=projection(initial_chart, observed),
                    final_projection=projection(chart, observed),
                    policy_work={key: budget.used[key]-starting_work[key] for key in budget.used},
                    no_count_inferred=status != 'complete')

    try:
        for round_index in range(max_rounds):
            before_chart, before_anchors = list(chart), list(anchors)
            record = dict(round=round_index, full_dimension_before=len(anchors),
                          projection_before=projection(chart, observed), chart_before=chart,
                          anchors_before=anchors)
            records.append(record)
            residual = substitute_original(original, installed, chart, budget,
                                           f'{policy}:{round_index}:substitute')
            record['substitution'] = residual
            if residual['status'] != 'complete':
                return finish('resource_limit', 'substitution')
            selectors, selection = selectors_for(chart, observed, policy, fixed_variables)
            record['selection'] = selection
            record['selectors'] = [list(g) for g in selectors]
            if not selectors:
                return finish('inconclusive', 'no_nonconstant_declared_selector')
            budget.start(f'{policy}:{round_index}:pool')
            limits = budget.pool_caps(len(anchors), len(selectors))
            pooled = shared.pool(len(anchors), residual['residual'], selectors, degree=2, caps=limits)
            # The merge reserve is charged only when the completed merge was executed.
            budget.consume(pooled['work'], pooled.get('affine_merge_bit_bound', 0))
            record['pool'] = pooled
            if pooled['status'] != 'complete':
                return finish('resource_limit', 'pool')
            rows = pooled['pooled_affine_rows']
            lifted = [lift_row(row, anchors) for row in rows]
            record['lifted_equations'] = [list(g) for g in lifted]
            record['new_relation_rank'] = len(examples.row_basis(rows))
            if not rows:
                record['full_dimension_after'] = len(anchors)
                record['projection_after'] = projection(chart, observed)
                return finish('inconclusive', 'no_common_affine_gain')
            for equation in lifted:
                if equation not in installed:
                    installed.append(equation)
            budget.start(f'{policy}:{round_index}:refresh')
            refresh_equations = residual['residual']+[list(baseline.affine_to_polynomial(row)) for row in rows]
            refresh = baseline.linear_closure(len(anchors), refresh_equations, degree=2,
                                              caps=budget.closure_caps())
            budget.consume(refresh['work'])
            record['refresh'] = refresh
            if refresh.get('reason') == 'derived_contradiction':
                result = finish('complete', 'derived_contradiction')
                result.update(count=0, solutions=[])
                return result
            composition = compose_refresh(chart, anchors, refresh, installed, budget)
            record['composition'] = composition
            if composition['status'] != 'complete':
                return finish('resource_limit', 'chart_composition')
            chart, anchors = composition['chart'], composition['anchors']
            record['chart_after'] = chart
            record['anchors_after'] = anchors
            record['full_dimension_after'] = len(anchors)
            record['projection_after'] = projection(chart, observed)
            if refresh['status'] == 'resource_limit':
                return finish('resource_limit', 'refresh')
            assert composition['enforces_all_installed']
            if refresh['status'] == 'complete':
                # Refresh solutions use the old local-variable coordinates.
                global_solutions = [reconstruct(before_chart, point) for point in refresh['solutions']]
                verification_terms = len(global_solutions)*sum(len(g) for g in original+installed)
                # Reserve a conservative AND/equality/popcount bit charge before rechecking.
                verification_bits = 4*max(1, len(chart))*verification_terms
                if verification_terms > budget.remaining('term_operations'):
                    return finish('resource_limit', 'original_verification_terms')
                if verification_bits > budget.remaining('xor_and_merge_bit_work'):
                    return finish('resource_limit', 'original_verification_bits')
                budget.consume(dict(term_operations=verification_terms), verification_bits)
                record['original_verification'] = dict(candidates=len(global_solutions),
                    term_operations=verification_terms, conservative_bit_charge=verification_bits,
                    charged_in_xor_and_merge_ledger=True)
                for point in global_solutions:
                    if any(baseline.evaluate(g, point) for g in original+installed):
                        raise AssertionError('candidate failed original or retained equations')
                result = finish('complete', 'verified_candidates')
                result.update(count=len(global_solutions), solutions=global_solutions)
                return result
            if len(anchors) >= len(before_anchors):
                return finish('inconclusive', 'no_full_rank_decrease')
        return finish('inconclusive', 'round_cap')
    except OuterLimit as exc:
        return finish('resource_limit', 'outer_'+exc.reason)


def public_run(N, alpha, beta, *, policies=('fixed_three', 'sparse_observed'),
               max_rounds=3, outer_caps=None):
    """Public expanded-LIFO builder, with no factor or solution parameters."""
    if (not isinstance(policies, (tuple, list)) or len(set(policies)) != len(policies)
        or any(policy not in ('fixed_three', 'sparse_observed') for policy in policies)):
        raise ValueError('policies must be a distinct sublist of the two declared policies')
    if type(max_rounds) is not int or not 0 <= max_rounds <= 3:
        raise ValueError('round cap must be between zero and three')
    budget = Budget(outer_caps)
    parameters = dict(N=N, alpha=alpha, beta=beta, degree=2,
                      builder='frozen expanded LIFO', max_rounds=max_rounds,
                      policy_order=list(policies))
    try:
        budget.start('shared_public_prefix')
    except OuterLimit as exc:
        return dict(status='resource_limit', reason='outer_'+exc.reason,
                    public_parameters=parameters, policies=[], outer_budget=budget.record())
    run = baseline.solve_length_class(N, alpha, beta, degree=2, caps=budget.closure_caps())
    budget.consume(run.get('closure', {}).get('work', {}))
    if run['status'] != 'inconclusive':
        return dict(status='prefix_'+run['status'], public_parameters=parameters,
                    common_prefix=run, prefix_charged_once=True, policies=[],
                    outer_budget=budget.record(), no_factors_supplied=True)
    assert run['reason'] == 'degree_stalled'
    circuit, prefix = run['circuit'], run['closure']
    original = [tuple(g) for g in circuit['equations']]
    chart, anchors = chart_from_prefix(prefix)
    results = []
    for policy in policies:
        results.append(iterate(original, chart, anchors, circuit['x_variables'], policy,
                               [circuit['x_variables'][i] for i in (1, 2, 3)
                                if i < len(circuit['x_variables'])], budget, max_rounds=max_rounds))
    for policy in results:
        if policy['status'] == 'complete':
            pairs = []
            for assignment in policy['solutions']:
                x = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['x_variables']))
                y = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit['y_variables']))
                assert 1 < x < N and x*y == N
                pairs.append([x, y])
            policy['checked_factor_pairs'] = pairs
    return dict(status='completed_experiment', public_parameters=parameters,
                common_prefix=run, prefix_charged_once=True, policies=results,
                outer_budget=budget.record(), no_factors_supplied=True)


def small_lift_controls():
    controls = []
    for k in (1, 2):
        names, equations, _, _, observed = examples.family(k)
        prefix = baseline.linear_closure(len(names), equations, degree=2)
        chart, anchors = chart_from_prefix(prefix)
        budget = Budget()
        run = iterate(list(equations), chart, anchors, observed, 'fixed_three', [0], budget)
        solutions = examples.literal_points(len(names), equations)
        lift_checks = reconstruction_checks = 0
        for record in run['rounds']:
            before, old_anchors = record['chart_before'], record['anchors_before']
            for row, lifted in zip(record.get('pool', {}).get('pooled_affine_rows', []),
                                   record.get('lifted_equations', [])):
                for parameter in range(1 << len(old_anchors)):
                    original_point = reconstruct(before, parameter)
                    assert baseline.evaluate(lifted, original_point) == ((row & (1 | (parameter << 1))).bit_count() & 1)
                    lift_checks += 1
            if 'chart_after' in record:
                after, new_anchors = record['chart_after'], record['anchors_after']
                for point in solutions:
                    parameter = sum(((point >> original) & 1) << j for j, original in enumerate(new_anchors))
                    assert reconstruct(after, parameter) == point
                    assert all(baseline.evaluate(g, point) == 0 for g in run['installed_equations'])
                    reconstruction_checks += 1
                local = record['composition']['refresh_local_chart']
                for parameter in range(1 << len(new_anchors)):
                    assert reconstruct(after, parameter) == reconstruct(before, reconstruct(local, parameter))
                    reconstruction_checks += 1
        controls.append(dict(k=k, run=run, literal_solutions=solutions, budget=budget.record(),
                             lift_identity_checks=lift_checks, reconstruction_checks=reconstruction_checks))
    return controls


def checks():
    arithmetic = public_run(2491, 6, 6)
    assert arithmetic['status'] == 'completed_experiment'
    assert arithmetic['common_prefix']['closure']['residual_dimension'] == 38
    small = small_lift_controls()
    # Outer budgets are tested before starting work or allocating a merge.
    caps = []
    names, equations, _, _, observed = examples.family(1)
    prefix = baseline.linear_closure(len(names), equations, degree=2)
    chart, anchors = chart_from_prefix(prefix)
    for overrides in ({'max_phase_calls': 0}, {'max_term_operations': 0},
                      {'max_generated_rows': 0}, {'max_bitset_xors': 0},
                      {'max_xor_and_merge_bit_work': 0}):
        budget = Budget(overrides)
        result = iterate(list(equations), chart, anchors, observed, 'fixed_three', [0], budget)
        assert result['status'] == 'resource_limit' and 'count' not in result
        caps.append(dict(overrides=overrides, result=result, budget=budget.record()))
    history = arithmetic['outer_budget']['phases']
    for key in ('generated_rows', 'term_operations', 'bitset_xors', 'xor_and_merge_bit_work'):
        assert sum(phase.get('increments', {}).get(key, 0) for phase in history) == arithmetic['outer_budget']['used'][key]
    source = Path(__file__)
    return dict(schema='iterated-case-pool-v1', source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('boolean_linear_closure.py', 'case_split_examples.py', 'shared_case_matrix.py')},
                arithmetic_control=arithmetic, small_controls=small, resource_records=caps,
                summary=dict(actual_inputs=[2491], policies=[dict(policy=p['policy'], status=p['status'],
                                  reason=p['reason'], rounds=len(p['rounds']),
                                  full_dimension=p['final_full_dimension'],
                                  projected_rank=p['final_projection']['rank'],
                                  checked_factor_pairs=p.get('checked_factor_pairs', []))
                                  for p in arithmetic['policies']],
                             outer_work=arithmetic['outer_budget']['used'],
                             small_models=len(small), lift_checks=sum(r['lift_identity_checks'] for r in small),
                             reconstruction_checks=sum(r['reconstruction_checks'] for r in small),
                             outer_cap_controls=len(caps), no_additional_arithmetic_models=True))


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
