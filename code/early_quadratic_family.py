#!/usr/bin/env python3
"""Fresh direct multipliers, append-only cubic columns, and early checked readout.

The sixteen public inputs and all budgets are fixed before execution.  A
factor exit, an exhausted worklist, and a cap exit remain distinct.
"""

import argparse
import gzip
from hashlib import sha256
import io
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

import adder_presentations as presentations
import boolean_linear_closure as baseline
import case_split_examples as examples
import iterated_case_pool as previous
import quadratic_saturation as frozen


MODELS = [(1517, 6, 6), (2257, 6, 6), (4757, 7, 7), (8509, 7, 7),
          (17947, 8, 8), (32881, 8, 8), (67591, 9, 9), (130813, 9, 9)]
TREES = [None, 0]
PLAN_CAPS = dict(max_total_bits=18, max_plan_steps=100000, max_sampling_words=4096)
PREFIX_CAPS = dict(baseline.DEFAULT_CAPS, max_input_bits=18, max_variables=300,
                   max_equations=2000, max_degree=2, max_rounds=300,
                   max_columns=10000, max_generated_rows=20000,
                   max_matrix_bits=100000000, max_term_operations=2000000,
                   max_bitset_xors=2000000, max_xor_bit_work=1000000000,
                   max_polynomial_terms=100000, max_candidate_checks=2)
CAPS = dict(max_variables=128, max_columns=100000, max_generated_rows=200000,
            max_term_visits=10000000, max_xors=20000000,
            max_bit_work=1000000000000, max_logical_bits=2000000000)
READOUT_CAPS = dict(max_calls=129, max_candidates=16, max_xors=2000000,
                    max_bit_work=10000000000)
FIXTURE = 'fixtures/quadratic-family-inputs.json'


class EarlyStop(Exception):
    def __init__(self, status, reason):
        self.status, self.reason = status, reason


def low_columns(v):
    return sorted((sum(1 << i for i in subset)
                   for d in range(min(v, 2)+1) for subset in combinations(range(v), d)),
                  key=lambda term: (term.bit_count(), term))


def active_worklist(variables, equations, on_affine=None, *, caps=None,
                    checkpoint_payload_bound=0):
    limits = dict(CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown cap')
        limits.update(caps)
    if type(variables) is not int or variables < 0:
        raise ValueError('nonnegative variables required')
    if any(type(value) is not int or value < 0 for value in limits.values()):
        raise ValueError('caps must be nonnegative integers')
    if not isinstance(equations, (list, tuple)) or any(not isinstance(g, (tuple, list)) for g in equations):
        raise ValueError('explicit polynomial input required')
    meter = frozen.Meter(limits)
    meter.work.update(appended_cubic_columns=0, affine_triggers=0)
    generators, columns, rows, proofs, attempts, additions, queue = [], [], [], [], [], [], []
    basis, index, cursor, current, stop_event = {}, {}, 0, None, None
    coefficient_payload = proof_payload = 0
    width = max(1, limits['max_columns'].bit_length(), limits['max_generated_rows'].bit_length())
    raw_terms = sum(map(len, equations))
    source_bits = 2*raw_terms*max(1, variables)
    C2 = sum(comb(variables, d) for d in range(min(2, variables)+1))
    plan = dict(initial_low_columns=C2,
                full_unallocated_cubic_columns=sum(comb(variables, d) for d in range(min(3, variables)+1)),
                initial_source_terms=raw_terms, source_bit_bound=source_bits,
                source_insertions_bound=len(equations)+variables*C2,
                checkpoint_payload_bound=checkpoint_payload_bound,
                within_cubic_order='first occurrence, append only')

    def storage(ncols=None, nrows=None, nattempts=None, nqueue=None, nadds=None, cp=None, pp=None):
        c = len(columns) if ncols is None else ncols
        r = len(rows) if nrows is None else nrows
        a = len(attempts)+(current is not None) if nattempts is None else nattempts
        q = len(queue) if nqueue is None else nqueue
        adds = len(additions) if nadds is None else nadds
        cb = coefficient_payload if cp is None else cp
        pb = proof_payload if pp is None else pp
        # Proof masks are actually retained as ASCII hexadecimal: count eight
        # bits per digit. Row values count their logical integer payload.
        bound = (source_bits+c*(variables+width)+cb+pb+r*1024+a*1024
                 +q*(C2+3*width)+adds*(variables+3*width)
                 +checkpoint_payload_bound+8*(c+r+variables+1)+8192)
        if bound > limits['max_logical_bits']:
            raise frozen.Limit('logical_growth')
        meter.work['peak_logical_bits'] = max(meter.work['peak_logical_bits'], bound)
        return bound

    def finish(status, reason):
        low = [dict(id=i, row=rows[i], pivot=proofs[i]['pivot']) for i in queue]
        affine = [dict(id=i, affine_row=rows[i]) for i in queue if proofs[i]['degree'] <= 1]
        return dict(status=status, reason=reason, variables=variables, caps=limits, plan=plan,
                    work=meter.work, normalized_generators=[list(g) for g in generators],
                    active_columns=len(columns), basis_rank=len(rows), low_degree_rank=len(queue),
                    affine_rank=len(affine), low_degree_rows=low, affine_rows=affine,
                    queue_position=cursor, queue_ids=list(queue), stop_event=stop_event,
                    complete_fixed_point=status == 'queue_exhausted',
                    proof_trace=dict(basis_records=proofs, attempts=attempts,
                                     column_additions=additions, final_columns=columns,
                                     unfinished_attempt=current,
                                     row_hash_encoding='minimal-width little-endian bytes, nonzero rows',
                                     initial_column_order='degree, then numeric monomial mask'))

    if variables > limits['max_variables']:
        return finish('resource_limit', 'variables')
    if C2 > limits['max_columns']:
        return finish('resource_limit', 'initial_columns')
    if raw_terms > limits['max_term_visits'] or len(equations) > limits['max_generated_rows']:
        return finish('resource_limit', 'source_size')
    try:
        storage(ncols=C2)
        for g in equations:
            terms = set()
            for term in g:
                if type(term) is not int or term < 0 or term.bit_length() > variables or term.bit_count() > 2:
                    raise ValueError('input outside Boolean degree two')
                meter.term('input')
                meter.bits(3*max(1, variables))
                if term in terms:
                    terms.remove(term)
                else:
                    terms.add(term)
            normalized = tuple(sorted(terms))
            if normalized and normalized not in generators:
                generators.append(normalized)
        generators.sort()
        meter.bits(C2*(variables+width))
        columns = low_columns(variables)
        index = {term: i for i, term in enumerate(columns)}
        assert len(columns) == C2 and columns[:variables+1] == [0]+[1 << i for i in range(variables)]

        def insert(origin, source_terms):
            nonlocal current, coefficient_payload, proof_payload, stop_event
            if meter.work['generated_rows'] >= limits['max_generated_rows']:
                raise frozen.Limit('generated_rows')
            storage(nattempts=len(attempts)+1)
            before = dict(meter.work)
            current = dict(origin=origin, stage='construct', before=before,
                           columns_before=len(columns), attempt_index=len(attempts))
            meter.work['generated_rows'] += 1
            row = 0
            for term in source_terms:
                meter.term('product')
                meter.bits(variables+width)
                if term not in index:
                    assert term.bit_count() == 3
                    if len(columns) >= limits['max_columns']:
                        raise frozen.Limit('active_columns')
                    storage(ncols=len(columns)+1, nadds=len(additions)+1)
                    meter.bits(variables+3*width)
                    at = len(columns)
                    index[term] = at
                    columns.append(term)
                    additions.append(dict(index=at, monomial=term, attempt_index=len(attempts)))
                    meter.work['appended_cubic_columns'] += 1
                at = index[term]
                meter.bits(at+1)
                row = meter.xor(row, 1 << at, 'coefficient')
            reduction = 0
            current['stage'] = 'reduce'
            while row:
                meter.work['pivot_tests'] += 1
                pivot = row.bit_length()-1
                if pivot not in basis:
                    row_id = len(rows)
                    degree = columns[pivot].bit_count()
                    mask_chars = max(1, (reduction.bit_length()+3)//4)
                    new_cp = coefficient_payload+max(1, row.bit_length())
                    new_pp = proof_payload+8*mask_chars
                    storage(nrows=row_id+1, nqueue=len(queue)+(degree <= 2), cp=new_cp, pp=new_pp)
                    byte_width = (row.bit_length()+7)//8
                    meter.bits(8*byte_width+8*mask_chars)
                    row_hash = sha256(row.to_bytes(byte_width, 'little')).hexdigest()
                    meter.work['hash_bytes'] += byte_width
                    assert reduction.bit_length() <= row_id
                    entry = dict(id=row_id, pivot=pivot, degree=degree,
                                 origin=origin, reduction_mask_hex=format(reduction, 'x'),
                                 row_sha256=row_hash, active_columns_at_insertion=len(columns))
                    rows.append(row); proofs.append(entry); basis[pivot] = row_id
                    coefficient_payload, proof_payload = new_cp, new_pp
                    meter.work['successful_insertions'] += 1
                    if degree <= 2:
                        queue.append(row_id)
                        meter.work['queued_low_rows'] += 1
                    attempts.append(dict(origin=origin, outcome=row_id,
                        columns_after=len(columns), work_delta={key: meter.work[key]-before[key]
                        for key in meter.work if key != 'peak_logical_bits'}))
                    current = None
                    if pivot == 0:
                        stop_event = dict(kind='constant_one', basis_id=row_id,
                                          attempt_index=len(attempts)-1, queue_position=cursor)
                        raise EarlyStop('contradiction', 'constant_one')
                    if degree == 1 and on_affine is not None:
                        ids = [i for i in queue if proofs[i]['degree'] == 1]
                        affine = [rows[i] for i in ids]
                        event = dict(kind='new_affine', basis_id=row_id, affine_basis_ids=ids,
                                     attempt_index=len(attempts)-1, queue_position=cursor)
                        meter.work['affine_triggers'] += 1
                        callback = on_affine(affine, event)
                        event['checkpoint_index'] = callback['checkpoint_index']
                        if callback['status'] == 'factor_found':
                            stop_event = event
                            raise EarlyStop('factor_found', 'verified_early_readout')
                        if callback['status'] == 'resource_limit':
                            stop_event = event
                            raise EarlyStop('resource_limit', 'readout_budget')
                    return
                old = basis[pivot]
                assert not (reduction >> old & 1)
                row = meter.xor(row, rows[old], 'coefficient')
                meter.bits(old+1)
                reduction = meter.xor(reduction, 1 << old, 'proof')
            attempts.append(dict(origin=origin, outcome=None, columns_after=len(columns),
                work_delta={key: meter.work[key]-before[key] for key in meter.work if key != 'peak_logical_bits'}))
            current = None

        for gi, g in enumerate(generators):
            insert(dict(generator=gi), iter(g))
        plan['initial_basis_rank'] = len(rows)
        while cursor < len(queue):
            parent = queue[cursor]
            parent_row = rows[parent]
            for variable in range(variables):
                def products():
                    bits = parent_row
                    while bits:
                        meter.bits(max(1, bits.bit_length())+variables)
                        bit = bits & -bits
                        term = columns[bit.bit_length()-1] | (1 << variable)
                        bits ^= bit
                        yield term
                insert(dict(parent=parent, variable=variable), products())
            cursor += 1
            meter.work['processed_low_rows'] += 1
        assert len(queue) <= C2
        assert meter.work['generated_rows'] == len(generators)+variables*len(queue)
        return finish('queue_exhausted', 'least_quadratic_fixed_point')
    except EarlyStop as exc:
        return finish(exc.status, exc.reason)
    except frozen.Limit as exc:
        if current is not None:
            current['work_at_cap'] = dict(meter.work)
        return finish('resource_limit', exc.reason)


class Readouts:
    def __init__(self, circuit, source_chart, source_anchors):
        self.circuit, self.chart, self.anchors = circuit, source_chart, source_anchors
        self.records = []
        self.work = dict(calls=0, chart_xors=0, chart_xor_bits=0,
                         library_basis_and_image_xors=0, reserved_library_bits=0, bit_work=0)

    def checkpoint(self, affine_rows, event):
        checkpoint_index = len(self.records)
        v, alpha, n = len(self.anchors), self.circuit['alpha'], self.circuit['N'].bit_length()
        original_v = self.circuit['variables']
        source_terms = sum(map(len, self.circuit['equations']))
        gates = len(self.circuit['gates'])
        reserve = (4*max(1, v)*alpha*(alpha+1)
                   +16*(8*n*n+8*max(1, original_v)*(gates+source_terms+n+1)))
        xor_reserve = max(1, v)*alpha+16
        chart_reserve = len(self.chart)*len(affine_rows)
        plan = dict(library_bit_bound=reserve, library_xor_bound=xor_reserve,
                    chart_xor_bound=chart_reserve, max_candidates=16)
        def capped(reason):
            self.records.append(dict(status='resource_limit', reason=reason, event=event,
                                     affine_rows=affine_rows, plan=plan))
            return dict(status='resource_limit', checkpoint_index=checkpoint_index)
        if self.work['calls'] >= READOUT_CAPS['max_calls']:
            return capped('calls')
        if (self.work['chart_xors']+self.work['library_basis_and_image_xors']+xor_reserve+chart_reserve
                > READOUT_CAPS['max_xors']):
            return capped('xor_reservation')
        if self.work['bit_work']+reserve+chart_reserve*(v+1) > READOUT_CAPS['max_bit_work']:
            return capped('bit_reservation')
        self.work['calls'] += 1
        chart, chart_xors, chart_bits = [], 0, 0
        for expression in self.chart:
            for row in sorted(affine_rows, key=int.bit_length, reverse=True):
                pivot = row.bit_length()-1
                assert pivot > 0
                if expression >> pivot & 1:
                    chart_bits += max(expression.bit_length(), row.bit_length())
                    expression ^= row
                    chart_xors += 1
            chart.append(expression)
        assert chart_xors <= chart_reserve and chart_bits <= chart_reserve*(v+1)
        readout = presentations.projected_divisor_readout(self.circuit,
            dict(expressions=chart, status='retained_chart', reason=event['kind']), max_candidates=16)
        library_xors = readout['work']['basis_xors']+readout['work']['image_xors']
        assert library_xors <= xor_reserve
        self.work['chart_xors'] += chart_xors
        self.work['chart_xor_bits'] += chart_bits
        self.work['library_basis_and_image_xors'] += library_xors
        self.work['reserved_library_bits'] += reserve
        self.work['bit_work'] += chart_bits+reserve
        found = readout['status'] == 'complete' and bool(readout['factor_pairs'])
        self.records.append(dict(status='factor_found' if found else 'no_factor', event=event,
            affine_rows=list(affine_rows), chart=chart, readout=readout, plan=plan,
            chart_xors=chart_xors, chart_xor_bits=chart_bits))
        return dict(status='factor_found' if found else 'continue', checkpoint_index=checkpoint_index)


def public_trial(N, alpha, beta, tree_seed):
    public = dict(N=N, alpha=alpha, beta=beta, tree_seed=tree_seed, presentation='direct')
    plan = presentations.compression_plan(alpha, beta, tree_seed, **PLAN_CAPS)
    if plan['status'] != 'complete':
        return dict(public_parameters=public, status='inconclusive', reason='plan_cap', construction_plan=plan)
    circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan, caps=PREFIX_CAPS)
    if circuit['status'] != 'built':
        return dict(public_parameters=public, status='inconclusive', reason='build_cap',
                    construction_plan=plan, circuit=circuit)
    prefix = baseline.linear_closure(circuit['variables'], circuit['equations'], degree=2, caps=PREFIX_CAPS)
    common = dict(public_parameters=public, construction_plan=plan, circuit=circuit,
                  construction_work=circuit['build_work'], prefix=prefix,
                  no_factors_supplied=True, caps=dict(plan=PLAN_CAPS, prefix=PREFIX_CAPS,
                                                   worklist=CAPS, readout=READOUT_CAPS))
    if 'expressions' not in prefix:
        return dict(common, status='inconclusive', reason='no_prefix_chart')
    chart, anchors = previous.chart_from_prefix(prefix)
    readouts = Readouts(circuit, chart, anchors)
    first = readouts.checkpoint([], dict(kind='baseline', affine_basis_ids=[]))
    common.update(source_chart=chart, source_anchors=anchors, initial_full_dimension=len(anchors))
    def finish(status, reason, **more):
        pairs = [pair for record in readouts.records for pair in record.get('readout', {}).get('factor_pairs', [])]
        return dict(common, status=status, reason=reason, checkpoints=readouts.records,
                    readout_work=readouts.work, factor_pairs=pairs, **more)
    if first['status'] == 'factor_found':
        return finish('factor_found', 'baseline_readout', baseline_success=True, new_success=False)
    if first['status'] == 'resource_limit':
        return finish('inconclusive', 'baseline_readout_budget', baseline_success=False, new_success=False)
    if prefix['status'] == 'resource_limit':
        return finish('inconclusive', 'prefix_cap', baseline_success=False, new_success=False)
    if prefix['status'] == 'complete':
        return finish('complete_no_factor', 'prefix_complete', baseline_success=False, new_success=False)
    rebuild_meter = baseline.Meter(PREFIX_CAPS)
    try:
        residual = sorted({baseline.substitute_equation(g, chart, rebuild_meter)
                           for g in circuit['equations']}-{()})
    except baseline.ResourceLimit as exc:
        return finish('inconclusive', 'residual_rebuild_cap', baseline_success=False, new_success=False,
                      residual_rebuild=dict(status='resource_limit', reason=exc.reason, work=rebuild_meter.work))
    rebuild = dict(status='complete', residual=[list(g) for g in residual], work=rebuild_meter.work)
    # Reserve every possible checkpoint's new chart, affine IDs/rows, bounded
    # sixteen-candidate records and fixed original-circuit metadata.
    checkpoint_payload = (len(anchors)+1)*(len(chart)*(len(anchors)+1)
                          +2*(len(anchors)+1)**2+16*(4*N.bit_length()+1024)+4096)
    worklist = active_worklist(len(anchors), residual, readouts.checkpoint,
                              checkpoint_payload_bound=checkpoint_payload)
    status = worklist['status']
    return finish('factor_found' if status == 'factor_found' else
                  ('contradiction' if status == 'contradiction' else 'inconclusive'),
                  worklist['reason'], baseline_success=False, new_success=status == 'factor_found',
                  residual_rebuild=rebuild, worklist=worklist)


def small_checks():
    records = []
    models = [(3, [(3, 4)], 'AND'), (3, [(3, 4), (6, 1), (5, 2)], 'three_products')]
    for k in (1, 2):
        names, equations, _, _, _ = examples.family(k)
        models.append((len(names), equations, f'correlations_{k}'))
    for v, equations, name in models:
        answer = active_worklist(v, equations)
        expected, ranks = frozen.naive_repeated_L(v, equations)
        assert answer['status'] == 'queue_exhausted'
        # Low columns have the same canonical ordering in both computations.
        assert examples.same_span([r['row'] for r in answer['low_degree_rows']], expected)
        records.append(dict(name=name, variables=v, equations=[list(g) for g in equations],
                            result=answer, independent_ranks=ranks, exact_same_space=True))
    resources = []
    for name in CAPS:
        answer = active_worklist(3, [(3, 4), (6, 1), (5, 2)], caps={name: 0})
        assert answer['status'] == 'resource_limit' and not answer['complete_fixed_point']
        resources.append(dict(overrides={name: 0}, result=answer))
    contradiction = active_worklist(1, [(0,)])
    assert contradiction['status'] == 'contradiction' and contradiction['work']['affine_triggers'] == 0
    return dict(equalities=records, resources=resources, constant_one_control=contradiction)


def write_trace(path, trace):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding='utf-8') as stream:
                json.dump(trace, stream, sort_keys=True, separators=(',', ':'))
    return dict(filename=path.name, sha256=sha256(path.read_bytes()).hexdigest(),
                compressed_bytes=path.stat().st_size, encoding='gzip UTF-8 JSON', mtime=0)


def diagnostic_checks(trial, fixture_record):
    # Called only after the public trial returns; certificates are not inputs
    # to public_trial or its checkpoint callback.
    cert = fixture_record['certification']
    pairs = [[cert['p'], cert['q']], [cert['q'], cert['p']]]
    assert cert['p']*cert['q'] == trial['public_parameters']['N']
    result = dict(fixture_pairs=pairs, original_equation_checks=0, chart_checks=0,
                  retained_row_checks=0)
    if 'circuit' not in trial or trial['circuit'].get('status') != 'built':
        return result
    circuit = trial['circuit']
    for x, y in pairs:
        assignment = presentations.simulate(circuit, x, y)
        for g in circuit['equations']:
            assert not baseline.evaluate(g, assignment)
            result['original_equation_checks'] += 1
        if 'source_chart' not in trial:
            continue
        parameter = sum(((assignment >> v) & 1) << i for i, v in enumerate(trial['source_anchors']))
        for checkpoint in trial['checkpoints']:
            if 'chart' in checkpoint:
                assert previous.reconstruct(checkpoint['chart'], parameter) == assignment
                result['chart_checks'] += 1
        worklist = trial.get('worklist')
        if worklist:
            cols = worklist['proof_trace']['final_columns']
            for row in worklist['low_degree_rows']:
                terms = [cols[i] for i in range(row['row'].bit_length()) if row['row'] >> i & 1]
                assert not baseline.evaluate(terms, parameter)
                result['retained_row_checks'] += 1
    if trial['status'] == 'factor_found':
        assert sorted(trial['factor_pairs']) == sorted(pairs)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--proof-directory', type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).parent
    fixture_path = root/FIXTURE
    fixture = json.loads(fixture_path.read_text())
    assert [(r['N'], r['alpha'], r['beta']) for r in fixture['records']] == MODELS
    assert all(r['tree_seeds'] == TREES for r in fixture['records'])
    bounded = small_checks()
    trials = []
    result = dict(schema='early-quadratic-family-v1', source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  dependencies={name: sha256((root/name).read_bytes()).hexdigest() for name in
                      ('adder_presentations.py', 'boolean_linear_closure.py', 'case_split_examples.py',
                       'iterated_case_pool.py', 'quadratic_saturation.py')},
                  python_version=sys.version.split()[0],
                  fixture=dict(path=FIXTURE, sha256=sha256(fixture_path.read_bytes()).hexdigest()),
                  declared_models=MODELS, trees=TREES,
                  caps=dict(plan=PLAN_CAPS, prefix=PREFIX_CAPS, worklist=CAPS, readout=READOUT_CAPS),
                  small_checks=bounded, trials=trials, grid_status='running')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for fixture_record in fixture['records']:
        N, alpha, beta = fixture_record['N'], fixture_record['alpha'], fixture_record['beta']
        for tree in TREES:
            print('Starting declared trial', len(trials), N, tree, flush=True)
            trial = public_trial(N, alpha, beta, tree)
            trial['post_result_diagnostics'] = diagnostic_checks(trial, fixture_record)
            if 'worklist' in trial:
                trace = trial['worklist'].pop('proof_trace')
                filename = f'trial-{len(trials):02d}-N{N}-tree-{tree if tree is not None else "lifo"}.json.gz'
                descriptor = write_trace(args.proof_directory/filename, trace)
                descriptor['directory'] = args.proof_directory.name
                trial['worklist']['proof_artifact'] = descriptor
            trials.append(trial)
            result['completed_trials'] = len(trials)
            result['summary'] = [dict(N=t['public_parameters']['N'], tree=t['public_parameters']['tree_seed'],
                status=t['status'], reason=t['reason'], baseline_success=t.get('baseline_success', False),
                new_success=t.get('new_success', False), initial_variables=t.get('initial_full_dimension'),
                checkpoints=len(t.get('checkpoints', [])), worklist_status=t.get('worklist', {}).get('status'),
                active_columns=t.get('worklist', {}).get('active_columns'),
                factor_pairs=t.get('factor_pairs', [])) for t in trials]
            args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
            print('Completed trial', len(trials)-1, trial['status'], trial['reason'], flush=True)
    result['grid_status'] = 'complete'
    result['all_declared_trials_retained'] = len(trials) == 16
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
