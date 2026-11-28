#!/usr/bin/env python3
"""Exact diagonal root packets with canonical-section seeds.

Importing this module runs no experiment. A packet sums D_c'(s a) over
upper scales c' congruent to c at the lower width, optionally restricted
to one supplied upper-scale interval. It visits at most four lower roots,
never the implicit scale fiber. This is not an arbitrary tensor evaluator.
"""

import inverse_involution_parity as roots


SCHEMA = 'root-lift-packet-v1'
DEFAULT_CAPS = dict(max_word_bits=8192, max_integer_bits=16384,
                    max_bit_work=10**12, max_payload_bits=10**7)
FEATURE_FIELDS = ('modulus', 'slope', 'offset', 'lo', 'hi')


class PacketLimit(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if (type(caps) is not dict or len(caps) > len(self.caps) or
                    set(caps) - set(self.caps)):
                raise ValueError('unknown cap')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
                         helper_calls=0, completed_helpers=0,
                         feature_evaluations=0, scale_membership_tests=0,
                         scale_leaves_enumerated=0)
        self.active = 'validation'
        self.rejected = None

    def guard(self, name, requested):
        if requested > self.caps[name]:
            self.rejected = dict(cap=name, requested=requested,
                                 limit=self.caps[name])
            raise PacketLimit(name)

    def charge(self, name, amount):
        assert type(amount) is int and amount >= 0
        self.work[name] = self.work.get(name, 0) + amount
        self.work['bit_work'] += amount
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, amount):
        self.guard('max_payload_bits', self.work['payload_bits'] + amount)
        self.charge('storage_bit_work', amount)
        self.work['payload_bits'] += amount
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'],
                                             self.work['payload_bits'])

    def integer(self, value):
        if type(value) is not int:
            raise ValueError('integer required')
        width = max(1, value.bit_length())
        self.guard('max_integer_bits', width)
        self.charge('validation_bit_work', width + 64)


def helper_proxy(work):
    """Named helper bit charges only; gauges and call counts are excluded."""
    return sum(v for k, v in work.items() if k.endswith('_bit_work_proxy')
               or k.endswith('_bit_proxy'))


def compile_root_packet(N, top_bits, lower_bits, scale, feature, *,
                        scale_window=None, caps=None):
    """Compile/evaluate a complete or interval-clipped diagonal lift packet.

    feature is a canonical modular-interval predicate on lower odd indices.
    Resource exits retain completed helpers and candidate prefixes, without
    claiming a complete packet value. Helper allowances are reserved before
    entering the unchanged bounded root/inverse routines; their observed
    proxies are diagnostic subsets of those charged allowances.
    """
    meter = Meter(caps)
    result = dict(schema=SCHEMA, status=None, value_mod2=None, inputs=None,
                  packet=None, lower_root_certificate=None,
                  helper_records=[], candidates=[], selected_roots=[])
    try:
        for value in (N, top_bits, lower_bits, scale):
            meter.integer(value)
        if not 1 <= lower_bits <= top_bits:
            raise ValueError('require 1 <= lower_bits <= top_bits')
        meter.guard('max_word_bits', top_bits)
        if N <= 0 or N % 2 != 1 or N.bit_length() > top_bits:
            raise ValueError('N must be an odd canonical upper residue')
        if scale <= 0 or scale % 2 != 1 or scale.bit_length() > lower_bits:
            raise ValueError('scale must be an odd canonical lower residue')
        if (type(feature) is not dict or len(feature) != len(FEATURE_FIELDS) or
                set(feature) != set(FEATURE_FIELDS)):
            raise ValueError('invalid feature fields')
        for key in FEATURE_FIELDS:
            meter.integer(feature[key])
        p, a, b, lo, hi = (feature[key] for key in FEATURE_FIELDS)
        if (p <= 0 or p & (p-1) or p.bit_length() > lower_bits or
                not 0 <= a < p or (p > 1 and a % 2 != 1) or
                not 0 <= b < p or not 0 <= lo <= hi <= p):
            raise ValueError('invalid canonical lower feature')
        if scale_window is not None:
            if type(scale_window) not in (list, tuple) or len(scale_window) != 2:
                raise ValueError('scale_window must have two endpoints')
            for value in scale_window:
                meter.integer(value)
            wl, wu = scale_window
            if not 0 <= wl <= wu or wu.bit_length() > top_bits+1:
                raise ValueError('invalid upper scale interval')
        meter.reserve(256*(top_bits+lower_bits+1024))
        meter.charge('parameter_bit_work', 32*(top_bits+lower_bits+128))
        upper_modulus, lower_modulus = 1 << top_bits, 1 << lower_bits
        if scale_window is not None and wu > upper_modulus:
            raise ValueError('scale interval exceeds upper modulus')
        full = scale_window is None or (wl == 0 and wu == upper_modulus)
        result['inputs'] = dict(N=N, top_bits=top_bits, lower_bits=lower_bits,
                                scale=scale, feature=dict(feature),
                                scale_window=None if scale_window is None else [wl, wu])
        result['packet'] = dict(kind='complete' if full else 'interval-clipped',
            seed='canonical lower function extended by zero',
            scale_residue=scale, scale_modulus_bits=lower_bits,
            ambient_scale_count_power_two=top_bits-lower_bits,
            section_support=[0, lower_modulus],
            tensor_factors='section and periodic scale image' if full else None)

        def contains(x):
            meter.active = 'lower-root-membership'
            meter.charge('feature_bit_work', 8*(lower_bits+1)**2)
            meter.work['feature_evaluations'] += 1
            u = (x-1)//2
            return lo <= (a*u+b) % p < hi

        meter.active = 'lower-root-helper'
        allowance = 512*((lower_bits+1)**2+top_bits+1)
        meter.charge('helper_allowance_bit_work', allowance)
        # Membership is separately charged above. This allowance dominates
        # the frozen helper's root/inverse arithmetic and parameter handling.
        helper_work = {}
        record = dict(kind='lower-root', allowance=allowance, work=helper_work,
                      complete=False)
        result['helper_records'].append(record)
        meter.work['helper_calls'] += 1
        # Use explicit dyadic truncation here, so a full packet's k-bit
        # numerator does not enter generic multi-limb remainder at width h.
        lower_N = N & (lower_modulus-1)
        lower = roots.scaled_square_parity(lower_N, lower_bits, scale, contains,
                                           work=helper_work)
        record['complete'] = True
        record['observed_helper_proxy'] = helper_proxy(helper_work)
        meter.work['completed_helpers'] += 1
        assert record['observed_helper_proxy'] <= allowance
        result['lower_root_certificate'] = lower

        for x in lower['selected_roots']:
            if full:
                result['candidates'].append(dict(root=x, accepted=True,
                                                 upper_scale=None))
                result['selected_roots'].append(x)
                continue
            meter.active = 'upper-scale-inverse'
            allowance = 64*(top_bits+1)**2
            meter.charge('helper_allowance_bit_work', allowance)
            inverse_work = {}
            record = dict(kind='upper-inverse', root=x, allowance=allowance,
                          work=inverse_work, complete=False)
            result['helper_records'].append(record)
            meter.work['helper_calls'] += 1
            inverse = roots.inverse_odd_mod_power_two(x, top_bits, work=inverse_work)
            record['complete'] = True
            record['observed_helper_proxy'] = helper_proxy(inverse_work)
            meter.work['completed_helpers'] += 1
            assert record['observed_helper_proxy'] <= allowance
            meter.active = 'upper-scale-membership'
            meter.charge('upper_scale_bit_work', 16*(top_bits+1)**2)
            upper_scale = (N*inverse*inverse) % upper_modulus
            assert upper_scale % lower_modulus == scale
            accepted = wl <= upper_scale < wu
            meter.work['scale_membership_tests'] += 1
            result['candidates'].append(dict(root=x, upper_scale=upper_scale,
                                             accepted=accepted))
            if accepted:
                result['selected_roots'].append(x)

        meter.active = 'output'
        meter.charge('output_bit_work', 32*(top_bits+lower_bits+256))
        result['value_mod2'] = len(result['selected_roots']) % 2
        result['status'] = 'complete'
    except PacketLimit:
        result['status'] = 'resource_limit'
    result['active_operation'] = meter.active
    result['rejected_reservation'] = meter.rejected
    result['work'] = meter.work
    return result
