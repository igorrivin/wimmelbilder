#!/usr/bin/env python3
"""Capped persistent cubic worklist for the least retained-quadratic fixed point.

No previous rows are changed. Every newly inserted low pivot is queued once.
Successful insertions have acyclic initial/product/XOR certificates; a
complete result means the queue was exhausted, not that factoring is solved.
"""

import argparse
import gzip
from hashlib import sha256
import io
from itertools import combinations
import json
from math import comb
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as baseline
import case_split_examples as examples
import iterated_case_pool as previous


CAPS = dict(max_variables=43, max_columns=13288, max_generated_rows=50000,
            max_term_visits=10000000, max_xors=20000000,
            max_bit_work=1000000000000, max_logical_bits=500000000)
PRIOR = 'results/batched-case-pool-checks.json'
CANDIDATE_CAP = 16


class Limit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(generated_rows=0, input_term_visits=0, product_term_visits=0,
                         coefficient_xors=0, proof_xors=0, coefficient_xor_bits=0,
                         proof_xor_bits=0, auxiliary_bits=0, bit_work=0,
                         pivot_tests=0, successful_insertions=0,
                         queued_low_rows=0, processed_low_rows=0, hash_bytes=0,
                         peak_logical_bits=0)

    def bits(self, count, field='auxiliary_bits'):
        if self.work['bit_work']+count > self.caps['max_bit_work']:
            raise Limit('bit_work')
        self.work[field] += count
        self.work['bit_work'] += count

    def term(self, kind):
        if self.work['input_term_visits']+self.work['product_term_visits'] >= self.caps['max_term_visits']:
            raise Limit('term_visits')
        self.work[kind+'_term_visits'] += 1

    def xor(self, a, b, kind):
        if self.work['coefficient_xors']+self.work['proof_xors'] >= self.caps['max_xors']:
            raise Limit('xors')
        self.bits(max(1, a.bit_length(), b.bit_length()), kind+'_xor_bits')
        self.work[kind+'_xors'] += 1
        return a ^ b


def column_masks(variables):
    return sorted((sum(1 << i for i in subset)
                   for degree in range(min(variables, 3)+1)
                   for subset in combinations(range(variables), degree)),
                  key=lambda term: (term.bit_count(), term))


def saturate_quadratics(variables, equations, *, caps=None):
    limits = dict(CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown cap')
        limits.update(caps)
    if type(variables) is not int or variables < 0:
        raise ValueError('nonnegative variable count required')
    if any(type(value) is not int or value < 0 for value in limits.values()):
        raise ValueError('nonnegative integer caps required')
    if not isinstance(equations, (list, tuple)) or any(not isinstance(g, (list, tuple)) for g in equations):
        raise ValueError('explicit polynomial lists required')
    meter = Meter(limits)
    plan, generators, columns = None, [], []
    rows, proofs, attempts, queue, basis = [], [], [], [], {}
    cursor, current = 0, None

    def result(status, reason):
        low = [dict(id=i, row=rows[i], pivot=proofs[i]['pivot']) for i in queue]
        affine = [dict(id=i, affine_row=rows[i]) for i in queue
                  if proofs[i]['degree'] <= 1]
        return dict(status=status, reason=reason, variables=variables, caps=limits,
                    plan=plan, work=meter.work, initial_space='span of normalized input generators',
                    normalized_generators=[list(g) for g in generators],
                    basis_rank=len(rows), low_degree_rank=len(queue), affine_rank=len(affine),
                    low_degree_rows=low, affine_rows=affine,
                    queue_position=cursor, queue_ids=list(queue),
                    fixed_point_certified_by_producer=status == 'complete',
                    proof_trace=dict(basis_records=proofs, attempts=attempts,
                                     unfinished_attempt=current,
                                     row_hash_encoding='fixed-width little-endian bytes; width=ceil(C3/8)',
                                     column_order='degree, then numeric monomial mask'))

    if variables > limits['max_variables']:
        return result('resource_limit', 'variables')
    C = sum(comb(variables, d) for d in range(min(3, variables)+1))
    C2 = sum(comb(variables, d) for d in range(min(2, variables)+1))
    if C > limits['max_columns']:
        return result('resource_limit', 'columns')
    raw_terms = sum(len(g) for g in equations)
    if raw_terms > limits['max_term_visits'] or len(equations) > limits['max_generated_rows']:
        return result('resource_limit', 'source_size')
    index_width = max(1, C.bit_length())
    counter_width = max(1, max(limits.values()).bit_length())
    source_bits = 2*raw_terms*max(1, variables)
    column_bits = C*(max(1, variables)+index_width)
    # Each completed attempt stores every work delta except the peak; allow
    # two extra counter slots as well as origin/outcome labels. One interrupted
    # attempt's before/after counters fit the separate pending-row allowance.
    attempt_bits = limits['max_generated_rows']*(3*index_width+(len(meter.work)+2)*counter_width+16)
    proof_metadata_bits = C*(256+4*index_width+max(1, variables.bit_length())+16)
    low_output_bits = C2*(C2+2*index_width)+C2*index_width
    other_bits = source_bits+column_bits+attempt_bits+proof_metadata_bits+low_output_bits
    maximum_bits = 2*(C+8)*C+other_bits
    plan = dict(columns=C, quadratic_columns=C2,
                source_insertions_bound=len(equations)+variables*C2,
                raw_source_terms=raw_terms, coefficient_and_proof_bit_bound=2*(C+8)*C,
                source_bit_bound=source_bits, column_index_bit_bound=column_bits,
                attempt_metadata_bit_bound=attempt_bits, proof_metadata_bit_bound=proof_metadata_bits,
                low_output_bit_bound=low_output_bits, logical_working_bit_bound=maximum_bits,
                full_column_universe=True)
    if maximum_bits > limits['max_logical_bits']:
        return result('resource_limit', 'logical_preflight')
    meter.work['peak_logical_bits'] = other_bits+16*C
    try:
        for g in equations:
            normalized = set()
            for term in g:
                if type(term) is not int or term < 0 or term.bit_length() > variables or term.bit_count() > 2:
                    raise ValueError('generator outside Boolean degree two')
                meter.term('input')
                meter.bits(3*max(1, variables))
                if term in normalized:
                    normalized.remove(term)
                else:
                    normalized.add(term)
            if normalized:
                value = tuple(sorted(normalized))
                if value not in generators:
                    generators.append(value)
        generators.sort()
        meter.bits(column_bits)
        columns = column_masks(variables)
        assert len(columns) == C and columns[:variables+1] == [0]+[1 << i for i in range(variables)]
        index = {monomial: i for i, monomial in enumerate(columns)}
        byte_width = (C+7)//8

        def run_row(origin, source_terms):
            nonlocal current
            if meter.work['generated_rows'] >= limits['max_generated_rows']:
                raise Limit('generated_rows')
            before = dict(meter.work)
            current = dict(origin=origin, stage='construct', before=before)
            meter.work['generated_rows'] += 1
            row = 0
            for term in source_terms:
                meter.term('product')
                meter.bits(max(1, variables)+index_width)
                at = index[term]
                meter.bits(at+1)
                row = meter.xor(row, 1 << at, 'coefficient')
            reduction = 0
            current['stage'] = 'reduce'
            while row:
                meter.work['pivot_tests'] += 1
                pivot = row.bit_length()-1
                if pivot not in basis:
                    logical = other_bits+2*(len(rows)+9)*C
                    if logical > limits['max_logical_bits']:
                        raise Limit('logical_growth')
                    meter.bits(8*byte_width)
                    digest = sha256(row.to_bytes(byte_width, 'little')).hexdigest()
                    meter.work['hash_bytes'] += byte_width
                    new_id = len(rows)
                    assert reduction.bit_length() <= new_id
                    entry = dict(id=new_id, pivot=pivot, degree=columns[pivot].bit_count(),
                                 origin=origin, reduction_mask_hex=format(reduction, 'x'), row_sha256=digest)
                    rows.append(row)
                    proofs.append(entry)
                    basis[pivot] = new_id
                    meter.work['successful_insertions'] += 1
                    meter.work['peak_logical_bits'] = max(meter.work['peak_logical_bits'], logical)
                    if entry['degree'] <= 2:
                        queue.append(new_id)
                        meter.work['queued_low_rows'] += 1
                    attempts.append(dict(origin=origin, outcome=new_id,
                        work_delta={key: meter.work[key]-before[key] for key in meter.work
                                    if key != 'peak_logical_bits'}))
                    current = None
                    return
                old_id = basis[pivot]
                assert not (reduction >> old_id & 1)
                row = meter.xor(row, rows[old_id], 'coefficient')
                meter.bits(old_id+1)
                reduction = meter.xor(reduction, 1 << old_id, 'proof')
            attempts.append(dict(origin=origin, outcome=None,
                work_delta={key: meter.work[key]-before[key] for key in meter.work
                            if key != 'peak_logical_bits'}))
            current = None

        for gi, g in enumerate(generators):
            run_row(dict(generator=gi), iter(g))
        initial_rank, initial_low_rank = len(rows), len(queue)
        plan.update(normalized_generators=len(generators), initial_basis_rank=initial_rank,
                    initial_low_rank=initial_low_rank,
                    normalized_source_insertions_bound=len(generators)+variables*C2)
        while cursor < len(queue):
            parent = queue[cursor]
            parent_row = rows[parent]
            assert proofs[parent]['degree'] <= 2
            for variable in range(variables):
                def product_terms():
                    bits = parent_row
                    while bits:
                        meter.bits(max(1, bits.bit_length())+variables)
                        bit = bits & -bits
                        term = columns[bit.bit_length()-1] | (1 << variable)
                        bits ^= bit
                        yield term
                run_row(dict(parent=parent, variable=variable), product_terms())
            cursor += 1
            meter.work['processed_low_rows'] += 1
        assert len(queue) <= C2 and len(rows) <= C
        assert meter.work['generated_rows'] == len(generators)+variables*len(queue)
        return result('complete', 'queue_exhausted')
    except Limit as exc:
        if current is not None:
            current['work_at_cap'] = dict(meter.work)
        return result('resource_limit', exc.reason)


def naive_repeated_L(variables, generators):
    """Independent tiny reference: reconstruct a fresh full matrix each round."""
    cols = column_masks(variables)
    index = {g: i for i, g in enumerate(cols)}
    C2 = sum(comb(variables, j) for j in range(min(2, variables)+1))
    def echelon(values):
        out = {}
        for value in values:
            while value:
                p = value.bit_length()-1
                if p in out:
                    value ^= out[p]
                else:
                    out[p] = value
                    break
        return out
    initial = []
    for g in generators:
        row = 0
        for term in g:
            row ^= 1 << index[term]
        initial.append(row)
    R = echelon(initial)
    ranks = [len(R)]
    for _ in range(C2+1):
        source = list(R.values())
        for row in R.values():
            for i in range(variables):
                product = 0
                for bit in range(C2):
                    if row >> bit & 1:
                        product ^= 1 << index[cols[bit] | (1 << i)]
                source.append(product)
        S = echelon(source)
        new = {p: row for p, row in S.items() if p < C2}
        ranks.append(len(new))
        if len(new) == len(R):
            return list(new.values()), ranks
        R = new
    raise AssertionError('finite dimension bound')


def affine_readout(circuit, chart, anchors, installed, saturation):
    budget = previous.Budget()
    budget.start('final_affine_elimination')
    meter = baseline.Meter(dict(baseline.DEFAULT_CAPS, **budget.closure_caps()))
    affine = [record['affine_row'] for record in saturation['affine_rows']]
    try:
        basis, inconsistent = baseline.affine_basis(affine, meter)
        local = baseline.apply_affine_basis([1 << (i+1) for i in range(len(anchors))], basis, meter)
        budget.consume(meter.work)
    except baseline.ResourceLimit as exc:
        budget.consume(meter.work)
        return dict(status='resource_limit', reason=exc.reason, budget=budget.record())
    if inconsistent:
        return dict(status='complete', reason='derived_contradiction', count=0, budget=budget.record())
    new_rows = [previous.lift_row(row, anchors) for row in affine]
    retained = installed+[g for g in new_rows if g not in installed]
    composition = previous.compose_refresh(chart, anchors, dict(expressions=local), retained, budget)
    if composition['status'] != 'complete':
        return dict(status='resource_limit', reason='composition', composition=composition, budget=budget.record())
    new_chart, new_anchors = composition['chart'], composition['anchors']
    readout = presentations.projected_divisor_readout(circuit,
        dict(expressions=new_chart, status=saturation['status'], reason=saturation['reason']),
        max_candidates=CANDIDATE_CAP)
    return dict(status='complete', reason='affine_chart_computed', budget=budget.record(),
                composition=composition, final_chart=new_chart, final_anchors=new_anchors,
                new_lifted_equations=[list(g) for g in new_rows],
                installed_equations=[list(g) for g in retained],
                original_full_dimension=len(anchors), final_full_dimension=len(new_anchors),
                before_projection=previous.projection(chart, circuit['x_variables']),
                after_projection=previous.projection(new_chart, circuit['x_variables']),
                readout=readout, readout_work_separately_charged=True)


def actual_control(record, artifact_hash):
    circuit, saved = record['circuit'], record['result']
    chart, anchors = saved['final_chart'], saved['final_anchors']
    installed = [tuple(g) for g in saved['installed_equations']]
    budget = previous.Budget()
    residual = previous.substitute_original([tuple(g) for g in circuit['equations']], installed,
                                            chart, budget, 'public_residual_rebuild')
    assert residual['status'] == 'complete'
    assert residual['residual'] == saved['rounds'][-1]['substitution']['residual']
    answer = saturate_quadratics(len(anchors), residual['residual'])
    readout = affine_readout(circuit, chart, anchors, installed, answer)
    # Diagnostic solutions are used only after saturation and readout finish.
    p = record['public_parameters']
    literal = presentations.literal_pairs(p['N'], p['alpha'], p['beta'], {})
    cols = column_masks(len(anchors))
    low_checks = original_checks = chart_checks = 0
    for x, y in literal:
        assignment = presentations.simulate(circuit, x, y)
        for g in circuit['equations']:
            assert not baseline.evaluate(g, assignment)
            original_checks += 1
        parameter = sum(((assignment >> v) & 1) << i for i, v in enumerate(anchors))
        assert previous.reconstruct(chart, parameter) == assignment
        chart_checks += 1
        for row in answer['low_degree_rows']:
            terms = [cols[i] for i in range(row['row'].bit_length()) if row['row'] >> i & 1]
            assert not baseline.evaluate(terms, parameter)
            low_checks += 1
        if 'final_chart' in readout:
            parameter2 = sum(((assignment >> v) & 1) << i for i, v in enumerate(readout['final_anchors']))
            assert previous.reconstruct(readout['final_chart'], parameter2) == assignment
            chart_checks += 1
    if readout.get('readout', {}).get('status') == 'complete':
        assert sorted(readout['readout']['factor_pairs']) == literal
    return dict(public_parameters=p, prior_artifact_sha256=artifact_hash,
                prior_public_acquisition_work=record['outer_budget']['used'],
                prior_public_construction_work=record['construction_work'],
                prior_public_construction_caps=record['construction_caps'],
                source_chart=chart, source_anchors=anchors,
                residual_rebuild=residual, residual_rebuild_budget=budget.record(),
                saturation=answer, affine_readout=readout, no_factors_supplied=True,
                post_result_diagnostics=dict(literal_pairs=literal, original_equation_checks=original_checks,
                                             retained_quadratic_checks=low_checks, chart_checks=chart_checks))


def checks():
    root = Path(__file__).parent
    prior_path = root/PRIOR
    prior = json.loads(prior_path.read_text())
    assert sha256((root/'batched_case_pool.py').read_bytes()).hexdigest() == prior['source_sha256']
    for name, digest in prior['dependencies'].items():
        assert sha256((root/name).read_bytes()).hexdigest() == digest
    assert [r['public_parameters']['tree_seed'] for r in prior['arithmetic_controls']] == [None, 0]
    actual = []
    for record in prior['arithmetic_controls']:
        print('Starting declared tree', record['public_parameters']['tree_seed'], flush=True)
        run = actual_control(record, sha256(prior_path.read_bytes()).hexdigest())
        actual.append(run)
        print('Completed tree', record['public_parameters']['tree_seed'],
              run['saturation']['status'], 'ranks', run['saturation']['basis_rank'],
              run['saturation']['low_degree_rank'], run['saturation']['affine_rank'], flush=True)
    tiny = []
    models = [(3, [(3, 4)], 'AND'), (3, [(3, 4), (6, 1), (5, 2)], 'three_products')]
    for k in (1, 2):
        names, eqs, _, _, _ = examples.family(k)
        models.append((len(names), eqs, f'correlations_{k}'))
    for v, eqs, label in models:
        result = saturate_quadratics(v, eqs)
        expected, ranks = naive_repeated_L(v, eqs)
        assert result['status'] == 'complete'
        assert examples.same_span([r['row'] for r in result['low_degree_rows']], expected)
        points = examples.literal_points(v, eqs)
        cols = column_masks(v)
        for row in result['low_degree_rows']:
            terms = [cols[i] for i in range(row['row'].bit_length()) if row['row'] >> i & 1]
            assert all(not baseline.evaluate(terms, point) for point in points)
        tiny.append(dict(label=label, variables=v, equations=[list(g) for g in eqs], result=result,
                         independent_iteration_ranks=ranks, exact_same_span=True, literal_solutions=len(points)))
    resources = []
    for name in CAPS:
        result = saturate_quadratics(3, [(3, 4), (6, 1), (5, 2)], caps={name: 0})
        assert result['status'] == 'resource_limit' and not result['fixed_point_certified_by_producer']
        resources.append(dict(overrides={name: 0}, result=result))
    return dict(schema='quadratic-saturation-v1', source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={name: sha256((root/name).read_bytes()).hexdigest() for name in
                              ('adder_presentations.py', 'boolean_linear_closure.py', 'case_split_examples.py',
                               'iterated_case_pool.py', 'batched_case_pool.py')},
                prior_artifact=dict(path=PRIOR, sha256=sha256(prior_path.read_bytes()).hexdigest()),
                caps=CAPS, actual_controls=actual, tiny_controls=tiny, resource_records=resources,
                summary=dict(actual=[dict(tree_seed=r['public_parameters']['tree_seed'],
                    status=r['saturation']['status'], reason=r['saturation']['reason'],
                    cubic_rank=r['saturation']['basis_rank'], quadratic_rank=r['saturation']['low_degree_rank'],
                    affine_rank=r['saturation']['affine_rank'], work=r['saturation']['work'],
                    readout_status=r['affine_readout'].get('readout', {}).get('status'),
                    projected_rank=r['affine_readout'].get('after_projection', {}).get('rank'),
                    factor_pairs=r['affine_readout'].get('readout', {}).get('factor_pairs', [])) for r in actual],
                    tiny_equalities=len(tiny), resource_checks=len(resources)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--proof-output', type=Path, required=True)
    args = parser.parse_args()
    result = checks()
    traces = [record['saturation'].pop('proof_trace') for record in result['actual_controls']]
    args.proof_output.parent.mkdir(parents=True, exist_ok=True)
    # Stream JSON through gzip: do not allocate a second full uncompressed trace.
    with args.proof_output.open('wb') as raw:
        with gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding='utf-8') as text:
                json.dump(dict(schema='quadratic-saturation-proofs-v1', traces=traces), text,
                          sort_keys=True, separators=(',', ':'))
    proof_hash = sha256(args.proof_output.read_bytes()).hexdigest()
    result['proof_artifact'] = dict(path=args.proof_output.name, sha256=proof_hash,
                                   compressed_bytes=args.proof_output.stat().st_size,
                                   encoding='gzip UTF-8 JSON', deterministic_gzip_mtime=0)
    for i, record in enumerate(result['actual_controls']):
        record['saturation']['proof_trace_reference'] = dict(artifact='proof_artifact', trace_index=i)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
