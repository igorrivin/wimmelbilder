#!/usr/bin/env python3
"""Independent finite certificates for Boolean quadratic saturation.

This auditor never imports the saturation producer. Dense operations below
are bounded certificate replays; the 2048/4096-bit records are count-only.
"""

import argparse
import gzip
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

sys.set_int_max_str_digits(1000000)


HERE = Path(__file__).resolve().parent


def parity(terms):
    answer = set()
    for term in terms:
        if term in answer:
            answer.remove(term)
        else:
            answer.add(term)
    return tuple(sorted(answer))


def columns(variables, degree):
    return sorted((sum(1 << i for i in subset)
                   for d in range(min(variables, degree)+1)
                   for subset in combinations(range(variables), d)),
                  key=lambda term: (term.bit_count(), term))


def encoded(poly, index):
    value = 0
    for term in poly:
        value ^= 1 << index[term]
    return value


def decoded(row, cols):
    terms = []
    while row:
        bit = row & -row
        terms.append(cols[bit.bit_length()-1])
        row ^= bit
    return tuple(sorted(terms))


def multiply_variable(poly, variable):
    return parity(term | (1 << variable) for term in poly)


def row_basis(rows):
    pivots = {}
    for row in rows:
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return pivots


def remainder(row, pivots):
    for pivot in sorted(pivots, reverse=True):
        if row >> pivot & 1:
            row ^= pivots[pivot]
    return row


def member(row, pivots):
    while row:
        pivot = row.bit_length()-1
        if pivot not in pivots:
            return False
        row ^= pivots[pivot]
    return True


def same_span(left, right):
    a, b = row_basis(left), row_basis(right)
    return len(a) == len(b) and all(remainder(row, b) == 0 for row in a.values())


def naive_L(variables, quadratics):
    cols = columns(variables, 3)
    index = {term: i for i, term in enumerate(cols)}
    original = [encoded(poly, index) for poly in quadratics]
    generated = original + [encoded(multiply_variable(poly, i), index)
                            for poly in quadratics for i in range(variables)]
    echelon = row_basis(generated)
    low = [decoded(row, cols) for pivot, row in echelon.items()
           if cols[pivot].bit_count() <= 2]
    return low, len(generated), len(echelon)


def naive_saturation(variables, generators):
    assert variables <= 7, 'independent repeated-L diagnostic cap'
    cols = columns(variables, 2)
    index = {term: i for i, term in enumerate(cols)}
    initial = row_basis(encoded(poly, index) for poly in generators)
    space = [decoded(row, cols) for row in initial.values()]
    ranks, generated = [len(space)], 0
    for _ in range(len(cols)+1):
        new, rows, _ = naive_L(variables, space)
        generated += rows
        old_rows = [encoded(poly, index) for poly in space]
        new_rows = [encoded(poly, index) for poly in new]
        assert all(remainder(row, row_basis(new_rows)) == 0 for row in old_rows)
        ranks.append(len(new))
        if same_span(old_rows, new_rows):
            return dict(polynomials=new, ranks=ranks, generated_rows=generated)
        assert len(new) > len(space)
        space = new
    raise AssertionError('finite strict-rank termination failed')


def polynomial_product(left, right):
    return parity(a | b for a in left for b in right)


def affine_polynomial(expression):
    terms = [0] if expression & 1 else []
    variables = expression >> 1
    while variables:
        bit = variables & -variables
        terms.append(bit)
        variables ^= bit
    return tuple(terms)


def substitute(poly, expressions):
    answer = ()
    for term in poly:
        product = (0,)
        while term:
            bit = term & -term
            product = polynomial_product(product, affine_polynomial(expressions[bit.bit_length()-1]))
            term ^= bit
        answer = parity((*answer, *product))
    return answer


def affine_row(poly):
    assert all(term.bit_count() <= 1 for term in poly)
    return sum((term << 1) if term else 1 for term in poly)


def direct_circuit(N, alpha, beta, plan):
    """Build equations independently from a retained public token schedule."""
    assert alpha+beta in (N.bit_length(), N.bit_length()+1)
    variables = alpha+beta
    xs, ys = list(range(alpha)), list(range(alpha, alpha+beta))
    equations = [parity((0, 1 << v)) for v in (xs[0], ys[0], xs[-1], ys[-1])]
    wires = {}
    pending = [[] for _ in range(alpha+beta+1)]
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            token = f'p{i}_{j}'
            wires[token] = variables
            equations.append(parity((1 << variables, (1 << x) | (1 << y))))
            pending[i+j].append(token)
            variables += 1
    for event in plan['events']:
        k = event['column']
        if event['kind'] == 'output':
            expected = pending[k][0] if pending[k] else None
            assert len(pending[k]) <= 1 and event['wire'] == expected
            if expected is not None:
                equations.append(parity((1 << wires[expected], *((0,) if N >> k & 1 else ()))))
            else:
                assert N >> k & 1 == 0
            continue
        selected = event['inputs']
        assert len(set(selected)) == len(selected)
        assert len(selected) == (3 if event['kind'] == 'full' else 2)
        for token in selected:
            assert token in pending[k]
            pending[k].remove(token)
        operands = [wires[token] for token in selected]
        output, carry = variables, variables+1
        variables += 2
        equations.append(parity([1 << output]+[1 << x for x in operands]))
        equations.append(parity([1 << carry]+[(1 << x) | (1 << y)
                                             for x, y in combinations(operands, 2)]))
        for token, wire in ((event['sum'], output), (event['carry'], carry)):
            assert token not in wires
            wires[token] = wire
        pending[k].append(event['sum'])
        pending[k+1].append(event['carry'])
    return dict(variables=variables, equations=equations, x_variables=xs, y_variables=ys)


def verify_prefix(circuit, prefix):
    """Recheck every acquired affine row against its actual generating space."""
    V = circuit['variables']
    expressions = [1 << (i+1) for i in range(V)]
    checked_rows = 0
    for record in prefix['rounds']:
        residual = sorted({substitute(poly, expressions) for poly in circuit['equations']}-{()})
        free_mask = 0
        for expression in expressions:
            free_mask |= expression >> 1
        free = [i for i in range(V) if free_mask >> i & 1]
        assert free == record['free_variables']
        assert len(residual) == record['substituted_equations']
        raw = json.dumps(residual, sort_keys=True, separators=(',', ':')).encode()
        assert sha256(raw).hexdigest() == record['substituted_digest']
        if record['phase'] == 'direct_affine':
            available = [affine_row(poly) for poly in residual if all(t.bit_count() <= 1 for t in poly)]
            assert same_span(available, record['affine_rows'])
        else:
            assert record['phase'] == 'macaulay' and prefix['degree'] == 2
            cols = sorted((sum(1 << i for i in sub)
                           for degree in range(3) for sub in combinations(free, degree)),
                          key=lambda t: (t.bit_count(), t))
            index = {term: i for i, term in enumerate(cols)}
            generated = []
            for poly in residual:
                degree = max(t.bit_count() for t in poly)
                for size in range(3-degree):
                    for subset in combinations(free, size):
                        mask = sum(1 << i for i in subset)
                        generated.append(encoded(parity(t | mask for t in poly), index))
            basis = row_basis(generated)
            available = [affine_row(decoded(row, cols)) for pivot, row in basis.items()
                         if cols[pivot].bit_count() <= 1]
            assert same_span(available, record['affine_rows'])
        affine = row_basis(record['affine_rows'])
        assert len(affine) == record['affine_rank'] and 0 not in affine
        expressions = [remainder(expression, affine) for expression in expressions]
        checked_rows += len(record['affine_rows'])
    assert expressions == prefix['expressions']
    return dict(rounds=len(prefix['rounds']), certified_affine_rows=checked_rows,
                expressions=expressions)


def dense_chart(expressions):
    union = 0
    for expression in expressions:
        union |= expression >> 1
    active = [i for i in range(union.bit_length()) if union >> i & 1]
    converted = []
    for expression in expressions:
        converted.append((expression & 1) | sum(((expression >> (old+1)) & 1) << (i+1)
                                              for i, old in enumerate(active)))
    return converted, active


def nullspace(rows, width):
    pivots = row_basis(rows)
    vectors = []
    for free in range(width):
        if free in pivots:
            continue
        vector = 1 << free
        for pivot in sorted(pivots):
            if (pivots[pivot] & vector).bit_count() % 2:
                vector ^= 1 << pivot
        assert all((row & vector).bit_count() % 2 == 0 for row in rows)
        vectors.append(vector)
    return vectors


def intersection(a, b, width):
    return nullspace(nullspace(a, width)+nullspace(b, width), width)


def branch_affines(V, equations, selector, value):
    cols = columns(V, 2)
    index = {term: i for i, term in enumerate(cols)}
    rows = []
    for poly in equations:
        degree = max((t.bit_count() for t in poly), default=0)
        for multiplier in columns(V, 2-degree):
            rows.append(encoded(parity(t | multiplier for t in poly), index))
    pin = parity((*selector, *((0,) if value else ())))
    for multiplier in columns(V, 1):
        rows.append(encoded(parity(t | multiplier for t in pin), index))
    echelon = row_basis(rows)
    affine = [affine_row(decoded(row, cols)) for pivot, row in echelon.items()
              if cols[pivot].bit_count() <= 1]
    return affine, len(echelon)


def verify_public_acquisition(record):
    parameters = record['public_parameters']
    circuit = direct_circuit(parameters['N'], parameters['alpha'], parameters['beta'],
                             record['construction_plan'])
    assert circuit['variables'] == record['circuit']['variables']
    assert circuit['equations'] == [tuple(g) for g in record['circuit']['equations']]
    stats = verify_prefix(circuit, record['prefix'])
    chart, anchors = dense_chart(stats.pop('expressions'))
    installed = []
    stats.update(case_rounds=0, branch_spaces=0, common_spaces=0, refresh_rounds=0,
                 refresh_affine_rows=0)
    for step in record['result']['rounds']:
        assert chart == step['chart_before'] and anchors == step['anchors_before']
        residual = sorted({substitute(poly, chart) for poly in circuit['equations']}-{()})
        assert residual == [tuple(poly) for poly in step['substitution']['residual']]
        assert all(substitute(poly, chart) == () for poly in installed)
        common_rows = []
        for batch in step['pool']['batches']:
            saved = batch['result']
            assert saved['status'] == 'complete'
            merged_rows = []
            for split in saved['splits']:
                branches = []
                for branch in split['branches']:
                    actual, rank = branch_affines(len(anchors), residual, split['selector'], branch['value'])
                    assert same_span(actual, branch['affine_rows']) and rank == branch['rank']
                    branches.append(actual)
                    stats['branch_spaces'] += 1
                merged = intersection(*branches, len(anchors)+1)
                assert same_span(merged, split['merged_affine_rows'])
                merged_rows.extend(merged)
                stats['common_spaces'] += 1
            assert same_span(merged_rows, saved['pooled_affine_rows'])
            common_rows.extend(merged_rows)
        rows = step['pool']['pooled_affine_rows']
        assert same_span(common_rows, rows)
        stats['case_rounds'] += 1
        if not rows:
            continue
        lifted = [tuple(sorted(([0] if row & 1 else [])+
                               [1 << old for i, old in enumerate(anchors) if row >> (i+1) & 1]))
                  for row in rows]
        assert lifted == [tuple(g) for g in step['lifted_equations']]
        installed.extend(poly for poly in lifted if poly not in installed)
        refresh_system = dict(variables=len(anchors),
                              equations=residual+[affine_polynomial(row) for row in rows])
        refreshed = verify_prefix(refresh_system, step['refresh'])
        stats['refresh_rounds'] += refreshed['rounds']
        stats['refresh_affine_rows'] += refreshed['certified_affine_rows']
        local, active = dense_chart(refreshed['expressions'])
        chart = [affine_row(substitute(affine_polynomial(expression), local)) for expression in chart]
        anchors = [anchors[i] for i in active]
        assert chart == step['chart_after'] and anchors == step['anchors_after']
        assert all(substitute(poly, chart) == () for poly in installed)
    assert chart == record['result']['final_chart'] and anchors == record['result']['final_anchors']
    assert installed == [tuple(g) for g in record['result']['installed_equations']]
    residual = sorted({substitute(poly, chart) for poly in circuit['equations']}-{()})
    return dict(stats=stats, circuit=circuit, chart=chart, anchors=anchors,
                installed=installed, residual=residual)


def verify_trace(result, trace, raw_equations):
    V = result['variables']
    records, attempts = trace['basis_records'], trace['attempts']
    normalized = sorted({parity(poly) for poly in raw_equations}-{()})
    if result['plan'] is None or not records and not attempts:
        assert result['status'] == 'resource_limit'
        assert not result['fixed_point_certified_by_producer']
        assert not result['low_degree_rows']
        return dict(status=result['status'], certified_rows=0, fixed_point_checked=False)
    assert normalized == [tuple(poly) for poly in result['normalized_generators']]
    cols = columns(V, 3)
    index = {term: i for i, term in enumerate(cols)}
    C2 = sum(comb(V, d) for d in range(min(2, V)+1))
    assert len(cols) == result['plan']['columns']
    assert C2 == result['plan']['quadratic_columns']
    byte_width = (len(cols)+7)//8
    rows, pivots, queue = [], {}, []
    source_index = cursor = variable = 0
    reductions = origin_terms = 0
    for attempt in attempts:
        if source_index < len(normalized):
            origin = {'generator': source_index}
            source_index += 1
            polynomial = normalized[origin['generator']]
            raw_terms = polynomial
        else:
            assert cursor < len(queue)
            origin = {'parent': queue[cursor], 'variable': variable}
            raw_terms = tuple(t | (1 << variable) for t in decoded(rows[queue[cursor]], cols))
            polynomial = parity(raw_terms)
            variable += 1
            if variable == V:
                variable = 0
                cursor += 1
        assert attempt['origin'] == origin
        row = encoded(polynomial, index)
        mask = 0
        while row and row.bit_length()-1 in pivots:
            old = pivots[row.bit_length()-1]
            assert not (mask >> old & 1)
            mask |= 1 << old
            row ^= rows[old]
        origin_terms += len(raw_terms)
        reductions += mask.bit_count()
        assert attempt['work_delta']['generated_rows'] == 1
        assert attempt['work_delta']['coefficient_xors'] == len(raw_terms)+mask.bit_count()
        assert attempt['work_delta']['proof_xors'] == mask.bit_count()
        if row:
            identifier = len(rows)
            entry = records[identifier]
            pivot = row.bit_length()-1
            assert attempt['outcome'] == identifier == entry['id']
            assert entry['origin'] == origin
            assert int(entry['reduction_mask_hex'], 16) == mask and mask.bit_length() <= identifier
            assert entry['pivot'] == pivot and entry['degree'] == cols[pivot].bit_count()
            assert sha256(row.to_bytes(byte_width, 'little')).hexdigest() == entry['row_sha256']
            pivots[pivot] = identifier
            rows.append(row)
            if entry['degree'] <= 2:
                queue.append(identifier)
        else:
            assert attempt['outcome'] is None
    assert len(rows) == len(records) == result['basis_rank']
    assert queue == result['queue_ids'] and len(queue) == result['low_degree_rank'] <= C2
    assert cursor == result['queue_position']
    assert result['low_degree_rows'] == [dict(id=i, row=rows[i], pivot=records[i]['pivot']) for i in queue]
    affine = [dict(id=i, affine_row=rows[i]) for i in queue if rows[i].bit_length() <= V+1]
    assert affine == result['affine_rows'] and len(affine) == result['affine_rank']
    for identifier in queue:
        assert all(t.bit_count() <= 2 for t in decoded(rows[identifier], cols))
    full_basis = {pivot: rows[i] for pivot, i in pivots.items()}
    checked_products = 0
    if result['status'] == 'complete':
        assert result['fixed_point_certified_by_producer'] and trace['unfinished_attempt'] is None
        assert source_index == len(normalized) and cursor == len(queue) and variable == 0
        assert len(attempts) == len(normalized)+V*len(queue)
        for identifier in queue:
            polynomial = decoded(rows[identifier], cols)
            for i in range(V):
                product = encoded(multiply_variable(polynomial, i), index)
                assert member(product, full_basis)
                checked_products += 1
    else:
        assert result['status'] == 'resource_limit' and not result['fixed_point_certified_by_producer']
    work, caps = result['work'], result['caps']
    assert work['successful_insertions'] == len(rows)
    assert work['queued_low_rows'] == len(queue) and work['processed_low_rows'] == cursor
    assert work['coefficient_xors']+work['proof_xors'] <= caps['max_xors']
    assert work['bit_work'] == work['coefficient_xor_bits']+work['proof_xor_bits']+work['auxiliary_bits']
    assert work['bit_work'] <= caps['max_bit_work']
    assert work['generated_rows'] <= caps['max_generated_rows']
    assert work['peak_logical_bits'] <= caps['max_logical_bits']
    assert work['proof_xors'] >= reductions
    assert work['coefficient_xors'] >= origin_terms+reductions
    unfinished = trace['unfinished_attempt']
    if unfinished is not None:
        expected = ({'generator': source_index} if source_index < len(normalized) else
                    {'parent': queue[cursor], 'variable': variable})
        assert unfinished['origin'] == expected
        assert unfinished['work_at_cap'] == work
        for key, value in unfinished['before'].items():
            assert work[key] >= value
    else:
        assert work['generated_rows'] == len(attempts)
    if result['status'] == 'complete':
        assert work['proof_xors'] == reductions
        assert work['coefficient_xors'] == origin_terms+reductions
        assert work['product_term_visits'] == origin_terms
    return dict(status=result['status'], certified_rows=len(rows), attempted_rows=len(attempts),
                certified_elimination_edges=reductions, source_term_visits=origin_terms,
                quadratic_rows=len(queue), affine_rows=len(affine),
                terminal_variable_products=checked_products,
                fixed_point_checked=result['status'] == 'complete',
                polynomials=[decoded(rows[i], cols) for i in queue])


def projection(chart, observed):
    selected = [chart[i] for i in observed]
    width = max((e.bit_length()-1 for e in selected), default=0)
    directions = [sum(((e >> (j+1)) & 1) << i for i, e in enumerate(selected))
                  for j in range(width)]
    basis = list(row_basis(directions).values())
    return dict(rank=len(basis), origin=sum((e & 1) << i for i, e in enumerate(selected)),
                directions=basis, expressions=selected)


def evaluate(poly, assignment):
    return sum((assignment & term) == term for term in poly) % 2


def verify_affine_readout(record, acquisition, trace_check):
    saved = record['affine_readout']
    assert saved['status'] == 'complete' and saved['readout']['status'] == 'complete'
    sat = record['saturation']
    chart, anchors = acquisition['chart'], acquisition['anchors']
    affines = [entry['affine_row'] for entry in sat['affine_rows']]
    basis = row_basis(affines)
    assert 0 not in basis
    expressions = [remainder(1 << (i+1), basis) for i in range(len(anchors))]
    local, active = dense_chart(expressions)
    new_chart = [affine_row(substitute(affine_polynomial(e), local)) for e in chart]
    new_anchors = [anchors[i] for i in active]
    assert new_chart == saved['final_chart'] and new_anchors == saved['final_anchors']
    assert all(new_chart[old] == 1 << (i+1) for i, old in enumerate(new_anchors))
    xs = acquisition['circuit']['x_variables']
    before, after = projection(chart, xs), projection(new_chart, xs)
    for computed, reported in ((before, saved['before_projection']), (after, saved['after_projection'])):
        assert computed['rank'] == reported['rank'] and computed['origin'] == reported['origin']
        assert same_span(computed['directions'], reported['directions'])
    # Literal factors are obtained only now, after row and cover certification.
    params = record['public_parameters']
    N, a, b = params['N'], params['alpha'], params['beta']
    candidates = {after['origin']}
    assert after['rank'] <= 4
    for direction in after['directions']:
        candidates |= {candidate ^ direction for candidate in list(candidates)}
    assert len(candidates) == 1 << after['rank']
    pairs = sorted([x, N//x] for x in candidates if x > 1 and N % x == 0 and
                   x.bit_length() == a and (N//x).bit_length() == b)
    literal = [[x, N//x] for x in range(1 << (a-1), 1 << a)
               if x > 1 and N % x == 0 and (N//x).bit_length() == b]
    assert pairs == literal == saved['readout']['factor_pairs']
    assert pairs == record['post_result_diagnostics']['literal_pairs']
    # The affine cover still reconstructs every genuine full assignment.
    original = acquisition['circuit']
    original_constraints = original['equations']
    assert len(new_anchors) <= 4, 'bounded diagnostic reconstruction cap'
    full_checks = low_checks = 0
    certified_points = []
    for x, y in pairs:
        # There is only one remaining chart parameter in the actual controls.
        covered = False
        for parameter in range(1 << len(new_anchors)):
            packed = 1 | (parameter << 1)
            assignment = sum(((e & packed).bit_count() & 1) << i for i, e in enumerate(new_chart))
            got_x = sum(((assignment >> v) & 1) << i for i, v in enumerate(original['x_variables']))
            got_y = sum(((assignment >> v) & 1) << i for i, v in enumerate(original['y_variables']))
            if (got_x, got_y) != (x, y):
                continue
            assert all(evaluate(poly, assignment) == 0 for poly in original_constraints)
            full_checks += len(original_constraints)
            initial_parameter = sum(((assignment >> old) & 1) << i for i, old in enumerate(anchors))
            assert all(evaluate(poly, initial_parameter) == 0 for poly in trace_check['polynomials'])
            low_checks += len(trace_check['polynomials'])
            certified_points.append(dict(original_assignment=assignment,
                                         source_chart_parameter=initial_parameter,
                                         final_chart_parameter=parameter))
            covered = True
        assert covered
    assert len(certified_points) == 2
    first, second = [point['source_chart_parameter'] for point in certified_points]
    difference = first ^ second
    assert difference != 0
    witness = (difference & -difference).bit_length()-1
    evaluation = [[1, 1], [(first >> witness) & 1, (second >> witness) & 1]]
    assert evaluation[1][0] ^ evaluation[1][1] == 1
    ambient = sum(comb(len(anchors), d) for d in range(min(2, len(anchors))+1))
    assert len(trace_check['polynomials']) == sat['low_degree_rank'] == ambient-2
    semantic = dict(certified=True, source='public affine projection/divisor readout and original-equation recheck',
                    quadratic_ambient_dimension=ambient, certified_independent_row_rank=ambient-2,
                    reconstructed_points=certified_points, differing_coordinate=witness,
                    evaluation_rank_witness=evaluation, evaluation_rank=2,
                    conclusion='R equals the quadratic evaluation kernel of the two points; therefore L(R)=R.',
                    producer_queue_status_unchanged=sat['status'],
                    does_not_assert_queue_exhaustion=True)
    return dict(initial_projection_rank=before['rank'], final_projection_rank=after['rank'],
                final_chart_dimension=len(new_anchors), candidate_divisions=len(candidates),
                checked_factor_pairs=pairs, original_equation_checks=full_checks,
                diagnostic_quadratic_evaluations=low_checks,
                two_point_semantic_fixed_point=semantic,
                saturation_status_preserved=sat['status'])


def count_shape(alpha, beta):
    # Only O(alpha+beta) counters: no wire lists, polynomial columns or rows.
    incoming = 0
    full = half = outputs = 0
    for column in range(alpha+beta+1):
        partials = max(0, min(alpha-1, column)-max(0, column-beta+1)+1)
        tokens = partials+incoming
        if not tokens:
            incoming = 0
            continue
        outputs += 1
        f = (tokens-1)//2
        h = (tokens-1)%2
        full += f
        half += h
        incoming = f+h
    assert incoming == 0
    V = alpha+beta+alpha*beta+2*(full+half)
    return dict(alpha=alpha, beta=beta, partials=alpha*beta,
                full_adders=full, half_adders=half, output_pins=outputs,
                direct_variables=V, expanded_variables=alpha+beta+alpha*beta+5*full+2*half)


def large_descriptor_controls():
    controls = []
    for n in (2048, 4096):
        a = b = n//2
        shape = count_shape(a, b)
        V = shape['direct_variables']
        assert shape['full_adders'] == a*a-2*a
        assert shape['half_adders'] == a and V == 3*a*a
        C2 = sum(comb(V, i) for i in range(3))
        C3 = sum(comb(V, i) for i in range(4))
        I = V-a-b+4+shape['output_pins']
        insertion_bound = I+V*C2
        controls.append(dict(input_bits=n, length_class=[a, b], shape=shape,
                             original_equation_bound_no_extra_pins=I,
                             quadratic_columns=C2, cubic_columns=C3,
                             insertion_bound=insertion_bound,
                             dense_basis_bit_bound=C3*C3,
                             retained_quadratic_bit_bound=C2*C2,
                             elementary_coefficient_bit_bound=insertion_bound*C3*C3,
                             conservative_index_multiplier=max(1, C3.bit_length()),
                             allocated_polynomial_columns=0, attempted_saturation=False,
                             scope='Count-only actual F2 direct-circuit descriptor; no residue-window substitution or closure claim.'))
    return controls


def verify_saturation(saved, proof, prior):
    assert saved['schema'] == 'quadratic-saturation-v1'
    assert proof['schema'] == 'quadratic-saturation-proofs-v1'
    assert len(saved['actual_controls']) == len(proof['traces']) == len(prior['arithmetic_controls']) == 2
    actual = []
    for i, (current, old) in enumerate(zip(saved['actual_controls'], prior['arithmetic_controls'])):
        print('Auditing public chart and trace', i, flush=True)
        acquisition = verify_public_acquisition(old)
        assert acquisition['chart'] == current['source_chart']
        assert acquisition['anchors'] == current['source_anchors']
        assert current['saturation']['variables'] == len(acquisition['anchors'])
        assert acquisition['residual'] == [tuple(g) for g in current['residual_rebuild']['residual']]
        trace = verify_trace(current['saturation'], proof['traces'][i], acquisition['residual'])
        readout = verify_affine_readout(current, acquisition, trace)
        trace.pop('polynomials')
        actual.append(dict(public_parameters=current['public_parameters'],
                           public_acquisition=acquisition['stats'], trace=trace, readout=readout))
        print('Certified', i, trace['status'], trace['certified_rows'],
              trace['terminal_variable_products'], flush=True)
    tiny = []
    for row in saved['tiny_controls']:
        result = row['result']
        checked = verify_trace(result, result['proof_trace'], row['equations'])
        naive = naive_saturation(row['variables'], row['equations'])
        cols = columns(row['variables'], 2)
        index = {term: i for i, term in enumerate(cols)}
        left = [encoded(poly, index) for poly in checked['polynomials']]
        right = [encoded(poly, index) for poly in naive['polynomials']]
        assert same_span(left, right)
        points = [point for point in range(1 << row['variables'])
                  if all(evaluate(poly, point) == 0 for poly in row['equations'])]
        assert len(points) == row['literal_solutions']
        assert all(evaluate(poly, point) == 0 for poly in checked['polynomials'] for point in points)
        checked.pop('polynomials')
        tiny.append(dict(label=row['label'], trace=checked, independent_ranks=naive['ranks'],
                         independent_generated_rows=naive['generated_rows'],
                         literal_solutions=len(points), exact_same_span=True))
    resources = []
    for record in saved['resource_records']:
        result = record['result']
        checked = verify_trace(result, result['proof_trace'], [(3, 4), (6, 1), (5, 2)])
        assert result['status'] == 'resource_limit' and not checked['fixed_point_checked']
        resources.append(dict(overrides=record['overrides'], reason=result['reason'], audit=checked))
    large = large_descriptor_controls()
    for control in large:
        control['producer_variable_cap'] = saved['caps']['max_variables']
        control['producer_cubic_column_cap'] = saved['caps']['max_columns']
        control['producer_preflight_failure'] = 'variables'
        assert control['shape']['direct_variables'] > saved['caps']['max_variables']
        assert control['cubic_columns'] > saved['caps']['max_columns']
    return dict(schema='quadratic-saturation-audit-v1', all_passed=True,
                actual_controls=actual, tiny_controls=tiny, resource_controls=resources,
                large_descriptors=large,
                summary=dict(actual_traces=len(actual),
                             actual_certified_rows=sum(row['trace']['certified_rows'] for row in actual),
                             actual_elimination_edges=sum(row['trace']['certified_elimination_edges'] for row in actual),
                             actual_fixed_points=sum(row['trace']['fixed_point_checked'] for row in actual),
                             actual_semantic_fixed_points=sum(row['readout']['two_point_semantic_fixed_point']['certified'] for row in actual),
                             actual_capped_partial_spaces=sum(row['trace']['status'] == 'resource_limit' for row in actual),
                             actual_terminal_product_checks=sum(row['trace']['terminal_variable_products'] for row in actual),
                             initial_prefix_rounds=sum(row['public_acquisition']['rounds'] for row in actual),
                             prior_case_branch_spaces=sum(row['public_acquisition']['branch_spaces'] for row in actual),
                             prior_case_common_spaces=sum(row['public_acquisition']['common_spaces'] for row in actual),
                             prior_refresh_rounds=sum(row['public_acquisition']['refresh_rounds'] for row in actual),
                             naive_saturation_comparisons=len(tiny), resource_controls=len(resources),
                             descriptor_only_large_inputs=len(large)),
                scope='Independent certificates and bounded fixed-point tests; no completeness, asymptotic useful-rank or large execution claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=HERE/'results/quadratic-saturation-checks.json')
    parser.add_argument('--output', type=Path, default=HERE/'results/quadratic-saturation-audit.json')
    args = parser.parse_args()
    saved = json.loads(args.input.read_text())
    source = HERE/'quadratic_saturation.py'
    assert sha256(source.read_bytes()).hexdigest() == saved['source_sha256']
    for filename, expected in saved['dependencies'].items():
        assert sha256((HERE/filename).read_bytes()).hexdigest() == expected
    prior_path = HERE/saved['prior_artifact']['path']
    assert sha256(prior_path.read_bytes()).hexdigest() == saved['prior_artifact']['sha256']
    prior = json.loads(prior_path.read_text())
    assert sha256((HERE/'batched_case_pool.py').read_bytes()).hexdigest() == prior['source_sha256']
    for filename, expected in prior['dependencies'].items():
        assert sha256((HERE/filename).read_bytes()).hexdigest() == expected
    proof_path = args.input.parent/saved['proof_artifact']['path']
    assert proof_path.stat().st_size == saved['proof_artifact']['compressed_bytes']
    assert proof_path.stat().st_size <= 32 << 20
    assert sha256(proof_path.read_bytes()).hexdigest() == saved['proof_artifact']['sha256']
    with gzip.open(proof_path, 'rb') as stream:
        data = stream.read((128 << 20)+1)
    assert len(data) <= 128 << 20, 'auditor uncompressed certificate cap'
    proof = json.loads(data)
    result = verify_saturation(saved, proof, prior)
    result.update(auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  producer_source_sha256=saved['source_sha256'],
                  producer_result_sha256=sha256(args.input.read_bytes()).hexdigest(),
                  proof_artifact_sha256=saved['proof_artifact']['sha256'],
                  prior_artifact_sha256=saved['prior_artifact']['sha256'],
                  proof_uncompressed_bytes=len(data), no_producer_imports=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
