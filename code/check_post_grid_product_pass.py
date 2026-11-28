#!/usr/bin/env python3
"""Independent declared controls for one post-grid product pass.

No producer/helper numerical call is made at import or declaration. Numerical
phases require --execute after the parent has reviewed the frozen declaration.
"""

import argparse
from collections import Counter
from contextlib import contextmanager
import gc
import gzip
import hashlib
import json
from pathlib import Path
import random
import shutil
import sys
import time

import check_shared_inverse_residuals as frozen_verifier
from check_shared_endpoint_grid import expression_metrics


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'post-grid-product-pass-declaration.json'
GRID_SUMMARY = RESULTS / 'shared-endpoint-grid-large-summary.json'
CHUNK_BYTES = 32 * 1024 * 1024
SOURCES = ('post_grid_product_pass.py', 'check_post_grid_product_pass.py',
           'shared_inverse_residuals.py', 'check_shared_inverse_residuals.py',
           'check_shared_endpoint_grid.py', 'translated_inverse_reference.py',
           'inverse_dyadic_cancellation.py')


@contextmanager
def json_digit_guard():
    previous = sys.get_int_max_str_digits() if hasattr(sys, 'get_int_max_str_digits') else None
    if previous is not None and previous != 0 and previous < 20000:
        sys.set_int_max_str_digits(20000)
    try:
        yield
    finally:
        if previous is not None:
            sys.set_int_max_str_digits(previous)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def binding(path):
    path = Path(path).resolve()
    state, size = hashlib.sha256(), 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            size += len(block)
            state.update(block)
    return dict(path=str(path.relative_to(ROOT)), bytes=size, sha256=state.hexdigest())


def verify_binding(expected):
    actual = binding(ROOT / expected['path'])
    assert all(actual[k] == expected[k] for k in ('path', 'bytes', 'sha256'))
    return actual


def source_bindings():
    return {name: binding(ROOT / 'code' / name) for name in SOURCES}


def write_new_json(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')


def load_bound_gzip(expected):
    started = time.perf_counter()
    verify_binding(expected)
    raw_state = hashlib.sha256()
    raw_bytes = 0
    # Bind the decompressed bytes in a streaming pass before standard JSON load.
    with gzip.open(ROOT / expected['path'], 'rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            raw_state.update(block)
            raw_bytes += len(block)
    if 'uncompressed_bytes' in expected:
        assert raw_bytes == expected['uncompressed_bytes']
        assert raw_state.hexdigest() == expected['uncompressed_sha256']
    with gzip.open(ROOT / expected['path'], 'rt') as stream:
        value = json.load(stream)
    return value, dict(compressed_bytes=expected['bytes'], raw_bytes=raw_bytes,
                       binding_and_load_seconds=time.perf_counter() - started,
                       decompression_passes=2,
                       scope='Standard JSON load; physical resident memory is not measured or capped by this ledger.')


def record(bits, N, A, B, outputs=1):
    return dict(bits=bits, N=N, incoming_indices=A, target_indices=B, outputs=outputs)


def plain(item):
    return record(item['bits'], item['N'], [list(p) for p in item['incoming_indices']],
                  [list(p) for p in item['target_indices']], item['outputs'])


def literal(records, constant, ledger):
    answer = constant
    for item in records:
        value = 0
        modulus = 1 << item['bits']
        for lo, hi in item['incoming_indices']:
            for index in range(lo, hi):
                target = (item['N'] * pow(2 * index + 1, -1, modulus) % modulus) // 2
                value ^= int(any(a <= target < b for a, b in item['target_indices']))
                ledger['own_literal_inverse_values'] += 1
        if value:
            answer ^= item['outputs']
        ledger['own_literal_queries'] += 1
    return answer


def audit_batch(inputs, output_count, result, ledger, *, small=False):
    """Reuse the frozen independent verifier; add explicit cap-prefix replay."""
    assert result['status'] in ('complete', 'resource_limit')
    if result['status'] == 'complete':
        frozen_verifier.verify_certificate(inputs, output_count, result, ledger, literal=small)
        if small:
            assert literal(inputs, 0, ledger) == literal(result['records'], result['constant_outputs'], ledger)
        ledger['complete_batches_audited'] += 1
        return
    assert not any(key in result for key in ('records', 'record_node_ids', 'constant_outputs'))
    nodes, events = result['certificate']['nodes'], result['certificate']['events']
    assert [node['id'] for node in nodes] == list(range(len(nodes)))
    assert [event['id'] for event in events] == list(range(len(events)))
    active, introduced, input_indices = set(), set(), set()
    for event in events:
        parents, children = event['parents'], event['children']
        assert len(parents) == len(set(parents)) and len(children) == len(set(children))
        assert set(parents) <= active
        before = [frozen_verifier.node_record(nodes[i]) for i in parents]
        after = [frozen_verifier.node_record(nodes[i]) for i in children]
        delta = event['constant_outputs_delta']
        assert 0 <= delta < (1 << output_count)
        for item in after:
            frozen_verifier.validate_record(item, output_count)
        if event['kind'] == 'input':
            index = event['details']['input_index']
            assert index not in input_indices and not parents and delta == 0
            expected = plain(inputs[index])
            expected['N'] %= 1 << expected['bits']
            assert after == [expected]
            input_indices.add(index)
        else:
            frozen_verifier.verify_rule(event['kind'], before, after, delta, event['details'])
            if small:
                assert literal(before, 0, ledger) == literal(after, delta, ledger)
        assert not set(children) & introduced
        active.difference_update(parents)
        active.update(children)
        introduced.update(children)
        ledger['capped_certificate_events'] += 1
    assert introduced == set(range(len(nodes)))
    assert input_indices == set(range(len(input_indices)))
    assert result['work']['nodes'] == len(nodes) and result['work']['events'] == len(events)
    assert result['active_node_count'] == len(active)
    assert result['processed_input_records'] <= len(input_indices) <= len(inputs)
    assert result['reason'] in result['caps']
    assert all(result['work'][key] == 0 for key in ('inverse_calls', 'root_calls', 'chart_calls', 'dyadic_expansions'))
    ledger['resource_batches_audited'] += 1


def xor_intervals(masks, ledger):
    """Independent parity of interval cover counts, with canonical output."""
    transitions = Counter()
    for mask in masks:
        for left, right in mask:
            transitions[left] += 1
            transitions[right] -= 1
            ledger['recompression_endpoints_read'] += 2
    points = sorted(transitions)
    depth, answer = 0, []
    for i, left in enumerate(points):
        depth += transitions[left]
        assert depth >= 0
        if i + 1 < len(points) and depth % 2:
            right = points[i + 1]
            if answer and answer[-1][1] == left:
                answer[-1][1] = right
            else:
                answer.append([left, right])
        ledger['recompression_sweep_points'] += 1
    assert depth == 0
    return answer


def recompression_key(item, pass_index):
    fixed = 'incoming_indices' if pass_index == 1 else 'target_indices'
    return item['bits'], item['N'], item['outputs'], tuple(map(tuple, item[fixed]))


def audit_group(source, event, pass_index, seen_ids, seen_keys, destination, ledger, *, small=False):
    ids = event['input_ids']
    assert ids and len(ids) == len(set(ids)) and not set(ids) & seen_ids
    assert ids == sorted(ids)
    assert all(type(i) is int and 0 <= i < len(source) for i in ids)
    items = [source[i] for i in ids]
    key = recompression_key(items[0], pass_index)
    assert key not in seen_keys
    assert all(recompression_key(item, pass_index) == key for item in items)
    variable = 'target_indices' if pass_index == 1 else 'incoming_indices'
    mask = xor_intervals([item[variable] for item in items], ledger)
    expected = plain(items[0])
    expected[variable] = mask
    if not expected['incoming_indices'] or not expected['target_indices']:
        expected = None
    actual = event['record']
    if expected is None:
        assert actual is None and event['output_id'] is None
    else:
        assert plain(actual) == expected
        assert event['output_id'] == len(destination)
        destination.append(expected)
    if small:
        width = items[0]['bits']
        if width <= 12:
            points = range(1 << (width - 1))
        else:
            points = sorted({0, *((endpoint + shift)
                for item in items for pair in item[variable] for endpoint in pair
                for shift in (-1, 0) if 0 <= endpoint + shift < (1 << (width - 1)))})
        for point in points:
            lhs = 0
            for item in items:
                lhs ^= int(any(a <= point < b for a, b in item[variable]))
            rhs = int(any(a <= point < b for a, b in mask))
            assert lhs == rhs
            ledger['literal_recompression_memberships'] += 1
        assert literal(items, 0, ledger) == literal([] if expected is None else [expected], 0, ledger)
    seen_ids.update(ids)
    seen_keys.add(key)
    ledger['recompression_groups_audited'] += 1


def mask_from_bits(values):
    output, start = [], None
    for i, value in enumerate([*values, False]):
        if value and start is None:
            start = i
        elif not value and start is not None:
            output.append([start, i])
            start = None
    return output


def small_cases(declaration):
    spec = declaration['small']
    yield ('empty',), [], 0
    width = spec['wide_integer_bits']
    lower = (1 << (width - 2)) - 2
    yield ('wide_integer_archive', width), [record(width, 1, [[lower, lower + 1]], [[lower, lower + 1]])], 1
    for width in spec['single_widths']:
        size = 1 << (width - 1)
        masks = [[]] + [[[lo, hi]] for lo in range(size) for hi in range(lo + 1, size + 1)]
        for N in range(1, 1 << width, 2):
            for ai, A in enumerate(masks):
                for bi, B in enumerate(masks):
                    yield ('single', width, N, ai, bi), [record(width, N, A, B)], 1
    rng = random.Random(spec['seed'])
    for width in spec['random_widths']:
        size = 1 << (width - 1)
        for trial in range(spec['random_batches_per_width']):
            items = []
            for _ in range(rng.randrange(1, spec['max_random_records'] + 1)):
                A = mask_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                B = mask_from_bits([bool(rng.getrandbits(1)) for _ in range(size)])
                items.append(record(width, 2 * rng.randrange(size) + 1,
                                    A, B, rng.randrange(1, 8)))
            yield ('random', width, trial), items, 3
    for count in spec['boundary_counts']:
        items = [record(6, (3, 35)[i % 2], [[0, 11]], [[2, 15]],
                        (1, 2, 3, 5, 7)[i % 5]) for i in range(count)]
        yield ('batch_boundary', count), items, 3
    for width in spec['group_widths']:
        size = 1 << (width - 1)
        # Multiple source/target unions, identical keys, cancellation, and
        # unequal output vectors remain distinct grouping coordinates.
        items = []
        for coefficient in (1, 3, 5):
            for A in ([[0, size // 2]], [[size // 4, size]],
                      [[0, size // 4], [3 * size // 4, size]]):
                for B in ([[0, 3 * size // 4]], [[size // 4, size]],
                          [[0, size // 4], [size // 2, size]]):
                    items.append(record(width, 1, A, B, coefficient))
        items += [plain(items[0]), plain(items[-1])]
        yield ('two_axis_groups', width), items, 3


def cap_inputs():
    # Three fixed batches ensure a helper cap does not silently stop later
    # independent batches. Source acquisition and fatal outer caps may stop.
    return [record(6, (3, 35)[i % 2], [[0, 11]], [[2, 15]],
                   (1, 3, 5)[i % 3]) for i in range(257)], 3


def archive_events(manifest, expected_directory, ledger):
    if manifest is None:
        return
    directory = Path(manifest['directory'])
    if not directory.is_absolute():
        directory = ROOT / directory
    assert directory.resolve() == Path(expected_directory).resolve()
    assert manifest['raw_chunk_bytes'] == CHUNK_BYTES
    total_state, total_size, lines = hashlib.sha256(), 0, 0
    pending = bytearray()
    line_start = 0
    for chunk_index, chunk in enumerate(manifest['chunks']):
        assert chunk['raw_offset'] == total_size
        assert chunk['file'] == 'part-%06d.jsonl.gz' % chunk_index
        path = directory / chunk['file']
        sealed = binding(path)
        assert sealed['bytes'] == chunk['compressed_bytes'] and sealed['sha256'] == chunk['sha256']
        state, size = hashlib.sha256(), 0
        with gzip.open(path, 'rb') as stream:
            for block in iter(lambda: stream.read(1 << 20), b''):
                state.update(block)
                total_state.update(block)
                size += len(block)
                total_size += len(block)
                pending.extend(block)
                while True:
                    end = pending.find(b'\n')
                    if end < 0:
                        break
                    raw = bytes(pending[:end])
                    del pending[:end + 1]
                    event = json.loads(raw)
                    locator = dict(line=lines, raw_offset=line_start,
                                   raw_bytes=len(raw) + 1,
                                   value_sha256=hashlib.sha256(raw).hexdigest())
                    lines += 1
                    line_start += len(raw) + 1
                    ledger['archive_jsonl_records_read'] += 1
                    yield event, locator
        assert size == chunk['raw_bytes'] and state.hexdigest() == chunk['raw_sha256']
        assert 0 < size <= CHUNK_BYTES
        if chunk_index + 1 < len(manifest['chunks']):
            assert size == CHUNK_BYTES
        ledger['archive_chunks_verified'] += 1
        ledger['archive_compressed_bytes_read'] += chunk['compressed_bytes']
        ledger['archive_raw_bytes_read'] += size
    assert not pending
    assert total_size == manifest['raw_bytes'] and total_state.hexdigest() == manifest['raw_sha256']
    assert lines == manifest['lines']


def audit_run(inputs, output_count, result, directory, ledger, *, small=False):
    assert result['status'] in ('complete', 'resource_limit')
    assert result['batch_size'] == 128
    total_batches = (len(inputs) + 127) // 128
    assert result['total_batches'] == total_batches
    assert 0 <= result['attempted_batches'] <= total_batches
    assert result['unattempted_batch_range'] == [result['attempted_batches'], result['total_batches']]
    assert not result['attempted_batches'] or result['total_batches'] == total_batches
    assert result['total_charged_bit_work'] == (result['outer_work']['bit_work']
                      + result['normalizer_summed_counters'].get('bit_work', 0))
    assert all(result['outer_work'][name] == 0 for name in ('inverse_calls', 'root_calls', 'grid_calls'))
    sources = {'post': [], 'horizontal': [], 'recompressed': []}
    constant, batch_number, helper_failure = 0, 0, False
    helper_sums, helper_peaks = Counter(), Counter()
    helper_statuses, locators = [], []
    groups_seen = {1: (set(), set()), 2: (set(), set())}
    last_group_key = {1: None, 2: None}
    group_counts = Counter()
    completed_stages, seen_header, seen_footer = {}, False, False

    def handle_batch(event, locator=None):
        nonlocal constant, batch_number, helper_failure
        assert event['kind'] == 'batch' and event['batch'] == batch_number
        start = 128 * batch_number
        end = min(start + 128, len(inputs))
        assert event['start'] == start and event['end'] == end and start < end
        batch = inputs[start:end]
        assert event['input_sha256'] == digest(batch)
        answer = event['result']
        assert answer['caps'] == result['normalizer_caps']
        audit_batch(batch, output_count, answer, ledger, small=small)
        if small and any(item['bits'] > 4096 for item in batch):
            stack = [answer]
            maximum = 0
            while stack:
                item = stack.pop()
                if type(item) is int:
                    maximum = max(maximum, abs(item).bit_length())
                elif isinstance(item, dict):
                    stack.extend(item.values())
                elif isinstance(item, (tuple, list)):
                    stack.extend(item)
            ledger['max_wide_helper_integer_bits'] = max(ledger['max_wide_helper_integer_bits'], maximum)
            assert maximum >= 16382
        for key, value in answer['work'].items():
            helper_sums[key] += value
            if key.startswith(('max_', 'peak_')) or key == 'payload_bits':
                helper_peaks[key] = max(helper_peaks[key], value)
        helper_statuses.append(answer['status'])
        if answer['status'] == 'complete' and not helper_failure:
            sources['post'].extend(plain(x) for x in answer['records'])
            constant ^= answer['constant_outputs']
        elif answer['status'] == 'resource_limit':
            helper_failure = True
            sources['post'].clear()
            constant = 0
        if locator is not None:
            locators.append(dict(batch=batch_number, start=start, end=end,
                                 status=answer['status'], archive=locator,
                                 bit_work=answer['work']['bit_work'], reason=answer.get('reason')))
        batch_number += 1

    for event, locator in archive_events(result['archive'], directory, ledger):
        assert not seen_footer
        kind = event['kind']
        if kind == 'header':
            assert not seen_header and locator['line'] == 0
            assert event['schema'] == 'post-grid-product-pass-v1'
            assert event['input_records'] == len(inputs) and event['output_count'] == output_count
            assert event['input_sha256'] == digest(inputs)
            assert event['batch_size'] == 128 and event['total_batches'] == total_batches
            assert event['outer_caps'] == result['outer_caps']
            assert event['normalizer_caps'] == result['normalizer_caps']
            source_seal = binding(ROOT / 'code/shared_inverse_residuals.py')
            assert event['normalizer_sha256'] == source_seal['sha256']
            ledger['normalizer_source_bytes_hashed'] += source_seal['bytes']
            seen_header = True
        elif kind == 'batch':
            assert seen_header and not completed_stages
            handle_batch(event, locator)
        elif kind == 'stage_end':
            assert batch_number == total_batches and all(x == 'complete' for x in helper_statuses)
            name = event['stage']
            expected_order = ('post', 'horizontal', 'recompressed')
            assert name == expected_order[len(completed_stages)]
            if name != 'post':
                pass_index = 1 if name == 'horizontal' else 2
                parent = sources['post' if pass_index == 1 else 'horizontal']
                assert groups_seen[pass_index][0] == set(range(len(parent)))
            encoded = canonical(sources[name])
            expected = dict(records=len(sources[name]), sha256=hashlib.sha256(encoded).hexdigest(), json_bytes=len(encoded))
            assert {key: event[key] for key in expected} == expected
            completed_stages[name] = expected
        elif kind == 'recompression_group':
            pass_index = event['pass_id']
            assert pass_index in (1, 2)
            assert len(completed_stages) == pass_index
            parent_name = 'post' if pass_index == 1 else 'horizontal'
            child_name = 'horizontal' if pass_index == 1 else 'recompressed'
            assert event['fixed_axis'] == ('incoming_indices' if pass_index == 1 else 'target_indices')
            assert event['group'] == group_counts[pass_index]
            audit_group(sources[parent_name], event, pass_index,
                        *groups_seen[pass_index], sources[child_name], ledger, small=small)
            current_key = recompression_key(sources[parent_name][event['input_ids'][0]], pass_index)
            if last_group_key[pass_index] is not None:
                assert last_group_key[pass_index] < current_key
                ledger['recompression_key_order_checks'] += 1
            last_group_key[pass_index] = current_key
            group_counts[pass_index] += 1
        elif kind == 'footer':
            assert event['attempted_batches'] == batch_number
            assert event['stages'] == completed_stages
            if event['status'] == 'complete':
                assert list(completed_stages) == ['post', 'horizontal', 'recompressed']
                assert event['constant_outputs'] == constant
            else:
                assert event['status'] == 'resource_limit' and event['reason'] == 'batch_resource_limit'
                assert batch_number == total_batches and any(x == 'resource_limit' for x in helper_statuses)
                assert not completed_stages
            assert event['status'] == result['status']
            seen_footer = True
        else:
            raise AssertionError(('unknown archive event', kind))
    assert locators == result['batches']
    if result.get('pending_batch') is not None:
        assert not seen_footer and result['status'] == 'resource_limit'
        handle_batch(result['pending_batch'])
        ledger['pending_unarchived_batches_checked'] += 1
    assert batch_number == result['attempted_batches']
    assert dict(helper_sums) == result['normalizer_summed_counters']
    assert dict(helper_peaks) == result['normalizer_peak_counters']
    assert completed_stages == result['stages']
    assert result['outer_work']['complete_batches'] == helper_statuses.count('complete')
    assert result['outer_work']['capped_batches'] == helper_statuses.count('resource_limit')
    assert result['outer_work']['recompression_groups'] == sum(group_counts.values())
    if result['status'] == 'complete':
        assert seen_header and seen_footer and batch_number == total_batches
        assert result['constant_outputs'] == constant
        assert [plain(x) for x in result['records']] == sources['recompressed']
        if small:
            expected = literal(inputs, 0, ledger)
            for name in ('post', 'horizontal', 'recompressed'):
                assert literal(sources[name], constant, ledger) == expected
        ledger['complete_wrappers_audited'] += 1
        return dict(stages=sources, constant_outputs=constant)
    assert 'records' not in result and 'constant_outputs' not in result
    if result['reason'] == 'batch_resource_limit':
        assert seen_footer and batch_number == total_batches
    else:
        assert result['reason'] in result['outer_caps']
    ledger['resource_wrappers_audited'] += 1
    return None


def save_return(directory, value):
    """Separately charged, bounded-chunk preservation of the wrapper return.

    In particular this retains any acquired but unarchived helper result after
    a fatal producer archive cap. It does not raise or bypass that producer cap.
    """
    directory = Path(directory)
    directory.mkdir()
    chunks, raw_offset, raw_size = [], 0, 0
    total_hash, chunk_hash = hashlib.sha256(), hashlib.sha256()
    raw_stream = compressed = path = None
    started = time.perf_counter()
    encoder_pieces = 0

    def close():
        nonlocal raw_stream, compressed, raw_offset, raw_size, chunk_hash
        if compressed is None:
            return
        compressed.close()
        raw_stream.close()
        sealed = binding(path)
        chunks.append(dict(file=path.name, raw_offset=raw_offset, raw_bytes=raw_size,
                           raw_sha256=chunk_hash.hexdigest(),
                           compressed_bytes=sealed['bytes'], sha256=sealed['sha256']))
        raw_offset += raw_size
        raw_size, chunk_hash = 0, hashlib.sha256()
        raw_stream = compressed = None

    def emit(block):
        nonlocal raw_stream, compressed, raw_size, path
        position = 0
        while position < len(block):
            if compressed is None:
                path = directory / ('part-%06d.jsonl.gz' % len(chunks))
                raw_stream = path.open('xb')
                compressed = gzip.GzipFile(filename='', fileobj=raw_stream, mode='wb', mtime=0, compresslevel=6)
            take = min(CHUNK_BYTES - raw_size, len(block) - position)
            piece = block[position:position + take]
            compressed.write(piece)
            chunk_hash.update(piece)
            total_hash.update(piece)
            raw_size += take
            position += take
            if raw_size == CHUNK_BYTES:
                close()

    for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
        emit(text.encode())
        encoder_pieces += 1
    emit(b'\n')
    close()
    return dict(directory=str(directory.relative_to(ROOT)), raw_chunk_bytes=CHUNK_BYTES,
                chunks=chunks, raw_bytes=raw_offset, raw_sha256=total_hash.hexdigest(), lines=1,
                encoder_pieces=encoder_pieces, seconds=time.perf_counter() - started,
                scope='Checker archival work, separate from producer budgets and counters.')


def reduced_return(result):
    value = {key: item for key, item in result.items() if key != 'records'}
    if result['status'] == 'complete':
        value['final_records_count'] = len(result['records'])
        value['final_records_sha256'] = digest(result['records'])
        value['records_locator'] = 'Reconstruct pass_id2 groups in the producer archive in output_id order.'
    return value


def declare(path):
    from post_grid_product_pass import DEFAULT_OUTER_CAPS, DEFAULT_NORMALIZER_CAPS
    if Path(path).exists():
        raise FileExistsError(path)
    old = json.loads(GRID_SUMMARY.read_text())
    assert old['all_completed'] and len(old['runs']) == 6
    fixtures = []
    for row in old['runs']:
        verify_binding(row['full_record'])
        verify_binding(row['input_binding'])
        fixtures.append(dict(label=row['label'], input_bits=row['input_bits'],
                             grid=row['full_record'], pregrid=row['input_binding']))
    caps = dict(outer=dict(DEFAULT_OUTER_CAPS), normalizer=dict(DEFAULT_NORMALIZER_CAPS))
    controls = [dict(layer=layer, key=key, value=0)
                for layer in ('outer', 'normalizer') for key in caps[layer]]
    controls += [dict(layer='outer', key=key, value=value)
                 for key, values in [('max_bit_work', [1, 1000, 100000, 1000000, 10000000]),
                                     ('max_archive_bytes', [1, 1000, 10000, 100000]),
                                     ('max_payload_bits', [1024, 2097152, 4194304]),
                                     ('max_retained_records', [1, 2])]
                 for value in values]
    controls += [dict(layer='normalizer', key='max_bit_work', value=value)
                 for value in (1, 100, 1000, 5000, 10000, 100000)]
    value = dict(schema='post-grid-product-pass-declaration-v1', sources=source_bindings(),
        grid_summary=binding(GRID_SUMMARY), large_inputs=fixtures,
        batch_size=128, raw_chunk_bytes=CHUNK_BYTES,
        small=dict(single_widths=[1, 2, 3], random_widths=[3, 4, 5, 6, 7, 8],
                   random_batches_per_width=16, max_random_records=16,
                   boundary_counts=[0, 1, 127, 128, 129, 255, 256, 257],
                   group_widths=[3, 4, 5, 6, 7], seed=202611280912,
                   max_wall_seconds=900, wide_integer_bits=8192,
                   wide_start_json_digit_limit=4300, wide_outer_bit_work=10**14,
                   archive_policy='Regular successes: audit full temporary archives, retain recipe/hash chain and aggregate work, then remove only those new temporary files. Every cap/failure archive and wrapper return is retained.'),
        caps=dict(small=caps, large=dict(outer=dict(DEFAULT_OUTER_CAPS,
                  max_payload_bits=8000000000, max_bit_work=10**16),
                  normalizer=dict(DEFAULT_NORMALIZER_CAPS, max_bit_work=10**13)), controls=controls,
                  diagnostic_rectangle_pairs=8000000),
        policy='One fixed128-record pass. Every batchonce after helpercaps; fatal outercaps may stop later batches and are retained. Exactly two global coefficient-key mask-XOR passes after all batches complete, with no product rerun. All six families attempted once.',
        scope='Acquisition and exact expression preservation only. No large inverse/root evaluation or factor readout. External source/grid constants and roots remain bound.')
    write_new_json(path, value)
    return value


def load_declaration(path):
    value = json.loads(Path(path).read_text())
    assert value['schema'] == 'post-grid-product-pass-declaration-v1'
    assert value['sources'] == source_bindings()
    verify_binding(value['grid_summary'])
    return value


def run_small(declaration, declaration_path, output_dir):
    from post_grid_product_pass import post_grid_product_pass
    destination = output_dir / 'post-grid-product-pass-small.json'
    workspace = output_dir / 'post-grid-product-pass-small-archives'
    if destination.exists() or workspace.exists():
        raise FileExistsError(destination if destination.exists() else workspace)
    workspace.mkdir()
    ledger, families, outer_sums, helper_sums = Counter(), Counter(), Counter(), Counter()
    calls, chain, cap_results = 0, hashlib.sha256(), []
    all_passed, stop_reason = True, None
    started = time.perf_counter()

    def run_one(label, inputs, q, caps, keep):
        nonlocal calls
        calls += 1
        case_directory = workspace / ('case-%05d' % calls)
        case_directory.mkdir()
        archive_directory = case_directory / 'producer'
        result = None
        try:
            previous_limit = None
            if label[0] == 'wide_integer_archive' and hasattr(sys, 'set_int_max_str_digits'):
                previous_limit = sys.get_int_max_str_digits()
                sys.set_int_max_str_digits(declaration['small']['wide_start_json_digit_limit'])
            try:
                result = post_grid_product_pass(inputs, q, archive_directory, caps=caps)
                if previous_limit is not None:
                    assert sys.get_int_max_str_digits() == declaration['small']['wide_start_json_digit_limit']
            finally:
                if previous_limit is not None:
                    sys.set_int_max_str_digits(previous_limit)
            if not keep:
                assert result['status'] == 'complete', (label, result.get('reason'))
            with json_digit_guard():
                audit_run(inputs, q, result, archive_directory, ledger, small=True)
        except Exception as error:
            failure = dict(label=label, inputs=inputs, output_count=q, error=repr(error),
                           result=result, calls=calls, ledger=dict(ledger),
                           declaration_binding=binding(declaration_path))
            with json_digit_guard():
                save_return(case_directory / 'failure-return', failure)
            raise
        outcome = dict(label=label, input_sha256=digest(inputs), output_count=q,
                       result=reduced_return(result))
        for key, count in result['outer_work'].items():
            outer_sums[key] += count
        for key, count in result['normalizer_summed_counters'].items():
            helper_sums[key] += count
        if keep:
            with json_digit_guard():
                manifest = save_return(case_directory / 'return', outcome)
            cap_results.append(dict(label=label, status=result['status'], reason=result.get('reason'),
                                    attempted_batches=result['attempted_batches'],
                                    producer_archive=result['archive'], return_archive=manifest))
        else:
            # Archive content is location-independent; normalize only its
            # temporary locator in the successful-outcome hash recipe.
            if outcome['result']['archive'] is not None:
                outcome['result']['archive'] = dict(outcome['result']['archive'], directory='producer')
            chain.update(canonical(outcome) + b'\n')
            shutil.rmtree(case_directory)
        return result

    for label, inputs, q in small_cases(declaration):
        if time.perf_counter() - started > declaration['small']['max_wall_seconds']:
            all_passed, stop_reason = False, 'declared_small_wall_budget'
            break
        caps = {layer: dict(values) for layer, values in declaration['caps']['small'].items()}
        if label[0] == 'wide_integer_archive':
            caps['outer']['max_bit_work'] = declaration['small']['wide_outer_bit_work']
        run_one(label, inputs, q, caps, False)
        families[label[0]] += 1
        if calls % 100 == 0:
            print(json.dumps(dict(phase='small', calls=calls, seconds=time.perf_counter() - started)), flush=True)
    if all_passed:
        inputs, q = cap_inputs()
        for control_index, control in enumerate(declaration['caps']['controls']):
            caps = {layer: dict(values) for layer, values in declaration['caps']['small'].items()}
            caps[control['layer']][control['key']] = control['value']
            run_one(('cap', control_index, control), inputs, q, caps, True)
    value = dict(schema='post-grid-product-pass-small-v1', all_passed=all_passed,
                 stopping_reason=stop_reason, wrapper_calls=calls,
                 regular_calls=sum(families.values()), family_counts=dict(families),
                 ledger=dict(ledger), outer_summed_counters=dict(outer_sums),
                 helper_summed_counters=dict(helper_sums), cap_results=cap_results,
                 ordered_regular_outcome_sha256=chain.hexdigest(),
                 declaration_binding=binding(declaration_path), sources=declaration['sources'],
                 seconds=time.perf_counter() - started, scope=declaration['scope'])
    write_new_json(destination, value)
    return value


def run_large(declaration, declaration_path, output_dir):
    from post_grid_product_pass import post_grid_product_pass
    destination = output_dir / 'post-grid-product-pass-large-summary.json'
    workspace = output_dir / 'post-grid-product-pass-large-archives'
    progress = output_dir / 'post-grid-product-pass-large-progress.json'
    if destination.exists() or workspace.exists() or progress.exists():
        raise FileExistsError('large destination artifacts already exist')
    workspace.mkdir()
    for fixture in declaration['large_inputs']:
        verify_binding(fixture['grid'])
        verify_binding(fixture['pregrid'])
    started = time.perf_counter()
    summary = dict(schema='post-grid-product-pass-large-summary-v1',
                   declaration_binding=binding(declaration_path), sources=declaration['sources'],
                   wrapper_calls=0, runs=[], large_inverse_calls=0, large_root_calls=0,
                   scope=declaration['scope'])
    for fixture in declaration['large_inputs']:
        label = fixture['label']
        case_directory = workspace / label
        case_directory.mkdir()
        archive_directory = case_directory / 'producer'
        with json_digit_guard():
            grid, grid_load = load_bound_gzip(fixture['grid'])
        assert grid['label'] == label and grid['result']['status'] == 'complete'
        inputs = grid['result']['records']
        q = grid['output_count']
        external = grid['external_obligations']
        assert grid['input_binding'] == fixture['pregrid']
        existing_constant = grid['combined_constant_outputs']
        grid_constant = grid['result']['constant_outputs']
        N = grid['N']
        assert N.bit_length() == fixture['input_bits']
        del grid
        gc.collect()
        # Retain only terminal records and small bound metadata before loading
        # the previous representation; duplicate grid certificates are released.
        with json_digit_guard():
            pregrid, pregrid_load = load_bound_gzip(fixture['pregrid'])
        assert pregrid['label'] == label and pregrid['result']['status'] == 'complete'
        assert len(pregrid['output_names']) == q
        assert pregrid['result']['constant_outputs'] ^ grid_constant == existing_constant
        metric_ledger, audit_ledger = Counter(), Counter()
        metric_started = time.perf_counter()
        metrics = {'pregrid': expression_metrics(pregrid['result']['records'], q,
                     declaration['caps']['diagnostic_rectangle_pairs'], metric_ledger),
                   'grid': expression_metrics(inputs, q,
                     declaration['caps']['diagnostic_rectangle_pairs'], metric_ledger)}
        diagnostic_seconds = time.perf_counter() - metric_started
        del pregrid
        gc.collect()
        result = None
        summary['wrapper_calls'] += 1
        producer_started = time.perf_counter()
        try:
            result = post_grid_product_pass(inputs, q, archive_directory,
                                            caps=declaration['caps']['large'])
            producer_seconds = time.perf_counter() - producer_started
            audit_started = time.perf_counter()
            with json_digit_guard():
                acquired = audit_run(inputs, q, result, archive_directory, audit_ledger, small=False)
            audit_seconds = time.perf_counter() - audit_started
            if acquired is not None:
                metric_started = time.perf_counter()
                for name in ('post', 'horizontal', 'recompressed'):
                    metrics[name] = expression_metrics(acquired['stages'][name], q,
                        declaration['caps']['diagnostic_rectangle_pairs'], metric_ledger)
                diagnostic_seconds += time.perf_counter() - metric_started
            else:
                for name in ('post', 'horizontal', 'recompressed'):
                    metrics[name] = None
            wrapper_return = reduced_return(result)
            wrapper_return.update(input_binding=fixture['grid'],
                pregrid_binding=fixture['pregrid'], external_obligations=external,
                unchanged_residual_constant_outputs=existing_constant,
                input_records_sha256=digest(inputs), output_count=q)
            if acquired is not None:
                wrapper_return['combined_residual_constant_outputs'] = existing_constant ^ acquired['constant_outputs']
            with json_digit_guard():
                returned = save_return(case_directory / 'return', wrapper_return)
            row = dict(label=label, input_bits=fixture['input_bits'], status=result['status'],
                       reason=result.get('reason'), stage=result['stage'],
                       input_binding=fixture['grid'], pregrid_binding=fixture['pregrid'],
                       producer_archive=result['archive'], return_archive=returned,
                       input_loads=dict(grid=grid_load, pregrid=pregrid_load),
                       metrics=metrics, diagnostic_ledger=dict(metric_ledger),
                       audit_ledger=dict(audit_ledger), producer_seconds=producer_seconds,
                       audit_seconds=audit_seconds, diagnostic_seconds=diagnostic_seconds,
                       total_batches=result['total_batches'], attempted_batches=result['attempted_batches'],
                       unattempted_batch_range=result['unattempted_batch_range'],
                       outer_work=result['outer_work'], helper_summed_counters=result['normalizer_summed_counters'],
                       helper_peak_counters=result['normalizer_peak_counters'],
                       total_charged_bit_work=result['total_charged_bit_work'],
                       external_root_counts=external['unchanged_root_obligation_counts'],
                       output_names=external['output_names'])
            if acquired is not None:
                row['constant_outputs'] = acquired['constant_outputs']
                row['combined_residual_constant_outputs'] = wrapper_return['combined_residual_constant_outputs']
        except Exception as error:
            with json_digit_guard():
                save_return(case_directory / 'failure', dict(label=label,
                    input_binding=fixture['grid'], result=result, error=repr(error),
                    audit_ledger=dict(audit_ledger), summary_at_failure=summary))
            raise
        summary['runs'].append(row)
        progress.write_text(json.dumps(summary, sort_keys=True, indent=2) + '\n')
        print(json.dumps(dict(label=label, status=result['status'], reason=result.get('reason'),
              attempted_batches=result['attempted_batches'],
              complete_batches=result['outer_work']['complete_batches'],
              capped_batches=result['outer_work']['capped_batches'],
              post_records=result['stages'].get('post', {}).get('records'),
              final_records=result['stages'].get('recompressed', {}).get('records'),
              producer_seconds=producer_seconds, audit_seconds=audit_seconds)), flush=True)
        del inputs, result, acquired, wrapper_return
        gc.collect()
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
    parser.add_argument('--execute', action='store_true')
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
        result = run_small(declaration, declaration_path, output_dir)
        print(json.dumps({key: result[key] for key in ('all_passed', 'wrapper_calls', 'regular_calls', 'seconds')}))
    else:
        result = run_large(declaration, declaration_path, output_dir)
        print(json.dumps({key: result[key] for key in ('all_audited', 'wrapper_calls', 'complete_calls', 'resource_exits', 'seconds')}))


if __name__ == '__main__':
    main()


# Batch/recompression policy and declared phases follow the producer's frozen
# API. The definitions above make no producer/helper numerical calls at import.
