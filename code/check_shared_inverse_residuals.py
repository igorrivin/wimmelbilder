#!/usr/bin/env python3
"""Declared literal controls and saved-certificate normalization.

This checker does not infer a factoring rate from descriptor acquisition.
The large phase does not evaluate root or residual parities.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import random
import time

from shared_inverse_residuals import DEFAULT_CAPS, normalize_residuals
from translated_inverse_reference import decompose_translated, DEFAULT_CAPS as SOURCE_CAPS

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code' / 'results'
DECL = RESULTS / 'shared-inverse-residuals-declaration.json'
SOURCES = ('shared_inverse_residuals.py', 'check_shared_inverse_residuals.py',
           'translated_inverse_reference.py', 'inverse_dyadic_cancellation.py')
SAVED = RESULTS / 'inverse-dyadic-cancellation-checks.json.gz'


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def binding(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest())


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')


def intervals_from_bits(values):
    out, start = [], None
    for i, value in enumerate([*values, False]):
        if value and start is None:
            start = i
        elif not value and start is not None:
            out.append([start, i])
            start = None
    return out


def interval(lo, hi):
    return [[lo, hi]] if lo < hi else []


def record(bits, N, incoming, target, outputs=1):
    return dict(bits=bits, N=N, incoming_indices=incoming,
                target_indices=target, outputs=outputs)


def small_cases(declaration):
    yield ('empty_family',), [], 0
    for m in declaration['small']['exhaustive_widths']:
        size = 1 << (m - 1)
        boxes = [(lo, hi) for lo in range(size + 1) for hi in range(lo, size + 1)]
        for N in range(1, 1 << m, 2):
            for a in boxes:
                for b in boxes:
                    yield ('single', m, N, *a, *b), [record(m, N, interval(*a), interval(*b))], 1
    rng = random.Random(declaration['small']['seed'])
    for m in declaration['small']['random_widths']:
        for trial in range(declaration['small']['random_batches_per_width']):
            records = []
            for _ in range(rng.randrange(1, 9)):
                k = rng.randrange(1, m + 1)
                size = 1 << (k - 1)
                A = intervals_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                B = intervals_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                N = 2 * rng.randrange(-(1 << k), 1 << k) + 1
                records.append(record(k, N, A, B, rng.randrange(1, 8)))
            yield ('random', m, trial), records, 3
    for m in declaration['small']['fusion_widths']:
        size, half = 1 << (m - 1), 1 << (m - 2)
        masks = [(interval(0, half), interval(0, half)),
                 (interval(0, size - 1), interval(1, size - 2)),
                 (interval(1, half), interval(half + 1, size))]
        for shape, (A, B) in enumerate(masks):
            for a, b in declaration['small']['fusion_vectors']:
                yield ('fusion', m, shape, a, b), [record(m, 1, A, B, a),
                    record(m, 1 + (1 << (m - 1)), A, B, b)], 3
    for m in (8, 10, 12):
        for N in (35, 63, 77, 105):
            yield ('product', m, N), [record(m, N, [[1, 5]], [[2, 7]])], 1
    # Equal states under distinct requested outputs must remain shared, not vanish.
    yield ('distinct_outputs',), [record(7, 35, [[1, 5]], [[2, 7]], 1),
                                 record(7, 35, [[1, 5]], [[2, 7]], 2)], 2
    yield ('duplicate_cancellation',), [record(7, 35, [[1, 5]], [[2, 7]], 3),
                                       record(7, 35, [[1, 5]], [[2, 7]], 3)], 2


def literal_scalar(item, ledger):
    M = 1 << item['bits']
    answer = 0
    for lo, hi in item['incoming_indices']:
        for index in range(lo, hi):
            a = 2 * index + 1
            b = item['N'] * pow(a, -1, M) % M
            j = b // 2
            answer ^= any(l <= j < u for l, u in item['target_indices'])
            ledger['literal_inverse_values'] += 1
    ledger['literal_scalar_queries'] += 1
    return int(answer)


def literal_expression(records, ledger, constant=0):
    answer = constant
    for item in records:
        if literal_scalar(item, ledger):
            answer ^= item['outputs']
    return answer


def sum_work(total, peaks, work):
    for key, value in work.items():
        if type(value) is int:
            if key.startswith(('max_', 'peak_')):
                peaks[key] = max(peaks.get(key, 0), value)
            else:
                total[key] = total.get(key, 0) + value


def source_bindings():
    return {name: binding(ROOT / 'code' / name) for name in SOURCES}


def declare(path):
    if Path(path).exists():
        raise FileExistsError(path)
    old = json.loads((RESULTS / 'inverse-dyadic-cancellation-declaration.json').read_text())
    rng = random.Random(209759317)
    large_inputs = []
    for fixture in old['large_inputs']:
        n = fixture['input_bits']
        m = n + (n + 1) // 2
        large_inputs.append(dict(N=fixture['N'], input_bits=n, bits=m,
                                 origins=[2 * rng.getrandbits(m - 1) for _ in range(2)]))
    large_caps = dict(DEFAULT_CAPS, max_bit_work=10**13, max_payload_bits=10**9)
    d = dict(schema='shared-inverse-residuals-declaration-v1', sources=source_bindings(),
             saved_binding=binding(SAVED),
             small=dict(exhaustive_widths=[1, 2, 3, 4], seed=102515729,
                        random_widths=[3, 4, 5, 6, 7, 8], random_batches_per_width=100,
                        fusion_widths=[3, 4, 5, 6, 7, 8, 9],
                        fusion_vectors=[[1, 1], [1, 2], [3, 5], [7, 7]]),
             caps=dict(small=DEFAULT_CAPS, large=large_caps, translated_source=SOURCE_CAPS,
                       controls=[dict(shape=shape, key=k, value=v)
                           for shape in ('fusion', 'tightening')
                           for k, v in ([(k, v) for k in DEFAULT_CAPS for v in (0, 1, 2)] +
                               [('max_nodes', x) for x in (5, 7, 8)] +
                               [('max_events', x) for x in (4, 5, 6)] +
                               [('max_bit_work', x) for x in (1000, 10000, 100000)] +
                               [('max_payload_bits', x) for x in (10000, 50000, 100000)])]),
             diagnostic_pair_cap=1000000,
             large_inputs=large_inputs,
             large_policy='Two frozen four-output batches, then two raw declared even origins per input size with initial and left-half outputs; no selected seeds or retries.',
             prior_producer_calls=0,
             scope='Exact finite expression normalization. Large parities, roots and factors remain unevaluated.')
    write_json(path, d)
    return d


def load_declaration(path):
    d = json.loads(Path(path).read_text())
    assert d['sources'] == source_bindings(), 'source binding changed'
    assert d['saved_binding'] == binding(SAVED), 'saved fixture binding changed'
    return d


def check_small(declaration):
    started = time.perf_counter()
    ledger = dict(producer_calls=0, complete_calls=0, literal_inverse_values=0,
                  literal_scalar_queries=0, checked_outputs=0, certificate_events=0)
    summaries, full_controls, work_sum, work_peaks = [], [], {}, {}
    for label, records, outputs in small_cases(declaration):
        ledger['producer_calls'] += 1
        result = None
        try:
            result = normalize_residuals(records, outputs, caps=declaration['caps']['small'])
            assert result['status'] == 'complete', (label, result)
            expected = literal_expression(records, ledger)
            actual = literal_expression(result['records'], ledger, result['constant_outputs'])
            assert expected == actual, (label, expected, actual)
            verify_certificate(records, outputs, result, ledger, literal=True)
        except Exception as error:
            write_json(RESULTS / 'shared-inverse-residuals-small-failure.json',
                dict(label=label, inputs=records, output_count=outputs, result=result,
                     counts=ledger, previous_case_summaries=summaries, error=repr(error),
                     sources=source_bindings(), declaration=declaration))
            raise
        ledger['complete_calls'] += 1
        ledger['checked_outputs'] += outputs
        sum_work(work_sum, work_peaks, result['work'])
        summaries.append(dict(label=label, input_sha256=digest(records), result_sha256=digest(result),
                              expected_outputs=expected, work=result['work']))
        if label[0] not in ('single', 'random'):
            full_controls.append(dict(label=label, inputs=records, output_count=outputs, result=result))
    cap_records, cap_work_sum, cap_work_peaks = [], {}, {}
    for control in declaration['caps']['controls']:
        cap_input = ([record(10, 1, [[0, 255]], [[1, 254]], 3),
                      record(10, 513, [[0, 255]], [[1, 254]], 5)]
                     if control['shape'] == 'fusion' else
                     [record(10, 35, [[1, 5]], [[2, 7]], 3)])
        caps = dict(declaration['caps']['small'], **{control['key']: control['value']})
        ledger['producer_calls'] += 1
        result = None
        try:
            result = normalize_residuals(cap_input, 3, caps=caps)
            if result['status'] == 'resource_limit':
                assert not any(k in result for k in ('records', 'record_node_ids', 'constant_outputs'))
            else:
                assert result['status'] == 'complete'
                verify_certificate(cap_input, 3, result, ledger, literal=True)
                assert literal_expression(cap_input, ledger) == literal_expression(
                    result['records'], ledger, result['constant_outputs'])
        except Exception as error:
            write_json(RESULTS / 'shared-inverse-residuals-small-failure.json',
                dict(control=control, inputs=cap_input, result=result, counts=ledger,
                     previous_case_summaries=summaries, previous_caps=cap_records,
                     error=repr(error), sources=source_bindings(), declaration=declaration))
            raise
        cap_records.append(dict(control=control, result=result))
        sum_work(cap_work_sum, cap_work_peaks, result['work'])
    return dict(schema='shared-inverse-residuals-small-v1', all_passed=True,
                counts=ledger, regular_work_totals=work_sum, regular_work_peaks=work_peaks,
                cap_work_totals=cap_work_sum, cap_work_peaks=cap_work_peaks, case_summaries=summaries,
                full_controls=full_controls, caps=cap_records,
                seconds=time.perf_counter()-started,
                scope='Literal inverse parity and expression-certificate checks; no factor-rate inference.')


def verify_certificate(inputs, output_count, result, ledger, literal=False):
    nodes = result['certificate']['nodes']
    events = result['certificate']['events']
    assert [x['id'] for x in nodes] == list(range(len(nodes)))
    assert [x['id'] for x in events] == list(range(len(events)))
    active, introduced, input_indices = set(), set(), set()
    constants = 0
    for event in events:
        kind = event['kind']
        parents, children = event['parents'], event['children']
        assert len(parents) == len(set(parents)) and len(children) == len(set(children))
        assert set(parents) <= active, (kind, 'inactive parent')
        before = [node_record(nodes[i]) for i in parents]
        after = [node_record(nodes[i]) for i in children]
        delta = event['constant_outputs_delta']
        assert 0 <= delta < (1 << output_count)
        for item in after:
            validate_record(item, output_count)
        if kind == 'input':
            index = event['details']['input_index']
            assert index not in input_indices and not parents and delta == 0
            assert len(after) == 1
            expected = dict(inputs[index], N=inputs[index]['N'] % (1 << inputs[index]['bits']))
            assert after[0] == expected
            input_indices.add(index)
        else:
            verify_rule(kind, before, after, delta, event['details'])
            if literal:
                assert literal_expression(before, ledger) == literal_expression(after, ledger, delta), event
        for child in children:
            assert child not in introduced or (kind == 'retain' and child in parents)
        active.difference_update(parents)
        active.update(children)
        introduced.update(children)
        constants ^= delta
        ledger['certificate_events'] += 1
        key = 'rule_' + kind
        ledger[key] = ledger.get(key, 0) + 1
    assert input_indices == set(range(len(inputs)))
    assert introduced == set(range(len(nodes)))
    assert constants == result['constant_outputs']
    assert len(result['record_node_ids']) == len(set(result['record_node_ids']))
    assert set(result['record_node_ids']) == active
    assert [node_record(nodes[i]) for i in result['record_node_ids']] == [node_record(x) for x in result['records']]
    assert result['work']['nodes'] == len(nodes) and result['work']['events'] == len(events)
    assert all(result['work'][name] == 0 for name in ('inverse_calls', 'root_calls', 'chart_calls', 'dyadic_expansions'))


def node_record(node):
    return record(node['bits'], node['N'], [list(x) for x in node['incoming_indices']],
                  [list(x) for x in node['target_indices']], node['outputs'])


def validate_record(item, output_count):
    m = item['bits']
    assert m >= 1 and 0 <= item['N'] < (1 << m) and item['N'] % 2
    assert 0 < item['outputs'] < (1 << output_count)
    for key in ('incoming_indices', 'target_indices'):
        previous = -1
        for lo, hi in item[key]:
            assert 0 <= lo < hi <= (1 << (m - 1)) and previous < lo
            previous = hi


def key(item):
    return item['bits'], item['N'], tuple(map(tuple, item['incoming_indices'])), tuple(map(tuple, item['target_indices']))


def expression_map(records):
    answer = {}
    for item in records:
        k = key(item)
        answer[k] = answer.get(k, 0) ^ item['outputs']
    return {k: v for k, v in answer.items() if v}


def xor_mask(parts):
    endpoints = {}
    for lo, hi in parts:
        if lo < hi:
            endpoints[lo] = endpoints.get(lo, 0) ^ 1
            endpoints[hi] = endpoints.get(hi, 0) ^ 1
    selected = sorted(x for x, v in endpoints.items() if v)
    assert len(selected) % 2 == 0
    return [selected[i:i+2] for i in range(0, len(selected), 2)]


def project_mask(mask, size):
    parts = []
    for lo, hi in mask:
        copies, remainder = divmod(hi-lo, size)
        if copies % 2:
            parts.append([0, size])
        start = lo % size
        if start+remainder <= size:
            parts.append([start, start+remainder])
        else:
            parts.extend(([start, size], [0, start+remainder-size]))
    return xor_mask(parts)


def cardinal(mask):
    return sum(hi-lo for lo, hi in mask)


def extrema(mask):
    return 2*mask[0][0]+1, 2*mask[-1][1]-1


def product_data(item):
    amin, amax = extrema(item['incoming_indices'])
    bmin, bmax = extrema(item['target_indices'])
    lower, upper = amin*bmin, amax*bmax
    M, N = 1 << item['bits'], item['N']
    first = N + M * (-((N-lower)//M))
    return amin, amax, bmin, bmax, lower, upper, first


def clip_mask(mask, lower, upper):
    return [[max(lo, lower), min(hi, upper)] for lo, hi in mask
            if max(lo, lower) < min(hi, upper)]


def verify_rule(kind, before, after, delta, details):
    if kind == 'retain':
        assert delta == 0 and before == after
        return
    if kind == 'duplicate_merge':
        assert len(before) == 2 and key(before[0]) == key(before[1]) and delta == 0
        assert expression_map(before) == expression_map(after)
        return
    if kind == 'lift_fusion':
        assert len(before) == 2 and delta == 0
        a, b = before
        m = a['bits']
        assert m >= 2 and b['bits'] == m
        assert a['incoming_indices'] == b['incoming_indices'] and a['target_indices'] == b['target_indices']
        assert (a['N'] ^ b['N']) == (1 << (m-1))
        overlap = a['outputs'] & b['outputs']
        assert overlap
        expected = []
        for parent in before:
            remaining = parent['outputs'] ^ overlap
            if remaining:
                expected.append(dict(parent, outputs=remaining))
        expected.append(record(m-1, a['N'] % (1 << (m-1)),
                               project_mask(a['incoming_indices'], 1 << (m-2)),
                               project_mask(a['target_indices'], 1 << (m-2)), overlap))
        assert expression_map(after) == expression_map(expected)
        return
    assert len(before) == 1, kind
    a = before[0]
    m, A, B = a['bits'], a['incoming_indices'], a['target_indices']
    if kind in ('empty', 'full_image', 'singleton', 'product_empty'):
        assert not after
        if kind == 'empty':
            assert not A or not B
            value = 0
        elif kind == 'full_image':
            full = [[0, 1 << (m-1)]]
            assert A == full or B == full
            value = cardinal(B if A == full else A) % 2
        elif kind == 'singleton':
            assert cardinal(A) == cardinal(B) == 1
            value = int(((2*A[0][0]+1)*(2*B[0][0]+1) - a['N']) % (1 << m) == 0)
        else:
            *_, upper, first = product_data(a)
            assert first > upper
            value = 0
        assert delta == (a['outputs'] if value else 0)
        return
    assert delta == 0 and len(after) == 1, kind
    if kind == 'half_shift':
        assert m >= 2
        half_index, H = 1 << (m-2), 1 << (m-1)
        sa, sb = int(A[0][0] >= half_index), int(B[0][0] >= half_index)
        assert sa or sb
        expected = dict(a, N=(a['N']-(sa+sb)*H) % (1 << m),
                        incoming_indices=[[lo-sa*half_index, hi-sa*half_index] for lo, hi in A],
                        target_indices=[[lo-sb*half_index, hi-sb*half_index] for lo, hi in B])
        assert after[0] == expected
        return
    amin, amax, bmin, bmax, lower, upper, first = product_data(a)
    assert first <= upper < first+(1 << m), kind
    if kind == 'tighten_once':
        expected = dict(a,
            incoming_indices=clip_mask(A, ((first+bmax-1)//bmax)//2, ((first//bmin)+1)//2),
            target_indices=clip_mask(B, ((first+amax-1)//amax)//2, ((first//amin)+1)//2))
        assert after[0] == expected
    elif kind == 'modulus_drop':
        new_bits = max(1, (upper-lower).bit_length())
        assert new_bits < m
        expected = record(new_bits, first % (1 << new_bits),
                          project_mask(A, 1 << (new_bits-1)),
                          project_mask(B, 1 << (new_bits-1)), a['outputs'])
        assert cardinal(expected['incoming_indices']) == cardinal(A)
        assert cardinal(expected['target_indices']) == cardinal(B)
        assert after[0] == expected
    else:
        raise AssertionError(('unknown rule', kind))


def residual_records(N, plan, output_index):
    return [record(item['bits'], N,
                   interval(item['incoming'][0]//2, item['incoming'][1]//2),
                   interval(item['target'][0]//2, item['target'][1]//2), 1 << output_index)
            for item in plan['residual_rectangles']]


def expression_metrics(records, output_count, pair_cap):
    pairs = sum(len(x['incoming_indices'])*len(x['target_indices']) for x in records)
    metrics = dict(distinct_records=len(records),
                   output_incidences=sum(x['outputs'].bit_count() for x in records),
                   interval_pieces=sum(len(x['incoming_indices'])+len(x['target_indices']) for x in records),
                   max_modulus_bits=max((x['bits'] for x in records), default=0),
                   diagnostic_rectangle_pairs=pairs)
    if pairs > pair_cap:
        metrics['chart_bound_status'] = 'diagnostic_pair_cap'
        return metrics
    total, per_output = 0, [0]*output_count
    for item in records:
        R = 1 << ((item['bits']+1)//2-1)
        bound = sum(min(R, hi-lo, v-u) for lo, hi in item['incoming_indices']
                    for u, v in item['target_indices'])
        total += bound
        for i in range(output_count):
            if item['outputs'] & (1 << i):
                per_output[i] += bound
    metrics.update(chart_bound_status='complete', separate_chart_leaf_bound_sum=total,
                   separate_chart_leaf_bound_sum_bits=total.bit_length(),
                   separate_chart_leaf_bounds_by_output=per_output)
    return metrics


def compress_record(path, value):
    if Path(path).exists():
        raise FileExistsError(path)
    started = time.perf_counter()
    data = json.dumps(value, sort_keys=True, separators=(',', ':')).encode()
    raw_hash = hashlib.sha256(data).hexdigest()
    compressed = gzip.compress(data, compresslevel=6, mtime=0)
    Path(path).write_bytes(compressed)
    return dict(**binding(path), uncompressed_bytes=len(data),
                uncompressed_sha256=raw_hash,
                packaging_seconds=time.perf_counter()-started)


def check_large(declaration, declaration_path):
    started = time.perf_counter()
    with gzip.open(SAVED, 'rt') as f:
        saved = json.load(f)
    rows = saved['large']
    summary = dict(schema='shared-inverse-residuals-large-summary-v1',
                   declaration_binding=binding(declaration_path), sources=source_bindings(),
                   saved_binding=binding(SAVED), runs=[], normalization_calls=0,
                   translated_source_calls=0, residual_calls=0, root_calls=0,
                   scope='Complete or capped expression acquisition; no large parity evaluation or factor readout.')

    def run(label, N, records, output_names, source_records, source_metadata):
        audit = dict(certificate_events=0)
        entry = dict(label=label, N=N, input_bits=N.bit_length(), output_names=output_names,
                     source_records=source_records, source_metadata=source_metadata,
                     input_metrics=expression_metrics(records, len(output_names), declaration['diagnostic_pair_cap']))
        timer = time.perf_counter()
        summary['normalization_calls'] += 1
        try:
            result = normalize_residuals(records, len(output_names), caps=declaration['caps']['large'])
            entry['normalization_seconds'] = time.perf_counter()-timer
            entry['result'] = result
            timer = time.perf_counter()
            if result['status'] == 'complete':
                verify_certificate(records, len(output_names), result, audit)
                entry['output_metrics'] = expression_metrics(result['records'], len(output_names), declaration['diagnostic_pair_cap'])
            else:
                assert result['status'] == 'resource_limit'
                assert not any(k in result for k in ('records', 'record_node_ids', 'constant_outputs'))
            entry['audit'] = audit
            entry['audit_seconds'] = time.perf_counter()-timer
        except Exception as error:
            entry.update(error=repr(error), audit=audit, summary_at_failure=summary,
                         sources=source_bindings(), declaration=declaration)
            compress_record(RESULTS / ('shared-inverse-residuals-' + label + '-failure.json.gz'), entry)
            raise
        entry['scope'] = summary['scope']
        destination = RESULTS / ('shared-inverse-residuals-' + label + '.json.gz')
        sealed = compress_record(destination, entry)
        short = {k: entry[k] for k in ('label', 'input_bits', 'output_names', 'input_metrics',
                                       'normalization_seconds', 'audit_seconds', 'audit')}
        short.update(status=result['status'], work=result['work'], full_record=sealed)
        if result['status'] == 'complete':
            short.update(output_metrics=entry['output_metrics'], constant_outputs=result['constant_outputs'])
        else:
            short.update(reason=result['reason'], stage=result['stage'])
        summary['runs'].append(short)
        write_json(RESULTS / 'shared-inverse-residuals-large-progress.json', summary)
        print(json.dumps(dict(label=label, status=result['status'], input_records=len(records),
                              retained=len(result.get('records', [])) if result['status']=='complete' else None,
                              seconds=entry['normalization_seconds'], work=result['work']), sort_keys=True), flush=True)

    for fixture in declaration['large_inputs']:
        N, n = fixture['N'], fixture['input_bits']
        selected = [(i, row) for i, row in enumerate(rows) if row['input_bits'] == n]
        assert len(selected) == 4 and all(row['N'] == N for _, row in selected)
        records = []
        for output_index, (_, row) in enumerate(selected):
            records.extend(residual_records(N, row['plan'], output_index))
        run(f'saved-{n}', N, records, [row['shape'] for _, row in selected], [],
            dict(saved_rows=[i for i, _ in selected], source_calls=0,
                 unchanged_root_terms=[len(row['plan']['root_terms']) for _, row in selected],
                 unchanged_constants=[row['plan']['constant_parity'] for _, row in selected]))
        factor_rows = [row for _, row in selected if row['shape'] in ('factor_initial', 'factor_left_half')]
        assert len(factor_rows) == 2
        for origin_index, origin in enumerate(fixture['origins']):
            plans, source_times, records = [], [], []
            for output_index, row in enumerate(factor_rows):
                timer = time.perf_counter()
                summary['translated_source_calls'] += 1
                plan = decompose_translated(N, row['bits'], row['incoming'], row['target'], origin,
                                            caps=declaration['caps']['translated_source'])
                source_times.append(time.perf_counter()-timer)
                plans.append(plan)
                if plan['status'] == 'complete':
                    records.extend(residual_records(N, plan, output_index))
            if not all(plan['status']=='complete' for plan in plans):
                destination = RESULTS / f'shared-inverse-residuals-origin-{n}-{origin_index}.json.gz'
                sealed = compress_record(destination, dict(status='source_resource_limit', source_records=plans,
                    origin=origin, source_seconds=source_times, input_bits=n))
                summary['runs'].append(dict(label=f'origin-{n}-{origin_index}', status='source_resource_limit',
                                            full_record=sealed, input_bits=n))
                write_json(RESULTS / 'shared-inverse-residuals-large-progress.json', summary)
                continue
            run(f'origin-{n}-{origin_index}', N, records, [row['shape'] for row in factor_rows], plans,
                dict(origin=origin, origin_index=origin_index, source_calls=2, source_seconds=source_times,
                     unchanged_root_terms=[len(plan['root_terms']) for plan in plans],
                     unchanged_constants=[plan['constant_parity'] for plan in plans]))
    summary.update(all_completed=all(x['status']=='complete' for x in summary['runs']),
                   completed_results_audited=True, seconds=time.perf_counter()-started)
    write_json(RESULTS / 'shared-inverse-residuals-large-summary.json', summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    args = parser.parse_args()
    if args.phase == 'declare':
        d = declare(args.declaration.resolve())
        print(json.dumps(dict(declared=str(args.declaration), source_bindings=d['sources']), sort_keys=True))
        return
    d = load_declaration(args.declaration.resolve())
    if args.phase == 'small':
        result = check_small(d)
        result['declaration_binding'] = binding(args.declaration)
        result['sources'] = source_bindings()
        destination = RESULTS / 'shared-inverse-residuals-small.json'
        if destination.exists():
            raise FileExistsError(destination)
        write_json(destination, result)
        print(json.dumps({k: result[k] for k in ('all_passed', 'counts', 'seconds')}))
    else:
        result = check_large(d, args.declaration.resolve())
        print(json.dumps({k: result[k] for k in ('all_completed', 'normalization_calls', 'translated_source_calls', 'seconds')}))


if __name__ == '__main__':
    main()
