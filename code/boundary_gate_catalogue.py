"""Public initial boundary-pool catalogue, with explicit dyadic logarithms.

Source-only implementation. Import performs no arithmetic experiment.
No field evaluation, support rank, Gram entry or factor-prefix value is
computed here. Every emitted descriptor is acquired from N alone.
"""
import math


SCHEMA = 'boundary-gate-catalogue-v1'
DEFAULT_CAPS = dict(max_word_bits=8192, max_integer_bits=16384,
    max_pool_scales=13, max_raw_features=64, max_features=64,
    max_log_steps=131072, max_payload_bits=64000000,
    max_bit_work=10**18)


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if (type(caps) is not dict or len(caps)>len(self.caps)
                    or set(caps)-set(self.caps)):
                raise ValueError('unknown resource cap')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 or v.bit_length() > 64
               for v in self.caps.values()):
            raise ValueError('caps must be nonnegative at-most-64-bit integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
            log_steps_entered=0, log_steps_completed=0, completed_logs=0,
            raw_features=0, distinct_features=0, scales_completed=0,
            group_elements_enumerated=0, field_calls=0, gram_calls=0)
        self.active = 'validation'
        self.rejected = None

    def guard(self, cap, value):
        if value > self.caps[cap]:
            self.rejected = dict(cap=cap, requested=value, limit=self.caps[cap])
            raise ResourceLimit(cap)

    def charge(self, counter, bits):
        assert type(bits) is int and bits >= 0
        self.work[counter] = self.work.get(counter, 0)+bits
        self.work['bit_work'] += bits
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, bits):
        self.guard('max_payload_bits', self.work['payload_bits']+bits)
        self.charge('storage_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'],
                                             self.work['payload_bits'])

    def arithmetic(self, label, width, steps=1):
        self.active = label
        self.charge('integer_arithmetic_bit_work', 64*(width+128)**2*steps)

    def integer(self, value, label):
        if type(value) is not int:
            raise ValueError(label+' must be an integer')
        width = max(1, value.bit_length())
        self.guard('max_integer_bits', width)
        self.charge('input_bit_work', width+128)
        return width


class Operation:
    def __init__(self, caps):
        self.meter = Meter(caps)
        self.cert = dict(geometry=None, pool=None, logarithms=[],
            raw_features=[], features=[], candidates=[], translated_indices=[])
        self.index = {}
        self.h = None
        self.modulus = None
        self.period = None

    def emit(self, translation, length, label):
        m = self.meter
        m.active = dict(kind='emit_descriptor', label=label)
        m.guard('max_raw_features', m.work['raw_features']+1)
        m.reserve(16*(self.h+128)+2048)
        m.arithmetic('normalize_descriptor', self.h+2, 3)
        key = (self.h, translation % self.modulus, length % self.period)
        existing = self.index.get(key)
        if existing is None:
            m.guard('max_features', len(self.cert['features'])+1)
            m.reserve(16*(self.h+128)+1024)
            existing = len(self.cert['features'])
            self.index[key] = existing
            self.cert['features'].append(dict(h=key[0], translation=key[1], length=key[2]))
            m.work['distinct_features'] += 1
        row = dict(label=label, feature_index=existing,
                   translation=key[1], length=key[2])
        self.cert['raw_features'].append(row)
        m.work['raw_features'] += 1
        return existing

    def log_three(self, b):
        """Digit lift in the known subgroup <3> of units modulo 2K.

        The retained current state and chosen-bit prefix suffice for a
        separate replay; h full-size intermediate states are not stored.
        """
        m = self.meter
        h, modulus = self.h, self.modulus
        m.active = dict(kind='log_three_initialize', input=b)
        m.reserve(96*(h+128)+4096)
        m.arithmetic('log_three_initialize', h+2, 8)
        assert b % 8 in (1, 3) and 0 < b < modulus
        parity = int(b % 8 == 3)
        multiplier = 1 if (h+1) % 2 else 2
        inverse_three = (1+multiplier*modulus)//3
        assert (3*inverse_three) % modulus == 1
        target = (b*inverse_three) % modulus if parity else b
        assert target % 8 == 1
        record = dict(input=b, modulus=modulus, parity=parity,
            inverse_three=inverse_three, target=target, log9_prefix=0,
            power_prefix=1, next_power=9 % modulus, steps_completed=0,
            state='lifting', verified_power=None)
        self.cert['logarithms'].append(record)
        for j in range(h-2):
            m.active = dict(kind='log_three_digit', log=len(self.cert['logarithms'])-1, digit=j)
            m.guard('max_log_steps', m.work['log_steps_entered']+1)
            m.work['log_steps_entered'] += 1
            m.arithmetic(m.active, h+2, 7)
            m.charge('log_state_write_bit_work', 16*(h+128))
            value, power = record['power_prefix'], record['next_power']
            assert (value-target) % (1 << (j+3)) == 0
            bit = ((value ^ target) >> (j+3)) & 1
            if bit:
                value = (value*power) % modulus
            exponent = record['log9_prefix']+(bit << j)
            following = (power*power) % modulus
            assert (value-target) % (1 << (j+4)) == 0
            record.update(log9_prefix=exponent, power_prefix=value,
                          next_power=following, steps_completed=j+1)
            m.work['log_steps_completed'] += 1
        m.active = dict(kind='log_three_final_check', log=len(self.cert['logarithms'])-1)
        m.arithmetic(m.active, h+2, 2*h+8)
        m.charge('log_state_write_bit_work', 8*(h+128))
        exponent = parity+2*record['log9_prefix']
        verified = pow(3, exponent, modulus)
        assert record['power_prefix'] == target
        assert 0 <= exponent < self.period and verified == b
        record.update(state='complete', exponent=exponent, verified_power=verified)
        m.work['completed_logs'] += 1
        return exponent

    def body(self, N):
        m = self.meter
        h = m.integer(N, 'N')
        if N < 5 or N % 2 != 1:
            raise ValueError('N must be odd and at least five')
        m.guard('max_word_bits', h)
        m.reserve(256*(h+128)+8192)
        m.arithmetic('initial_geometry', h+2, 16)
        self.h = h
        K = 1 << h
        self.modulus, self.period = 2*K, K//2
        S = math.isqrt(N)
        lower = (2+S)//2+1
        a = lower | 1
        translation = S if S % 2 else S-1
        geometry = dict(N=N, h=h, K=K, S=S, parent=[2, S+1],
            child=[lower, S+1], first_child_odd=a,
            cofactor_window=[(N+S-1)//S, N//lower+1],
            extra_translation=translation, odd_child_empty=a>S)
        self.cert['geometry'] = geometry
        if a > S:
            return dict(N=N, h=h, features=[], candidates=[],
                base_feature_count=0, raw_feature_count=0, child_is_empty=True,
                derived_maps_scope='Empty odd child; no factor or promise value inferred.')
        m.arithmetic('pool_endpoints', h+2, 12)
        L = (K+a-1)//a
        U = min(K-1, (K-1)//(a-2), (2*K-1)//S)
        first = 2*(L//2)+1
        count = max(0, (U+1)//2-L//2)
        canonical = 2*((K+a-1)//(2*a))+1
        self.cert['pool'] = dict(lower=L, upper=U, first=first,
            count=count, canonical=canonical, state='counted')
        assert count > 0 and canonical == first
        m.guard('max_pool_scales', count)
        m.guard('max_raw_features', 8+4*count)
        m.reserve(128*(count+1)*(h+128))
        baseline = [self.emit(t, r, dict(kind='baseline', translation=t, length=r))
                    for r in (1, K//4) for t in (1, -1)]
        for j in range(count):
            c = first+2*j
            m.arithmetic('verify_pool_member', h+2, 8)
            assert c % 2 == 1 and 0 < c < K
            assert c*(a-2) < K <= c*a and c*S < 2*K
            sign = 1 if c % 8 in (1, 3) else -1
            b = (sign*c) % self.modulus
            row = dict(rank=j, scale=c, sign=sign, lifted_scale=b,
                state='acquiring_log', log_index=len(self.cert['logarithms']))
            self.cert['candidates'].append(row)
            exponent = self.log_three(b)
            m.arithmetic('prefix_endpoint', h+2, 2)
            endpoint = (1-exponent) % self.period
            row.update(state='emitting', exponent=exponent, endpoint=endpoint)
            indices = [self.emit(t, endpoint, dict(kind='pool', rank=j, translation=t))
                       for t in (1, -1)]
            m.arithmetic('guarded_carry_coordinates', m.caps['max_features']+1, 4)
            vectors = []
            for side in (0, 1):
                vector = (1 << indices[side]) ^ (1 << baseline[side])
                if sign == -1:
                    vector ^= 1 << baseline[2+side]
                vectors.append(vector)
            row.update(state='complete', feature_indices=indices,
                       guarded_coefficients=vectors)
            m.work['scales_completed'] += 1
        base_count = len(self.cert['features'])
        base_raw = tuple(self.cert['raw_features'])
        m.reserve(256*(len(base_raw)+base_count+1))
        translate = [None]*base_count
        for i, raw in enumerate(base_raw):
            m.arithmetic('translate_descriptor', h+2, 2)
            index = self.emit(translation*raw['translation'], raw['length'],
                              dict(kind='large_translation', original_raw=i))
            previous = translate[raw['feature_index']]
            assert previous is None or previous == index
            translate[raw['feature_index']] = index
            self.cert['translated_indices'] = translate
        assert all(type(i) is int for i in translate)
        for row in self.cert['candidates']:
            m.arithmetic('translate_derived_coordinates', m.caps['max_features']+1,
                         2*base_count+2)
            mapped = []
            for vector in row['guarded_coefficients']:
                result = 0
                for i, image in enumerate(translate):
                    if (vector >> i) & 1:
                        result ^= 1 << image
                mapped.append(result)
            row['translated_guarded_coefficients'] = mapped
        self.cert['pool']['state'] = 'complete'
        m.arithmetic('catalogue_output', h+2, len(base_raw)+4)
        return dict(N=N, h=h, features=self.cert['features'],
            candidates=self.cert['candidates'], base_feature_count=base_count,
            raw_feature_count=len(self.cert['raw_features']), child_is_empty=False,
            derived_maps_scope='Guarded carries and their actual large translates; '
                               'the translated candidates need not share the child pattern.')

    def run(self, N):
        answer = None
        try:
            answer = self.body(N)
            self.meter.active = 'final_output'
            self.meter.charge('output_bit_work', 4096)
            status, reason = 'complete', None
            self.meter.active = None
        except ResourceLimit as error:
            status, reason = 'resource_limit', str(error)
        except ValueError as error:
            status, reason = 'invalid', str(error)
        except Exception as error:
            status, reason = 'internal_error', type(error).__name__+': '+str(error)[:1024]
        result = dict(schema=SCHEMA, status=status, reason=reason,
            caps=self.meter.caps, work=self.meter.work,
            active_operation=self.meter.active,
            rejected_reservation=self.meter.rejected, certificate=self.cert,
            scope='Public initial catalogue only; no sampled coordinates, support gain, '
                  'Gram entries, semiprime promise or factor-prefix value.',
            resource_scope='Selected integer work and logical payload; '
                           'loading, serialization, audit and actual RSS separate.')
        if status == 'complete':
            result.update(answer)
        return result


def initial_boundary_catalogue(N, caps=None):
    """Acquire the entire capped first pool, baselines and their T_(t_S) tier."""
    return Operation(caps).run(N)
