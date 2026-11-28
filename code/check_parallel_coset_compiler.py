#!/usr/bin/env python3
"""Independent literal checks for streaming parallel-coset coalescence.

Truth sets, reference row reduction, and reference system counts below do
not call the coalescer or the frozen compiler's algebraic operations.
"""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from hashlib import sha256, shake_256
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path
import random


HERE = Path(__file__).resolve().parent


def row_value(row, word):
    return ((row >> 1) & word).bit_count() % 2 ^ (row & 1)


def polynomial_value(poly, word):
    return sum(word & monomial == monomial for monomial in poly) % 2


def reference_rows(rows, variables):
    """Dense-column Gauss-Jordan, independent of producer row-key logic."""
    matrix = sorted(set(rows))
    rank = 0
    for column in range(variables, 0, -1):
        pivot = next((i for i in range(rank, len(matrix))
                      if matrix[i] >> column & 1), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for i in range(len(matrix)):
            if i != rank and matrix[i] >> column & 1:
                matrix[i] ^= matrix[rank]
        rank += 1
    assert all(row == 0 for row in matrix[rank:])
    return tuple(matrix[:rank])


def affine_supports(variables):
    """Enumerate all nonempty affine subsets, then derive their equations."""
    spaces = {frozenset((0,))}
    changed = True
    while changed:
        expanded = set(spaces)
        for space in spaces:
            for vector in range(1 << variables):
                expanded.add(space | frozenset(x ^ vector for x in space))
        changed = expanded != spaces
        spaces = expanded
    supports = {frozenset(x ^ offset for x in space)
                for space in spaces for offset in range(1 << variables)}
    answer = []
    for support in sorted(supports, key=lambda s: (len(s), tuple(sorted(s)))):
        all_rows = [row for row in range(1 << (variables + 1))
                    if all(row_value(row, word) == 0 for word in support)]
        rows = reference_rows(all_rows, variables)
        actual = frozenset(word for word in range(1 << variables)
                           if all(row_value(row, word) == 0 for row in rows))
        assert actual == support
        anchor = min(support)
        direction = frozenset(word ^ anchor for word in support)
        answer.append(dict(support=support, direction=direction, rows=rows))
    return answer


def literal_terms(terms, variables):
    return [sum((term.weight for term in terms
                 if all(row_value(row, word) == 0 for row in term.rows)), Fraction(0))
            for word in range(1 << variables)]


def encode_term(term):
    assert term.weight.denominator == 1 and not term.poly
    return dict(weight=term.weight.numerator, rows=list(term.rows))


def check_terminal_state(terms, variables, inputs, meter):
    assert all(term.weight > 0 and term.weight.denominator == 1 and not term.poly
               for term in terms)
    assert [term.rows for term in terms] == sorted(term.rows for term in terms)
    assert len({term.rows for term in terms}) == len(terms)
    assert len({(tuple(row >> 1 for row in term.rows), term.weight)
                for term in terms}) == len(terms)
    for term in terms:
        assert reference_rows(term.rows, variables) == term.rows
    merges = (meter.work.get('parallel_coset_merges', 0)
              + meter.work.get('identical_coset_merges', 0))
    assert inputs == len(terms) + merges


def local_merge_checks(subject):
    summary = Counter()
    for variables in range(4):
        family = affine_supports(variables)
        summary['affine_supports'] += len(family)
        for left, right in combinations(family, 2):
            if left['direction'] != right['direction']:
                continue
            assert not left['support'] & right['support']
            for weight in (1, 2, 7):
                a = subject.Term(Fraction(weight), left['rows'], ())
                b = subject.Term(Fraction(weight), right['rows'], ())
                meter = subject.Meter()
                parent = subject.parallel_parent(a, b, meter)
                assert parent is not None
                assert parent.weight == weight and not parent.poly
                assert len(parent.rows) == len(a.rows) - 1
                values = literal_terms((parent,), variables)
                assert values == literal_terms((a, b), variables)
                assert values == [weight * int(word in left['support'] | right['support'])
                                  for word in range(1 << variables)]
                summary['parallel_parent_pairs'] += 1
                summary['parallel_parent_assignment_checks'] += 1 << variables
        for left, right in product(family, repeat=2):
            for wa, wb in ((1, 1), (1, 2), (2, 2)):
                terms = (subject.Term(Fraction(wa), left['rows'], ()),
                         subject.Term(Fraction(wb), right['rows'], ()))
                meter = subject.Meter()
                merged = subject.coalesce(terms, meter)
                assert literal_terms(merged, variables) == literal_terms(terms, variables)
                assert len(merged) <= 2
                check_terminal_state(merged, variables, len(terms), meter)
                summary['weighted_pair_lists'] += 1
                summary['weighted_pair_assignment_checks'] += 1 << variables
        rng = random.Random(1729 + variables)
        for _ in range(128):
            terms = tuple(subject.Term(Fraction(rng.randrange(1, 4)),
                                       rng.choice(family)['rows'], ())
                          for _ in range(rng.randrange(1, 13)))
            meter = subject.Meter()
            merged = subject.coalesce(terms, meter)
            assert literal_terms(merged, variables) == literal_terms(terms, variables)
            assert len(merged) <= len(terms)
            check_terminal_state(merged, variables, len(terms), meter)
            summary['overlapping_weighted_lists'] += 1
            summary['overlapping_assignment_checks'] += 1 << variables
    family = affine_supports(3)
    points = {next(iter(item['support'])): item['rows']
              for item in family if len(item['support']) == 1}
    witnesses = []
    for ordering in ((0, 1, 2, 3, 4, 5), (0, 4, 1, 3, 2, 5)):
        terms = tuple(subject.Term(Fraction(1), points[x], ()) for x in ordering)
        merged = subject.coalesce(terms, subject.Meter())
        assert literal_terms(merged, 3) == [1, 1, 1, 1, 1, 1, 0, 0]
        directions = [tuple(row >> 1 for row in term.rows) for term in merged]
        assert len(directions) == len(set(directions))
        witnesses.append(dict(stream=list(ordering), pieces=[encode_term(t) for t in merged]))
    assert [len(w['pieces']) for w in witnesses] == [2, 3]
    return dict(summary=dict(summary), nonconfluence=witnesses)


def xor_polynomials(*polys):
    counter = Counter(monomial for poly in polys for monomial in poly)
    return tuple(sorted(m for m, count in counter.items() if count % 2))


def product_polynomials(a, b):
    return xor_polynomials(tuple(left | right for left in a for right in b))


def literal_count(variables, equations):
    return sum(all(polynomial_value(poly, word) == 0 for poly in equations)
               for word in range(1 << variables))


def local_count_checks(subject):
    controls = []
    for variables in range(4):
        monomials = [mask for mask in range(1 << variables) if mask.bit_count() <= 2]
        for index in range(1 << len(monomials)):
            controls.append((variables, [tuple(m for i, m in enumerate(monomials)
                                               if index >> i & 1)]))
    rng = random.Random(314159)
    for _ in range(128):
        variables = rng.randrange(1, 7)
        monomials = [0] + [1 << i for i in range(variables)]
        equations = []
        for _ in range(rng.randrange(0, 8)):
            affine = [tuple(m for m in monomials if rng.randrange(2)) for _ in range(3)]
            equations.append(xor_polynomials(product_polynomials(affine[0], affine[1]), affine[2]))
        controls.append((variables, equations))
    summary = Counter(systems=len(controls))
    for variables, equations in controls:
        expected = literal_count(variables, equations)
        summary['literal_assignments'] += 1 << variables
        for order in ('ascending', 'descending'):
            for cut in range(3):
                result = subject.count(variables, equations, order=order, cut=cut)
                assert result['status'] == 'complete', (variables, equations, result)
                assert result['count'] == expected and result['value_mod2'] == expected % 2
                summary['count_calls'] += 1
    return dict(summary)


def cap_and_rejection_checks(subject):
    controls = []
    family = affine_supports(2)
    points = {next(iter(item['support'])): item['rows']
              for item in family if len(item['support']) == 1}
    terms = [subject.Term(Fraction(1), points[i], ()) for i in range(4)]
    meter = subject.Meter(dict(max_terms=1))
    pair = subject.coalesce(terms[:2], meter)
    assert len(pair) == 1 and literal_terms(pair, 2) == [1, 1, 0, 0]
    assert meter.work['max_list_terms'] == 1
    controls.append(dict(control='parallel_pair_under_one_key_cap', passed=True))
    meter = subject.Meter(dict(max_terms=1))
    try:
        subject.coalesce(terms, meter)
    except subject.ResourceLimit as error:
        assert str(error) == 'list_terms'
    else:
        raise AssertionError('four-point stream must encounter its transient second key')
    assert meter.work['max_list_terms'] == 1 and meter.work['rejected_list_size'] == 2
    controls.append(dict(control='four_point_transient_key_cap', passed=True))
    meter = subject.Meter(dict(max_terms=2))
    whole = subject.coalesce(terms, meter)
    assert len(whole) == 1 and whole[0].rows == () and whole[0].weight == 1
    assert meter.work['max_list_terms'] == 2
    controls.append(dict(control='four_point_two_key_completion', passed=True))
    assert subject.coalesce((None, None), subject.Meter(dict(max_terms=0))) == ()
    controls.append(dict(control='empty_stream_zero_key_cap', passed=True))
    for name, sequence, caps, reason in (
        ('initial_coefficient_cap', [subject.Term(Fraction(3), points[0], ())],
         dict(max_coefficient_bits=1), 'coefficient_bits'),
        ('summed_coefficient_cap', [terms[0], terms[0]],
         dict(max_coefficient_bits=1), 'coefficient_bits'),
        ('merge_step_cap', terms[:2], dict(max_steps=0), 'steps'),
    ):
        try:
            subject.coalesce(sequence, subject.Meter(caps))
        except subject.ResourceLimit as error:
            assert str(error) == reason
        else:
            raise AssertionError(name)
        controls.append(dict(control=name, passed=True))
    for name, variables, equations, caps, reason in (
        ('input_variables', 1, [], dict(max_variables=0), 'input_variables'),
        ('input_equations', 2, [(3,)], dict(max_equations=0), 'input_equations'),
        ('count_steps', 2, [(3,)], dict(max_steps=0), 'steps'),
        ('count_term_products', 3, [(3,), (5,)], dict(max_term_products=0), 'term_products'),
        ('count_list_terms', 2, [(3,)], dict(max_terms=1), 'list_terms'),
        ('count_coefficient_bits', 1, [], dict(max_coefficient_bits=1), 'coefficient_bits'),
    ):
        result = subject.count(variables, equations, caps=caps)
        assert result['status'] == 'resource_limit' and result['reason'] == reason
        assert 'count' not in result and 'value_mod2' not in result
        controls.append(dict(control=name, passed=True, result=result))
    invalid_terms = [subject.Term(Fraction(0), (), ()),
                     subject.Term(Fraction(-1), (), ()),
                     subject.Term(Fraction(1, 2), (), ()),
                     subject.Term(Fraction(1), (), (1,))]
    for term in invalid_terms:
        try:
            subject.coalesce([term], subject.Meter())
        except ValueError:
            pass
        else:
            raise AssertionError('invalid positive affine term accepted')
    whole_term = subject.Term(Fraction(1), (), ())
    invalid_pairs = [(terms[0], terms[0]), (terms[0], whole_term),
                     (terms[0], subject.Term(Fraction(2), terms[1].rows, ()))]
    invalid_pairs += [(terms[0], term) for term in invalid_terms]
    for a, b in invalid_pairs:
        try:
            subject.parallel_parent(a, b, subject.Meter())
        except ValueError:
            pass
        else:
            raise AssertionError('invalid parallel pair accepted')
    result = subject.count(4, [(3, 12)])
    assert result['status'] == 'unsupported_source'
    assert 'count' not in result and 'value_mod2' not in result
    return dict(controls=controls, invalid_terms=len(invalid_terms),
                invalid_parallel_pairs=len(invalid_pairs), rank_four_rejection=result)


def binding(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def integer_reference(circuit, gate_reference):
    """Direct bounded integer enumeration; no factors enter a compiler call."""
    N, alpha, beta = (circuit[key] for key in ('N', 'alpha', 'beta'))
    pins = dict(circuit['x_pins'])
    solutions, trials, divisions = [], 0, 0
    for x in range((1 << (alpha - 1)) + 1, 1 << alpha, 2):
        trials += 1
        if not all((x >> i & 1) == bit for i, bit in pins.items()):
            continue
        y, remainder = divmod(N, x)
        divisions += 1
        if remainder == 0 and y.bit_length() == beta and y % 2:
            solutions.append([x, y])
    lo_x, lo_y = 1 << (alpha - 1), 1 << (beta - 1)
    hi_x, hi_y = (1 << alpha) - 1, (1 << beta) - 1
    controls = set(product((lo_x, lo_x + 1, hi_x - 1, hi_x),
                           (lo_y, lo_y + 1, hi_y - 1, hi_y)))
    controls.update(map(tuple, solutions))
    rng = random.Random(N)
    controls.update((rng.randrange(lo_x, hi_x + 1), rng.randrange(lo_y, hi_y + 1))
                    for _ in range(32))
    gate_reference.verify_gate_equations(circuit)
    for x, y in sorted(controls):
        word = gate_reference.independent_gate_assignment(circuit, x, y)
        actual = all(polynomial_value(poly, word) == 0 for poly in circuit['equations'])
        expected = (x * y == N and x % 2 == y % 2 == 1
                    and all((x >> i & 1) == bit for i, bit in pins.items()))
        assert actual == expected
    return dict(count=len(solutions), pairs=solutions, odd_first_operands_tested=trials,
                integer_divisions=divisions, gate_control_assignments=len(controls),
                gate_evaluations=len(controls) * len(circuit['gates']),
                original_equation_evaluations=len(controls) * len(circuit['equations']))


def descriptor_replay(subject, variables, caps):
    rank, free = 24, variables - 24
    rows = []
    for i in reversed(range(rank)):
        seed = f'parallel-coset-descriptor-v1:{variables}:{i}'.encode()
        low = int.from_bytes(shake_256(seed).digest((free + 7) // 8), 'little')
        low &= (1 << free) - 1
        rows.append(((low | (1 << (free + i))) << 1) | ((i * 5 + 1) & 1))
    rows = tuple(rows)
    assert reference_rows(rows, variables) == rows and len(rows) == 24
    terms = [subject.Term(Fraction(3),
             tuple(row ^ ((s >> i) & 1) if i < 4 else row
                   for i, row in enumerate(rows)), ()) for s in range(16)]
    # The 16 disjoint RHS vectors are exactly a four-dimensional affine coset.
    base_rhs = sum((row & 1) << i for i, row in enumerate(rows))
    observed_rhs = {sum((row & 1) << i for i, row in enumerate(term.rows))
                    for term in terms}
    assert observed_rhs == {base_rhs ^ s for s in range(16)}
    assert all(tuple(row >> 1 for row in term.rows) == tuple(row >> 1 for row in rows)
               for term in terms)
    meter = subject.Meter(caps)
    meter.tick('descriptor_input_bits', sum(1 + r.bit_length() for t in terms for r in t.rows))
    try:
        answer = subject.coalesce(terms, meter)
    except subject.ResourceLimit as error:
        return dict(variables=variables, status='resource_limit', reason=str(error), work=meter.work)
    assert len(answer) == 1 and answer[0].weight == 3 and answer[0].rows == rows[4:]
    assert reference_rows(answer[0].rows, variables) == answer[0].rows
    check_terminal_state(answer, variables, len(terms), meter)
    expected = dict(variables=variables, status='complete', initial_rank=24,
        final_rank=20, initial_terms=16, final_terms=1, merged_weight=3,
        input_digest=subject.digest([t.rows for t in terms]),
        output_rows_hex=[hex(r) for r in answer[0].rows], work=meter.work)
    return expected


def audit_initial_attempt(saved, declared, adder):
    history = saved['execution_history']
    initial_path = HERE / history['initial_attempt_path']
    initial = json.loads(initial_path.read_text())
    assert binding(initial_path)['sha256'] == history['initial_attempt_sha256']
    assert initial['schema'] == 'parallel-coset-initial-attempt-v1'
    assert initial['completed_compiler_calls'] == len(initial['progress_rows']) == 108
    assert sha256(initial['driver_source'].encode()).hexdigest() == initial['driver_sha256']
    expected_declaration = dict(declared)
    assert expected_declaration.pop('plan_max_steps') == 200000
    expected_declaration['sources'] = dict(declared['sources'])
    expected_declaration['sources']['run_parallel_coset_compiler.py'] = initial['driver_sha256']
    assert initial['declaration'] == expected_declaration
    # Compare complete Python syntax trees after removing only the declared
    # planning-cap additions and the independently checked history metadata.
    def normalized_source(source, corrected):
        tree = ast.parse(source)
        cap_keywords = history_keywords = 0
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                kept = []
                for keyword in node.keywords:
                    if corrected and keyword.arg in ('plan_max_steps', 'max_plan_steps'):
                        assert isinstance(keyword.value, ast.Constant) and keyword.value.value == 200000
                        cap_keywords += 1
                        continue
                    if keyword.arg == 'execution_history':
                        keyword.value = ast.Constant(value=0)
                        history_keywords += 1
                    kept.append(keyword)
                node.keywords = kept
        assert cap_keywords == (2 if corrected else 0) and history_keywords == 1
        return ast.dump(tree, include_attributes=False)
    current_source = (HERE / 'run_parallel_coset_compiler.py').read_text()
    assert normalized_source(initial['driver_source'], False) == normalized_source(current_source, True)
    for progress, row in zip(initial['progress_rows'], saved['runs'][:108]):
        result = row['result']
        assert progress == dict(N=row['N'], width=row['alpha'], order=row['order'], pins=row['pins'],
            compiler=row['compiler'], status=result['status'], count=result.get('count'),
            products=result['work']['term_products'], merges=result['work'].get('parallel_coset_merges', 0),
            peak=result['work']['max_list_terms'])
    rejected_plan = adder.compression_plan(16, 16, None, max_total_bits=32)
    assert rejected_plan['status'] == 'resource_limit' and rejected_plan['reason'] == 'plan_steps'
    assert initial['stop'] == dict(kind='AssertionError', location='run: assert plan[status] == complete',
                                   plan=rejected_plan)
    assert rejected_plan['planned_step_bound'] == 185569
    expected_history = dict(public_scaling_attempts=2, arithmetic_compiler_calls=228, descriptor_calls=2,
        initial_attempt_path='results/parallel-coset-initial-attempt.json',
        initial_attempt_sha256=binding(initial_path)['sha256'], initial_attempt_compiler_calls=108,
        initial_work_reconstructed=dict(steps=sum(r['result']['work']['steps'] for r in saved['runs'][:108]),
            products=sum(r['result']['work']['term_products'] for r in saved['runs'][:108]),
            circuit_builds=27, attempted_plans=10),
        audit_work='Recorded separately by independent checker.')
    assert history == expected_history
    return dict(binding=binding(initial_path), history=expected_history,
                exact_source_change_checked=True, all_108_progress_rows_matched=True,
                rejected_planning_call_reproduced=True)


def audit_saved_scale(subject, declaration_path, result_path):
    import adder_presentations as adder
    import rank_two_affine_compiler as baseline
    import check_quadratic_phase_compiler as gate_reference
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'parallel-coset-declaration-v1'
    assert saved['schema'] == 'parallel-coset-runs-v1' and saved['declaration'] == declared
    before = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert before == declared['sources']
    assert declared['pins'] == [[], [[1, 1]], [[1, 1], [2, 1]]]
    assert declared['orders'] == ['ascending', 'descending']
    assert declared['compilers'] == ['identical_support', 'parallel_coset']
    assert declared['cut'] == 0 and declared['presentation'] == 'direct'
    assert declared['plan_seed'] is None and declared['plan_max_total_bits'] == 32
    assert declared['plan_max_steps'] == 200000
    assert len(declared['models']) == declared['plans'] == len(saved['plans']) == 10
    assert declared['circuit_builds'] == len(saved['builds']) == 30
    assert declared['arithmetic_calls'] == len(saved['runs']) == 120
    assert [(m['alpha'], m['beta']) for m in declared['models']] == [(v, v) for v in (6, 6, 7, 7, 8, 8, 9, 9, 12, 16)]
    initial_audit = audit_initial_attempt(saved, declared, adder)
    arithmetic_records, integer_records = [], []
    counters = {name: Counter() for name in declared['compilers']}
    peaks = {name: 0 for name in declared['compilers']}
    run_index = build_index = 0
    for model, recorded_plan in zip(declared['models'], saved['plans']):
        N, alpha, beta = (model[key] for key in ('N', 'alpha', 'beta'))
        certificate = model['certification']
        p, q = certificate['p'], certificate['q']
        assert p * q == certificate['exact_product'] == N and p != q
        assert p.bit_length() == alpha and q.bit_length() == beta
        for prime in (p, q):
            assert prime >= 2 and all(prime % d for d in range(2, isqrt(prime) + 1))
        plan = adder.compression_plan(alpha, beta, None, max_total_bits=32, max_plan_steps=200000)
        assert plan['status'] == 'complete'
        assert recorded_plan == dict(N=N, alpha=alpha, beta=beta, work=plan['work'])
        for pins in declared['pins']:
            circuit = adder.build_presentation(N, alpha, beta, 'direct', plan,
                                               x_pins=dict(pins), caps=declared['build_caps'])
            assert circuit['status'] == 'built'
            assert saved['builds'][build_index] == dict(N=N, pins=pins, work=circuit['build_work'],
                                                       circuit_digest=circuit['circuit_digest'])
            build_index += 1
            reference = integer_reference(circuit, gate_reference)
            integer_records.append(dict(N=N, alpha=alpha, beta=beta, pins=pins, **reference))
            for order in declared['orders']:
                for name, engine in (('identical_support', baseline), ('parallel_coset', subject)):
                    recorded = saved['runs'][run_index]
                    run_index += 1
                    expected_metadata = dict(N=N, alpha=alpha, beta=beta, pins=pins, order=order,
                        compiler=name, variables=circuit['variables'], equations=len(circuit['equations']),
                        circuit_digest=circuit['circuit_digest'])
                    assert {key: value for key, value in recorded.items() if key != 'result'} == expected_metadata
                    replay = engine.count(circuit['variables'], circuit['equations'],
                                          order=order, cut=0, caps=declared['count_caps'])
                    assert replay == recorded['result'], (N, pins, order, name)
                    assert replay['status'] in ('complete', 'resource_limit')
                    if replay['status'] == 'complete':
                        assert replay['count'] == reference['count']
                        assert replay['value_mod2'] == reference['count'] % 2
                    else:
                        assert 'count' not in replay and 'value_mod2' not in replay
                    counters[name].update(dict(calls=1, completed=int(replay['status'] == 'complete'),
                        resource_exits=int(replay['status'] == 'resource_limit'),
                        steps=replay['work']['steps'], products=replay['work']['term_products'],
                        parallel_merges=replay['work'].get('parallel_coset_merges', 0)))
                    peaks[name] = max(peaks[name], replay['work']['max_list_terms'])
                    arithmetic_records.append(dict(**expected_metadata, status=replay['status'],
                        reason=replay.get('reason'), count=replay.get('count'), literal_count=reference['count'],
                        full_trace_and_work_reproduced=True))
    assert run_index == 120 and build_index == 30
    expected_summary = {name: dict(counter, peak=peaks[name]) for name, counter in counters.items()}
    assert saved['summary'] == expected_summary
    assert declared['descriptor_controls'] == dict(variables=[2048, 4096], rank=24,
        free_rhs_coordinates=4, cosets=16, weight=3)
    controls = [descriptor_replay(subject, variables, declared['count_caps']) for variables in (2048, 4096)]
    assert controls == saved['descriptor_controls']
    assert before == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        source_hashes=before, independent_gate_reference_binding=binding(Path(gate_reference.__file__)),
        summary=expected_summary, records=arithmetic_records, integer_references=integer_records,
        descriptor_controls=controls, audit_scaling_attempts=1, arithmetic_replay_calls=120,
        descriptor_replay_calls=2, public_scaling_history=saved['execution_history'],
        initial_attempt_audit=initial_audit)


def audit_larger_descriptor_caps(subject, arithmetic_result_path):
    declaration_path = HERE / 'results/affine-descriptor-declaration.json'
    result_path = HERE / 'results/affine-descriptor-runs.json'
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'affine-descriptor-declaration-v1'
    assert saved['schema'] == 'affine-descriptor-runs-v1'
    assert declared == saved['declaration']
    assert declared['variables'] == [2048, 4096]
    assert declared['rank'] == 24 and declared['varying_rhs_coordinates'] == 4
    assert declared['cosets'] == 16 and declared['weight'] == 3
    assert declared['step_cap_per_coordinate'] == 4096
    assert declared['previous_record_sha256'] == binding(arithmetic_result_path)['sha256']
    source_hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert source_hashes == declared['sources']
    arithmetic = json.loads(arithmetic_result_path.read_text())
    assert saved['additional_descriptor_calls'] == len(saved['runs']) == 2
    records = []
    for variables, row in zip(declared['variables'], saved['runs']):
        caps = dict(arithmetic['declaration']['count_caps'], max_steps=4096 * variables)
        replay = descriptor_replay(subject, variables, caps)
        assert replay['status'] == 'complete'
        expected = dict(variables=variables, caps=caps, initial_rank=24,
            initial_terms=16, input_digest=replay['input_digest'], status='complete',
            final_terms=1, final_rank=20, weight=3,
            output_rows_hex=replay['output_rows_hex'], work=replay['work'])
        assert row == expected
        assert replay['work']['parallel_coset_merges'] == 15
        records.append(expected)
    assert source_hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
                source_hashes=source_hashes, records=records, descriptor_replay_calls=2,
                scope='Full-rank affine RHS identity; no enumeration of the 2048/4096-dimensional Boolean cube.')


def development_accounting():
    path = HERE / 'results/parallel-coset-audit-development.json'
    history = json.loads(path.read_text())
    failed = history['failed_final_attempt']
    assert sha256(failed['auditor_source'].encode()).hexdigest() == failed['auditor_sha256']
    assert failed['local_count_calls'] == 1675 and failed['arithmetic_replay_calls'] == 120
    assert failed['descriptor_replay_calls'] == 1
    assert failed['all_arithmetic_records_compared_before_failure'] is True
    assert history['preceding_local_passes'] == [dict(count_calls=1668, full_scaling_calls=0),
                                                dict(count_calls=1675, full_scaling_calls=0)]
    return dict(development_record_binding=binding(path),
        final_pass=dict(local_count_calls=1675, arithmetic_replay_calls=120,
                        original_descriptor_calls=2, higher_cap_descriptor_calls=2),
        all_reported_audit_passes=dict(local_count_calls=6693, arithmetic_replay_calls=240,
                                       descriptor_replay_calls=5),
        scope='Audit repetitions are separate from the producer ledger of 228 arithmetic and four descriptor calls.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/parallel-coset-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/parallel-coset-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/parallel-coset-runs.json')
    args = parser.parse_args()
    import parallel_coset_compiler as subject
    source = HERE / 'parallel_coset_compiler.py'
    before = binding(source)
    result = dict(schema='parallel-coset-audit-v1', source_binding=before,
                  auditor_binding=binding(Path(__file__)),
                  local_merge_checks=local_merge_checks(subject),
                  local_count_checks=local_count_checks(subject),
                  cap_and_rejection_checks=cap_and_rejection_checks(subject),
                  declared_scaling=audit_saved_scale(subject, args.declaration, args.runs),
                  larger_descriptor_caps=audit_larger_descriptor_caps(subject, args.runs),
                  audit_accounting=development_accounting())
    assert binding(source) == before
    result['all_passed'] = True
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, local=result['local_merge_checks']['summary'],
                         local_counts=result['local_count_checks'],
                         scale=result['declared_scaling']['summary']), sort_keys=True))


if __name__ == '__main__':
    main()
