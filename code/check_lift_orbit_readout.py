#!/usr/bin/env python3
"""Independent controls for the proposed sparse structural-grid readout.

This file is being prepared before the producer declaration. Its matrix
oracle assembles the original equation menu, not the sparse parameterization.
No numerical phase may run without a bound declaration and explicit --execute.
Large replay must not call literal inverse enumeration or the dense oracle.
"""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
import gc
import gzip
import hashlib
import json
from pathlib import Path
import random
import re
import sys
import time


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'lift-orbit-readout-declaration.json'
FIELDS = ('bits', 'N', 'incoming_indices', 'target_indices', 'outputs')
SOURCES = ('lift_orbit_readout.py', 'check_lift_orbit_readout.py')
FROZEN_PRODUCER_SHA256 = '47fa9473e8e11a176f4a126e44de9f77bb5325d7493f7f81b415b9f0fa1830b6'
POST_SUMMARY = RESULTS / 'post-grid-product-pass-large-summary.json'
CHUNK_BYTES = 32 * 1024 * 1024

# Proposed controls only. They become a declaration only when the reviewed
# `declare` phase writes an immutable source-bound artifact.
PROPOSED_SMALL = dict(single_widths=[1, 2, 3], mixed_seed=202611280105,
                      mixed_cases=64, mixed_max_bits=6,
                      matrix_max_columns=12000, max_wall_seconds=900)
CALLER_ROOT_CAPS = dict(max_word_bits=8192, max_input_bits=16384,
                       max_outputs=4096, max_terms=100000,
                       max_intervals=500000, max_root_trials=200000,
                       max_payload_bits=2000000000, max_bit_work=10000000000000)


class CallerRootLimit(Exception):
    pass


class ArtifactLimit(Exception):
    def __init__(self, reason, work):
        super().__init__(reason)
        self.work = dict(work)


class CallerRootMeter:
    def __init__(self, caps):
        self.caps = dict(CALLER_ROOT_CAPS, **caps)
        if set(self.caps) != set(CALLER_ROOT_CAPS) or any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('invalid caller-root caps')
        self.work = Counter()

    def charge(self, label, amount):
        assert type(amount) is int and amount >= 0
        self.work[label] += amount
        self.work['bit_work'] += amount
        if self.work['bit_work'] > self.caps['max_bit_work']:
            raise CallerRootLimit('max_bit_work')

    def reserve(self, amount):
        if self.work['payload_bits'] + amount > self.caps['max_payload_bits']:
            raise CallerRootLimit('max_payload_bits')
        self.charge('payload_acquisition_bit_work', amount)
        self.work['payload_bits'] += amount

    def integer(self, value):
        if type(value) is not int:
            raise ValueError('integer root descriptor field required')
        width = max(1, value.bit_length())
        if width > self.caps['max_input_bits']:
            raise CallerRootLimit('max_input_bits')
        self.charge('input_integer_bit_work', width)
        return width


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


def read_caller_roots(N, output_terms, caps=None):
    """Separate public stage for the frozen *untranslated* root schema.

    `origin` is a trace-node identifier, never a coordinate translation.
    Only the four declared involutive scales are accepted. Prefix parity
    requires the separately acquired residual and source constant as well.
    """
    meter = CallerRootMeter(caps or {})
    towers, term_certificates = [], []
    completed_mask = root_values = 0
    stage, active, max_bits, q = 'preflight', None, 0, len(output_terms)
    try:
        N_bits = meter.integer(N)
        if N % 2 != 1:
            raise ValueError('odd public numerator required')
        if q > meter.caps['max_outputs']:
            raise CallerRootLimit('max_outputs')
        # Fixed transient allowance is reserved before any modulus/scale
        # allocation. Retained roots/term certificates are added separately.
        meter.reserve(32768 + 32 * (meter.caps['max_word_bits'] + N_bits + q + 64))
        stage = 'input_validation'
        for output, terms in enumerate(output_terms):
            if not isinstance(terms, (list, tuple)):
                raise ValueError('finite root-term lists required')
            if meter.work['terms'] + len(terms) > meter.caps['max_terms']:
                raise CallerRootLimit('max_terms')
            for index, term in enumerate(terms):
                active = dict(output=output, term=index)
                if not isinstance(term, dict) or len(term) != 4 or set(term) != {'bits', 'scale', 'source_indices', 'origin'}:
                    raise ValueError('unexpected saved root schema')
                bits, scale = term['bits'], term['scale']
                for value in (bits, scale, term['origin']):
                    meter.integer(value)
                if bits < 1 or bits > meter.caps['max_word_bits']:
                    raise CallerRootLimit('max_word_bits')
                meter.charge('root_scale_validation_bit_work', 16 * (bits + 1))
                modulus, half = 1 << bits, 1 << (bits - 1)
                if scale not in {1, modulus - 1, 1 + half, half - 1} or scale % 2 != 1:
                    raise ValueError('only four public involutive scales are supported')
                mask, previous = term['source_indices'], -1
                if not isinstance(mask, (list, tuple)):
                    raise ValueError('finite root mask required')
                if meter.work['intervals'] + len(mask) > meter.caps['max_intervals']:
                    raise CallerRootLimit('max_intervals')
                for lo, hi in mask:
                    meter.integer(lo); meter.integer(hi)
                    meter.charge('root_mask_validation_bit_work', 4 * (bits + 1))
                    if not (0 <= lo < hi <= half and previous < lo):
                        raise ValueError('canonical odd-index root mask required')
                    previous = hi
                meter.work['intervals'] += len(mask)
                meter.work['terms'] += 1
                max_bits = max(max_bits, bits)
        meter.reserve((max_bits + 1) * 512)
        towers = [None] * max_bits
        previous = [[1], [1]]
        stage = 'root_acquisition'
        for bits in range(1, max_bits + 1):
            active = dict(bits=bits)
            meter.charge('root_modulus_bit_work', 16 * (bits + N_bits + 1))
            modulus, half = 1 << bits, 1 << (bits - 1)
            level = []
            for sign_index, sign in enumerate((1, -1)):
                if bits == 1:
                    phases = [[1], []]
                else:
                    phases = [[], []]
                    base = (sign * N) % modulus
                    for root in previous[sign_index]:
                        for candidate in (root, root + half):
                            active = dict(bits=bits, sign=sign, candidate=candidate)
                            if meter.work['root_trials'] >= meter.caps['max_root_trials']:
                                raise CallerRootLimit('max_root_trials')
                            meter.charge('root_square_bit_work', (bits + 1) ** 2 + 8 * (bits + 1))
                            residue = candidate * candidate % modulus
                            assert residue in (base, base ^ half)
                            phases[int(residue != base)].append(candidate)
                            meter.work['root_trials'] += 1
                    meter.charge('root_sort_bit_work', 64 * (bits + 1))
                    phases[0].sort(); phases[1].sort()
                level.append(phases)
            meter.reserve(512 + sum(len(roots) for phases in level for roots in phases) * (bits + 64))
            towers[bits - 1] = level
            previous = [phases[0] for phases in level]
            meter.work['root_levels'] += 1
        stage = 'membership'
        for output, terms in enumerate(output_terms):
            value = 0
            for index, term in enumerate(terms):
                bits, scale = term['bits'], term['scale']
                active = dict(output=output, term=index, bits=bits)
                modulus, half = 1 << bits, 1 << (bits - 1)
                meter.charge('root_target_binding_bit_work', (bits + N_bits + 1) ** 2)
                target = (scale * N) % modulus
                options = [(sign_index, phase) for sign_index, sign in enumerate((1, -1))
                           for phase in range(1 if bits == 1 else 2)
                           if ((sign * N) % modulus) ^ (phase * half) == target]
                assert options
                sign_index, phase = options[0]
                roots = towers[bits - 1][sign_index][phase]
                selected = []
                for root_index, root in enumerate(roots):
                    present = False
                    for lo, hi in term['source_indices']:
                        meter.charge('root_membership_bit_work', 4 * (bits + 1))
                        present |= lo <= root // 2 < hi
                    if present:
                        selected.append(root_index)
                meter.reserve(512 + 16 * (bits.bit_length() + q.bit_length() + 1))
                term_certificates.append(dict(output=output, term=index, bits=bits,
                    sign_index=sign_index, phase=phase, selected_root_indices=selected,
                    parity=len(selected) & 1))
                value ^= len(selected) & 1
                meter.work['evaluated_terms'] += 1
            meter.charge('root_output_commit_bit_work', 4 * (q + 1))
            completed_mask |= 1 << output
            root_values |= value << output
        stage, active, status, reason = 'complete', None, 'complete', None
    except CallerRootLimit as error:
        status, reason = 'resource_limit', str(error)
    return dict(schema='caller-root-readout-v1', status=status, reason=reason,
        stage=stage, active_event=active, caps=meter.caps, work=dict(meter.work),
        completed_output_mask=completed_mask, values_on_completed_outputs=root_values,
        certificate=dict(root_towers=towers, terms=term_certificates),
        scope='Only saved untranslated four-scale root terms are evaluated; origin is a trace ID. Source loading and residual readout are separate charged stages.')


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def binding(path):
    path = Path(path).resolve()
    state, size = hashlib.sha256(), 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            state.update(block)
            size += len(block)
    return dict(path=str(path.relative_to(ROOT)), bytes=size,
                sha256=state.hexdigest())


def verify_binding(expected):
    actual = binding(ROOT / expected['path'])
    for key in ('path', 'bytes', 'sha256'):
        assert actual[key] == expected[key], (key, expected['path'])
    return actual


def write_new_json(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')


def write_new_gzip(path, value):
    state, size = hashlib.sha256(), 0
    with Path(path).open('xb') as stream:
        with gzip.GzipFile(fileobj=stream, mode='wb', mtime=0) as out:
            for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
                block = text.encode()
                out.write(block)
                state.update(block)
                size += len(block)
    return dict(**binding(path), uncompressed_bytes=size,
                uncompressed_sha256=state.hexdigest())


def write_chunked_artifact(directory, value, max_raw_bytes):
    """Two streamed serialization passes, fixed raw-size gzip chunks."""
    directory = Path(directory)
    if directory.exists():
        raise FileExistsError(directory)
    probe_hash, probe_bytes, probe_pieces = hashlib.sha256(), 1, 0
    started = time.perf_counter()
    formatting_work = Counter()
    stack = [iter((value,))]
    while stack:
        try:
            item = next(stack[-1])
        except StopIteration:
            stack.pop()
            continue
        formatting_work['format_items'] += 1
        if type(item) is int:
            width = max(1, item.bit_length())
            if (width * 30103 + 99999) // 100000 + 1 > 20000:
                raise ArtifactLimit('checker_json_integer_digits', formatting_work)
            formatting_work['integer_format_bit_proxy'] += 2 * width * width
        elif isinstance(item, dict):
            formatting_work['container_index_bit_proxy'] += 128 * (len(item) + 1) * max(1, len(item).bit_length())
            stack.append((child for pair in item.items() for child in pair))
        elif isinstance(item, (list, tuple)):
            formatting_work['container_index_bit_proxy'] += 128 * (len(item) + 1)
            stack.append(iter(item))
        elif isinstance(item, str):
            formatting_work['string_format_bit_proxy'] += 64 * (len(item) + 1)
    with json_digit_guard():
        for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
            block = text.encode()
            probe_bytes += len(block)
            probe_hash.update(block)
            probe_pieces += 1
            if probe_bytes > max_raw_bytes:
                formatting_work.update(probe_bytes=probe_bytes, probe_encoder_pieces=probe_pieces)
                formatting_work['probe_prefix_sha256'] = probe_hash.hexdigest()
                raise ArtifactLimit('checker_archive_raw_bytes', formatting_work)
        probe_hash.update(b'\n')
        directory.mkdir()
        chunks, offset, size = [], 0, 0
        total_hash, chunk_hash = hashlib.sha256(), hashlib.sha256()
        raw_stream = stream = path = None

        def close():
            nonlocal raw_stream, stream, offset, size, chunk_hash
            if stream is None:
                return
            stream.close(); raw_stream.close()
            sealed = binding(path)
            chunks.append(dict(file=path.name, raw_offset=offset, raw_bytes=size,
                raw_sha256=chunk_hash.hexdigest(), compressed_bytes=sealed['bytes'], sha256=sealed['sha256']))
            offset += size
            size, chunk_hash, raw_stream, stream = 0, hashlib.sha256(), None, None

        def emit(block):
            nonlocal raw_stream, stream, size, path
            position = 0
            while position < len(block):
                if stream is None:
                    path = directory / ('part-%06d.jsonl.gz' % len(chunks))
                    raw_stream = path.open('xb')
                    stream = gzip.GzipFile(filename='', fileobj=raw_stream, mode='wb', mtime=0, compresslevel=6)
                take = min(CHUNK_BYTES - size, len(block) - position)
                piece = block[position:position + take]
                stream.write(piece)
                chunk_hash.update(piece); total_hash.update(piece)
                size += take
                position += take
                if size == CHUNK_BYTES:
                    close()

        try:
            for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
                emit(text.encode())
            emit(b'\n')
            close()
        except Exception as error:
            details = dict(formatting_work, probe_bytes=probe_bytes,
                probe_encoder_pieces=probe_pieces, error_type=type(error).__name__,
                partial_archive=dict(directory=str(directory.relative_to(ROOT)),
                    committed_chunks=chunks, active_file=str(path.name) if path is not None else None,
                    committed_raw_bytes=offset, active_raw_bytes=size,
                    raw_prefix_sha256=total_hash.hexdigest()))
            try:
                if stream is not None:
                    stream.close()
                if raw_stream is not None:
                    raw_stream.close()
            except Exception:
                pass
            raise ArtifactLimit('checker_archive_write_error', details) from error
    assert offset == probe_bytes and total_hash.hexdigest() == probe_hash.hexdigest()
    return dict(directory=str(directory.relative_to(ROOT)), raw_chunk_bytes=CHUNK_BYTES,
        chunks=chunks, raw_bytes=offset, raw_sha256=total_hash.hexdigest(), lines=1,
        serialization_passes=2, encoded_bytes=2 * offset, probe_encoder_pieces=probe_pieces,
        formatting_work=dict(formatting_work), compressed_hash_bytes=sum(chunk['compressed_bytes'] for chunk in chunks),
        selected_bit_work_proxy=sum(value for key, value in formatting_work.items() if key.endswith('_bit_proxy')) + 16 * offset + 8 * sum(chunk['compressed_bytes'] for chunk in chunks),
        seconds=time.perf_counter() - started,
        scope='Separately charged checker archival; concatenate raw chunk streams before JSON parsing.')


def write_failure_capsule(path, value, max_bytes):
    """Small bounded metadata only; never retries a failed full archive."""
    size = 1
    for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
        size += len(text.encode())
        if size > max_bytes:
            raise RuntimeError('failure capsule metadata exceeded its declared fixed bound')
    with Path(path).open('xb') as stream:
        for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
            stream.write(text.encode())
        stream.write(b'\n')
    return dict(**binding(path), scope='Bounded failure metadata; no complete answer is exposed.')


def stream_digest(value, ledger):
    state, size = hashlib.sha256(), 0
    for text in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
        block = text.encode()
        state.update(block)
        size += len(block)
    ledger['extraction_digest_bytes'] += size
    return state.hexdigest(), size


def extract_archive_events(manifest, ledger, *, max_raw_bytes, max_metadata_line_bytes):
    """One decompression pass; skip parsing frozen old batch certificates.

    A separate compressed-byte binding pass is paid and counted. The whole
    raw stream is also hashed. Exact frozen batch prefixes precede their large
    result field, so a batch can be discarded before buffering that body.
    """
    directory = Path(manifest['directory'])
    if not directory.is_absolute():
        directory = ROOT / directory
    directory = directory.resolve()
    directory.relative_to(ROOT)
    batch_prefix = re.compile(br'^\{"batch":[0-9]+,"end":[0-9]+,"input_sha256":"[0-9a-f]{64}","kind":"batch","result":')
    whole_state, total_bytes, lines = hashlib.sha256(), 0, 0
    line, line_size, line_start, skip = bytearray(), 0, 0, False
    if manifest['raw_bytes'] > max_raw_bytes:
        raise ValueError('declared archive extraction raw-byte preflight')
    for index, chunk in enumerate(manifest['chunks']):
        assert chunk['raw_offset'] == total_bytes
        assert chunk['file'] == 'part-%06d.jsonl.gz' % index
        path = directory / chunk['file']
        sealed = binding(path)
        assert sealed['bytes'] == chunk['compressed_bytes'] and sealed['sha256'] == chunk['sha256']
        ledger['extraction_compressed_binding_bytes'] += sealed['bytes']
        chunk_state, chunk_bytes = hashlib.sha256(), 0
        with gzip.open(path, 'rb') as stream:
            for block in iter(lambda: stream.read(1 << 20), b''):
                whole_state.update(block)
                chunk_state.update(block)
                total_bytes += len(block)
                chunk_bytes += len(block)
                ledger['extraction_raw_bytes'] += len(block)
                start = 0
                while start < len(block):
                    end = block.find(b'\n', start)
                    final = end >= 0
                    stop = end if final else len(block)
                    part = block[start:stop]
                    line_size += len(part)
                    if not skip:
                        prefix = bytes(line[:256]) + part[:256]
                        if batch_prefix.match(prefix):
                            skip = True
                            line.clear()
                        else:
                            if len(line) + len(part) > max_metadata_line_bytes:
                                raise ValueError('declared archive metadata-line preflight')
                            line.extend(part)
                    if final:
                        if skip:
                            ledger['extraction_skipped_batch_lines'] += 1
                        else:
                            raw = bytes(line)
                            event = json.loads(raw)
                            locator = dict(line=lines, raw_offset=line_start,
                                           raw_bytes=line_size + 1,
                                           value_sha256=hashlib.sha256(raw).hexdigest())
                            ledger['extraction_metadata_lines'] += 1
                            yield event, locator
                        lines += 1
                        line_start += line_size + 1
                        line, line_size, skip = bytearray(), 0, False
                    start = stop + int(final)
        assert chunk_bytes == chunk['raw_bytes']
        assert chunk_state.hexdigest() == chunk['raw_sha256']
        ledger['extraction_archive_chunks'] += 1
        ledger['extraction_compressed_decompression_bytes'] += chunk['compressed_bytes']
    assert not line and not line_size and not skip
    assert total_bytes == manifest['raw_bytes'] and whole_state.hexdigest() == manifest['raw_sha256']
    assert lines == manifest['lines']


def extract_recompressed(manifest, expected_stage, ledger, caps):
    """Acquire final records only; previous checker already audited algebra."""
    records, header, footer, final_stage = [], None, None, None
    for event, locator in extract_archive_events(manifest, ledger, **caps):
        kind = event['kind']
        if kind == 'header':
            assert header is None
            header = event
        elif kind == 'recompression_group' and event['pass_id'] == 2:
            item = event['record']
            if item is not None:
                assert event['output_id'] == len(records)
                records.append(item)
            else:
                assert event['output_id'] is None
            ledger['extraction_final_groups'] += 1
        elif kind == 'stage_end' and event['stage'] == 'recompressed':
            assert final_stage is None
            final_stage = event
        elif kind == 'footer':
            assert footer is None
            footer = event
        elif kind not in ('stage_end', 'recompression_group'):
            raise AssertionError(('unexpected frozen archive event', kind, locator))
    assert header is not None and footer is not None and final_stage is not None
    assert footer['status'] == 'complete'
    value_hash, byte_count = stream_digest(records, ledger)
    assert final_stage['records'] == len(records)
    assert final_stage['sha256'] == value_hash and final_stage['json_bytes'] == byte_count
    for key in ('records', 'sha256', 'json_bytes'):
        if key in expected_stage:
            assert final_stage[key] == expected_stage[key]
    return records, dict(header=header, footer=footer, final_stage=final_stage)


def parity(value):
    return value.bit_count() & 1


def mask_from_bits(bits):
    answer, start = [], None
    for i, bit in enumerate([*bits, False]):
        if bit and start is None:
            start = i
        elif not bit and start is not None:
            answer.append([start, i])
            start = None
    return answer


def record(bits, N, incoming, target, outputs=1):
    return dict(bits=bits, N=N, incoming_indices=incoming,
                target_indices=target, outputs=outputs)


def check_record(item, output_count, N):
    assert isinstance(item, dict) and set(item) == set(FIELDS)
    bits = item['bits']
    assert type(bits) is int and bits >= 1
    assert type(item['N']) is int and item['N'] % 2
    base, modulus = N % (1 << bits), 1 << bits
    permitted = {base} if bits == 1 else {base, base ^ (modulus // 2)}
    assert item['N'] % modulus in permitted
    assert type(item['outputs']) is int and 0 < item['outputs'] < (1 << output_count)
    for name in ('incoming_indices', 'target_indices'):
        previous = -1
        for lo, hi in item[name]:
            assert type(lo) is type(hi) is int
            assert 0 <= lo < hi <= modulus // 2 and previous < lo
            previous = hi


def contains(mask, index):
    return any(lo <= index < hi for lo, hi in mask)


def literal(item, ledger):
    modulus, value = 1 << item['bits'], 0
    for lo, hi in item['incoming_indices']:
        for index in range(lo, hi):
            destination = item['N'] * pow(2 * index + 1, -1, modulus) % modulus
            value ^= int(contains(item['target_indices'], destination // 2))
            ledger['literal_inverse_values'] += 1
    ledger['literal_queries'] += 1
    return value


def literal_expression(items, constant, ledger):
    value = constant
    for item in items:
        if literal(item, ledger):
            value ^= item['outputs']
    return value


def roots_by_lifting(numerator, bits, ledger):
    """Independent full-target lift; used for replay, not producer roots."""
    roots, modulus = [1], 2
    for _ in range(2, bits + 1):
        new_modulus = 2 * modulus
        ledger['root_lift_candidates'] += 2 * len(roots)
        roots = [candidate for root in roots for candidate in (root, root + modulus)
                 if (candidate * candidate - numerator) % new_modulus == 0]
        modulus = new_modulus
    ledger['independent_root_acquisitions'] += 1
    return roots


def independent_root_tower(N, highest, ledger):
    """Verify both coherent targets by all lifts of the preceding base set."""
    tower, previous = {1: [[1], []]}, [1]
    for bits in range(2, highest + 1):
        half, modulus = 1 << (bits - 1), 1 << bits
        base = N % modulus
        phases = [[], []]
        for root in previous:
            for candidate in (root, root + half):
                residue = candidate * candidate % modulus
                assert residue in (base, base ^ half)
                phases[int(residue != base)].append(candidate)
                ledger['root_tower_candidates'] += 1
        phases[0].sort()
        phases[1].sort()
        tower[bits] = phases
        previous = phases[0]
    ledger['root_towers_acquired'] += 1
    return tower


def verify_caller_roots(N, output_terms, result, ledger, *, small=False):
    assert result['schema'] == 'caller-root-readout-v1'
    assert result['status'] in ('complete', 'resource_limit')
    towers, terms = result['certificate']['root_towers'], result['certificate']['terms']
    acquired = result['work'].get('root_levels', 0)
    assert all(level is not None for level in towers[:acquired])
    assert all(level is None for level in towers[acquired:])
    expected = [independent_root_tower(sign * N, acquired, ledger) for sign in (1, -1)] if acquired else []
    for bits, level in enumerate(towers[:acquired], 1):
        assert level == [expected[0][bits], expected[1][bits]]
    ordering = [(output, index, term) for output, rows in enumerate(output_terms)
                for index, term in enumerate(rows)]
    assert len(terms) <= len(ordering)
    counts, values = [0] * len(output_terms), [0] * len(output_terms)
    for certificate, (output, index, term) in zip(terms, ordering):
        bits, modulus = term['bits'], 1 << term['bits']
        assert (certificate['output'], certificate['term'], certificate['bits']) == (output, index, bits)
        assert bits <= acquired
        target = pow(term['scale'], -1, modulus) * N % modulus
        sign_index, phase = certificate['sign_index'], certificate['phase']
        assert sign_index in (0, 1) and phase in (0, 1)
        root_set = towers[bits - 1][sign_index][phase]
        signed = (N if sign_index == 0 else -N) % modulus
        assert signed ^ (phase * (modulus // 2)) == target
        selected = [i for i, root in enumerate(root_set) if contains(term['source_indices'], root // 2)]
        assert certificate['selected_root_indices'] == selected
        value = len(selected) & 1
        assert certificate['parity'] == value
        if small:
            direct = [root for root in range(1, modulus, 2)
                      if root * root % modulus == target]
            assert root_set == direct
            assert value == sum(contains(term['source_indices'], root // 2) for root in direct) % 2
            ledger['literal_root_candidates'] += modulus // 2
        counts[output] += 1
        values[output] ^= value
        ledger['caller_root_terms_replayed'] += 1
    completed = result['completed_output_mask']
    assert 0 <= completed < (1 << len(output_terms))
    assert completed & (completed + 1) == 0  # committed outputs are a prefix
    expected_values = 0
    for output, rows in enumerate(output_terms):
        if (completed >> output) & 1:
            assert counts[output] == len(rows)
            expected_values |= values[output] << output
    assert result['values_on_completed_outputs'] == expected_values
    if result['status'] == 'complete':
        assert result['stage'] == 'complete' and result['active_event'] is None
        assert completed == (1 << len(output_terms)) - 1
        assert len(terms) == len(ordering)
    else:
        assert result['reason'] in result['caps'] and result['stage'] != 'complete'
    ledger['caller_root_results_replayed'] += 1


def caller_root_small_cases(max_bits):
    for bits in range(1, max_bits + 1):
        modulus, half = 1 << bits, 1 << (bits - 1)
        scales = sorted({x for x in (1, modulus - 1, 1 + half, half - 1) if x > 0 and x & 1})
        for N in range(1, modulus, 2):
            terms = []
            for scale in scales:
                for lo in range(half + 1):
                    for hi in range(lo, half + 1):
                        terms.append(dict(bits=bits, scale=scale,
                            source_indices=[[lo, hi]] if lo < hi else [], origin=len(terms)))
            yield ('caller_roots', bits, N), N, [terms[::2], terms[1::2]]


def span_excluded(bits, numerator, source, target, ledger):
    lo = (2 * source[0] + 1) * (2 * target[0] + 1)
    hi = (2 * source[1] - 1) * (2 * target[1] - 1)
    modulus = 1 << bits
    first_index = (lo - numerator + modulus - 1) // modulus
    last_index = (hi - numerator) // modulus
    ledger['independent_product_tests'] += 1
    return first_index > last_index


def acquire_cuts(inputs, ledger):
    """Direct all-original-endpoint construction, independent of recurrence."""
    highest = max((item['bits'] for item in inputs), default=1)
    grids = {}
    for bits in range(1, highest + 1):
        period = 1 << (bits - 1)
        cuts = {0, period}
        for item in inputs:
            if item['bits'] < bits:
                continue
            for name in ('incoming_indices', 'target_indices'):
                for pair in item[name]:
                    for endpoint in pair:
                        cuts.add(endpoint % period)
                        ledger['independent_endpoint_truncations'] += 1
        if bits >= 2:
            cuts.update((cut + period // 2) % period for cut in tuple(cuts))
        grids[bits] = sorted(cuts)
    return grids


def fiber_cells(source, lower_cuts, ledger):
    period = lower_cuts[-1]
    lo, hi = source
    selected = []
    for i, left in enumerate(lower_cuts[:-1]):
        multiplicity = ((hi - 1 - left) // period - (lo - 1 - left) // period)
        if multiplicity & 1:
            selected.append(i)
        ledger['independent_fiber_cells'] += 1
    return selected


def independently_overlay(items, bits, N, cuts, ledger):
    """Sweep row starts/ends with target differences, not 2-D corners."""
    position = {value: index for index, value in enumerate(cuts)}
    events = defaultdict(list)
    for item in items:
        assert item['bits'] == bits
        phase = int(item['N'] % (1 << bits) != N % (1 << bits))
        for lo, hi in item['incoming_indices']:
            for left, right in item['target_indices']:
                change = phase, position[left], position[right], item['outputs']
                events[position[lo]].append(change)
                events[position[hi]].append(change)
                ledger['independent_overlay_rectangles'] += 1
    size = len(cuts) - 1
    differences = [[0] * (size + 1) for _ in range(2)]
    tables = [[], []]
    for i in range(size):
        for phase, left, right, coefficient in events[i]:
            differences[phase][left] ^= coefficient
            differences[phase][right] ^= coefficient
            ledger['independent_overlay_endpoint_updates'] += 2
        for phase in range(2):
            coefficient = 0
            for j in range(size):
                coefficient ^= differences[phase][j]
                tables[phase].append(coefficient)
                ledger['independent_overlay_cells'] += 1
    return tables


def grid_at_width(inputs, bits, ledger):
    period = 1 << (bits - 1)
    cuts = {0, period}
    for item in inputs:
        if item['bits'] < bits:
            continue
        for name in ('incoming_indices', 'target_indices'):
            for pair in item[name]:
                for endpoint in pair:
                    cuts.add(endpoint % period)
                    ledger['replay_endpoint_truncations'] += 1
    if bits > 1:
        cuts.update((cut + period // 2) % period for cut in tuple(cuts))
    return sorted(cuts)


def plain_free_query(N, query, widths):
    cuts = widths[query['bits'] - 1]['cuts']
    i, j = query['i'], query['j']
    return record(query['bits'], N, [[cuts[i], cuts[i + 1]]],
                  [[cuts[j], cuts[j + 1]]], query['outputs'])


def replay(N, inputs, output_count, result, ledger, *, small=False, matrix_max_columns=12000):
    """Replay committed semantics, not the producer's metering implementation."""
    assert result['schema'] == 'lift-orbit-readout-v1'
    assert result['N'] == N and result['output_count'] == output_count
    assert result['status'] in ('complete', 'resource_limit')
    for item in inputs:
        check_record(item, output_count, N)
    work, certificate = result['work'], result['certificate']
    widths, descriptors, levels = certificate['widths'], certificate['inputs'], certificate['levels']
    assert all(work[key] == 0 for key in ('inverse_calls', 'factor_calls', 'dyadic_calls'))
    assert work['completed_levels'] == len(levels)
    assert work['compiled_inputs'] == len(descriptors)
    highest = max((item['bits'] for item in inputs), default=0)
    assert result['max_width'] <= highest
    if widths:
        assert len(widths) == highest == result['max_width']
        assert work['input_records'] == len(inputs)
    committed_grids = [item for item in widths if item is not None]
    assert work['grid_levels'] == len(committed_grids)
    grid_bits = [item['bits'] for item in committed_grids]
    assert grid_bits == list(range(highest - len(committed_grids) + 1, highest + 1))
    for width in committed_grids:
        bits = width['bits']
        cuts = grid_at_width(inputs, bits, ledger)
        assert width['cuts'] == cuts
        assert width['input_ids'] == [i for i, item in enumerate(inputs) if item['bits'] == bits]
        ranges = width['lower_ranges']
        if ranges is not None:
            assert bits > 1 and widths[bits - 2] is not None
            lower_cuts = widths[bits - 2]['cuts']
            positions = {x: i for i, x in enumerate(lower_cuts)}
            assert [list(x) for x in ranges] == [[positions[cuts[i]], positions[cuts[i + 1]]]
                        for i in range((len(cuts) - 1) // 2)]
        ledger['replayed_grids'] += 1
    committed_roots = [width for width in committed_grids if width['roots_base'] is not None]
    assert work['root_levels'] == len(committed_roots)
    assert [width['bits'] for width in committed_roots] == list(range(1, len(committed_roots) + 1))
    tower = independent_root_tower(N, len(committed_roots), ledger) if committed_roots else {}
    for width in committed_roots:
        assert [width['roots_base'], width['roots_other']] == tower[width['bits']]
        ledger['replayed_root_levels'] += 1
    for i, descriptor in enumerate(descriptors):
        item, bits = inputs[i], inputs[i]['bits']
        cuts = widths[bits - 1]['cuts']
        positions = {x: j for j, x in enumerate(cuts)}
        actual_descriptor = dict(descriptor)
        for name in ('source_ranges', 'target_ranges'):
            actual_descriptor[name] = [list(pair) for pair in actual_descriptor[name]]
        assert actual_descriptor == dict(id=i, bits=bits,
            phase=int(item['N'] % (1 << bits) != N % (1 << bits)), outputs=item['outputs'],
            source_ranges=[[positions[x] for x in pair] for pair in item['incoming_indices']],
            target_ranges=[[positions[x] for x in pair] for pair in item['target_indices']])
        ledger['replayed_input_descriptors'] += 1
    assert [level['bits'] for level in levels] == list(range(highest, highest - len(levels), -1))
    pending, free_queries, constant, next_parameter = [], [], 0, 0
    for level in levels:
        bits = level['bits']
        width = widths[bits - 1]
        cuts, size = width['cuts'], len(width['cuts']) - 1
        assert level['cell_count'] == size and level['stride'] == size + 1
        assert level['incoming_transfer_count'] == len(pending)
        source_records = [item for item in inputs if item['bits'] == bits] + pending
        tables = independently_overlay(source_records, bits, N, cuts, ledger)
        for phase in range(2):
            padded = [tables[phase][i * size + j] if i < size and j < size else 0
                      for i in range(size + 1) for j in range(size + 1)]
            assert level['coefficient_tables'][phase] == padded
        assert level['parameter_start'] == next_parameter
        expected_orbits, local_free, outgoing, local_constant = [], [], [], 0
        if bits == 1:
            assert cuts == [0, 1] and not any(tables[1])
            local_constant = tables[0][0]
        else:
            representatives, period = size // 2, 1 << (bits - 1)
            # Gather by canonical orbit keys by scanning each actual coefficient
            # once, independently of the producer's orbit-specific nested scan.
            coefficients = defaultdict(lambda: [0, 0])
            for phase in range(2):
                for row in range(size):
                    for column in range(size):
                        i, j = sorted((row % representatives, column % representatives))
                        kind = phase ^ (row // representatives) ^ (column // representatives)
                        coefficients[i, j][kind] ^= tables[phase][row * size + column]
                        ledger['replay_coefficient_classifications'] += 1
            for i in range(representatives):
                for j in range(i, representatives):
                    alpha, beta = coefficients[i, j]
                    source, target = cuts[i:i + 2], cuts[j:j + 2]
                    excluded = [span_excluded(bits, N + phase * period, source, target, ledger)
                                for phase in range(2)]
                    free_id, gamma, lower_outputs, delta, root_parities = None, 0, 0, 0, None
                    if i == j:
                        root_parities = [sum(source[0] <= root // 2 < source[1] for root in roots) & 1
                                         for roots in tower[bits]]
                        assert all(not excluded[p] or root_parities[p] == 0 for p in range(2))
                        delta = (alpha if root_parities[0] else 0) ^ (beta if root_parities[1] else 0)
                        local_constant ^= delta
                        kind = 'diagonal'
                    elif all(excluded):
                        kind = 'both_zero'
                    elif excluded[0]:
                        kind, lower_outputs = 'a_zero', beta
                    elif excluded[1]:
                        kind, lower_outputs = 'b_zero', alpha
                    else:
                        kind, lower_outputs, free_id, gamma = 'free', beta, next_parameter, alpha ^ beta
                        next_parameter += 1
                        if gamma:
                            local_free.append(dict(bits=bits, i=i, j=j, outputs=gamma, free_id=free_id))
                    if lower_outputs:
                        outgoing.append(record(bits - 1, N, [list(source)], [list(target)], lower_outputs))
                    expected_orbits.append(dict(i=i, j=j, alpha=alpha, beta=beta, excluded=excluded,
                        kind=kind, root_parities=root_parities, constant_delta=delta,
                        lower_outputs=lower_outputs, free_id=free_id, free_outputs=gamma))
        assert level['orbits'] == expected_orbits
        assert level['parameter_end'] == next_parameter
        assert level['constant_delta'] == local_constant
        assert level['emitted_free_queries'] == local_free
        assert level['lower_transfer_count'] == len(outgoing)
        constant ^= local_constant
        free_queries.extend(local_free)
        pending = outgoing
        ledger['replayed_levels'] += 1
        ledger['replayed_orbits'] += len(expected_orbits)
    answer_fields = ('free_queries', 'constant_outputs', 'committed_free_parameters',
                     'determined_mask', 'values_on_determined_outputs', 'unresolved_mask',
                     'unresolved_witnesses', 'all_outputs_determined')
    if result['status'] != 'complete':
        assert not any(key in result for key in answer_fields)
        assert result['reason'] in result['caps']
        assert result['stage'] != 'complete'
        ledger['resource_prefixes_audited'] += 1
        return None
    assert result['stage'] == 'complete' and result['active_event'] is None
    assert len(levels) == highest and not pending
    assert result['free_queries'] == free_queries
    assert result['constant_outputs'] == constant
    assert result['committed_free_parameters'] == next_parameter
    unresolved, witnesses = 0, [None] * output_count
    for query in free_queries:
        for output in range(output_count):
            if (query['outputs'] >> output) & 1:
                if witnesses[output] is None:
                    witnesses[output] = query['free_id']
                unresolved |= 1 << output
    determined = ((1 << output_count) - 1) ^ unresolved
    assert result['unresolved_mask'] == unresolved
    assert result['determined_mask'] == determined
    assert result['values_on_determined_outputs'] == constant & determined
    assert result['unresolved_witnesses'] == witnesses
    assert result['all_outputs_determined'] == (unresolved == 0)
    if small:
        oracle = MatrixOracle(N, inputs, output_count, ledger, max_columns=matrix_max_columns)
        formal = oracle.answers()
        assert formal['dimension'] == next_parameter
        assert formal['determined_outputs'] == determined
        assert formal['values'] == constant & determined
        free_coordinates = [oracle.bit(level['bits'], 0, orbit['i'], orbit['j'])
                            for level in levels for orbit in level['orbits'] if orbit['kind'] == 'free']
        quotient_basis = {}
        for coordinate in free_coordinates:
            remainder, _, _ = oracle.reduce(coordinate)
            while remainder:
                pivot = remainder.bit_length() - 1
                if pivot not in quotient_basis:
                    quotient_basis[pivot] = remainder
                    break
                remainder ^= quotient_basis[pivot]
            assert remainder, 'returned structural free coordinates must be independent'
        assert len(quotient_basis) == formal['dimension']
        ledger['free_coordinate_bases_verified'] += 1
        actual = oracle.literal_assignment()
        literal_input = literal_expression(inputs, 0, ledger)
        assert sum(parity(query & actual) << i for i, query in enumerate(oracle.outputs)) == literal_input
        residual = [plain_free_query(N, query, widths) for query in free_queries]
        assert literal_expression(residual, constant, ledger) == literal_input
        # Check each returned arithmetic expression by the independently
        # assembled original row span, beyond only testing determined bits.
        for output, original_query in enumerate(oracle.outputs):
            expression = original_query
            for query in free_queries:
                if (query['outputs'] >> output) & 1:
                    expression ^= oracle.bit(query['bits'], 0, query['i'], query['j'])
            remainder, value, dual = oracle.reduce(expression)
            assert remainder == 0 and value == ((constant >> output) & 1)
            oracle.verify_dual(expression, value, dual)
            if witnesses[output] is not None:
                assignment = oracle.parameter_toggle(free_coordinates, witnesses[output])
                assert parity(original_query & assignment) == 1
        ledger['small_span_comparisons'] += 1
    ledger['complete_readouts_audited'] += 1
    return dict(determined_mask=determined, unresolved_mask=unresolved,
                committed_free_parameters=next_parameter, free_queries=len(free_queries))


def small_cases(spec):
    yield ('empty_no_outputs',), 1, [], 0
    yield ('empty_three_outputs',), -7, [], 3
    for bits in spec['single_widths']:
        period = 1 << (bits - 1)
        masks = [mask_from_bits([(word >> i) & 1 for i in range(period)])
                 for word in range(1 << period)]
        for N in range(1, 2 * period, 2):
            for phase in range(1 if bits == 1 else 2):
                numerator = N + phase * period
                for source_word, source in enumerate(masks):
                    for target_word, target in enumerate(masks):
                        yield ('single', bits, N, phase, source_word, target_word), N, [
                            record(bits, numerator, source, target)], 1
    cases = [
        ('both_zero', 5, [record(5, 5, [[0, 1]], [[1, 2]])], 1),
        ('one_zero', 3, [record(5, 3, [[0, 1]], [[1, 2]])], 1),
        ('distinct_output_phases', 3, [record(5, 3, [[0, 4]], [[4, 8]], 1),
                                     record(5, 19, [[0, 4]], [[4, 8]], 2)], 2),
        ('refined_lower', 3, [record(5, 3, [[0, 4]], [[4, 8]], 3),
                             record(4, 3, [[1, 2], [3, 5]], [[0, 3]], 5)], 3),
        ('diagonal', 17, [record(5, 17, [[0, 8]], [[0, 8]], 3)], 2),
        ('transpose_cancellation', 3, [record(5, 3, [[0, 4]], [[4, 8]], 5),
                                      record(5, 3, [[4, 8]], [[0, 4]], 5)], 3),
        ('identical_cancellation', 3, [record(5, 3, [[0, 3]], [[5, 8]], 6),
                                      record(5, 3, [[0, 3]], [[5, 8]], 6)], 3),
        ('negative_numerator', -7, [record(5, -7, [[0, 2], [4, 6]], [[2, 5]], 3),
                                   record(3, -3, [[1, 3]], [[0, 1]], 1)], 2),
        ('coarse_four_cycle', 3, [record(8, 3, [[0, 16]], [[16, 32]], 1)], 1),
        ('coarse_phase_vectors', 3, [record(8, 3, [[0, 16]], [[16, 32]], 3),
                                    record(8, 131, [[0, 16]], [[16, 32]], 5)], 3),
        ('coarse_lower_refinement', 3, [record(8, 3, [[0, 16]], [[16, 32]], 3),
                                       record(7, 3, [[3, 11]], [[20, 29]], 5)], 3),
        ('wide_negative_record_numerator', 3,
         [record(8, 3 - (1 << 16000), [[0, 16]], [[16, 32]], 1)], 1),
    ]
    for label, N, inputs, output_count in cases:
        yield (label,), N, inputs, output_count
    rng = random.Random(spec['mixed_seed'])
    for index in range(spec['mixed_cases']):
        largest = rng.randrange(2, spec['mixed_max_bits'] + 1)
        N = 2 * rng.randrange(1 << largest) + 1
        output_count = 1 + rng.randrange(4)
        items = []
        for _ in range(rng.randrange(1, 13)):
            bits = rng.randrange(1, largest + 1)
            period = 1 << (bits - 1)
            phase = rng.randrange(2) if bits > 1 else 0
            source = mask_from_bits([rng.randrange(2) for _ in range(period)])
            target = mask_from_bits([rng.randrange(2) for _ in range(period)])
            items.append(record(bits, N + phase * period, source, target,
                                rng.randrange(1, 1 << output_count)))
        yield ('mixed', index), N, items, output_count


class MatrixOracle:
    """Full original structural rows, with exact dual/nullspace witnesses."""

    def __init__(self, N, inputs, output_count, ledger, max_columns=20000):
        self.N, self.inputs, self.output_count, self.ledger = N, inputs, output_count, ledger
        self.grids = acquire_cuts(inputs, ledger)
        columns = sum((1 if bits == 1 else 2) * (len(cuts) - 1) ** 2
                      for bits, cuts in self.grids.items())
        if columns > max_columns:
            raise ValueError('independent small matrix column preflight')
        self.ids, self.variables = {}, []
        for bits, cuts in self.grids.items():
            size = len(cuts) - 1
            for phase in range(1 if bits == 1 else 2):
                for i in range(size):
                    for j in range(size):
                        key = bits, phase, i, j
                        self.ids[key] = len(self.variables)
                        self.variables.append(key)
        self.rows, self.labels, self.basis = [], [], {}
        self._assemble()
        self.outputs = self._output_rows()
        self._eliminate()

    def bit(self, bits, phase, i, j):
        return 1 << self.ids[bits, phase, i, j]

    def add(self, coefficients, rhs, label):
        assert rhs in (0, 1)
        self.rows.append((coefficients, rhs))
        self.labels.append(label)

    def _assemble(self):
        self.add(self.bit(1, 0, 0, 0), 1, ('base',))
        for bits, cuts in self.grids.items():
            if bits == 1:
                continue
            size, period = len(cuts) - 1, cuts[-1]
            cells = list(zip(cuts, cuts[1:]))
            start_index = {lo: i for i, (lo, _) in enumerate(cells)}
            partner = [start_index[(lo + period // 2) % period] for lo, _ in cells]
            roots = [roots_by_lifting(self.N + phase * period, bits, self.ledger)
                     for phase in range(2)]
            projections = [fiber_cells(cell, self.grids[bits - 1], self.ledger) for cell in cells]
            for phase in range(2):
                numerator = (self.N + phase * period) % (2 * period)
                for i, cell in enumerate(cells):
                    row, column = 0, 0
                    for j in range(size):
                        row ^= self.bit(bits, phase, i, j)
                        column ^= self.bit(bits, phase, j, i)
                        self.add(self.bit(bits, phase, i, j) ^ self.bit(bits, phase, j, i),
                                 0, ('transpose', bits, phase, i, j))
                        if span_excluded(bits, numerator, cell, cells[j], self.ledger):
                            self.add(self.bit(bits, phase, i, j), 0,
                                     ('product_zero', bits, phase, i, j))
                    self.add(row, (cell[1] - cell[0]) & 1, ('row', bits, phase, i))
                    self.add(column, (cell[1] - cell[0]) & 1, ('column', bits, phase, i))
                    root_parity = sum(cell[0] <= root // 2 < cell[1]
                                      for root in roots[phase]) & 1
                    self.add(self.bit(bits, phase, i, i), root_parity,
                             ('diagonal', bits, phase, i))
            for i in range(size):
                for j in range(size):
                    self.add(self.bit(bits, 1, i, j) ^ self.bit(bits, 0, i, partner[j]),
                             0, ('phase', bits, i, j))
                    self.add(self.bit(bits, 0, i, j) ^
                             self.bit(bits, 0, partner[i], partner[j]),
                             0, ('half_turn', bits, i, j))
                    lift = self.bit(bits, 0, i, j) ^ self.bit(bits, 1, i, j)
                    for r in projections[i]:
                        for s in projections[j]:
                            lift ^= self.bit(bits - 1, 0, r, s)
                    self.add(lift, 0, ('lift', bits, i, j))
        self.ledger['matrix_columns'] += len(self.variables)
        self.ledger['matrix_rows'] += len(self.rows)

    def _output_rows(self):
        outputs = [0] * self.output_count
        for item in self.inputs:
            bits, phase = item['bits'], 0
            if item['N'] % (1 << bits) != self.N % (1 << bits):
                phase = 1
            cuts = self.grids[bits]
            for i, left in enumerate(cuts[:-1]):
                if not contains(item['incoming_indices'], left):
                    continue
                for j, right in enumerate(cuts[:-1]):
                    if contains(item['target_indices'], right):
                        variable = self.bit(bits, phase, i, j)
                        for output in range(self.output_count):
                            if (item['outputs'] >> output) & 1:
                                outputs[output] ^= variable
                        self.ledger['matrix_output_cells'] += 1
        return outputs

    def _eliminate(self):
        for index, (row, rhs) in enumerate(self.rows):
            provenance = 1 << index
            while row:
                pivot = row.bit_length() - 1
                if pivot not in self.basis:
                    self.basis[pivot] = (row, rhs, provenance)
                    break
                other, value, witness = self.basis[pivot]
                row, rhs, provenance = row ^ other, rhs ^ value, provenance ^ witness
                self.ledger['matrix_row_xors'] += 1
            else:
                assert rhs == 0, ('inconsistent structural equations', self.labels[index])

    def reduce(self, row):
        rhs, provenance = 0, 0
        for pivot in sorted(self.basis, reverse=True):
            if (row >> pivot) & 1:
                other, value, witness = self.basis[pivot]
                row, rhs, provenance = row ^ other, rhs ^ value, provenance ^ witness
                self.ledger['matrix_query_xors'] += 1
        return row, rhs, provenance

    def verify_dual(self, query, value, provenance):
        row, rhs = 0, 0
        for index, (other, bit) in enumerate(self.rows):
            if (provenance >> index) & 1:
                row, rhs = row ^ other, rhs ^ bit
        assert row == query and rhs == value
        self.ledger['matrix_dual_certificates'] += 1

    def homogeneous_witness(self, query, remainder):
        assert remainder
        word = remainder & -remainder
        assert (word.bit_length() - 1) not in self.basis
        for pivot in sorted(self.basis):
            row, _, _ = self.basis[pivot]
            if parity(row & word):
                word ^= 1 << pivot
        assert parity(query & word) == 1
        assert all(parity(row & word) == 0 for row, _ in self.rows)
        self.ledger['matrix_homogeneous_witnesses'] += 1
        return word

    def literal_assignment(self):
        assignment = 0
        for index, (bits, phase, i, j) in enumerate(self.variables):
            cuts = self.grids[bits]
            item = record(bits, self.N + phase * (1 << (bits - 1)),
                          [[cuts[i], cuts[i + 1]]], [[cuts[j], cuts[j + 1]]])
            if literal(item, self.ledger):
                assignment |= 1 << index
        assert all(parity(row & assignment) == rhs for row, rhs in self.rows)
        self.ledger['literal_matrix_assignments'] += 1
        return assignment

    def parameter_toggle(self, coordinates, selected):
        """Solve original homogeneous rows plus all chosen coordinate values."""
        assert 0 <= selected < len(coordinates)
        basis = {pivot: (row, 0) for pivot, (row, _, _) in self.basis.items()}
        for index, coordinate in enumerate(coordinates):
            row, rhs = coordinate, int(index == selected)
            while row:
                pivot = row.bit_length() - 1
                if pivot not in basis:
                    basis[pivot] = (row, rhs)
                    break
                other, bit = basis[pivot]
                row, rhs = row ^ other, rhs ^ bit
                self.ledger['parameter_witness_row_xors'] += 1
            else:
                assert rhs == 0
        word = 0
        for pivot in sorted(basis):
            row, rhs = basis[pivot]
            if parity(row & word) != rhs:
                word ^= 1 << pivot
        assert all(parity(row & word) == 0 for row, _ in self.rows)
        assert [parity(coordinate & word) for coordinate in coordinates] == [int(i == selected) for i in range(len(coordinates))]
        self.ledger['explicit_parameter_toggles_verified'] += 1
        return word

    def answers(self):
        determined, values, witnesses = 0, 0, []
        for output, query in enumerate(self.outputs):
            remaining, rhs, dual = self.reduce(query)
            if remaining:
                witness = self.homogeneous_witness(query, remaining)
                witnesses.append(dict(output=output, kind='homogeneous', value=witness))
            else:
                determined |= 1 << output
                values |= rhs << output
                self.verify_dual(query, rhs, dual)
                witnesses.append(dict(output=output, kind='dual', value=dual))
        return dict(determined_outputs=determined, values=values,
                    dimension=len(self.variables) - len(self.basis), witnesses=witnesses)


def declaration_design():
    """Construct metadata only; does not call producer or write a declaration."""
    from lift_orbit_readout import DEFAULT_CAPS
    assert binding(ROOT / 'code/lift_orbit_readout.py')['sha256'] == FROZEN_PRODUCER_SHA256
    summary = json.loads(POST_SUMMARY.read_text())
    assert summary['all_audited'] and summary['all_completed']
    chosen = []
    for label in ('saved-2048', 'saved-4096'):
        row, = [item for item in summary['runs'] if item['label'] == label]
        assert row['status'] == 'complete' and len(row['output_names']) == 4
        chosen.append({key: row[key] for key in ('label', 'input_bits', 'pregrid_binding',
            'producer_archive', 'return_archive', 'output_names', 'combined_residual_constant_outputs')})
    controls = []
    for key, values in (
        ('max_word_bits', [0, 1]), ('max_input_bits', [0, 1]),
        ('max_outputs', [0, 1]), ('max_input_records', [0, 1]),
        ('max_input_intervals', [0, 1]), ('max_cut_candidates', [0, 1, 16, 128]),
        ('max_cells_per_level', [0, 1, 16]), ('max_total_cells', [0, 1, 32]),
        ('max_rectangle_updates', [0, 1, 2]), ('max_orbits', [0, 1, 8]),
        ('max_free_queries', [0, 1]), ('max_root_trials', [0, 1, 4, 8]),
        ('max_certificate_bits', [0, 32768, 65536, 262144]),
        ('max_payload_bits', [0, 32768, 65536, 262144]),
        ('max_bit_work', [0, 32768, 100000, 1000000]),
    ):
        controls.extend(dict(key=key, value=value) for value in values)
    return dict(schema='lift-orbit-readout-declaration-v1',
        sources={name: binding(ROOT / 'code' / name) for name in SOURCES},
        post_summary=binding(POST_SUMMARY), large_pairs=chosen,
        small=dict(PROPOSED_SMALL, caller_root_max_bits=5),
        caps=dict(small=dict(DEFAULT_CAPS), controls=controls,
            large=dict(DEFAULT_CAPS, max_total_cells=20000000,
                       max_cells_per_level=262144, max_certificate_bits=12000000000,
                       max_payload_bits=16000000000, max_bit_work=10**17,
                       max_orbits=3000000, max_free_queries=3000000,
                       max_cut_candidates=4000000, max_rectangle_updates=20000000),
            extraction=dict(max_raw_bytes=8000000000, max_metadata_line_bytes=16777216),
            caller_roots=dict(CALLER_ROOT_CAPS), caller_source_raw_bytes=1000000000,
            caller_root_controls=[dict(key=key, value=value) for key, value in (
                [('max_bit_work', value) for value in (0, 32768, 100000, 1000000)] +
                [('max_payload_bits', value) for value in (0, 32768, 300000)] +
                [('max_terms', 0), ('max_intervals', 0), ('max_root_trials', 0), ('max_word_bits', 1)])],
            artifact_raw_bytes=4000000000, failure_capsule_bytes=4194304),
        policy=dict(large_order=['saved-2048-pregrid', 'saved-2048-recompressed',
                                 'saved-4096-pregrid', 'saved-4096-recompressed'],
                    source_calls=0, retries=0, external_root_evaluation=True,
                    checker_failure_policy='Fatal extraction/audit/artifact failure stops the remaining declared cases; preserve a bounded failure capsule. Producer/root resource returns are recorded and do not stop later cases. A capped full archive is never retried or bypassed.',
                    paired_check='Compare whole-prefix values on the intersection of the pre-grid/final determined masks for each fixed input; no extra producer calls.',
                    external_root_reuse='Two signed towers shared within each case; source loading and root acquisition repeated and charged for each of the four cases.',
                    matrix_or_literal_large=False),
        scope='Exact baseline-menu readout. Small controls compare independently assembled structural matrices and literal inverses. Large residuals receive certificate replay only; caller root obligations are acquired by a separate capped signed-root stage. Whole-prefix status requires both stages and every source constant.')


def load_declaration(path):
    value = json.loads(Path(path).read_text())
    assert value['schema'] == 'lift-orbit-readout-declaration-v1'
    for expected in value['sources'].values():
        verify_binding(expected)
    verify_binding(value['post_summary'])
    return value


def run_small(declaration, declaration_path, destination):
    from lift_orbit_readout import readout_lift_orbits
    destination = Path(destination)
    summary_path = destination / 'lift-orbit-readout-small.json'
    artifacts = destination / 'lift-orbit-readout-small-artifacts'
    if summary_path.exists() or artifacts.exists():
        raise FileExistsError('fresh small destination required before any producer call')
    destination.mkdir(parents=True, exist_ok=True)
    artifacts.mkdir()
    ledger, outcomes, retained = Counter(), [], []
    started, calls = time.perf_counter(), 0
    regular_calls = cap_calls = complete = resources = 0

    def one(label, N, inputs, q, caps, is_cap=False):
        nonlocal calls, regular_calls, cap_calls, complete, resources
        result = None
        try:
            if time.perf_counter() - started > declaration['small']['max_wall_seconds']:
                raise TimeoutError('declared between-call small wall budget')
            calls += 1
            regular_calls += int(not is_cap)
            cap_calls += int(is_cap)
            for item in inputs:
                check_record(item, q, N)
            result = readout_lift_orbits(N, inputs, q, caps=caps)
            verified = replay(N, inputs, q, result, ledger, small=True,
                              matrix_max_columns=declaration['small']['matrix_max_columns'])
            if not is_cap:
                assert result['status'] == 'complete'
            if label[0] == 'coarse_four_cycle':
                assert result['status'] == 'complete' and result['determined_mask'] == 0
                assert result['committed_free_parameters'] > 0
            complete += int(result['status'] == 'complete')
            resources += int(result['status'] == 'resource_limit')
            outcome = dict(label=label, input_sha256=digest(inputs), result_sha256=digest(result),
                           status=result['status'], reason=result['reason'], stage=result['stage'],
                           bit_work=result['work']['bit_work'], verified=verified)
            if is_cap or label[0] not in ('single', 'mixed'):
                sealed = write_new_gzip(artifacts / ('case-%05d.json.gz' % calls),
                    dict(label=label, N=N, inputs=inputs, output_count=q, result=result))
                outcome['artifact'] = sealed
                retained.append(sealed)
            outcomes.append(outcome)
        except Exception as error:
            failure = dict(label=label, N=N, inputs=inputs, output_count=q, result=result,
                           error=repr(error), calls=calls, ledger=dict(ledger), outcomes=outcomes,
                           declaration_binding=binding(declaration_path))
            write_new_gzip(artifacts / ('failure-%05d.json.gz' % calls), failure)
            raise

    for label, N, inputs, q in small_cases(declaration['small']):
        one(label, N, inputs, q, declaration['caps']['small'])
    cap_records = [record(8, 3, [[0, 16]], [[16, 32]], 3),
                   record(8, 131, [[0, 16]], [[16, 32]], 5),
                   record(7, 3, [[3, 11]], [[20, 29]], 1)]
    for control in declaration['caps']['controls']:
        limits = dict(declaration['caps']['small'], **{control['key']: control['value']})
        one(('cap', control['key'], control['value']), 3, cap_records, 3, limits, is_cap=True)
    root_outcomes = []

    def root_one(label, N, output_terms, limits, is_cap=False):
        result = None
        try:
            if time.perf_counter() - started > declaration['small']['max_wall_seconds']:
                raise TimeoutError('declared between-call small wall budget')
            result = read_caller_roots(N, output_terms, limits)
            verify_caller_roots(N, output_terms, result, ledger, small=True)
            if not is_cap:
                assert result['status'] == 'complete'
            outcome = dict(label=label, input_sha256=digest(output_terms),
                           result_sha256=digest(result), status=result['status'], work=result['work'])
            if is_cap:
                outcome['artifact'] = write_new_gzip(artifacts / ('root-cap-%s-%d.json.gz' % (label[1], label[2])),
                    dict(N=N, output_terms=output_terms, result=result))
            root_outcomes.append(outcome)
        except Exception as error:
            write_new_gzip(artifacts / ('root-failure-%05d.json.gz' % len(root_outcomes)),
                dict(label=label, N=N, output_terms=output_terms, result=result, error=repr(error),
                     ledger=dict(ledger), outcomes=outcomes, caller_root_outcomes=root_outcomes,
                     declaration_binding=binding(declaration_path)))
            raise

    for label, N, output_terms in caller_root_small_cases(declaration['small']['caller_root_max_bits']):
        root_one(label, N, output_terms, declaration['caps']['caller_roots'])
    root_cap_terms = [[dict(bits=8, scale=1, source_indices=[[0, 128]], origin=999),
                       dict(bits=8, scale=129, source_indices=[[2, 63]], origin=0)],
                      [dict(bits=5, scale=31, source_indices=[[0, 16]], origin=13)]]
    for control in declaration['caps']['caller_root_controls']:
        key, value = control['key'], control['value']
        limits = dict(declaration['caps']['caller_roots'], **{key: value})
        root_one(('caller_root_cap', key, value), 17, root_cap_terms, limits, is_cap=True)
    summary = dict(schema='lift-orbit-readout-small-v1', all_passed=True,
        calls=calls, regular_calls=regular_calls, cap_calls=cap_calls,
        complete_calls=complete, resource_exits=resources, seconds=time.perf_counter() - started,
        ledger=dict(ledger), outcomes=outcomes, retained_artifacts=retained,
        caller_root_calls=len(root_outcomes), caller_root_outcomes=root_outcomes,
        sources=declaration['sources'], declaration_binding=binding(declaration_path),
        scope=declaration['scope'])
    write_new_json(summary_path, summary)
    return summary


def load_pregrid(expected, ledger):
    verify_binding(expected)
    ledger['pregrid_compressed_binding_bytes'] += expected['bytes']
    with gzip.open(ROOT / expected['path'], 'rb') as stream:
        raw = stream.read()
    ledger['pregrid_compressed_decompression_bytes'] += expected['bytes']
    ledger['pregrid_raw_bytes'] += len(raw)
    assert len(raw) == expected['uncompressed_bytes']
    assert hashlib.sha256(raw).hexdigest() == expected['uncompressed_sha256']
    value = json.loads(raw)
    del raw
    return value


def load_caller_root_terms(N, external, raw_cap, ledger):
    locator = external['locator']
    assert locator['kind'] == 'saved_dyadic_decomposition_rows'
    expected = locator['artifact']
    verify_binding(expected)
    ledger['caller_source_compressed_binding_bytes'] += expected['bytes']
    raw, state = bytearray(), hashlib.sha256()
    with gzip.open(ROOT / expected['path'], 'rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            ledger['caller_source_raw_bytes_read'] += len(block)
            if len(raw) + len(block) > raw_cap:
                ledger['caller_source_compressed_decompression_bytes'] += stream.fileobj.tell()
                return None, dict(status='resource_limit', reason='caller_source_raw_bytes',
                                  raw_prefix_bytes=len(raw), source_binding=expected)
            raw.extend(block)
            state.update(block)
        ledger['caller_source_compressed_decompression_bytes'] += stream.fileobj.tell()
    data = json.loads(raw)
    raw_bytes = len(raw)
    del raw
    terms, constants = [], []
    for output, index in enumerate(locator['rows']):
        row = data['large'][index]
        assert row['N'] == N
        plan = row['plan']
        assert plan['schema'] == 'inverse-dyadic-decomposition-v1'
        assert len(plan['root_terms']) == external['unchanged_root_obligation_counts'][output]
        assert plan['constant_parity'] == external['unchanged_source_constant_parities'][output]
        terms.append(plan['root_terms'])
        constants.append(plan['constant_parity'])
    del data
    gc.collect()
    return terms, dict(status='complete', source_binding=expected,
        raw_bytes=raw_bytes, raw_sha256=state.hexdigest(), rows=locator['rows'],
        source_constant_outputs=sum(value << i for i, value in enumerate(constants)),
        scope='Standard JSON extraction reads only public N and the bound plan root/constants fields; no factor field is accessed. Raw loading/physical Python memory is separate from root-stage logical payload.')


def run_large(declaration, declaration_path, destination):
    from lift_orbit_readout import readout_lift_orbits
    destination = Path(destination)
    summary_path = destination / 'lift-orbit-readout-large-summary.json'
    progress_path = destination / 'lift-orbit-readout-large-progress.json'
    planned = [destination / ('lift-orbit-readout-' + label)
               for label in declaration['policy']['large_order']]
    if any(path.exists() for path in [summary_path, progress_path, *planned]):
        raise FileExistsError('fresh large destination required before any producer call')
    destination.mkdir(parents=True, exist_ok=True)
    summary = dict(schema='lift-orbit-readout-large-v1', sources=declaration['sources'],
                   declaration_binding=binding(declaration_path), runs=[], producer_calls=0,
                   literal_inverse_calls=0, dense_matrix_calls=0, external_root_calls=0,
                   scope=declaration['scope'])
    started = time.perf_counter()

    def one(label, N, inputs, q, external, inherited_constant, source_info, extraction_ledger):
        result, root_result, root_source, audit = None, None, None, Counter()
        root_ledger = Counter()
        one_started = stage_started = time.perf_counter()
        driver_stage, input_hash = 'input_digest', None
        call_seconds = audit_seconds = root_seconds = 0
        try:
            input_hash, input_bytes = stream_digest(inputs, extraction_ledger)
            driver_stage, stage_started = 'producer', time.perf_counter()
            call_started = stage_started
            summary['producer_calls'] += 1
            result = readout_lift_orbits(N, inputs, q, caps=declaration['caps']['large'])
            call_seconds = time.perf_counter() - call_started
            driver_stage, stage_started = 'certificate_replay', time.perf_counter()
            audit_started = stage_started
            verified = replay(N, inputs, q, result, audit, small=False)
            audit_seconds = time.perf_counter() - audit_started
            driver_stage, stage_started = 'caller_root_source', time.perf_counter()
            root_started = stage_started
            root_terms, root_source = load_caller_root_terms(N, external,
                declaration['caps']['caller_source_raw_bytes'], root_ledger)
            root_result = None
            if root_terms is not None:
                driver_stage, stage_started = 'caller_root_readout', time.perf_counter()
                summary['external_root_calls'] += 1
                root_result = read_caller_roots(N, root_terms, declaration['caps']['caller_roots'])
                driver_stage, stage_started = 'caller_root_replay', time.perf_counter()
                verify_caller_roots(N, root_terms, root_result, root_ledger, small=False)
                del root_terms
            root_seconds = time.perf_counter() - root_started
            entry = dict(label=label, N=N, output_count=q, input_records=len(inputs),
                input_sha256=input_hash, input_json_bytes=input_bytes, source_info=source_info,
                external_obligations=external, inherited_residual_constant_outputs=inherited_constant,
                result=result, verified=verified, audit_ledger=dict(audit),
                extraction_ledger=dict(extraction_ledger), producer_seconds=call_seconds,
                audit_seconds=audit_seconds, caller_root_source=root_source,
                caller_root_result=root_result, caller_root_ledger=dict(root_ledger),
                caller_root_seconds=root_seconds, scope=declaration['scope'])
            full_mask = full_values = 0
            if result['status'] == 'complete':
                entry['combined_residual_constant_outputs'] = inherited_constant ^ result['constant_outputs']
                if root_result is not None:
                    full_mask = result['determined_mask'] & root_result['completed_output_mask']
                    full_values = (inherited_constant ^ result['constant_outputs'] ^
                                   root_source['source_constant_outputs'] ^
                                   root_result['values_on_completed_outputs']) & full_mask
            entry.update(whole_prefix_determined_mask=full_mask,
                         whole_prefix_values_on_determined=full_values,
                         whole_prefix_scope='Only bits in this mask have both a determined residual and all separately evaluated caller root obligations/source constants.')
            driver_stage, stage_started = 'artifact', time.perf_counter()
            artifact = write_chunked_artifact(destination / ('lift-orbit-readout-' + label), entry,
                                              declaration['caps']['artifact_raw_bytes'])
            short = dict(label=label, status=result['status'], reason=result['reason'], stage=result['stage'],
                input_records=len(inputs), result=verified, work=result['work'],
                artifact=artifact, audit_ledger=dict(audit), extraction_ledger=dict(extraction_ledger),
                producer_seconds=call_seconds, audit_seconds=audit_seconds,
                caller_root_status=root_result['status'] if root_result is not None else root_source['status'],
                caller_root_reason=root_result['reason'] if root_result is not None else root_source.get('reason'),
                caller_root_stage=root_result['stage'] if root_result is not None else 'source_acquisition',
                caller_root_work=root_result['work'] if root_result is not None else {},
                caller_root_ledger=dict(root_ledger), caller_root_seconds=root_seconds,
                whole_prefix_determined_mask=full_mask, whole_prefix_values_on_determined=full_values)
        except Exception as error:
            failure = dict(schema='lift-orbit-checker-failure-v1', label=label,
                status='checker_artifact_resource_limit' if isinstance(error, ArtifactLimit) else 'checker_failure',
                driver_stage=driver_stage, source_info=source_info, input_sha256=input_hash,
                external_obligations=external, error=repr(error),
                producer_status=result.get('status') if result is not None else None,
                producer_work=result.get('work') if result is not None else None,
                producer_ledger_scope='Returned attempted-work ledger' if result is not None else 'Producer raised before returning a ledger; call count and elapsed stage time are retained, no bit tally is fabricated.',
                producer_active_event=result.get('active_event') if result is not None else None,
                caller_root_status=root_result.get('status') if root_result is not None else None,
                caller_root_work=root_result.get('work') if root_result is not None else None,
                caller_root_active_event=root_result.get('active_event') if root_result is not None else None,
                caller_root_source=root_source, caller_root_ledger=dict(root_ledger),
                audit_ledger=dict(audit), extraction_ledger=dict(extraction_ledger),
                elapsed_seconds=time.perf_counter() - one_started,
                failed_stage_seconds=time.perf_counter() - stage_started,
                completed_stage_seconds=dict(producer=call_seconds, audit=audit_seconds, caller_roots=root_seconds),
                summary_at_failure=summary, answer_status='unavailable; no whole-prefix values exposed',
                unattempted_cases=declaration['policy']['large_order'][summary['producer_calls']:])
            if isinstance(error, ArtifactLimit):
                failure.update(archive_resource_work=error.work,
                    full_result_preservation='The declared archive preflight capped; the complete result was not encoded or retried. Input bindings, paid producer work and the capped serialization prefix ledger are retained.')
            else:
                try:
                    failure['full_artifact'] = write_chunked_artifact(
                        destination / ('lift-orbit-readout-' + label + '-failure'),
                        dict(label=label, source_info=source_info, result=result,
                             caller_root_result=root_result, caller_root_source=root_source,
                             error=repr(error), audit_ledger=dict(audit)),
                        declaration['caps']['artifact_raw_bytes'])
                except ArtifactLimit as archive_error:
                    failure.update(archive_resource_work=archive_error.work,
                                   full_result_preservation='Failure artifact capped under its fixed raw-byte/digit bound; no serialization retry.')
            write_failure_capsule(destination / ('lift-orbit-readout-' + label + '-failure.json'),
                                  failure, declaration['caps']['failure_capsule_bytes'])
            raise
        summary['runs'].append(short)
        progress_path.write_text(json.dumps(summary, sort_keys=True, indent=2) + '\n')
        print(json.dumps({key: short[key] for key in ('label', 'status', 'reason', 'producer_seconds')}), flush=True)

    for pair in declaration['large_pairs']:
        acquisition, final_ledger = Counter(), Counter()
        acquisition_stage, acquisition_started = 'return_metadata', time.perf_counter()
        try:
            metadata_events = list(extract_archive_events(pair['return_archive'], acquisition,
                                                          **declaration['caps']['extraction']))
            assert len(metadata_events) == 1
            returned = metadata_events[0][0]
            assert returned['status'] == 'complete'
            external = returned['external_obligations']
            assert external['output_names'] == pair['output_names']
            acquisition_stage = 'external_binding'
            verify_binding(external['locator']['artifact'])
            acquisition['external_root_source_binding_bytes'] += external['locator']['artifact']['bytes']
            acquisition_stage = 'pregrid_extraction'
            old = load_pregrid(pair['pregrid_binding'], acquisition)
            assert old['label'] == pair['label'] and old['result']['status'] == 'complete'
            N, q, pregrid = old['N'], len(old['output_names']), old['result']['records']
            assert q == 4 and N.bit_length() == pair['input_bits']
            assert old['source_metadata']['unchanged_root_terms'] == external['unchanged_root_obligation_counts']
            assert old['source_metadata']['unchanged_constants'] == external['unchanged_source_constant_parities']
            inherited = old['result']['constant_outputs']
            del old
            gc.collect()
            acquisition_stage = 'pregrid_case'
            one(pair['label'] + '-pregrid', N, pregrid, q, external, inherited,
                dict(kind='frozen_pregrid', artifact=pair['pregrid_binding']), acquisition)
            del pregrid
            gc.collect()
            acquisition_stage = 'final_group_extraction'
            final, metadata = extract_recompressed(pair['producer_archive'],
                        returned['stages']['recompressed'], final_ledger, declaration['caps']['extraction'])
            assert metadata['footer']['constant_outputs'] == returned['constant_outputs']
            assert returned['combined_residual_constant_outputs'] == pair['combined_residual_constant_outputs']
            acquisition_stage = 'recompressed_case'
            one(pair['label'] + '-recompressed', N, final, q, external,
                pair['combined_residual_constant_outputs'],
                dict(kind='frozen_final_pass2_groups', producer_archive=pair['producer_archive'],
                     return_archive=pair['return_archive'], extraction=metadata), final_ledger)
            del final, metadata, returned
            gc.collect()
        except Exception as error:
            write_failure_capsule(destination / ('lift-orbit-readout-' + pair['label'] + '-phase-failure.json'),
                dict(schema='lift-orbit-phase-failure-v1', status='checker_phase_failure',
                    label=pair['label'], stage=acquisition_stage, error=repr(error), input_bindings=pair,
                    pregrid_extraction_ledger=dict(acquisition), final_extraction_ledger=dict(final_ledger),
                    summary_at_failure=summary, elapsed_pair_seconds=time.perf_counter() - acquisition_started,
                    answer_status='unavailable for failed case; existing completed case artifacts retain their own status',
                    unattempted_cases=declaration['policy']['large_order'][summary['producer_calls']:]),
                declaration['caps']['failure_capsule_bytes'])
            raise
    assert [row['label'] for row in summary['runs']] == declaration['policy']['large_order']
    summary['paired_consistency'] = []
    for pair in declaration['large_pairs']:
        before, = [row for row in summary['runs'] if row['label'] == pair['label'] + '-pregrid']
        after, = [row for row in summary['runs'] if row['label'] == pair['label'] + '-recompressed']
        intersection = before['whole_prefix_determined_mask'] & after['whole_prefix_determined_mask']
        values_before = before['whole_prefix_values_on_determined'] & intersection
        values_after = after['whole_prefix_values_on_determined'] & intersection
        check = dict(label=pair['label'], before_mask=before['whole_prefix_determined_mask'],
                     after_mask=after['whole_prefix_determined_mask'], intersection_mask=intersection,
                     before_values_on_intersection=values_before, after_values_on_intersection=values_after,
                     agree=values_before == values_after,
                     before_status=dict(residual=before['status'], residual_reason=before['reason'],
                                        caller_roots=before['caller_root_status'], caller_root_reason=before['caller_root_reason']),
                     after_status=dict(residual=after['status'], residual_reason=after['reason'],
                                       caller_roots=after['caller_root_status'], caller_root_reason=after['caller_root_reason']),
                     reason='Jointly determined coordinates compared' if intersection else 'No jointly determined coordinate; this is not evidence of equal unknown values',
                     scope='Same original prefix/root/source-constant bindings; only jointly determined coordinates are compared.')
        summary['paired_consistency'].append(check)
        if not check['agree']:
            write_failure_capsule(destination / ('lift-orbit-readout-' + pair['label'] + '-pair-failure.json'),
                                  dict(check=check, summary_at_failure=summary),
                                  declaration['caps']['failure_capsule_bytes'])
            raise AssertionError('paired whole-prefix values disagree')
    summary.update(all_audited=True, seconds=time.perf_counter() - started,
                   complete_calls=sum(row['status'] == 'complete' for row in summary['runs']),
                   resource_exits=sum(row['status'] == 'resource_limit' for row in summary['runs']))
    write_new_json(summary_path, summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    parser.add_argument('--output-dir', type=Path, default=RESULTS)
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    declaration_path, output_dir = args.declaration.resolve(), args.output_dir.resolve()
    declaration_path.relative_to(ROOT)
    output_dir.relative_to(ROOT)
    with json_digit_guard():
        if args.phase == 'declare':
            if args.execute:
                raise SystemExit('--execute is only for a numerical phase')
            if declaration_path.exists():
                raise FileExistsError(declaration_path)
            declaration = declaration_design()
            write_new_json(declaration_path, declaration)
            print(json.dumps(dict(declaration=binding(declaration_path), sources=declaration['sources'])))
            return
        if not args.execute:
            raise SystemExit('Numerical phases require --execute after review of the frozen declaration.')
        declaration = load_declaration(declaration_path)
        if args.phase == 'small':
            result = run_small(declaration, declaration_path, output_dir)
        else:
            small_path = output_dir / 'lift-orbit-readout-small.json'
            small_result = json.loads(small_path.read_text())
            assert small_result['all_passed']
            assert small_result['sources'] == declaration['sources']
            assert small_result['declaration_binding'] == binding(declaration_path)
            result = run_large(declaration, declaration_path, output_dir)
        print(json.dumps({key: result[key] for key in ('schema', 'seconds') if key in result}))


if __name__ == '__main__':
    main()
