#!/usr/bin/env python3
"""Declared independent controls for shared endpoint-grid acquisition.

Declaration and inspection do not call the producer. Numerical phases require
an explicit --execute flag, immutable source/input bindings, and fresh output
paths. Large controls replay expressions without evaluating inverse queries.
"""

import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import random
import time


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'shared-endpoint-grid-declaration.json'
OLD_SUMMARY = RESULTS / 'shared-inverse-residuals-large-summary.json'
SOURCES = ('shared_endpoint_grid.py', 'check_shared_endpoint_grid.py')
FIELDS = ('bits', 'N', 'incoming_indices', 'target_indices', 'outputs')


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def binding(path):
    path = Path(path).resolve()
    h = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
            size += len(block)
    return dict(path=str(path.relative_to(ROOT)), bytes=size, sha256=h.hexdigest())


def verify_binding(expected):
    actual = binding(ROOT / expected['path'])
    for field in ('path', 'bytes', 'sha256'):
        assert actual[field] == expected[field], (field, expected['path'])
    return actual


def source_bindings():
    return {name: binding(ROOT / 'code' / name) for name in SOURCES}


def write_new_json(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')


def write_new_gzip(path, value):
    digest_state = hashlib.sha256()
    raw_size = 0
    with Path(path).open('xb') as stream:
        with gzip.GzipFile(fileobj=stream, mode='wb', compresslevel=6, mtime=0) as out:
            encoder = json.JSONEncoder(sort_keys=True, separators=(',', ':'))
            for text in encoder.iterencode(value):
                block = text.encode()
                raw_size += len(block)
                digest_state.update(block)
                out.write(block)
    return dict(**binding(path), uncompressed_bytes=raw_size,
                uncompressed_sha256=digest_state.hexdigest())


def read_bound_gzip(expected):
    verify_binding(expected)
    with gzip.open(ROOT / expected['path'], 'rb') as stream:
        raw = stream.read()
    if 'uncompressed_bytes' in expected:
        assert len(raw) == expected['uncompressed_bytes']
        assert hashlib.sha256(raw).hexdigest() == expected['uncompressed_sha256']
    return json.loads(raw)


def interval(lo, hi):
    return [[lo, hi]] if lo < hi else []


def mask_from_bits(values):
    answer, start = [], None
    for i, bit in enumerate([*values, False]):
        if bit and start is None:
            start = i
        if not bit and start is not None:
            answer.append([start, i])
            start = None
    return answer


def record(bits, N, A, B, outputs=1):
    return dict(bits=bits, N=N, incoming_indices=A,
                target_indices=B, outputs=outputs)


def check_mask(mask, bits):
    previous = -1
    size = 1 << (bits - 1)
    for pair in mask:
        assert len(pair) == 2 and all(type(x) is int for x in pair)
        lo, hi = pair
        assert 0 <= lo < hi <= size and previous < lo
        previous = hi


def check_record(item, output_count):
    assert set(item) == set(FIELDS)
    assert type(item['bits']) is int and item['bits'] >= 1
    assert type(item['N']) is int and item['N'] % 2
    assert type(item['outputs']) is int and 0 < item['outputs'] < (1 << output_count)
    check_mask(item['incoming_indices'], item['bits'])
    check_mask(item['target_indices'], item['bits'])


def literal(item, ledger):
    modulus = 1 << item['bits']
    answer = 0
    for lo, hi in item['incoming_indices']:
        for j in range(lo, hi):
            b = item['N'] * pow(2 * j + 1, -1, modulus) % modulus
            answer ^= int(any(l <= b // 2 < u for l, u in item['target_indices']))
            ledger['literal_inverse_values'] += 1
    ledger['literal_queries'] += 1
    return answer


def literal_expression(records, constant, ledger):
    answer = constant
    for item in records:
        if literal(item, ledger):
            answer ^= item['outputs']
    return answer


def fiber_mask(mask, period, ledger):
    """Independent fiber counts via floor differences on endpoint cells."""
    cuts = sorted({0, period, *(x % period for pair in mask for x in pair)})
    answer = []
    for lo, hi in zip(cuts, cuts[1:]):
        parity = 0
        for left, right in mask:
            parity ^= (((right - 1 - lo) // period
                        - (left - 1 - lo) // period) & 1)
            ledger['fiber_floor_differences'] += 1
        if parity:
            if answer and answer[-1][1] == lo:
                answer[-1][1] = hi
            else:
                answer.append([lo, hi])
    ledger['fiber_projections'] += 1
    return answer


def independently_overlay(items, source_cuts, target_cuts, bits, N, ledger):
    """Sweep source endpoints; use one target difference vector per phase.

    This does not call the producer's dense four-corner/prefix primitives.
    """
    source_position = {x: i for i, x in enumerate(source_cuts)}
    target_position = {x: i for i, x in enumerate(target_cuts)}
    events = defaultdict(list)
    base = N % (1 << bits)
    for item in items:
        residue = item['N'] % (1 << bits)
        phase = int(residue != base)
        assert residue == (base ^ ((1 << (bits - 1)) if phase else 0))
        assert bits > 1 or phase == 0
        for a, b in item['incoming_indices']:
            ai, bi = source_position[a], source_position[b]
            for c, d in item['target_indices']:
                ci, di = target_position[c], target_position[d]
                change = (phase, ci, di, item['outputs'])
                events[ai].append(change)
                events[bi].append(change)
                ledger['overlay_rectangles'] += 1
    columns = len(target_cuts) - 1
    differences = [[0] * (columns + 1) for _ in range(2)]
    tables = [[], []]
    for ai in range(len(source_cuts) - 1):
        for phase, ci, di, outputs in events[ai]:
            differences[phase][ci] ^= outputs
            differences[phase][di] ^= outputs
            ledger['overlay_sweep_updates'] += 1
        for phase in range(2):
            value = 0
            for bi in range(columns):
                value ^= differences[phase][bi]
                tables[phase].append(value)
                ledger['overlay_cells'] += 1
    return tables


def small_cases(declaration):
    spec = declaration['small']
    yield ('empty',), 1, [], 0
    for bits in spec['single_widths']:
        size = 1 << (bits - 1)
        masks = [[]] + [[[lo, hi]] for lo in range(size) for hi in range(lo + 1, size + 1)]
        for N in range(1, 1 << bits, 2):
            for ai, A in enumerate(masks):
                for bi, B in enumerate(masks):
                    yield ('single', bits, N, ai, bi), N, [record(bits, N, A, B)], 1
    for bits in spec['pair_widths']:
        size = 1 << (bits - 1)
        masks = [[[lo, hi]] for lo in range(size) for hi in range(lo + 1, size + 1)]
        rectangles = [(A, B) for A in masks for B in masks]
        for N in range(1, 1 << (bits - 1), 2):
            for ai, (A, B) in enumerate(rectangles):
                for bi, (C, D) in enumerate(rectangles):
                    for alpha, beta in spec['pair_vectors']:
                        items = [record(bits, N, A, B, alpha),
                                 record(bits, N ^ (1 << (bits - 1)), C, D, beta)]
                        yield ('pair', bits, N, ai, bi, alpha, beta), N, items, 3
    rng = random.Random(spec['seed'])
    for bits in spec['random_widths']:
        for trial in range(spec['random_batches_per_width']):
            N = 2 * rng.randrange(-(1 << bits), 1 << bits) + 1
            items = []
            for _ in range(rng.randrange(1, spec['max_random_records'] + 1)):
                width = rng.randrange(1, bits + 1)
                size = 1 << (width - 1)
                phase = rng.randrange(2) if width > 1 else 0
                numerator = ((N % (1 << width)) ^ (phase << (width - 1)))
                numerator += rng.randrange(-2, 3) * (1 << width)
                A = mask_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                B = mask_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                items.append(record(width, numerator, A, B, rng.randrange(1, 8)))
            yield ('random', bits, trial), N, items, 3
    for bits in spec['projection_widths']:
        size = 1 << (bits - 1)
        shapes = [([[0, size]], [[0, size]]),
                  ([[0, size - 1]], [[1, size]]),
                  ([[0, 1], [size - 1, size]], [[0, size - 1]])]
        for i, (A, B) in enumerate(shapes):
            items = [record(bits, 1, A, B, 3),
                     record(bits, 1 + size, A, B, 5),
                     record(bits - 1, 1, [[0, size // 2]], [[0, size // 2]], 1)]
            yield ('projection', bits, i), 1, items, 3
    yield ('width_one_coefficients',), 9, [record(1, -1, [[0, 1]], [[0, 1]], v)
                                         for v in (1, 2, 4, 3)], 3
    yield ('duplicate_output_cancellation',), 35, [record(5, 3, [[0, 9]], [[2, 13]], 5)] * 2, 3


def cap_input():
    return 35, [record(5, 3, [[0, 11]], [[2, 15]], 3),
                record(5, 19, [[4, 16]], [[0, 9]], 5),
                record(3, 3, [[0, 3]], [[1, 4]], 7)], 3


def expression_metrics(records, output_count, pair_cap, ledger):
    """A separate conservative evaluator-work scale, not measured runtime."""
    pairs = 0
    widths = [0] * output_count
    for item in records:
        pairs += len(item['incoming_indices']) * len(item['target_indices'])
        for output in range(output_count):
            if item['outputs'] & (1 << output):
                widths[output] = max(widths[output], item['bits'])
        ledger['metric_descriptors_scanned'] += 1
    result = dict(descriptors=len(records), rectangle_pairs=pairs,
                  largest_unresolved_width=max(widths, default=0),
                  largest_unresolved_width_by_output=widths)
    if pairs > pair_cap:
        return dict(result, status='diagnostic_pair_cap', pair_cap=pair_cap)
    leaves = [0] * output_count
    work = [0] * output_count
    scalar_leaves = scalar_work = 0
    for item in records:
        bits = item['bits']
        cap = 1 << ((bits + 1) // 2 - 1)
        local_leaves = local_work = 0
        for lo, hi in item['incoming_indices']:
            for left, right in item['target_indices']:
                L = min(cap, hi - lo, right - left)
                local_leaves += L
                local_work += (L + 1) * bits**3
                ledger['metric_rectangle_pairs'] += 1
                ledger['metric_arithmetic_bit_proxy'] += (bits + 1)**2
        scalar_leaves += local_leaves
        scalar_work += local_work
        for output in range(output_count):
            if item['outputs'] & (1 << output):
                leaves[output] += local_leaves
                work[output] += local_work
                ledger['metric_output_updates'] += 1
    return dict(result, status='complete', separate_leaf_bound_sum=scalar_leaves,
                separate_leaf_bound_by_output=leaves,
                separate_evaluator_work_scale=scalar_work,
                separate_evaluator_work_scale_by_output=work,
                score_definition='Sum over mask rectangles of (1+min(2^(ceil(bits/2)-1),source_cardinality,target_cardinality))*bits^3; constant-factor bit-work scale, not measured cost or a lower bound.')


def plain_record(item):
    return dict(bits=item['bits'], N=item['N'], outputs=item['outputs'],
                incoming_indices=[list(pair) for pair in item['incoming_indices']],
                target_indices=[list(pair) for pair in item['target_indices']])


def replay(N, inputs, output_count, result, ledger, *, small=False):
    """Replay every completed level, even when a later level is capped."""
    assert result['status'] in ('complete', 'resource_limit')
    assert result['output_count'] == output_count
    assert set(result['certificate']) == {'levels'}
    levels = result['certificate']['levels']
    groups = defaultdict(list)
    for index, item in enumerate(inputs):
        check_record(item, output_count)
        groups[item['bits']].append(index)
    highest = max(groups, default=0)
    assert len(levels) <= highest
    expected_records = []
    expected_constant = 0
    previous = None
    totals = Counter()
    for level_id, level in enumerate(levels):
        bits = highest - level_id
        domain = 1 << (bits - 1)
        assert level['id'] == level_id and level['bits'] == bits
        indices = groups[bits]
        assert level['input_indices'] == indices
        items = [inputs[i] for i in indices]
        expected_refs = []
        if previous is not None:
            for transfer_index, transfer in enumerate(previous['transfers']):
                if transfer['incoming_indices'] and transfer['target_indices']:
                    expected_refs.append([previous['id'], transfer_index])
                    items.append(record(bits, N % (1 << bits),
                                        transfer['incoming_indices'], transfer['target_indices'],
                                        transfer['outputs']))
        assert level['incoming_transfer_refs'] == expected_refs
        for axis, field in (('source_cuts', 'incoming_indices'), ('target_cuts', 'target_indices')):
            points = {0, domain}
            if previous is not None:
                points.update(x % domain for x in previous[axis])
            for index in indices:
                points.update(x for pair in inputs[index][field] for x in pair)
            assert level[axis] == sorted(points), (level_id, axis)
        A, B = level['source_cuts'], level['target_cuts']
        columns, rows = len(B) - 1, len(A) - 1
        tables = independently_overlay(items, A, B, bits, N, ledger)
        assert level['phase_tables'] == tables
        assert all(type(x) is int and 0 <= x < (1 << output_count)
                   for table in tables for x in table)
        expected_transfers, expected_terminals = [], []
        level_constant = 0
        for i in range(rows):
            for j in range(columns):
                alpha, beta = (table[i * columns + j] for table in tables)
                ledger['cell_splits_checked'] += 1
                if bits == 1:
                    assert rows == columns == 1 and beta == 0
                    level_constant ^= alpha
                    continue
                common = alpha & beta
                if common:
                    period = 1 << (bits - 2)
                    left = fiber_mask([[A[i], A[i + 1]]], period, ledger)
                    right = fiber_mask([[B[j], B[j + 1]]], period, ledger)
                    expected_transfers.append(dict(cell=[i, j], to_bits=bits - 1,
                        phase=0, outputs=common, incoming_indices=left, target_indices=right))
                    if small:
                        for bounds, projected in (((A[i], A[i + 1]), left),
                                                  ((B[j], B[j + 1]), right)):
                            for x in range(period):
                                truth = int(bounds[0] <= x < bounds[1]) ^ int(bounds[0] <= x + period < bounds[1])
                                assert truth == int(any(lo <= x < hi for lo, hi in projected))
                                ledger['literal_fiber_values'] += 1
                for phase, coefficient in ((0, alpha ^ common), (1, beta ^ common)):
                    if coefficient:
                        item = record(bits, (N % (1 << bits)) ^ (phase << (bits - 1)),
                                      [[A[i], A[i + 1]]], [[B[j], B[j + 1]]], coefficient)
                        expected_terminals.append(dict(cell=[i, j], phase=phase, record=item))
        assert len(expected_transfers) == len(level['transfers'])
        for actual, expected in zip(level['transfers'], expected_transfers):
            converted = dict(actual,
                incoming_indices=[list(x) for x in actual['incoming_indices']],
                target_indices=[list(x) for x in actual['target_indices']])
            assert converted == expected
        assert len(level['terminals']) == len(expected_terminals)
        for actual, expected in zip(level['terminals'], expected_terminals):
            assert dict(actual, record=plain_record(actual['record'])) == expected
        assert level['constant_outputs_delta'] == level_constant
        expected_records.extend(x['record'] for x in expected_terminals)
        expected_constant ^= level_constant
        totals['total_cells'] += rows * columns
        totals['stored_cuts'] += len(A) + len(B)
        totals['transfers'] += len(expected_transfers)
        totals['fusion_cells'] += len(expected_transfers)
        totals['empty_transfers'] += sum(not t['incoming_indices'] or not t['target_indices']
                                         for t in expected_transfers)
        totals['terminal_records'] += len(expected_terminals)
        totals['rectangle_updates'] += sum(len(t['incoming_indices']) * len(t['target_indices'])
                                            for t in items)
        ledger['completed_levels_replayed'] += 1
        previous = level
    work = result['work']
    assert work['completed_levels'] == len(levels)
    for key in ('inverse_calls', 'root_calls', 'chart_calls', 'dyadic_expansions'):
        assert work[key] == 0
    for key, count in totals.items():
        assert work[key] >= count
        if result['status'] == 'complete':
            assert work[key] == count, (key, work[key], count)
    assert work['payload_bits'] <= work['peak_payload_bits'] <= result['caps']['max_payload_bits']
    if result['status'] == 'complete':
        assert len(levels) == highest
        assert work['input_records'] == len(inputs)
        assert work['input_intervals'] == sum(len(t['incoming_indices']) + len(t['target_indices']) for t in inputs)
        assert [plain_record(x) for x in result['records']] == expected_records
        assert result['constant_outputs'] == expected_constant
        if small:
            before = literal_expression(inputs, 0, ledger)
            after = literal_expression(expected_records, expected_constant, ledger)
            assert before == after
            ledger['literal_expression_answers'] += 1
        ledger['complete_acquisitions_checked'] += 1
    else:
        assert 'records' not in result and 'constant_outputs' not in result
        assert result['reason'] in result['caps']
        assert 0 <= result['processed_input_records'] <= len(inputs)
        ledger['resource_exits_checked'] += 1
    return dict(totals)


def declare(path):
    # Import only immutable constants; no producer or arithmetic helper call.
    from shared_endpoint_grid import DEFAULT_CAPS
    if Path(path).exists():
        raise FileExistsError(path)
    old = json.loads(OLD_SUMMARY.read_text())
    assert old['all_completed'] and len(old['runs']) == 6
    frozen = []
    for row in old['runs']:
        assert row['status'] == 'complete'
        verify_binding(row['full_record'])
        frozen.append(dict(label=row['label'], input_bits=row['input_bits'],
                           full_record=row['full_record']))
    verify_binding(old['saved_binding'])
    controls = [dict(key=key, value=0) for key in DEFAULT_CAPS]
    controls += [dict(key='max_bit_work', value=x) for x in (1, 100, 1000, 10000, 100000, 1000000)]
    controls += [dict(key='max_payload_bits', value=x) for x in (128, 1024, 8192, 65536)]
    controls += [dict(key=key, value=x) for key in ('max_total_cells', 'max_level_cells',
                 'max_transfers', 'max_terminal_records', 'max_stored_cuts') for x in (1, 4, 16)]
    value = dict(schema='shared-endpoint-grid-declaration-v1', sources=source_bindings(),
        input_summary=binding(OLD_SUMMARY), saved_external_roots=old['saved_binding'],
        large_inputs=frozen,
        small=dict(single_widths=[1, 2, 3, 4], pair_widths=[2, 3],
                   pair_vectors=[[1, 1], [1, 2], [3, 5]],
                   random_widths=[3, 4, 5, 6, 7, 8], random_batches_per_width=64,
                   max_random_records=8, projection_widths=[3, 4, 5, 6, 7, 8],
                   seed=202611280741, max_wall_seconds=900),
        caps=dict(small=dict(DEFAULT_CAPS),
                  large=dict(DEFAULT_CAPS, max_total_cells=2000000,
                             max_payload_bits=8000000000, max_bit_work=10**14),
                  controls=controls, diagnostic_rectangle_pairs=8000000),
        execution_policy='One pass; all six frozen normalized families; no selected seeds, source regeneration, automatic budget increase or rerun. CLI execution additionally requires --execute after parent approval.',
        scope='Exact endpoint-grid expression acquisition; small literal inverse controls, large rule replay only. External constants/root obligations remain separately bound and unevaluated.')
    write_new_json(path, value)
    return value


def load_declaration(path):
    value = json.loads(Path(path).read_text())
    assert value['schema'] == 'shared-endpoint-grid-declaration-v1'
    assert source_bindings() == value['sources']
    verify_binding(value['input_summary'])
    return value


def run_small(declaration, declaration_path, destination):
    from shared_endpoint_grid import fuse_endpoint_grid
    if destination.exists():
        raise FileExistsError(destination)
    failure_path = destination.with_name(destination.stem + '-failure.json.gz')
    if failure_path.exists():
        raise FileExistsError(failure_path)
    started = time.perf_counter()
    ledger, groups, work_totals = Counter(), Counter(), Counter()
    outcomes = hashlib.sha256()
    cap_records = []
    calls = 0
    all_passed, stopping_reason = True, None
    for label, N, items, output_count in small_cases(declaration):
        if time.perf_counter() - started > declaration['small']['max_wall_seconds']:
            all_passed, stopping_reason = False, 'declared_small_wall_budget'
            break
        result = None
        calls += 1
        try:
            result = fuse_endpoint_grid(N, items, output_count, caps=declaration['caps']['small'])
            assert result['status'] == 'complete', (label, result.get('reason'))
            replay(N, items, output_count, result, ledger, small=True)
        except Exception as error:
            write_new_gzip(failure_path, dict(label=label, N=N, inputs=items,
                output_count=output_count, result=result, error=repr(error),
                calls=calls, ledger=dict(ledger), sources=declaration['sources'],
                declaration_binding=binding(declaration_path)))
            raise
        groups[str(label[0])] += 1
        for key, amount in result['work'].items():
            work_totals[key] += amount
        outcome = dict(label=label, input_digest=digest([N, items, output_count]),
                       constant_outputs=result['constant_outputs'],
                       records_digest=digest(result['records']),
                       certificate_digest=digest(result['certificate']), work=result['work'])
        outcomes.update(canonical(outcome) + b'\n')
        if calls % 5000 == 0:
            print(json.dumps(dict(phase='small', calls=calls,
                                  seconds=time.perf_counter() - started)), flush=True)
    if all_passed:
        N, items, output_count = cap_input()
        for control in declaration['caps']['controls']:
            calls += 1
            caps = dict(declaration['caps']['small'], **{control['key']: control['value']})
            result = None
            try:
                result = fuse_endpoint_grid(N, items, output_count, caps=caps)
                replay(N, items, output_count, result, ledger, small=True)
            except Exception as error:
                write_new_gzip(failure_path, dict(control=control, N=N, inputs=items,
                    output_count=output_count, result=result, error=repr(error),
                    calls=calls, ledger=dict(ledger), declaration_binding=binding(declaration_path)))
                raise
            cap_records.append(dict(control=control, result=result))
            for key, amount in result['work'].items():
                work_totals[key] += amount
    value = dict(schema='shared-endpoint-grid-small-v1', all_passed=all_passed,
        stopping_reason=stopping_reason, producer_calls=calls, regular_calls=sum(groups.values()),
        family_counts=dict(groups), ledger=dict(ledger), summed_work_counters=dict(work_totals),
        summed_counter_scope='Every counter is summed over all calls, including per-call maxima; these sums are not peak memory or peak integer widths.',
        ordered_regular_outcome_sha256=outcomes.hexdigest(),
        cap_input=dict(N=cap_input()[0], records=cap_input()[1], output_count=cap_input()[2]),
        cap_records=cap_records, seconds=time.perf_counter() - started,
        sources=declaration['sources'], declaration_binding=binding(declaration_path),
        scope=declaration['scope'])
    write_new_json(destination, value)
    return value


def external_obligations(old, source_binding, declaration):
    metadata = old['source_metadata']
    count = len(old['output_names'])
    assert len(metadata['unchanged_root_terms']) == count
    assert len(metadata['unchanged_constants']) == count
    if old['label'].startswith('saved-'):
        assert old['source_records'] == []
        locator = dict(kind='saved_dyadic_decomposition_rows',
                       artifact=declaration['saved_external_roots'],
                       rows=metadata['saved_rows'],
                       root_field='large[row].plan.root_terms',
                       constant_field='large[row].plan.constant_parity')
    else:
        assert len(old['source_records']) == count
        for i, plan in enumerate(old['source_records']):
            assert plan['status'] == 'complete'
            assert len(plan['root_terms']) == metadata['unchanged_root_terms'][i]
            assert plan['constant_parity'] == metadata['unchanged_constants'][i]
        locator = dict(kind='bound_input_source_records', artifact=source_binding,
                       root_field='source_records[output_index].root_terms',
                       constant_field='source_records[output_index].constant_parity')
    return dict(output_names=old['output_names'],
                unchanged_normalizer_constant_outputs=old['result']['constant_outputs'],
                unchanged_source_constant_parities=metadata['unchanged_constants'],
                unchanged_root_obligation_counts=metadata['unchanged_root_terms'],
                source_metadata_sha256=digest(metadata), locator=locator,
                scope='All listed roots and constants remain outside the grid call and unchanged; no root value is acquired here.')


def fusion_distribution(result, output_count, ledger):
    """Completed-level counts; width span is not a connected-cascade claim."""
    rows = []
    for level in result['certificate']['levels']:
        if not level['transfers']:
            continue
        per_output = [0] * output_count
        nonempty_per_output = [0] * output_count
        nonempty = 0
        for transfer in level['transfers']:
            live = bool(transfer['incoming_indices'] and transfer['target_indices'])
            nonempty += int(live)
            for output in range(output_count):
                if transfer['outputs'] & (1 << output):
                    per_output[output] += 1
                    nonempty_per_output[output] += int(live)
                ledger['fusion_distribution_output_tests'] += 1
        rows.append(dict(bits=level['bits'], fusion_cells=len(level['transfers']),
                         nonempty_transfers=nonempty,
                         empty_transfers=len(level['transfers']) - nonempty,
                         transferred_output_incidences=sum(per_output),
                         by_output=per_output, nonempty_by_output=nonempty_per_output))
    return rows


def run_large(declaration, declaration_path, output_dir):
    from shared_endpoint_grid import fuse_endpoint_grid
    destination = output_dir / 'shared-endpoint-grid-large-summary.json'
    paths = [destination, output_dir / 'shared-endpoint-grid-large-progress.json']
    for item in declaration['large_inputs']:
        paths.extend(output_dir / ('shared-endpoint-grid-' + item['label'] + suffix)
                     for suffix in ('.json.gz', '-failure.json.gz'))
    for path in paths:
        if path.exists():
            raise FileExistsError(path)
    verify_binding(declaration['saved_external_roots'])
    for item in declaration['large_inputs']:
        verify_binding(item['full_record'])
    started = time.perf_counter()
    summary = dict(schema='shared-endpoint-grid-large-summary-v1',
                   declaration_binding=binding(declaration_path), sources=declaration['sources'],
                   input_summary=declaration['input_summary'], runs=[], producer_calls=0,
                   inverse_evaluation_calls=0, root_evaluation_calls=0,
                   scope='Exact acquisition and rule replay for all six bound normalized families; no large inverse/root evaluation or factor readout.')
    for source in declaration['large_inputs']:
        label = source['label']
        load_started = time.perf_counter()
        old = read_bound_gzip(source['full_record'])
        assert old['label'] == label and old['result']['status'] == 'complete'
        N, inputs, output_count = old['N'], old['result']['records'], len(old['output_names'])
        assert N.bit_length() == source['input_bits']
        external = external_obligations(old, source['full_record'], declaration)
        old_records_digest = digest(inputs)
        loading_seconds = time.perf_counter() - load_started
        metric_ledger, audit_ledger = Counter(), Counter()
        metric_started = time.perf_counter()
        before = expression_metrics(inputs, output_count,
                    declaration['caps']['diagnostic_rectangle_pairs'], metric_ledger)
        metric_seconds = time.perf_counter() - metric_started
        result = None
        summary['producer_calls'] += 1
        run_started = time.perf_counter()
        try:
            result = fuse_endpoint_grid(N, inputs, output_count, caps=declaration['caps']['large'])
            producer_seconds = time.perf_counter() - run_started
            audit_started = time.perf_counter()
            replay(N, inputs, output_count, result, audit_ledger, small=False)
            distribution = fusion_distribution(result, output_count, audit_ledger)
            audit_seconds = time.perf_counter() - audit_started
            after = None
            if result['status'] == 'complete':
                metric_started = time.perf_counter()
                after = expression_metrics(result['records'], output_count,
                          declaration['caps']['diagnostic_rectangle_pairs'], metric_ledger)
                metric_seconds += time.perf_counter() - metric_started
            entry = dict(label=label, input_bits=source['input_bits'], N=N,
                         input_binding=source['full_record'], input_records_sha256=old_records_digest,
                         input_record_count=len(inputs), output_count=output_count,
                         external_obligations=external, result=result,
                         before=before, after=after, audit_ledger=dict(audit_ledger),
                         completed_fusion_distribution=distribution,
                         distribution_scope='Only published completed levels. Width span does not assert a connected cascade; attempted counters can exceed these certified counts after a cap.',
                         diagnostic_ledger=dict(metric_ledger), input_loading_seconds=loading_seconds,
                         producer_seconds=producer_seconds, audit_seconds=audit_seconds,
                         diagnostic_seconds=metric_seconds,
                         scope=summary['scope'])
            if result['status'] == 'complete':
                entry['combined_constant_outputs'] = (external['unchanged_normalizer_constant_outputs']
                                                       ^ result['constant_outputs'])
                entry['constant_scope'] = 'Residual scalar constant only; separately bound source constants/root obligations remain present.'
        except Exception as error:
            write_new_gzip(output_dir / ('shared-endpoint-grid-' + label + '-failure.json.gz'),
                           dict(label=label, input_binding=source['full_record'],
                                result=result, error=repr(error), audit_ledger=dict(audit_ledger),
                                diagnostic_ledger=dict(metric_ledger), summary_at_failure=summary))
            raise
        packaging_started = time.perf_counter()
        sealed = write_new_gzip(output_dir / ('shared-endpoint-grid-' + label + '.json.gz'), entry)
        sealed['packaging_seconds'] = time.perf_counter() - packaging_started
        short = dict(label=label, input_bits=source['input_bits'], status=result['status'],
                     input_binding=source['full_record'], full_record=sealed,
                     before=before, after=after, work=result['work'],
                     producer_seconds=producer_seconds, audit_seconds=audit_seconds,
                     diagnostic_seconds=metric_seconds, input_loading_seconds=loading_seconds,
                     audit_ledger=dict(audit_ledger), diagnostic_ledger=dict(metric_ledger),
                     completed_fusion_distribution=distribution,
                     external_root_counts=external['unchanged_root_obligation_counts'],
                     output_names=external['output_names'])
        if result['status'] == 'resource_limit':
            short.update(reason=result['reason'], stage=result['stage'],
                         active_level=result['active_level'])
        else:
            short.update(constant_outputs=result['constant_outputs'],
                         combined_constant_outputs=entry['combined_constant_outputs'])
        summary['runs'].append(short)
        # This explicitly mutable progress file is separate from every frozen
        # per-family record; it is retained at its last state after completion.
        progress = output_dir / 'shared-endpoint-grid-large-progress.json'
        progress.write_text(json.dumps(summary, sort_keys=True, indent=2) + '\n')
        print(json.dumps(dict(label=label, status=result['status'],
              reason=result.get('reason'), completed_levels=result['work']['completed_levels'],
              cells=result['work']['total_cells'], transfers=result['work']['transfers'],
              terminal_records=result['work']['terminal_records'],
              producer_seconds=producer_seconds, audit_seconds=audit_seconds)), flush=True)
        del old, inputs, result, entry
    summary.update(all_audited=True,
                   all_completed=all(row['status'] == 'complete' for row in summary['runs']),
                   complete_calls=sum(row['status'] == 'complete' for row in summary['runs']),
                   resource_exits=sum(row['status'] == 'resource_limit' for row in summary['runs']),
                   seconds=time.perf_counter() - started)
    write_new_json(destination, summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    parser.add_argument('--output-dir', type=Path, default=RESULTS)
    parser.add_argument('--execute', action='store_true',
                        help='Required for numerical phases, after parent approval.')
    args = parser.parse_args()
    declaration_path = args.declaration.resolve()
    if args.phase == 'declare':
        value = declare(declaration_path)
        print(json.dumps(dict(declaration=binding(declaration_path), sources=value['sources'])))
        return
    if not args.execute:
        parser.error('numerical execution requires --execute and prior parent approval')
    declaration = load_declaration(declaration_path)
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    if args.phase == 'small':
        result = run_small(declaration, declaration_path,
                           output_dir / 'shared-endpoint-grid-small.json')
        print(json.dumps({key: result[key] for key in
                          ('all_passed', 'producer_calls', 'regular_calls', 'seconds')}))
    else:
        result = run_large(declaration, declaration_path, output_dir)
        print(json.dumps({key: result[key] for key in
                          ('all_audited', 'producer_calls', 'complete_calls', 'resource_exits', 'seconds')}))


if __name__ == '__main__':
    main()
