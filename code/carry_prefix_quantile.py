#!/usr/bin/env python3
"""Rounded-quadratic rank localization for the exact free-incoming carry pool.

Cost includes the numerical width r and binary lengths of the remaining
integers. The frozen full-range binary unranker remains a separate file.
"""
from math import isqrt
from carry_prefix_pool import OddProgression, count_free_incoming, _label
from carry_interval_counts import _add, _multiply, _divmod, _tick, _observe


def unrank_quantile(progression, r, v, selector, rank, *, work=None):
    if type(rank) is not int or rank < 0:
        raise ValueError("nonnegative integer rank required")
    total = count_free_incoming(progression,r,v,selector,work=work)
    if rank >= total:
        raise ValueError("rank outside the pool")
    M,L,U = _label(r,v,selector,work)
    A,d,n = progression.start,progression.step,progression.length
    width = _add(U,-L,work)
    assert width > 0 and n > 0
    target,_ = _divmod(_multiply(rank,M,work),width,work)
    B = _add(_multiply(2,A,work),-d,work)
    discriminant = _add(_multiply(B,B,work),_multiply(_multiply(8,d,work),target,work),work)
    # A deliberately coarse classical bit bound, not a CPU counter.
    _tick(work,"integer_square_roots")
    _tick(work,"square_root_bit_work_proxy",8*max(1,discriminant.bit_length())**3)
    root = isqrt(discriminant)
    center,_ = _divmod(_add(root,-B,work),_multiply(2,d,work),work)
    center = min(n,center)
    denominator = _multiply(width,A,work)
    radius,_ = _divmod(_add(_multiply(n,M,work),denominator-1,work),denominator,work)
    left,right = max(0,center-radius),min(n,center+radius+1)
    bracket = (left,right)
    assert left < right
    if work is not None:
        work.update(quantile_center=center,quantile_radius=radius,
                    quantile_lower=left,quantile_upper=right,
                    quantile_bracket_length=right-left)
    while left < right:
        _tick(work,"pool_search_steps")
        _tick(work,"pool_search_index_bit_proxy",4*max(1,right.bit_length()))
        middle = (left+right)//2
        prefix = OddProgression(A,d,middle+1)
        if rank < count_free_incoming(prefix,r,v,selector,work=work):
            right = middle
        else:
            left = middle+1
    index = left
    assert bracket[0] <= index < bracket[1]
    before = count_free_incoming(OddProgression(A,d,index),r,v,selector,work=work)
    a = _add(A,_multiply(d,index,work),work)
    endpoint,_ = _divmod(_add(_multiply(a,L,work),_add(M-1,-v,work),work),M,work)
    D = _add(endpoint,_add(rank,-before,work),work)
    b,C = _divmod(_add(_multiply(M,D,work),v,work),a,work)
    assert 0 <= C < a and 0 <= D < a and L <= b < U
    _observe(work,a,b,C,D,rank,total)
    return dict(a=a,incoming=C,outgoing=D,selector=b,
                progression_index=index,rank=rank,total=total)
