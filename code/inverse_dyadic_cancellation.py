#!/usr/bin/env python3
"""Acquire a parity decomposition; residual interval counts remain obligations.

Masks use intervals of odd-residue indices: [l,u) denotes {2j+1:l<=j<u}.
No inverse-chart counter or factorization routine is called.
"""


def xor_intervals(*families):
    events = {}
    for family in families:
        for lower, upper in family:
            if lower < upper:
                events[lower] = events.get(lower, 0) ^ 1
                events[upper] = events.get(upper, 0) ^ 1
    answer = []
    start = None
    for endpoint in sorted(events):
        if events[endpoint]:
            if start is None:
                start = endpoint
            else:
                answer.append((start, endpoint))
                start = None
    assert start is None
    return answer


def clip(interval, lower, upper):
    lo, hi = max(interval[0], lower), min(interval[1], upper)
    return (lo-lower, hi-lower) if lo < hi else (0, 0)


def shifted(interval, amount, size):
    lo, hi = interval
    if lo == hi:
        return []
    start = (lo+amount) % size
    length = hi-lo
    if start+length <= size:
        return [(start, start+length)]
    return [(0, start+length-size), (start, size)]


def cheap_image(interval, bits, kind):
    size = 1 << (bits-1)
    if kind in ('negative', 'negative_half_turn'):
        interval = size-interval[1], size-interval[0]
    if kind in ('half_turn', 'negative_half_turn'):
        return shifted(interval, size//2, size)
    return [interval] if interval[0] < interval[1] else []


def _physical(interval):
    return [2*interval[0], 2*interval[1]]


def decompose_inverse_rectangle(N, bits, incoming, target):
    """Return constant XOR root parities XOR residual rectangle parities.

    Every residual is a cross-half rectangle at its recorded modulus.
    Neither the constant nor the root terms alone are the requested answer.
    Descriptor acquisition has O(bits) records and O(bits**2) bit storage/work
    in a straightforward integer model. Root evaluations are separate.
    """
    if type(N) is not int or N % 2 != 1 or type(bits) is not int or bits < 1:
        raise ValueError('odd integer N and positive integer bits required')
    M = 1 << bits
    for interval in (incoming, target):
        if not isinstance(interval, (tuple, list)) or len(interval) != 2:
            raise ValueError('interval pair required')
        if any(type(value) is not int for value in interval):
            raise ValueError('integer endpoints required')
        if not 0 <= interval[0] <= interval[1] <= M:
            raise ValueError('interval outside modulus')
    source = incoming[0]//2, incoming[1]//2
    destination = target[0]//2, target[1]//2
    pending = [(bits, source, destination, 0)]
    roots, residuals, trace = [], [], []
    constant = 0
    work = dict(nodes=0, splits=0, max_pending=1, root_terms=0,
                residual_rectangles=0, descriptor_bit_proxy=0)
    while pending:
        work['max_pending'] = max(work['max_pending'], len(pending))
        m, left, right, offset = pending.pop()
        size, modulus = 1 << (m-1), 1 << m
        event = dict(id=len(trace), bits=m, depth=bits-m,
                     global_index_block=[offset, offset+size],
                     incoming_indices=list(left), target_indices=list(right))
        trace.append(event)
        work['nodes'] += 1
        work['descriptor_bit_proxy'] += 12*(bits+1)
        if left[0] == left[1] or right[0] == right[1]:
            event.update(decision='empty', contribution=0)
            continue
        if left == (0, size) or right == (0, size):
            other = right if left == (0, size) else left
            parity = (other[1]-other[0]) % 2
            constant ^= parity
            event.update(decision='full_image', contribution=parity)
            continue
        candidates = [('identity', 1), ('negative', modulus-1),
                      ('half_turn', 1+modulus//2),
                      ('negative_half_turn', modulus//2-1)]
        match = next(((kind, scale) for kind, scale in candidates
                      if cheap_image(left, m, kind) == [right]), None)
        if match is not None:
            kind, scale = match
            event.update(decision='matched', kind=kind, root_index=len(roots))
            roots.append(dict(bits=m, scale=scale, source_indices=[list(left)],
                              origin=event['id']))
            work['descriptor_bit_proxy'] += 5*(m+1)
            continue
        assert m >= 2
        half = size//2
        left0, left1 = clip(left, 0, half), clip(left, half, size)
        right0, right1 = clip(right, 0, half), clip(right, half, size)
        A = xor_intervals([left0], [left1])
        B = xor_intervals([right0], [right1])
        difference = xor_intervals(A, B)
        event.update(decision='split', A=[list(x) for x in A],
                     B=[list(x) for x in B], difference=[list(x) for x in difference],
                     root_index=None, residual_indices=[])
        work['splits'] += 1
        if A:
            event['root_index'] = len(roots)
            roots.append(dict(bits=m, scale=1+modulus//2,
                              source_indices=[list(x) for x in A], origin=event['id']))
            work['descriptor_bit_proxy'] += (3+2*len(A))*(m+1)
        for ai in A:
            for di in difference:
                event['residual_indices'].append(len(residuals))
                residuals.append(dict(bits=m, incoming=_physical(ai),
                                      target=[modulus//2+2*di[0], modulus//2+2*di[1]],
                                      origin=event['id']))
                work['descriptor_bit_proxy'] += 6*(m+1)
        # Only the diagonal children recurse; cross-half residuals stay explicit.
        for a, b, child_offset in ((left1, right1, offset+half),
                                   (left0, right0, offset)):
            if a[0] < a[1] and b[0] < b[1]:
                pending.append((m-1, a, b, child_offset))
    work['root_terms'], work['residual_rectangles'] = len(roots), len(residuals)
    work['root_calls'] = 0
    work['stored_interval_endpoints'] = (
        sum(2*len(term['source_indices']) for term in roots)+4*len(residuals))
    # A deliberately loose deterministic model bound for all constant-size
    # endpoint manipulations, sorting, comparisons and record construction.
    # It is not a measured CPU count or a physical Python memory limit.
    work['acquisition_bit_upper_model'] = (
        max(1, abs(N).bit_length())+1024*(bits+1)*(len(trace)+1))
    return dict(schema='inverse-dyadic-decomposition-v1', bits=bits,
                constant_parity=constant, root_terms=roots,
                residual_rectangles=residuals, trace=trace, work=work,
                scope='Exact decomposition only; residual parities remain unevaluated.')
