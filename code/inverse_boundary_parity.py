#!/usr/bin/env python3
"""Exact inverse-interval PARITY via acquired symmetric-difference masks.

The result is not the natural pair count. A resource exit has no parity.
Scale one uses direct interval differences; other scales use charged
modular-affine prefix counts to acquire and unrank every boundary word.
"""

from carry_interval_counts import count_modular_progression
from inverse_involution_parity import (inverse_odd_mod_power_two,
                                       odd_square_roots_mod_power_two)


DEFAULT_CAPS = {"max_word_bits": 4096, "max_input_bits": 8192,
                "max_boundary": 4096, "max_prefix_counts": 100000,
                "max_bit_work": 2000000000}


class Limit(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps) - set(self.caps):
                raise ValueError("unknown caps")
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError("nonnegative integer caps required")
        self.work = {"bit_work": 0, "prefix_counts": 0, "boundary_words": 0,
                     "rank_search_steps": 0, "max_integer_bits": 0}

    def charge(self, amount):
        self.work["bit_work"] += amount
        if self.work["bit_work"] > self.caps["max_bit_work"]:
            raise Limit("max_bit_work")

    def op(self, *values, quadratic=False):
        width = max(1, *(abs(v).bit_length() for v in values))
        self.work["max_integer_bits"] = max(self.work["max_integer_bits"], width)
        self.charge(width * width if quadratic else width)


class PrimitiveWork(dict):
    def __init__(self, meter):
        super().__init__()
        self.meter = meter

    def __setitem__(self, key, value):
        amount = value - self.get(key, 0) if key.endswith(("work_proxy", "bit_proxy")) else 1
        self.meter.charge(max(1, amount))
        super().__setitem__(key, value)


def _integer(value, name):
    if type(value) is not int:
        raise ValueError(name + " must be an integer")


def _odd_segment(interval, meter):
    lo, hi = interval
    meter.op(lo, hi)
    first = lo | 1
    return first, max(0, (hi - first + 1) // 2)


def _difference(interval, removed):
    lo, hi = interval
    lower, upper = removed
    cut_lo, cut_hi = max(lo, lower), min(hi, upper)
    if cut_lo >= cut_hi:
        return [interval] if lo < hi else []
    return [(a, b) for a, b in ((lo, cut_lo), (cut_hi, hi)) if a < b]


def inverse_boundary_parity(N, m, incoming, target, *, scale=1, caps=None):
    meter = Meter(caps)
    primitive = PrimitiveWork(meter)
    descriptor = {}
    trace = []
    active = None
    stage = "preflight"
    roots = selected = []
    try:
        for name, value in (("N", N), ("m", m), ("scale", scale)):
            _integer(value, name)
        if m < 1 or N % 2 != 1 or scale % 2 != 1:
            raise ValueError("positive width and odd N/scale required")
        if m > meter.caps["max_word_bits"]:
            raise Limit("max_word_bits")
        for value in (N, scale):
            if abs(value).bit_length() > meter.caps["max_input_bits"]:
                raise Limit("max_input_bits")
            meter.charge(max(1, abs(value).bit_length()))
        meter.charge(m)
        modulus = 1 << m
        intervals = []
        for label, interval in (("incoming", incoming), ("target", target)):
            if not isinstance(interval, (tuple, list)) or len(interval) != 2:
                raise ValueError(label + " must be a pair")
            lo, hi = interval
            for endpoint in (lo, hi):
                _integer(endpoint, label)
                if abs(endpoint).bit_length() > meter.caps["max_input_bits"]:
                    raise Limit("max_input_bits")
                meter.charge(max(1, abs(endpoint).bit_length()))
            if not 0 <= lo <= hi <= modulus:
                raise ValueError(label + " must lie in [0,2**m]")
            intervals.append((lo, hi))
        incoming, target = intervals
        meter.op(N, scale, modulus, quadratic=True)
        N, scale = N % modulus, scale % modulus
        a_first, a_length = _odd_segment(incoming, meter)
        b_first, b_length = _odd_segment(target, meter)
        descriptor.update(modulus_bits=m, N=N, scale=scale,
                          incoming=list(incoming), target=list(target),
                          incoming_size=a_length, target_size=b_length)

        def intersection_prefix(first, length, multiplier, interval):
            if meter.work["prefix_counts"] >= meter.caps["max_prefix_counts"]:
                raise Limit("max_prefix_counts")
            meter.work["prefix_counts"] += 1
            meter.charge(6 * (m + 1))
            return count_modular_progression(modulus, multiplier, 0, first, 2,
                                              length, interval, work=primitive)

        stage = "boundary_acquisition"
        if scale == 1:
            middle = (max(incoming[0], target[0]), min(incoming[1], target[1]))
            _, common = _odd_segment(middle, meter)
            method = "direct_interval_difference"
        else:
            common = intersection_prefix(a_first, a_length, scale, target)
            method = "floor_sum_prefix_unrank"
        count_A, count_B = a_length - common, b_length - common
        boundary = count_A + count_B
        meter.op(a_length, b_length, common)
        descriptor.update(intersection_size=common, A_size=count_A, B_size=count_B,
                          boundary_size=boundary, method=method)
        if boundary > meter.caps["max_boundary"]:
            raise Limit("max_boundary")
        stage = "inverse_and_roots"
        inverse_scale = 1 if scale == 1 else inverse_odd_mod_power_two(scale, m, work=primitive)
        meter.op(N, inverse_scale, quadratic=True)
        root_target = N * inverse_scale % modulus
        descriptor.update(inverse_scale=inverse_scale, root_target=root_target)
        roots = list(odd_square_roots_mod_power_two(root_target, m, work=primitive))

        def in_I(word):
            meter.charge(2 * (m + 1))
            return incoming[0] <= word < incoming[1]

        def in_T(word):
            meter.op(scale, word, quadratic=True)
            mapped = scale * word % modulus
            meter.charge(2 * (m + 1))
            return target[0] <= mapped < target[1]

        selected = [word for word in roots if in_I(word) and in_T(word)]
        parity = len(selected) % 2
        descriptor.update(roots=roots, selected_roots=selected)

        def direct_words(kind):
            source, removed = (incoming, target) if kind == "A" else (target, incoming)
            meter.charge(12 * (m + 1))
            for segment in _difference(source, removed):
                first, length = _odd_segment(segment, meter)
                for offset in range(length):
                    meter.charge(3 * (m + 1))
                    yield first + 2 * offset

        def general_words(kind, size):
            if kind == "A":
                first, length, multiplier, interval = a_first, a_length, scale, target
            else:
                first, length, multiplier, interval = b_first, b_length, inverse_scale, incoming
            for rank in range(size):
                lo, hi = 0, length
                while hi - lo > 1:
                    meter.charge(4 * (m + 1))
                    middle = (lo + hi) // 2
                    excluded = middle - intersection_prefix(first, middle, multiplier, interval)
                    meter.work["rank_search_steps"] += 1
                    if excluded > rank:
                        hi = middle
                    else:
                        lo = middle
                meter.op(first, lo)
                word = first + 2 * lo
                if kind == "B":
                    meter.op(inverse_scale, word, quadratic=True)
                    word = inverse_scale * word % modulus
                yield word

        stage = "boundary_enumeration"
        for kind, size in (("A", count_A), ("B", count_B)):
            words = direct_words(kind) if scale == 1 else general_words(kind, size)
            produced = 0
            for word in words:
                active = {"kind": kind, "rank": produced, "word": word,
                          "status": "incomplete"}
                meter.charge(8 * (m + 1))  # retained witness payload and bookkeeping
                inverse_word = inverse_odd_mod_power_two(word, m, work=primitive)
                meter.op(root_target, inverse_word, quadratic=True)
                image = root_target * inverse_word % modulus
                if kind == "A":
                    assert in_I(word) and not in_T(word)
                    contributes = in_T(image)
                else:
                    assert in_T(word) and not in_I(word)
                    contributes = in_I(image) and in_T(image)
                parity ^= int(contributes)
                meter.work["boundary_words"] += 1
                active.update(status="complete", image=image, contributes=bool(contributes))
                trace.append(active)
                produced += 1
            assert produced == size
        assert meter.work["boundary_words"] == boundary
        return {"status": "complete", "value_mod2": parity, "descriptor": descriptor,
                "work": meter.work, "primitive_work": dict(primitive),
                "caps": meter.caps, "boundary_trace": trace}
    except Limit as exc:
        return {"status": "resource_limit", "reason": str(exc), "stage": stage,
                "descriptor": descriptor, "work": meter.work,
                "primitive_work": dict(primitive), "caps": meter.caps,
                "boundary_trace": trace, "active_word": active}
