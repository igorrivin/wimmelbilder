#!/usr/bin/env python3
"""Independent replay of the factor-swap omission and all acquired pin parities."""
import argparse
import ast
from collections import Counter
import json
from math import isqrt
from pathlib import Path

import check_affine_parity_compiler as baseline_audit

HERE = Path(__file__).resolve().parent
reference = baseline_audit.reference
binding = baseline_audit.binding
independent_classes = baseline_audit.independent_classes
ReplayStop = baseline_audit.ReplayStop


def certify_swap_zero(N, width):
    """Audit-only integer enumeration; no public source/count acquisition."""
    assert isqrt(N) ** 2 != N
    pairs = set()
    for x in range((1 << (width - 1)) + 1, 1 << width, 2):
        y, remainder = divmod(N, x)
        if remainder == 0 and y.bit_length() == width and y % 2:
            pairs.add((x, y))
    assert all(x != y and (y, x) in pairs for x, y in pairs)
    assert len(pairs) % 2 == 0
    return dict(N=N, width=width, pairs=[list(p) for p in sorted(pairs)],
                exact_parity=0, fixed_point_free_swap=True,
                audit_integer_candidates=1 << (width - 2))


def replay_trial(subject, trial, declared, literal_cache, audit_counters):
    """Reconstruct the adaptive path independently, replaying each issued count."""
    import adder_presentations as adder
    import check_quadratic_phase_compiler as gate_reference
    N, source, order = (trial[key] for key in ('N', 'source', 'order'))
    queries, plans, decisions = [], [], []
    swap_certificates = []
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
            all_queries_replayed=True, exact_adaptive_decisions_reconstructed=True,
            swap_certificates=swap_certificates)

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


def readout_edge_controls(subject, declaration_path):
    import symmetric_affine_parity_factor as algorithm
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


def check_only_policy_change():
    old_path = HERE / 'public_affine_parity_factor.py'
    new_path = HERE / 'symmetric_affine_parity_factor.py'
    expected_branch = ast.parse('''if alpha == beta:
    total = 0
    decisions.append(dict(alpha=alpha, beta=beta,
        mode="factor_swap_certified_zero", omitted_pins=[]))
else:
    total = query(())
''').body[0]
    expected_dump = ast.dump(expected_branch, include_attributes=False)

    class RemoveCertifiedBranch(ast.NodeTransformer):
        removed = 0

        def visit_If(self, node):
            if ast.dump(node, include_attributes=False) == expected_dump:
                self.removed += 1
                return node.orelse
            return self.generic_visit(node)

    def parse_without_docstring(path):
        tree = ast.parse(path.read_text())
        assert isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant)
        assert isinstance(tree.body[0].value.value, str)
        tree.body = tree.body[1:]
        return tree

    old, new = parse_without_docstring(old_path), parse_without_docstring(new_path)
    transform = RemoveCertifiedBranch()
    changed = transform.visit(new)
    assert transform.removed == 1
    assert ast.dump(old, include_attributes=False) == ast.dump(changed, include_attributes=False)
    return dict(baseline_binding=binding(old_path), variant_binding=binding(new_path),
                only_executable_change='Replace the balanced unpinned query by the certified zero and its decision marker.')


def audit_trials(subject, declaration_path, result_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'symmetric-affine-parity-factor-declaration-v1'
    assert saved['schema'] == 'symmetric-affine-parity-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    baseline_path = HERE / 'results/affine-parity-factor-runs.json'
    baseline = json.loads(baseline_path.read_text())
    assert declared['baseline_sha256'] == binding(baseline_path)['sha256']
    for key in ('fixtures', 'compiler_sources', 'orders', 'cut', 'trials', 'class_order',
                'public_arguments', 'stop_policy', 'count_caps', 'build_caps', 'plan_caps',
                'max_queries', 'max_trial_counting_steps', 'scope'):
        assert declared[key] == baseline['declaration'][key]
    assert declared['known_query'] == 'Unpinned equal-length parity zero, certified by factor-swap after nonsquare check.'
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    for name, value in hashes.items():
        if name in baseline['declaration']['sources']:
            assert value == baseline['declaration']['sources'][name]
    baseline_audit_path = HERE / 'results/affine-parity-audit.json'
    audited_baseline = json.loads(baseline_audit_path.read_text())
    assert audited_baseline['all_passed'] is True
    assert audited_baseline['public_trials']['result_binding'] == binding(baseline_path)
    assert audited_baseline['auditor_binding'] == binding(Path(baseline_audit.__file__))
    expected_order = [(fixture['N'], source, order) for fixture in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert len(expected_order) == declared['trials'] == len(saved['trials']) == 40
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    literal_cache, counters = {}, Counter()
    records = [replay_trial(subject, trial, declared, literal_cache, counters) for trial in saved['trials']]
    assert counters['swap_zero_certifications'] == 40
    assert all(not (q['alpha'] == q['beta'] and q['pins'] == [])
               for trial in saved['trials'] for q in trial['queries'])
    expected_summary = {source: dict(trials=20,
        factors=sum(t['status'] == 'factor' for t in saved['trials'] if t['source'] == source),
        queries=sum(t['work']['query_calls'] for t in saved['trials'] if t['source'] == source),
        counting_steps=sum(t['work']['counting_steps'] for t in saved['trials'] if t['source'] == source),
        products=sum(t['work']['term_products'] for t in saved['trials'] if t['source'] == source))
        for source in declared['compiler_sources']}
    assert saved['summary'] == expected_summary
    acquisition, comparisons = {}, []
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
    for old, new in zip(baseline['trials'], saved['trials']):
        comparisons.append(dict(N=new['N'], source=new['source'], order=new['order'],
            baseline_status=old['status'], variant_status=new['status'],
            baseline_queries=old['work']['query_calls'], variant_queries=new['work']['query_calls'],
            baseline_steps=old['work']['counting_steps'], variant_steps=new['work']['counting_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    literal_records = [dict(N=key[0], alpha=key[1], beta=key[2], pins=[list(p) for p in key[3]], **value)
                       for key, value in sorted(literal_cache.items())]
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
        source_hashes=hashes, summary=expected_summary, records=records,
        independent_integer_references=literal_records, separately_aggregated_acquisition=acquisition,
        comparisons=comparisons, audit_replay_work=dict(counters),
        baseline_arithmetic_replays_in_this_checker=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/symmetric-affine-parity-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/symmetric-affine-parity-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/symmetric-affine-parity-factor-runs.json')
    args = parser.parse_args()
    import affine_parity_compiler as subject
    result = dict(schema='symmetric-affine-parity-audit-v1', auditor_binding=binding(Path(__file__)),
                  policy_change=check_only_policy_change(),
                  declared_trials=audit_trials(subject, args.declaration, args.runs),
                  readout_edge_controls=readout_edge_controls(subject, args.declaration), all_passed=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, public=result['declared_trials']['summary'],
                         replay_work=result['declared_trials']['audit_replay_work']), sort_keys=True))


if __name__ == '__main__':
    main()
