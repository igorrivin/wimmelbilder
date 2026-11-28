#!/usr/bin/env python3
"""Independent pointwise and arithmetic audit of cancellative affine counting."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import isqrt
from pathlib import Path
import random

import check_parallel_coset_compiler as reference


HERE = Path(__file__).resolve().parent


def parity_values(terms, variables):
    assert all(term.weight == 1 and not term.poly for term in terms)
    return [sum(all(reference.row_value(row, word) == 0 for row in term.rows)
                for term in terms) % 2 for word in range(1 << variables)]


def check_terminal(terms, variables, inputs, meter):
    assert all(term.weight == 1 and not term.poly for term in terms)
    assert [term.rows for term in terms] == sorted(term.rows for term in terms)
    assert len(set(term.rows for term in terms)) == len(terms)
    assert len(set(tuple(row >> 1 for row in term.rows) for term in terms)) == len(terms)
    assert all(reference.reference_rows(term.rows, variables) == term.rows for term in terms)
    assert inputs == (len(terms) + meter.work.get('parallel_coset_merges', 0)
                      + 2 * meter.work.get('identical_coset_cancellations', 0))


def local_merges(subject):
    summary = Counter()
    for variables in range(4):
        family = reference.affine_supports(variables)
        summary['affine_supports'] += len(family)
        for a, b in product(family, repeat=2):
            terms = tuple(subject.Term(Fraction(1), item['rows'], ()) for item in (a, b))
            meter = subject.Meter()
            merged = subject.coalesce(terms, meter)
            assert parity_values(merged, variables) == parity_values(terms, variables)
            check_terminal(merged, variables, len(terms), meter)
            if a == b:
                assert merged == ()
            summary['pair_lists'] += 1
            summary['pair_assignment_checks'] += 1 << variables
        rng = random.Random(271828 + variables)
        for _ in range(256):
            terms = tuple(subject.Term(Fraction(1), rng.choice(family)['rows'], ())
                          for _ in range(rng.randrange(0, 17)))
            meter = subject.Meter()
            merged = subject.coalesce(terms, meter)
            assert parity_values(merged, variables) == parity_values(terms, variables)
            check_terminal(merged, variables, len(terms), meter)
            summary['overlap_cancellation_lists'] += 1
            summary['overlap_assignment_checks'] += 1 << variables
    # A newly merged parent must cancel a previously resident equal support.
    whole = subject.Term(Fraction(1), (), ())
    half0 = subject.Term(Fraction(1), (2,), ())
    half1 = subject.Term(Fraction(1), (3,), ())
    for terms in ((whole, half0, half1), (half0, whole, half1), (half0, half1, whole)):
        meter = subject.Meter()
        assert subject.coalesce(terms, meter) == ()
        assert meter.work['parallel_coset_merges'] == 1
        assert meter.work['identical_coset_cancellations'] == 1
    return dict(summary=dict(summary), parent_cancellation_orders=3)


def quadratic_controls():
    for variables in range(4):
        monomials = [m for m in range(1 << variables) if m.bit_count() <= 2]
        for index in range(1 << len(monomials)):
            yield variables, tuple(m for i, m in enumerate(monomials) if index >> i & 1)


def source_and_count_controls(subject):
    summary = Counter()
    controls = []
    for variables, poly in quadratic_controls():
        summary['quadratics'] += 1
        controls.append((variables, [poly]))
        for source in ('disjoint', 'overlap'):
            for cut in range(3):
                terms, certificate = subject.source_terms(poly, subject.Meter(), cut=cut, source=source)
                assert certificate['source'] == source and certificate['cut'] == cut
                expected = [1 ^ reference.polynomial_value(poly, word)
                            for word in range(1 << variables)]
                assert parity_values(terms, variables) == expected
                assert certificate['normalized_pieces'] == [dict(rows=list(t.rows), weight=1) for t in terms]
                summary['source_calls'] += 1
                summary['source_assignment_checks'] += 1 << variables
    rng = random.Random(314159)
    for _ in range(128):
        variables = rng.randrange(1, 7)
        monomials = [0] + [1 << i for i in range(variables)]
        equations = []
        for _ in range(rng.randrange(0, 8)):
            affine = [tuple(m for m in monomials if rng.randrange(2)) for _ in range(3)]
            equations.append(reference.xor_polynomials(
                reference.product_polynomials(affine[0], affine[1]), affine[2]))
        controls.append((variables, equations))
    controls.extend(((2, [(3,), (3,)]), (2, [(3,), (0, 3)]),
                     (0, []), (4, []), (2, [(1,), (0, 1)])))
    summary['systems'] = len(controls)
    for variables, equations in controls:
        expected_count = reference.literal_count(variables, equations)
        summary['literal_assignments'] += 1 << variables
        for source in ('disjoint', 'overlap'):
            for order in ('ascending', 'descending'):
                for cut in range(3):
                    result = subject.count(variables, equations, order=order, cut=cut, source=source)
                    assert result['status'] == 'complete', (variables, equations, result)
                    assert result['value_mod2'] == expected_count % 2
                    assert result['coefficient_ring'] == 'F2' and 'count' not in result
                    summary['count_calls'] += 1
    return dict(summary)


def cap_controls(subject):
    records = []
    for source in ('disjoint', 'overlap'):
        for name, variables, equations, caps, reason in (
            ('variables', 1, [], dict(max_variables=0), 'input_variables'),
            ('equations', 2, [(3,)], dict(max_equations=0), 'input_equations'),
            ('steps', 2, [(3,)], dict(max_steps=0), 'steps'),
            ('products', 3, [(3,), (5,)], dict(max_term_products=0), 'term_products'),
            ('lists', 2, [(3,)], dict(max_terms=1), 'list_terms'),
            ('raw_coefficient', 1, [], dict(max_coefficient_bits=1), 'coefficient_bits'),
        ):
            result = subject.count(variables, equations, source=source, caps=caps)
            assert result['status'] == 'resource_limit' and result['reason'] == reason
            assert 'value_mod2' not in result and 'count' not in result
            records.append(dict(control=name, source=source, result=result))
        result = subject.count(4, [(3, 12)], source=source)
        assert result['status'] == 'unsupported_source'
        assert 'value_mod2' not in result and 'count' not in result
        records.append(dict(control='rank_four_source', source=source, result=result))
    unit = subject.Term(Fraction(1), (), ())
    meter = subject.Meter(dict(max_coefficient_bits=0))
    try:
        subject.coalesce([unit], meter)
    except subject.ResourceLimit as error:
        assert str(error) == 'coefficient_bits'
    else:
        raise AssertionError('standalone unit coefficient escaped cap')
    assert subject.coalesce([unit, unit], subject.Meter(dict(max_coefficient_bits=1))) == ()
    invalid_terms = [subject.Term(Fraction(value), (), ()) for value in (0, -1, 2, Fraction(1, 2))]
    invalid_terms.append(subject.Term(Fraction(1), (), (1,)))
    for term in invalid_terms:
        try:
            subject.coalesce([term], subject.Meter())
        except ValueError:
            pass
        else:
            raise AssertionError('invalid parity term accepted')
    malformed = [lambda: subject.count(-1, []), lambda: subject.count(True, []),
                 lambda: subject.count(1, [(2,)]), lambda: subject.count(3, [(7,)]),
                 lambda: subject.count(1, [], source='unknown'),
                 lambda: subject.count(1, [], cut=True),
                 lambda: subject.count(1, [], order='unknown')]
    for invoke in malformed:
        try:
            invoke()
        except ValueError:
            pass
        else:
            raise AssertionError('malformed compiler input accepted')
    return dict(records=records, standalone_coefficient_cap=True,
                unit_pair_cancels_under_one_bit_cap=True,
                invalid_terms=len(invalid_terms), malformed_inputs=len(malformed))


def binding(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def previous_integer_controls(subject):
    import adder_presentations as adder
    path = HERE / 'results/parallel-coset-runs.json'
    saved = json.loads(path.read_text())
    cases = {}
    for row in saved['runs']:
        if row['result']['status'] != 'complete':
            continue
        key = row['N'], row['alpha'], row['beta'], tuple(map(tuple, row['pins'])), row['order']
        count = row['result']['count']
        assert key not in cases or cases[key] == count
        cases[key] = count
    records = []
    for (N, alpha, beta, pins, order), count in sorted(cases.items()):
        plan = adder.compression_plan(alpha, beta, None, max_total_bits=32, max_plan_steps=200000)
        assert plan['status'] == 'complete'
        circuit = adder.build_presentation(N, alpha, beta, 'direct', plan,
            x_pins=dict(pins), caps=saved['declaration']['build_caps'])
        assert circuit['status'] == 'built'
        for source in ('disjoint', 'overlap'):
            result = subject.count(circuit['variables'], circuit['equations'], order=order,
                source=source, cut=0, caps=saved['declaration']['count_caps'])
            assert 'count' not in result
            assert result['status'] in ('complete', 'resource_limit')
            if result['status'] == 'complete':
                assert result['value_mod2'] == count % 2
            else:
                assert 'value_mod2' not in result
            records.append(dict(N=N, alpha=alpha, beta=beta, pins=[list(p) for p in pins],
                source=source, order=order, previous_integer_count=count,
                status=result['status'], value_mod2=result.get('value_mod2'),
                reason=result.get('reason'), work=result['work']))
    return dict(previous_record_binding=binding(path), distinct_previous_completed_queries=len(cases),
                calls=len(records), completed=sum(r['status'] == 'complete' for r in records),
                records=records)


class ReplayStop(Exception):
    pass


def independent_classes(N):
    n = N.bit_length()
    classes = [(a, total - a) for total in (n, n + 1)
               for a in range(2, total // 2 + 1) if total - a >= 2]
    return sorted(set(classes), key=lambda p: (p[1] - p[0], p[0], p[1]))


def replay_trial(subject, trial, declared, literal_cache, audit_counters):
    """Reconstruct the adaptive path independently, replaying each issued count."""
    import adder_presentations as adder
    import check_quadratic_phase_compiler as gate_reference
    N, source, order = (trial[key] for key in ('N', 'source', 'order'))
    queries, plans, decisions = [], [], []
    used_steps = cache_hits = 0

    def finish(status, **details):
        result = dict(N=N, input_bits=N.bit_length(), order=order, source=source,
            status=status, queries=queries, plans=plans, decisions=decisions,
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
            work=result['work'], plan_calls=len(plans), source_builds=len(queries),
            all_queries_replayed=True, exact_adaptive_decisions_reconstructed=True)

    if N.bit_length() > declared['build_caps']['max_input_bits']:
        return finish('resource_limit', reason='input_bits')
    root = isqrt(N)
    if root * root == N:
        assert 1 < root < N
        return finish('factor', divisor=root, partner=root, method='public_square_check')
    try:
        for alpha, beta in independent_classes(N):
            plan = adder.compression_plan(alpha, beta, None, **declared['plan_caps'])
            expected_plan = dict(alpha=alpha, beta=beta, result=plan)
            assert expected_plan == trial['plans'][len(plans)]
            plans.append(expected_plan)
            audit_counters['plan_calls'] += 1
            if plan['status'] != 'complete':
                raise ReplayStop('plan:' + plan['reason'])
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
                circuit = adder.build_presentation(N, alpha, beta, 'direct', plan,
                    x_pins=dict(key), caps=declared['build_caps'])
                audit_counters['source_builds'] += 1
                expected = dict(alpha=alpha, beta=beta, pins=[list(p) for p in key],
                                source_status=circuit['status'])
                recorded = trial['queries'][len(queries)]
                if circuit['status'] != 'built':
                    expected['source_record'] = circuit
                    assert expected == recorded
                    queries.append(expected)
                    raise ReplayStop('source:' + circuit.get('reason', circuit['status']))
                expected.update(circuit_digest=circuit['circuit_digest'], variables=circuit['variables'],
                                equations=len(circuit['equations']), build_work=circuit['build_work'])
                literal_key = N, alpha, beta, key
                if literal_key not in literal_cache:
                    literal_cache[literal_key] = reference.integer_reference(circuit, gate_reference)
                truth = literal_cache[literal_key]
                assert truth['count'] in (0, 1, 2)
                caps = dict(declared['count_caps'], max_steps=min(declared['count_caps']['max_steps'], remaining))
                replay = subject.count(circuit['variables'], circuit['equations'],
                                       order=order, source=source, cut=0, caps=caps)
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
    assert declared['schema'] == 'affine-parity-factor-declaration-v1'
    assert saved['schema'] == 'affine-parity-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    before = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert before == declared['sources']
    assert declared['compiler_sources'] == ['disjoint', 'overlap']
    assert declared['orders'] == ['ascending', 'descending'] and declared['cut'] == 0
    assert declared['public_arguments'] == ['N', 'order', 'source']
    assert declared['max_queries'] == 96 and declared['max_trial_counting_steps'] == 30000000
    assert declared['plan_caps'] == dict(max_total_bits=32, max_plan_steps=200000)
    assert len(declared['fixtures']) == 10 and declared['trials'] == len(saved['trials']) == 40
    prior_path = HERE / 'results/parallel-coset-declaration.json'
    previous_models = json.loads(prior_path.read_text())['models']
    assert declared['fixtures'] == previous_models
    for fixture in declared['fixtures']:
        certificate = fixture['certification']
        p, q = certificate['p'], certificate['q']
        assert p * q == fixture['N'] == certificate['exact_product'] and p != q
        assert all(all(prime % d for d in range(2, isqrt(prime) + 1)) for prime in (p, q))
    expected_order = [(fixture['N'], source, order) for fixture in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    literal_cache, audit_counters = {}, Counter()
    records = [replay_trial(subject, trial, declared, literal_cache, audit_counters)
               for trial in saved['trials']]
    expected_summary = {source: dict(trials=20,
        factors=sum(t['status'] == 'factor' for t in saved['trials'] if t['source'] == source),
        queries=sum(t['work']['query_calls'] for t in saved['trials'] if t['source'] == source),
        counting_steps=sum(t['work']['counting_steps'] for t in saved['trials'] if t['source'] == source),
        products=sum(t['work']['term_products'] for t in saved['trials'] if t['source'] == source))
        for source in declared['compiler_sources']}
    assert expected_summary == saved['summary']
    acquisition = {}
    for source in declared['compiler_sources']:
        build_work, plan_work = Counter(), Counter()
        plan_calls = source_builds = 0
        for trial in saved['trials']:
            if trial['source'] != source:
                continue
            for plan in trial['plans']:
                plan_calls += 1
                plan_work.update(plan['result'].get('work', {}))
            for query in trial['queries']:
                source_builds += 1
                build_work.update(query.get('build_work', {}))
        acquisition[source] = dict(plan_calls=plan_calls, source_builds=source_builds,
                                    plan_work=dict(plan_work), build_work=dict(build_work))
    assert before == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    literal_records = [dict(N=key[0], alpha=key[1], beta=key[2], pins=[list(p) for p in key[3]], **value)
                       for key, value in sorted(literal_cache.items())]
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        earlier_fixture_binding=binding(prior_path), source_hashes=before, summary=expected_summary,
        records=records, independent_integer_references=literal_records,
        separately_aggregated_acquisition=acquisition, audit_replay_work=dict(audit_counters),
        scope='Recorded parity values and complete adaptive decisions independently checked; integer references are audit-only.')


def readout_edge_controls(subject, declaration_path):
    import public_affine_parity_factor as algorithm
    declared = json.loads(declaration_path.read_text())
    literal_cache, counters, records = {}, Counter(), []
    for N, required_status in ((15, 'factor'), (21, 'factor'), (35, 'factor'),
                               (49, 'factor'), (31, 'no_factor_in_complete_classes'),
                               ((1 << 40) + 1, 'resource_limit')):
        for source in ('disjoint', 'overlap'):
            result = algorithm.factor(N, source=source)
            assert result['status'] == required_status
            records.append(replay_trial(subject, result, declared, literal_cache, counters))
    old_queries, old_steps = algorithm.MAX_QUERIES, algorithm.MAX_TRIAL_STEPS
    try:
        algorithm.MAX_QUERIES = 0
        result = algorithm.factor(35)
        assert result['status'] == 'resource_limit' and result['reason'] == 'trial_query_cap'
        records.append(replay_trial(subject, result, dict(declared, max_queries=0), literal_cache, counters))
        algorithm.MAX_QUERIES = old_queries
        algorithm.MAX_TRIAL_STEPS = 0
        result = algorithm.factor(35)
        assert result['status'] == 'resource_limit' and result['reason'] == 'trial_counting_steps'
        records.append(replay_trial(subject, result, dict(declared, max_trial_counting_steps=0), literal_cache, counters))
    finally:
        algorithm.MAX_QUERIES, algorithm.MAX_TRIAL_STEPS = old_queries, old_steps
    for N in (True, -3, 0, 1, 2, 4):
        try:
            algorithm.factor(N)
        except ValueError:
            pass
        else:
            raise AssertionError('malformed readout input accepted')
    return dict(records=records, audited_readout_calls=len(records),
                arithmetic_calls_in_each_generation_and_replay=counters['count_calls'],
                malformed_inputs=6, scope='Separate bounded API controls; no change to declared public trials.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/affine-parity-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/affine-parity-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/affine-parity-factor-runs.json')
    args = parser.parse_args()
    import affine_parity_compiler as subject
    before = binding(Path(subject.__file__))
    result = dict(schema='affine-parity-audit-v1', subject_binding=before,
        auditor_binding=binding(Path(__file__)), reference_binding=binding(Path(reference.__file__)),
        local_merges=local_merges(subject), source_and_count_controls=source_and_count_controls(subject),
        cap_controls=cap_controls(subject), previous_integer_controls=previous_integer_controls(subject),
        public_trials=audit_public_trials(subject, args.declaration, args.runs),
        readout_edge_controls=readout_edge_controls(subject, args.declaration))
    assert before == binding(Path(subject.__file__))
    result['all_passed'] = True
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, merges=result['local_merges']['summary'],
                         local=result['source_and_count_controls'],
                         public=result['public_trials']['summary']), sort_keys=True))


if __name__ == '__main__':
    main()
