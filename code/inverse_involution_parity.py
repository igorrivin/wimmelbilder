#!/usr/bin/env python3
"""Parity of inverse rectangles whose target is a scaled source set.

For M=2^bits, odd N and scale u, S a set of units, count pairs with
a in S, b in uS and ab=N modulo M. Its parity is the number of roots
a in S of a^2=N/u modulo M. This does not return the full pair count.
Membership is queried only at the at most four roots. The caller pays
for acquiring its membership descriptor and for each membership query.
"""


def _integer(value, name):
    if type(value) is not int:
        raise ValueError(f"{name} must be an integer")


def _bits(bits):
    _integer(bits, "bits")
    if bits < 0:
        raise ValueError("nonnegative bit width required")


def _tick(work, key, amount=1):
    if work is not None:
        work[key] = work.get(key, 0) + amount


def _observe(work, *values):
    if work is not None:
        work["max_integer_bits"] = max(work.get("max_integer_bits", 0),
                                       *(max(1, value.bit_length()) for value in values))


def inverse_odd_mod_power_two(value, bits, *, work=None):
    """Newton lifting of an odd inverse, with doubling precision.

    Width zero has the one residue zero. All other widths require value
    odd. The bit-work proxy includes truncation, products and subtraction;
    it is not a physical runtime measurement.
    """
    _integer(value, "value")
    _bits(bits)
    if bits and value % 2 != 1:
        raise ValueError("odd unit required")
    _tick(work, "inverse_calls")
    _observe(work, value, bits)
    if bits == 0:
        return 0
    answer, precision = 1, 1
    while precision < bits:
        next_precision = min(bits, 2*precision)
        _tick(work, "inverse_bit_work_proxy", 8*next_precision*next_precision+4*max(1,value.bit_length()))
        mask = (1 << next_precision)-1
        reduced = value & mask
        answer = (answer*(2-reduced*answer)) & mask
        precision = next_precision
        _tick(work, "inverse_newton_steps")
        _observe(work, answer, mask, reduced)
    _tick(work, "inverse_verification_bit_work_proxy", max(1,value.bit_length())*bits)
    assert (value*answer) & ((1 << bits)-1) == 1
    return answer


def odd_square_roots_mod_power_two(target, bits, *, work=None):
    """All roots of a supplied odd target modulo 2^bits, without factoring.

    For bits>=3, roots exist iff target==1 mod8 and there are exactly four.
    Starting at r=1 mod8, a lift from precision k to k+1 changes r by
    0 or 2^(k-1). Its full square is maintained incrementally, giving
    O(bits^2) elementary bit work, rather than recomputing every square.
    """
    _integer(target, "target")
    _bits(bits)
    if bits and target % 2 != 1:
        raise ValueError("odd target required")
    _tick(work, "square_root_calls")
    _tick(work, "root_storage_bit_proxy", bits+1)
    modulus = 1 << bits
    target &= modulus-1
    if bits == 0:
        return (0,)
    if bits == 1:
        return (1,)
    if bits == 2:
        return (1,3) if target == 1 else ()
    if target & 7 != 1:
        return ()
    root, square = 1, 1
    for precision in range(3,bits):
        _tick(work, "root_lift_steps")
        _tick(work, "root_lift_bit_work_proxy", bits+12*precision+12)
        mismatch = ((target >> precision) ^ (square >> precision)) & 1
        if mismatch:
            square += (root << precision)+(1 << (2*precision-2))
            root += 1 << (precision-1)
            _tick(work, "root_lift_changes")
        _observe(work, root, square)
    _tick(work, "root_verification_bit_work_proxy", 8*bits*bits)
    assert square == root*root and (square-target)%modulus == 0
    assert root % 4 == 1 and 0 <= root < modulus//2
    half = modulus//2
    roots = tuple(sorted({root,(-root)%modulus,(root+half)%modulus,(-root+half)%modulus}))
    assert len(roots) == 4
    assert all(value%2 == 1 and value*value%modulus == target for value in roots)
    return roots


def scaled_square_parity(N, bits, scale, contains, *, work=None):
    """Return parity and its fixed-point certificate, not the full count.

    contains is membership in S on canonical unit residues. Target-set
    membership is implicitly membership in scale*S modulo 2^bits.
    Arbitrary supplied predicates are allowed; their acquisition and
    evaluation cost is separate from this root-based arithmetic.
    """
    _integer(N, "N")
    _integer(scale, "scale")
    _bits(bits)
    if bits and (N%2 != 1 or scale%2 != 1):
        raise ValueError("N and scale must be odd units")
    if not callable(contains):
        raise ValueError("membership predicate required")
    _tick(work, "scaled_square_calls")
    modulus = 1 << bits
    _tick(work, "parameter_reduction_bit_proxy", max(1,N.bit_length())+max(1,scale.bit_length())+bits+1)
    N %= modulus
    scale %= modulus
    inverse = inverse_odd_mod_power_two(scale,bits,work=work)
    _tick(work, "target_product_bit_work_proxy", max(1,bits)**2)
    target = N*inverse%modulus
    roots = odd_square_roots_mod_power_two(target,bits,work=work)
    selected = []
    for root in roots:
        _tick(work, "membership_calls")
        value = contains(root)
        if type(value) not in (bool,int) or value not in (0,1):
            raise ValueError("membership must return a Boolean or zero/one integer")
        if value:
            selected.append(root)
    return dict(modulus_bits=bits,scale=scale,target=target,roots=list(roots),
                selected_roots=selected,fixed_point_count=len(selected),value_mod2=len(selected)%2)


def scaled_interval_parity(N, bits, scale, interval, *, work=None):
    """Source S is the unit residues in the supplied half-open interval."""
    _bits(bits)
    if not isinstance(interval,(tuple,list)) or len(interval) != 2:
        raise ValueError("interval pair required")
    lower,upper = interval
    _integer(lower,"lower"); _integer(upper,"upper")
    if not 0 <= lower <= upper <= 1 << bits:
        raise ValueError("interval must lie inside [0,2^bits]")
    def contains(root):
        _tick(work,"membership_bit_work_proxy",2*max(1,bits))
        return lower <= root < upper
    return scaled_square_parity(N,bits,scale,contains,work=work)


def scaled_progression_parity(N, bits, scale, start, step, length, *, work=None):
    """Source S is the units in a finite, non-wrapping integer progression."""
    _bits(bits)
    for name,value in (("start",start),("step",step),("length",length)):
        _integer(value,name)
    if start < 0 or step <= 0 or length < 0 or start > 1 << bits:
        raise ValueError("invalid progression parameters")
    _tick(work,"progression_validation_bit_work_proxy",max(1,step.bit_length())*max(1,length.bit_length())+max(1,bits))
    if length and start+step*(length-1) >= 1 << bits:
        raise ValueError("progression must lie inside [0,2^bits)")
    def contains(root):
        _tick(work,"membership_bit_work_proxy",4*max(1,bits,step.bit_length(),length.bit_length())**2)
        quotient,remainder = divmod(root-start,step)
        return remainder == 0 and 0 <= quotient < length
    return scaled_square_parity(N,bits,scale,contains,work=work)


def scaled_bitmask_parity(N, bits, scale, mask, value, *, work=None):
    """Source S is the unit residues satisfying (a & mask)==value."""
    _bits(bits)
    _integer(mask,"mask"); _integer(value,"value")
    if mask < 0 or value < 0 or mask.bit_length() > bits or value & ~mask:
        raise ValueError("invalid width-bounded mask/value")
    def contains(root):
        _tick(work,"membership_bit_work_proxy",2*max(1,bits))
        return root & mask == value
    return scaled_square_parity(N,bits,scale,contains,work=work)
