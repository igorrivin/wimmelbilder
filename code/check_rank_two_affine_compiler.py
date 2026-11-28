#!/usr/bin/env python3
"""Independent bounded audit of positive rank-two affine source pieces.

The literal references and polar-rank computation are independent of
the tested compiler.  This file is completed once its API is frozen.
"""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent


def parity_polynomial(terms):
    occurrences = Counter(terms)
    return frozenset(mask for mask, count in occurrences.items() if count % 2)


def literal_polynomial(poly, word):
    return sum(int(word & mask == mask) for mask in poly) % 2


def literal_row(row, word):
    return ((row >> 1) & word).bit_count() % 2 ^ (row & 1)


def all_quadratics(variables):
    if not 0 <= variables <= 3:
        raise ValueError('exhaustive source family is limited to three variables')
    monomials = [mask for mask in range(1 << variables) if mask.bit_count() <= 2]
    for code in range(1 << len(monomials)):
        yield frozenset(mask for index, mask in enumerate(monomials) if code >> index & 1)


def polar_rank(poly, variables):
    """Independent alternating matrix elimination; no affine compiler rows."""
    rows = [0] * variables
    for monomial in poly:
        if monomial.bit_count() == 2:
            a, b = [index for index in range(variables) if monomial >> index & 1]
            rows[a] ^= 1 << b
            rows[b] ^= 1 << a
    rank = 0
    for column in range(variables):
        pivot = next((index for index in range(rank, variables) if rows[index] >> column & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for index in range(variables):
            if index != rank and rows[index] >> column & 1:
                rows[index] ^= rows[rank]
        rank += 1
    return rank


def check_extraction(variables, poly, u, v, ell):
    """Arguments u,v,ell are affine row integers, not polynomial masks."""
    assert all(type(row) is int and 0 <= row < 1 << (variables + 1) for row in (u, v, ell))
    for word in range(1 << variables):
        assert literal_polynomial(poly, word) == (literal_row(u, word) * literal_row(v, word)
                                                  ^ literal_row(ell, word))


def check_pieces(variables, poly, pieces):
    """Each decoded piece is (positive integral weight, affine rows)."""
    assert len(pieces) <= 2
    for weight, rows in pieces:
        assert isinstance(weight, Fraction) and weight.denominator == 1 and weight > 0
        assert all(type(row) is int and 0 <= row < 1 << (variables + 1) for row in rows)
    support_sizes = [0] * len(pieces)
    support_masks = [0] * len(pieces)
    for word in range(1 << variables):
        values = []
        for index, (weight, rows) in enumerate(pieces):
            supported = all(literal_row(row, word) == 0 for row in rows)
            support_sizes[index] += supported
            if supported:
                support_masks[index] |= 1 << word
            values.append(weight if supported else Fraction(0))
        assert sum(value != 0 for value in values) <= 1
        assert sum(values, Fraction(0)) == int(literal_polynomial(poly, word) == 0)
    assert all(size > 0 for size in support_sizes)
    return dict(support_sizes=support_sizes, support_masks=sorted(support_masks))


def expected_branch_supports(variables, u, v, ell, cut):
    """Literal branch predicates, separate from producer row normalization."""
    masks = [0, 0]
    for word in range(1 << variables):
        a, b, c = (literal_row(row, word) for row in (u, v, ell))
        if cut == 'u':
            truth = (a == 0 and c == 0, a == 1 and b == c)
        elif cut == 'v':
            truth = (b == 0 and c == 0, b == 1 and a == c)
        else:
            assert cut == 'u+v'
            truth = (a == b and a == c, a != b and c == 0)
        for branch, value in enumerate(truth):
            if value:
                masks[branch] |= 1 << word
    return sorted(mask for mask in masks if mask)


def row_polynomial(row):
    return frozenset(([0] if row & 1 else []) +
                     [1 << index for index in range(row.bit_length() - 1) if row >> (index + 1) & 1])


def polynomial_row(poly):
    if any(mask.bit_count() > 1 for mask in poly):
        return None
    return sum(1 if mask == 0 else mask << 1 for mask in poly)


def polynomial_product(left, right):
    return parity_polynomial(a | b for a in left for b in right)


def reference_rref(rows, variables):
    """Full matrix row operations, independently of the shared pivot dictionary."""
    matrix = list(rows)
    rank = 0
    for column in range(variables, 0, -1):
        pivot = next((index for index in range(rank, len(matrix)) if matrix[index] >> column & 1), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for index in range(len(matrix)):
            if index != rank and matrix[index] >> column & 1:
                matrix[index] ^= matrix[rank]
        rank += 1
    if any(row == 1 for row in matrix):
        return None
    assert all(row == 0 for row in matrix[rank:])
    return tuple(matrix[:rank])


def substitute_polynomial(poly, rows):
    replacements = {row.bit_length() - 2: row_polynomial(row ^ (1 << (row.bit_length() - 1)))
                    for row in rows}
    answer = frozenset()
    for monomial in poly:
        expanded = frozenset((0,))
        for index in range(monomial.bit_length()):
            if monomial >> index & 1:
                expanded = polynomial_product(expanded, replacements.get(index, frozenset((1 << index,))))
        answer ^= expanded
    return answer


def independent_preprocess(variables, equations):
    rows, quadratics = [], []
    for equation in equations:
        poly = parity_polynomial(equation)
        row = polynomial_row(poly)
        if row is None:
            quadratics.append(poly)
        else:
            rows.append(row)
    passes = 0
    while True:
        passes += 1
        basis = reference_rref(rows, variables)
        if basis is None:
            return None
        pending, newrows = set(), []
        for poly in quadratics:
            reduced = substitute_polynomial(poly, basis)
            row = polynomial_row(reduced)
            if row is None:
                pending.add(tuple(sorted(reduced)))
            elif row:
                newrows.append(row)
        quadratics = [frozenset(poly) for poly in sorted(pending)]
        if not newrows:
            pivots = {row.bit_length() - 2 for row in basis}
            return dict(rows=basis, polynomials=[tuple(sorted(poly)) for poly in quadratics],
                        passes=passes, variables=[index for index in range(variables) if index not in pivots])
        rows = list(basis) + newrows
        assert passes <= variables + 1


def expected_normalized_pieces(variables, certificate):
    if certificate['kind'] == 'affine':
        branches = [(certificate['row'],)]
    else:
        u, v, ell = (certificate[key] for key in ('u', 'v', 'ell'))
        branches = [(u, ell), (u ^ 1, v ^ ell)]
    weights = Counter()
    for rows in branches:
        normalized = reference_rref(rows, variables)
        if normalized is not None:
            weights[normalized] += 1
    return [dict(rows=list(rows), weight=weights[rows]) for rows in sorted(weights)]


def verify_certificate(variables, poly, certificate):
    assert all(type(mask) is int and 0 <= mask < 1 << variables and mask.bit_count() <= 2 for mask in poly)
    assert certificate['polynomial'] == sorted(poly)
    cut = certificate['cut']
    assert cut in (0, 1, 2)
    if certificate['kind'] == 'affine':
        assert certificate['row'] == polynomial_row(poly)
        assert polar_rank(poly, variables) == 0
    else:
        assert certificate['kind'] == 'rank_two'
        assert polar_rank(poly, variables) == 2
        pivot = min(mask for mask in poly if mask.bit_count() == 2)
        assert certificate['pivot_pair'] == pivot
        base_u, base_v, base_ell = (certificate[key] for key in ('base_u', 'base_v', 'base_ell'))
        assert all(type(certificate[key]) is int and 0 <= certificate[key] < 1 << (variables + 1)
                   for key in ('base_u', 'base_v', 'base_ell', 'u', 'v', 'ell'))
        assert polynomial_product(row_polynomial(base_u), row_polynomial(base_v)) ^ row_polynomial(base_ell) == poly
        expected = ((base_u, base_v, base_ell), (base_v, base_u, base_ell),
                    (base_u ^ base_v, base_u, base_ell ^ base_u))[cut]
        assert tuple(certificate[key] for key in ('u', 'v', 'ell')) == expected
        u, v, ell = expected
        assert polynomial_product(row_polynomial(u), row_polynomial(v)) ^ row_polynomial(ell) == poly
    assert certificate['normalized_pieces'] == expected_normalized_pieces(variables, certificate)
    assert all(piece['weight'] > 0 and type(piece['weight']) is int for piece in certificate['normalized_pieces'])


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def file_binding(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def local_controls(subject):
    records = []
    rank_histogram = Counter()
    work = Counter()
    literal_piece_assignments = extraction_assignments = 0
    count_runs = 0
    for variables in range(4):
        for poly in all_quadratics(variables):
            rank = polar_rank(poly, variables)
            rank_histogram[str(rank)] += 1
            assert rank <= 2
            expected_count = sum(literal_polynomial(poly, word) == 0 for word in range(1 << variables))
            for cut in range(3):
                meter = subject.Meter()
                terms, certificate = subject.source_terms(sorted(poly), meter, cut=cut)
                verify_certificate(variables, poly, certificate)
                assert all(not term.poly for term in terms)
                pieces = [(term.weight, tuple(term.rows)) for term in terms]
                checked = check_pieces(variables, poly, pieces)
                literal_piece_assignments += 1 << variables
                if rank:
                    check_extraction(variables, poly, *(certificate[key] for key in ('u', 'v', 'ell')))
                    extraction_assignments += 1 << variables
                    expected_supports = expected_branch_supports(variables,
                        *(certificate[key] for key in ('base_u', 'base_v', 'base_ell')),
                        ('u', 'v', 'u+v')[cut])
                    assert checked['support_masks'] == expected_supports
                for key, value in meter.work.items():
                    if key.startswith('max_'):
                        work[key] = max(work[key], value)
                    else:
                        work[key] += value
                order_results = []
                for order in ('ascending', 'descending'):
                    result = subject.count(variables, [sorted(poly)], order=order, cut=cut)
                    assert result['status'] == 'complete' and result['count'] == expected_count
                    assert result['value_mod2'] == expected_count % 2
                    order_results.append(dict(order=order, count=result['count'], work=result['work']))
                    count_runs += 1
                records.append(dict(variables=variables, polynomial=sorted(poly), polar_rank=rank,
                                    cut=cut, certificate=certificate, literal_check=checked,
                                    expected_count=expected_count, order_results=order_results))
    assert sum(rank_histogram.values()) == 150 and len(records) == 450 and count_runs == 900
    assert rank_histogram == {'0': 30, '2': 120}
    rejected = []
    rank_four = frozenset((3, 12))
    assert polar_rank(rank_four, 4) == 4
    for cut in range(3):
        meter = subject.Meter()
        try:
            subject.decompose(sorted(rank_four), meter, cut=cut)
        except subject.UnsupportedRank:
            pass
        else:
            raise AssertionError('rank-four source accepted')
        for order in ('ascending', 'descending'):
            result = subject.count(4, [sorted(rank_four)], cut=cut, order=order)
            assert result['status'] == 'unsupported_source'
            assert 'count' not in result and 'value_mod2' not in result
            rejected.append(dict(cut=cut, order=order, result=result))
    return dict(quadratics=150, cut_source_controls=450, single_equation_order_runs=count_runs,
                rank_histogram=dict(rank_histogram), literal_piece_assignment_checks=literal_piece_assignments,
                literal_extraction_assignment_checks=extraction_assignments,
                source_work=dict(work), records=records, rank_four_controls=rejected)


def cap_controls(subject):
    cases = [
        ('variables', 1, [], dict(max_variables=0)),
        ('equations', 1, [(1,)], dict(max_equations=0)),
        ('before_input', 1, [(1,)], dict(max_steps=0)),
        ('source_list', 2, [(3,)], dict(max_terms=0)),
        ('coefficient', 1, [], dict(max_coefficient_bits=0)),
        ('join_product', 3, [(3,), (5,)], dict(max_term_products=0)),
        ('paid_work', 3, [(3,), (5,), (6,)], dict(max_steps=128)),
    ]
    records = []
    for label, variables, equations, caps in cases:
        result = subject.count(variables, equations, caps=caps)
        assert result['status'] == 'resource_limit' and 'count' not in result and 'value_mod2' not in result
        if label == 'source_list':
            assert result['work']['max_list_terms'] == 0 and result['work']['rejected_list_size'] == 1
        if label == 'paid_work':
            assert result['work']['steps'] > 128 and result['work']['input_monomials'] > 0
        records.append(dict(label=label, cap_override=caps, result=result))
    rejected = 0
    for invoke in (
            lambda: subject.decompose([7], subject.Meter()),
            lambda: subject.decompose([True], subject.Meter()),
            lambda: subject.decompose([3], subject.Meter(), cut=3),
            lambda: subject.count(2, [[3]], cut=True),
            lambda: subject.count(2, [[3]], order='unknown'),
            lambda: subject.count(1, [[2]])):
        try:
            invoke()
        except ValueError:
            rejected += 1
        else:
            raise AssertionError('malformed input accepted')
    return dict(resource_records=records, malformed_inputs_rejected=rejected)


def canonical_digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def audit_saved_runs(subject):
    old_audit_path = HERE / 'check_quadratic_phase_compiler.py'
    reference = load_module('frozen_rank_audit_integer_reference', old_audit_path)
    old_result_path = HERE / 'results/quadratic-phase-compiler-runs.json'
    old_audit_result_path = HERE / 'results/quadratic-phase-compiler-audit.json'
    declaration_path = HERE / 'results/rank-two-affine-compiler-declaration.json'
    result_path = HERE / 'results/rank-two-affine-compiler-runs.json'
    old = json.loads(old_result_path.read_text())
    old_audit = json.loads(old_audit_result_path.read_text())
    declaration = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert saved['declaration'] == declaration
    assert old_audit['auditor_sha256'] == sha256(old_audit_path.read_bytes()).hexdigest()
    assert old_audit['declared_arithmetic']['producer_result_binding'] == file_binding(old_result_path)
    assert declaration['baseline'] == dict(path=str(old_result_path.relative_to(HERE)),
                                           sha256=sha256(old_result_path.read_bytes()).hexdigest())
    for key in ('models', 'orders', 'presentation', 'plan_seed', 'stress', 'caps'):
        assert declaration[key] == old['declaration'][key]
    assert declaration['cut'] == 0 and declaration['caps'] == subject.DEFAULT_CAPS
    for name, digest in declaration['sources'].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest
    assert len(saved['runs']) == len(old['runs']) == 46
    assert len(saved['comparisons']) == 46
    builder = reference.load_builder()
    plan_cache = {}
    literal_cache = {}
    records = []
    preprocess_work = Counter()
    certificate_count = source_piece_count = 0
    audit_work = Counter()
    for previous, current, comparison in zip(old['runs'], saved['runs'], saved['comparisons']):
        for key in ('N', 'alpha', 'beta', 'order', 'pins', 'stress', 'circuit_digest',
                    'variables', 'equations', 'source_work'):
            assert current[key] == previous[key]
        assert current['cut'] == 0
        N, alpha, beta = current['N'], current['alpha'], current['beta']
        if (alpha, beta) not in plan_cache:
            plan_cache[alpha, beta] = builder.compression_plan(alpha, beta, None)
        plan = plan_cache[alpha, beta]
        circuit = builder.build_presentation(N, alpha, beta, 'direct', plan, x_pins=dict(current['pins']))
        assert circuit['status'] == 'built'
        assert circuit['circuit_digest'] == current['circuit_digest']
        assert circuit['variables'] == current['variables'] and len(circuit['equations']) == current['equations']
        assert circuit['build_work'] == current['source_work']
        reference.verify_gate_equations(circuit)
        reference_key = N, alpha, beta, tuple(map(tuple, current['pins']))
        if reference_key not in literal_cache:
            literal_cache[reference_key] = reference.literal_operands(circuit)
        literal = literal_cache[reference_key]
        prep = independent_preprocess(circuit['variables'], circuit['equations'])
        preprocess_work['original_equations'] += len(circuit['equations'])
        result = current['result']
        if prep is None:
            assert result['preprocessing'] == 'inconsistent'
            assert result['status'] == 'complete' and result['count'] == 0
        else:
            expected_prep = dict(affine_rank=len(prep['rows']), free_variables=len(prep['variables']),
                                 quadratic_equations=len(prep['polynomials']), passes=prep['passes'],
                                 remaining_variables=prep['variables'], quadratic_digest=canonical_digest(prep['polynomials']))
            assert result['preprocessing'] == expected_prep
            certificates = result.get('source_certificates', [])
            assert len(certificates) == len(prep['polynomials'])
            for polynomial, certificate in zip(prep['polynomials'], certificates):
                assert certificate['cut'] == 0
                verify_certificate(circuit['variables'], frozenset(polynomial), certificate)
                certificate_count += 1
                source_piece_count += len(certificate['normalized_pieces'])
            preprocess_work['passes'] += prep['passes']
            preprocess_work['final_affine_rows'] += len(prep['rows'])
            preprocess_work['source_quadratics'] += len(prep['polynomials'])
        replay = subject.count(circuit['variables'], circuit['equations'], order=current['order'],
                               cut=0, caps=declaration['caps'])
        assert json.loads(json.dumps(replay)) == result
        for key, value in replay['work'].items():
            if key.startswith('max_'):
                audit_work[key] = max(audit_work[key], value)
            else:
                audit_work[key] += value
        if result['status'] == 'complete':
            assert result['count'] == literal['count'] and result['value_mod2'] == literal['count'] % 2
        else:
            assert result['status'] in ('resource_limit', 'unsupported_source')
            assert 'count' not in result and 'value_mod2' not in result
        a, b = previous['result'], result
        expected_comparison = dict(N=N, order=current['order'], pins=current['pins'],
            phase_status=a['status'], affine_status=b['status'], phase_count=a.get('count'),
            affine_count=b.get('count'), phase_products=a['work']['term_products'],
            affine_products=b['work']['term_products'], phase_steps=a['work']['steps'],
            affine_steps=b['work']['steps'], phase_peak=a['work']['max_list_terms'],
            affine_peak=b['work']['max_list_terms'])
        assert comparison == expected_comparison
        records.append(dict(N=N, alpha=alpha, beta=beta, order=current['order'], pins=current['pins'],
                            stress=current['stress'], status=result['status'], reason=result.get('reason'),
                            literal_count=literal['count'], literal_pairs=literal['pairs'],
                            source_certificates=len(result.get('source_certificates', [])),
                            full_trace_and_work_reproduced=True, comparison=expected_comparison))
    assert len(saved['groups']) == len(old['groups']) == 14
    factor_readouts = 0
    for group in saved['groups']:
        assert group['plan_work'] == plan_cache[group['alpha'], group['beta']]['work']
        if group['stress']:
            assert group['readout'] == dict(status='not_attempted_unpinned_stress')
            continue
        unpinned = next(row for row in records if row['N'] == group['N'] and row['order'] == group['order']
                        and not row['pins'])
        if unpinned['literal_count'] == 0:
            assert group['readout']['status'] == 'empty'
        else:
            readout = group['readout']
            assert readout['status'] == 'factor'
            assert [readout['divisor'], readout['partner']] in unpinned['literal_pairs']
            assert readout['divisor'] * readout['partner'] == group['N']
            factor_readouts += 1
    expected_summary = dict(runs=46, completed=sum(row['status'] == 'complete' for row in records),
        resource_exits=sum(row['status'] == 'resource_limit' for row in records),
        unsupported_sources=sum(row['status'] == 'unsupported_source' for row in records),
        factor_readouts=factor_readouts, term_products=audit_work['term_products'],
        peak_terms=audit_work['max_list_terms'], steps=audit_work['steps'])
    assert saved['summary'] == expected_summary
    history = saved['execution_history']
    assert history['initial_attempt']['compiler_calls'] == history['saved_attempt']['compiler_calls'] == 46
    assert history['total_public_compiler_calls'] == 92
    assert history['initial_attempt']['identical_count_inputs_caps_and_core'] is True
    assert history['saved_attempt']['completed_record'] is True
    assert history['additional_initial_attempt_work'] == dict(steps=expected_summary['steps'],
                                                             term_products=expected_summary['term_products'])
    driver = (HERE / 'run_rank_two_affine_compiler.py').read_text()
    changed = 'pins=[list(p) for p in pins], stress=stress, cut=0,\n                               circuit_digest='
    original = 'pins=pins, stress=stress, cut=0, circuit_digest='
    assert driver.count(changed) == 1
    initial_driver = driver.replace(changed, original)
    assert sha256(initial_driver.encode()).hexdigest() == history['initial_attempt']['driver_sha256_reconstructed']
    one_attempt_build_work, one_attempt_plan_work = Counter(), Counter()
    for row in saved['runs']:
        one_attempt_build_work.update(row['source_work'])
    # The driver acquires one plan per model before its two-order loop.
    for group in saved['groups']:
        if group['order'] == 'ascending':
            one_attempt_plan_work.update(group['plan_work'])
    literal_work = Counter()
    for value in literal_cache.values():
        for key in ('operand_pairs_tested', 'deterministic_gate_evaluations', 'original_equation_evaluations'):
            literal_work[key] += value[key]
    return dict(declaration_binding=file_binding(declaration_path), result_binding=file_binding(result_path),
                phase_baseline_binding=file_binding(old_result_path),
                frozen_reference_binding=file_binding(old_audit_path),
                frozen_reference_result_binding=file_binding(old_audit_result_path),
                source_bindings={name: file_binding(HERE / name) for name in declaration['sources']},
                summary=expected_summary, independent_preprocessing_checks=dict(preprocess_work),
                independently_verified_source_certificates=certificate_count,
                independently_verified_source_pieces=source_piece_count,
                literal_reference_work=dict(literal_work), repeated_compiler_audit_work=dict(audit_work),
                producer_execution_history=history,
                reconstructed_one_public_attempt=dict(compiler_calls=46,
                    compiler_work=dict(audit_work), source_build_work=dict(one_attempt_build_work),
                    plan_acquisitions=7, plan_work=dict(one_attempt_plan_work)),
                producer_attempts_reported=2, auditor_replay_attempts=1,
                records=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/rank-two-affine-compiler-audit.json')
    args = parser.parse_args()
    source = HERE / 'rank_two_affine_compiler.py'
    before = sha256(source.read_bytes()).hexdigest()
    subject = load_module('tested_rank_two_affine_compiler', source)
    local = local_controls(subject)
    caps = cap_controls(subject)
    saved = audit_saved_runs(subject)
    assert sha256(source.read_bytes()).hexdigest() == before
    result = dict(schema='rank-two-affine-compiler-audit-v1',
                  auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  subject_source_sha256=before, local_controls=local,
                  cap_controls=caps, declared_arithmetic=saved, all_passed=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, quadratics=local['quadratics'],
        cut_source_controls=local['cut_source_controls'], local_count_runs=local['single_equation_order_runs'],
        arithmetic=saved['summary'], source_certificates=saved['independently_verified_source_certificates']),
        sort_keys=True))


if __name__ == '__main__':
    main()
