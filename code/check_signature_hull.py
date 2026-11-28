#!/usr/bin/env python3
"""Independent canonical signatures, hybrid indexing, and contraction audit."""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import random

import check_common_hull_compiler as hull_reference
import check_parallel_coset_compiler as affine_reference
import check_protected_carry_compiler as boundary_reference
from quadratic_phase_compiler import Term, ResourceLimit


HERE = Path(__file__).resolve().parent
binding = boundary_reference.binding
linear_rref = hull_reference.linear_rref
span = hull_reference.span


def reference_signatures(rows):
    """Enumerate coefficient kernels, independently of any row projection rule."""
    rank = len(rows)
    vectors = []
    for coefficients in range(1 << rank):
        vector = 0
        for i, row in enumerate(rows):
            if coefficients >> i & 1:
                vector ^= row
        vectors.append(vector)
    assert len(set(vectors)) == 1 << rank
    result = {linear_rref(rows)}
    for functional in range(1, 1 << rank):
        kernel = [vector for coefficients, vector in enumerate(vectors)
                  if (functional & coefficients).bit_count() % 2 == 0]
        reduced = linear_rref(kernel)
        assert len(reduced) == rank - 1
        result.add(reduced)
    assert len(result) == 1 << rank
    return frozenset(result)


def unit_term(rows):
    return Term(Fraction(1), tuple(rows), ())


def indicator(rows, variables):
    return sum(int(all(affine_reference.row_value(row, word) == 0 for row in rows)) << word
               for word in range(1 << variables))


def truth(terms, variables):
    result = 0
    for term in terms:
        if term is not None:
            assert term.weight == 1 and not term.poly
            result ^= indicator(term.rows, variables)
    return result


def eligible(left, right):
    common = hull_reference.independent_intersection(left, right)
    return max(len(left) - len(common), len(right) - len(common)) <= 1


def check_signatures(subject, rows):
    meter = subject.Meter()
    generated = list(subject.iter_signatures(tuple(rows), meter))
    keys = [tuple(key) for key, _ in generated]
    assert len(generated) == 1 << len(rows)
    assert len(set(keys)) == len(keys)
    assert frozenset(keys) == reference_signatures(rows)
    assert keys[0] == tuple(rows) and generated[0][1] == 0
    for key, extra in generated:
        key = tuple(key)
        assert linear_rref(key) == key
        assert linear_rref(key + (extra,)) == tuple(rows)
        pivots = sum(1 << (row.bit_length() - 1) for row in key)
        assert not extra & pivots
        if key != tuple(rows):
            assert len(key) + 1 == len(rows) and extra
    return frozenset(keys), meter.work


def signature_controls(subject, *, include_constant_spaces=False):
    totals, ranks, pair_kinds = Counter(), Counter(), Counter()
    for variables in range(5):
        family = affine_reference.affine_supports(variables)
        records = []
        affine_truths = {0}
        for item in family:
            rows = tuple(item['rows'])
            keys, work = check_signatures(subject, rows)
            value = indicator(rows, variables)
            affine_truths.add(value)
            records.append((rows, keys, value, span(rows)))
            totals.update(dict(affine_generator_calls=1, affine_keys=len(keys), generation_steps=work['steps']))
            ranks[len(rows)] += 1
        for left, right in product(records, repeat=2):
            shared = left[1] & right[1]
            common_rank = len(left[3] & right[3]).bit_length() - 1
            expected = max(len(left[0]) - common_rank, len(right[0]) - common_rank) <= 1
            assert bool(shared) == expected
            assert bool(shared) == ((left[2] ^ right[2]) in affine_truths)
            if left[0] == right[0]:
                assert len(shared) == 1 << len(left[0])
                pair_kinds['identical'] += 1
            elif expected:
                assert len(shared) == 1
                pair_kinds['distinct_eligible'] += 1
            else:
                assert not shared
                pair_kinds['ineligible'] += 1
            totals['ordered_pair_checks'] += 1
    assert totals['affine_generator_calls'] == 373 and totals['affine_keys'] == 2077
    assert totals['ordered_pair_checks'] == 96981
    if include_constant_spaces:
        for dimension in range(5):
            for item in hull_reference.linear_spaces(dimension):
                keys, _ = check_signatures(subject, item['rows'])
                totals['generic_linear_generator_calls'] += 1
                totals['generic_linear_keys'] += len(keys)
                totals['constant_containing_spaces'] += int(1 in item['span'])
        assert totals['generic_linear_generator_calls'] == 91 and totals['generic_linear_keys'] == 373
    for rank in (5, 6):
        for constant in (0, 1):
            rows = tuple((1 << (i + 1)) | constant for i in range(rank - 1, -1, -1))
            keys, _ = check_signatures(subject, rows)
            totals['upper_threshold_generator_calls'] += 1
            totals['upper_threshold_keys'] += len(keys)
    return dict(summary=dict(totals), affine_input_ranks=dict(ranks), pair_kinds=dict(pair_kinds))


def insertion_controls(subject):
    totals = Counter()
    for variables in range(5):
        for item in affine_reference.affine_supports(variables):
            rows = tuple(item['rows'])
            for newrow in range(1 << (variables + 1)):
                expected = boundary_reference.carry_reference.reference_rref(rows + (newrow,), variables)
                meter = subject.Meter()
                actual = subject.insert_affine_row(rows, newrow, meter)
                actual_rows = None if actual is None else actual.rows
                assert actual_rows == expected
                if actual is not None:
                    assert actual.weight == 1 and not actual.poly
                totals.update(dict(insertion_calls=1, inconsistent=int(actual is None),
                                   unchanged=int(actual_rows == rows), work_steps=meter.work['steps']))
    assert totals['insertion_calls'] == 10742
    return dict(totals)


def check_stream(subject, terms, variables, threshold, caps=None):
    meter = subject.Meter(caps, max_signature_rank=threshold)
    result = subject.coalesce(iter(terms), meter)
    assert truth(result, variables) == truth(terms, variables)
    assert tuple(term.rows for term in result) == tuple(sorted(term.rows for term in result))
    for i, left in enumerate(result):
        assert boundary_reference.carry_reference.reference_rref(left.rows, variables) == left.rows
        for right in result[i + 1:]:
            assert not eligible(left.rows, right.rows)
    acquisitions = Counter()
    for certificate in meter.hull_trace:
        left, right = unit_term(certificate['left_rows']), unit_term(certificate['right_rows'])
        parent = unit_term(certificate['parent_rows'])
        hull_reference.check_certificate(left, right, True, parent, certificate, variables)
        acquisition = certificate['acquisition']
        acquisitions[acquisition] += 1
        if acquisition == 'low_rank_signature':
            assert max(len(left.rows), len(right.rows)) <= threshold
        else:
            assert acquisition == 'gaussian_fallback'
            assert max(len(left.rows), len(right.rows)) > threshold
    assert acquisitions['low_rank_signature'] == meter.work.get('signature_verified_hits', 0)
    assert len(meter.hull_trace) == meter.work.get('hull_nonparallel_merges', 0)
    inputs = sum(term is not None for term in terms)
    merges = meter.work.get('parallel_coset_merges', 0) + meter.work.get('hull_nonparallel_merges', 0)
    cancellations = meter.work.get('identical_coset_cancellations', 0)
    assert inputs == meter.work.get('hull_input_terms', 0) == len(result) + merges + 2 * cancellations
    assert meter.work['signature_live_records'] == meter.work['signature_live_payload_bits'] == 0
    assert meter.work.get('signature_released_records', 0) == meter.work.get('signature_index_insertions', 0)
    assert meter.work['signature_peak_records'] <= meter.signature_limits['max_records']
    assert meter.work['signature_peak_payload_bits'] <= meter.signature_limits['max_payload_bits']
    if all(term is None or len(term.rows) <= threshold for term in terms):
        assert meter.work.get('signature_fallback_pair_tests', 0) == 0
    return result, meter


def streaming_controls(subject):
    rng, totals = random.Random(3316624), Counter()
    thresholds = (0, 1, 2, 3, 4, 6)
    for variables in range(5):
        family = affine_reference.affine_supports(variables)
        for _ in range(128):
            terms = [unit_term(rng.choice(family)['rows']) for _ in range(rng.randrange(0, 17))]
            if rng.randrange(2):
                terms.insert(rng.randrange(len(terms) + 1), None)
            for threshold in thresholds:
                result, meter = check_stream(subject, terms, variables, threshold)
                totals.update(dict(stream_calls=1, literal_points=1 << variables,
                    input_terms=sum(t is not None for t in terms), output_terms=len(result),
                    signature_hits=meter.work.get('signature_verified_hits', 0),
                    fallback_pairs=meter.work.get('signature_fallback_pair_tests', 0),
                    cross_rank_pairs=meter.work.get('signature_cross_rank_pair_tests', 0)))
    named = {}
    cases = {
        'indexed_intersection': (2, [(2,), (4,)], 1),
        'high_high_intersection': (2, [(2,), (4,)], 0),
        'low_then_high_nested': (2, [(2,), (4, 2)], 1),
        'high_then_low_nested': (2, [(4, 2), (2,)], 1),
        'indexed_nested': (2, [(2,), (4, 2)], 2),
        'low_low_ineligible': (3, [(4, 2), (8, 3)], 2),
        'removed_keys_after_merge': (2, [(2,), (4,), (2,)], 1),
        'removed_keys_after_cancel': (2, [(2,), (2,), (4,)], 1),
        'nested_remove_reinsert': (2, [(2,), (4, 2), (2,)], 2),
        'all_cancelled': (2, [(2,), (4,), (4,), (2,)], 2),
    }
    for name, (variables, rows, threshold) in cases.items():
        result, meter = check_stream(subject, [unit_term(r) for r in rows], variables, threshold)
        named[name] = dict(threshold=threshold, output_rows=[list(t.rows) for t in result],
                           work=meter.work, certificates=meter.hull_trace)
    for name in ('indexed_intersection', 'indexed_nested', 'low_low_ineligible'):
        assert named[name]['work'].get('signature_fallback_pair_tests', 0) == 0
    for name in ('low_then_high_nested', 'high_then_low_nested'):
        assert named[name]['work']['signature_cross_rank_pair_tests'] >= 1
    assert named['high_high_intersection']['work']['signature_fallback_pair_tests'] >= 1
    assert named['all_cancelled']['output_rows'] == []
    points = {next(iter(item['support'])): item['rows'] for item in affine_reference.affine_supports(3)
              if len(item['support']) == 1}
    nonconfluence = []
    for order in ((0, 1, 2, 3, 4, 5), (0, 4, 1, 3, 2, 5)):
        result, meter = check_stream(subject, [unit_term(points[i]) for i in order], 3, 6)
        nonconfluence.append(dict(input_points=list(order), output_rows=[list(t.rows) for t in result],
                                 retained_terms=len(result), work=meter.work))
    assert [row['retained_terms'] for row in nonconfluence] == [2, 3]
    return dict(summary=dict(totals), thresholds=list(thresholds), named_controls=named,
                nonconfluence=nonconfluence)


def cap_controls(subject):
    terms = [unit_term((2,)), unit_term((4,)), unit_term((2,))]
    full_meter = subject.Meter()
    full = subject.coalesce(terms, full_meter)
    assert truth(full, 2) == truth(terms, 2)
    full_steps = full_meter.work['steps']
    failures = Counter()
    for limit in range(full_steps):
        meter = subject.Meter(dict(max_steps=limit))
        try:
            subject.coalesce(terms, meter)
        except ResourceLimit as error:
            failures[str(error)] += 1
            assert meter.work['signature_live_records'] == meter.work['signature_live_payload_bits'] == 0
            assert meter.work['signature_peak_records'] <= meter.signature_limits['max_records']
            assert meter.work['signature_peak_payload_bits'] <= meter.signature_limits['max_payload_bits']
        else:
            raise AssertionError('unfinished indexed stream returned a result')
    other = []
    for caps, reason in ((dict(max_terms=0), 'list_terms'),
                         (dict(max_coefficient_bits=0), 'coefficient_bits'),
                         (dict(max_variables=0), 'signature_input_rows')):
        meter = subject.Meter(caps)
        try:
            subject.coalesce([terms[0]], meter)
        except ResourceLimit as error:
            assert str(error) == reason
            assert meter.work['signature_live_records'] == meter.work['signature_live_payload_bits'] == 0
            other.append(reason)
        else:
            raise AssertionError('indexed stream cap ignored')
    # Direct reservation preflights are independent of step exhaustion.
    meter = subject.Meter(dict(max_terms=0), max_signature_rank=0)
    meter.reserve_signature(1)
    try:
        meter.reserve_signature(1)
    except ResourceLimit as error:
        assert str(error) == 'signature_records' and meter.work['signature_live_records'] == 1
    else:
        raise AssertionError('record preflight ignored')
    meter.release_signatures(1, 1)
    meter = subject.Meter(dict(max_steps=10))
    try:
        meter.reserve_signature(11)
    except ResourceLimit as error:
        assert str(error) == 'signature_payload_bits' and meter.work['steps'] == 0
        assert meter.work['signature_live_records'] == meter.work['signature_live_payload_bits'] == 0
    else:
        raise AssertionError('payload preflight ignored')
    for rank in range(1, 7):
        rows = tuple(1 << (i + 1) for i in range(rank - 1, -1, -1))
        try:
            list(subject.iter_signatures(rows, subject.Meter(max_signature_rank=rank - 1)))
        except ResourceLimit as error:
            assert str(error) == 'signature_rank'
        else:
            raise AssertionError('explicit signature threshold ignored')
    malformed = [(lambda value=value: subject.Meter(max_signature_rank=value))
                 for value in (-1, 7, True, None)]
    malformed += [(lambda rows=rows: list(subject.iter_signatures(rows, subject.Meter())))
                  for rows in ((1,), (0,), (2, 4), (6, 2), (-2,), (True,))]
    malformed += [lambda: subject.coalesce([Term(Fraction(2), (2,), ())], subject.Meter()),
                  lambda: subject.coalesce([Term(Fraction(1), (2,), (1,))], subject.Meter())]
    for invoke in malformed:
        try:
            invoke()
        except ValueError:
            pass
        else:
            raise AssertionError('malformed signature input accepted')
    return dict(full_stream_steps=full_steps, step_cap_calls=full_steps, step_cap_reasons=dict(failures),
                other_stream_cap_calls=len(other), reservation_preflight_controls=2,
                signature_rank_cap_calls=6, malformed_calls=len(malformed))


def inspect_indexed_result(result, variables):
    checks = Counter(hull_reference.inspect_hull_trace(result, variables))
    limits, work = result['signature_limits'], result['work']
    threshold = limits['max_signature_rank']
    assert threshold == 6
    assert limits['max_records'] == (result['caps']['max_terms'] + 1) * (1 << threshold)
    assert limits['max_payload_bits'] == result['caps']['max_steps']
    assert work['signature_live_records'] == work['signature_live_payload_bits'] == 0
    assert work['signature_peak_records'] <= limits['max_records']
    assert work['signature_peak_payload_bits'] <= limits['max_payload_bits']
    acquisitions = Counter()
    for certificate in result['hull_trace']:
        rank = max(len(certificate['left_rows']), len(certificate['right_rows']))
        acquisition = certificate['acquisition']
        if acquisition == 'low_rank_signature':
            assert rank <= threshold
        else:
            assert acquisition == 'gaussian_fallback' and rank > threshold
        acquisitions[acquisition] += 1
    hits = work.get('signature_verified_hits', 0)
    if result['status'] == 'complete':
        assert hits == acquisitions['low_rank_signature']
    else:
        assert hits - acquisitions['low_rank_signature'] in (0, 1)
    checks.update(acquisitions)
    checks['checked_index_cleanup'] += 1
    return dict(checks)


class CheckedCompiler:
    def __init__(self, subject):
        self.subject, self.checks = subject, Counter()

    def contract(self, variables, records, **kwargs):
        result = self.subject.contract(variables, records, **kwargs)
        self.checks.update(inspect_indexed_result(result, variables))
        return result


def import_controls():
    result = []
    for old_name, new_name, old_import, new_import in (
        ('common_hull_refresh.py', 'signature_hull_refresh.py', 'common_hull_xor', 'signature_hull_xor'),
        ('public_common_hull_factor.py', 'public_signature_hull_factor.py',
         'common_hull_carry_compiler', 'signature_hull_carry_compiler')):
        old, new = [ast.parse((HERE / name).read_text()) for name in (old_name, new_name)]
        for tree in (old, new):
            if isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant):
                tree.body = tree.body[1:]
        changes = 0
        for node in ast.walk(new):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name == new_import:
                        alias.name = old_import
                        changes += 1
            elif isinstance(node, ast.ImportFrom) and node.module == new_import:
                node.module = old_import
                changes += 1
        assert changes == 1 and ast.dump(old) == ast.dump(new)
        result.append(dict(old=binding(HERE / old_name), new=binding(HERE / new_name),
                           sole_executable_change=f'{old_import} -> {new_import}'))
    return result


def integrated_controls(builder, compiler):
    checked = CheckedCompiler(compiler)
    controls, _ = boundary_reference.system_controls(builder, checked)
    caps = boundary_reference.compiler_cap_controls(checked)
    return dict(boundaries=controls, compiler_caps=caps, index_checks=dict(checked.checks))


def audit_public_trials(builder, compiler, moments, declaration_path, result_path):
    declared, saved = json.loads(declaration_path.read_text()), json.loads(result_path.read_text())
    assert declared['schema'] == 'signature-hull-factor-declaration-v1'
    assert saved['schema'] == 'signature-hull-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    assert declared['trials'] == len(saved['trials']) == declared['matched_policy_trials'] == 40
    assert declared['max_signature_rank'] == 6
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline_audit_path = HERE / 'results/common-hull-compiler-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] is True
    assert baseline_audit['public_trials']['result_binding'] == binding(baseline_path)
    for key in ('fixtures', 'compiler_sources', 'orders', 'trials', 'matched_policy_trials', 'class_order',
                'public_arguments', 'class_caps', 'source_caps', 'max_classes', 'max_trial_steps',
                'stop_policy', 'boundary_policy', 'readout_policy'):
        assert declared[key] == baseline['declaration'][key]
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    for name, digest in hashes.items():
        if name in baseline['declaration']['sources']:
            assert digest == baseline['declaration']['sources'][name]
    expected_order = [(f['N'], source, order) for f in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    checked = CheckedCompiler(compiler)
    counters, truth_cache, records = Counter(), {}, []
    for i, trial in enumerate(saved['trials']):
        records.append(boundary_reference.replay_trial(builder, checked, moments, trial,
                                                       declared, truth_cache, counters))
        if (i + 1) % 10 == 0:
            print(json.dumps(dict(public_trials_replayed=i + 1, certificates=checked.checks['certificates'])), flush=True)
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
    comparisons = []
    for old, new in zip(baseline['trials'], saved['trials']):
        assert (old['N'], old['source'], old['order']) == (new['N'], new['source'], new['order'])
        comparisons.append(dict(N=new['N'], source=new['source'], order=new['order'],
            baseline_status=old['status'], signature_status=new['status'],
            baseline_classes=old['work']['class_calls'], signature_classes=new['work']['class_calls'],
            baseline_steps=old['work']['total_steps'], signature_steps=new['work']['total_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
        source_hashes=hashes, records=records, summaries=summaries,
        audit_replay_work=dict(counters), index_checks=dict(checked.checks),
        independent_integer_references=[dict(N=key[0], alpha=key[1], beta=key[2], **truth)
                                       for key, (truth, _) in sorted(truth_cache.items())],
        separately_aggregated_source_acquisition=acquisition, matched_policy_comparisons=comparisons,
        baseline_arithmetic_replays=0)


def public_branch_controls(builder, compiler, moments, algorithm, declared):
    checked = CheckedCompiler(compiler)
    counters, truth_cache, records, public_work = Counter(), {}, [], Counter()
    for N, expected_classes in ((51, 4), (15, 2), (49, 0), ((1 << 33) + 1, 0)):
        trial = json.loads(json.dumps(algorithm.factor(N, order='ascending', source='disjoint')))
        replay = boundary_reference.replay_trial(builder, checked, moments, trial,
                                                 declared, truth_cache, counters)
        assert len(trial['classes']) == expected_classes
        if N in (51, 15):
            assert trial['status'] == 'factor' and trial['divisor'] == 3 and trial['partner'] == N // 3
            assert trial['method'] == 'shared_first_moment'
            assert all(row['mode'] == 'zero_moments_empty_under_promise' for row in trial['decisions'][:-1])
        elif N == 49:
            assert trial['status'] == 'factor' and trial['divisor'] == trial['partner'] == 7
            assert trial['method'] == 'public_square_check'
        else:
            assert trial['status'] == 'resource_limit' and trial['reason'] == 'input_bits'
        public_work.update(trial['work'])
        records.append(dict(public_result=trial, independent_replay=replay))
    assert counters['contract_calls'] == counters['public_moment_calls'] == 6
    return dict(cases=records, additional_public_factor_calls=4, additional_public_work=dict(public_work),
                independent_replay_work=dict(counters), index_checks=dict(checked.checks),
                scope='Four separate audit branch controls; the six acquired boundaries/readouts are each independently replayed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/signature-hull-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/signature-hull-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/signature-hull-factor-runs.json')
    args = parser.parse_args()
    import signature_hull_xor as subject
    import signature_hull_carry_compiler as compiler
    import signature_hull_refresh as refresh_module
    import public_signature_hull_factor as algorithm
    import carry_state_source as builder
    import affine_boundary_moments as moments
    paths = [Path(module.__file__) for module in
             (subject, compiler, refresh_module, algorithm, builder, moments,
              hull_reference, affine_reference, boundary_reference)]
    before = {p.name: binding(p) for p in paths}
    result = dict(schema='signature-hull-audit-v1', auditor_binding=binding(Path(__file__)),
        source_bindings=before, signatures=signature_controls(subject), insertions=insertion_controls(subject),
        streams=streaming_controls(subject), caps=cap_controls(subject), integrated=integrated_controls(builder, compiler),
        import_changes=import_controls(), public_trials=audit_public_trials(builder, compiler, moments, args.declaration, args.runs),
        public_branches=public_branch_controls(builder, compiler, moments, algorithm, json.loads(args.declaration.read_text())),
        all_passed=True)
    assert before == {p.name: binding(p) for p in paths}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(all_passed=True, signatures=result['signatures']['summary'],
        streams=result['streams']['summary'], integrated=result['integrated']['boundaries']['summary'],
        public=result['public_trials']['summaries'], replay=result['public_trials']['audit_replay_work'],
        index=result['public_trials']['index_checks']), sort_keys=True))


if __name__ == '__main__':
    main()
