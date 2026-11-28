#!/usr/bin/env python3
"""Independent recurrence, witness and adaptive-count audit for carry states."""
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
WITNESS_KEYS = ('L', 'u0', 'v0', 'ell0', 'u1', 'v1', 'ell1')
PREPROCESS_CACHE = {}


def padd(*polys):
    counter = Counter(m for poly in polys for m in poly)
    return frozenset(m for m, count in counter.items() if count % 2)


def pmul(left, right):
    return padd([a | b for a in left for b in right])


def form(row):
    return frozenset(([0] if row & 1 else []) +
                     [1 << i for i in range(max(0, row.bit_length() - 1)) if row >> (i + 1) & 1])


def witness_polynomial(witness):
    assert set(witness) == set(WITNESS_KEYS)
    L, u0, v0, ell0, u1, v1, ell1 = (form(witness[key]) for key in WITNESS_KEYS)
    q0, q1 = padd(pmul(u0, v0), ell0), padd(pmul(u1, v1), ell1)
    return padd(pmul(padd((0,), L), q0), pmul(L, q1))


def coordinate(i):
    return frozenset((1 << i,))


def constant(value):
    return frozenset((0,)) if value else frozenset()


def expected_rows(N, alpha, beta, pins):
    """Expand the recurrence consistency rows, independently of its witnesses."""
    def state(j, i):
        if j == 0:
            return constant(0)
        if j == beta:
            return constant(N >> (beta + i) & 1)
        return coordinate(alpha * j + i)
    rows = []
    for j in range(beta):
        L = padd(constant(N >> j & 1), state(j, 0))
        for i in range(alpha):
            A = state(j, i)
            S = constant(N >> j & 1) if i == 0 else state(j + 1, i - 1)
            if i + 1 < alpha:
                C = padd(coordinate(i + 1), pmul(coordinate(i), padd((0,), A, S)))
                t = padd(state(j + 1, i), state(j, i + 1), pmul(A, padd((0,), S)))
            else:
                C = pmul(coordinate(i), padd((0,), A, S))
                t = padd(state(j + 1, alpha - 1), pmul(A, padd((0,), S)))
            rows.append(dict(kind='carry', row=j, column=i, polynomial=padd(pmul(C, L), t)))
    rows += [dict(kind='odd_a', polynomial=padd(coordinate(0), (0,))),
             dict(kind='leading_a', polynomial=padd(coordinate(alpha - 1), (0,))),
             dict(kind='leading_b', polynomial=padd(constant(N >> (beta - 1) & 1),
                                                    state(beta - 1, 0), (0,)))]
    rows += [dict(kind=f'pin_a_{i}', polynomial=padd(coordinate(i), constant(value)))
             for i, value in sorted(pins.items())]
    return rows


def check_built_source(built):
    assert built['status'] == 'built'
    N, alpha, beta = (built[key] for key in ('N', 'alpha', 'beta'))
    pins = dict(built['pins'])
    assert built['variables'] == alpha * beta
    assert len(built['rows']) == built['equations'] == alpha * beta + 3 + len(pins)
    expected = expected_rows(N, alpha, beta, pins)
    witnesses = 0
    for actual, wanted in zip(built['rows'], expected):
        assert actual['kind'] == wanted['kind']
        poly = tuple(actual['polynomial'])
        assert poly == tuple(sorted(wanted['polynomial']))
        assert all(mask.bit_count() <= 3 and mask.bit_length() <= alpha * beta for mask in poly)
        if actual['kind'] == 'carry':
            assert actual['row'] == wanted['row'] and actual['column'] == wanted['column']
            assert witness_polynomial(actual['witness']) == frozenset(poly)
            assert all(type(row) is int and 0 <= row < 1 << (alpha * beta + 1)
                       for row in actual['witness'].values())
            witnesses += 1
        else:
            assert actual['witness'] is None
    return witnesses


def decode_state_word(N, alpha, beta, word):
    mask = (1 << alpha) - 1
    a = word & mask
    states = [0] + [(word >> (alpha * j)) & mask for j in range(1, beta)] + [N >> beta]
    bits = [(N >> j & 1) ^ (states[j] & 1) for j in range(beta)]
    b = sum(bit << j for j, bit in enumerate(bits))
    return a, b, states, bits


def literal_source_bijection(built):
    N, alpha, beta = (built[key] for key in ('N', 'alpha', 'beta'))
    pins = dict(built['pins'])
    accepted = {}
    for word in range(1 << built['variables']):
        a, b, states, bits = decode_state_word(N, alpha, beta, word)
        integer_truth = (a % 2 == 1 and a.bit_length() == alpha and b.bit_length() == beta
            and all((a >> i & 1) == value for i, value in pins.items())
            and all(2 * states[j + 1] + (N >> j & 1) == states[j] + bits[j] * a
                    for j in range(beta)))
        polynomial_truth = all(reference.polynomial_value(row['polynomial'], word) == 0
                               for row in built['rows'])
        assert polynomial_truth == integer_truth
        if integer_truth:
            assert a * b == N and b % 2 and 1 < a < N and 1 < b < N
            assert (a, b) not in accepted
            accepted[a, b] = word
    direct = []
    for a in range((1 << (alpha - 1)) + 1, 1 << alpha, 2):
        b, remainder = divmod(N, a)
        if remainder == 0 and b.bit_length() == beta and b % 2:
            if all((a >> i & 1) == value for i, value in pins.items()):
                direct.append((a, b))
                states = [(a * (b % (1 << j))) // (1 << j) for j in range(1, beta)]
                assert all(0 <= c < a for c in states)
                expected_word = a + sum(c << (alpha * j) for j, c in enumerate(states, 1))
                assert accepted[a, b] == expected_word
    assert set(accepted) == set(direct)
    return dict(count=len(direct), pairs=[list(pair) for pair in direct],
                literal_assignments=1 << built['variables'])


def small_sources(builder):
    records, totals = [], Counter()
    for alpha, beta in ((2, 2), (2, 3), (3, 2), (3, 3)):
        for N in range((1 << (alpha + beta - 2)) + 1, 1 << (alpha + beta), 2):
            pin_family = [{}] if alpha == 2 else [{}, {1: 0}, {1: 1}]
            for pins in pin_family:
                built = builder.build(N, alpha, beta, x_pins=pins)
                witnesses = check_built_source(built)
                checked = literal_source_bijection(built)
                totals.update(dict(sources=1, witness_coefficients=witnesses,
                                   literal_assignments=checked['literal_assignments']))
                records.append((built, checked))
    assert totals['sources'] == 126 and totals['literal_assignments'] == 40032
    return records, dict(totals)


def reference_rref(rows, variables):
    matrix = sorted(set(rows))
    rank = 0
    for column in range(variables, 0, -1):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i] >> column & 1), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for i in range(len(matrix)):
            if i != rank and matrix[i] >> column & 1:
                matrix[i] ^= matrix[rank]
        rank += 1
    if 1 in matrix[rank:]:
        return None
    assert all(row == 0 for row in matrix[rank:])
    return tuple(matrix[:rank])


def affine_row(poly):
    if any(mask.bit_count() > 1 for mask in poly):
        return None
    return sum(1 if mask == 0 else mask << 1 for mask in poly)


def substitute(poly, rows):
    replacements = {row.bit_length() - 2: form(row ^ (1 << (row.bit_length() - 1))) for row in rows}
    answer = frozenset()
    for monomial in poly:
        value = frozenset((0,))
        for variable in range(monomial.bit_length()):
            if monomial >> variable & 1:
                value = pmul(value, replacements.get(variable, coordinate(variable)))
        answer = padd(answer, value)
    return answer


def independent_preprocess(variables, records):
    affine, nonlinear = [], []
    for record in records:
        poly = frozenset(record['polynomial'])
        row = affine_row(poly)
        (nonlinear if row is None else affine).append(poly if row is None else row)
    passes = 0
    while True:
        passes += 1
        rows = reference_rref(affine, variables)
        if rows is None:
            return None
        rest, discovered = set(), []
        for poly in nonlinear:
            reduced = substitute(poly, rows)
            row = affine_row(reduced)
            if row is None:
                rest.add(reduced)
            elif row:
                discovered.append(row)
        if not discovered:
            pivots = {row.bit_length() - 2 for row in rows}
            return dict(rows=rows, polynomials=sorted(tuple(sorted(poly)) for poly in rest),
                        variables=[i for i in range(variables) if i not in pivots], passes=passes)
        affine = list(rows) + discovered
        nonlinear = list(rest)
        assert passes <= variables + 1


def binding(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def check_piece_certificate(variables, certificate):
    """Check the whole affine-form image, whose dimension is at most seven."""
    witness = certificate['witness']
    basis = reference_rref([row & ~1 for row in witness.values()], variables)
    assert basis is not None and len(basis) <= 7

    def representation(row):
        remaining, coordinates = row & ~1, 0
        for index, pivot_row in enumerate(basis):
            pivot = pivot_row.bit_length() - 1
            if remaining >> pivot & 1:
                remaining ^= pivot_row
                coordinates ^= 1 << index
        assert remaining == 0, 'piece introduced a direction outside the witness span'
        return row & 1, coordinates

    forms = {key: representation(witness[key]) for key in WITNESS_KEYS}
    pieces = []
    for piece in certificate['normalized_pieces']:
        assert piece['weight'] == 1
        rows = tuple(piece['rows'])
        assert reference_rref(rows, variables) == rows
        pieces.append([representation(row) for row in rows])
    for label in range(1 << len(basis)):
        def evaluate(pair):
            return pair[0] ^ ((pair[1] & label).bit_count() % 2)
        values = {key: evaluate(pair) for key, pair in forms.items()}
        q0 = values['u0'] * values['v0'] ^ values['ell0']
        q1 = values['u1'] * values['v1'] ^ values['ell1']
        expected = 1 ^ (q1 if values['L'] else q0)
        actual = sum(all(evaluate(pair) == 0 for pair in piece) for piece in pieces)
        assert actual % 2 == expected
        if certificate['source'] == 'disjoint':
            assert actual == expected
    return 1 << len(basis)


def check_preprocessing(built, result):
    reported = result.get('preprocessing')
    if reported is None:
        assert result['status'] == 'resource_limit'
        return dict(certificates=0, image_assignments=0)
    cache_key = built['variables'], tuple(tuple(row['polynomial']) for row in built['rows'])
    if cache_key not in PREPROCESS_CACHE:
        PREPROCESS_CACHE[cache_key] = independent_preprocess(built['variables'], built['rows'])
    prep = PREPROCESS_CACHE[cache_key]
    if prep is None:
        assert reported == 'inconsistent' and result['status'] == 'complete' and result['value_mod2'] == 0
        return dict(certificates=0, image_assignments=0)
    assert isinstance(reported, dict)
    digest = sha256(json.dumps(prep['polynomials'], sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    expected = dict(affine_rank=len(prep['rows']), rows=list(prep['rows']),
        free_variables=len(prep['variables']), nonlinear_equations=len(prep['polynomials']),
        passes=prep['passes'], remaining_variables=prep['variables'], polynomial_digest=digest)
    assert reported == expected
    chosen = {}
    for index, record in enumerate(built['rows']):
        reduced = tuple(sorted(substitute(record['polynomial'], prep['rows'])))
        if reduced and reduced not in chosen:
            assert affine_row(reduced) is None and record['witness'] is not None
            chosen[reduced] = dict(source_index=index, witness={
                key: affine_row(substitute(form(value), prep['rows']))
                for key, value in record['witness'].items()})
    assert set(chosen) == set(prep['polynomials'])
    image_checks = 0
    certificates = result.get('source_certificates', [])
    assert len(certificates) <= len(prep['polynomials'])
    for certificate, poly in zip(certificates, prep['polynomials']):
        assert certificate['polynomial'] == list(poly)
        assert certificate['source_index'] == chosen[poly]['source_index']
        assert certificate['witness'] == chosen[poly]['witness']
        assert witness_polynomial(certificate['witness']) == frozenset(poly)
        assert certificate['source'] == result['source']
        image_checks += check_piece_certificate(built['variables'], certificate)
    order = result['order']
    expected_order = sorted(prep['variables'], reverse=order == 'descending')
    if order == 'states_forward':
        expected_order = sorted(prep['variables'], key=lambda i: (i < result['factor_width'], i))
    assert [row['variable'] for row in result['trace']] == expected_order[:len(result['trace'])]
    return dict(certificates=len(certificates), image_assignments=image_checks)


def small_count_controls(builder, subject):
    sources, totals = small_sources(builder)
    totals = Counter(totals)
    for built, literal in sources:
        for source in ('disjoint', 'overlap'):
            for order in ('ascending', 'descending', 'states_forward'):
                result = subject.count(built['variables'], built['rows'], order=order, source=source,
                                       factor_width=built['alpha'])
                assert result['status'] == 'complete'
                assert result['value_mod2'] == literal['count'] % 2 and 'count' not in result
                checked = check_preprocessing(built, result)
                totals.update(dict(count_calls=1, transported_certificates=checked['certificates'],
                                   witness_image_assignments=checked['image_assignments']))
    return dict(totals)


def generic_witness_controls(subject):
    cases = []
    for bits in range(128):
        cases.append((0, {key: (bits >> i) & 1 for i, key in enumerate(WITNESS_KEYS)}))
    cases.append((7, {key: 1 << (i + 1) for i, key in enumerate(WITNESS_KEYS)}))
    rng = random.Random(1618033)
    for _ in range(256):
        variables = rng.randrange(1, 7)
        cases.append((variables, {key: rng.randrange(1 << (variables + 1)) for key in WITNESS_KEYS}))
    totals = Counter(witnesses=len(cases))
    for variables, witness in cases:
        poly = tuple(sorted(witness_polynomial(witness)))
        for source in ('disjoint', 'overlap'):
            meter = subject.Meter()
            subject.verify_witness(poly, witness, meter)
            terms, certificate = subject.source_terms(poly, witness, meter, source=source)
            assert certificate['normalized_pieces'] == [dict(rows=list(term.rows), weight=1) for term in terms]
            totals['image_assignments'] += check_piece_certificate(variables, certificate)
            for word in range(1 << variables):
                actual = sum(all(reference.row_value(row, word) == 0 for row in term.rows) for term in terms)
                expected = 1 ^ reference.polynomial_value(poly, word)
                assert actual % 2 == expected
                if source == 'disjoint':
                    assert actual == expected
                totals['literal_assignments'] += 1
            totals['source_calls'] += 1
    return dict(totals)


def transport_controls(subject):
    controls = []
    independent = {key: 1 << (i + 1) for i, key in enumerate(WITNESS_KEYS)}
    for bit in (0, 1):
        controls.append(dict(variables=7, rows=[
            dict(polynomial=tuple(sorted(witness_polynomial(independent))), witness=independent),
            dict(polynomial=tuple(sorted(form(2 ^ bit))), witness=None)]))
    rng = random.Random(1414213)
    for _ in range(64):
        variables = rng.randrange(2, 7)
        records = []
        for _ in range(rng.randrange(1, 5)):
            witness = {key: rng.randrange(1 << (variables + 1)) for key in WITNESS_KEYS}
            records.append(dict(polynomial=tuple(sorted(witness_polynomial(witness))), witness=witness))
        records.append(dict(records[0]))  # Conjunction duplicate: retain once, do not XOR away.
        for _ in range(rng.randrange(1, 3)):
            records.append(dict(polynomial=tuple(sorted(form(rng.randrange(1 << (variables + 1))))), witness=None))
        controls.append(dict(variables=variables, rows=records))
    totals = Counter(systems=len(controls))
    for built in controls:
        variables = built['variables']
        truth = reference.literal_count(variables, [row['polynomial'] for row in built['rows']]) % 2
        totals['literal_assignments'] += 1 << variables
        for source in ('disjoint', 'overlap'):
            for order in ('ascending', 'descending', 'states_forward'):
                result = subject.count(variables, built['rows'], source=source, order=order,
                                       factor_width=variables // 2)
                assert result['status'] == 'complete' and result['value_mod2'] == truth
                checked = check_preprocessing(built, result)
                totals.update(dict(count_calls=1, transported_certificates=checked['certificates'],
                                   witness_image_assignments=checked['image_assignments']))
    assert totals['transported_certificates'] > 0
    return dict(totals)


def cap_and_input_controls(builder, subject):
    source_records = []
    for caps, reason in ((dict(max_input_bits=5), 'input_bits'),
                         (dict(max_variables=8), 'dense_variables'),
                         (dict(max_equations=11), 'equations'),
                         (dict(max_source_steps=0), 'source_steps')):
        result = builder.build(35, 3, 3, caps=caps)
        assert result['status'] == 'resource_limit' and result['reason'] == reason
        assert 'rows' not in result and 'source_digest' not in result
        source_records.append(result)
    for bits in (2048, 4096):
        N = (1 << (bits - 1)) + 1
        result = builder.build(N, bits // 2, bits // 2, caps=dict(max_input_bits=4096))
        assert result['status'] == 'resource_limit' and result['reason'] == 'dense_variables'
        assert result['work']['steps'] == 0 and 'rows' not in result
        source_records.append(dict(input_bits=bits, variables=result['variables'],
                                   status=result['status'], reason=result['reason'], work=result['work']))
    malformed_source = [lambda: builder.build(34, 3, 3), lambda: builder.build(35, 1, 5),
        lambda: builder.build(35, 2, 2), lambda: builder.build(35, 3, 3, x_pins={0: 0, 1: 0, 2: 0}),
        lambda: builder.build(35, 3, 3, x_pins={3: 1}),
        lambda: builder.build(35, 3, 3, x_pins={1: True}),
        lambda: builder.build(35, 3, 3, caps=dict(max_source_steps=-1))]
    for invoke in malformed_source:
        try:
            invoke()
        except ValueError:
            pass
        else:
            raise AssertionError('invalid carry source input accepted')
    qxy = dict(L=0, u0=2, v0=4, ell0=0, u1=0, v1=0, ell1=0)
    qxz = dict(qxy, v0=8)
    xy = dict(polynomial=(3,), witness=qxy)
    xz = dict(polynomial=(5,), witness=qxz)
    count_records = []
    for source in ('disjoint', 'overlap'):
        for variables, records, caps, reason in (
            (1, [], dict(max_variables=0), 'input_variables'),
            (2, [xy], dict(max_equations=0), 'input_equations'),
            (2, [xy], dict(max_steps=0), 'steps'),
            (3, [xy, xz], dict(max_term_products=0), 'term_products'),
            (2, [xy], dict(max_terms=1), 'list_terms'),
            (1, [], dict(max_coefficient_bits=1), 'coefficient_bits')):
            result = subject.count(variables, records, source=source, caps=caps)
            assert result['status'] == 'resource_limit' and result['reason'] == reason
            assert 'count' not in result and 'value_mod2' not in result
            count_records.append(result)
    bad_witness = dict(qxy, ell0=1)
    malformed_count = [lambda: subject.count(2, [dict(polynomial=(3,), witness=None)]),
        lambda: subject.count(2, [dict(polynomial=(3,), witness=bad_witness)]),
        lambda: subject.count(2, [dict(polynomial=(3,), witness=dict(qxy, L=-1))]),
        lambda: subject.count(2, [dict(polynomial=(3,), witness={'L': 0})]),
        lambda: subject.count(4, [dict(polynomial=(15,), witness=None)]),
        lambda: subject.count(2, [xy], order='states_forward'),
        lambda: subject.count(2, [xy], factor_width=3),
        lambda: subject.count(2, [xy], factor_width=True),
        lambda: subject.count(-1, []), lambda: subject.count(2, [xy], source='unknown')]
    for invoke in malformed_count:
        try:
            invoke()
        except ValueError:
            pass
        else:
            raise AssertionError('invalid witnessed count input accepted')
    return dict(source_cap_controls=source_records, count_cap_controls=count_records,
                malformed_sources=len(malformed_source), malformed_counts=len(malformed_count))


def integer_source_reference(built):
    witnesses = check_built_source(built)
    N, alpha, beta = (built[key] for key in ('N', 'alpha', 'beta'))
    pins = dict(built['pins'])
    pairs, satisfying_words, divisions = [], [], 0
    for a in range((1 << (alpha - 1)) + 1, 1 << alpha, 2):
        if not all((a >> i & 1) == value for i, value in pins.items()):
            continue
        b, remainder = divmod(N, a)
        divisions += 1
        if remainder == 0 and b.bit_length() == beta and b % 2:
            pairs.append([a, b])
            states = [(a * (b % (1 << j))) // (1 << j) for j in range(1, beta)]
            word = a + sum(c << (alpha * j) for j, c in enumerate(states, 1))
            satisfying_words.append(word)
            assert all(reference.polynomial_value(row['polynomial'], word) == 0 for row in built['rows'])
    rng = random.Random(N + sum((i + 1) * (value + 1) for i, value in pins.items()))
    controls = {rng.getrandbits(built['variables']) for _ in range(32)}
    controls.update(satisfying_words)
    for word in satisfying_words:
        positions = set(range(min(8, built['variables'])))
        positions.update(rng.randrange(built['variables']) for _ in range(8))
        controls.update(word ^ (1 << bit) for bit in positions)
    for word in controls:
        a, b, states, bits = decode_state_word(N, alpha, beta, word)
        expected = (a % 2 and a.bit_length() == alpha and b.bit_length() == beta
            and all((a >> i & 1) == value for i, value in pins.items())
            and all(2 * states[j + 1] + (N >> j & 1) == states[j] + bits[j] * a
                    for j in range(beta)))
        actual = all(reference.polynomial_value(row['polynomial'], word) == 0 for row in built['rows'])
        assert actual == bool(expected)
    return dict(count=len(pairs), pairs=pairs, integer_divisions=divisions,
                source_witnesses_checked=witnesses, recurrence_control_assignments=len(controls),
                equation_evaluations=len(controls) * len(built['rows']))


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
                checked = check_preprocessing(circuit, replay)
                audit_counters['transported_certificates'] += checked['certificates']
                audit_counters['witness_image_assignments'] += checked['image_assignments']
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
    import public_carry_state_factor as algorithm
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


def audit_public_trials(subject, declaration_path, result_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'carry-state-factor-declaration-v1'
    assert saved['schema'] == 'carry-state-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline_audit_path = HERE / 'results/symmetric-affine-parity-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] is True
    assert baseline_audit['declared_trials']['result_binding'] == binding(baseline_path)
    for key in ('fixtures', 'compiler_sources', 'class_order', 'public_arguments',
                'count_caps', 'max_queries', 'max_trial_counting_steps', 'stop_policy'):
        assert declared[key] == baseline['declaration'][key]
    assert declared['orders'] == ['ascending', 'descending', 'states_forward']
    assert declared['trials'] == len(saved['trials']) == 60
    assert declared['matched_policy_trials'] == 40 and declared['additional_states_forward_trials'] == 20
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    expected_order = [(fixture['N'], source, order) for fixture in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    counters, literal_cache = Counter(), {}
    records = [replay_trial(subject, trial, declared, literal_cache, counters) for trial in saved['trials']]
    assert counters['swap_zero_certifications'] == 60
    assert all(not (q['alpha'] == q['beta'] and not q['pins'])
               for trial in saved['trials'] for q in trial['queries'])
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
            acquisition[key] = dict(source_builds=sum(len(t['queries']) for t in group),
                                    build_work=dict(build_work))
    assert saved['summary'] == summaries
    old_by_key = {(t['N'], t['source'], t['order']): t for t in baseline['trials']}
    comparisons = []
    for trial in saved['trials']:
        if trial['order'] == 'states_forward':
            continue
        old = old_by_key[trial['N'], trial['source'], trial['order']]
        comparisons.append(dict(N=trial['N'], source=trial['source'], order=trial['order'],
            baseline_status=old['status'], carry_status=trial['status'],
            baseline_queries=old['work']['query_calls'], carry_queries=trial['work']['query_calls'],
            baseline_steps=old['work']['counting_steps'], carry_steps=trial['work']['counting_steps']))
    assert len(comparisons) == 40
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    literal_records = [dict(N=key[0], alpha=key[1], beta=key[2], pins=[list(p) for p in key[3]], **value)
                       for key, value in sorted(literal_cache.items())]
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
                baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path),
                source_hashes=hashes, summaries=summaries, records=records,
                independent_integer_references=literal_records, audit_replay_work=dict(counters),
                separately_aggregated_source_acquisition=acquisition,
                matched_policy_comparisons=comparisons, baseline_arithmetic_replays=0)


def development_control(builder, subject, declaration_path):
    declared = json.loads(declaration_path.read_text())['development_control']
    assert {key: declared[key] for key in ('N', 'alpha', 'beta', 'pins', 'source', 'order')} == dict(
        N=1517, alpha=6, beta=6, pins=[[1, 1]], source='disjoint', order='states_forward')
    unpinned = builder.build(1517, 6, 6)
    pinned = builder.build(1517, 6, 6, x_pins={1: 1})
    check_built_source(unpinned)
    reference_result = integer_source_reference(pinned)
    result = subject.count(pinned['variables'], pinned['rows'], factor_width=6,
                           order='states_forward', source='disjoint')
    assert result['status'] == 'complete' and result['value_mod2'] == reference_result['count'] % 2
    assert result['value_mod2'] == declared['value_mod2'] == 0
    assert result['work']['steps'] == declared['counting_steps'] == 52111
    assert result['work']['term_products'] == declared['term_products'] == 65
    check_preprocessing(pinned, result)
    return dict(declared_control=declared, reproduced_count=result,
                reconstructed_build_work=[unpinned['work'], pinned['work']],
                audit_count_calls=1, audit_source_builds=2,
                scope='Reproduces the declared prior sanity call; not an additional public trial.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/carry-state-compiler-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/carry-state-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/carry-state-factor-runs.json')
    args = parser.parse_args()
    import carry_state_source as builder
    import carry_state_parity_compiler as subject
    bindings = dict(builder=binding(Path(builder.__file__)), compiler=binding(Path(subject.__file__)))
    result = dict(schema='carry-state-compiler-audit-v1', auditor_binding=binding(Path(__file__)),
        source_bindings=bindings, generic_witness_controls=generic_witness_controls(subject),
        exhaustive_small_sources=small_count_controls(builder, subject),
        affine_transport_controls=transport_controls(subject), cap_controls=cap_and_input_controls(builder, subject),
        public_trials=audit_public_trials(subject, args.declaration, args.runs),
        readout_edge_controls=readout_edge_controls(subject, args.declaration),
        prior_development_control=development_control(builder, subject, args.declaration))
    assert bindings == dict(builder=binding(Path(builder.__file__)), compiler=binding(Path(subject.__file__)))
    result['all_passed'] = True
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, small=result['exhaustive_small_sources'],
        transport=result['affine_transport_controls'],
        public=result['public_trials']['summaries'], replay=result['public_trials']['audit_replay_work']), sort_keys=True))


if __name__ == '__main__':
    main()
