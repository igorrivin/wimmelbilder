#!/usr/bin/env python3
"""Independent current-message chart and adaptive refresh-count audit."""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path
import random

import check_carry_state_compiler as carry_reference
import check_parallel_coset_compiler as reference
from quadratic_phase_compiler import Term
from affine_parity_compiler import Meter, coalesce
from quadratic_phase_compiler import ResourceLimit


HERE = Path(__file__).resolve().parent
binding = carry_reference.binding
integer_source_reference = carry_reference.integer_source_reference


def factor_scope(terms):
    mask = 0
    for term in terms:
        for row in term.rows:
            mask |= row >> 1
    return mask


def factor_value(terms, word):
    return sum(all(reference.row_value(row, word) == 0 for row in term.rows) for term in terms) % 2


def product_value(factors, word):
    return int(all(factor_value(terms, word) for _, terms in factors))


def make_factor(rows_family):
    terms = tuple(Term(Fraction(1), tuple(rows), ()) for rows in rows_family)
    merged = coalesce(terms, Meter())
    return factor_scope(merged), merged


def pin_patterns(variables):
    return [tuple(zip(indices, values)) for degree in range(min(2, variables) + 1)
            for indices in combinations(range(variables), degree)
            for values in product((0, 1), repeat=degree)]


def check_chart(refresh, variables, factors):
    live = set(range(variables))
    observables = tuple(1 << (i + 1) for i in range(variables)) + (1, (1 << (variables + 1)) - 1)
    meter, events = Meter(), []
    result = refresh(factors, live, meter, tracked_rows=observables, events=events)
    initial_values = [product_value(factors, word) for word in range(1 << variables)]
    assert result['live'] <= live
    assert meter.work['term_products'] == meter.work['affine_forced_eliminations'] == 0
    assert meter.work['phase_eliminations'] == meter.work['free_eliminations'] == 0
    assert meter.work.get('coefficient_multiplications', 0) == 0
    assert meter.work['max_coefficient_bits'] <= 1
    if result['zero']:
        assert not any(initial_values)
        return dict(zero=True, assignment_checks=len(initial_values), pin_fiber_checks=0,
                    passes=sum(e['kind'] == 'substitution' for e in events), events=events)
    final_live = sorted(result['live'])
    final_mask = sum(1 << i for i in final_live)
    tracked = result['tracked_rows']
    assert len(tracked) == len(observables)
    assert all(not (row >> 1) & ~final_mask for row in tracked)
    for mask, terms in result['factors']:
        assert mask == factor_scope(terms) and not mask & ~final_mask
        assert all(term.weight == 1 and not term.poly for term in terms)
    patterns = pin_patterns(variables)
    checks = 0
    for label in range(1 << len(final_live)):
        word = sum(((label >> index) & 1) << variable for index, variable in enumerate(final_live))
        chart = sum(reference.row_value(tracked[i], word) << i for i in range(variables))
        assert chart & final_mask == word
        assert all(reference.row_value(old, chart) == reference.row_value(new, word)
                   for old, new in zip(observables, tracked))
        value = product_value(result['factors'], word)
        fiber = [x for x in range(1 << variables) if x & final_mask == word]
        supported = [x for x in fiber if initial_values[x]]
        assert supported == ([chart] if value else [])
        for pins in patterns:
            left = sum(initial_values[x] * all((x >> i & 1) == bit for i, bit in pins) for x in fiber)
            right = value * all(reference.row_value(tracked[i], word) == bit for i, bit in pins)
            assert left == right
            checks += 1
    removed = set()
    for event in events:
        if event['kind'] == 'substitution':
            pivots = set(event['pivots'])
            assert pivots and not pivots & removed
            removed |= pivots
            assert event['live_before'] - event['live_after'] == len(pivots)
            assert event['output_terms'] <= event['input_terms'] - event['consumed_singletons']
    assert live - result['live'] == removed
    assert sum(e['kind'] == 'substitution' for e in events) <= variables
    assert sum(e['kind'] == 'constants' for e in events) <= 1
    return dict(zero=False, assignment_checks=len(initial_values), pin_fiber_checks=checks,
                passes=sum(e['kind'] == 'substitution' for e in events), events=events)


def local_refresh_controls(refresh):
    totals = Counter()
    for variables in range(4):
        family = reference.affine_supports(variables)
        for a, b in product(family, repeat=2):
            factors = [make_factor([a['rows']]), make_factor([b['rows']])]
            checked = check_chart(refresh, variables, factors)
            totals.update(dict(exhaustive_singleton_pairs=1, assignment_checks=checked['assignment_checks'],
                               pin_fiber_checks=checked['pin_fiber_checks']))
    rng = random.Random(1732050)
    for variables in range(5):
        family = reference.affine_supports(variables)
        for _ in range(128):
            factors = [make_factor([rng.choice(family)['rows'] for _ in range(rng.randrange(1, 6))])
                       for _ in range(rng.randrange(0, 6))]
            checked = check_chart(refresh, variables, factors)
            totals.update(dict(random_products=1, assignment_checks=checked['assignment_checks'],
                               pin_fiber_checks=checked['pin_fiber_checks']))
    # Canonical equations use bit zero for the constant.
    named = {
        'contradictory_singletons': (1, [make_factor([(2,)]), make_factor([(3,)])]),
        'constant_units_keep_free_bit': (1, [make_factor([()]), make_factor([()])]),
        'global_chart': (3, [make_factor([(7,)]), make_factor([(12,)])]),
        'zero_after_restriction': (2, [make_factor([(2,)]), make_factor([(4,), (4, 2)])]),
        'singleton_cascade': (4, [make_factor([(2,)]), make_factor([(4, 2), (8, 3)]),
                                 make_factor([(9, 4), (16, 5)])]),
        'explicit_zero_factor': (2, [(0, ())]),
    }
    records = {}
    for name, (variables, factors) in named.items():
        records[name] = check_chart(refresh, variables, factors)
    assert records['singleton_cascade']['passes'] >= 2
    assert records['zero_after_restriction']['zero']
    # This is a parity-message constraint, not a logical consequence of x*z=0.
    fiber = [sum(int(x * z == 0) for z in (0, 1)) % 2 for x in (0, 1)]
    assert fiber == [0, 1] and 0 * 0 == 0
    records['parity_constraint_not_original_logic'] = check_chart(refresh, 1, [make_factor([(3,)])])
    return dict(summary=dict(totals), named_controls=records,
                parity_fiber_example=dict(fiber_parities=fiber, original_x_zero_solution=[0, 0]))


def inspect_count_state(built, result):
    # Reuse only the frozen input preprocessing/witness checks. Its old fixed
    # variable-order assertion does not apply after dynamic pivot removal.
    initial = carry_reference.check_preprocessing(built, dict(result, trace=[]))
    prep = result.get('preprocessing')
    if not isinstance(prep, dict):
        return dict(initial, refresh_passes=0, refreshed_pivots=0)
    domain = set(prep['remaining_variables'])
    private = [row['variable'] for row in result['trace'] if 'outgoing_scope' in row]
    assert len(private) == len(set(private)) and set(private) <= domain
    removed, passes = set(), 0
    for event in result.get('refresh_trace', []):
        if event['kind'] in ('substitution', 'zero_after_restriction'):
            rows = tuple(event['rows'])
            assert reference.reference_rows(rows, built['variables']) == rows
            pivots = {row.bit_length() - 2 for row in rows}
            assert pivots == set(event['pivots']) and pivots <= domain
            assert not pivots & (removed | set(private))
            if event['kind'] == 'substitution':
                removed |= pivots
                passes += 1
                assert pivots
                assert event['live_before'] - event['live_after'] == len(pivots)
                assert event['output_terms'] <= event['input_terms'] - event['consumed_singletons']
                assert event['output_factors'] == event['input_factors'] - event['consumed_singletons']
        else:
            assert event['kind'] in ('constants', 'inconsistent')
    free = [row['variable'] for row in result['trace'] if row.get('free')]
    assert not set(free) & (removed | set(private))
    if result['status'] == 'complete':
        assert result['work'].get('refresh_pivots', 0) == len(removed)
        assert result['work'].get('private_eliminations', 0) == len(private)
        if result['stage'] == 'scalar_readout':
            assert domain == removed | set(private)
    else:
        assert 'value_mod2' not in result and 'count' not in result
    return dict(initial, refresh_passes=passes, refreshed_pivots=len(removed))


def integrated_controls(builder, subject):
    sources, source_summary = carry_reference.small_sources(builder)
    systems = [(built, truth['count'] % 2) for built, truth in sources]
    rng = random.Random(2236067)
    for _ in range(96):
        variables = rng.randrange(2, 8)
        records = []
        for _ in range(rng.randrange(1, 6)):
            witness = {key: rng.randrange(1 << (variables + 1)) for key in carry_reference.WITNESS_KEYS}
            records.append(dict(polynomial=tuple(sorted(carry_reference.witness_polynomial(witness))), witness=witness))
        if rng.randrange(2):
            records.append(dict(polynomial=tuple(sorted(carry_reference.form(rng.randrange(1 << (variables + 1))))), witness=None))
        built = dict(variables=variables, rows=records, alpha=variables // 2)
        parity = reference.literal_count(variables, [r['polynomial'] for r in records]) % 2
        systems.append((built, parity))
    witness = dict(L=0, u0=2, v0=4, ell0=0, u1=0, v1=0, ell1=0)
    for variables, parity in ((2, 1), (3, 0)):
        systems.append((dict(variables=variables, alpha=1,
                             rows=[dict(polynomial=(3,), witness=witness)]), parity))
    totals = Counter(systems=len(systems), exhaustive_source_assignments=source_summary['literal_assignments'])
    for built, parity in systems:
        for source in ('disjoint', 'overlap'):
            for order in ('ascending', 'descending', 'states_forward'):
                result = subject.count(built['variables'], built['rows'], source=source, order=order,
                                       factor_width=built['alpha'])
                assert result['status'] == 'complete' and result['value_mod2'] == parity
                assert 'count' not in result
                checked = inspect_count_state(built, result)
                totals.update(dict(count_calls=1, refresh_passes=checked['refresh_passes'],
                                   refreshed_pivots=checked['refreshed_pivots']))
    return dict(totals)


def cap_controls(refresh, subject):
    factors = [make_factor([(2,)]), make_factor([(4, 2), (8, 3)]),
               make_factor([(9, 4), (16, 5)])]
    tracked = tuple(1 << (i + 1) for i in range(4))
    complete_meter = Meter()
    refresh(factors, set(range(4)), complete_meter, tracked_rows=tracked)
    full_steps = complete_meter.work['steps']
    for cap in range(full_steps):
        meter = Meter(dict(max_steps=cap))
        original_live = set(range(4))
        try:
            refresh(factors, original_live, meter, tracked_rows=tracked)
        except ResourceLimit as error:
            assert str(error) == 'steps' and meter.work['steps'] > cap
            assert original_live == set(range(4))
        else:
            raise AssertionError('unfinished refresh returned a completed state')
    for caps, reason in ((dict(max_terms=0), 'list_terms'),
                         (dict(max_coefficient_bits=0), 'coefficient_bits')):
        try:
            refresh(factors, set(range(4)), Meter(caps), tracked_rows=tracked)
        except ResourceLimit as error:
            assert str(error) == reason
        else:
            raise AssertionError('refresh cap was not enforced')
    assert not refresh(factors, set(range(4)), Meter(dict(max_term_products=0)), tracked_rows=tracked)['zero']
    malformed = [([(1, (Term(Fraction(2), (2,), ()),))], {0}),
                 ([(1, (Term(Fraction(1), (2,), (1,)),))], {0}),
                 ([make_factor([(2,)])], set())]
    for bad_factors, live in malformed:
        try:
            refresh(bad_factors, live, Meter())
        except ValueError:
            pass
        else:
            raise AssertionError('invalid refresh input accepted')
    witness = dict(L=0, u0=2, v0=4, ell0=0, u1=0, v1=0, ell1=0)
    xy = dict(polynomial=(3,), witness=witness)
    xz = dict(polynomial=(5,), witness=dict(witness, v0=8))
    records = []
    for source in ('disjoint', 'overlap'):
        for variables, rows, caps, reason in (
            (1, [], dict(max_variables=0), 'input_variables'),
            (2, [xy], dict(max_equations=0), 'input_equations'),
            (2, [xy], dict(max_steps=0), 'steps'),
            (3, [xy, xz], dict(max_term_products=0), 'term_products'),
            (2, [xy], dict(max_terms=1), 'list_terms'),
            (1, [], dict(max_coefficient_bits=1), 'coefficient_bits')):
            result = subject.count(variables, rows, source=source, caps=caps)
            assert result['status'] == 'resource_limit' and result['reason'] == reason
            assert 'value_mod2' not in result and 'count' not in result
            records.append(result)
    return dict(exhaustive_step_cutoffs=full_steps, extra_refresh_caps=2,
                no_term_products_required=True, malformed_refresh_inputs=len(malformed),
                compiler_cap_controls=records)


def check_readout_import_change():
    old_path, new_path = HERE / 'public_carry_state_factor.py', HERE / 'public_refreshed_carry_factor.py'
    def normalized(path, changed):
        tree = ast.parse(path.read_text())
        assert isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant)
        tree.body = tree.body[1:]
        replacements = 0
        if changed:
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for name in node.names:
                        if name.name == 'refreshed_carry_compiler':
                            assert name.asname == 'compiler'
                            name.name = 'carry_state_parity_compiler'
                            replacements += 1
            assert replacements == 1
        return ast.dump(tree, include_attributes=False)
    assert normalized(old_path, False) == normalized(new_path, True)
    return dict(baseline_binding=binding(old_path), variant_binding=binding(new_path),
                only_executable_change='The compiler import; the adaptive readout is unchanged.')


def replay_trial(subject, trial, declared, literal_cache, audit_counters):
    """Reconstruct the adaptive path independently, replaying each issued count."""
    import carry_state_source as builder
    from check_symmetric_affine_parity_factor import certify_swap_zero
    from check_affine_parity_compiler import independent_classes, ReplayStop
    N, source, order = (trial[key] for key in ('N', 'source', 'order'))
    queries, visited_classes, decisions = [], [], []
    swap_certificates = []
    used_steps = cache_hits = 0

    def finish(status, **details):
        result = dict(N=N, input_bits=N.bit_length(), order=order, source=source,
            status=status, queries=queries, visited_classes=visited_classes, decisions=decisions,
            work=dict(query_calls=len(queries), cache_hits=cache_hits,
                counting_steps=used_steps,
                term_products=sum(q.get('result', {}).get('work', {}).get('term_products', 0) for q in queries),
                cancellations=sum(q.get('result', {}).get('work', {}).get('identical_coset_cancellations', 0) for q in queries),
                parallel_merges=sum(q.get('result', {}).get('work', {}).get('parallel_coset_merges', 0) for q in queries)),
            **details)
        assert result == trial, (N, source, order, status)
        return dict(N=N, source=source, order=order, status=status,
            divisor=result.get('divisor'), partner=result.get('partner'), method=result.get('method'),
            reason=result.get('reason'), complete_query_parities_checked=sum(
                q.get('result', {}).get('status') == 'complete' for q in queries),
            work=result['work'], visited_classes=len(visited_classes), source_builds=len(queries),
            all_queries_replayed=True, exact_adaptive_decisions_reconstructed=True,
            swap_certificates=swap_certificates)

    if N.bit_length() > declared['source_caps']['max_input_bits']:
        return finish('resource_limit', reason='input_bits')
    root = isqrt(N)
    if root * root == N:
        assert 1 < root < N
        return finish('factor', divisor=root, partner=root, method='public_square_check')
    try:
        for alpha, beta in independent_classes(N):
            visited_classes.append([alpha, beta])
            assert visited_classes[-1] == trial['visited_classes'][len(visited_classes)-1]
            cache = {}

            def query(pins):
                nonlocal used_steps, cache_hits
                key = tuple(sorted(pins))
                if key in cache:
                    cache_hits += 1
                    return cache[key]
                if len(queries) >= declared['max_queries']:
                    raise ReplayStop('trial_query_cap')
                remaining = declared['max_trial_counting_steps'] - used_steps
                if remaining <= 0:
                    raise ReplayStop('trial_counting_steps')
                circuit = builder.build(N, alpha, beta,
                    x_pins=dict(key), caps=declared['source_caps'])
                audit_counters['source_builds'] += 1
                expected = dict(alpha=alpha, beta=beta, pins=[list(p) for p in key],
                                source_status=circuit['status'])
                recorded = trial['queries'][len(queries)]
                if circuit['status'] != 'built':
                    expected['source_record'] = circuit
                    assert expected == recorded
                    queries.append(expected)
                    raise ReplayStop('source:' + circuit.get('reason', circuit['status']))
                expected.update(source_digest=circuit['source_digest'], variables=circuit['variables'],
                                equations=circuit['equations'], build_work=circuit['work'])
                literal_key = N, alpha, beta, key
                if literal_key not in literal_cache:
                    literal_cache[literal_key] = integer_source_reference(circuit)
                truth = literal_cache[literal_key]
                assert truth['count'] in (0, 1, 2)
                caps = dict(declared['count_caps'], max_steps=min(declared['count_caps']['max_steps'], remaining))
                replay = subject.count(circuit['variables'], circuit['rows'],
                                       order=order, source=source, factor_width=alpha, caps=caps)
                checked = inspect_count_state(circuit, replay)
                audit_counters['transported_certificates'] += checked['certificates']
                audit_counters['witness_image_assignments'] += checked['image_assignments']
                audit_counters['refresh_passes'] += checked['refresh_passes']
                audit_counters['refreshed_pivots'] += checked['refreshed_pivots']
                audit_counters['count_calls'] += 1
                expected['result'] = replay
                assert expected == recorded, (N, alpha, beta, key, source, order)
                assert 'count' not in replay
                queries.append(expected)
                used_steps += replay['work']['steps']
                if replay['status'] != 'complete':
                    assert 'value_mod2' not in replay
                    raise ReplayStop('query:' + replay.get('reason', replay['status']))
                assert replay['value_mod2'] == truth['count'] % 2
                cache[key] = replay['value_mod2']
                return cache[key]

            if alpha == beta:
                assert root * root != N
                certificate = certify_swap_zero(N, alpha)
                swap_certificates.append(certificate)
                audit_counters['swap_zero_certifications'] += 1
                parity = 0
                decisions.append(dict(alpha=alpha, beta=beta,
                    mode='factor_swap_certified_zero', omitted_pins=[]))
            else:
                parity = query(())
            if parity == 1:
                bits = {}
                for bit in range(1, alpha - 1):
                    bits[bit] = query(((bit, 1),))
                method = 'singleton_parity'
                decisions.append(dict(alpha=alpha, beta=beta, total_parity=1, mode=method))
            else:
                if alpha != beta:
                    decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                          mode='empty_unequal_class_under_promise'))
                    continue
                anchor = None
                for bit in range(1, alpha - 1):
                    if query(((bit, 1),)) == 1:
                        anchor = bit
                        break
                if anchor is None:
                    decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                          mode='empty_equal_class_under_promise'))
                    continue
                bits = {anchor: 1}
                for bit in range(1, alpha - 1):
                    if bit != anchor:
                        bits[bit] = query(((anchor, 1), (bit, 1)))
                method = 'isolated_two_pin_parity'
                decisions.append(dict(alpha=alpha, beta=beta, total_parity=0,
                                      mode=method, anchor=anchor))
            digits = [1] + [bits[i] for i in range(1, alpha - 1)] + [1]
            candidate = sum(bit << i for i, bit in enumerate(digits))
            if 1 < candidate < N and N % candidate == 0:
                assert candidate * (N // candidate) == N
                return finish('factor', divisor=candidate, partner=N // candidate, method=method)
            return finish('verification_failed', candidate=candidate)
        return finish('no_factor_in_complete_classes')
    except ReplayStop as error:
        return finish('resource_limit', reason=str(error))


def audit_public_trials(subject, declaration_path, result_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'refreshed-carry-factor-declaration-v1'
    assert saved['schema'] == 'refreshed-carry-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert declared['baseline_sha256'] == binding(baseline_path)['sha256']
    baseline_audit_path = HERE / 'results/carry-state-compiler-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] is True
    assert baseline_audit['public_trials']['result_binding'] == binding(baseline_path)
    for key in ('fixtures', 'compiler_sources', 'orders', 'trials', 'class_order', 'public_arguments',
                'count_caps', 'source_caps', 'max_queries', 'max_trial_counting_steps',
                'stop_policy', 'known_query'):
        assert declared[key] == baseline['declaration'][key]
    assert declared['matched_policy_trials'] == 60 and declared['additional_states_forward_trials'] == 0
    assert declared['trials'] == len(saved['trials']) == 60
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    for name, value in hashes.items():
        if name in baseline['declaration']['sources']:
            assert value == baseline['declaration']['sources'][name]
    expected_order = [(fixture['N'], source, order) for fixture in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    counters, literal_cache = Counter(), {}
    records = [replay_trial(subject, trial, declared, literal_cache, counters) for trial in saved['trials']]
    assert counters['swap_zero_certifications'] == 60
    summaries, acquisition = {}, {}
    for source in declared['compiler_sources']:
        for order in declared['orders']:
            group = [t for t in saved['trials'] if t['source'] == source and t['order'] == order]
            key = source + ':' + order
            summaries[key] = dict(trials=len(group), factors=sum(t['status'] == 'factor' for t in group),
                query_calls=sum(t['work']['query_calls'] for t in group),
                counting_steps=sum(t['work']['counting_steps'] for t in group),
                products=sum(t['work']['term_products'] for t in group))
            build_work = Counter()
            for trial in group:
                for query in trial['queries']:
                    build_work.update(query.get('build_work', query.get('source_record', {}).get('work', {})))
            acquisition[key] = dict(source_builds=sum(len(t['queries']) for t in group), build_work=dict(build_work))
    assert saved['summary'] == summaries
    comparisons = []
    for old, new in zip(baseline['trials'], saved['trials']):
        assert (old['N'], old['source'], old['order']) == (new['N'], new['source'], new['order'])
        comparisons.append(dict(N=new['N'], source=new['source'], order=new['order'],
            baseline_status=old['status'], refresh_status=new['status'],
            baseline_queries=old['work']['query_calls'], refresh_queries=new['work']['query_calls'],
            baseline_steps=old['work']['counting_steps'], refresh_steps=new['work']['counting_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    literal_records = [dict(N=key[0], alpha=key[1], beta=key[2], pins=[list(p) for p in key[3]], **value)
                       for key, value in sorted(literal_cache.items())]
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
                baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
                source_hashes=hashes, summaries=summaries, records=records,
                independent_integer_references=literal_records, audit_replay_work=dict(counters),
                separately_aggregated_source_acquisition=acquisition,
                matched_policy_comparisons=comparisons, baseline_arithmetic_replays=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/global-affine-refresh-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/refreshed-carry-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/refreshed-carry-factor-runs.json')
    args = parser.parse_args()
    import global_affine_refresh as refresh_module
    import carry_state_source as builder
    import refreshed_carry_compiler as subject
    before = dict(refresh=binding(Path(refresh_module.__file__)), compiler=binding(Path(subject.__file__)))
    result = dict(schema='global-affine-refresh-audit-v1', auditor_binding=binding(Path(__file__)),
        source_bindings=before, local_refresh_controls=local_refresh_controls(refresh_module.refresh),
        integrated_controls=integrated_controls(builder, subject),
        cap_controls=cap_controls(refresh_module.refresh, subject), readout_change=check_readout_import_change(),
        public_trials=audit_public_trials(subject, args.declaration, args.runs), all_passed=True)
    assert before == dict(refresh=binding(Path(refresh_module.__file__)), compiler=binding(Path(subject.__file__)))
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, local=result['local_refresh_controls']['summary'],
        integrated=result['integrated_controls'], public=result['public_trials']['summaries'],
        replay=result['public_trials']['audit_replay_work']), sort_keys=True))


if __name__ == '__main__':
    main()
