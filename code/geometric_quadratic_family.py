#!/usr/bin/env python3
"""Fixed 7/8 geometric coordinate refresh, with one aggregate inference budget.

Old implementations are imported read-only. Phase initial equations retain
all acquired low rows and every still-uninserted input generator.
"""
import argparse
from hashlib import sha256
from math import comb
import json
from pathlib import Path
import sys

import adder_presentations as presentations
import boolean_linear_closure as baseline
import case_split_examples as examples
import iterated_case_pool as previous
import quadratic_saturation as frozen
import early_quadratic_family as old

CAPS = dict(old.CAPS)
PREFIX_CAPS = dict(old.PREFIX_CAPS)
PLAN_CAPS = dict(old.PLAN_CAPS)
READOUT_CAPS = dict(old.READOUT_CAPS)
MODELS, TREES = list(old.MODELS), list(old.TREES)
FIXTURE = old.FIXTURE
MAX_PHASES = 129
EarlyStop = old.EarlyStop
low_columns = old.low_columns

def phase_worklist(variables, equations, on_affine=None, *, caps=None,
                   checkpoint_payload_bound=0, meter=None):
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
    meter = frozen.Meter(limits) if meter is None else meter
    meter.work.setdefault("appended_cubic_columns", 0)
    meter.work.setdefault("affine_triggers", 0)
    starting_work = dict(meter.work)
    generators, columns, rows, proofs, attempts, additions, queue = [], [], [], [], [], [], []
    basis, index, cursor, current, stop_event = {}, {}, 0, None, None
    coefficient_payload = proof_payload = 0
    width = max(1, limits['max_columns'].bit_length(), limits['max_generated_rows'].bit_length())
    record_bits = max(1024, (len(meter.work)+4)*max(1, max(limits.values()).bit_length())+3*width+64)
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
        bound = (source_bits+c*(variables+width)+cb+pb+r*1024+a*record_bits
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
                    work=dict(meter.work), phase_work={k: meter.work[k]-starting_work[k] for k in meter.work if k != "peak_logical_bits"},
                    history_payload_bound=(source_bits+len(columns)*(variables+width)+proof_payload
                        +len(rows)*1024+len(attempts)*record_bits+len(queue)*(C2+3*width)
                        +len(additions)*(variables+3*width)+8192),
                    initial_generators_processed=sum("generator" in a["origin"] for a in attempts),
                    normalized_generators=[list(g) for g in generators],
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
                        if callback['status'] == 'phase_restart':
                            stop_event = event
                            raise EarlyStop('phase_restart', 'geometric_affine_threshold')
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
        assert meter.work['generated_rows']-starting_work['generated_rows'] == len(generators)+variables*len(queue)
        return finish('queue_exhausted', 'least_quadratic_fixed_point')
    except EarlyStop as exc:
        return finish(exc.status, exc.reason)
    except frozen.Limit as exc:
        if current is not None:
            current['work_at_cap'] = dict(meter.work)
        return finish('resource_limit', exc.reason)


def baseline_remaining(meter):
    return dict(PREFIX_CAPS,
        max_term_operations=meter.caps['max_term_visits']-meter.work['input_term_visits']-meter.work['product_term_visits'],
        max_bitset_xors=meter.caps['max_xors']-meter.work['coefficient_xors']-meter.work['proof_xors'],
        max_xor_bit_work=meter.caps['max_bit_work']-meter.work['bit_work'])


def consume_transition(meter, work):
    terms, xors, bits = work['term_operations'], work['bitset_xors'], work['xor_bit_work']
    assert terms <= meter.caps['max_term_visits']-meter.work['input_term_visits']-meter.work['product_term_visits']
    assert xors <= meter.caps['max_xors']-meter.work['coefficient_xors']-meter.work['proof_xors']
    assert bits <= meter.caps['max_bit_work']-meter.work['bit_work']
    meter.work['product_term_visits'] += terms
    meter.work['coefficient_xors'] += xors
    meter.work['coefficient_xor_bits'] += bits
    meter.work['bit_work'] += bits
    meter.work['transition_term_visits'] += terms
    meter.work['transition_xors'] += xors
    meter.work['transition_bit_work'] += bits


def geometric_transition(chart, anchors, phase, meter, history_bits, checkpoint_bits):
    """Exact all-low-row substitution; do not install a partial transition."""
    v = len(anchors)
    before = dict(meter.work)
    rows = [r['affine_row'] for r in phase['affine_rows']]
    out = dict(source_variables=v, affine_rows=rows,
               processed_initial_generators=phase['initial_generators_processed'],
               source_initial_generators=len(phase['normalized_generators']),
               source_low_rows=len(phase['low_degree_rows']), substitutions=[], installed=False)
    fixed_payload = 4*(len(chart)+2*v+2)*(v+1)+65536
    retained_payload = 0

    def guard(extra=0):
        value = history_bits+checkpoint_bits+retained_payload+extra
        if value > meter.caps['max_logical_bits']:
            raise frozen.Limit('transition_history_payload')
        meter.work['peak_logical_bits'] = max(meter.work['peak_logical_bits'], value)

    def selected_bits(amount):
        meter.bits(amount)
        meter.work['transition_bit_work'] += amount

    def bxor(a, b):
        value = meter.xor(a, b, 'coefficient')
        meter.work['transition_xors'] += 1
        meter.work['transition_bit_work'] += max(1, a.bit_length(), b.bit_length())
        return value

    try:
        # A rejected reservation is not installed or added to retained history.
        out['attempted_fixed_payload_bound'] = fixed_payload
        guard(fixed_payload)
        retained_payload = fixed_payload
        selected_bits((v+1)**3)
        local_meter = baseline.Meter(baseline_remaining(meter))
        try:
            affine_basis, contradiction = baseline.affine_basis(rows, local_meter)
            assert not contradiction
            local = baseline.apply_affine_basis([1 << (i+1) for i in range(v)], affine_basis, local_meter)
        finally:
            consume_transition(meter, local_meter.work)
        active = baseline.active_variables(local)
        renamed = previous.local_chart(local, active)
        target_v = len(active)
        assert target_v == v-len(rows) and 8*target_v <= 7*v and target_v < v
        new_anchors = [anchors[i] for i in active]
        composed = []
        for expression in chart:
            value = expression & 1
            for i in baseline.active_variables([expression]):
                value = bxor(value, renamed[i])
            composed.append(value)
        assert all(composed[a] == 1 << (i+1) for i, a in enumerate(new_anchors))
        out.update(target_variables=target_v, local_map=renamed,
                   old_free_parameter_indices=active,
                   new_chart=composed, new_anchors=new_anchors)
        cols = low_columns(v)
        normalized = set()
        sources = [dict(basis_id=r['id'], encoded_row=r['row']) for r in phase['low_degree_rows']]
        processed = phase['initial_generators_processed']
        sources += [dict(pending_generator_index=i) for i in range(processed, len(phase['normalized_generators']))]
        assert len(sources) == len(phase['low_degree_rows'])+len(phase['normalized_generators'])-processed
        # Reserve two source/image working sets plus a pending output before
        # each substitution. Saved images receive an additional explicit charge.
        temporary_payload = 4*max(1, len(cols))*max(1, v)+8192
        for source in sources:
            guard(temporary_payload)
            if 'encoded_row' in source:
                bits = source['encoded_row']
                polynomial = []
                while bits:
                    meter.term('product'); meter.work['transition_term_visits'] += 1
                    selected_bits(max(1, bits.bit_length())+v)
                    bit = bits & -bits
                    polynomial.append(cols[bit.bit_length()-1])
                    bits ^= bit
                reference = dict(basis_id=source['basis_id'])
            else:
                index = source['pending_generator_index']
                polynomial = phase['normalized_generators'][index]
                reference = dict(pending_generator_index=index)
            local_meter = baseline.Meter(baseline_remaining(meter))
            try:
                image = baseline.substitute_equation(polynomial, renamed, local_meter)
            finally:
                consume_transition(meter, local_meter.work)
            additional = 2*len(image)*max(1, target_v)+256
            guard(temporary_payload+additional)
            retained_payload += additional
            out['substitutions'].append(dict(source=reference, image=list(image)))
            if image:
                normalized.add(tuple(image))
        out.update(status='complete', installed=True,
                   new_generators=[list(g) for g in sorted(normalized)],
                   retained_transition_payload_bound=retained_payload)
        meter.work['transition_count'] += 1
    except (frozen.Limit, baseline.ResourceLimit) as exc:
        out.update(status='resource_limit', reason=exc.reason,
                   retained_transition_payload_bound=retained_payload)
    out['work_delta'] = {k: meter.work[k]-before[k] for k in meter.work if k != 'peak_logical_bits'}
    return out


def run_geometric(equations, chart, anchors, readouts=None, *, proof_sink=None,
                  max_phases=MAX_PHASES, caps=None):
    limits = dict(CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown cap')
        limits.update(caps)
    if any(type(x) is not int or x < 0 for x in limits.values()):
        raise ValueError('caps must be nonnegative integers')
    meter = frozen.Meter(limits)
    meter.work.update(appended_cubic_columns=0, affine_triggers=0,
                      transition_term_visits=0, transition_xors=0,
                      transition_bit_work=0, transition_count=0)
    initial_v = len(anchors)
    # Same maximum original-chart/candidate history as the earlier algorithm.
    if readouts is not None:
        N = readouts.circuit['N']
        checkpoint_bits = (initial_v+1)*(len(chart)*(initial_v+1)+2*(initial_v+1)**2
                            +16*(4*N.bit_length()+1024)+4096)
    else:
        checkpoint_bits = (initial_v+1)*(len(chart)*(initial_v+1)+2*(initial_v+1)**2+8192)
    history_bits = len(chart)*(initial_v+1)+len(anchors)*max(1, len(chart).bit_length())
    phases, transitions, synthetic_checkpoints = [], [], []
    initial_chart, initial_anchors = list(chart), list(anchors)

    def finish(status, reason):
        return dict(status=status, reason=reason, caps=limits, max_phases=max_phases,
                    shrink_fraction=[7, 8], initial_chart=initial_chart, initial_anchors=initial_anchors,
                    initial_generators=[list(g) for g in initial_generators],
                    final_chart=chart, final_anchors=anchors, final_generators=equations,
                    phases=phases, transitions=transitions, aggregate_work=dict(meter.work),
                    retained_history_payload_bound=history_bits,
                    checkpoint_payload_bound=checkpoint_bits,
                    synthetic_checkpoints=synthetic_checkpoints,
                    no_budget_reset=True)

    initial_generators = [tuple(g) for g in equations]
    for phase_index in range(max_phases):
        v = len(anchors)
        phase_chart_payload = 4*(len(chart)*(v+1)+len(anchors)*max(1, len(chart).bit_length()))+8192
        if history_bits+checkpoint_bits+phase_chart_payload > limits['max_logical_bits']:
            return finish('resource_limit', 'phase_chart_payload')
        history_bits += phase_chart_payload
        meter.work['peak_logical_bits'] = max(meter.work['peak_logical_bits'], history_bits+checkpoint_bits)
        start_chart, start_anchors = list(chart), list(anchors)

        def callback(affine_rows, event):
            target_v = v-len(affine_rows)
            event.update(phase=phase_index, source_variables=v, remaining_variables=target_v,
                         restart_threshold=(7*v)//8)
            if readouts is not None:
                answer = readouts.checkpoint(affine_rows, event)
            else:
                synthetic_checkpoints.append(dict(event=event, affine_rows=list(affine_rows)))
                answer = dict(status='continue', checkpoint_index=len(synthetic_checkpoints)-1)
            if answer['status'] == 'continue' and 8*target_v <= 7*v:
                return dict(answer, status='phase_restart')
            return answer

        phase = phase_worklist(v, equations, callback, meter=meter, caps=limits,
                              checkpoint_payload_bound=checkpoint_bits+history_bits)
        phase_record = dict(index=phase_index, source_chart=start_chart, source_anchors=start_anchors,
                            history_before=history_bits, chart_payload_bound=phase_chart_payload, result=phase)
        phases.append(phase_record)
        history_bits += phase['history_payload_bound']
        if proof_sink is not None:
            phase['proof_artifact'] = proof_sink(phase.pop('proof_trace'), phase_index)
        if phase['status'] != 'phase_restart':
            return finish(phase['status'], phase['reason'])
        transition = geometric_transition(chart, anchors, phase, meter, history_bits, checkpoint_bits)
        transition['phase_index'] = phase_index
        transitions.append(transition)
        history_bits += transition['retained_transition_payload_bound']
        if transition['status'] != 'complete':
            return finish('resource_limit', 'transition_'+transition['reason'])
        chart, anchors, equations = transition['new_chart'], transition['new_anchors'], transition['new_generators']
        if readouts is not None:
            readouts.chart, readouts.anchors = chart, anchors
    return finish('resource_limit', 'phase_cap')


def public_trial(N, alpha, beta, tree_seed, *, proof_sink=None):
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
                  construction_work=circuit['build_work'], prefix=prefix, no_factors_supplied=True,
                  caps=dict(plan=PLAN_CAPS, prefix=PREFIX_CAPS, inference=CAPS, readout=READOUT_CAPS))
    if 'expressions' not in prefix:
        return dict(common, status='inconclusive', reason='no_prefix_chart')
    chart, anchors = previous.chart_from_prefix(prefix)
    readouts = old.Readouts(circuit, chart, anchors)
    first = readouts.checkpoint([], dict(kind='baseline', phase=None, affine_basis_ids=[]))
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
    geometric = run_geometric(residual, chart, anchors, readouts, proof_sink=proof_sink)
    return finish('factor_found' if geometric['status'] == 'factor_found' else
                  ('contradiction' if geometric['status'] == 'contradiction' else 'inconclusive'),
                  geometric['reason'], baseline_success=False, new_success=geometric['status'] == 'factor_found',
                  residual_rebuild=dict(status='complete', residual=[list(g) for g in residual], work=rebuild_meter.work),
                  geometric=geometric)


def decode_low(variables, row):
    columns = low_columns(variables)
    return tuple(columns[i] for i in range(row.bit_length()) if row >> i & 1)


def encode_low(variables, polynomial):
    index = {m: i for i, m in enumerate(low_columns(variables))}
    row = 0
    for term in polynomial:
        row ^= 1 << index[term]
    return row


def original_low_preimage(result):
    """Tiny diagnostic only: lift the terminal low space and affine kernel."""
    variables = len(result['initial_chart'])
    chart, anchors = result['final_chart'], result['final_anchors']
    low = result['phases'][-1]['result']['low_degree_rows']
    output = []
    for record in low:
        polynomial = []
        for term in decode_low(len(anchors), record['row']):
            lifted = 0
            for j, anchor in enumerate(anchors):
                if term >> j & 1:
                    lifted |= 1 << anchor
            polynomial.append(lifted)
        output.append(encode_low(variables, polynomial))
    for i, expression in enumerate(chart):
        polynomial = set([1 << i])
        for j in range(len(anchors)+1):
            if expression >> j & 1:
                term = 0 if j == 0 else 1 << anchors[j-1]
                polynomial.symmetric_difference_update([term])
        for multiplier in [0]+[1 << j for j in range(variables)]:
            product = set()
            for term in polynomial:
                product.symmetric_difference_update([term | multiplier])
            output.append(encode_low(variables, product))
    return output


def small_checks():
    models = [(3, [(3, 4)], 'AND'),
              (3, [(3, 4), (6, 1), (5, 2)], 'three_products')]
    for k in (1, 2):
        names, equations, _, _, _ = examples.family(k)
        models.append((len(names), equations, f'correlations_{k}'))
    # The first affine input restarts before the quadratic input has entered S.
    models.append((4, [(1,), (6, 8)], 'pending_initial_AND'))
    records = []
    for variables, equations, name in models:
        identity = [1 << (i+1) for i in range(variables)]
        answer = run_geometric(equations, identity, list(range(variables)))
        assert answer['status'] == 'queue_exhausted'
        expected, ranks = frozen.naive_repeated_L(variables, equations)
        preimage = original_low_preimage(answer)
        assert examples.same_span(preimage, expected)
        points = [x for x in range(1 << variables) if all(not baseline.evaluate(g, x) for g in equations)]
        final = answer['phases'][-1]['result']
        polynomials = [decode_low(len(answer['final_anchors']), r['row']) for r in final['low_degree_rows']]
        rebuilt = [previous.reconstruct(answer['final_chart'], x)
                   for x in range(1 << len(answer['final_anchors']))
                   if all(not baseline.evaluate(g, x) for g in polynomials)]
        assert sorted(points) == sorted(rebuilt)
        for transition in answer['transitions']:
            assert transition['installed'] and 8*transition['target_variables'] <= 7*transition['source_variables']
        if name == 'pending_initial_AND':
            assert any('pending_generator_index' in s['source'] for s in answer['transitions'][0]['substitutions'])
            assert len(points) == 4
        records.append(dict(name=name, variables=variables, equations=[list(g) for g in equations],
                            result=answer, independent_ranks=ranks, original_low_preimage=preimage,
                            exact_same_original_space=True, literal_points=points))
    resources = []
    for name in CAPS:
        answer = phase_worklist(3, [(3, 4), (6, 1), (5, 2)], caps={name: 0})
        assert answer['status'] == 'resource_limit' and not answer['complete_fixed_point']
        resources.append(dict(kind='phase_zero_cap', overrides={name: 0}, result=answer))
    identity = [2, 4, 8, 16]
    phasecap = run_geometric([(1,), (6, 8)], identity, list(range(4)), max_phases=1)
    assert phasecap['status'] == 'resource_limit' and phasecap['reason'] == 'phase_cap'
    assert phasecap['transitions'][0]['installed']
    resources.append(dict(kind='phase_cap', result=phasecap))
    rowcap = run_geometric([(1,), (6, 8)], identity, list(range(4)), caps={'max_generated_rows': 2})
    assert rowcap['status'] == 'resource_limit' and rowcap['reason'] == 'generated_rows'
    assert len(rowcap['phases']) == 2 and rowcap['aggregate_work']['generated_rows'] == 2
    resources.append(dict(kind='aggregate_generated_rows', result=rowcap))
    reference = records[-1]['result']
    phase = reference['phases'][0]
    rejection_cap = (phase['history_before']+phase['result']['history_payload_bound']
                     +reference['checkpoint_payload_bound']
                     +reference['transitions'][0]['attempted_fixed_payload_bound']-1)
    rejected = run_geometric([(1,), (6, 8)], identity, list(range(4)), caps={'max_logical_bits': rejection_cap})
    assert rejected['status'] == 'resource_limit' and rejected['reason'] == 'transition_transition_history_payload'
    transition = rejected['transitions'][0]
    assert not transition['installed'] and transition['retained_transition_payload_bound'] == 0
    assert rejected['final_chart'] == identity and rejected['retained_history_payload_bound'] <= rejection_cap
    resources.append(dict(kind='rejected_transition_reservation', cap=rejection_cap, result=rejected))
    contradiction = run_geometric([(0,)], [2], [0])
    assert contradiction['status'] == 'contradiction' and not contradiction['synthetic_checkpoints']
    return dict(equalities=records, resources=resources, constant_one_control=contradiction)


def diagnostic_checks(trial, fixture_record):
    """Post-result checks only; fixture factors never enter public_trial."""
    cert = fixture_record['certification']
    pairs = [[cert['p'], cert['q']], [cert['q'], cert['p']]]
    assert cert['p']*cert['q'] == trial['public_parameters']['N']
    output = dict(fixture_pairs=pairs, original_equation_checks=0, chart_checks=0,
                  retained_row_checks=0, transition_image_checks=0)
    if trial.get('circuit', {}).get('status') != 'built':
        return output
    circuit, geometric = trial['circuit'], trial.get('geometric')
    for x, y in pairs:
        assignment = presentations.simulate(circuit, x, y)
        for g in circuit['equations']:
            assert not baseline.evaluate(g, assignment)
            output['original_equation_checks'] += 1
        phase_anchors = {r['index']: r['source_anchors'] for r in geometric['phases']} if geometric else {}
        for checkpoint in trial.get('checkpoints', []):
            if 'chart' not in checkpoint:
                continue
            number = checkpoint['event'].get('phase')
            anchors = trial['source_anchors'] if number is None else phase_anchors[number]
            parameter = sum(((assignment >> a) & 1) << i for i, a in enumerate(anchors))
            assert previous.reconstruct(checkpoint['chart'], parameter) == assignment
            output['chart_checks'] += 1
        if geometric:
            for phase in geometric['phases']:
                anchors, result = phase['source_anchors'], phase['result']
                parameter = sum(((assignment >> a) & 1) << i for i, a in enumerate(anchors))
                assert previous.reconstruct(phase['source_chart'], parameter) == assignment
                output['chart_checks'] += 1
                for record in result['low_degree_rows']:
                    assert not baseline.evaluate(decode_low(len(anchors), record['row']), parameter)
                    output['retained_row_checks'] += 1
            for transition in geometric['transitions']:
                if not transition['installed']:
                    continue
                anchors = transition['new_anchors']
                parameter = sum(((assignment >> a) & 1) << i for i, a in enumerate(anchors))
                assert previous.reconstruct(transition['new_chart'], parameter) == assignment
                output['chart_checks'] += 1
                for entry in transition['substitutions']:
                    assert not baseline.evaluate(entry['image'], parameter)
                    output['transition_image_checks'] += 1
    if trial['status'] == 'factor_found':
        assert sorted(trial['factor_pairs']) == sorted(pairs)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--proof-directory', type=Path)
    parser.add_argument('--small-only', action='store_true')
    args = parser.parse_args()
    bounded = small_checks()
    if args.small_only:
        print(json.dumps(dict(status='passed', equalities=len(bounded['equalities']),
                              resource_controls=len(bounded['resources']))))
        return
    if args.output is None or args.proof_directory is None:
        parser.error('--output and --proof-directory are required for the declared grid')
    root = Path(__file__).parent
    fixture_path = root/FIXTURE
    fixture = json.loads(fixture_path.read_text())
    assert [(r['N'], r['alpha'], r['beta']) for r in fixture['records']] == MODELS
    assert all(r['tree_seeds'] == TREES for r in fixture['records'])
    old_path = root/'results/early-quadratic-family-checks.json'
    old_saved = json.loads(old_path.read_text())
    trials = []
    result = dict(schema='geometric-quadratic-family-v1',
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        dependencies={name: sha256((root/name).read_bytes()).hexdigest() for name in
            ('adder_presentations.py', 'boolean_linear_closure.py', 'case_split_examples.py',
             'iterated_case_pool.py', 'quadratic_saturation.py', 'early_quadratic_family.py')},
        python_version=sys.version.split()[0],
        fixture=dict(path=FIXTURE, sha256=sha256(fixture_path.read_bytes()).hexdigest()),
        previous_family=dict(path=str(old_path.relative_to(root)), sha256=sha256(old_path.read_bytes()).hexdigest(),
                             summary=old_saved['summary']),
        declared_models=MODELS, trees=TREES,
        declaration=dict(shrink_fraction=[7, 8], max_phases=MAX_PHASES,
                         inputs_only='N, factor bit lengths, public tree seed',
                         no_cap_rescue=True, no_budget_reset=True,
                         transition_seed='all retained low rows plus every unprocessed normalized input',
                         rule='checked readout first; then refresh iff 8*new_variables<=7*old_variables'),
        caps=dict(plan=PLAN_CAPS, prefix=PREFIX_CAPS, aggregate_inference=CAPS, aggregate_readout=READOUT_CAPS),
        small_checks=bounded, trials=trials, grid_status='declared_not_started', completed_trials=0,
        driver_validation_repair=dict(first_attempt='stopped after baseline-only trial0 before saving it',
          reason='Python tuples versus saved JSON lists in structural-prefix comparison',
          correction='compare canonical JSON values; no arithmetic or cap change',
          repeated_public_calls=[dict(N=1517, tree_seed=None, baseline_only=True)]))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    for fixture_record in fixture['records']:
        N, alpha, beta = fixture_record['N'], fixture_record['alpha'], fixture_record['beta']
        for tree in TREES:
            index = len(trials)
            print('Starting declared trial', index, N, tree, flush=True)
            def sink(trace, phase_index):
                filename = f'trial-{index:02d}-N{N}-tree-{tree if tree is not None else "lifo"}-phase-{phase_index:02d}.json.gz'
                descriptor = old.write_trace(args.proof_directory/filename, trace)
                descriptor['directory'] = args.proof_directory.name
                return descriptor
            trial = public_trial(N, alpha, beta, tree, proof_sink=sink)
            previous_trial = old_saved['trials'][index]
            same_prefix = all(json.loads(json.dumps(trial.get(key))) == previous_trial.get(key) for key in
                              ('public_parameters', 'construction_plan', 'circuit', 'prefix', 'source_chart', 'source_anchors'))
            assert same_prefix
            trial['previous_comparison'] = dict(exact_same_public_prefix=True,
                status=previous_trial['status'], reason=previous_trial['reason'],
                baseline_success=previous_trial.get('baseline_success', False),
                new_success=previous_trial.get('new_success', False))
            trial['post_result_diagnostics'] = diagnostic_checks(trial, fixture_record)
            trials.append(trial)
            result['completed_trials'] = len(trials)
            result['grid_status'] = 'running'
            result['summary'] = [dict(N=t['public_parameters']['N'], tree=t['public_parameters']['tree_seed'],
                status=t['status'], reason=t['reason'], baseline_success=t.get('baseline_success', False),
                new_success=t.get('new_success', False), initial_variables=t.get('initial_full_dimension'),
                phases=len(t.get('geometric', {}).get('phases', [])),
                dimensions=[p['result']['variables'] for p in t.get('geometric', {}).get('phases', [])],
                checkpoints=len(t.get('checkpoints', [])),
                final_status=t.get('geometric', {}).get('status'),
                factor_pairs=t.get('factor_pairs', [])) for t in trials]
            args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
            print('Completed trial', index, trial['status'], trial['reason'],
                  'dimensions', result['summary'][-1]['dimensions'], flush=True)
    result['grid_status'] = 'complete'
    result['all_declared_trials_retained'] = len(trials) == 16
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
