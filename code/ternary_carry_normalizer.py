"""Bounded exact descriptor for reflection times a repeated scale-three carry.

No source points, modular orbit, field, or experiment is constructed on import.
For K=2**h, h>=2, the descriptor maps source odd indices u to output
odd indices multiplier*u+shift, on one half-open source interval.
"""


SCHEMA = 'ternary-carry-normalizer-v1'
DEFAULT_CAPS = dict(max_width=8192, max_exponent_input_bits=16384,
                    max_integer_bits=32768, max_payload_bits=2**24,
                    max_bit_work=10**12)


class Limit(Exception):
    pass


class Meter:
    def __init__(self, caps):
        if caps is None:
            caps = {}
        if not isinstance(caps, dict) or len(caps) > len(DEFAULT_CAPS):
            raise ValueError('caps must be a bounded dictionary')
        if any(k not in DEFAULT_CAPS or type(v) is not int or v < 0
               or v.bit_length() > 64 for k, v in caps.items()):
            raise ValueError('invalid cap')
        self.caps = dict(DEFAULT_CAPS, **caps)
        self.work = dict(selected_bit_work=0, reserved_payload_bits=0,
                         integer_products=0, integer_divisions=0,
                         power_loop_iterations=0, source_points_enumerated=0,
                         modular_orbit_steps=0)
        self.pending = None

    def guard(self, name, amount):
        if amount > self.caps[name]:
            self.pending = dict(cap=name, attempted=amount)
            raise Limit(name)

    def charge(self, amount):
        self.guard('max_bit_work', self.work['selected_bit_work']+amount)
        self.work['selected_bit_work'] += amount

    def width(self, value):
        return max(1, value.bit_length())

    def arithmetic(self, *values, extra=2):
        bound = sum(self.width(v) for v in values)+extra
        self.guard('max_integer_bits', bound)
        self.charge(64*(bound+1)**2)

    def mul(self, x, y):
        self.arithmetic(x, y)
        self.work['integer_products'] += 1
        return x*y

    def div(self, x, y):
        self.arithmetic(x, y)
        self.work['integer_divisions'] += 1
        return x//y

    def power3(self, exponent):
        value, base, remaining = 1, 3, exponent
        while remaining:
            self.charge(64*(self.width(remaining)+1))
            self.work['power_loop_iterations'] += 1
            if remaining & 1:
                value = self.mul(value, base)
            remaining //= 2
            if remaining:
                base = self.mul(base, base)
        return value


def normalize_ternary_chain(h, m, *, reflected=False, caps=None):
    """Acquire S**reflected E_3**m as a partial affine permutation.

    A complete result is either exactly zero or contains ``descriptor``.
    Failed calls never expose a descriptor. Input exponent m may be given
    in binary with m vastly larger than h: m>=h is rejected as zero before
    constructing 3**m or 2**h. h=1 is outside this nilpotence statement.
    Cap/type diagnostics retain the paid work and no fabricated output.
    """
    meter = Meter(caps)
    result = dict(schema=SCHEMA, stage='validation', input=None)
    try:
        if type(h) is not int or type(m) is not int or type(reflected) is not bool:
            raise ValueError('h,m must be integers and reflected a Boolean')
        if h.bit_length() > 64:
            raise ValueError('width encoding exceeds 64 bits')
        meter.charge(128+8*(meter.width(h)+meter.width(m)))
        if h < 2 or m < 0:
            raise ValueError('requires h>=2 and m>=0')
        meter.guard('max_width', h)
        meter.guard('max_exponent_input_bits', meter.width(m))
        # Fixed-count integer temporaries, results and diagnostics. This is a
        # conservative logical encoding allowance, not process RAM.
        reserve = 32768+128*(h+meter.width(m)+128)
        meter.guard('max_payload_bits', reserve)
        meter.work['reserved_payload_bits'] = reserve
        result['input'] = dict(h=h, m=m, reflected=reflected)
        result['stage'] = 'early_nilpotence'
        if m >= h:
            result.update(status='complete', zero=True, reason='m_ge_h')
        else:
            meter.guard('max_integer_bits', h+1)
            meter.charge(8*(h+1))
            modulus = 1 << h
            result['stage'] = 'power_acquisition'
            scale = meter.power3(m)
            meter.arithmetic(scale, modulus)
            if 2*scale >= modulus:
                result.update(status='complete', zero=True,
                              reason='sharp_odd_source_threshold', scale=scale)
            else:
                result['stage'] = 'affine_descriptor'
                meter.arithmetic(modulus, scale)
                offset = meter.div(meter.mul(modulus, scale-1), 2)
                meter.arithmetic(offset, scale, modulus)
                denominator = 2*scale
                lower = -meter.div(-(offset+1-scale), denominator)
                upper = meter.div(offset+modulus-1-scale, denominator)+1
                shift = meter.div(scale-1-offset, 2)
                multiplier = scale
                if reflected:
                    meter.arithmetic(modulus, shift, scale)
                    multiplier = -scale
                    shift = (modulus//2-1)-shift
                meter.arithmetic(lower, upper, modulus)
                assert 0 <= lower < upper <= modulus//2
                descriptor = dict(h=h, source_lower=lower, source_upper=upper,
                                  multiplier=multiplier, shift=shift,
                                  source_count=upper-lower)
                result.update(status='complete', zero=False,
                              scale=scale, source_offset=offset,
                              descriptor=descriptor)
        result['stage'] = 'complete'
    except Limit as error:
        result.update(status='resource_limit', reason=str(error))
    except ValueError as error:
        result.update(status='invalid_input', reason=str(error))
    result.update(caps=dict(meter.caps), work=dict(meter.work),
                  pending_limit=meter.pending)
    return result
