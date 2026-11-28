#!/usr/bin/env python3
"""Exact symbolic geometric cost profiles for even translated dyadic origins.

No origin sampling, interpolation, inverse evaluation, or factor search.
Odd-residue indices j denote the physical unit 2*j+1. A residual ordinary
rectangle contributes 1+min(chart leaf bound, four affine-mask distances).
"""
from dataclasses import dataclass, field


DEFAULT_CAPS = dict(max_bits=8192, max_executions=200000, max_cells=100000,
                    max_symbolic_operations=20000000)


class Split(Exception):
    def __init__(self, point):
        self.point = point


class Limit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps)-set(self.caps):
                raise ValueError('unknown caps')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('nonnegative integer caps required')
        self.work = dict(symbolic_executions=0, symbolic_operations=0,
                         affine_operations=0, comparisons=0, divisions=0,
                         parameter_splits=0, raw_cells=0, merged_cells=0,
                         bit_work_proxy=0, max_integer_bits=0,
                         numerical_origin_evaluations=0, inverse_calls=0,
                         root_calls=0, residual_calls=0)

    def tick(self, kind, *values, quadratic=False):
        self.work[kind] += 1
        self.work['symbolic_operations'] += 1
        width = max(1, *(abs(value).bit_length() for value in values))
        self.work['max_integer_bits'] = max(self.work['max_integer_bits'], width)
        self.work['bit_work_proxy'] += width*width if quadratic else width
        if self.work['symbolic_operations'] > self.caps['max_symbolic_operations']:
            raise Limit('max_symbolic_operations')


@dataclass(frozen=True)
class Affine:
    slope: int
    intercept: int
    meter: Meter = field(compare=False, repr=False)

    def pair(self, other):
        return other if isinstance(other, Affine) else Affine(0, other, self.meter)

    def __add__(self, other):
        other = self.pair(other)
        self.meter.tick('affine_operations', self.slope, self.intercept,
                        other.slope, other.intercept)
        return Affine(self.slope+other.slope, self.intercept+other.intercept, self.meter)

    __radd__ = __add__

    def __neg__(self):
        self.meter.tick('affine_operations', self.slope, self.intercept)
        return Affine(-self.slope, -self.intercept, self.meter)

    def __sub__(self, other):
        return self + (-self.pair(other))

    def __rsub__(self, other):
        return self.pair(other) + (-self)

    def __mul__(self, scalar):
        if type(scalar) is not int:
            raise TypeError('symbolic multiplication must have a constant factor')
        self.meter.tick('affine_operations', self.slope, self.intercept, scalar,
                        quadratic=True)
        return Affine(self.slope*scalar, self.intercept*scalar, self.meter)

    __rmul__ = __mul__


class Context:
    def __init__(self, lo, hi, meter):
        self.lo, self.hi, self.meter = lo, hi, meter

    def value(self, value):
        return value if isinstance(value, Affine) else Affine(0, value, self.meter)

    def lt(self, left, right):
        difference = self.value(left)-right
        a, b = difference.slope, difference.intercept
        self.meter.tick('comparisons', a, b, self.lo, self.hi, quadratic=True)
        first, last = a*self.lo+b, a*(self.hi-1)+b
        if first < 0 and last < 0:
            return True
        if first >= 0 and last >= 0:
            return False
        if a > 0:
            cut = -(b//a)  # ceil(-b/a), using integer division only
        else:
            cut = b//(-a)+1
        assert self.lo < cut < self.hi
        raise Split(cut)

    def eq(self, left, right):
        return not self.lt(left, right) and not self.lt(right, left)

    def le(self, left, right):
        return not self.lt(right, left)

    def minimum(self, *values):
        answer = self.value(values[0])
        for value in values[1:]:
            if self.lt(value, answer):
                answer = self.value(value)
        return answer

    def maximum(self, *values):
        answer = self.value(values[0])
        for value in values[1:]:
            if self.lt(answer, value):
                answer = self.value(value)
        return answer

    def floor_div(self, value, denominator):
        value = self.value(value); a, b = value.slope, value.intercept
        self.meter.tick('divisions', a, b, denominator, self.lo, self.hi, quadratic=True)
        first = (a*self.lo+b)//denominator
        last = (a*(self.hi-1)+b)//denominator
        if first == last:
            return self.value(first)
        if a > 0:
            cut = -((b-denominator*(first+1))//a)
        else:
            cut = (b-denominator*first)//(-a)+1
        assert self.lo < cut < self.hi
        raise Split(cut)

    def modulo(self, value, modulus):
        value = self.value(value)
        return value-self.floor_div(value, modulus)*modulus

    def sorted_unique(self, values):
        result = []
        for value in values:
            value = self.value(value)
            at = 0
            while at < len(result) and self.lt(result[at], value):
                at += 1
            if at == len(result) or not self.eq(result[at], value):
                result.insert(at, value)
        return result


def _shifted(interval, amount, size, ctx):
    lower, upper = interval
    if not ctx.lt(lower, upper):
        return []
    start = ctx.modulo(lower+amount, size)
    end = start+upper-lower
    if ctx.le(end, size):
        return [(start, end)]
    return [(ctx.value(0), end-size), (start, ctx.value(size))]


def _intersection(mask, lower, upper, ctx):
    answer = []
    for a, b in mask:
        left, right = ctx.maximum(a, lower), ctx.minimum(b, upper)
        if ctx.lt(left, right):
            answer.append((left-lower, right-lower))
    return answer


def _size(mask, ctx):
    return sum((b-a for a, b in mask), ctx.value(0))


def _xor(*families, ctx):
    intervals = [pair for family in families for pair in family]
    endpoints = ctx.sorted_unique([value for pair in intervals for value in pair])
    result = []
    for left, right in zip(endpoints, endpoints[1:]):
        parity = sum(ctx.le(a, left) and ctx.le(right, b) for a, b in intervals) % 2
        if parity:
            if result and ctx.eq(result[-1][1], left):
                result[-1] = result[-1][0], right
            else:
                result.append((left, right))
    return result


def _image(interval, kind, size, ctx):
    a, b = interval
    if kind in ('negative', 'negative_half_turn'):
        a, b = size-b, size-a
    if kind in ('half_turn', 'negative_half_turn'):
        return _shifted((a,b), ctx.value(size//2), size, ctx)
    return [(a,b)]


def _rectangle_score(left, right, r, ctx):
    size = 1 << r
    ls, lt = left[1]-left[0], right[1]-right[0]
    candidates = [ctx.value(1 << (r//2)), ls, lt]
    for kind in ('identity', 'negative', 'half_turn', 'negative_half_turn'):
        overlap = ctx.value(0)
        for a,b in _image(right,kind,size,ctx):
            overlap += ctx.maximum(0,ctx.minimum(left[1],b)-ctx.maximum(left[0],a))
        candidates.append(ls+lt-2*overlap)
    return 1+ctx.minimum(*candidates)


def _level_program(bits, incoming, target, r, ctx):
    Q, q = 1 << (bits-1), 1 << r
    I, J = tuple(x//2 for x in incoming), tuple(x//2 for x in target)
    if I[0] == I[1] or J[0] == J[1] or I == (0,Q) or J == (0,Q):
        return ctx.value(0)
    w = Affine(1,0,ctx.meter)
    S = _shifted(tuple(ctx.value(x) for x in I), -w, Q, ctx)
    T = _shifted(tuple(ctx.value(x) for x in J), -w, Q, ctx)
    blocks = []
    for endpoint in I:
        shifted = ctx.modulo(ctx.value(endpoint)-w,Q)
        if not ctx.eq(ctx.modulo(shifted,q),0):
            blocks.append(ctx.floor_div(shifted,q)*q)
    answer = ctx.value(0)
    for lower in ctx.sorted_unique(blocks):
        source = _intersection(S,lower,lower+q,ctx)
        destination = _intersection(T,lower,lower+q,ctx)
        ls, lt = _size(source,ctx), _size(destination,ctx)
        if ctx.eq(ls,0) or ctx.eq(lt,0) or ctx.eq(ls,q) or ctx.eq(lt,q):
            continue
        h = q//2
        A = _xor(_intersection(source,0,h,ctx),_intersection(source,h,q,ctx),ctx=ctx)
        B = _xor(_intersection(destination,0,h,ctx),_intersection(destination,h,q,ctx),ctx=ctx)
        D = _xor(A,B,ctx=ctx)
        for ai in A:
            left = _shifted(ai,w,q,ctx)
            for di in D:
                right = _shifted((h+di[0],h+di[1]),w,q,ctx)
                for x in left:
                    for y in right:
                        answer += _rectangle_score(x,y,r,ctx)
    return answer


def _validate(bits, incoming, target, r):
    if type(bits) is not int or bits < 2 or type(r) is not int or not 1 <= r < bits:
        raise ValueError('bits>=2 and 1<=r<bits required')
    M = 1 << bits
    for interval in (incoming,target):
        if not isinstance(interval,(tuple,list)) or len(interval)!=2:
            raise ValueError('interval pair required')
        if any(type(value) is not int for value in interval):
            raise ValueError('integer endpoints required')
        if not 0 <= interval[0] <= interval[1] <= M:
            raise ValueError('interval outside modulus')


def acquire_level(bits, incoming, target, r, *, caps=None):
    """Acquire exact h_r cells on 0<=w<2**r, without evaluating an origin."""
    meter = Meter(caps);cells=[];pending=[];cuts=[]
    try:
        if type(bits) is not int or bits < 2:
            raise ValueError('bits>=2 required')
        if bits > meter.caps['max_bits']:
            raise Limit('max_bits')
        _validate(bits,incoming,target,r)
        pending=[(0,1<<r)]
        while pending:
            if meter.work['symbolic_executions'] >= meter.caps['max_executions']:
                raise Limit('max_executions')
            lo,hi=pending.pop();meter.work['symbolic_executions']+=1
            try:
                answer=_level_program(bits,incoming,target,r,Context(lo,hi,meter))
            except Split as split:
                cut=split.point;meter.work['parameter_splits']+=1;cuts.append(cut)
                pending.append((cut,hi));pending.append((lo,cut));continue
            if meter.work['raw_cells'] >= meter.caps['max_cells']:
                raise Limit('max_cells')
            meter.work['raw_cells']+=1
            assert min(answer.slope*lo+answer.intercept,answer.slope*(hi-1)+answer.intercept)>=0
            if cells and cells[-1]['hi']==lo and (cells[-1]['slope'],cells[-1]['intercept'])==(answer.slope,answer.intercept):
                cells[-1]['hi']=hi
            else:
                cells.append(dict(lo=lo,hi=hi,slope=answer.slope,intercept=answer.intercept))
        meter.work['merged_cells']=len(cells)
        return dict(status='complete',r=r,cells=cells,work=meter.work,caps=meter.caps,
                    parameter_cuts=sorted(cuts))
    except Limit as exc:
        return dict(status='resource_limit',reason=str(exc),r=r,work=meter.work,
                    caps=meter.caps,pending_intervals=[list(x) for x in pending],
                    acquired_cells=cells,parameter_cuts=sorted(cuts))


def acquire_profile(bits, incoming, target, *, caps=None):
    """Return levels[r-1] for the score sum h_r(w mod 2**r)."""
    if type(bits) is not int or bits < 2:
        raise ValueError('bits>=2 required')
    levels=[];records=[]
    for r in range(1,bits):
        result=acquire_level(bits,incoming,target,r,caps=caps);records.append(result)
        if result['status']!='complete':
            return dict(status='resource_limit',reason=result['reason'],bits=bits,
                        completed_levels=levels,records=records)
        levels.append(result['cells'])
    return dict(status='complete',bits=bits,levels=levels,records=records,
                scope='Exact additive geometric score; no residual counts or factor answer.')
