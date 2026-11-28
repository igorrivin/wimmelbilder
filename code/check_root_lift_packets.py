#!/usr/bin/env python3
"""Declared independent literal/explicit-root checks; importing makes no calls.

The original numerical experiments are never rerun. Source/declaration review
must precede the separately invoked declare/small/large commands.
"""
import argparse
from collections import Counter
from contextlib import contextmanager
import gzip
import hashlib
import json
import math
from pathlib import Path
import random
import sys
import time

import root_lift_packets as subject
import inverse_involution_parity as root_helper

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
DECL = RESULTS/'halfturn-root-lift-declaration.json'
PUBLIC = ROOT/'code/results/large-carry-incidence-declaration.json'
SOURCES = ('root_lift_packets.py', 'check_root_lift_packets.py',
           'inverse_involution_parity.py')
FROZEN = {'root_lift_packets.py':
          '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
          'inverse_involution_parity.py':
          '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
CAPS = dict(max_input_bits=8192, max_root_bits=4096, max_calls=10000,
            max_helper_calls=20000, max_literal_entries=20000000,
            max_point_entries=2000000, max_audit_bit_work=10**14,
            max_producer_bit_work=10**14, max_payload_bits=256000000,
            max_input_bytes=2097152, max_verified_summary_bytes=8388608,
            max_record_bytes=2097152,
            max_metadata_bytes=8388608, max_archive_bytes=268435456,
            max_packaging_bit_work=10**16, max_failure_packaging_bit_work=10**14,
            max_json_objects=20000000, max_json_container=10000,
            max_json_stack=20000, json_digit_limit=20000,
            raw_chunk_bytes=33554432)
POLICY = dict(retries=0, scale_enumeration_max_bits=6,
              large_scale_leaves=0, sampled_seeds=0,
              failure='retain prefixes and stop; no cap raises or retries',
              scope='Coefficient/root-packet controls, not factor readout')


class Limit(Exception):
    pass


@contextmanager
def digit_guard():
    old = sys.get_int_max_str_digits()
    if old != 0 and old < CAPS['json_digit_limit']:
        sys.set_int_max_str_digits(CAPS['json_digit_limit'])
    try:
        yield
    finally:
        sys.set_int_max_str_digits(old)


class Audit(Counter):
    def charge(self, key, amount=1, unit=1):
        self[key] += amount
        self['bit_work'] += amount*unit
        if self['bit_work'] > CAPS['max_audit_bit_work']:
            raise Limit('max_audit_bit_work')
        if key in ('literal_entries', 'point_entries', 'helper_calls'):
            if self[key] > CAPS['max_'+key]:
                raise Limit('max_'+key)

    def inv(self, x, bits):
        self.charge('reference_inverses', unit=64*(bits+1)**2)
        return pow(x, -1, 1 << bits)

    def reserve(self, bits):
        self['peak_payload_bits'] = max(self['peak_payload_bits'], bits)
        if bits > CAPS['max_payload_bits']:
            raise Limit('max_payload_bits')


def binding(path, ledger=None):
    path = Path(path)
    if path.stat().st_size > CAPS['max_archive_bytes']:
        raise Limit('binding_bytes')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        while block := stream.read(65536):
            if ledger is not None:
                ledger['hash_bytes'] += len(block)
                ledger['bit_work'] += 128*len(block)
                if ledger['bit_work'] > CAPS['max_packaging_bit_work']:
                    raise Limit('max_packaging_bit_work')
            digest.update(block)
    return dict(path=str(path.relative_to(ROOT)), bytes=path.stat().st_size,
                sha256=digest.hexdigest())


def encode(value, ledger, limit, work_limit=None):
    """Bound tokens before JSON conversion; bytes/costs remain a separate ledger."""
    work_limit = CAPS['max_packaging_bit_work'] if work_limit is None else work_limit
    stack = [(value, 0)]
    while stack:
        x, depth = stack.pop()
        if depth > 64:
            raise Limit('json_depth')
        ledger['json_objects'] += 1
        ledger['bit_work'] += 64
        if ledger['json_objects'] > CAPS['max_json_objects']:
            raise Limit('max_json_objects')
        if type(x) is int:
            if x.bit_length() > 16384:
                raise Limit('json_integer_bits')
            ledger['bit_work'] += 64*(x.bit_length()+1)**2
        elif type(x) is float:
            if not math.isfinite(x):
                raise ValueError('nonfinite timing metadata')
            ledger['bit_work'] += 8192
        elif isinstance(x, str):
            if len(x) > 16384:
                raise Limit('json_string_length')
            ledger['bit_work'] += 32*len(x)+128
        elif isinstance(x, dict):
            if len(x) > CAPS['max_json_container'] or len(stack)+2*len(x) > CAPS['max_json_stack']:
                raise Limit('max_json_container')
            ledger['bit_work'] += 128*len(x)
            stack.extend((y, depth+1) for pair in x.items() for y in pair)
        elif isinstance(x, (list, tuple)):
            if len(x) > CAPS['max_json_container'] or len(stack)+len(x) > CAPS['max_json_stack']:
                raise Limit('max_json_container')
            ledger['bit_work'] += 64*len(x)
            stack.extend((y, depth+1) for y in x)
        elif x is not None and type(x) is not bool:
            raise ValueError('unsupported JSON value')
        if ledger['bit_work'] > work_limit:
            raise Limit('max_packaging_bit_work')
    out = bytearray()
    encoder = json.JSONEncoder(sort_keys=True, separators=(',', ':'), allow_nan=False)
    with digit_guard():
        for token in encoder.iterencode(value):
            block = token.encode('ascii')
            ledger['measured_bytes'] += len(block)
            if len(out)+len(block)+1 > limit:
                raise Limit('json_bytes')
            out.extend(block)
            ledger['bit_work'] += 64*len(block)
            if ledger['bit_work'] > work_limit:
                raise Limit('max_packaging_bit_work')
    out.append(10)
    return bytes(out)


def write_json(path, value, ledger, replace=False, failure=False):
    raw = encode(value, ledger, CAPS['max_metadata_bytes'],
                 CAPS['max_failure_packaging_bit_work'] if failure else None)
    path = Path(path)
    pending = path.with_suffix(path.suffix+'.pending') if replace else path
    with pending.open('xb') as stream:
        ledger['emission_attempt_bytes'] += len(raw)
        stream.write(raw)
        ledger['emitted_bytes'] += len(raw)
    if replace:
        pending.replace(path)
    return binding(path, ledger)


def load(path, audit, byte_cap=None):
    path = Path(path)
    size = path.stat().st_size
    if size > (CAPS['max_input_bytes'] if byte_cap is None else byte_cap):
        raise Limit('max_input_bytes')
    audit.reserve(64*size+1048576)
    audit.charge('input_bytes', size, 64)
    def integer(token):
        if len(token) > CAPS['max_input_bits']//3+3:
            raise Limit('input_integer_digits')
        audit.charge('input_integer_conversion', unit=64*len(token)**2)
        n = int(token)
        if n.bit_length() > CAPS['max_input_bits']:
            raise Limit('input_integer_bits')
        return n
    def finite_float(token):
        if len(token) > 128:
            raise Limit('input_float_token')
        audit.charge('input_float_conversion', unit=8192)
        value = float(token)
        if not math.isfinite(value):
            raise ValueError('nonfinite input float')
        return value
    with digit_guard():
        return json.loads(path.read_bytes(), parse_int=integer,
                          parse_float=finite_float,
                          parse_constant=lambda token: (_ for _ in ()).throw(ValueError(token)))


class Archive:
    def __init__(self, directory, ledger):
        self.directory, self.ledger = directory, ledger
        directory.mkdir()
        self.chunks, self.stream = [], None
        self.total, self.lines = 0, 0
        self.whole = hashlib.sha256()

    def start(self):
        self.path = self.directory/f'part-{len(self.chunks):04d}.jsonl.gz'
        self.stream = gzip.open(self.path, 'xb')
        self.used, self.part = 0, hashlib.sha256()

    def close_part(self):
        if self.stream is None:
            return
        self.stream.close()
        self.chunks.append(dict(binding(self.path, self.ledger),
            raw_offset=self.total-self.used, raw_bytes=self.used,
            raw_sha256=self.part.hexdigest()))
        self.stream = None

    def emit(self, value):
        raw = encode(value, self.ledger, CAPS['max_record_bytes'])
        if self.total+len(raw) > CAPS['max_archive_bytes']:
            raise Limit('max_archive_bytes')
        cursor = 0
        while cursor < len(raw):
            if self.stream is None:
                self.start()
            amount = min(len(raw)-cursor, CAPS['raw_chunk_bytes']-self.used)
            block = raw[cursor:cursor+amount]
            self.ledger['bit_work'] += 128*amount
            if self.ledger['bit_work'] > CAPS['max_packaging_bit_work']:
                raise Limit('max_packaging_bit_work')
            self.ledger['emission_attempt_bytes'] += amount
            self.stream.write(block)
            self.ledger['emitted_bytes'] += amount
            self.ledger['compression_input_bytes'] += amount
            self.part.update(block); self.whole.update(block)
            self.total += amount; self.used += amount; cursor += amount
            if self.used == CAPS['raw_chunk_bytes']:
                self.close_part()
        self.lines += 1

    def finish(self):
        self.close_part()
        return dict(chunks=self.chunks, raw_bytes=self.total, lines=self.lines,
                    raw_sha256=self.whole.hexdigest(),
                    raw_chunk_bytes=CAPS['raw_chunk_bytes'])


def feature(bits, lo, hi, slope=1, offset=0, period=None):
    p = 1 << (bits-1) if period is None else period
    return dict(modulus=p, slope=slope % p, offset=offset % p, lo=lo, hi=hi)


def member(f, x, audit, bits):
    audit.charge('predicate_evaluations', unit=16*(bits+1)**2)
    return int(f['lo'] <= (f['slope']*((x-1)//2)+f['offset']) % f['modulus'] < f['hi'])


def literal_roots(N, bits, c, audit):
    assert bits <= 6
    M = 1 << bits
    answer = []
    for x in range(1, M, 2):
        audit.charge('literal_entries', unit=32*(bits+1)**2)
        if c*x*x % M == N % M:
            answer.append(x)
    return answer


def expected_large_roots(case, audit):
    h = case['lower_bits']; H = 1 << h
    audit.charge('expected_root_construction', unit=32*(h+1)**2)
    if case['reference']['kind'] == 'nonsquare':
        return []
    a = case['reference']['anchor']
    return sorted({a % H, -a % H, (a+H//2) % H, (-a+H//2) % H})


def audit_packet(case, result, audit, large=False):
    N, k, h, c = (case[key] for key in ('N', 'top_bits', 'lower_bits', 'scale'))
    f = case['feature']; M, H = 1 << k, 1 << h
    window = case.get('scale_window')
    full = window is None or window == [0, M]
    work = result['work']
    if result['inputs'] is not None:
        assert result['inputs'] == dict(N=N, top_bits=k, lower_bits=h,
            scale=c, feature=f, scale_window=window)
    if result['packet'] is not None:
        assert result['packet'] == dict(kind='complete' if full else 'interval-clipped',
            seed='canonical lower function extended by zero', scale_residue=c,
            scale_modulus_bits=h, ambient_scale_count_power_two=k-h,
            section_support=[0, H],
            tensor_factors='section and periodic scale image' if full else None)
    assert result['status'] in ('complete', 'resource_limit')
    assert work['scale_leaves_enumerated'] == 0
    assert work['helper_calls'] == len(result['helper_records'])
    assert work['completed_helpers'] == sum(r['complete'] for r in result['helper_records'])
    assert work['bit_work'] == sum(v for key, v in work.items() if key.endswith('_bit_work'))
    assert work['payload_bits'] == work['peak_payload_bits']
    if result['status'] == 'resource_limit':
        assert result['value_mod2'] is None and result['rejected_reservation'] is not None
    else:
        assert result['value_mod2'] in (0, 1) and result['rejected_reservation'] is None
    for index, rec in enumerate(result['helper_records']):
        assert rec['complete'] or index == len(result['helper_records'])-1
        proxy = sum(v for key, v in rec['work'].items()
                    if key.endswith('_bit_work_proxy') or key.endswith('_bit_proxy'))
        assert proxy <= rec['allowance']
        if rec['complete']:
            assert rec['observed_helper_proxy'] == proxy <= rec['allowance']
    lower = result['lower_root_certificate']
    if lower is None:
        assert result['status'] == 'resource_limit' and not result['candidates']
        assert len(result['helper_records']) <= 1
        return dict(complete=False, checked_candidates=0)
    assert result['helper_records'][0]['kind'] == 'lower-root'
    assert result['helper_records'][0]['complete']
    assert lower['modulus_bits'] == h and lower['scale'] == c
    expected = expected_large_roots(case, audit) if large else literal_roots(N, h, c, audit)
    assert lower['roots'] == expected
    inverse = audit.inv(c, h)
    assert lower['target'] == N*inverse % H
    for x in expected:
        audit.charge('root_equation_checks', unit=32*(k+1)**2)
        assert 0 < x < H and x % 2 and c*x*x % H == N % H
    supported = [x for x in expected if member(f, x, audit, h)]
    assert len(result['helper_records'])-1 <= len(supported)
    for rec, x in zip(result['helper_records'][1:], supported):
        assert rec['kind'] == 'upper-inverse' and rec['root'] == x and not full
    assert lower['selected_roots'] == supported
    assert lower['fixed_point_count'] == len(supported)
    assert lower['value_mod2'] == len(supported) % 2
    assert work['feature_evaluations'] == len(expected)
    assert len(result['candidates']) <= len(supported)
    selected = []
    for row, x in zip(result['candidates'], supported):
        assert row['root'] == x
        scale = None if full else N*pow(audit.inv(x, k), 2, M) % M
        if not full:
            audit.charge('scale_products', unit=64*(k+1)**2)
            assert scale % H == c
        accepted = full or window[0] <= scale < window[1]
        assert row == dict(root=x, upper_scale=scale, accepted=accepted)
        if accepted:
            selected.append(x)
    assert result['selected_roots'] == selected
    if result['status'] == 'complete':
        assert len(result['helper_records']) == (1 if full else 1+len(supported))
        assert len(result['candidates']) == len(supported)
        assert result['value_mod2'] == len(selected) % 2
        assert result['packet']['ambient_scale_count_power_two'] == k-h
        assert result['packet']['kind'] == ('complete' if full else 'interval-clipped')
        if not large:
            literal = 0
            for scale in range(c, M, H):
                if window is not None and not window[0] <= scale < window[1]:
                    continue
                audit.charge('literal_scale_leaves')
                for x in range(1, M, 2):
                    audit.charge('literal_entries', unit=32*(k+1)**2)
                    if x < H and scale*x*x % M == N:
                        literal ^= member(f, x, audit, h)
            assert literal == result['value_mod2']
        if 'expected_value' in case:
            assert result['value_mod2'] == case['expected_value']
    return dict(complete=result['status'] == 'complete', checked_candidates=len(result['candidates']),
                lower_root_count=len(expected), implicit_scale_count_bits=k-h+1)


def algebra_controls(audit, progress):
    """Every small tensor entry is compared; no producer is called here."""
    counts = Counter(); digest = hashlib.sha256()
    progress.update(counts=counts, digest=digest, current=None)
    def compare(a, b, key):
        audit.charge('literal_entries', unit=128)
        assert a == b, (key, a, b)
        counts[key] += 1; digest.update(bytes((a, b)))
    for h in (1, 2, 3):
        H = 1 << h; lower = list(range(1, H, 2)); n = len(lower)
        def f(mask, x):
            return mask >> ((x % H-1)//2) & 1
        for k in (h+1, h+2, h+3):
            M = 1 << k; units = list(range(1, M, 2))
            for mask in range(1 << n):
                for c in lower:
                    progress['current'] = dict(kind='packet', h=h, k=k, mask=mask, scale=c)
                    ci = pow(c, -1, H)
                    lifts = list(range(c, M, H))
                    invs = [pow(v, -1, M) for v in lifts]
                    audit.charge('small_inverse_setup', len(lifts)+1, 64*(k+1)**2)
                    for x in units:
                        sx = int(x < H)*f(mask, x)
                        for y in units:
                            lhs = 0
                            for inv in invs:
                                audit.charge('literal_entries', unit=32*(k+1)**2)
                                z = inv*y % M
                                lhs ^= sx*int(z < H)*f(mask, z)
                            compare(lhs, sx*f(mask, ci*y), 'complete_packet_tensor')
                    for N in units:
                        lhs = 0
                        for scale in lifts:
                            audit.charge('algebra_scale_leaves')
                            for x in units:
                                audit.charge('literal_entries', unit=32*(k+1)**2)
                                if x < H and scale*x*x % M == N:
                                    lhs ^= f(mask, x)
                        rhs = sum(f(mask, x) for x in lower if c*x*x % H == N % H) % 2
                        audit.charge('literal_entries', len(lower), 32*(h+1)**2)
                        compare(lhs, rhs, 'complete_packet_root')
        M = 2*H; units = list(range(1, M, 2)); j = 1+H
        for c in units:
            inv, other = pow(c, -1, M), pow(j*c % M, -1, M)
            for aa in range(1 << n):
                for bb in range(1 << n):
                    progress['current'] = dict(kind='paired', h=h, a=aa, b=bb, scale=c)
                    for x in units:
                        for y in units:
                            A, B = f(aa, x), f(bb, x)
                            sx, tx = int(x < H)*A, int(x < H)*B
                            z, zz = inv*y % M, other*y % M
                            sAy, sBy = int(y < H)*f(aa, y), int(y < H)*f(bb, y)
                            sAz, sBz = int(z < H)*f(aa, z), int(z < H)*f(bb, z)
                            sAzz, sBzz = int(zz < H)*f(aa, zz), int(zz < H)*f(bb, zz)
                            diag = sx*(sAz ^ sAzz)
                            polar = (sx*sBz) ^ (tx*sAz) ^ (sx*sBzz) ^ (tx*sAzz)
                            low = (sx*f(bb, y)) ^ (B*sAy) ^ (sx*f(bb, j*y)) ^ (B*int((j*y)%M < H)*f(aa, j*y))
                            dr = sx*f(aa, inv*y)
                            pr = (sx*f(bb, inv*y)) ^ (tx*f(aa, inv*y))
                            lr = B*f(aa, y)
                            compare(diag, dr, 'paired_diagonal_tensor')
                            compare(polar, pr, 'paired_polar_tensor')
                            compare(low, lr, 'invariant_two_polar_tensor')
                            compare((diag*1) ^ (polar*3) ^ (low*6),
                                    (dr*1) ^ (pr*3) ^ (lr*6), 'output_vector_tensor')
                    for N in units:
                        pv, zv = 0, 0
                        for x in units:
                            audit.charge('literal_entries', unit=128*(h+2)**2)
                            y = N*pow(x, -1, M) % M
                            z = inv*y % M
                            pv ^= int(x < H)*f(aa, x)*int(z < H)*f(bb, z)
                            pv ^= int(x < H)*f(bb, x)*int(z < H)*f(aa, z)
                            zv ^= f(aa, x)*f(bb, y)
                        compare(pv, 0, 'polar_kernel_zero')
                        compare(zv, 0, 'invariant_kernel_zero')
                for N in units:
                    left = sum(f(aa, x) for x in lower if c*x*x % M == N) % 2
                    right = sum(f(aa, x) for x in lower if j*c*x*x % M == N) % 2
                    lo = sum(f(aa, x) for x in lower if c*x*x % H == N % H) % 2
                    audit.charge('literal_entries', 3*len(lower), 32*(h+2)**2)
                    compare(left ^ right, lo, 'paired_diagonal_root')
    assert counts['complete_packet_root'] == 3836
    assert counts['paired_diagonal_root'] == 1096
    return dict(counts=dict(counts), comparison_sha256=digest.hexdigest(), work=dict(audit))


def small_cases():
    for h in (1, 2, 3):
        H, P = 1 << h, 1 << (h-1)
        for k in (h+1, h+2, h+3):
            for lo in range(P+1):
                for hi in range(lo, P+1):
                    for c in range(1, H, 2):
                        for N in range(1, 1 << k, 2):
                            yield dict(label=f'interval-{k}-{h}-{lo}-{hi}-{c}-{N}',
                                N=N, top_bits=k, lower_bits=h, scale=c, feature=feature(h, lo, hi))
    rng = random.Random(13920261128)
    for k in (5, 6):
        for index in range(64):
            h = 1+rng.randrange(k); p = 1 << rng.randrange(h)
            lo, hi = sorted((rng.randrange(p+1), rng.randrange(p+1)))
            window = None if index % 3 == 0 else sorted((rng.randrange((1 << k)+1), rng.randrange((1 << k)+1)))
            yield dict(label=f'fixed-{k}-{index}', N=2*rng.randrange(1 << (k-1))+1,
                top_bits=k, lower_bits=h, scale=2*rng.randrange(1 << (h-1))+1,
                feature=feature(h, lo, hi, 2*rng.randrange(max(1, p//2))+1,
                                rng.randrange(p), p), scale_window=window)
    for h in (1, 2, 3, 4):
        for full in (False, True):
            yield dict(label=f'equal-width-{h}-{int(full)}', N=1, top_bits=h,
                lower_bits=h, scale=1, feature=feature(h, 0, (1 << (h-1)) if full else 0))


def cap_cases():
    base = dict(N=1, top_bits=8, lower_bits=4, scale=1, feature=feature(4, 0, 8))
    for cap in subject.DEFAULT_CAPS:
        yield dict(base, label='zero-'+cap, caps={cap: 0}, expected_status='resource_limit')
    validation = sum(max(1, x.bit_length())+64 for x in
        (1, 8, 4, 1, *base['feature'].values()))
    before = validation+256*(8+4+1024)+32*(8+4+128)+512*((4+1)**2+8+1)
    membership = 8*(4+1)**2
    yield dict(base, label='cap-membership', caps=dict(max_bit_work=before+membership-1),
        expected_status='resource_limit', expected_stage='lower-root-membership')
    yield dict(base, label='cap-output', caps=dict(max_bit_work=before+4*membership),
        expected_status='resource_limit', expected_stage='output')
    extra_validation = sum(max(1, x.bit_length())+64 for x in (0, 128))
    clipped = before+extra_validation+4*membership
    for name, budget, stage in (
        ('inverse', clipped, 'upper-scale-inverse'),
        ('scale', clipped+64*9**2, 'upper-scale-membership'),
        ('next-inverse', clipped+80*9**2, 'upper-scale-inverse')):
        yield dict(base, label='cap-'+name, scale_window=[0, 128],
            caps=dict(max_bit_work=budget), expected_status='resource_limit', expected_stage=stage)


def masks(h, length_bits):
    P = 1 << (h-1)
    return [feature(h, 0, 0), feature(h, 0, P), feature(h, 0, P//4),
            feature(h, P//4, P//2), feature(h, 0, P//2),
            feature(h, 1 << (length_bits//2-2), 1 << (length_bits//2-1)),
            feature(h, 0, P//4, P//2+1), feature(h, 0, P//4+1, 3, 1)]


def large_cases(public, audit):
    for item in public['inputs']:
        k, N = item['input_bits'], item['N']
        assert k in (2048, 4096) and N.bit_length() == k and N % 2
        M = 1 << k
        for h in (k-1, 8, 32, 64):
            H = 1 << h; length_bits = k if h == k-1 else h
            anchors = (3, (1 << (length_bits//2-1))+3, None)
            for ai, anchor in enumerate(anchors):
                audit.charge('case_acquisition', unit=64*(k+1)**2)
                target = 3 if anchor is None else anchor*anchor % H
                c = N*audit.inv(target, h) % H
                ref = dict(kind='nonsquare' if anchor is None else 'square', anchor=anchor)
                for fi, f in enumerate(masks(h, length_bits)):
                    base = dict(label=f'large-{k}-{h}-{ai}-{fi}', N=N,
                        top_bits=k, lower_bits=h, scale=c, feature=f, reference=ref,
                        one_step=h == k-1, mask_index=fi)
                    if anchor is None or fi in (0, 1, 4):
                        base['expected_value'] = 0
                    elif fi in (2, 3):
                        base['expected_value'] = 1
                    yield base
                    if h != k-1 and ai == 0 and fi == 2:
                        t0 = N*pow(audit.inv(3, k), 2, M) % M
                        t1 = N*pow(audit.inv(H-3, k), 2, M) % M
                        audit.charge('window_acquisition', unit=128*(k+1)**2)
                        for name, window, expected in (
                            ('low', [0, M//2], None), ('high', [M//2, M], None),
                            ('empty', [0, 0], 0), ('point-in', [t0, t0+1], 1),
                            ('point-out', [t1, t1+1], 0)):
                            extra = dict(base, label=base['label']+'-'+name,
                                         scale_window=window, paired_full_label=base['label'])
                            extra.pop('expected_value', None)
                            if expected is not None:
                                extra['expected_value'] = expected
                            yield extra


def top_phase_checks(case, result, audit, records):
    """Two new helper calls, each checked against an explicit complete root set."""
    N, k = case['N'], case['top_bits']; M = 1 << k; H = M//2
    anchor = case['reference']['anchor']; f = case['feature']
    target = 3 if anchor is None else anchor*anchor % M
    c = N*audit.inv(target, k) % M
    for phase in (0, 1):
        target_now = (target+phase*H) % M
        expected = [] if anchor is None else sorted({
            (anchor+phase*H//2) % M, (-anchor-phase*H//2) % M,
            (anchor+phase*H//2+H) % M, (-anchor-phase*H//2+H) % M})
        work = {}
        record = dict(phase=phase, scale=c*(1+phase*H) % M,
                      target=target_now, helper_work=work, complete=False,
                      call_entered=False, helper_returned=False)
        records.append(record)
        if audit['helper_calls']+1 > CAPS['max_helper_calls']:
            raise Limit('max_helper_calls')
        audit.charge('helper_reserved_bit_work', unit=512*(k+1)**2)
        record['call_entered'] = True
        audit['helper_calls'] += 1
        actual = list(root_helper.odd_square_roots_mod_power_two(target_now, k, work=work))
        record['roots'] = actual
        record['helper_returned'] = True
        assert actual == expected
        selected = [x for x in actual if x < H and member(f, x, audit, k-1)]
        proxy = sum(v for key, v in work.items() if key.endswith('_bit_work_proxy') or key.endswith('_bit_proxy'))
        assert proxy <= 512*(k+1)**2
        record.update(selected=selected, value=len(selected) % 2,
                      observed_proxy=proxy, complete=True)
    assert records[0]['value'] ^ records[1]['value'] == result['value_mod2']
    if anchor is not None and case['mask_index'] in (2, 3, 4):
        assert [r['value'] for r in records] == {2: [1, 0], 3: [0, 1], 4: [1, 1]}[case['mask_index']]
    return records


def large_point_checks(case, audit):
    """Fixed point witnesses, not a whole-domain tensor enumeration."""
    k, h = case['top_bits'], case['lower_bits']; M, H = 1 << k, 1 << h
    c, f = case['scale'], case['feature']; ci = audit.inv(c, h)
    anchor = case['reference']['anchor'] or 3
    xs = [1, 3, anchor, (H//2-anchor) % M, (H//2+anchor) % M,
          H-anchor, H+anchor, M-anchor]
    endpoint_inverse = audit.inv(f['slope'], f['modulus'].bit_length()-1)
    for endpoint in (f['lo'], f['hi']):
        audit.charge('boundary_point_acquisition', unit=32*(h+1)**2)
        u = endpoint_inverse*(endpoint-f['offset']) % f['modulus']
        xs.append(2*u+1)
    window = case.get('scale_window')
    nonzero, checked = 0, 0
    j = 1+M//2
    if case.get('one_step'):
        top_ci, top_other = audit.inv(c, k), audit.inv(j*c % M, k)
        other_f = masks(h, k)[(case['mask_index']+1) % 8]
    for x in xs:
        assert 0 < x < M and x % 2
        sx = int(x < H)*member(f, x % H, audit, h)
        for y in (1, x, c*x % M, j*c*x % M):
            audit.charge('point_entries', unit=128*(k+1)**2)
            z = ci*y % H
            cs = y*audit.inv(z, k) % M
            audit.charge('point_scale_products', unit=32*(k+1)**2)
            assert cs % H == c
            actual_z = audit.inv(cs, k)*y % M
            assert actual_z == z and actual_z < H
            gate = window is None or window[0] <= cs < window[1]
            lhs = sx*member(f, actual_z, audit, h)*gate
            rhs = sx*member(f, z, audit, h)*gate
            assert lhs == rhs
            nonzero += lhs; checked += 1
            if case.get('one_step'):
                A = member(f, x % H, audit, h)
                B = member(other_f, x % H, audit, h)
                Ay = member(f, y % H, audit, h)
                By = member(other_f, y % H, audit, h)
                zy = j*y % M
                polar1 = int(x < H)*A*By ^ B*int(y < H)*Ay
                polarj = int(x < H)*A*By ^ B*int(zy < H)*Ay
                assert polar1 ^ polarj == B*Ay
                z1, z2 = top_ci*y % M, top_other*y % M
                Az = member(f, z1 % H, audit, h)
                Bz = member(other_f, z1 % H, audit, h)
                diag = int(x < H)*A*Az*(int(z1 < H) ^ int(z2 < H))
                pol = (int(x < H)*A*Bz ^ int(x < H)*B*Az)*(int(z1 < H) ^ int(z2 < H))
                assert diag == int(x < H)*A*Az
                assert pol == int(x < H)*A*Bz ^ int(x < H)*B*Az
                audit.charge('point_entries', unit=64*(k+1)**2)
    return dict(point_pairs=checked, nonzero_values=nonzero,
                large_scale_leaves_enumerated=0,
                scope='Fixed points plus unique-scale certificates; not exhaustive tensor verification')


def declare(path):
    ledger = Counter()
    sources = {name: binding(ROOT/'code'/name, ledger) for name in SOURCES}
    for name, digest in FROZEN.items():
        assert sources[name]['sha256'] == digest
    for phase in ('small', 'large'):
        require_fresh(phase)
    preparation_path = RESULTS/'halfturn-root-lift-preparation.json'
    preparation_audit = Audit()
    preparation = load(preparation_path, preparation_audit)
    assert preparation['all_passed'] and preparation['producer_calls'] == 0
    assert preparation['arithmetic_reference_calls'] == 0
    assert preparation['source'] == sources['check_root_lift_packets.py']
    assert preparation['producer'] == sources['root_lift_packets.py']
    value = dict(schema='halfturn-root-lift-declaration-v1', sources=sources,
        specification=binding(ROOT/'notes/halfturn-lift-controls-plan.md', ledger),
        public=binding(PUBLIC, ledger), caps=CAPS, policy=POLICY,
        metadata_preparation=binding(preparation_path, ledger),
        producer_caps=subject.DEFAULT_CAPS, small_regular=3874, small_caps=9,
        large_calls=222, large_checker_root_calls=96,
        small_recipe='all h1..3, k=h+1..h+3 intervals;128 seed13920261128;8 equal-width',
        large_recipe='two saved N;one step+lower8,32,64;fixed masks/anchors/windows',
        algebra_counts=dict(paired_root=1096, complete_packet_root=3836),
        preparation=dict(ledger), preparation_input_work=dict(preparation_audit))
    write_json(path, value, ledger)
    return value


def require_fresh(phase):
    stem = RESULTS/f'halfturn-root-lift-{phase}'
    for suffix in ('.json', '-progress.json', '-progress.json.pending',
                   '-failure.json', '-artifacts'):
        if Path(str(stem)+suffix).exists():
            raise FileExistsError(str(stem)+suffix)


def prepare():
    """One bounded metadata-only smoke; no producer or arithmetic reference."""
    path = RESULTS/'halfturn-root-lift-preparation.json'
    directory = RESULTS/'halfturn-root-lift-preparation'
    if path.exists() or directory.exists():
        raise FileExistsError('preparation destination exists')
    directory.mkdir()
    ledger = Counter(); checks = []
    values = [dict(status='progress', seconds=0.125, complete=True,
                   pending=None, wide=(1 << 16383)+1),
              dict(status='failure', seconds=1.5, error='bounded smoke', work={'calls': 0})]
    original = sys.get_int_max_str_digits()
    for index, value in enumerate(values):
        out = directory/f'roundtrip-{index}.json'
        bound = write_json(out, value, ledger)
        with digit_guard():
            decoded = json.loads(out.read_bytes())
        ledger['read_bytes'] += out.stat().st_size
        ledger['bit_work'] += 64*out.stat().st_size+64*16384**2
        assert decoded == value and sys.get_int_max_str_digits() == original
        checks.append(dict(kind='roundtrip', binding=bound))
    for value in (float('nan'), float('inf'), float('-inf')):
        try:
            encode({'seconds': value}, ledger, 1024)
        except ValueError:
            checks.append(dict(kind='nonfinite_rejected'))
        else:
            raise AssertionError('accepted nonfinite metadata')
    for value, limit, name in (({'text': 'x'*128}, 16, 'bytes'),
                               ([None]*10001, 1048576, 'container'),
                               ({'wide': 1 << 16384}, 1048576, 'integer')):
        try:
            encode(value, ledger, limit)
        except Limit:
            checks.append(dict(kind=name+'_rejected'))
        else:
            raise AssertionError('metadata guard did not fire')
    result = dict(schema='halfturn-root-lift-preparation-v1', all_passed=True,
        producer_calls=0, arithmetic_reference_calls=0, checks=checks,
        source=binding(Path(__file__), ledger), producer=binding(ROOT/'code/root_lift_packets.py', ledger),
        metadata_work=dict(ledger), closing_record_excluded=True)
    close = Counter()
    write_json(path, result, close)
    print(json.dumps(dict(all_passed=True, closing_packaging=dict(close))))
    return result


def run(phase, declaration_path):
    audit, io = Audit(), Counter()
    stem = RESULTS/f'halfturn-root-lift-{phase}'
    require_fresh(phase)
    archive = None; outcome = None; case = None; phases = []
    algebra_progress = {}; cases = None; index = -1; entered = False
    summary = dict(schema='halfturn-root-lift-controls-v1', phase=phase,
                   calls=0, completed=0, resource_exits=0, producer_work=Counter(),
                   outcomes=[], all_passed=False)
    stage = 'declaration'; started = time.perf_counter()
    try:
        declaration = load(declaration_path, audit)
        assert declaration['caps'] == CAPS and declaration['policy'] == POLICY
        assert set(declaration['sources']) == set(SOURCES)
        for name, bound in declaration['sources'].items():
            assert binding(ROOT/'code'/name, io) == bound
            if name in FROZEN:
                assert bound['sha256'] == FROZEN[name]
        assert binding(PUBLIC, io) == declaration['public']
        assert binding(RESULTS/'halfturn-root-lift-preparation.json', io) == declaration['metadata_preparation']
        assert binding(ROOT/'notes/halfturn-lift-controls-plan.md', io) == declaration['specification']
        assert declaration['producer_caps'] == subject.DEFAULT_CAPS
        summary['declaration'] = binding(declaration_path, io)
        if phase == 'large':
            small_path = RESULTS/'halfturn-root-lift-small.json'
            small = load(small_path, audit, CAPS['max_verified_summary_bytes'])
            assert small['all_passed'] and small['phase'] == 'small'
            assert small['declaration'] == summary['declaration']
            assert small['calls'] == declaration['small_regular']+declaration['small_caps']
            assert small['completed'] == declaration['small_regular']
            assert small['resource_exits'] == declaration['small_caps']
            for chunk in small['archive']['chunks']:
                assert binding(ROOT/chunk['path'], io) == {key: chunk[key] for key in ('path', 'bytes', 'sha256')}
            summary['successful_small'] = binding(small_path, io)
        archive = Archive(Path(str(stem)+'-artifacts'), io)
        audit.reserve(192000000)
        if phase == 'small':
            stage = 'checker_only_algebra'
            summary['algebra'] = algebra_controls(audit, algebra_progress)
            archive.emit(dict(kind='algebra', result=summary['algebra']))
            cases = list(small_cases())+list(cap_cases())
            assert len(cases) == declaration['small_regular']+declaration['small_caps']
        else:
            stage = 'large_recipe_acquisition'
            public = load(PUBLIC, audit)
            cases = list(large_cases(public, audit))
            assert len(cases) == declaration['large_calls']
        retained = {}
        for index, case in enumerate(cases):
            outcome = None; stage = 'producer'; entered = False; phases = []
            if summary['calls'] >= CAPS['max_calls']:
                raise Limit('max_calls')
            summary['calls'] += 1
            entered = True
            t = time.perf_counter()
            outcome = subject.compile_root_packet(case['N'], case['top_bits'],
                case['lower_bits'], case['scale'], case['feature'],
                scale_window=case.get('scale_window'), caps=case.get('caps'))
            producer_seconds = time.perf_counter()-t
            for key, value in outcome['work'].items():
                if key not in ('payload_bits', 'peak_payload_bits'):
                    summary['producer_work'][key] += value
            if summary['producer_work']['bit_work'] > CAPS['max_producer_bit_work']:
                raise Limit('max_producer_bit_work')
            if summary['producer_work']['helper_calls'] > CAPS['max_helper_calls']:
                raise Limit('max_helper_calls')
            stage = 'independent_audit'
            verified = audit_packet(case, outcome, audit, large=phase == 'large')
            assert outcome['status'] == case.get('expected_status', 'complete')
            if 'expected_stage' in case:
                assert outcome['active_operation'] == case['expected_stage']
            if phase == 'large' and case.get('one_step'):
                top_phase_checks(case, outcome, audit, phases)
            points = large_point_checks(case, audit) if phase == 'large' else None
            if phase == 'large':
                retained[case['label']] = outcome['value_mod2']
                if case['label'].endswith('-high'):
                    full = case['paired_full_label']
                    assert retained[full+'-low'] ^ retained[full+'-high'] == retained[full]
            stage = 'archive'
            archive.emit(dict(kind='packet', index=index, case=case, result=outcome,
                              verified=verified, top_phases=phases, point_checks=points,
                              producer_seconds=producer_seconds))
            summary['completed'] += outcome['status'] == 'complete'
            summary['resource_exits'] += outcome['status'] == 'resource_limit'
            if phase == 'large' or outcome['status'] != 'complete':
                summary['outcomes'].append(dict(label=case['label'], status=outcome['status'],
                    value=outcome['value_mod2'], work=outcome['work'], producer_seconds=producer_seconds))
            if index % 64 == 63 or phase == 'large':
                summary['audit_work'] = dict(audit); summary['packaging_work'] = dict(io)
                write_json(Path(str(stem)+'-progress.json'), summary, io, replace=True)
                print(json.dumps(dict(phase=phase, calls=summary['calls'], label=case['label'])), flush=True)
        stage = 'finalization'
        if phase == 'large':
            assert audit['helper_calls'] == declaration['large_checker_root_calls']
        summary.update(all_passed=True, archive=archive.finish(), audit_work=dict(audit),
                       packaging_work=dict(io), seconds=time.perf_counter()-started)
        write_json(Path(str(stem)+'.json'), summary, io)
        return summary
    except Exception as error:
        summary['all_passed'] = False
        failure = dict(schema='halfturn-root-lift-failure-v1', stage=stage,
            error=repr(error)[:4096], case=case, current_result=outcome,
            pending_top_phase_prefix=phases, current_call_entered=entered,
            unattempted=[row['label'] for row in cases[index+int(entered):]] if cases is not None else None,
            summary=summary, audit_work=dict(audit), packaging_work=dict(io),
            seconds=time.perf_counter()-started, no_retry=True)
        if algebra_progress:
            failure['checker_algebra_prefix'] = dict(counts=dict(algebra_progress['counts']),
                comparison_sha256=algebra_progress['digest'].hexdigest(),
                current=algebra_progress['current'])
        if archive is not None:
            try:
                failure['archive_prefix'] = archive.finish()
            except Exception as archive_error:
                failure['archive_finalization_error'] = repr(archive_error)[:1024]
                failure['archive_partial_chunks'] = archive.chunks
                failure['archive_active_path'] = str(archive.path.relative_to(ROOT)) if hasattr(archive, 'path') else None
        failure['packaging_work'] = dict(io)
        failure_io = Counter()
        write_json(Path(str(stem)+'-failure.json'), failure, failure_io, failure=True)
        print(json.dumps(dict(failure_packaging=dict(failure_io))), flush=True)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('prepare', 'declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    args = parser.parse_args()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare(args.declaration)
    else:
        run(args.phase, args.declaration)


if __name__ == '__main__':
    main()
