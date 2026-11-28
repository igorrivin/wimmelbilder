#!/usr/bin/env python3
"""Exact compact modular-mask generating values over an explicit binary field.

Source-only implementation of the reviewed Euclidean rational-pair and
singular-jet construction. Importing this module performs no arithmetic
experiment. A batch shares one field and one cumulative resource budget.
No randomized identity verdict, inverse-kernel count or factor is returned.
"""


SCHEMA = 'compact-mask-evaluator-v1'
DEFAULT_CAPS = dict(
    max_field_dimension=8192, max_integer_bits=16384,
    max_intermediate_bits=65536, max_requests=256, max_frames=100000,
    max_jet_order=8192, max_field_operations=1000000,
    max_series_products=1000000, max_live_coefficients=16000000,
    max_certificate_bits=2000000000, max_payload_bits=4000000000,
    max_bit_work=10**18)
G_FIELDS = ('kind', 'n', 'm', 'a', 'b', 'X', 'Y')
MASK_FIELDS = ('kind', 'L0', 'U0', 'modulus', 'slope', 'offset', 'L1', 'U1', 'point')


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if (not isinstance(caps, dict) or len(caps) > len(self.caps) or
                    set(caps) - set(self.caps)):
                raise ValueError('unknown resource cap')
            self.caps.update(caps)
        if any(type(value) is not int or value < 0 for value in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
            certificate_bits=0, live_coefficients=0, peak_live_coefficients=0,
            validated_requests=0, completed_requests=0, completed_field_levels=0,
            frames=0, chains=0, completed_chains=0, evaluations=0,
            completed_evaluations=0, field_operations_entered=0,
            field_operations_completed=0, series_products_entered=0,
            series_products_completed=0, scalar_attempts=0, scalar_singular_exits=0,
            jet_attempts=0, completed_jet_evaluations=0, domain_points_enumerated=0)
        self.active_operation = None
        self.rejected_reservation = None

    def guard(self, cap, amount):
        if amount > self.caps[cap]:
            self.rejected_reservation = dict(cap=cap, requested=amount,
                                             limit=self.caps[cap])
            raise ResourceLimit(cap)

    def charge(self, key, amount):
        assert type(amount) is int and amount >= 0
        self.work[key] = self.work.get(key, 0) + amount
        self.work['bit_work'] += amount
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, bits, *, certificate=False, coefficients=0):
        self.guard('max_payload_bits', self.work['payload_bits'] + bits)
        if certificate:
            self.guard('max_certificate_bits', self.work['certificate_bits'] + bits)
        self.guard('max_live_coefficients', self.work['live_coefficients'] + coefficients)
        self.charge('storage_acquisition_bit_work', bits + 64 * coefficients)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])
        self.work['live_coefficients'] += coefficients
        self.work['peak_live_coefficients'] = max(
            self.work['peak_live_coefficients'], self.work['live_coefficients'])
        if certificate:
            self.work['certificate_bits'] += bits

    def release(self, bits, *, coefficients=0):
        self.work['payload_bits'] -= bits
        self.work['live_coefficients'] -= coefficients
        assert self.work['payload_bits'] >= self.work['certificate_bits']
        assert self.work['live_coefficients'] >= 0

    def integer(self, value, name):
        if type(value) is not int:
            raise ValueError(name + ' must be an integer')
        width = max(1, value.bit_length())
        self.guard('max_integer_bits', width)
        self.charge('input_integer_bit_work', width + 128)
        return width

    def integer_step(self, kind, width, output_width):
        self.active_operation = dict(kind=kind, input_bits=width,
                                     reserved_output_bits=output_width)
        self.guard('max_intermediate_bits', output_width)
        self.charge('integer_arithmetic_bit_work', 32 * (width + output_width + 64)**2)

    def field_step(self, kind, degree, cost):
        self.active_operation = dict(kind=kind, degree=degree)
        self.guard('max_field_operations', self.work['field_operations_entered'] + 1)
        self.work['field_operations_entered'] += 1
        self.work[kind + '_entered'] = self.work.get(kind + '_entered', 0) + 1
        self.charge('field_arithmetic_bit_work', cost)

    def field_done(self):
        self.work['field_operations_completed'] += 1
        self.active_operation = None


class BinaryField:
    """Schoolbook polynomial-basis arithmetic; modulus construction is external."""
    def __init__(self, degree, modulus, meter):
        self.degree, self.modulus, self.meter = degree, modulus, meter

    def add(self, a, b):
        self.meter.field_step('field_add', self.degree, self.degree + 128)
        answer = a ^ b
        self.meter.field_done()
        return answer

    def mul(self, a, b):
        D, meter = self.degree, self.meter
        meter.field_step('field_mul', D, 16 * (D + 64) * (D + 1))
        product, left, right = 0, a, b
        for _ in range(D):
            if right & 1:
                product ^= left
            right >>= 1
            left <<= 1
        for index in range(2*D-2, D-1, -1):
            if (product >> index) & 1:
                product ^= self.modulus << (index-D)
        assert product.bit_length() <= D
        meter.field_done()
        return product

    def power(self, a, exponent):
        assert exponent >= 0
        meter, width = self.meter, max(1, exponent.bit_length())
        meter.active_operation = dict(kind='field_power', exponent_bits=width)
        meter.guard('max_intermediate_bits', width)
        scratch = 8 * (self.degree + width + 128)
        meter.reserve(scratch)
        try:
            meter.charge('power_control_bit_work', (width+128)**2)
            if exponent == 0:
                return 1
            if a in (0, 1):
                return a
            result, base, remaining = 1, a, exponent
            while remaining:
                if remaining & 1:
                    result = self.mul(result, base)
                remaining >>= 1
                if remaining:
                    base = self.mul(base, base)
            return result
        finally:
            meter.release(scratch)

    def inverse(self, a):
        if not a:
            raise ZeroDivisionError('zero field denominator')
        self.meter.active_operation = dict(kind='field_inverse', degree=self.degree)
        self.meter.charge('inverse_setup_bit_work', 8 * (self.degree + 128))
        if a == 1:
            return 1
        self.meter.guard('max_intermediate_bits', self.degree)
        result = self.power(a, (1 << self.degree)-2)
        assert self.mul(a, result) == 1
        return result

    def quotient(self, numerator, denominator):
        self.meter.charge('quotient_control_bit_work', self.degree+128)
        assert denominator != 0
        if numerator == 0:
            return 0
        return self.mul(numerator, self.inverse(denominator))

    def scalar(self, value):
        self.meter.charge('prime_field_cast_bit_work', max(1, value.bit_length()) + 128)
        return value & 1


class Series:
    """Fixed-length jets inside a caller-reserved coefficient arena."""
    def __init__(self, field, order):
        self.field, self.meter, self.order = field, field.meter, order
        self.length = order + 1

    def constant(self, value):
        self.meter.charge('series_initialization_bit_work', self.length * 128)
        return [value] + [0] * self.order

    def linear(self, value, derivative):
        result = self.constant(value)
        if self.order:
            result[1] = derivative
        return result

    def add(self, a, b):
        self.meter.charge('series_scan_bit_work', self.length * 128)
        return [self.field.add(x, y) for x, y in zip(a, b)]

    def mul(self, a, b):
        meter, length = self.meter, self.length
        meter.active_operation = dict(kind='series_product', order=self.order)
        meter.guard('max_series_products', meter.work['series_products_entered'] + 1)
        meter.work['series_products_entered'] += 1
        meter.charge('series_product_control_bit_work',
                     length * (length+1) // 2 * (self.field.degree+128))
        result = [0] * length
        for i, left in enumerate(a):
            for j in range(length-i):
                if left and b[j]:
                    result[i+j] = self.field.add(result[i+j], self.field.mul(left, b[j]))
        meter.work['series_products_completed'] += 1
        return result

    def power(self, a, exponent):
        assert exponent >= 0
        width = max(1, exponent.bit_length())
        self.meter.active_operation = dict(kind='series_power', order=self.order,
                                           exponent_bits=width)
        self.meter.charge('power_control_bit_work', (width+128)**2)
        result, base, remaining = self.constant(1), a, exponent
        while remaining:
            if remaining & 1:
                result = self.mul(result, base)
            remaining >>= 1
            if remaining:
                base = self.mul(base, base)
        return result


class Evaluator:
    def __init__(self, required_degree, requests, caps):
        self.required_degree, self.raw_requests = required_degree, requests
        self.meter = Meter(caps)
        self.stage, self.active_request = 'validation', None
        self.field_descriptor = dict(required_degree=required_degree, degree=None,
                                     modulus=None, polynomials=[])
        self.certificate = dict(requests=[], chains=[], evaluations=[])
        self.field = None

    def validate(self):
        meter = self.meter
        meter.reserve(32768, certificate=True)
        meter.integer(self.required_degree, 'required_degree')
        if self.required_degree < 0:
            raise ValueError('required_degree must be nonnegative')
        meter.guard('max_field_dimension', max(2, self.required_degree))
        meter.charge('field_dimension_bit_work', 256)
        self.D = 1 << (max(2, self.required_degree)-1).bit_length()
        meter.guard('max_field_dimension', self.D)
        self.field_descriptor['degree'] = self.D
        if not isinstance(self.raw_requests, (list, tuple)):
            raise ValueError('requests must be a finite list or tuple')
        meter.guard('max_requests', len(self.raw_requests))
        # Covers arithmetic temporaries; retained inputs/frames/arrays are
        # reserved separately. No dimension-sized shift precedes this reserve.
        self.global_scratch = 64 * (self.D + meter.caps['max_intermediate_bits'] + 256)
        meter.reserve(self.global_scratch)
        for number, raw in enumerate(self.raw_requests):
            self.active_request = number
            if not isinstance(raw, dict) or len(raw) not in (len(G_FIELDS), len(MASK_FIELDS)):
                raise ValueError('invalid request fields')
            kind = raw.get('kind')
            fields = G_FIELDS if kind == 'G' else MASK_FIELDS if kind == 'mask' else None
            if fields is None or len(raw) != len(fields) or set(raw) != set(fields):
                raise ValueError('invalid request kind or fields')
            widths = [meter.integer(raw[key], key) for key in fields if key != 'kind']
            if kind == 'G':
                if raw['n'] < 0 or raw['a'] < 0 or raw['b'] < 0 or raw['m'] <= 0:
                    raise ValueError('G requires n,a,b nonnegative and m positive')
                points = [raw['X'], raw['Y']]
                if any(value <= 0 for value in points):
                    raise ValueError('G weights must be nonzero')
            else:
                if not 0 <= raw['L0'] <= raw['U0'] or raw['modulus'] <= 0:
                    raise ValueError('invalid source interval or modulus')
                if not 0 <= raw['L1'] <= raw['U1'] <= raw['modulus']:
                    raise ValueError('invalid target interval')
                points = [raw['point']]
            if any(value < 0 or value.bit_length() > self.D for value in points):
                raise ValueError('field element outside the acquired field')
            meter.reserve(sum(widths) + 2048, certificate=True)
            self.certificate['requests'].append(dict(input=dict(raw), state='validated'))
            meter.work['validated_requests'] += 1
        self.active_request = None

    def construct_field(self):
        self.stage = 'field_construction'
        meter, polynomial, degree = self.meter, 7, 2
        meter.reserve(degree + 512, certificate=True)
        self.field_descriptor['polynomials'].append(dict(degree=degree, polynomial=polynomial))
        meter.work['completed_field_levels'] += 1
        while degree < self.D:
            accumulator, power = 0, 1
            for i in range(degree+1):
                meter.active_operation = dict(kind='Q_transform', degree=degree, coefficient=i)
                meter.charge('field_construction_bit_work', 16*(2*degree+128))
                if (polynomial >> i) & 1:
                    accumulator ^= power << (degree-i)
                if i < degree:
                    power ^= power << 2
            assert accumulator.bit_length() == 2*degree+1 and accumulator & 1
            meter.reserve(2*degree+512, certificate=True)
            degree, polynomial = 2*degree, accumulator
            self.field_descriptor['polynomials'].append(dict(degree=degree, polynomial=polynomial))
            meter.work['completed_field_levels'] += 1
        self.field_descriptor['modulus'] = polynomial
        self.field = BinaryField(degree, polynomial, meter)
        meter.active_operation = None

    def new_evaluation(self, kind, data):
        meter = self.meter
        meter.active_operation = dict(kind='evaluation_metadata', evaluation_kind=kind)
        width = max([self.D] + [max(1, value.bit_length()) for value in data.values()
                               if type(value) is int])
        meter.reserve(16*(width+128)+2048, certificate=True)
        record = dict(id=len(self.certificate['evaluations']), kind=kind,
                      parameters=dict(data), state='started')
        self.certificate['evaluations'].append(record)
        meter.work['evaluations'] += 1
        return record

    def finish_evaluation(self, record, value):
        self.meter.charge('evaluation_commit_bit_work', self.D+512)
        record.update(state='complete', value=value)
        self.meter.work['completed_evaluations'] += 1
        return value

    def acquire_chain(self, n, m, a, b, evaluation):
        meter = self.meter
        meter.active_operation = dict(kind='chain_metadata', evaluation=evaluation['id'])
        meter.reserve(2048, certificate=True)
        chain = dict(id=len(self.certificate['chains']), evaluation=evaluation['id'],
                     frames=[], state='acquiring')
        self.certificate['chains'].append(chain)
        meter.work['chains'] += 1
        evaluation['chain_id'] = chain['id']
        while n:
            width = max(1, n.bit_length(), m.bit_length(), a.bit_length(), b.bit_length())
            meter.guard('max_frames', meter.work['frames']+1)
            meter.integer_step('euclidean_frame', width, 2*width+4)
            meter.reserve(20*(2*width+128)+2048, certificate=True)
            q, a0 = divmod(a, m)
            r, b0 = divmod(b, m)
            H = (a0*(n-1)+b0)//m
            kind = 'geometric' if a0 == 0 or H == 0 else 'reciprocal'
            frame = dict(n=n, m=m, a=a, b=b, q=q, r=r, a0=a0, b0=b0, H=H, kind=kind)
            chain['frames'].append(frame)
            meter.work['frames'] += 1
            if kind == 'geometric':
                break
            n, m, a, b = H, a0, m, m-b0+a0-1
        chain['state'] = 'complete'
        meter.work['completed_chains'] += 1
        evaluation['denominator_factors'] = len(chain['frames'])
        return chain['frames']

    def scalar_G(self, frames, X, Y, record):
        field, meter, L = self.field, self.meter, len(frames)
        meter.work['scalar_attempts'] += 1
        record['state'] = 'scalar_preflight'
        meter.active_operation = dict(kind='scalar_arena', frames=L)
        scratch = (8*L+64)*(self.D+128)
        meter.reserve(scratch)
        record['state'] = 'scalar_weights'
        try:
            weights = []
            for index, frame in enumerate(frames):
                meter.active_operation = dict(kind='scalar_weight_frame', frame=index)
                normal = field.mul(X, field.power(Y, frame['q']))
                prefactor = field.power(Y, frame['r'])
                weights.append((normal, Y, prefactor))
                if frame['kind'] == 'reciprocal' and normal == 1:
                    record['scalar'] = dict(status='singular', frame=index,
                                             weight_frames=len(weights))
                    meter.work['scalar_singular_exits'] += 1
                    return None
                X, Y = Y, normal
            record['state'] = 'scalar_backsubstitution'
            numerator, denominator = 0, 1
            for index in range(L-1, -1, -1):
                frame, (X, Y, prefactor) = frames[index], weights[index]
                meter.active_operation = dict(kind='scalar_pair_frame', frame=index)
                if frame['kind'] == 'geometric':
                    if X == 1:
                        numerator, denominator = field.scalar(frame['n']), 1
                    else:
                        numerator = field.add(1, field.power(X, frame['n']))
                        denominator = field.add(1, X)
                else:
                    term = field.mul(field.power(X, frame['n']), field.power(Y, frame['H']))
                    numerator = field.add(field.mul(field.add(1, term), denominator),
                                          field.mul(field.add(Y, 1), numerator))
                    denominator = field.mul(field.add(1, X), denominator)
                numerator = field.mul(prefactor, numerator)
            assert denominator != 0
            record['scalar'] = dict(status='complete', numerator=numerator, denominator=denominator,
                                     weight_frames=L)
            record['state'] = 'scalar_final_division'
            return field.quotient(numerator, denominator)
        finally:
            meter.release(scratch)

    def jet_G(self, frames, X0, Y0, record):
        field, meter, L = self.field, self.meter, len(frames)
        meter.work['jet_attempts'] += 1
        record['state'] = 'jet_preflight'
        meter.active_operation = dict(kind='jet_arena', order=L)
        meter.guard('max_jet_order', L)
        # A conservative arena covers all forward weights, retained pairs,
        # nested binary-power temporaries and simultaneous old/new arrays.
        coefficient_slots = (12*L+64)*(L+1)
        scratch = coefficient_slots*(self.D+128) + (L+1)*2048
        meter.reserve(scratch, coefficients=coefficient_slots)
        record['state'] = 'jet_weights'
        try:
            ring = Series(field, L)
            one = ring.constant(1)
            X, Y = ring.linear(X0, X0), ring.linear(Y0, field.mul(Y0, 2))
            weights = []
            for index, frame in enumerate(frames):
                meter.active_operation = dict(kind='jet_weight_frame', frame=index, order=L)
                normal = ring.mul(X, ring.power(Y, frame['q']))
                prefactor = ring.power(Y, frame['r'])
                weights.append((normal, Y, prefactor))
                X, Y = Y, normal
            record['state'] = 'jet_backsubstitution'
            numerator, denominator = ring.constant(0), ring.constant(1)
            for index in range(L-1, -1, -1):
                frame, (X, Y, prefactor) = frames[index], weights[index]
                meter.active_operation = dict(kind='jet_pair_frame', frame=index, order=L)
                if frame['kind'] == 'geometric':
                    numerator = ring.add(one, ring.power(X, frame['n']))
                    denominator = ring.add(one, X)
                else:
                    term = ring.mul(ring.power(X, frame['n']), ring.power(Y, frame['H']))
                    numerator = ring.add(ring.mul(ring.add(one, term), denominator),
                                         ring.mul(ring.add(Y, one), numerator))
                    denominator = ring.mul(ring.add(one, X), denominator)
                numerator = ring.mul(prefactor, numerator)
            meter.charge('denominator_order_scan_bit_work', (L+1)*(self.D+128))
            h = next((i for i, value in enumerate(denominator) if value), None)
            assert h is not None and all(value == 0 for value in numerator[:h])
            # Retained arrays receive a separate reservation before copying;
            # the working arena is still live during this acquisition.
            meter.reserve(2*(L+1)*(self.D+128)+2048, certificate=True,
                          coefficients=2*(L+1))
            record['jet'] = dict(order=L, denominator_order=h,
                                 numerator=list(numerator), denominator=list(denominator))
            record['state'] = 'jet_final_division'
            result = field.quotient(numerator[h], denominator[h])
            meter.work['completed_jet_evaluations'] += 1
            return result
        finally:
            meter.release(scratch, coefficients=coefficient_slots)

    def G(self, n, m, a, b, X, Y):
        record = self.new_evaluation('G', dict(n=n, m=m, a=a, b=b, X=X, Y=Y))
        frames = self.acquire_chain(n, m, a, b, record)
        if not frames:
            record['path'] = 'empty'
            return self.finish_evaluation(record, 0)
        value = self.scalar_G(frames, X, Y, record)
        if value is None:
            record['path'] = 'jets'
            value = self.jet_G(frames, X, Y, record)
        else:
            record['path'] = 'scalar'
        return self.finish_evaluation(record, value)

    def geometric_pair(self, n, point):
        """Return t^n, sum t^i, sum i*t^i by binary block concatenation."""
        field, meter = self.field, self.meter
        width = max(1, n.bit_length())
        scratch = 20*(self.D+width+128)
        meter.reserve(scratch)
        try:
            meter.charge('geometric_control_bit_work', (width+128)**2)
            length, power, total, weighted = 0, 1, 0, 0
            for index in range(n.bit_length()-1, -1, -1):
                old_power, old_total, old_weighted = power, total, weighted
                total = field.add(old_total, field.mul(old_power, old_total))
                weighted = field.add(old_weighted, field.mul(old_power,
                    field.add(old_weighted, field.mul(field.scalar(length), old_total))))
                power = field.mul(old_power, old_power)
                length *= 2
                if (n >> index) & 1:
                    total = field.add(total, power)
                    weighted = field.add(weighted, field.mul(field.scalar(length), power))
                    power = field.mul(power, point)
                    length += 1
            assert length == n
            return power, total, weighted
        finally:
            meter.release(scratch)

    def integer_floor_sum(self, n, m, a, b, record):
        frames = self.acquire_chain(n, m, a, b, record)
        result = 0
        for index in range(len(frames)-1, -1, -1):
            frame = frames[index]
            width = max(1, *(frame[key].bit_length() for key in ('n', 'm', 'a', 'b', 'q', 'r')),
                        result.bit_length())
            self.meter.integer_step('integer_floor_backsubstitution', width, 3*width+8)
            base = frame['q']*frame['n']*(frame['n']-1)//2 + frame['r']*frame['n']
            result = base if frame['kind'] == 'geometric' else base + frame['n']*frame['H']-result
            assert result >= 0
        record['integer_sum'] = result
        return result

    def W(self, n, m, a, b, point):
        field, meter = self.field, self.meter
        record = self.new_evaluation('W', dict(n=n, m=m, a=a, b=b, point=point))
        if n == 0:
            record['path'] = 'empty'
            return self.finish_evaluation(record, 0)
        width = max(1, n.bit_length(), m.bit_length(), a.bit_length(), b.bit_length())
        if point == 0:
            meter.integer_step('weighted_floor_constant', width, width+1)
            record['path'] = 'point_zero'
            return self.finish_evaluation(record, field.scalar(b//m))
        if point == 1:
            record['path'] = 'point_one_integer_sum'
            return self.finish_evaluation(record, field.scalar(self.integer_floor_sum(n, m, a, b, record)))
        meter.integer_step('weighted_floor_normalization', width, 2*width+4)
        q, a0 = divmod(a, m)
        r, b0 = divmod(b, m)
        H = (a0*(n-1)+b0)//m
        record['normalization'] = dict(q=q, r=r, a0=a0, b0=b0, H=H)
        power, total, weighted = self.geometric_pair(n, point)
        answer = field.add(field.mul(field.scalar(q), weighted), field.mul(field.scalar(r), total))
        if H:
            record['path'] = 'reciprocal_G'
            record['child_evaluation'] = len(self.certificate['evaluations'])
            value = self.G(H, a0, m, m-b0+a0-1, 1, point)
            numerator = field.add(value, field.mul(field.scalar(H), power))
            answer = field.add(answer, field.quotient(numerator, field.add(1, point)))
        else:
            record['path'] = 'zero_normalized_height'
        return self.finish_evaluation(record, answer)

    def mask(self, request, request_record):
        L0, U0, modulus, slope, offset, L1, U1, point = (
            request[key] for key in ('L0', 'U0', 'modulus', 'slope', 'offset', 'L1', 'U1', 'point'))
        if L0 == U0 or L1 == U1:
            request_record['path'] = 'empty_mask'
            return 0
        width = max(1, *(value.bit_length() for value in
                        (L0, U0, modulus, slope, offset, L1, U1)))
        self.meter.integer_step('mask_affine_normalization', width, 2*width+4)
        self.meter.reserve(8*(width+128)+2048, certificate=True)
        a, b, n = slope % modulus, offset % modulus, U0-L0
        request_record['normalization'] = dict(slope=a, offset=b, length=n)
        if point == 0:
            request_record['path'] = 'point_zero_membership'
            return int(L0 == 0 and L1 <= b < U1)
        shifted = (a*L0+b) % modulus
        lower, upper = shifted+modulus-L1, shifted+modulus-U1
        request_record['shifted_intercept'] = shifted
        request_record['evaluation_start'] = len(self.certificate['evaluations'])
        left = self.W(n, modulus, a, lower, point)
        right = self.W(n, modulus, a, upper, point)
        request_record['evaluation_end'] = len(self.certificate['evaluations'])
        request_record['path'] = 'two_weighted_floors'
        if point == 1:
            return self.field.add(left, right)
        return self.field.mul(self.field.power(point, L0), self.field.add(left, right))

    def result(self, status, reason=None):
        return dict(schema=SCHEMA, status=status, reason=reason, stage=self.stage,
            active_request=self.active_request, active_operation=self.meter.active_operation,
            rejected_reservation=self.meter.rejected_reservation, caps=self.meter.caps,
            work=self.meter.work, field=self.field_descriptor, certificate=self.certificate,
            scope='Exact field evaluations only; no randomized identity verdict or inverse-kernel count.',
            resource_scope='A cap has no complete batch values. Completed certificate prefixes remain; '
                'entered arithmetic counters may include a preflight-capped operation. Logical storage '
                'does not measure Python resident memory or caller-owned input/loading/serialization.')

    def run(self):
        try:
            self.validate()
            self.construct_field()
            self.stage = 'request_evaluation'
            values = []
            self.meter.reserve(len(self.certificate['requests'])*(self.D+128)+1024, certificate=True)
            for number, record in enumerate(self.certificate['requests']):
                self.active_request = number
                record['state'] = 'evaluating'
                request = record['input']
                if request['kind'] == 'G':
                    record['evaluation_start'] = len(self.certificate['evaluations'])
                    value = self.G(*(request[key] for key in ('n', 'm', 'a', 'b', 'X', 'Y')))
                    record['evaluation_end'] = len(self.certificate['evaluations'])
                else:
                    value = self.mask(request, record)
                self.meter.charge('request_commit_bit_work', self.D+512)
                record.update(state='complete', value=value)
                values.append(value)
                self.meter.work['completed_requests'] += 1
            self.stage = 'output_materialization'
            self.meter.active_operation = dict(kind='batch_values', count=len(values))
            self.meter.charge('output_materialization_bit_work', len(values)*(self.D+128)+1024)
            self.stage, self.active_request, self.meter.active_operation = 'complete', None, None
            result = self.result('complete')
            result['values'] = values
            return result
        except ResourceLimit as error:
            return self.result('resource_limit', str(error))


def evaluate_batch(required_degree, requests, caps=None):
    """Acquire one explicit field and all exact requested values, or a cap prefix."""
    return Evaluator(required_degree, requests, caps).run()
