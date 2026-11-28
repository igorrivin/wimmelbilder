#!/usr/bin/env python3
"""Independent augmented-row-space and common-hull XOR audit."""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import random

import check_parallel_coset_compiler as affine_reference
import check_protected_carry_compiler as boundary_reference
import check_global_affine_refresh as refresh_reference
from quadratic_phase_compiler import Term, ResourceLimit
from affine_parity_compiler import Meter


HERE = Path(__file__).resolve().parent
binding = boundary_reference.binding


def linear_rref(rows):
    """Independent dense column elimination, treating bit zero as a variable."""
    matrix = sorted(set(rows))
    rank = 0
    for column in range(max(matrix, default=0).bit_length() - 1, -1, -1):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i] >> column & 1), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for i in range(len(matrix)):
            if i != rank and matrix[i] >> column & 1:
                matrix[i] ^= matrix[rank]
        rank += 1
    assert all(row == 0 for row in matrix[rank:])
    return tuple(matrix[:rank])


def span(rows):
    answer = {0}
    for row in rows:
        answer |= {old ^ row for old in tuple(answer)}
    return frozenset(answer)


def independent_intersection(left, right):
    """Transpose the dependency problem and solve its coefficient kernel."""
    all_rows = tuple(left) + tuple(right)
    dimension = max(all_rows, default=0).bit_length()
    equations = [sum(((row >> bit) & 1) << i for i, row in enumerate(all_rows))
                 for bit in range(dimension)]
    solved = linear_rref(equations)
    pivots = {row.bit_length() - 1 for row in solved}
    contributions = []
    for free in range(len(all_rows)):
        if free in pivots:
            continue
        coefficient = 1 << free
        for row in solved:
            if row >> free & 1:
                coefficient ^= 1 << (row.bit_length() - 1)
        assert all((equation & coefficient).bit_count() % 2 == 0 for equation in equations)
        contribution = 0
        for i, row in enumerate(left):
            if coefficient >> i & 1:
                contribution ^= row
        contributions.append(contribution)
    return linear_rref(contributions)


def linear_spaces(dimension):
    bases = {()}
    for vector in range(1, 1 << dimension):
        bases |= {linear_rref(rows + (vector,)) for rows in tuple(bases)}
    return [dict(rows=rows, span=span(rows)) for rows in sorted(bases)]


def indicator(rows, variables):
    return sum(int(all(affine_reference.row_value(row, word) == 0 for row in rows)) << word
               for word in range(1 << variables))


def unit_term(rows):
    return Term(Fraction(1), tuple(rows), ())


def xor_list_truth(terms, variables):
    result = 0
    for term in terms:
        if term is not None:
            assert term.weight == 1 and not term.poly
            result ^= indicator(term.rows, variables)
    return result


def eligible_reference(left, right):
    common = span(left) & span(right)
    common_rank = len(common).bit_length() - 1
    assert len(common) == 1 << common_rank
    return max(len(left) - common_rank, len(right) - common_rank) <= 1


def linear_controls(subject):
    totals = Counter()
    for dimension in range(5):
        family = linear_spaces(dimension)
        for item in family:
            # Duplicate vectors, arbitrary order, and zero do not alter a span.
            rows = list(reversed(sorted(item['span']))) + list(item['rows']) + [0]
            result = subject.linear_rref(rows, Meter())
            assert result == item['rows']
            totals['linear_rref_calls'] += 1
        for left, right in product(family, repeat=2):
            expected = linear_rref(left['span'] & right['span'])
            assert independent_intersection(left['rows'], right['rows']) == expected
            meter = Meter()
            result = subject.intersection(left['rows'], right['rows'], meter)
            assert result == expected
            assert span(result) == left['span'] & right['span']
            totals['intersection_calls'] += 1
            totals['constant_vector_intersections'] += int(1 in span(result))
            union_rank = len(linear_rref(left['rows'] + right['rows']))
            for bound in range(dimension + 2):
                bounded = subject.intersection(left['rows'], right['rows'], subject.Meter(), max_union_rank=bound)
                assert bounded == (None if union_rank > bound else expected)
                totals['bounded_intersection_calls'] += 1
                totals['bounded_rank_rejections'] += int(bounded is None)
    rng = random.Random(2828427)
    for _ in range(256):
        dimension = rng.randrange(1, 13)
        left = linear_rref(rng.randrange(1 << dimension) for _ in range(rng.randrange(dimension + 2)))
        right = linear_rref(rng.randrange(1 << dimension) for _ in range(rng.randrange(dimension + 2)))
        expected = span(left) & span(right)
        assert independent_intersection(left, right) == linear_rref(expected)
        result = subject.intersection(left, right, Meter())
        assert result == linear_rref(expected) and span(result) == expected
        totals['random_intersection_calls'] += 1
    return dict(totals)


def check_certificate(left, right, eligible, parent, certificate, variables):
    common = (linear_rref(span(left.rows) & span(right.rows)) if max(len(left.rows), len(right.rows)) <= 4
              else independent_intersection(left.rows, right.rows))
    lc, rc = len(left.rows) - len(common), len(right.rows) - len(common)
    assert eligible == (max(lc, rc) <= 1)
    if certificate['kind'] == 'rank_rejection':
        assert not eligible and parent is None and abs(len(left.rows) - len(right.rows)) > 1
        assert certificate['left_rank'] == len(left.rows) and certificate['right_rank'] == len(right.rows)
        return
    if certificate['kind'] == 'union_rank_rejection':
        bound = min(len(left.rows), len(right.rows)) + 1
        assert not eligible and parent is None
        assert certificate['left_rank'] == len(left.rows) and certificate['right_rank'] == len(right.rows)
        assert certificate['union_rank_bound'] == bound
        assert len(linear_rref(left.rows + right.rows)) > bound
        return
    assert tuple(certificate['common_rows']) == common
    assert certificate['left_codimension'] == lc and certificate['right_codimension'] == rc
    if not eligible:
        assert parent is None and certificate['kind'] == 'codimension_rejection'
        return
    assert tuple(certificate['left_rows']) == left.rows and tuple(certificate['right_rows']) == right.rows
    u, v = certificate['left_extra'], certificate['right_extra']
    assert bool(u) == bool(lc) and bool(v) == bool(rc)
    assert linear_rref(common + (u,)) == linear_rref(left.rows)
    assert linear_rref(common + (v,)) == linear_rref(right.rows)
    pivot_mask = sum(1 << (row.bit_length() - 1) for row in common)
    assert not u & pivot_mask and not v & pivot_mask
    expected_rows = boundary_reference.carry_reference.reference_rref(common + (u ^ v ^ 1,), variables)
    if variables <= 8:
        expected = indicator(left.rows, variables) ^ indicator(right.rows, variables)
        assert indicator(common + (u ^ v ^ 1,), variables) == expected
    if parent is None:
        assert expected_rows is None and left.rows == right.rows and certificate['kind'] == 'identical'
        assert certificate['parent_rows'] is None
    else:
        assert parent.weight == 1 and not parent.poly
        assert affine_reference.reference_rows(parent.rows, variables) == parent.rows
        assert parent.rows == expected_rows
        assert tuple(certificate['parent_rows']) == parent.rows
        if not lc or not rc:
            assert certificate['kind'] == 'nested_half'
        elif tuple(r >> 1 for r in left.rows) == tuple(r >> 1 for r in right.rows):
            assert certificate['kind'] == 'parallel'
        else:
            assert certificate['kind'] == 'intersecting'


def pair_controls(subject):
    totals, kinds = Counter(), Counter()
    for variables in range(5):
        family = affine_reference.affine_supports(variables)
        affine_truths = {0} | {indicator(item['rows'], variables) for item in family}
        for left_item, right_item in product(family, repeat=2):
            left, right = unit_term(left_item['rows']), unit_term(right_item['rows'])
            meter = subject.Meter()
            eligible, parent, certificate = subject.merge_pair(left, right, meter)
            check_certificate(left, right, eligible, parent, certificate, variables)
            truth = indicator(left.rows, variables) ^ indicator(right.rows, variables)
            # This checks completeness of the two-term criterion, independently
            # of its row-space codimension calculation, at these dimensions.
            assert eligible == (truth in affine_truths)
            totals['ordered_pairs'] += 1
            totals['literal_point_comparisons'] += 1 << variables
            totals['pair_work_steps'] += meter.work['steps']
            kinds[certificate['kind']] += 1
    assert totals['ordered_pairs'] == 96981 and totals['literal_point_comparisons'] == 1529295
    return dict(summary=dict(totals), certificate_kinds=dict(kinds))


def check_stream(subject, terms, variables, caps=None):
    meter = subject.Meter(caps)
    result = subject.coalesce(iter(terms), meter)
    assert xor_list_truth(result, variables) == xor_list_truth(terms, variables)
    assert tuple(t.rows for t in result) == tuple(sorted(t.rows for t in result))
    for i, left in enumerate(result):
        assert affine_reference.reference_rows(left.rows, variables) == left.rows
        for right in result[i + 1:]:
            assert not eligible_reference(left.rows, right.rows)
    for certificate in meter.hull_trace:
        left, right = unit_term(certificate['left_rows']), unit_term(certificate['right_rows'])
        parent = unit_term(certificate['parent_rows']) if certificate['parent_rows'] is not None else None
        check_certificate(left, right, True, parent, certificate, variables)
        assert certificate['kind'] in ('nested_half', 'intersecting')
    inputs = sum(term is not None for term in terms)
    merges = meter.work.get('parallel_coset_merges', 0) + meter.work.get('hull_nonparallel_merges', 0)
    cancels = meter.work.get('identical_coset_cancellations', 0)
    assert meter.work.get('hull_input_terms', 0) == inputs
    assert inputs == len(result) + merges + 2 * cancels
    assert len(meter.hull_trace) == meter.work.get('hull_nonparallel_merges', 0)
    return result, meter


def streaming_controls(subject):
    rng, totals = random.Random(3162277), Counter()
    for variables in range(5):
        family = affine_reference.affine_supports(variables)
        for _ in range(256):
            terms = [unit_term(rng.choice(family)['rows']) for _ in range(rng.randrange(0, 17))]
            if rng.randrange(2):
                terms.insert(rng.randrange(len(terms) + 1), None)
            result, meter = check_stream(subject, terms, variables)
            totals.update(dict(streams=1, input_terms=sum(t is not None for t in terms),
                               output_terms=len(result), literal_points=1 << variables,
                               nonparallel_merges=meter.work.get('hull_nonparallel_merges', 0),
                               parallel_merges=meter.work.get('parallel_coset_merges', 0),
                               cancellations=meter.work.get('identical_coset_cancellations', 0)))
    points = {next(iter(item['support'])): item['rows'] for item in affine_reference.affine_supports(3)
              if len(item['support']) == 1}
    nonconfluent = []
    for order in ((0, 1, 2, 3, 4, 5), (0, 4, 1, 3, 2, 5)):
        result, meter = check_stream(subject, [unit_term(points[i]) for i in order], 3)
        nonconfluent.append(dict(input_points=list(order), output_rows=[list(t.rows) for t in result],
                                retained_terms=len(result), work=meter.work))
    assert [record['retained_terms'] for record in nonconfluent] == [2, 3]
    # Equal-direction, nested, and intersecting merges all work with a retained
    # list cap of one: the cap is tested after exact reductions.
    named = {}
    for name, rows in (
        ('duplicate', [(2,), (2,)]), ('parallel', [(2,), (3,)]),
        ('nested_half', [(), (2,)]), ('intersecting', [(2,), (4,)])):
        result, meter = check_stream(subject, [unit_term(r) for r in rows], 2, dict(max_terms=1))
        named[name] = dict(output_rows=[list(t.rows) for t in result], work=meter.work)
    assert named['duplicate']['output_rows'] == []
    assert named['parallel']['output_rows'] == [[]]
    assert named['nested_half']['output_rows'] == [[3]]
    assert named['intersecting']['output_rows'] == [[7]]
    return dict(summary=dict(totals), nonconfluence=nonconfluent, one_term_cap_controls=named)


def cap_controls(subject):
    left, right = unit_term((2,)), unit_term((4,))
    full = subject.Meter()
    subject.merge_pair(left, right, full)
    steps = full.work['steps']
    for limit in range(steps):
        try:
            subject.merge_pair(left, right, subject.Meter(dict(max_steps=limit)))
        except ResourceLimit as error:
            assert str(error) == 'steps'
        else:
            raise AssertionError('unfinished pair merge returned an answer')
    full_stream = subject.Meter()
    subject.coalesce([left, right], full_stream)
    stream_steps = full_stream.work['steps']
    for limit in range(stream_steps):
        try:
            subject.coalesce([left, right], subject.Meter(dict(max_steps=limit)))
        except ResourceLimit as error:
            assert str(error) == 'steps'
        else:
            raise AssertionError('unfinished stream returned an answer')
    for terms, caps, reason in (([unit_term(()), unit_term((8, 4, 2))], dict(max_terms=1), 'list_terms'),
                               ([left], dict(max_terms=0), 'list_terms'),
                               ([left], dict(max_coefficient_bits=0), 'coefficient_bits')):
        try:
            subject.coalesce(terms, subject.Meter(caps))
        except ResourceLimit as error:
            assert str(error) == reason
        else:
            raise AssertionError('stream resource cap was ignored')
    for bad in (Term(Fraction(2), (2,), ()), Term(Fraction(1), (2,), (1,))):
        for operation in (lambda: subject.merge_pair(bad, right, subject.Meter()),
                          lambda: subject.coalesce([bad], subject.Meter())):
            try:
                operation()
            except ValueError:
                pass
            else:
                raise AssertionError('non-unit or phase-bearing term accepted')
    for bad in (-1, True, 1.0):
        for operation in (lambda: subject.linear_rref([bad], subject.Meter()),
                          lambda: subject.intersection([bad], (), subject.Meter())):
            try:
                operation()
            except ValueError:
                pass
            else:
                raise AssertionError('invalid linear row accepted')
        try:
            subject.intersection((), (), subject.Meter(), max_union_rank=bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid union-rank bound accepted')
    return dict(pair_step_cap_calls=steps, stream_step_cap_calls=stream_steps,
                other_cap_calls=3, malformed_term_calls=4, malformed_linear_calls=6, malformed_bound_calls=3)


def inspect_hull_trace(result, variables):
    certificates = result['hull_trace']
    totals = Counter(certificates=len(certificates))
    for certificate in certificates:
        left, right = unit_term(certificate['left_rows']), unit_term(certificate['right_rows'])
        parent = unit_term(certificate['parent_rows']) if certificate['parent_rows'] is not None else None
        for rows in (left.rows, right.rows, tuple(certificate['common_rows'])):
            assert all(0 <= row < 1 << (variables + 1) for row in rows)
        check_certificate(left, right, True, parent, certificate, variables)
        assert certificate['kind'] in ('nested_half', 'intersecting')
        totals[certificate['kind']] += 1
    merges = result['work'].get('hull_nonparallel_merges', 0)
    if result['status'] == 'complete':
        assert len(certificates) == merges
        boundary = result['boundary']
        for i, left in enumerate(boundary['terms']):
            for right in boundary['terms'][i + 1:]:
                common = independent_intersection(left['rows'], right['rows'])
                assert max(len(left['rows']) - len(common), len(right['rows']) - len(common)) > 1
                totals['final_pair_checks'] += 1
    else:
        # The trace is appended before the final index-removal/merge ticks;
        # a cap can interrupt the current committed-value bookkeeping.
        assert len(certificates) - merges in (0, 1)
        assert 'boundary' not in result
    return dict(totals)


def integrated_controls(builder, compiler, refresh_module):
    controls, completed = boundary_reference.system_controls(builder, compiler)
    hull = Counter()
    for built, result, _ in completed:
        hull.update(inspect_hull_trace(result, built['variables']))
    caps = boundary_reference.compiler_cap_controls(compiler)
    local_refresh = refresh_reference.local_refresh_controls(refresh_module.refresh)
    return dict(boundaries=controls, hull_certificate_checks=dict(hull), compiler_caps=caps,
                local_refresh=local_refresh), completed


class CertificateCheckedCompiler:
    def __init__(self, subject):
        self.subject = subject
        self.checks = Counter()

    def contract(self, variables, records, **kwargs):
        result = self.subject.contract(variables, records, **kwargs)
        self.checks.update(inspect_hull_trace(result, variables))
        return result


def check_import_changes():
    controls = [
        ('public_protected_carry_factor.py', 'public_common_hull_factor.py',
         'common_hull_carry_compiler', 'protected_carry_compiler'),
        ('global_affine_refresh.py', 'common_hull_refresh.py',
         'common_hull_xor', 'affine_parity_compiler')]
    results = []
    for old_name, new_name, before, after in controls:
        old, new = [ast.parse((HERE / name).read_text()) for name in (old_name, new_name)]
        for tree in (old, new):
            if tree.body and isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant):
                tree.body = tree.body[1:]
        changes = 0
        for node in ast.walk(new):
            if isinstance(node, ast.Import):
                for name in node.names:
                    if name.name == before:
                        name.name = after
                        changes += 1
            elif isinstance(node, ast.ImportFrom) and node.module == before:
                node.module = after
                changes += 1
        assert changes == 1 and ast.dump(old) == ast.dump(new)
        results.append(dict(old=binding(HERE / old_name), new=binding(HERE / new_name),
                            sole_executable_change=f'{after} -> {before}'))
    return results


def audit_public_trials(builder, compiler, moments, declaration_path, result_path):
    declared, saved = json.loads(declaration_path.read_text()), json.loads(result_path.read_text())
    assert declared['schema'] == 'common-hull-factor-declaration-v1'
    assert saved['schema'] == 'common-hull-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    assert declared['trials'] == len(saved['trials']) == declared['matched_policy_trials'] == 40
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline_audit_path = HERE / 'results/protected-carry-compiler-audit.json'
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
    checked_compiler = CertificateCheckedCompiler(compiler)
    counters, truth_cache, records = Counter(), {}, []
    for i, trial in enumerate(saved['trials']):
        records.append(boundary_reference.replay_trial(builder, checked_compiler, moments, trial,
                                                       declared, truth_cache, counters))
        if (i + 1) % 10 == 0:
            print(json.dumps(dict(public_trials_replayed=i + 1, hull_certificates=checked_compiler.checks['certificates'])), flush=True)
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
            baseline_status=old['status'], common_hull_status=new['status'],
            baseline_classes=old['work']['class_calls'], common_hull_classes=new['work']['class_calls'],
            baseline_steps=old['work']['total_steps'], common_hull_steps=new['work']['total_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
        source_hashes=hashes, records=records, summaries=summaries,
        audit_replay_work=dict(counters), hull_certificate_checks=dict(checked_compiler.checks),
        independent_integer_references=[dict(N=key[0], alpha=key[1], beta=key[2], **truth)
                                       for key, (truth, _) in sorted(truth_cache.items())],
        separately_aggregated_source_acquisition=acquisition, matched_policy_comparisons=comparisons,
        baseline_arithmetic_replays=0)


def public_branch_controls(builder, compiler, moments, algorithm, declared):
    cases = [(51, 4), (15, 2), (49, 0), ((1 << 33) + 1, 0)]
    checked_compiler = CertificateCheckedCompiler(compiler)
    counters, truth_cache, records, public_work, build_work = Counter(), {}, [], Counter(), Counter()
    for N, expected_classes in cases:
        trial = json.loads(json.dumps(algorithm.factor(N, order='ascending', source='disjoint')))
        replay = boundary_reference.replay_trial(builder, checked_compiler, moments, trial,
                                                 declared, truth_cache, counters)
        assert len(trial['classes']) == expected_classes
        if N in (51, 15):
            assert trial['status'] == 'factor' and trial['divisor'] == 3
            assert trial['partner'] == N // 3 and trial['method'] == 'shared_first_moment'
            assert all(row['mode'] == 'zero_moments_empty_under_promise' for row in trial['decisions'][:-1])
        elif N == 49:
            assert trial['status'] == 'factor' and trial['divisor'] == trial['partner'] == 7
            assert trial['method'] == 'public_square_check'
        else:
            assert trial['status'] == 'resource_limit' and trial['reason'] == 'input_bits'
        public_work.update(trial['work'])
        for acquired in trial['classes']:
            build_work.update(acquired.get('build_work', {}))
        records.append(dict(public_result=trial, independent_replay=replay))
    assert counters['contract_calls'] == counters['public_moment_calls'] == 6
    return dict(cases=records, additional_public_factor_calls=4, additional_public_work=dict(public_work),
                additional_public_source_work=dict(build_work), independent_replay_work=dict(counters),
                hull_certificate_checks=dict(checked_compiler.checks),
                scope='Four audit branch controls with six class acquisitions, additional to the fixed experiment; '
                      'each acquired class is independently replayed once.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/common-hull-compiler-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/common-hull-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/common-hull-factor-runs.json')
    args = parser.parse_args()
    import common_hull_xor as subject
    import common_hull_refresh as refresh_module
    import common_hull_carry_compiler as compiler
    import carry_state_source as builder
    import affine_boundary_moments as moments
    import public_common_hull_factor as algorithm
    paths = [Path(module.__file__) for module in
             (subject, refresh_module, compiler, builder, moments, algorithm,
              affine_reference, boundary_reference, refresh_reference)]
    before = {p.name: binding(p) for p in paths}
    linear = linear_controls(subject)
    pairs = pair_controls(subject)
    streams = streaming_controls(subject)
    caps = cap_controls(subject)
    integrated, _ = integrated_controls(builder, compiler, refresh_module)
    public = audit_public_trials(builder, compiler, moments, args.declaration, args.runs)
    declared = json.loads(args.declaration.read_text())
    branch = public_branch_controls(builder, compiler, moments, algorithm, declared)
    result = dict(schema='common-hull-compiler-audit-v1', auditor_binding=binding(Path(__file__)),
                  source_bindings=before, linear_controls=linear, pair_controls=pairs,
                  streaming_controls=streams, core_caps=caps, integrated_controls=integrated,
                  import_change_checks=check_import_changes(), public_trials=public,
                  public_branch_controls=branch, all_passed=True)
    assert before == {p.name: binding(p) for p in paths}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(all_passed=True, pair_checks=pairs['summary'],
                         integrated=integrated['boundaries']['summary'], public=public['summaries'],
                         replay=public['audit_replay_work'], public_hull=public['hull_certificate_checks']), sort_keys=True))


if __name__ == '__main__':
    main()
