#!/usr/bin/env python3
"""Independent compact-mask references and declared certificate controls.

Draft: importing this module performs no arithmetic trial or declaration.
Only bounded packaging helpers are reused from a frozen previous checker.
No producer field or weighted-floor operation computes expected answers.
"""

import argparse
from collections import Counter
from contextlib import contextmanager
import gc
import gzip
import hashlib
import json
from pathlib import Path
import sys
import time

import check_cell_union_alignment_v2 as packaging

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
DECLARATION = RESULTS/'compact-mask-evaluator-declaration.json'
PACKAGING_SHA = '12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458'
PRODUCER_SHA = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
SOURCES = ('compact_mask_evaluator.py','check_compact_mask_evaluator.py','check_cell_union_alignment_v2.py')
SPECIFICATIONS = ('compact-mask-evaluator-plan.md','compact-mask-evaluator-implementation.md',
                  'compact-mask-checker-plan.md','modular-mask-generating-functions.md',
                  'explicit-binary-field-polynomials.md')
AUDIT_CAPS = dict(max_field_degree=8192, max_integer_bits=65536,
    max_literal_length=256, max_literal_iterations=20000000,
    max_reference_operations=1000000000, max_audit_bit_work=10**18,
    max_payload_bits=4000000000, max_certificate_items=1000000,
    max_artifact_bytes=536870912, max_phase_artifact_bytes=4294967296,
    max_metadata_bytes=16777216, max_failure_bytes=4194304,
    max_json_integer_bits=65536, max_json_objects=20000000,
    max_json_depth=128, max_json_string_chars=16384,
    max_packaging_bit_work=10**18, max_small_wall_seconds=1800,
    max_phase_audit_bit_work=10**20)


class AuditLimit(Exception):
    pass


class Audit(Counter):
    def __init__(self, caps=None):
        super().__init__()
        self.caps = dict(AUDIT_CAPS if caps is None else caps)

    def charge(self, kind, count=1, bit_cost=1):
        assert count >= 0 and bit_cost >= 0
        self[kind] += count
        self['reference_operations'] += count
        self['selected_bit_work'] += count*max(1, bit_cost)
        if self['reference_operations'] > self.caps['max_reference_operations']:
            raise AuditLimit('max_reference_operations')
        if self['selected_bit_work'] > self.caps['max_audit_bit_work']:
            raise AuditLimit('max_audit_bit_work')
        if self['literal_iterations'] > self.caps['max_literal_iterations']:
            raise AuditLimit('max_literal_iterations')

    def integer(self, value):
        assert type(value) is int
        bits = max(1, value.bit_length())
        if bits > self.caps['max_integer_bits']:
            raise AuditLimit('max_integer_bits')
        self.charge('integer_validation', bit_cost=bits)
        return bits

    def reserve(self, bits):
        assert bits >= 0
        if self['live_bits']+bits > self.caps['max_payload_bits']:
            self['rejected_reservation_bits'] = bits
            raise AuditLimit('max_payload_bits')
        self['live_bits'] += bits
        self['peak_bits'] = max(self['peak_bits'], self['live_bits'])
        self['reserved_bits_total'] += bits

    @contextmanager
    def temporary(self, bits):
        self.reserve(bits)
        try:
            yield
        finally:
            self['live_bits'] -= bits
            assert self['live_bits'] >= 0


def parity(x):
    return x & 1


def ceildiv(a, b):
    assert b > 0
    return -((-a)//b)


def q_polynomials(required, audit):
    """Independent homogeneous Horner Q construction; no field operations."""
    assert type(required) is int and required >= 0
    degree = 2
    while degree < required:
        degree *= 2
    if degree > audit.caps['max_field_degree']:
        raise AuditLimit('max_field_degree')
    audit.reserve(4*degree+256*(degree.bit_length()+1))
    chain, f, n = [7], 7, 2
    while n < degree:
        with audit.temporary(16*n+1024):
            h = 1
            for i in range(n-1, -1, -1):
                audit.charge('q_horner_steps', bit_cost=12*n+128)
                h ^= h << 2
                if (f >> i) & 1:
                    h ^= 1 << (n-i)
            assert h.bit_length() == 2*n+1 and h & 1
            f, n = h, 2*n
            chain.append(f)
    return degree, chain


def poly_divrem(a, b, audit):
    assert a >= 0 and b > 0
    width = max(audit.integer(a), audit.integer(b))
    with audit.temporary(6*width+256):
        quotient, remainder = 0, a
        shift = remainder.bit_length()-b.bit_length()
        while shift >= 0:
            audit.charge('polynomial_division_steps', bit_cost=4*width+64)
            quotient ^= 1 << shift
            remainder ^= b << shift
            shift = remainder.bit_length()-b.bit_length()
    return quotient, remainder


def poly_product(a, b, audit):
    """Bit-polynomial Karatsuba with an explicit small leaf routine."""
    width = max(audit.integer(a), audit.integer(b))
    if a.bit_length()+b.bit_length() > audit.caps['max_integer_bits']:
        raise AuditLimit('max_integer_bits_polynomial_product')
    with audit.temporary(16*(width+64)*(width.bit_length()+1)):
        def multiply(x, y):
            size = max(x.bit_length(), y.bit_length(), 1)
            audit.charge('karatsuba_nodes', bit_cost=16*size+64)
            if not x or not y:
                return 0
            if size <= 32:
                result = 0
                while y:
                    audit.charge('karatsuba_leaf_bits', bit_cost=4*size+64)
                    if y & 1:
                        result ^= x
                    x <<= 1
                    y >>= 1
                return result
            half = (size+1)//2
            mask = (1 << half)-1
            x0, x1 = x & mask, x >> half
            y0, y1 = y & mask, y >> half
            low = multiply(x0, y0)
            high = multiply(x1, y1)
            mixed = multiply(x0 ^ x1, y0 ^ y1) ^ low ^ high
            return low ^ (mixed << half) ^ (high << (2*half))
        return multiply(a, b)


class ReferenceField:
    def __init__(self, degree, modulus, audit, *, coefficient_lists=False):
        assert degree >= 2 and modulus.bit_length() == degree+1
        self.degree, self.modulus, self.audit = degree, modulus, audit
        self.coefficient_lists = coefficient_lists
        audit.reserve(4*degree+512)

    def validate(self, a):
        self.audit.integer(a)
        assert 0 <= a < (1 << self.degree)

    def add(self, a, b):
        self.audit.charge('field_additions', bit_cost=self.degree)
        return a ^ b

    def mul(self, a, b):
        self.validate(a); self.validate(b)
        self.audit.charge('field_multiplications', bit_cost=2*self.degree)
        if not a or not b:
            return 0
        if a == 1:
            return b
        if b == 1:
            return a
        if self.coefficient_lists:
            d = self.degree
            with self.audit.temporary(512*d+1024):
                left = [(a >> i) & 1 for i in range(d)]
                right = [(b >> i) & 1 for i in range(d)]
                coeff = [0]*(2*d-1)
                for i in range(d):
                    for j in range(d):
                        self.audit.charge('coefficient_products')
                        coeff[i+j] ^= left[i] & right[j]
                divisor = [(self.modulus >> i) & 1 for i in range(d+1)]
                for power in range(2*d-2, d-1, -1):
                    if coeff[power]:
                        for i in range(d+1):
                            self.audit.charge('coefficient_reduction')
                            coeff[power-d+i] ^= divisor[i]
                return sum(coeff[i] << i for i in range(d))
        return poly_divrem(poly_product(a, b, self.audit), self.modulus, self.audit)[1]

    def square(self, a):
        self.validate(a)
        if self.coefficient_lists:
            return self.mul(a, a)
        with self.audit.temporary(8*self.degree+256):
            value, remaining = 0, a
            while remaining:
                position = (remaining & -remaining).bit_length()-1
                self.audit.charge('polynomial_square_bits', bit_cost=4*self.degree+64)
                value ^= 1 << (2*position)
                remaining &= remaining-1
            return poly_divrem(value, self.modulus, self.audit)[1]

    def power(self, a, exponent):
        self.validate(a); self.audit.integer(exponent)
        assert exponent >= 0
        if exponent == 0:
            return 1
        if a in (0, 1):
            self.audit.charge('unit_power_shortcut', bit_cost=exponent.bit_length()+64)
            return a
        result = 1
        while exponent:
            self.audit.charge('power_bits', bit_cost=exponent.bit_length()+64)
            if exponent & 1:
                result = self.mul(result, a)
            exponent >>= 1
            if exponent:
                a = self.square(a)
        return result

    def inverse(self, a):
        self.validate(a)
        assert a != 0
        if a == 1:
            self.audit.charge('unit_inverse_shortcut',bit_cost=self.degree+64)
            return 1
        # Polynomial extended Euclid, independent of producer exponentiation.
        r0, r1, t0, t1 = self.modulus, a, 0, 1
        with self.audit.temporary(32*self.degree+2048):
            while r1:
                q, rem = poly_divrem(r0, r1, self.audit)
                r0, r1, t0, t1 = r1, rem, t1, t0 ^ poly_product(q, t1, self.audit)
            assert r0 == 1
            answer = poly_divrem(t0, self.modulus, self.audit)[1]
            assert self.mul(a, answer) == 1
            return answer

    def geometric(self, point, length):
        """Return (point**length, sum_{i<length}point**i) by block joins."""
        self.validate(point); self.audit.integer(length)
        assert length >= 0
        acc_power, acc_sum, block_power, block_sum = 1, 0, point, 1
        while length:
            self.audit.charge('geometric_bits', bit_cost=length.bit_length()+64)
            if length & 1:
                acc_sum = self.add(acc_sum, self.mul(acc_power, block_sum))
                acc_power = self.mul(acc_power, block_power)
            length >>= 1
            if length:
                block_sum = self.add(block_sum, self.mul(block_power, block_sum))
                block_power = self.square(block_power)
        return acc_power, acc_sum

    def progression(self, point, first, step, count):
        assert first >= 0 and step >= 1 and count >= 0
        if count == 0:
            return 0
        return self.mul(self.power(point, first), self.geometric(self.power(point, step), count)[1])


def verify_small_field(degree, modulus, audit):
    """Rabin's criterion for a power-of-two degree, bounded to degree32."""
    if degree > 32:
        return
    field = ReferenceField(degree, modulus, audit)
    x = 2
    midway = None
    for i in range(1, degree+1):
        x = field.square(x)
        if i == degree//2:
            midway = x ^ 2
    assert x == 2
    a, b = modulus, midway
    while b:
        a, b = b, poly_divrem(a, b, audit)[1]
    assert a == 1
    list_field = ReferenceField(degree, modulus, audit, coefficient_lists=True)
    samples = range(1 << degree) if degree <= 4 else (0, 1, 2, 3, 1 << (degree-1), (1 << degree)-1)
    for left in samples:
        for right in samples:
            assert field.mul(left, right) == list_field.mul(left, right)
    audit.charge('small_fields_certified')


def literal_value(request, field):
    audit = field.audit
    if request['kind'] == 'G':
        n, m, a, b, X, Y = (request[x] for x in ('n', 'm', 'a', 'b', 'X', 'Y'))
        assert n <= audit.caps['max_literal_length']
        answer, xpower = 0, 1
        for i in range(n):
            audit.charge('literal_iterations', bit_cost=16*(max(n, m, a, b, 1).bit_length())**2)
            answer = field.add(answer, field.mul(xpower, field.power(Y, (a*i+b)//m)))
            xpower = field.mul(xpower, X)
        return answer
    L0, U0, m, a, b, L1, U1, point = (request[x] for x in
        ('L0', 'U0', 'modulus', 'slope', 'offset', 'L1', 'U1', 'point'))
    assert U0-L0 <= audit.caps['max_literal_length']
    answer = 0
    for x in range(L0, U0):
        audit.charge('literal_iterations', bit_cost=16*max(1, U0.bit_length(), m.bit_length(), a.bit_length(), b.bit_length())**2)
        if L1 <= (a*x+b) % m < U1:
            answer = field.add(answer, field.power(point, x))
    return answer


def cyclic_interval(start, length, modulus):
    assert 0 <= length <= modulus
    if not length:
        return []
    if length == modulus:
        return [(0, modulus)]
    start %= modulus
    end = start+length
    return [(start, min(end, modulus))]+([(0, end-modulus)] if end > modulus else [])


def analytic_value(request, recipe, field):
    audit = field.audit
    if recipe == 'paired_even':
        assert request['kind'] == 'G' and request['m'] == 2 and request['a'] == 1
        assert request['b'] == 0 and request['X'] == 1 and request['n'] % 2 == 0
        return 0
    if recipe == 'paired_odd':
        assert request['kind'] == 'G' and request['m'] == 2 and request['a'] == 1
        assert request['b'] == 0 and request['X'] == 1 and request['n'] % 2 == 1
        return field.power(request['Y'], request['n']//2)
    if recipe == 'all_weights_one':
        assert request['kind'] == 'G' and request['X'] == request['Y'] == 1
        return request['n'] & 1
    assert request['kind'] == 'mask'
    m, a, b, point = (request[x] for x in ('modulus', 'slope', 'offset', 'point'))
    left, right, lower, upper = (request[x] for x in ('L0', 'U0', 'L1', 'U1'))
    assert 0 <= left <= right <= m and m >= 4 and m & (m-1) == 0
    audit.charge('analytic_mask_integer_work', bit_cost=128*m.bit_length()**2)
    if point == 0:
        return int(left == 0 < right and lower <= b % m < upper)
    answer = 0
    if recipe == 'three_bands':
        assert a == 3 and b == 1
        for q in range(3):
            lo = max(left, ceildiv(q*m+lower-1, 3))
            hi = min(right, ceildiv(q*m+upper-1, 3))
            if lo < hi:
                answer = field.add(answer, field.progression(point, lo, 1, hi-lo))
        return answer
    assert recipe == 'halfturn_progressions' and a in (m//2+1, -(m//2+1))
    sign = 1 if a > 0 else -1
    for p in (0, 1):
        shift = (b+(m//2)*p) % m
        start = lower-shift if sign == 1 else shift-upper+1
        for lo, hi in cyclic_interval(start, upper-lower, m):
            lo, hi = max(lo, left), min(hi, right)
            first = lo+((p-lo) % 2)
            if first < hi:
                count = (hi-first+1)//2
                answer = field.add(answer, field.progression(point, first, 2, count))
    return answer


def integer_floor_reference(n, modulus, a, b, audit):
    """Independent an+b Euclidean recurrence, not producer n-1 suffixes."""
    answer = 0
    while True:
        width = max(1, *(x.bit_length() for x in (n, modulus, a, b, answer)))
        audit.charge('integer_floor_reference_steps', bit_cost=64*width*width)
        qa, a = divmod(a, modulus)
        qb, b = divmod(b, modulus)
        answer += qa*n*(n-1)//2+qb*n
        top = a*n+b
        if top < modulus:
            return answer
        n, b = divmod(top, modulus)
        modulus, a = a, modulus


class ReferenceJets:
    def __init__(self, field, order):
        self.field, self.order = field, order

    def constant(self, value):
        self.field.audit.charge('jet_initialization', self.order+1, self.field.degree+64)
        return [value]+[0]*self.order

    def add(self, a, b):
        assert len(a) == len(b) == self.order+1
        return [self.field.add(x, y) for x, y in zip(a, b)]

    def mul(self, a, b):
        # Sum coefficient diagonals, rather than producer left-row traversal.
        out = self.constant(0)
        for degree in range(self.order+1):
            for i in range(degree+1):
                self.field.audit.charge('jet_coefficient_visits')
                if a[i] and b[degree-i]:
                    out[degree] = self.field.add(out[degree], self.field.mul(a[i], b[degree-i]))
        return out

    def power(self, base, exponent):
        result = self.constant(1)
        while exponent:
            self.field.audit.charge('jet_power_bits', bit_cost=exponent.bit_length()+64)
            if exponent & 1:
                result = self.mul(result, base)
            exponent >>= 1
            if exponent:
                base = self.mul(base, base)
        return result


def chain_check(chain, parameters, audit):
    n, m, a, b = (parameters[key] for key in ('n','m','a','b'))
    stopped = n == 0
    for frame in chain['frames']:
        assert not stopped and n > 0 and m > 0 and a >= 0 and b >= 0
        audit.charge('chain_frames_verified', bit_cost=64*max(1,n.bit_length(),m.bit_length(),a.bit_length(),b.bit_length())**2)
        q, a0 = divmod(a, m); r, b0 = divmod(b, m)
        H = (a0*(n-1)+b0)//m
        kind = 'geometric' if a0 == 0 or H == 0 else 'reciprocal'
        assert frame == dict(n=n,m=m,a=a,b=b,q=q,r=r,a0=a0,b0=b0,H=H,kind=kind)
        if kind == 'geometric':
            stopped = True
        else:
            n,m,a,b = H,a0,m,m-b0+a0-1
    assert chain['state'] in ('complete', 'acquiring')
    if chain['state'] == 'complete':
        assert stopped


def pair_reference(frames, X, Y, field, *, jets):
    """Independent arithmetic replay of the supplied rational-pair proof."""
    L = len(frames)
    with field.audit.temporary((16*L+128)*(L+1)*(field.degree+128)):
        ring = ReferenceJets(field, L) if jets else None
        if jets:
            one = ring.constant(1)
            x, y = ring.constant(X), ring.constant(Y)
            x[1] = X; y[1] = field.mul(Y, 2)
            add, mul, power = ring.add, ring.mul, ring.power
        else:
            one, x, y = 1, X, Y
            add, mul, power = field.add, field.mul, field.power
        weights = []
        for index, frame in enumerate(frames):
            normal, prefactor = mul(x, power(y, frame['q'])), power(y, frame['r'])
            weights.append((normal, y, prefactor))
            if not jets and frame['kind'] == 'reciprocal' and normal == 1:
                return dict(status='singular', frame=index, weight_frames=index+1)
            x,y = y,normal
        numerator, denominator = (ring.constant(0), one) if jets else (0,1)
        for frame, (x,y,prefactor) in reversed(list(zip(frames,weights))):
            if frame['kind'] == 'geometric':
                if not jets and x == 1:
                    numerator, denominator = frame['n'] & 1, 1
                else:
                    numerator, denominator = add(one, power(x,frame['n'])), add(one,x)
            else:
                leading = add(one,mul(power(x,frame['n']),power(y,frame['H'])))
                numerator = add(mul(leading,denominator),mul(add(y,one),numerator))
                denominator = mul(add(one,x),denominator)
            numerator = mul(prefactor,numerator)
        return dict(status='complete', numerator=numerator, denominator=denominator, weight_frames=L)


def replay_evaluations(cert, field):
    audit, evaluations, chains = field.audit, cert['evaluations'], cert['chains']
    if len(evaluations)+len(chains) > audit.caps['max_certificate_items']:
        raise AuditLimit('max_certificate_items')
    largest=field.degree
    for record in evaluations:
        for value in record['parameters'].values():
            largest=max(largest,audit.integer(value))
    for chain in chains:
        for frame in chain['frames']:
            for value in frame.values():
                if type(value) is int:largest=max(largest,audit.integer(value))
    audit.reserve((len(evaluations)+sum(len(c['frames']) for c in chains)+1)*(32*largest+4096))
    for number, chain in enumerate(chains):
        assert chain['id'] == number and 0 <= chain['evaluation'] < len(evaluations)
        record = evaluations[chain['evaluation']]
        assert record['chain_id'] == number
        chain_check(chain, record['parameters'], audit)
    values = {}
    for index in range(len(evaluations)-1, -1, -1):
        record = evaluations[index]
        assert record['id'] == index and record['kind'] in ('G','W')
        params = record['parameters']
        if record['kind'] == 'G':
            if 'chain_id' not in record:
                assert record['state'] != 'complete'
                continue
            chain = chains[record['chain_id']]
            if chain['state'] != 'complete':
                assert record['state'] != 'complete'
                continue
            frames, X, Y = chain['frames'], params['X'], params['Y']
            assert record['denominator_factors'] == len(frames)
            if not frames:
                assert record.get('path') == 'empty' or record['state'] != 'complete'
                expected = 0
            elif 'scalar' in record:
                scalar = pair_reference(frames,X,Y,field,jets=False)
                assert scalar == record['scalar']
                if scalar['status'] == 'complete':
                    assert scalar['denominator'] != 0
                    expected = field.mul(scalar['numerator'],field.inverse(scalar['denominator']))
                    if record['state'] == 'complete':
                        assert record['path'] == 'scalar'
                elif 'jet' in record:
                    jet = record['jet']
                    assert jet['order'] == len(frames)
                    pair = pair_reference(frames,X,Y,field,jets=True)
                    assert jet['numerator'] == pair['numerator'] and jet['denominator'] == pair['denominator']
                    h = next((i for i,x in enumerate(jet['denominator']) if x), None)
                    assert h is not None and jet['denominator_order'] == h
                    assert all(x == 0 for x in jet['numerator'][:h])
                    expected = field.mul(jet['numerator'][h],field.inverse(jet['denominator'][h]))
                    if record['state'] == 'complete':
                        assert record['path'] == 'jets'
                else:
                    assert record['state'] != 'complete'
                    continue
            else:
                assert record['state'] != 'complete'
                continue
        else:
            n,m,a,b,point = (params[key] for key in ('n','m','a','b','point'))
            if 'normalization' in record:
                q,a0=divmod(a,m);r,b0=divmod(b,m);H=(a0*(n-1)+b0)//m
                assert record['normalization'] == dict(q=q,r=r,a0=a0,b0=b0,H=H)
                if 'child_evaluation' in record:
                    child=record['child_evaluation']
                    assert H>0 and child==index+1 and child<=len(evaluations)
                    if child<len(evaluations):
                        assert evaluations[child]['kind']=='G'
                        assert evaluations[child]['parameters']==dict(n=H,m=a0,a=m,b=m-b0+a0-1,X=1,Y=point)
            if record['state'] != 'complete':
                continue
            if n == 0:
                assert record['path'] == 'empty'
                expected = 0
            elif point == 0:
                assert record['path'] == 'point_zero'
                expected = (b//m)&1
            elif point == 1:
                assert record['path'] == 'point_one_integer_sum'
                fullsum = integer_floor_reference(n,m,a,b,audit)
                assert record['integer_sum'] == fullsum
                expected = fullsum & 1
            else:
                power,total = field.geometric(point,n)
                weighted = field.mul(point,field.geometric(field.square(point),n//2)[1])
                expected = (weighted if q&1 else 0) ^ (total if r&1 else 0)
                if H:
                    child = record['child_evaluation']
                    assert child == index+1 and child in values
                    assert evaluations[child]['kind'] == 'G'
                    assert evaluations[child]['parameters'] == dict(n=H,m=a0,a=m,b=m-b0+a0-1,X=1,Y=point)
                    numerator = values[child] ^ (power if H&1 else 0)
                    expected ^= field.mul(numerator,field.inverse(1 ^ point))
                    assert record['path'] == 'reciprocal_G'
                else:
                    assert record['path'] == 'zero_normalized_height'
        if record['state'] == 'complete':
            assert record['value'] == expected
            values[index] = expected
            audit.charge('completed_evaluations_verified')
        else:
            assert 'value' not in record
    return values


def replay_requests(case, result, field, evaluation_values):
    cert, audit = result['certificate'], field.audit
    completed, values = 0, []
    expected_eval = 0
    for number, record in enumerate(cert['requests']):
        request = case['requests'][number]
        assert record['input'] == request
        if record['state'] == 'validated':
            assert all(later['state'] == 'validated' for later in cert['requests'][number:])
            break
        assert record['state'] in ('evaluating','complete')
        expected = None
        if request['kind'] == 'G':
            assert record['evaluation_start'] == expected_eval
            if expected_eval < len(cert['evaluations']):
                actual = cert['evaluations'][expected_eval]
                assert actual['kind'] == 'G' and actual['parameters'] == {k:v for k,v in request.items() if k != 'kind'}
                expected = evaluation_values.get(expected_eval)
                expected_eval += 1
            if 'evaluation_end' in record:
                assert record['evaluation_end'] == expected_eval
        else:
            L0,U0,m,a,b,L1,U1,point=(request[x] for x in ('L0','U0','modulus','slope','offset','L1','U1','point'))
            if L0 == U0 or L1 == U1:
                assert record['path'] == 'empty_mask'
                expected = 0
            elif 'normalization' in record:
                a,b,n=a%m,b%m,U0-L0
                assert record['normalization'] == dict(slope=a,offset=b,length=n)
                if point == 0:
                    assert record.get('path') == 'point_zero_membership' or record['state'] != 'complete'
                    expected = int(L0 == 0 and L1 <= b < U1)
                elif 'evaluation_start' in record:
                    shifted=(a*L0+b)%m
                    assert record['shifted_intercept'] == shifted and record['evaluation_start'] == expected_eval
                    parts=[]
                    for intercept in (shifted+m-L1, shifted+m-U1):
                        if expected_eval == len(cert['evaluations']):
                            break
                        current=cert['evaluations'][expected_eval]
                        assert current['kind'] == 'W' and current['parameters'] == dict(n=n,m=m,a=a,b=intercept,point=point)
                        parts.append(evaluation_values.get(expected_eval))
                        expected_eval += 1
                        if 'child_evaluation' in current:
                            assert current['child_evaluation'] == expected_eval
                            if expected_eval < len(cert['evaluations']):
                                expected_eval += 1
                        if current['state'] != 'complete':
                            break
                    if len(parts)==2 and all(part is not None for part in parts):
                        expected=field.mul(field.power(point,L0),parts[0]^parts[1])
                    if 'evaluation_end' in record:
                        assert record['evaluation_end'] == expected_eval
            else:
                assert record['state'] != 'complete'
        if record['state'] != 'complete':
            assert 'value' not in record
            assert all(later['state']=='validated' for later in cert['requests'][number+1:])
            break
        assert expected is not None and record['value']==expected
        reference=(literal_value(request,field) if case['oracle']=='literal' else
                   analytic_value(request,case['recipes'][number],field))
        assert expected==reference
        values.append(expected); completed+=1
        audit.charge('request_values_verified')
    assert expected_eval==len(cert['evaluations'])
    assert completed==result['work']['completed_requests']
    if result['status']=='complete':
        assert values==result['values'] and len(values)==len(case['requests'])
    return completed


def replay(case, result, audit):
    assert result['schema']=='compact-mask-evaluator-v1' and result['caps']==case['caps']
    assert result['status'] in ('complete','resource_limit')
    cert,work,descriptor=result['certificate'],result['work'],result['field']
    assert descriptor['required_degree']==case['required_degree']
    assert work['domain_points_enumerated']==0
    assert work['bit_work']==sum(value for key,value in work.items() if key.endswith('_bit_work'))
    assert work['certificate_bits']<=work['payload_bits']<=work['peak_payload_bits']<=case['caps']['max_payload_bits']
    assert work['certificate_bits']<=case['caps']['max_certificate_bits']
    assert work['validated_requests']==len(cert['requests'])<=len(case['requests'])
    assert work['completed_field_levels']==len(descriptor['polynomials'])
    assert work['chains']==len(cert['chains']) and work['frames']==sum(len(c['frames']) for c in cert['chains'])
    assert work['completed_chains']==sum(c['state']=='complete' for c in cert['chains'])
    assert work['evaluations']==len(cert['evaluations'])
    assert work['completed_evaluations']==sum(e['state']=='complete' for e in cert['evaluations'])
    assert work['live_coefficients']==sum(2*(e['jet']['order']+1) for e in cert['evaluations'] if 'jet' in e)
    assert work['live_coefficients']<=work['peak_live_coefficients']<=case['caps']['max_live_coefficients']
    for entered,done,cap in (('field_operations_entered','field_operations_completed','max_field_operations'),
                             ('series_products_entered','series_products_completed','max_series_products')):
        assert 0<=work[done]<=work[entered]<=case['caps'][cap]
    assert work['frames']<=case['caps']['max_frames']
    for index,record in enumerate(cert['requests']):
        assert record['input']==case['requests'][index]
    if result['status']=='resource_limit':
        assert 'values' not in result
        rejection=result['rejected_reservation']
        assert rejection['cap']==result['reason'] and rejection['limit']==case['caps'][result['reason']]
        assert rejection['requested']>rejection['limit']
    else:
        assert result['stage']=='complete' and result['active_request'] is None and result['active_operation'] is None
        assert result['rejected_reservation'] is None
    if not descriptor['polynomials']:
        assert descriptor['modulus'] is None and not cert['evaluations'] and not cert['chains']
        assert work['completed_requests']==0
        assert result['status']=='resource_limit'
        return dict(status='resource_prefix',completed_requests=0)
    prefix_degree=descriptor['polynomials'][-1]['degree']
    _,polys=q_polynomials(prefix_degree,audit)
    assert descriptor['polynomials']==[dict(degree=2 << i,polynomial=p) for i,p in enumerate(polys)]
    if descriptor['modulus'] is None:
        assert not cert['evaluations'] and not cert['chains'] and result['status']=='resource_limit'
        assert work['completed_requests']==0
        return dict(status='resource_prefix',completed_requests=0,field_levels=len(polys))
    degree=descriptor['degree']
    assert degree==1 << (max(2,case['required_degree'])-1).bit_length()
    assert prefix_degree==degree and descriptor['modulus']==polys[-1]
    verify_small_field(degree,polys[-1],audit)
    field=ReferenceField(degree,polys[-1],audit,coefficient_lists=degree<=32)
    evaluation_values=replay_evaluations(cert,field)
    completed=replay_requests(case,result,field,evaluation_values)
    singular=sum(e.get('scalar',{}).get('status')=='singular' for e in cert['evaluations'])
    assert work['scalar_singular_exits']==singular and work['jet_attempts']==singular
    return dict(status=result['status'],field_degree=degree,completed_requests=completed,
        scalar_singular_exits=singular,jet_records=sum('jet' in e for e in cert['evaluations']),
        zero_jet_answers=sum(e.get('path')=='jets' and e.get('state')=='complete' and e['value']==0 for e in cert['evaluations']))


def G(n, m, a, b, X, Y):
    return dict(kind='G', n=n, m=m, a=a, b=b, X=X, Y=Y)


def mask(L0, U0, modulus, slope, offset, L1, U1, point):
    return dict(kind='mask', L0=L0, U0=U0, modulus=modulus, slope=slope,
                offset=offset, L1=L1, U1=U1, point=point)


def fixed_small_batches():
    """Fixed finite recipe; creating descriptors does not call the producer."""
    requests = []
    for n in range(7):
        for m in range(1, 5):
            for a in range(6):
                for b in range(5):
                    for X in range(1, 4):
                        for Y in range(1, 4):
                            requests.append(G(n, m, a, b, X, Y))
    for m in (1, 2, 3, 4, 5, 8):
        for source in ((0, 0), (0, m), (1, m+2), (m+1, 2*m+3)):
            for target in ((0, 0), (0, m), (0, (m+1)//2), (m//2, m)):
                for a in (-m-1, 0, 1, 2, m+1):
                    for b in (-1, 0, m+1):
                        for point in range(4):
                            requests.append(mask(*source, m, a, b, *target, point))
    groups = [(2, requests)]
    requests = []
    for params in ((0,1,0,0), (1,1,0,7), (6,2,1,0), (7,2,1,0),
                   (13,5,3,2), (17,8,5,7), (23,13,8,12), (34,21,13,20)):
        for X in range(1, 16):
            for Y in range(1, 16):
                requests.append(G(*params, X, Y))
    descriptors = [(0, 2*m+1, m, m-1, -m-1, m//3, m-1) for m in (3,5,8,13)]
    descriptors += [(1, 1, m, m-1, -m-1, m//3, m-1) for m in (3,5,8,13)]
    for descriptor in descriptors:
        for point in range(16):
            requests.append(mask(*descriptor, point))
    groups.append((4, requests))
    groups.append((8, [G(*params, X, Y) for params in
        ((55,34,21,33), (89,55,34,54), (144,89,55,88)) for X,Y in ((1,1),(1,2),(2,1),(2,3))]))
    batches = []
    for degree, group in groups:
        for start in range(0, len(group), 128):
            batches.append(dict(label=f'small-D{degree}-from{start}', required_degree=degree,
                requests=group[start:start+128], oracle='literal'))
    for required in (0,1,2,3,5,9,17):
        batches.append(dict(label=f'empty-required{required}', required_degree=required, requests=[], oracle='literal'))
    assert len(batches) == 129 and sum(len(case['requests']) for case in batches) == 15260
    return batches


def fixed_large_batches():
    batches = []
    for k in (2048,4096):
        M, H, s = 1 << k, 1 << (k-1), 1 << (k-2)
        requests = [
            mask(0,M,M,H+1,0,0,M//4,2),
            mask(M//8,7*M//8,M,H+1,0,M//4,3*M//4,3),
            mask(M//16,15*M//16,M,-(H+1),H+3,M//4,3*M//4+1,2),
            mask(0,M,M,3,1,0,M//4+1,2),
            mask(1,M-1,M,3,1,M//8,3*M//8,3),
            mask(1,M-1,M,H+1,1,M//4,3*M//4,0),
            mask(1,M-1,M,H+1,1,M//4,3*M//4,1),
            G(2*s,2,1,0,1,2), G(2*s+1,2,1,0,1,2),
            G(M-2,5,3,1,1,1), G(M-1,5,3,1,1,1), G(M-1,7,4,2,1,1)]
        recipes = ['halfturn_progressions']*3+['three_bands']*2+['halfturn_progressions']*2+[
            'paired_even', 'paired_odd', 'all_weights_one', 'all_weights_one', 'all_weights_one']
        batches.append(dict(label=f'large-k{k}', modular_precision=k,
            required_degree=k+128, requests=requests, oracle='analytic', recipes=recipes))
    return batches


def write_metadata(path, value, *, replace=False, byte_cap=None, ledger=None):
    """Bounded finite-float-aware metadata; source binding includes helper."""
    path = Path(path)
    ledger = Counter() if ledger is None else ledger
    limit = AUDIT_CAPS['max_metadata_bytes'] if byte_cap is None else byte_cap
    encoder, size = packaging.measure_json(value, AUDIT_CAPS, ledger,
        limit-1)
    pending = path.with_suffix(path.suffix+'.pending') if replace else path
    with pending.open('xb') as stream:
        for part in encoder.iterencode(value):
            block = part.encode('ascii')
            ledger['metadata_emission_attempt_bytes'] += len(block)
            stream.write(block)
            ledger['metadata_emitted_bytes'] += len(block)
        ledger['metadata_emission_attempt_bytes'] += 1
        stream.write(b'\n')
        ledger['metadata_emitted_bytes'] += 1
    if replace:
        pending.replace(path)
    return dict(ledger, encoded_bytes=size+1)


def binding(path):
    return packaging.binding(path)


def verify_binding(item):
    assert binding(ROOT/item['path'])==item


def cap_batches(default):
    base=dict(required_degree=3,requests=[G(0,3,1,0,1,1),G(34,21,13,20,2,3),
        G(7,2,1,0,1,2),mask(0,9,8,-3,-1,1,7,2)],oracle='literal')
    cases=[]
    for cap in default:
        cases.append(dict(base,label='cap-zero-'+cap,caps=dict(default,**{cap:0})))
    cases.append(dict(label='cap-rounded-field',required_degree=3,requests=[],oracle='literal',
        caps=dict(default,max_field_dimension=3),expected_stage='validation'))
    cases.append(dict(label='cap-field-prefix',required_degree=9,requests=[],oracle='literal',
        caps=dict(default,max_certificate_bits=32768+2+512),expected_stage='field_construction'))
    cases.append(dict(base,label='cap-chain-prefix',caps=dict(default,max_frames=1)))
    cases.append(dict(label='cap-scalar-arithmetic',required_degree=3,requests=[G(34,21,13,20,2,3)],
        oracle='literal',caps=dict(default,max_field_operations=1),expected_evaluation_state='scalar_weights'))
    for name,override,state in (
        ('cap-jet-order',dict(max_jet_order=1),'jet_preflight'),
        ('cap-jet-arena',dict(max_live_coefficients=1),'jet_preflight'),
        ('cap-jet-arithmetic',dict(max_series_products=1),'jet_weights')):
        cases.append(dict(label=name,required_degree=3,requests=[G(7,2,1,0,1,2)],oracle='literal',
            caps=dict(default,**override),expected_evaluation_state=state))
    # Exact source accounting on an empty degree-two batch, derived before
    # execution: stop only at its final 1024-bit-work output charge.
    before_output=32768+(2+128)+256+64*(2+default['max_intermediate_bits']+256)+(2+512)+1024
    cases.append(dict(label='cap-output-materialization',required_degree=2,requests=[],oracle='literal',
        caps=dict(default,max_bit_work=before_output),expected_stage='output_materialization',
        budget_derivation='32768+(2+128)+256+64*(2+max_intermediate_bits+256)+(2+512)+1024'))
    assert len(cases)==20
    return cases


def declaration_design():
    assert binding(ROOT/'code/compact_mask_evaluator.py')['sha256']==PRODUCER_SHA
    assert binding(ROOT/'code/check_cell_union_alignment_v2.py')['sha256']==PACKAGING_SHA
    from compact_mask_evaluator import DEFAULT_CAPS
    small=[dict(case,caps=dict(DEFAULT_CAPS)) for case in fixed_small_batches()]
    large=[dict(case,caps=dict(DEFAULT_CAPS)) for case in fixed_large_batches()]
    return dict(schema='compact-mask-evaluator-declaration-v1',
        sources={name:binding(ROOT/'code'/name) for name in SOURCES},
        specifications={name:binding(ROOT/'notes'/name) for name in SPECIFICATIONS},
        audit_caps=AUDIT_CAPS,small_batches=small,cap_batches=cap_batches(DEFAULT_CAPS),large_batches=large,
        expected_small_regular_batches=129,expected_small_regular_values=15260,
        paths=dict(small='code/results/compact-mask-evaluator-small.json',large='code/results/compact-mask-evaluator-large.json'),
        policy=dict(retries=0,cap_rescue=False,small_before_large=True,
            large_domains_enumerated=False,field_points='Fixed polynomial-basis points; no randomized identity experiment.',
            failure='Producer caps retain prefixes and proceed; checker/archive failures stop the remaining fixed list.',
            singular='Completed small suite must include mixed and simultaneous denominator-zero fallback and a zero jet answer.',
            scope='Exact weighted-polynomial/compact-mask evaluations, not inverse-kernel counts or factorization.'))


def case_summary(case,result,verified,audit,archive,io,elapsed):
    return dict(label=case['label'],status=result['status'],reason=result['reason'],stage=result['stage'],
        verified=verified,work=result['work'],audit=dict(audit),archive=archive,packaging=dict(io),seconds=elapsed)


def run_phase(declaration,path,phase):
    from compact_mask_evaluator import evaluate_batch
    summary_path=RESULTS/f'compact-mask-evaluator-{phase}.json'
    progress_path=RESULTS/f'compact-mask-evaluator-{phase}-progress.json'
    directory=RESULTS/f'compact-mask-evaluator-{phase}-artifacts'
    if any(p.exists() for p in (summary_path,progress_path,directory)):
        raise FileExistsError('new phase paths required before any producer call')
    directory.mkdir(parents=True)
    planned=(declaration['small_batches']+declaration['cap_batches'] if phase=='small' else declaration['large_batches'])
    summary=dict(schema='compact-mask-evaluator-checks-v1',phase=phase,declaration=binding(path),
        sources=declaration['sources'],specifications=declaration['specifications'],policy=declaration['policy'],
        calls=0,results=[],all_passed=False,producer_work_sum={},peak_producer_payload_bits=0,
        audit_bit_work=0,archive_decoded_bytes=0,packaging_sum={},metadata_packaging={},
        preparation=dict(bound_source_bytes=sum(x['bytes'] for x in declaration['sources'].values()),
            bound_specification_bytes=sum(x['bytes'] for x in declaration['specifications'].values()),
            declaration_bytes=path.stat().st_size,stream_scratch_bits=8*1048576),
        singular_controls=dict(mixed=False,simultaneous=False,zero_jet_answer=False))
    phase_start=time.perf_counter()
    for number,case in enumerate(planned):
        audit,io,metadata_io,result=Audit(declaration['audit_caps']),Counter(),Counter(),None
        stage,entered='before_call',False
        started=time.perf_counter()
        try:
            if phase=='small' and started-phase_start>AUDIT_CAPS['max_small_wall_seconds']:
                raise AuditLimit('max_small_wall_seconds_between_calls')
            summary['calls']+=1;entered=True;stage='producer'
            result=evaluate_batch(case['required_degree'],case['requests'],caps=case['caps'])
            producer_seconds=time.perf_counter()-started
            stage='independent_replay'
            verified=replay(case,result,audit)
            if phase=='small':
                if case['label'].startswith('cap-'):
                    assert result['status']=='resource_limit'
                    if 'expected_stage' in case:
                        assert result['stage']==case['expected_stage']
                    if 'expected_evaluation_state' in case:
                        assert result['certificate']['evaluations'][-1]['state']==case['expected_evaluation_state']
                else:
                    assert result['status']=='complete'
            summary['audit_bit_work']+=audit['selected_bit_work']
            if summary['audit_bit_work']>AUDIT_CAPS['max_phase_audit_bit_work']:
                raise AuditLimit('max_phase_audit_bit_work')
            for evaluation in result['certificate']['evaluations']:
                if evaluation.get('path')=='jets' and evaluation['state']=='complete':
                    params=evaluation['parameters']
                    summary['singular_controls']['mixed'] |= params['X']==1 and params['Y'] not in (0,1)
                    summary['singular_controls']['simultaneous'] |= params['X']==params['Y']==1
                    summary['singular_controls']['zero_jet_answer'] |= evaluation['value']==0
            stage='artifact'
            artifact=packaging.write_artifact(directory/f'batch-{number:04d}.json.gz',
                dict(case=case,result=result,verified=verified,audit=dict(audit)),AUDIT_CAPS,io,
                remaining_bytes=AUDIT_CAPS['max_phase_artifact_bytes']-summary['archive_decoded_bytes'])
            summary['archive_decoded_bytes']+=artifact['decoded_bytes']
            row=case_summary(case,result,verified,audit,artifact,io,time.perf_counter()-started)
            row['producer_seconds']=producer_seconds
            summary['results'].append(row)
            for key,value in result['work'].items():
                if key not in ('payload_bits','peak_payload_bits','live_coefficients','peak_live_coefficients'):
                    summary['producer_work_sum'][key]=summary['producer_work_sum'].get(key,0)+value
            summary['peak_producer_payload_bits']=max(summary['peak_producer_payload_bits'],result['work']['peak_payload_bits'])
            for key,value in io.items():
                summary['packaging_sum'][key]=summary['packaging_sum'].get(key,0)+value
            stage='progress_checkpoint'
            saved=write_metadata(progress_path,summary,replace=True,ledger=metadata_io)
            summary['metadata_packaging']=dict(Counter(summary['metadata_packaging'])+Counter(saved))
            print(json.dumps(dict(batch=number,label=case['label'],status=result['status'],
                completed=result['work']['completed_requests'],field_degree=result['field']['degree'],
                singular=result['work']['scalar_singular_exits'])),flush=True)
            result=None
            gc.collect()
        except Exception as error:
            failure=dict(schema='compact-mask-evaluator-checker-failure-v1',case=case,driver_stage=stage,
                error=repr(error)[:4096],attempted_calls=summary['calls'],current_call_entered=entered,
                completed=len(summary['results']),work=result['work'] if result is not None else None,
                audit=dict(audit),metadata_packaging=dict(metadata_io),elapsed_seconds=time.perf_counter()-started,
                progress=binding(progress_path) if progress_path.exists() else None,
                unattempted=[x['label'] for x in planned[number+int(entered):]],
                scope='No retry or cap rescue; pending case has no new verified batch answer.')
            if result is not None:
                failure['producer_outcome']={key:result[key] for key in
                    ('status','reason','stage','active_request','active_operation','rejected_reservation')}
                failure['producer_outcome']['retained_counts']={key:result['work'][key] for key in
                    ('validated_requests','completed_requests','completed_field_levels','frames',
                     'chains','completed_chains','evaluations','completed_evaluations')}
            if result is not None and stage not in ('artifact','progress_checkpoint'):
                try:
                    failure['diagnostic_archive']=packaging.write_artifact(directory/f'failure-{number:04d}.json.gz',
                        dict(case=case,result=result,error=repr(error)[:4096]),AUDIT_CAPS,io,
                        remaining_bytes=AUDIT_CAPS['max_phase_artifact_bytes']-summary['archive_decoded_bytes'])
                except Exception as archive_error:
                    failure['diagnostic_archive_error']=repr(archive_error)[:1024]
            failure['existing_archives']=[]
            for partial in (directory/f'batch-{number:04d}.json.gz',directory/f'failure-{number:04d}.json.gz'):
                if partial.exists():
                    try:failure['existing_archives'].append(packaging.binding(partial,io))
                    except OSError as io_error:failure['existing_archives'].append(dict(path=str(partial.relative_to(ROOT)),error=str(io_error)[:1024]))
            pending_metadata=progress_path.with_suffix(progress_path.suffix+'.pending')
            if pending_metadata.exists():
                failure['pending_metadata']=packaging.binding(pending_metadata,io)
            failure['packaging']=dict(io)
            write_metadata(directory/f'failure-{number:04d}.json',failure,byte_cap=AUDIT_CAPS['max_failure_bytes'])
            raise
    final_metadata_io=Counter()
    final_stage='singular_coverage'
    try:
        if phase=='small':
            assert all(summary['singular_controls'].values()),'declared singular branch coverage missing'
        summary.update(all_passed=True,seconds=time.perf_counter()-phase_start,
            complete_batches=sum(x['status']=='complete' for x in summary['results']),
            resource_batches=sum(x['status']=='resource_limit' for x in summary['results']))
        final_stage='summary_serialization'
        write_metadata(summary_path,summary,ledger=final_metadata_io)
    except Exception as error:
        failure=dict(schema='compact-mask-finalization-failure-v1',error=repr(error)[:4096],
            driver_stage=final_stage,calls=summary['calls'],completed_batches=len(summary['results']),
            singular_controls=summary['singular_controls'],progress=binding(progress_path),
            metadata_packaging=dict(final_metadata_io),
            unattempted=[],scope='No retries; completed case archives remain bound by the progress record.')
        if summary_path.exists():
            failure['partial_summary']=packaging.binding(summary_path,final_metadata_io)
            failure['metadata_packaging']=dict(final_metadata_io)
        write_metadata(directory/'finalization-failure.json',failure,byte_cap=AUDIT_CAPS['max_failure_bytes'])
        raise
    return summary


def cli():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('declare','small','large'))
    parser.add_argument('--execute',action='store_true')
    args=parser.parse_args()
    if args.phase=='declare':
        write_metadata(DECLARATION,declaration_design())
        print(json.dumps(binding(DECLARATION)),flush=True)
        return
    if not args.execute:
        raise SystemExit('A reviewed frozen declaration and --execute are required')
    if DECLARATION.stat().st_size>AUDIT_CAPS['max_metadata_bytes']:
        raise AuditLimit('max_metadata_bytes_declaration')
    declaration=json.loads(DECLARATION.read_text())
    for group in ('sources','specifications'):
        for item in declaration[group].values():verify_binding(item)
    assert declaration==declaration_design()
    if args.phase=='large':
        path=RESULTS/'compact-mask-evaluator-small.json'
        if path.stat().st_size>AUDIT_CAPS['max_metadata_bytes']:
            raise AuditLimit('max_metadata_bytes_small')
        small=json.loads(path.read_text())
        assert small['all_passed'] and small['declaration']==binding(DECLARATION)
    run_phase(declaration,DECLARATION,args.phase)


def main():
    previous=sys.get_int_max_str_digits() if hasattr(sys,'get_int_max_str_digits') else None
    try:
        if previous is not None:sys.set_int_max_str_digits(20000)
        cli()
    finally:
        if previous is not None:sys.set_int_max_str_digits(previous)


if __name__ == '__main__':
    main()
