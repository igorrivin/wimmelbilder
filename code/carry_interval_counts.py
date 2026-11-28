#!/usr/bin/env python3
"""Exact Euclidean counts for interval masks on supplied-modulus carry maps.

No state table is constructed. The modulus is supplied and is never
factored. Optional work dictionaries count integer operations and simple
classical bit-work upper proxies; they are not CPU or memory measurements.
All intervals are half open. Generic progression counts count indices,
including repeated residues. Guarded carry wrappers require odd a > 0.
"""


def _integer(value, name):
    if type(value) is not int:
        raise ValueError(f"{name} must be an integer")


def _observe(work, *values):
    if work is not None:
        work["max_integer_bits"] = max(work.get("max_integer_bits", 0),
                                       *(max(1, value.bit_length()) for value in values))


def _tick(work, key, amount=1):
    if work is not None:
        work[key] = work.get(key, 0) + amount


def _add(left, right, work):
    _tick(work, "integer_additions")
    _tick(work, "addition_bit_work_proxy", max(1, left.bit_length(), right.bit_length()) + 1)
    answer = left + right
    _observe(work, left, right, answer)
    return answer


def _multiply(left, right, work):
    _tick(work, "integer_multiplications")
    _tick(work, "multiplication_bit_work_proxy", max(1, left.bit_length()) * max(1, right.bit_length()))
    answer = left * right
    _observe(work, left, right, answer)
    return answer


def _divmod(numerator, denominator, work):
    _tick(work, "integer_divisions")
    _tick(work, "division_bit_work_proxy", max(1, numerator.bit_length()) * max(1, denominator.bit_length()))
    quotient, remainder = divmod(numerator, denominator)
    _observe(work, numerator, denominator, quotient, remainder)
    return quotient, remainder


def floor_sum(n, modulus, multiplier, offset, *, work=None):
    """Return sum((multiplier*i + offset)//modulus for 0 <= i < n).

    n >= 0, modulus > 0; multiplier and offset may have either sign.
    Euclidean divmod removes their integer parts. In the reduced case,
    y=multiplier*n+offset, q=y//modulus and t=y%modulus give the exact
    reciprocity F(n,m,A,B)=F(q,A,m,t), until y<m. Positive moduli strictly
    decrease at every reciprocity step.
    """
    for name, value in (("n", n), ("modulus", modulus),
                        ("multiplier", multiplier), ("offset", offset)):
        _integer(value, name)
    if n < 0 or modulus <= 0:
        raise ValueError("n must be nonnegative and modulus positive")
    _tick(work, "floor_sum_calls")
    _observe(work, n, modulus, multiplier, offset)
    answer = 0
    while True:
        _tick(work, "floor_sum_iterations")
        qa, multiplier = _divmod(multiplier, modulus, work)
        qb, offset = _divmod(offset, modulus, work)
        if qa:
            pairs, remainder = _divmod(_multiply(n, _add(n, -1, work), work), 2, work)
            assert remainder == 0
            answer = _add(answer, _multiply(qa, pairs, work), work)
        if qb:
            answer = _add(answer, _multiply(qb, n, work), work)
        height = _add(_multiply(multiplier, n, work), offset, work)
        _tick(work, "integer_comparisons")
        if height < modulus:
            return answer
        n, offset = _divmod(height, modulus, work)
        assert 0 < multiplier < modulus
        modulus, multiplier = multiplier, modulus
        _tick(work, "reciprocity_steps")


def _interval(interval, modulus, name):
    if not isinstance(interval, (tuple, list)) or len(interval) != 2:
        raise ValueError(f"{name} must be a pair")
    lower, upper = interval
    _integer(lower, name + " lower")
    _integer(upper, name + " upper")
    if not 0 <= lower <= upper <= modulus:
        raise ValueError(f"{name} must lie inside [0, modulus]")
    return lower, upper


def count_modular_progression(modulus, multiplier, offset, start, step,
                              length, target, *, work=None):
    """Count indices j < length with (multiplier*(start+step*j)+offset)%m
    in target. The progression itself need not lie in the residue range.

    Signed coefficients and progression values are allowed. Equal
    residues at different indices count separately. No coprimality is
    required. The target is a half-open subinterval of [0, modulus).
    """
    for name, value in (("modulus", modulus), ("multiplier", multiplier),
                        ("offset", offset), ("start", start), ("step", step),
                        ("length", length)):
        _integer(value, name)
    if modulus <= 0 or length < 0:
        raise ValueError("positive modulus and nonnegative length required")
    lower, upper = _interval(target, modulus, "target")
    _tick(work, "modular_progression_calls")
    _, multiplier = _divmod(multiplier, modulus, work)
    _, offset = _divmod(offset, modulus, work)
    _, start = _divmod(start, modulus, work)
    _, step = _divmod(step, modulus, work)
    _, slope = _divmod(_multiply(multiplier, step, work), modulus, work)
    _, intercept = _divmod(_add(_multiply(multiplier, start, work), offset, work), modulus, work)
    left = _add(intercept, _add(modulus, -lower, work), work)
    right = _add(intercept, _add(modulus, -upper, work), work)
    answer = _add(floor_sum(length, modulus, slope, left, work=work),
                  -floor_sum(length, modulus, slope, right, work=work), work)
    assert 0 <= answer <= length
    return answer


def count_modular_interval(modulus, multiplier, offset, domain, target, *, work=None):
    """Count x in domain with (multiplier*x+offset)%modulus in target.

    Both supplied intervals lie inside [0, modulus). Endpoints may equal
    modulus; empty intervals and modulus one are supported.
    """
    _integer(modulus, "modulus")
    if modulus <= 0:
        raise ValueError("positive modulus required")
    lower, upper = _interval(domain, modulus, "domain")
    _tick(work, "modular_interval_calls")
    return count_modular_progression(modulus, multiplier, offset, lower, 1,
                                      upper-lower, target, work=work)


def power_mod(base, exponent, modulus, *, work=None):
    """Metered binary modular powering, including exponent-bit extraction."""
    for name, value in (("base", base), ("exponent", exponent), ("modulus", modulus)):
        _integer(value, name)
    if exponent < 0 or modulus <= 0:
        raise ValueError("nonnegative exponent and positive modulus required")
    _tick(work, "power_mod_calls")
    _, base = _divmod(base, modulus, work)
    _, answer = _divmod(1, modulus, work)
    while exponent:
        _tick(work, "exponent_bit_work_proxy", max(1, exponent.bit_length()))
        if exponent & 1:
            _, answer = _divmod(_multiply(answer, base, work), modulus, work)
            _tick(work, "power_mod_multiplications")
        exponent >>= 1
        if exponent:
            _, base = _divmod(_multiply(base, base, work), modulus, work)
            _tick(work, "power_mod_multiplications")
    return answer


def _carry_label(a, r, v):
    for name, value in (("a", a), ("r", r), ("v", v)):
        _integer(value, name)
    if a <= 0 or a % 2 == 0 or r < 0 or v < 0 or v.bit_length() > r:
        raise ValueError("positive odd a, r >= 0 and 0 <= v < 2^r required")


def count_carry_intervals(a, r, v, incoming, outgoing, *, work=None):
    """Count guarded block pairs 2^r*D+v == C (mod a), C in incoming,
    D in outgoing. Each pair has a unique internal carry trajectory.
    """
    _carry_label(a, r, v)
    _interval(incoming, a, "incoming")
    _interval(outgoing, a, "outgoing")
    _tick(work, "carry_interval_calls")
    multiplier = power_mod(2, r, a, work=work)
    return count_modular_interval(a, multiplier, v, outgoing, incoming, work=work)


def count_state_masks(a, r, v, masks, *, work=None):
    """Sum over the free incoming state with zero, one, or two interval masks.

    A mask is (position, (lower, upper)), with position in [0,r]. All
    unmasked carry states and selectors are private. More than two masks
    are deliberately outside this proven counting interface.
    """
    _carry_label(a, r, v)
    if not isinstance(masks, (tuple, list)) or len(masks) > 2:
        raise ValueError("zero, one, or two masks required")
    checked = []
    for mask in masks:
        if not isinstance(mask, (tuple, list)) or len(mask) != 2:
            raise ValueError("mask must be (position, interval)")
        position, interval = mask
        _integer(position, "position")
        if not 0 <= position <= r:
            raise ValueError("position must lie in [0,r]")
        checked.append((position, _interval(interval, a, "state mask")))
    _tick(work, "state_mask_calls")
    if not checked:
        return a
    if len(checked) == 1:
        return checked[0][1][1] - checked[0][1][0]
    checked.sort()
    (first, left), (last, right) = checked
    if first == last:
        return max(0, min(left[1], right[1]) - max(left[0], right[0]))
    width = last-first
    _tick(work, "label_slice_bit_work_proxy", max(1, v.bit_length()))
    segment = v >> first
    if segment.bit_length() > width:
        _tick(work, "label_slice_bit_work_proxy", width)
        segment &= (1 << width)-1
    return count_carry_intervals(a, width, segment, left, right, work=work)
