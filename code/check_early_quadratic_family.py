#!/usr/bin/env python3
"""Independent certificate audit of dynamic-column early quadratic readouts.

Only the frozen independent auditor is imported. No inference producer is
imported, and factor-certification fixtures are checked after the traces.
"""

import argparse
from hashlib import sha256
import gzip
from itertools import combinations
import json
from math import comb, isqrt
from pathlib import Path
import random
import sys

import check_quadratic_saturation as independent

sys.set_int_max_str_digits(1000000)
HERE = Path(__file__).resolve().parent
DECLARED_N = [1517, 2257, 4757, 8509, 17947, 32881, 67591, 130813]


def verify_plan(alpha, beta, seed, plan):
    assert plan['status'] == 'complete' and plan['seed'] == seed
    rng = random.Random(seed) if seed is not None else None
    columns = [[] for _ in range(alpha+beta+1)]
    for i in range(alpha):
        for j in range(beta):
            columns[i+j].append(f'p{i}_{j}')
    draws, events = [], []
    number = 0
    for column, row in enumerate(columns):
        while len(row) > 1:
            arity = 3 if len(row) >= 3 else 2
            selected = []
            for _ in range(arity):
                if rng is None:
                    index = len(row)-1
                else:
                    bits = (len(row)-1).bit_length()
                    index = 0
                    if bits:
                        while True:
                            word = rng.getrandbits(bits)
                            accepted = word < len(row)
                            draws.append(dict(bound=len(row), bits=bits, word=word, accepted=accepted))
                            if accepted:
                                index = word
                                break
                selected.append(row.pop(index))
            sum_token, carry_token = f's{number}', f'c{number}'
            events.append(dict(kind='full' if arity == 3 else 'half', column=column,
                               inputs=selected, sum=sum_token, carry=carry_token))
            number += 1
            row.append(sum_token)
            columns[column+1].append(carry_token)
        events.append(dict(kind='output', column=column, wire=row[0] if row else None))
    assert events == plan['events'] and draws == plan['random_draws']
    assert len(draws) == plan['work']['random_words']
    assert sum(draw['bits'] for draw in draws) == plan['work']['random_bits']
    return dict(events=len(events), random_words=len(draws),
                random_bits=sum(draw['bits'] for draw in draws),
                exact_declared_seed_replay=True)


def simulate_direct(N, alpha, beta, plan, x, y):
    """Unique wire extension from the public token schedule, not saved gates."""
    assert x.bit_length() == alpha and y.bit_length() == beta
    values = [(x >> i) & 1 for i in range(alpha)]+[(y >> i) & 1 for i in range(beta)]
    wires = {}
    for i in range(alpha):
        for j in range(beta):
            wires[f'p{i}_{j}'] = len(values)
            values.append(((x >> i) & 1)*((y >> j) & 1))
    for event in plan['events']:
        if event['kind'] == 'output':
            actual = 0 if event['wire'] is None else values[wires[event['wire']]]
            assert actual == (N >> event['column']) & 1
            continue
        total = sum(values[wires[token]] for token in event['inputs'])
        wires[event['sum']] = len(values)
        values.append(total % 2)
        wires[event['carry']] = len(values)
        values.append(total // 2)
    return sum(value << i for i, value in enumerate(values))


def reconstruct(chart, parameter):
    packed = 1 | (parameter << 1)
    return sum(((expression & packed).bit_count() & 1) << i for i, expression in enumerate(chart))


def conditional_chart(chart, anchors, affine_rows):
    basis = independent.row_basis(affine_rows)
    if 0 in basis:
        return None, None
    expressions = [independent.remainder(1 << (i+1), basis) for i in range(len(anchors))]
    local, active = independent.dense_chart(expressions)
    new_chart = [independent.affine_row(independent.substitute(independent.affine_polynomial(e), local))
                 for e in chart]
    new_anchors = [anchors[i] for i in active]
    assert all(new_chart[old] == 1 << (i+1) for i, old in enumerate(new_anchors))
    return new_chart, new_anchors


def candidate_image(chart, observed, cap=16):
    projected = independent.projection(chart, observed)
    rank = projected['rank']
    if (1 << rank) > cap:
        return projected, None
    candidates = {projected['origin']}
    for direction in projected['directions']:
        candidates |= {candidate ^ direction for candidate in list(candidates)}
    assert len(candidates) == 1 << rank
    return projected, sorted(candidates)


def dynamic_trace_core(variables, generators, cols, records, attempts, *,
                       additions=None, variable_order=None, complete=False):
    """Replay a dynamic-coordinate proof without depending on producer APIs."""
    low_columns = independent.columns(variables, 2)
    assert cols[:len(low_columns)] == low_columns
    assert len(set(cols)) == len(cols)
    assert all(term.bit_count() == 3 and term.bit_length() <= variables
               for term in cols[len(low_columns):])
    assert len(cols) <= sum(comb(variables, d) for d in range(min(3, variables)+1))
    index = {term: i for i, term in enumerate(cols)}
    normalized = sorted({independent.parity(poly) for poly in generators}-{()})
    order = list(range(variables)) if variable_order is None else list(variable_order)
    assert sorted(order) == list(range(variables))
    rows, pivots, queue = [], {}, []
    source_index = cursor = next_variable = 0
    edges = source_terms = 0
    affine_insertions = []
    active_cols = list(low_columns)
    active_index = {term: i for i, term in enumerate(active_cols)}
    addition_cursor = 0
    for attempt_index, attempt in enumerate(attempts):
        origin_cursor = cursor
        if source_index < len(normalized):
            origin = {'generator': source_index}
            terms = normalized[source_index]
            source_index += 1
        else:
            assert variables and cursor < len(queue)
            variable = order[next_variable]
            origin = {'parent': queue[cursor], 'variable': variable}
            parent = rows[queue[cursor]]
            ordered_terms = []
            while parent:
                bit = parent & -parent
                ordered_terms.append(cols[bit.bit_length()-1] | (1 << variable))
                parent ^= bit
            terms = tuple(ordered_terms)
            next_variable += 1
            if next_variable == variables:
                next_variable = 0
                cursor += 1
        assert attempt['origin'] == origin
        for term in terms:
            if term not in active_index:
                expected = dict(index=len(active_cols), monomial=term, attempt_index=attempt_index)
                if additions is not None:
                    assert additions[addition_cursor] == expected
                assert cols[len(active_cols)] == term
                active_index[term] = len(active_cols)
                active_cols.append(term)
                addition_cursor += 1
        if 'columns_after' in attempt:
            assert attempt['columns_after'] == len(active_cols)
        row = independent.encoded(terms, index)
        reduction = 0
        while row and row.bit_length()-1 in pivots:
            identifier = pivots[row.bit_length()-1]
            assert not (reduction >> identifier & 1)
            reduction |= 1 << identifier
            row ^= rows[identifier]
        edges += reduction.bit_count()
        source_terms += len(terms)
        if row:
            identifier = len(rows)
            entry = records[identifier]
            assert attempt['outcome'] == identifier == entry['id']
            assert entry['origin'] == origin
            assert int(entry['reduction_mask_hex'], 16) == reduction
            assert reduction.bit_length() <= identifier
            pivot = row.bit_length()-1
            degree = cols[pivot].bit_count()
            assert entry['pivot'] == pivot and entry['degree'] == degree
            assert entry['active_columns_at_insertion'] == len(active_cols)
            assert row.bit_length() <= len(active_cols)
            raw = row.to_bytes(max(1, (row.bit_length()+7)//8), 'little')
            assert sha256(raw).hexdigest() == entry['row_sha256']
            rows.append(row)
            pivots[pivot] = identifier
            if degree <= 2:
                queue.append(identifier)
            if degree == 1:
                affine_insertions.append(dict(row_id=identifier, attempt_index=attempt_index,
                                              queue_position=origin_cursor))
        else:
            assert attempt['outcome'] is None
    assert len(rows) == len(records)
    assert len(queue) <= len(low_columns)
    checked_products = 0
    if complete:
        assert source_index == len(normalized)
        if variables == 0:
            cursor = len(queue)
        assert cursor == len(queue) and next_variable == 0
        assert len(attempts) == len(normalized)+variables*len(queue)
        assert active_cols == cols
        if additions is not None:
            assert addition_cursor == len(additions)
        basis = {p: rows[i] for p, i in pivots.items()}
        for identifier in queue:
            poly = independent.decoded(rows[identifier], cols)
            for i in range(variables):
                product = independent.multiply_variable(poly, i)
                assert all(term in index for term in product)
                assert independent.member(independent.encoded(product, index), basis)
                checked_products += 1
    return dict(rows=rows, queue_ids=queue, queue_position=cursor,
                next_variable_position=next_variable, source_index=source_index,
                allocated_columns_after_completed_attempts=active_cols,
                completed_column_additions=addition_cursor,
                affine_insertions=affine_insertions,
                low_polynomials=[independent.decoded(rows[i], cols) for i in queue],
                statistics=dict(certified_rows=len(rows), elimination_edges=edges,
                                completed_attempts=len(attempts), source_term_visits=source_terms,
                                initial_quadratic_columns=len(low_columns),
                                appended_cubic_columns=len(cols)-len(low_columns),
                                terminal_product_checks=checked_products,
                                queue_fixed_point_checked=complete))


def verify_fixture(fixture):
    """Diagnostic-only verification, called after all production trace audits."""
    assert fixture['schema'] == 'quadratic-public-family-inputs-v1'
    assert fixture['declared_before_inference']
    certificate_divisions = 0
    for key, record in fixture['primes'].items():
        p = int(key)
        assert record['p'] == p and record['last_divisor'] == isqrt(p)
        expected = [[d, p % d] for d in range(2, isqrt(p)+1)]
        assert expected == record['remainders'] and all(r for _, r in expected)
        certificate_divisions += len(expected)
    expected_records = []
    for length in range(6, 10):
        primes = [p for p in range(1 << (length-1), 1 << length)
                  if all(p % d for d in range(2, isqrt(p)+1))]
        for family, q in (('next_prime', primes[1]), ('largest_same_length_prime', primes[-1])):
            expected_records.append((length, family, primes[0], q))
    for record, (length, family, p, q) in zip(fixture['records'], expected_records):
        assert record['alpha'] == record['beta'] == length
        assert record['family'] == family and record['N'] == p*q
        assert record['tree_seeds'] == [None, 0]
        assert record['public_trial_fields'] == ['N', 'alpha', 'beta', 'tree_seed']
        assert record['certification'] == dict(p=p, q=q, exact_product=p*q, gap=q-p,
                                               gap_bits=(q-p).bit_length(), input_bits=(p*q).bit_length())
    assert [r['N'] for r in fixture['records']] == DECLARED_N
    assert len(fixture['primes']) == 12 and len(expected_records) == len(fixture['records']) == 8
    return dict(certified_primes=12, complete_trial_divisor_checks=certificate_divisions,
                independently_reconstructed_recipe_inputs=8, declared_trials=16,
                diagnostic_certificates_never_passed_to_inference=True)


def audit_worklist(result, trace, equations):
    V = result['variables']
    cols = trace['final_columns']
    if not cols:
        assert result['status'] == 'resource_limit' and not result['complete_fixed_point']
        assert not result['low_degree_rows'] and not trace['basis_records']
        return dict(runtime=None, statistics=dict(preallocation_cap=True,
                    certified_rows=0, queue_fixed_point_checked=False))
    done = result['status'] == 'queue_exhausted'
    core = dynamic_trace_core(V, equations, cols, trace['basis_records'], trace['attempts'],
                              additions=trace['column_additions'], complete=done)
    rows, queue = core['rows'], core['queue_ids']
    assert result['normalized_generators'] == [list(p) for p in sorted({independent.parity(g) for g in equations}-{()})]
    assert result['active_columns'] == len(cols)
    assert result['basis_rank'] == len(rows) and result['low_degree_rank'] == len(queue)
    assert result['queue_ids'] == queue
    assert result['low_degree_rows'] == [dict(id=i, row=rows[i], pivot=rows[i].bit_length()-1) for i in queue]
    affine = [dict(id=i, affine_row=rows[i]) for i in queue if rows[i].bit_length() <= V+1]
    assert affine == result['affine_rows'] and len(affine) == result['affine_rank']
    assert result['complete_fixed_point'] == done
    additions = trace['column_additions']
    count = core['completed_column_additions']
    remaining = additions[count:]
    active = core['allocated_columns_after_completed_attempts']
    if remaining:
        unfinished = trace['unfinished_attempt']
        assert unfinished is not None and unfinished['attempt_index'] == len(trace['attempts'])
        origin = unfinished['origin']
        if 'generator' in origin:
            terms = result['normalized_generators'][origin['generator']]
        else:
            parent = rows[origin['parent']]
            terms = []
            while parent:
                bit = parent & -parent
                terms.append(cols[bit.bit_length()-1] | (1 << origin['variable']))
                parent ^= bit
        seen = set(active)
        expected = []
        for term in terms:
            if term not in seen:
                expected.append(dict(index=len(active)+len(expected), monomial=term,
                                     attempt_index=len(trace['attempts'])))
                seen.add(term)
        assert remaining == expected[:len(remaining)]
        active = active+[entry['monomial'] for entry in remaining]
    assert active == cols
    stop = result['stop_event']
    if stop is not None:
        assert stop['attempt_index'] == len(trace['attempts'])-1
        assert stop['basis_id'] == len(rows)-1
        assert result['queue_position'] == stop['queue_position']
        if stop['kind'] == 'constant_one':
            assert result['status'] == 'contradiction' and rows[-1] == 1
        else:
            assert stop['kind'] == 'new_affine'
            assert result['status'] in ('factor_found', 'resource_limit')
    else:
        assert result['queue_position'] == core['queue_position']
    work, caps = result['work'], result['caps']
    assert work['appended_cubic_columns'] == len(cols)-len(independent.columns(V, 2))
    assert work['successful_insertions'] == len(rows) and work['queued_low_rows'] == len(queue)
    assert work['processed_low_rows'] == result['queue_position']
    assert work['generated_rows'] <= caps['max_generated_rows']
    assert work['coefficient_xors']+work['proof_xors'] <= caps['max_xors']
    assert work['bit_work'] <= caps['max_bit_work'] and work['peak_logical_bits'] <= caps['max_logical_bits']
    assert work['bit_work'] == work['coefficient_xor_bits']+work['proof_xor_bits']+work['auxiliary_bits']
    assert len(cols) <= caps['max_columns']
    assert work['proof_xors'] >= core['statistics']['elimination_edges']
    assert work['coefficient_xors'] >= core['statistics']['source_term_visits']+core['statistics']['elimination_edges']
    unfinished = trace['unfinished_attempt']
    if unfinished is not None:
        assert unfinished['work_at_cap'] == work
        assert all(work[k] >= v for k, v in unfinished['before'].items())
    else:
        assert work['generated_rows'] == len(trace['attempts'])
        assert work['proof_xors'] == core['statistics']['elimination_edges']
        assert work['coefficient_xors'] == core['statistics']['source_term_visits']+core['statistics']['elimination_edges']
    core['statistics'].update(status=result['status'], reason=result['reason'],
                              queued_rows=len(queue), processed_queue=result['queue_position'],
                              checked_append_records=len(additions))
    return dict(runtime=core, statistics=core['statistics'])


def verify_readout(circuit, plan, source_chart, anchors, affine_rows, checkpoint):
    V, alpha, N = len(anchors), circuit['alpha'], circuit['N']
    basis = independent.row_basis(affine_rows)
    assert len(basis) == len(affine_rows) and 0 not in basis
    chart = [independent.remainder(expression, basis) for expression in source_chart]
    assert chart == checkpoint['chart']
    actual_chart_xors = actual_chart_bits = 0
    for expression in source_chart:
        for row in sorted(affine_rows, key=int.bit_length, reverse=True):
            if expression >> (row.bit_length()-1) & 1:
                actual_chart_xors += 1
                actual_chart_bits += max(expression.bit_length(), row.bit_length())
                expression ^= row
    assert actual_chart_xors == checkpoint['chart_xors'] and actual_chart_bits == checkpoint['chart_xor_bits']
    saved = checkpoint['readout']
    assert saved['max_candidates'] == 16 and saved['closure_reason'] == checkpoint['event']['kind']
    xs = circuit['x_variables']
    offset = sum((chart[v] & 1) << i for i, v in enumerate(xs))
    active = 0
    for v in xs:
        active |= chart[v] >> 1
    image_basis = {}
    work = dict(projection_columns=0, coordinate_bit_tests=0, basis_xors=0,
                basis_xor_bits=0, image_xors=0, candidate_divisions=0,
                original_equation_terms=0, circuit_gate_evaluations=0)
    for parameter in range(active.bit_length()):
        if not active >> parameter & 1:
            continue
        row = sum(((chart[v] >> (parameter+1)) & 1) << i for i, v in enumerate(xs))
        work['projection_columns'] += 1
        work['coordinate_bit_tests'] += len(xs)
        while row:
            pivot = row.bit_length()-1
            if pivot not in image_basis:
                image_basis[pivot] = row
                break
            work['basis_xors'] += 1
            work['basis_xor_bits'] += max(row.bit_length(), image_basis[pivot].bit_length())
            row ^= image_basis[pivot]
    vectors = [image_basis[p] for p in sorted(image_basis)]
    assert saved['offset'] == offset and saved['image_basis'] == vectors
    assert saved['projection_dimension'] == len(vectors) and saved['candidate_bound'] == 1 << len(vectors)
    verified_assignments = []
    if (1 << len(vectors)) > 16:
        assert saved['status'] == 'resource_limit' and saved['reason'] == 'projected_candidates'
        assert 'candidates' not in saved and checkpoint['status'] == 'no_factor'
    else:
        images = [offset]
        for vector in vectors:
            work['image_xors'] += len(images)
            images += [value ^ vector for value in images]
        assert len(set(images)) == len(images) <= 16
        pairs, candidates = [], []
        for x in images:
            record = dict(first_factor=x)
            if not (2 <= x < N and x.bit_length() == alpha and x % 2):
                record['reason'] = 'first_factor_bounds'
            else:
                work['candidate_divisions'] += 1
                y, remainder = divmod(N, x)
                record.update(quotient=y, remainder=remainder)
                if remainder:
                    record['reason'] = 'not_divisor'
                elif not (2 <= y < N and y.bit_length() == circuit['beta'] and y % 2):
                    record['reason'] = 'second_factor_bounds'
                else:
                    assignment = simulate_direct(N, alpha, circuit['beta'], plan, x, y)
                    failures = [i for i, poly in enumerate(circuit['equations'])
                                if independent.evaluate(poly, assignment)]
                    parameter = sum(((assignment >> old) & 1) << i for i, old in enumerate(anchors))
                    assert reconstruct(chart, parameter) == assignment
                    assert all((row & (1 | (parameter << 1))).bit_count() % 2 == 0 for row in affine_rows)
                    work['circuit_gate_evaluations'] += circuit['variables']-alpha-circuit['beta']
                    work['original_equation_terms'] += sum(map(len, circuit['equations']))
                    record.update(reason='verified_pair' if not failures else 'original_equations',
                                  failed_equations=failures)
                    if not failures:
                        pairs.append([x, y])
                        verified_assignments.append(dict(assignment=assignment, source_parameter=parameter))
            candidates.append(record)
        assert saved['status'] == 'complete' and saved['count'] == len(pairs)
        assert saved['candidates'] == candidates and saved['factor_pairs'] == pairs
        assert checkpoint['status'] == ('factor_found' if pairs else 'no_factor')
    assert work == saved['work']
    n, original_v = N.bit_length(), circuit['variables']
    source_terms = sum(map(len, circuit['equations']))
    gates = original_v-alpha-circuit['beta']
    reserve = 4*max(1, V)*alpha*(alpha+1)+16*(8*n*n+8*max(1, original_v)*(gates+source_terms+n+1))
    expected_plan = dict(library_bit_bound=reserve, library_xor_bound=max(1,V)*alpha+16,
                         chart_xor_bound=len(source_chart)*len(affine_rows), max_candidates=16)
    assert checkpoint['plan'] == expected_plan
    return dict(projected_rank=len(vectors), divisions=work['candidate_divisions'],
                factor_found=checkpoint['status'] == 'factor_found', assignments=verified_assignments,
                chart_xors=actual_chart_xors, chart_xor_bits=actual_chart_bits,
                library_xors=work['basis_xors']+work['image_xors'], reserved_bits=reserve,
                original_term_checks=work['original_equation_terms'])


def audit_trial(trial, trace):
    public = trial['public_parameters']
    N, alpha, beta, seed = (public[k] for k in ('N', 'alpha', 'beta', 'tree_seed'))
    assert public['presentation'] == 'direct' and trial['no_factors_supplied']
    construction = verify_plan(alpha, beta, seed, trial['construction_plan'])
    circuit = independent.direct_circuit(N, alpha, beta, trial['construction_plan'])
    assert circuit['equations'] == [tuple(g) for g in trial['circuit']['equations']]
    assert circuit['variables'] == trial['circuit']['variables']
    assert len(trial['circuit']['gates']) == circuit['variables']-alpha-beta
    circuit.update(N=N, alpha=alpha, beta=beta)
    prefix = independent.verify_prefix(circuit, trial['prefix'])
    chart, anchors = independent.dense_chart(prefix.pop('expressions'))
    assert chart == trial['source_chart'] and anchors == trial['source_anchors']
    assert len(anchors) == trial['initial_full_dimension']
    checkpoints = trial['checkpoints']
    assert checkpoints and checkpoints[0]['event'] == dict(kind='baseline', affine_basis_ids=[])
    assert checkpoints[0]['affine_rows'] == []
    worklist_audit = None
    if 'worklist' in trial:
        residual = sorted({independent.substitute(poly, chart) for poly in circuit['equations']}-{()})
        assert residual == [tuple(g) for g in trial['residual_rebuild']['residual']]
        worklist_audit = audit_worklist(trial['worklist'], trace, residual)
        core = worklist_audit['runtime']
        assert core is not None
        assert len(checkpoints)-1 == len(core['affine_insertions'])
        for index, (checkpoint, event) in enumerate(zip(checkpoints[1:], core['affine_insertions']), 1):
            row_id = event['row_id']
            ids = [i for i in core['queue_ids'] if i <= row_id and core['rows'][i].bit_length() <= len(anchors)+1]
            expected = dict(kind='new_affine', basis_id=row_id, affine_basis_ids=ids,
                            attempt_index=event['attempt_index'], queue_position=event['queue_position'],
                            checkpoint_index=index)
            assert checkpoint['event'] == expected
            assert checkpoint['affine_rows'] == [core['rows'][i] for i in ids]
        assert trial['worklist']['work']['affine_triggers'] == len(checkpoints)-1
    else:
        assert trace is None and len(checkpoints) == 1
    audited_checkpoints = []
    assignments = []
    for index, checkpoint in enumerate(checkpoints):
        checked = verify_readout(circuit, trial['construction_plan'], chart, anchors,
                                 checkpoint['affine_rows'], checkpoint)
        assert not any(row['factor_found'] for row in audited_checkpoints)
        for item in checked.pop('assignments'):
            if worklist_audit is not None:
                core = worklist_audit['runtime']
                max_id = checkpoint['event']['basis_id']
                for identifier in core['queue_ids']:
                    if identifier <= max_id:
                        poly = independent.decoded(core['rows'][identifier], trace['final_columns'])
                        assert independent.evaluate(poly, item['source_parameter']) == 0
            assignments.append(item)
        audited_checkpoints.append(checked)
    found = [i for i, result in enumerate(audited_checkpoints) if result['factor_found']]
    assert len(found) <= 1
    assert trial['baseline_success'] == (found == [0])
    assert trial['new_success'] == (bool(found) and found[0] > 0)
    assert (trial['status'] == 'factor_found') == bool(found)
    assert trial['factor_pairs'] == [pair for cp in checkpoints for pair in cp['readout'].get('factor_pairs', [])]
    if found:
        assert found[0] == len(checkpoints)-1
        if found[0] == 0:
            assert trial['reason'] == 'baseline_readout' and 'worklist' not in trial
        else:
            assert trial['worklist']['status'] == 'factor_found'
            assert trial['reason'] == 'verified_early_readout'
            assert trial['worklist']['stop_event'] == checkpoints[-1]['event']
    else:
        assert trial['status'] == 'inconclusive'
        assert trial['worklist']['status'] == 'resource_limit'
    total = dict(calls=len(checkpoints),
                 chart_xors=sum(cp['chart_xors'] for cp in audited_checkpoints),
                 chart_xor_bits=sum(cp['chart_xor_bits'] for cp in audited_checkpoints),
                 library_basis_and_image_xors=sum(cp['library_xors'] for cp in audited_checkpoints),
                 reserved_library_bits=sum(cp['reserved_bits'] for cp in audited_checkpoints),
                 bit_work=sum(cp['chart_xor_bits']+cp['reserved_bits'] for cp in audited_checkpoints))
    assert total == trial['readout_work']
    assert len(checkpoints) <= len(anchors)+1
    limits = trial['caps']['readout']
    assert total['calls'] <= limits['max_calls']
    assert total['chart_xors']+total['library_basis_and_image_xors'] <= limits['max_xors']
    assert total['bit_work'] <= limits['max_bit_work']
    return dict(public_parameters=public, status=trial['status'], reason=trial['reason'],
                baseline_success=trial['baseline_success'], new_success=trial['new_success'],
                construction=construction, prefix=prefix,
                worklist=None if worklist_audit is None else worklist_audit['statistics'],
                checkpoints=audited_checkpoints, checked_factor_pairs=trial['factor_pairs'],
                verified_full_assignments=assignments,
                readout_cost_bound_checked=True, exact_trigger_sequence_checked=True)


def reordered_saturation(variables, equations, reverse_cubics):
    low = independent.columns(variables, 2)
    cubics = [term for term in independent.columns(variables, 3) if term.bit_count() == 3]
    cols = low+(list(reversed(cubics)) if reverse_cubics else cubics)
    index = {term: i for i, term in enumerate(cols)}
    space = independent.row_basis(independent.encoded(poly, index) for poly in equations)
    ranks = [len(space)]
    for _ in range(len(low)+1):
        generated = list(space.values())
        for row in space.values():
            poly = independent.decoded(row, cols)
            generated.extend(independent.encoded(independent.multiply_variable(poly, i), index)
                             for i in range(variables))
        full = independent.row_basis(generated)
        new = {p: row for p, row in full.items() if p < len(low)}
        ranks.append(len(new))
        assert all(independent.member(row, new) for row in space.values())
        if independent.same_span(list(space.values()), list(new.values())):
            return list(new.values()), ranks
        space = new
    raise AssertionError('strict-rank bound exceeded')


def audit_small(saved):
    equalities = []
    for record in saved['equalities']:
        result = record['result']
        checked = audit_worklist(result, result['proof_trace'], record['equations'])
        assert result['status'] == 'queue_exhausted'
        actual = [row['row'] for row in result['low_degree_rows']]
        comparisons = []
        for reversed_order in (False, True):
            rows, ranks = reordered_saturation(record['variables'], record['equations'], reversed_order)
            assert independent.same_span(actual, rows)
            comparisons.append(dict(reversed_cubic_order=reversed_order, ranks=ranks,
                                    exact_same_quadratic_space=True))
        points = [point for point in range(1 << record['variables'])
                  if all(independent.evaluate(poly, point) == 0 for poly in record['equations'])]
        assert all(independent.evaluate(poly, point) == 0
                   for poly in checked['runtime']['low_polynomials'] for point in points)
        equalities.append(dict(name=record['name'], trace=checked['statistics'],
                               full_universe_comparisons=comparisons, literal_solutions=len(points)))
    resources = []
    for record in saved['resources']:
        result = record['result']
        checked = audit_worklist(result, result['proof_trace'], [(3,4),(6,1),(5,2)])
        assert result['status'] == 'resource_limit' and not result['complete_fixed_point']
        resources.append(dict(overrides=record['overrides'], reason=result['reason'], audit=checked['statistics']))
    constant = saved['constant_one_control']
    checked = audit_worklist(constant, constant['proof_trace'], [(0,)])
    assert constant['status'] == 'contradiction' and constant['work']['affine_triggers'] == 0
    assert checked['runtime']['rows'] == [1] and not constant['complete_fixed_point']
    return dict(equalities=equalities, resources=resources,
                constant_one_shortcut=dict(certified=True, callback_calls=0,
                                           queue_exhaustion_not_claimed=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=HERE/'results/early-quadratic-family-checks.json')
    parser.add_argument('--output', type=Path, default=HERE/'results/early-quadratic-family-audit.json')
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    assert data['schema'] == 'early-quadratic-family-v1'
    assert data['grid_status'] == 'complete' and data['all_declared_trials_retained']
    assert data['completed_trials'] == len(data['trials']) == 16
    assert sha256((HERE/'early_quadratic_family.py').read_bytes()).hexdigest() == data['source_sha256']
    for name, expected in data['dependencies'].items():
        assert sha256((HERE/name).read_bytes()).hexdigest() == expected
    expected_public = [(N, 6+i//2, 6+i//2, seed) for i,N in enumerate(DECLARED_N) for seed in (None,0)]
    actual = [(row['public_parameters']['N'],row['public_parameters']['alpha'],
               row['public_parameters']['beta'],row['public_parameters']['tree_seed']) for row in data['trials']]
    assert actual == expected_public
    records, proof_bindings = [], []
    for i, trial in enumerate(data['trials']):
        print('Auditing declared trial', i, trial['public_parameters']['N'], trial['public_parameters']['tree_seed'], flush=True)
        trace = None
        if 'worklist' in trial:
            descriptor = trial['worklist']['proof_artifact']
            path = args.input.parent/descriptor['directory']/descriptor['filename']
            assert path.stat().st_size == descriptor['compressed_bytes'] <= 64 << 20
            assert sha256(path.read_bytes()).hexdigest() == descriptor['sha256']
            with gzip.open(path, 'rb') as stream:
                raw = stream.read((512 << 20)+1)
            assert len(raw) <= 512 << 20, 'fixed auditor uncompressed-certificate cap'
            trace = json.loads(raw)
            proof_bindings.append(dict(filename=descriptor['filename'], sha256=descriptor['sha256'],
                                       compressed_bytes=descriptor['compressed_bytes'], uncompressed_bytes=len(raw)))
            del raw
        answer = audit_trial(trial, trace)
        records.append(answer)
        print('Certified', i, answer['status'],answer['reason'], flush=True)
        del trace
    bounded = audit_small(data['small_checks'])
    # Certification data enters only after every public inference/readout audit.
    fixture_path = HERE/data['fixture']['path']
    assert sha256(fixture_path.read_bytes()).hexdigest() == data['fixture']['sha256']
    fixture = json.loads(fixture_path.read_text())
    assert sha256((HERE/'build_quadratic_family_inputs.py').read_bytes()).hexdigest() == fixture['source_sha256']
    certificates = verify_fixture(fixture)
    for record, declared in zip(records, [f for f in fixture['records'] for _ in range(2)]):
        cert = declared['certification']
        if record['status'] == 'factor_found':
            assert sorted(record['checked_factor_pairs']) == [[cert['p'],cert['q']],[cert['q'],cert['p']]]
    large = independent.large_descriptor_controls()
    for record in large:
        record.update(scope='Descriptor only: raw direct circuit, no prefix or dynamic saturation execution.',
                      required_initial_dynamic_columns=record['quadratic_columns'],
                      maximum_possible_dynamic_columns=record['cubic_columns'],
                      dynamic_saved_columns_not_predicted=True)
    worklists = [record['worklist'] for record in records if record['worklist'] is not None]
    summary = dict(trials=16, baseline_factors=sum(row['baseline_success'] for row in records),
                   new_early_factors=sum(row['new_success'] for row in records),
                   inconclusive_trials=sum(row['status']=='inconclusive' for row in records),
                   audited_worklist_traces=len(worklists),
                   certified_rows=sum(row['certified_rows'] for row in worklists),
                   elimination_edges=sum(row['elimination_edges'] for row in worklists),
                   checked_cubic_appends=sum(row['checked_append_records'] for row in worklists),
                   actual_queue_fixed_points=sum(row['queue_fixed_point_checked'] for row in worklists),
                   exact_readout_checkpoints=sum(len(row['checkpoints']) for row in records),
                   candidate_divisions=sum(cp['divisions'] for row in records for cp in row['checkpoints']),
                   original_equation_term_checks=sum(cp['original_term_checks'] for row in records for cp in row['checkpoints']),
                   seeded_plan_random_words=sum(row['construction']['random_words'] for row in records),
                   prefix_rounds=sum(row['prefix']['rounds'] for row in records),
                   generic_fixedpoint_controls=len(bounded['equalities']),
                   static_cubic_order_comparisons=2*len(bounded['equalities']),
                   resource_controls=len(bounded['resources']), descriptor_only_large_inputs=2)
    result = dict(schema='early-quadratic-family-audit-v1', all_passed=True,
                  auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  independent_library_sha256=sha256(Path(independent.__file__).read_bytes()).hexdigest(),
                  producer_source_sha256=data['source_sha256'],
                  producer_result_sha256=sha256(args.input.read_bytes()).hexdigest(),
                  fixture_sha256=data['fixture']['sha256'], proofs=proof_bindings,
                  trials=records, small_checks=bounded, diagnostic_fixture=certificates,
                  large_descriptors=large, summary=summary,
                  no_producer_imports=True,
                  scope='Independent bounded certificate audit; early factors and caps are not queue-fixed-point claims.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(summary,sort_keys=True))


if __name__ == '__main__':
    main()
