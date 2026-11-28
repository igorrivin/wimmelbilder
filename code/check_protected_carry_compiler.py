#!/usr/bin/env python3
"""Independent full-boundary and affine-moment audit.

The reference truth is literal multiplication of equation indicators followed
by private-coordinate summation in F2. No producer contraction operation is
used to compute this truth.
"""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path
import random

import check_carry_state_compiler as carry_reference
import check_parallel_coset_compiler as reference


HERE = Path(__file__).resolve().parent
binding = carry_reference.binding


def literal_boundary(nvars, records, width):
    values = [0] * (1 << width)
    mask = (1 << width) - 1
    for word in range(1 << nvars):
        if all(reference.polynomial_value(row['polynomial'], word) == 0 for row in records):
            values[word & mask] ^= 1
    return values


def literal_pins(values, pins):
    return sum(value for word, value in enumerate(values)
               if all((word >> i & 1) == bit for i, bit in pins)) % 2


def pin_patterns(width):
    return [tuple(zip(indices, values)) for degree in range(min(2, width) + 1)
            for indices in combinations(range(width), degree)
            for values in product((0, 1), repeat=degree)]


def literal_moments(values, width):
    return dict(total=sum(values) % 2,
                first=[sum(value * (word >> i & 1) for word, value in enumerate(values)) % 2
                       for i in range(width)],
                second=[[sum(value * (word >> i & 1) * (word >> j & 1)
                             for word, value in enumerate(values)) % 2
                         for j in range(width)] for i in range(width)])


def affine_record(row):
    return dict(polynomial=tuple(sorted(carry_reference.form(row))), witness=None)


def product_record(i, j, *, constant=0):
    witness = dict(L=0, u0=1 << (i + 1), v0=1 << (j + 1), ell0=constant,
                   u1=0, v1=0, ell1=0)
    return dict(polynomial=tuple(sorted(carry_reference.witness_polynomial(witness))), witness=witness)


def check_boundary(built, result, truth):
    nvars, width = built['variables'], built['alpha']
    assert result['status'] == 'complete'
    assert 'value_mod2' not in result and 'count' not in result
    boundary = result['boundary']
    if boundary['zero']:
        assert not any(truth)
        assert not boundary['live'] and not boundary['tracked_rows'] and not boundary['terms']
        return dict(chart_assignments=0, outside_image_assignments=len(truth), pin_checks=len(pin_patterns(width)))
    live, tracked = boundary['live'], boundary['tracked_rows']
    assert live == sorted(set(live)) and all(0 <= i < width for i in live)
    assert len(tracked) == width
    live_mask = sum(1 << i for i in live)
    assert all(type(row) is int and row >= 0 and not (row >> 1) & ~live_mask for row in tracked)
    assert all(tracked[i] == 1 << (i + 1) for i in live)
    terms = boundary['terms']
    for term in terms:
        assert term['weight'] == 1 and not term.get('poly')
        rows = tuple(term['rows'])
        assert carry_reference.reference_rref(rows, nvars) == rows
        assert all(not (row >> 1) & ~live_mask for row in rows)
    reconstructed = [0] * len(truth)
    images = set()
    for label in range(1 << len(live)):
        word = sum((label >> index & 1) << variable for index, variable in enumerate(live))
        image = sum(reference.row_value(row, word) << i for i, row in enumerate(tracked))
        assert image not in images
        images.add(image)
        assert image & live_mask == word
        value = sum(all(reference.row_value(row, word) == 0 for row in term['rows'])
                    for term in terms) % 2
        reconstructed[image] = value
    assert reconstructed == truth
    for pins in pin_patterns(width):
        assert literal_pins(reconstructed, pins) == literal_pins(truth, pins)
    return dict(chart_assignments=len(images), outside_image_assignments=len(truth) - len(images),
                pin_checks=len(pin_patterns(width)))


def inspect_trace(built, result):
    reference_view = dict(result, trace=[])
    if result.get('preprocessing') == 'inconsistent':
        assert result['status'] == 'complete' and result['boundary']['zero']
        reference_view['value_mod2'] = 0  # Frozen helper's scalar inconsistency interface only.
    checked = carry_reference.check_preprocessing(built, reference_view)
    prep = result.get('preprocessing')
    if not isinstance(prep, dict):
        return dict(checked, refreshed_pivots=0, refresh_passes=0, private_eliminations=0)
    width, nvars = built['alpha'], built['variables']
    domain = set(prep['remaining_variables'])
    private = [event['variable'] for event in result['trace'] if 'outgoing_scope' in event]
    assert len(private) == len(set(private)) and all(width <= i < nvars for i in private)
    removed, passes = set(), 0
    tracked = [1 << (i + 1) for i in range(width)]
    for rows in [prep['rows']] + [event['rows'] for event in result.get('refresh_trace', [])
                                 if event['kind'] == 'substitution']:
        for k, value in enumerate(tracked):
            for row in rows:
                pivot = row.bit_length() - 1
                if value >> pivot & 1:
                    value ^= row
            tracked[k] = value
    for event in result.get('refresh_trace', []):
        if event['kind'] in ('substitution', 'zero_after_restriction'):
            rows = tuple(event['rows'])
            assert carry_reference.reference_rref(rows, nvars) == rows
            pivots = {row.bit_length() - 2 for row in rows}
            assert pivots == set(event['pivots']) and pivots <= domain
            assert not pivots & (removed | set(private))
            if event['kind'] == 'substitution':
                removed |= pivots
                passes += 1
                assert event['live_before'] - event['live_after'] == len(pivots)
                assert event['output_terms'] <= event['input_terms'] - event['consumed_singletons']
        else:
            assert event['kind'] in ('constants', 'inconsistent')
    free = [event['variable'] for event in result['trace'] if event.get('free')]
    assert all(width <= i < nvars for i in free)
    assert not set(free) & (removed | set(private))
    if result['status'] == 'complete':
        assert result['work'].get('refresh_pivots', 0) == len(removed)
        assert result['work'].get('private_eliminations', 0) == len(private)
        if not result['boundary']['zero']:
            assert result['boundary']['tracked_rows'] == tracked
            assert domain == removed | set(private) | set(result['boundary']['live'])
    else:
        assert 'boundary' not in result and 'value_mod2' not in result and 'count' not in result
    return dict(checked, refreshed_pivots=len(removed), refresh_passes=passes, private_eliminations=len(private))


def system_controls(builder, subject):
    sources, source_summary = carry_reference.small_sources(builder)
    systems = [(built, literal_boundary(built['variables'], built['rows'], built['alpha']))
               for built, _ in sources]
    rng = random.Random(2449489)
    for _ in range(128):
        nvars = rng.randrange(0, 8)
        width = rng.randrange(nvars + 1)
        records = []
        for _ in range(rng.randrange(0, 6)):
            witness = {key: rng.randrange(1 << (nvars + 1)) for key in carry_reference.WITNESS_KEYS}
            records.append(dict(polynomial=tuple(sorted(carry_reference.witness_polynomial(witness))), witness=witness))
        if rng.randrange(2):
            records.append(affine_record(rng.randrange(1 << (nvars + 1))))
        built = dict(variables=nvars, alpha=width, rows=records)
        systems.append((built, literal_boundary(nvars, records, width)))
    named = {
        'zero_variable_unit': (0, 0, []),
        'free_protected': (2, 2, []),
        'free_private': (2, 1, []),
        'all_private': (2, 0, [product_record(0, 1)]),
        'protected_equal_coordinates': (3, 2, [affine_record(6), product_record(0, 2)]),
        'parity_only_constraint': (2, 1, [product_record(0, 1)]),
        'final_join_required': (3, 3, [product_record(0, 1), product_record(1, 2)]),
        'contradictory_input': (2, 2, [affine_record(2), affine_record(3)]),
    }
    for name, (nvars, width, records) in named.items():
        built = dict(variables=nvars, alpha=width, rows=records, audit_name=name)
        systems.append((built, literal_boundary(nvars, records, width)))
    totals = Counter(systems=len(systems), literal_source_assignments=source_summary['literal_assignments'])
    named_results = {}
    completed = []
    for built, truth in systems:
        for source in ('disjoint', 'overlap'):
            for order in ('ascending', 'descending'):
                result = subject.contract(built['variables'], built['rows'], factor_width=built['alpha'],
                                          source=source, order=order)
                assert result['status'] == 'complete'
                checked = check_boundary(built, result, truth)
                trace = inspect_trace(built, result)
                totals.update(dict(contract_calls=1, **checked))
                for key in ('refreshed_pivots', 'refresh_passes', 'private_eliminations'):
                    totals[key] += trace[key]
                completed.append((built, result, truth))
                if 'audit_name' in built:
                    named_results[f"{built['audit_name']}:{source}:{order}"] = result
    assert named_results['free_protected:disjoint:ascending']['boundary']['live'] == [0, 1]
    assert named_results['free_private:disjoint:ascending']['boundary']['zero']
    assert literal_boundary(2, [product_record(0, 1)], 1) == [0, 1]
    assert named_results['final_join_required:disjoint:ascending']['work']['term_products'] > 0
    return dict(summary=dict(totals), named_controls=named_results), completed


def compiler_cap_controls(subject):
    records = [product_record(0, 1), product_record(1, 2)]
    result = subject.contract(3, records, factor_width=3)
    assert result['status'] == 'complete'
    full_steps = result['work']['steps']
    cutoffs = sorted(set([0, 1, full_steps - 1] +
                         [full_steps * numerator // 16 for numerator in range(1, 16)]))
    records_out = []
    for cap in cutoffs:
        capped = subject.contract(3, records, factor_width=3, caps=dict(max_steps=cap))
        assert capped['status'] == 'resource_limit' and capped['reason'] == 'steps'
        assert 'boundary' not in capped and 'value_mod2' not in capped and 'count' not in capped
        records_out.append(dict(caps=dict(max_steps=cap), reason=capped['reason'], stage=capped['stage'],
                                work=capped['work']))
    for caps, reason in ((dict(max_variables=2), 'input_variables'),
                         (dict(max_equations=1), 'input_equations'),
                         (dict(max_terms=0), 'list_terms'),
                         (dict(max_term_products=0), 'term_products'),
                         (dict(max_coefficient_bits=0), 'coefficient_bits')):
        capped = subject.contract(3, records, factor_width=3, caps=caps)
        assert capped['status'] == 'resource_limit' and capped['reason'] == reason
        assert 'boundary' not in capped and 'value_mod2' not in capped and 'count' not in capped
        if reason == 'term_products':
            assert capped['stage'] == 'boundary_join'
        records_out.append(dict(caps=caps, reason=reason, stage=capped['stage'], work=capped['work']))
    malformed = [dict(factor_width=None), dict(factor_width=-1), dict(factor_width=4),
                 dict(factor_width=True), dict(factor_width=3, order='states_forward'),
                 dict(factor_width=3, source='unknown')]
    for kwargs in malformed:
        try:
            subject.contract(3, records, **kwargs)
        except (ValueError, TypeError):
            pass
        else:
            raise AssertionError('invalid boundary arguments accepted')
    try:
        subject.contract(3, records)
    except TypeError:
        pass
    else:
        raise AssertionError('protected width was optional')
    return dict(full_steps=full_steps, capped_calls=len(records_out), malformed_calls=len(malformed) + 1,
                records=records_out)


def values_of_boundary(boundary):
    if boundary['zero']:
        return [0]
    width, live = len(boundary['tracked_rows']), boundary['live']
    values = [0] * (1 << width)
    for label in range(1 << len(live)):
        word = sum((label >> k & 1) << i for k, i in enumerate(live))
        image = sum(reference.row_value(row, word) << i
                    for i, row in enumerate(boundary['tracked_rows']))
        value = sum(all(reference.row_value(row, word) == 0 for row in term['rows'])
                    for term in boundary['terms']) % 2
        values[image] ^= value
    return values


def check_moment_result(boundary, result, truth=None):
    width = len(boundary['tracked_rows'])
    if truth is None:
        truth = values_of_boundary(boundary)
    expected = literal_moments(truth, width)
    first = sum(bit << i for i, bit in enumerate(expected['first']))
    anchor = (first & -first).bit_length() - 1 if not expected['total'] and first else None
    second = sum(bit << i for i, bit in enumerate(expected['second'][anchor])) if anchor is not None else None
    candidate = first if expected['total'] else second
    assert result['status'] == 'complete'
    assert result['total_parity'] == expected['total']
    assert result['first_word'] == first and result['anchor'] == anchor
    assert result['second_word'] == second and result['candidate'] == candidate
    dimensions = Counter(len(boundary['live']) - len(term['rows']) for term in boundary['terms'])
    assert {int(k): v for k, v in result['dimension_counts'].items()} == dict(dimensions)
    assert all(expected['second'][i][i] == expected['first'][i] for i in range(width))
    assert all(expected['second'][i][j] == expected['second'][j][i]
               for i in range(width) for j in range(width))
    if expected['total'] or not first:
        assert result['work'].get('moment_second_pass_terms', 0) == 0
    return dict(moment_calls=1, moment_first_bits=width,
                selected_second_bits=width if anchor is not None else 0,
                moment_assignments=len(truth))


def check_small_charts(boundary, subject):
    if boundary['zero']:
        return 0
    live, tracked = boundary['live'], boundary['tracked_rows']
    checks = 0
    for term in boundary['terms']:
        if len(live) - len(term['rows']) > 2:
            continue
        expected = set()
        for label in range(1 << len(live)):
            word = sum((label >> k & 1) << i for k, i in enumerate(live))
            if all(reference.row_value(row, word) == 0 for row in term['rows']):
                expected.add(sum(reference.row_value(row, word) << i for i, row in enumerate(tracked)))
        offset, vectors = subject.small_chart(term['rows'], live, tracked, subject.Meter())
        actual = set()
        for label in range(1 << len(vectors)):
            word = offset
            for i, vector in enumerate(vectors):
                if label >> i & 1:
                    word ^= vector
            actual.add(word)
        assert actual == expected and len(actual) == 1 << len(vectors)
        checks += len(expected)
    return checks


def moment_controls(subject, completed):
    totals = Counter()
    for _, result, truth in completed:
        boundary = result['boundary']
        # A zero descriptor intentionally omits its old ambient width.
        actual_truth = [0] if boundary['zero'] else truth
        checked = subject.readout(boundary)
        totals.update(check_moment_result(boundary, checked, actual_truth))
        totals['small_chart_points'] += check_small_charts(boundary, subject)
    rng = random.Random(2645751)
    family_summary = Counter()
    for variables in range(5):
        family = reference.affine_supports(variables)
        by_support = {frozenset(item['support']): item['rows'] for item in family}
        tracked = [1 << (i + 1) for i in range(variables)]
        for item in family:
            boundary = dict(zero=False, live=list(range(variables)), tracked_rows=tracked,
                            terms=[dict(rows=list(item['rows']), weight=1)])
            truth = values_of_boundary(boundary)
            totals.update(check_moment_result(boundary, subject.readout(boundary), truth))
            totals['small_chart_points'] += check_small_charts(boundary, subject)
            family_summary[len(boundary['live']) - len(item['rows'])] += 1
            # Force each possible anchor while retaining this support's mixed
            # moment. Added point/line controls have separately literal truth.
            # Thus planes are tested in the second pass even though their own
            # first moments vanish and would not trigger that pass.
            moments = literal_moments(truth, variables)
            first = sum(bit << i for i, bit in enumerate(moments['first']))
            for anchor in range(variables):
                terms = list(boundary['terms'])
                if moments['total']:
                    terms.append(dict(rows=list(by_support[frozenset((0,))]), weight=1))
                direction = first ^ (1 << anchor)
                if direction:
                    terms.append(dict(rows=list(by_support[frozenset((0, direction))]), weight=1))
                controlled = dict(boundary, terms=terms)
                result = subject.readout(controlled)
                totals.update(check_moment_result(controlled, result))
                assert result['anchor'] == anchor
                totals['forced_anchor_cases'] += 1
        for _ in range(64):
            # Arbitrary affine original-bit observables are allowed on omitted
            # coordinates; all retained coordinates still identify themselves.
            width = variables + rng.randrange(0, 4)
            mapped = tracked + [rng.randrange(1 << (variables + 1)) for _ in range(width - variables)]
            terms = [dict(rows=list(rng.choice(family)['rows']), weight=1)
                     for _ in range(rng.randrange(0, 8))]
            boundary = dict(zero=False, live=list(range(variables)), tracked_rows=mapped, terms=terms)
            totals.update(check_moment_result(boundary, subject.readout(boundary)))
            totals['small_chart_points'] += check_small_charts(boundary, subject)
            totals['random_affine_observable_cases'] += 1
    return dict(summary=dict(totals), single_support_dimensions=dict(family_summary))


def moment_cap_controls(subject):
    family = reference.affine_supports(3)
    supports = {frozenset(item['support']): item['rows'] for item in family}
    boundary = dict(zero=False, live=[0, 1, 2], tracked_rows=[2, 4, 8], terms=[
        dict(rows=list(supports[frozenset((0, 1))]), weight=1),
        dict(rows=list(supports[frozenset((0, 1, 2, 3))]), weight=1)])
    result = subject.readout(boundary)
    assert result['status'] == 'complete' and result['anchor'] == 0
    full_steps = result['work']['steps']
    records = []
    for limit in range(full_steps):
        capped = subject.readout(boundary, caps=dict(max_steps=limit))
        assert capped['status'] == 'resource_limit' and capped['reason'] == 'steps'
        assert not {'total_parity', 'first_word', 'second_word', 'anchor', 'candidate'} & capped.keys()
        records.append(dict(limit=limit, stage=capped['stage']))
    for caps, reason in ((dict(max_variables=2), 'input_variables'),
                         (dict(max_terms=1), 'list_terms'),
                         (dict(max_coefficient_bits=0), 'coefficient_bits')):
        capped = subject.readout(boundary, caps=caps)
        assert capped['status'] == 'resource_limit' and capped['reason'] == reason
        assert not {'total_parity', 'first_word', 'second_word', 'anchor', 'candidate'} & capped.keys()
    malformed = [dict(boundary, zero=True), dict(boundary, live=[1, 0, 2]),
                 dict(boundary, tracked_rows=[0, 4, 8]),
                 dict(boundary, terms=[dict(rows=[2, 4], weight=1)]),
                 dict(boundary, terms=[dict(rows=[6, 2], weight=1)]),
                 dict(boundary, terms=[dict(rows=[1], weight=1)]),
                 dict(boundary, terms=[dict(rows=[], weight=2)])]
    for bad in malformed:
        try:
            subject.readout(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid moment descriptor accepted')
    return dict(full_steps=full_steps, step_cap_calls=full_steps, other_cap_calls=3,
                malformed_calls=len(malformed), step_cap_stages=dict(Counter(r['stage'] for r in records)))


def independent_classes(N):
    n = N.bit_length()
    return sorted([(alpha, beta) for alpha in range(2, n) for beta in range(alpha, n)
                   if alpha + beta in (n, n + 1)], key=lambda pair: (pair[1] - pair[0], *pair))


def replay_trial(builder, compiler, moments, trial, declared, truth_cache, counters):
    N, source, order = (trial[key] for key in ('N', 'source', 'order'))
    classes, decisions = [], []
    used_steps = 0

    def finish(status, **details):
        contraction_work = [row['contraction']['work'] for row in classes if 'contraction' in row]
        moment_work = [row['readout']['work'] for row in classes if 'readout' in row]
        result = dict(N=N, input_bits=N.bit_length(), source=source, order=order, status=status,
            classes=classes, decisions=decisions,
            work=dict(class_calls=len(classes), contraction_steps=sum(w['steps'] for w in contraction_work),
                      moment_steps=sum(w['steps'] for w in moment_work), total_steps=used_steps,
                      term_products=sum(w['term_products'] for w in contraction_work)), **details)
        # JSON serializes integer dimension-histogram keys as strings.
        assert json.loads(json.dumps(result)) == trial, (N, source, order, status)
        return dict(N=N, source=source, order=order, status=status, work=result['work'],
                    divisor=result.get('divisor'), partner=result.get('partner'), reason=result.get('reason'),
                    method=result.get('method'), all_calls_replayed=True,
                    complete_boundaries_checked=sum(r.get('contraction', {}).get('status') == 'complete'
                                                   for r in classes))

    if N.bit_length() > declared['source_caps']['max_input_bits']:
        return finish('resource_limit', reason='input_bits')
    root = isqrt(N)
    if root * root == N:
        return finish('factor', divisor=root, partner=root, method='public_square_check')
    for alpha, beta in independent_classes(N):
        if len(classes) >= declared['max_classes']:
            return finish('resource_limit', reason='trial_class_cap')
        remaining = declared['max_trial_steps'] - used_steps
        if remaining <= 0:
            return finish('resource_limit', reason='trial_total_steps')
        budget = min(declared['class_caps']['max_steps'], remaining)
        built = builder.build(N, alpha, beta, caps=declared['source_caps'])
        counters['source_builds'] += 1
        record = dict(alpha=alpha, beta=beta, source_status=built['status'])
        classes.append(record)
        if built['status'] != 'built':
            record['source_record'] = built
            return finish('resource_limit', reason='source:' + built.get('reason', built['status']))
        record.update(source_digest=built['source_digest'], variables=built['variables'],
                      equations=built['equations'], build_work=built['work'])
        key = N, alpha, beta
        if key not in truth_cache:
            truth = carry_reference.integer_source_reference(built)
            values = [0] * (1 << alpha)
            for a, b in truth['pairs']:
                assert a * b == N and a.bit_length() == alpha and b.bit_length() == beta
                values[a] ^= 1
            truth_cache[key] = truth, values
            counters.update({k: truth[k] for k in ('integer_divisions', 'source_witnesses_checked',
                'recurrence_control_assignments', 'equation_evaluations')})
            counters['independent_integer_boundaries'] += 1
        truth, values = truth_cache[key]
        result = compiler.contract(built['variables'], built['rows'], factor_width=alpha,
                                   source=source, order=order,
                                   caps=dict(declared['class_caps'], max_steps=budget))
        counters['contract_calls'] += 1
        checked = inspect_trace(built, result)
        counters.update(dict(transported_certificates=checked['certificates'],
                             witness_image_assignments=checked['image_assignments']))
        counters.update({k: checked[k] for k in ('refreshed_pivots', 'refresh_passes', 'private_eliminations')})
        record['contraction'] = result
        used_steps += result['work']['steps']
        if result['status'] != 'complete':
            assert 'boundary' not in result
            return finish('resource_limit', reason='contraction:' + result.get('reason', result['status']))
        counters.update(check_boundary(built, result, values))
        counters['complete_boundaries'] += 1
        readout_budget = budget - result['work']['steps']
        assert readout_budget >= 0
        readout = moments.readout(result['boundary'], caps=dict(declared['class_caps'], max_steps=readout_budget))
        counters['public_moment_calls'] += 1
        record['readout'] = readout
        used_steps += readout['work']['steps']
        if readout['status'] != 'complete':
            assert not {'total_parity', 'first_word', 'second_word', 'anchor', 'candidate'} & readout.keys()
            return finish('resource_limit', reason='moments:' + readout.get('reason', readout['status']))
        counters.update(check_moment_result(result['boundary'], readout,
                                            [0] if result['boundary']['zero'] else values))
        candidate = readout['candidate']
        if candidate is None:
            assert not truth['pairs']  # Promise certified independently for these saved fixtures.
            decisions.append(dict(alpha=alpha, beta=beta, mode='zero_moments_empty_under_promise'))
            continue
        method = 'shared_first_moment' if readout['total_parity'] else 'shared_second_moment'
        decisions.append(dict(alpha=alpha, beta=beta, mode=method, anchor=readout['anchor']))
        if 1 < candidate < N and N % candidate == 0:
            assert candidate in [pair[0] for pair in truth['pairs']]
            return finish('factor', divisor=candidate, partner=N // candidate, method=method)
        return finish('verification_failed', candidate=candidate)
    return finish('no_factor_in_complete_classes')


def audit_public_trials(builder, compiler, moments, declaration_path, result_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'protected-carry-factor-declaration-v1'
    assert saved['schema'] == 'protected-carry-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    assert declared['trials'] == len(saved['trials']) == 40
    assert declared['matched_policy_trials'] == 40
    assert declared['orders'] == ['ascending', 'descending']
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline_audit_path = HERE / 'results/global-affine-refresh-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] is True
    assert baseline_audit['public_trials']['result_binding'] == binding(baseline_path)
    for key in ('fixtures', 'compiler_sources', 'public_arguments', 'class_order', 'source_caps', 'stop_policy'):
        assert declared[key] == baseline['declaration'][key]
    assert declared['class_caps'] == baseline['declaration']['count_caps']
    assert declared['max_trial_steps'] == baseline['declaration']['max_trial_counting_steps']
    for name, digest in hashes.items():
        if name in baseline['declaration']['sources']:
            assert digest == baseline['declaration']['sources'][name]
    expected_order = [(f['N'], source, order) for f in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    for fixture in declared['fixtures']:
        p, q = (fixture['certification'][key] for key in ('p', 'q'))
        assert p != q and p * q == fixture['N']
        assert all(value >= 2 and all(value % d for d in range(2, isqrt(value) + 1)) for value in (p, q))
    counters, truth_cache, records = Counter(), {}, []
    for index, trial in enumerate(saved['trials']):
        records.append(replay_trial(builder, compiler, moments, trial, declared, truth_cache, counters))
        if (index + 1) % 10 == 0:
            print(json.dumps(dict(public_trials_replayed=index + 1, contract_calls=counters['contract_calls'])), flush=True)
    summaries, acquisition = {}, {}
    for source in declared['compiler_sources']:
        for order in declared['orders']:
            group = [t for t in saved['trials'] if t['source'] == source and t['order'] == order]
            key = source + ':' + order
            summaries[key] = dict(trials=len(group), factors=sum(t['status'] == 'factor' for t in group),
                **{name: sum(t['work'][name] for t in group) for name in
                   ('class_calls', 'contraction_steps', 'moment_steps', 'total_steps', 'term_products')})
            build_work = Counter()
            for trial in group:
                for row in trial['classes']:
                    build_work.update(row.get('build_work', row.get('source_record', {}).get('work', {})))
            acquisition[key] = dict(source_builds=sum(len(t['classes']) for t in group), build_work=dict(build_work))
    assert summaries == saved['summary']
    old_trials = {(t['N'], t['source'], t['order']): t for t in baseline['trials']}
    comparisons = []
    for new in saved['trials']:
        old = old_trials[new['N'], new['source'], new['order']]
        comparisons.append(dict(N=new['N'], source=new['source'], order=new['order'],
            baseline_status=old['status'], protected_status=new['status'],
            baseline_queries=old['work']['query_calls'], protected_classes=new['work']['class_calls'],
            baseline_steps=old['work']['counting_steps'], protected_steps=new['work']['total_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    integer_records = [dict(N=key[0], alpha=key[1], beta=key[2], **truth)
                       for key, (truth, _) in sorted(truth_cache.items())]
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
                baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
                source_hashes=hashes, records=records, summaries=summaries,
                independent_integer_references=integer_records, audit_replay_work=dict(counters),
                separately_aggregated_source_acquisition=acquisition, matched_policy_comparisons=comparisons,
                baseline_arithmetic_replays=0, budget_comparison_scope=declared['budget_scope'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/protected-carry-compiler-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/protected-carry-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/protected-carry-factor-runs.json')
    args = parser.parse_args()
    import carry_state_source as builder
    import protected_carry_compiler as compiler
    import affine_boundary_moments as moments
    paths = [Path(builder.__file__), Path(compiler.__file__), Path(moments.__file__),
             Path(carry_reference.__file__), Path(reference.__file__)]
    before = {p.name: binding(p) for p in paths}
    controls, completed = system_controls(builder, compiler)
    result = dict(schema='protected-carry-compiler-audit-v1', auditor_binding=binding(Path(__file__)),
        source_bindings=before, boundary_controls=controls, compiler_caps=compiler_cap_controls(compiler),
        moment_controls=moment_controls(moments, completed), moment_caps=moment_cap_controls(moments),
        public_trials=audit_public_trials(builder, compiler, moments, args.declaration, args.runs), all_passed=True)
    assert before == {p.name: binding(p) for p in paths}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(all_passed=True, boundary=controls['summary'],
                         moments=result['moment_controls']['summary'],
                         public=result['public_trials']['summaries'],
                         replay=result['public_trials']['audit_replay_work']), sort_keys=True))


if __name__ == '__main__':
    main()
