#!/usr/bin/env python3
"""Exact free-incoming carry pools over an unknown odd multiplicand progression.

The incoming state is summed freely. Its later restriction to zero and
the final multiplication endpoint are not supplied by this pool count.
"""
from dataclasses import dataclass
from carry_interval_counts import floor_sum, _add, _multiply, _divmod, _tick, _observe


@dataclass(frozen=True)
class OddProgression:
    start: int
    step: int
    length: int

    def __post_init__(self):
        if any(type(x) is not int for x in (self.start, self.step, self.length)):
            raise ValueError("integer progression parameters required")
        if self.start <= 0 or self.start % 2 != 1 or self.step <= 0 or self.step % 2 != 0 or self.length < 0:
            raise ValueError("positive odd start, positive even step, and nonnegative length required")


def _label(r, v, selector, work):
    if type(r) is not int or type(v) is not int or r < 0 or v < 0 or v.bit_length() > r:
        raise ValueError("r >= 0 and 0 <= v < 2^r required")
    if not isinstance(selector, (tuple, list)) or len(selector) != 2:
        raise ValueError("selector interval required")
    lower, upper = selector
    if type(lower) is not int or type(upper) is not int:
        raise ValueError("integer selector bounds required")
    _tick(work, "power_two_storage_bits", r+1)
    modulus = 1 << r
    if not 0 <= lower <= upper <= modulus:
        raise ValueError("selector interval outside [0, 2^r)")
    return modulus, lower, upper


def count_free_incoming(progression, r, v, selector, *, work=None):
    """Count (a,C,D,b) with a in progression, C,D<a, M D+v=C+a b,
    and b in the half-open selector interval. All internal paths are unique.
    """
    if not isinstance(progression, OddProgression):
        raise ValueError("OddProgression required")
    modulus, lower, upper = _label(r, v, selector, work)
    _tick(work, "pool_count_calls")
    offset = _add(_add(modulus, -1, work), -v, work)

    def endpoint_sum(endpoint):
        slope = _multiply(progression.step, endpoint, work)
        intercept = _add(_multiply(progression.start, endpoint, work), offset, work)
        return floor_sum(progression.length, modulus, slope, intercept, work=work)

    answer = _add(endpoint_sum(upper), -endpoint_sum(lower), work)
    assert answer >= 0
    return answer


def unrank_free_incoming(progression, r, v, selector, rank, *, work=None):
    """Exact a-then-D ordering. Work is polynomial in binary input lengths.

    A uniform rank supplies a uniform legal trajectory; no rejection on
    the unknown multiplicand or incoming-state value is performed.
    """
    if type(rank) is not int or rank < 0:
        raise ValueError("nonnegative integer rank required")
    total = count_free_incoming(progression, r, v, selector, work=work)
    if rank >= total:
        raise ValueError("rank outside the pool")
    modulus, lower, upper = _label(r, v, selector, work)
    low, high = 0, progression.length
    while low < high:
        _tick(work, "pool_search_steps")
        _tick(work, "pool_search_index_bit_proxy", 4*max(1, high.bit_length()))
        middle = (low+high)//2
        prefix = OddProgression(progression.start, progression.step, middle+1)
        if rank < count_free_incoming(prefix, r, v, selector, work=work):
            high = middle
        else:
            low = middle+1
    index = low
    prefix = OddProgression(progression.start, progression.step, index)
    before = count_free_incoming(prefix, r, v, selector, work=work)
    a = _add(progression.start, _multiply(progression.step, index, work), work)
    endpoint_numerator = _add(_multiply(a, lower, work), _add(modulus-1, -v, work), work)
    endpoint, _ = _divmod(endpoint_numerator, modulus, work)
    D = _add(endpoint, _add(rank, -before, work), work)
    value = _add(_multiply(modulus, D, work), v, work)
    b, C = _divmod(value, a, work)
    assert 0 <= C < a and 0 <= D < a and lower <= b < upper
    _observe(work, a, b, C, D, rank, total)
    return dict(a=a, incoming=C, outgoing=D, selector=b,
                progression_index=index, rank=rank, total=total)
