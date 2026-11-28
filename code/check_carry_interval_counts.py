#!/usr/bin/env python3
"""Literal finite and independent Euclidean checks of carry interval counts."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
from time import perf_counter

import carry_interval_counts as subject

HERE = Path(__file__).resolve().parent


def binding(path):
    path = Path(path).resolve()
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def reference_floor_sum(n, modulus, multiplier, offset):
    """Complementary lattice-level recurrence, independent of producer.

    For reduced A,B, use h=floor((A*(n-1)+B)/m) and
    F(n,m,A,B)=n*h-F(h,A,m,m-B+A-1). The sign alternates; there is
    no producer call, shared reciprocal implementation, or recursion limit.
    """
    answer, sign = 0, 1
    while n:
        qa, multiplier = divmod(multiplier, modulus)
        qb, offset = divmod(offset, modulus)
        answer += sign * (qa*n*(n-1)//2 + qb*n)
        if multiplier == 0:
            break
        height = (multiplier*(n-1)+offset)//modulus
        if height == 0:
            break
        answer += sign*n*height
        n, modulus, multiplier, offset = height, multiplier, modulus, modulus-offset+multiplier-1
        sign = -sign
    return answer


def reference_residue_count(m, a, b, start, step, length, target):
    lower, upper = target
    slope, intercept = a*step, a*start+b
    return (reference_floor_sum(length,m,slope,intercept+m-lower)
            -reference_floor_sum(length,m,slope,intercept+m-upper))


def trajectories(a, r, v):
    result = []
    for initial in range(a):
        states, selectors = [initial], []
        for j in range(r):
            digit = (v >> j) & 1
            selector = (states[-1]+digit) & 1
            outgoing = (states[-1]+selector*a-digit)//2
            assert 0 <= outgoing < a
            assert 2*outgoing+digit == states[-1]+selector*a
            states.append(outgoing)
            selectors.append(selector)
        quotient = sum(bit << j for j,bit in enumerate(selectors))
        assert (1 << r)*states[-1]+v == initial+a*quotient
        result.append(states)
    for position in range(r+1):
        assert sorted(states[position] for states in result) == list(range(a))
    return result


def intervals(m):
    return [(lo,hi) for lo in range(m+1) for hi in range(lo,m+1)]


def small_controls():
    counts = Counter()
    for n,m,a,b in product(range(13),range(1,13),range(-18,19),range(-18,19)):
        literal = sum((a*i+b)//m for i in range(n))
        assert reference_floor_sum(n,m,a,b) == literal
        assert subject.floor_sum(n,m,a,b) == literal
        counts['signed_floor_sum_calls'] += 1
        counts['literal_floor_terms'] += n
    for m in range(1,9):
        ranges = intervals(m)
        for a,b in product(range(m), repeat=2):
            residues = [(a*i+b)%m for i in range(m)]
            for domain,target in product(ranges, repeat=2):
                lo,hi = domain; lower,upper = target
                literal = sum(lower <= residues[i] < upper for i in range(lo,hi))
                assert subject.count_modular_interval(m,a,b,domain,target) == literal
                counts['exhaustive_interval_calls'] += 1
                counts['literal_interval_terms'] += hi-lo
    rng = random.Random(314159265)
    for _ in range(4096):
        m = rng.randrange(1,258)
        a,b,start,step = [rng.randrange(-4096,4097) for _ in range(4)]
        length = rng.randrange(257)
        lo,hi = sorted([rng.randrange(m+1),rng.randrange(m+1)])
        literal = sum(lo <= (a*(start+step*j)+b)%m < hi for j in range(length))
        assert subject.count_modular_progression(m,a,b,start,step,length,(lo,hi)) == literal
        assert reference_residue_count(m,a,b,start,step,length,(lo,hi)) == literal
        counts['signed_progression_calls'] += 1
        counts['literal_progression_terms'] += length
    for a in range(1,16,2):
        ranges = intervals(a)
        for r in range(7):
            for v in range(1 << r):
                paths = trajectories(a,r,v)
                counts['literal_carry_trajectories'] += len(paths)
                counts['literal_carry_steps'] += len(paths)*r
                assert subject.count_state_masks(a,r,v,[]) == a
                counts['state_mask_calls'] += 1
                for position in range(r+1):
                    interval = rng.choice(ranges)
                    literal = sum(interval[0] <= path[position] < interval[1] for path in paths)
                    assert subject.count_state_masks(a,r,v,[(position,interval)]) == literal
                    counts['state_mask_calls'] += 1
                for first in range(r+1):
                    for last in range(first,r+1):
                        left,right = rng.choice(ranges),rng.choice(ranges)
                        masks = [(first,left),(last,right)]
                        if rng.randrange(2): masks.reverse()
                        literal = sum(all(interval[0] <= path[position] < interval[1] for position,interval in masks) for path in paths)
                        assert subject.count_state_masks(a,r,v,masks) == literal
                        counts['state_mask_calls'] += 1
                        counts['literal_two_mask_paths'] += len(paths)
                for _ in range(4):
                    incoming,outgoing = rng.choice(ranges),rng.choice(ranges)
                    literal = sum(incoming[0] <= path[0] < incoming[1]
                                  and outgoing[0] <= path[-1] < outgoing[1] for path in paths)
                    assert subject.count_carry_intervals(a,r,v,incoming,outgoing) == literal
                    counts['carry_endpoint_interval_calls'] += 1
                counts['carry_labels'] += 1
    for _ in range(4096):
        modulus = rng.randrange(1,4097)
        base = rng.randrange(-8192,8193)
        exponent = rng.randrange(1025)
        assert subject.power_mod(base,exponent,modulus) == pow(base,exponent,modulus)
        counts['power_mod_calls'] += 1
    malformed = [
        lambda:subject.floor_sum(-1,3,2,1),lambda:subject.floor_sum(1,0,2,1),
        lambda:subject.floor_sum(True,3,2,1),lambda:subject.floor_sum(1,3,2.0,1),
        lambda:subject.count_modular_interval(3,1,0,(-1,2),(0,3)),
        lambda:subject.count_modular_interval(3,1,0,(0,4),(0,3)),
        lambda:subject.count_modular_interval(3,1,0,(2,1),(0,3)),
        lambda:subject.count_modular_progression(3,1,0,0,1,-1,(0,3)),
        lambda:subject.count_carry_intervals(2,1,0,(0,2),(0,2)),
        lambda:subject.count_carry_intervals(3,-1,0,(0,3),(0,3)),
        lambda:subject.count_carry_intervals(3,1,2,(0,3),(0,3)),
        lambda:subject.count_state_masks(3,1,0,[(0,(0,3))]*3),
        lambda:subject.count_state_masks(3,1,0,[(2,(0,3))]),
        lambda:subject.count_state_masks(3,1,0,[(True,(0,3))]),
        lambda:subject.power_mod(2,-1,3),lambda:subject.power_mod(2,1,0),
    ]
    for call in malformed:
        try:call()
        except ValueError:pass
        else:raise AssertionError('malformed input accepted')
    counts['malformed_calls'] = len(malformed)
    return dict(counts)


def fibonacci_pair(width):
    previous,current = 1,1
    answer = None
    while current.bit_length() <= width:
        if current.bit_length() == width:
            answer = previous,current
        previous,current = current,previous+current
    assert answer is not None
    return answer


def large_inputs():
    result = []
    for width in (2048,4096):
        previous,fibonacci = fibonacci_pair(width)
        for recipe,modulus,slope in (
            ('power_minus_159',(1<<width)-159,3),
            ('high_bit_plus_one',(1<<(width-1))+1,5),
            ('last_fibonacci',fibonacci,previous),
        ):
            assert modulus.bit_length() == width
            carry_modulus = modulus if modulus & 1 else modulus+1
            assert carry_modulus.bit_length() == width and carry_modulus & 1
            result.append(dict(width=width,recipe=recipe,modulus=modulus,carry_modulus=carry_modulus,slope=slope,
                offset=-(modulus//3)-17,domain=[modulus//7,6*modulus//7],
                target=[modulus//5,4*modulus//5],block_length=width+37,
                digits=(1 << (width+36))+(1 << (width//2))+19))
    return result


def large_controls(inputs):
    records = []
    for row in inputs:
        a,A,b = row['modulus'],row['slope'],row['offset']
        domain,target = row['domain'],row['target']
        work,checks = {},Counter()
        started = perf_counter()
        answer = subject.count_modular_interval(a,A,b,domain,target,work=work)
        reference = reference_residue_count(a,A,b,domain[0],1,domain[1]-domain[0],target)
        assert answer == reference
        checks['interval_calls'] += 1
        # Complement and interval splitting count all actual queried indices.
        outside = (subject.count_modular_interval(a,A,b,domain,(0,target[0]),work=work)
                   +subject.count_modular_interval(a,A,b,domain,(target[1],a),work=work))
        assert answer+outside == domain[1]-domain[0]
        mid = (domain[0]+domain[1])//2
        assert (subject.count_modular_interval(a,A,b,(domain[0],mid),target,work=work)
                +subject.count_modular_interval(a,A,b,(mid,domain[1]),target,work=work)) == answer
        checks['interval_calls'] += 4
        # The Fibonacci pair is coprime by construction, supplying an exact
        # independent full-cycle oracle and a long Euclidean descent.
        floor_work = {}
        if row['recipe'] == 'last_fibonacci':
            observed = subject.floor_sum(a,a,A,b,work=floor_work)
            assert observed == (A-1)*(a-1)//2+b
            assert observed == reference_floor_sum(a,a,A,b)
            assert subject.count_modular_interval(a,A,b,(0,a),target,work=work) == target[1]-target[0]
            checks['floor_sum_calls'] += 1
            checks['interval_calls'] += 1
        generic_modulus = a
        a = row['carry_modulus']
        r,v = row['block_length'],row['digits']
        multiplier = pow(2,r,a)
        carry = subject.count_carry_intervals(a,r,v,target,domain,work=work)
        assert carry == reference_residue_count(a,multiplier,v,domain[0],1,domain[1]-domain[0],target)
        assert subject.count_carry_intervals(a,r,v,target,(0,a),work=work) == target[1]-target[0]
        assert subject.count_carry_intervals(a,r,v,(0,a),domain,work=work) == domain[1]-domain[0]
        checks['carry_interval_calls'] += 3
        masks = [(17,target),(r-11,domain)]
        masked = subject.count_state_masks(a,r,v,masks,work=work)
        gap = r-28
        segment = (v >> 17) & ((1 << gap)-1)
        expected = reference_residue_count(a,pow(2,gap,a),segment,domain[0],1,domain[1]-domain[0],target)
        assert masked == expected
        checks['state_mask_calls'] += 1
        # Negative steps and a length larger than the modulus count repeated
        # progression indices, not a deduplicated residue set.
        progression = subject.count_modular_progression(generic_modulus,-A,b,generic_modulus+29,-7,2*generic_modulus+31,target,work=work)
        assert progression == reference_residue_count(generic_modulus,-A,b,generic_modulus+29,-7,2*generic_modulus+31,target)
        checks['progression_calls'] += 1
        for ledger in (work,floor_work):
            if ledger:
                assert ledger['floor_sum_iterations'] == ledger['reciprocity_steps']+ledger['floor_sum_calls']
                assert ledger['reciprocity_steps'] <= 2*a.bit_length()*ledger['floor_sum_calls']
        records.append(dict(input=row,interval_count=answer,carry_count=carry,two_mask_count=masked,
                            progression_count=progression,checks=dict(checks),work=work,
                            fibonacci_floor_work=floor_work,elapsed_seconds=perf_counter()-started))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/carry-interval-counts-controls.json')
    parser.add_argument('--declaration',type=Path,default=HERE/'results/carry-interval-counts-declaration.json')
    args = parser.parse_args()
    before = dict(producer=binding(Path(subject.__file__)),checker=binding(Path(__file__)))
    declared = dict(schema='carry-interval-counts-declaration-v1',bindings=before,
                    fixed_large_inputs=large_inputs(),
                    scope='Supplied positive generic moduli and odd carry moduli/block labels; no factor finding or unknown-modulus sum.',
                    large_reference='Independent complementary Euclidean recurrence, exact full-cycle identities, and interval partitions; no large state enumeration.')
    args.declaration.write_text(json.dumps(declared,indent=2,sort_keys=True)+'\n')
    started = perf_counter()
    small = small_controls()
    print(json.dumps(dict(small_controls_passed=True,counts=small)),flush=True)
    large = large_controls(declared['fixed_large_inputs'])
    assert before == dict(producer=binding(Path(subject.__file__)),checker=binding(Path(__file__)))
    result = dict(schema='carry-interval-counts-controls-v1',declaration=declared,
                  declaration_binding=binding(args.declaration),small_controls=small,large_controls=large,
                  elapsed_seconds=perf_counter()-started,all_passed=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,large=[dict(width=r['input']['width'],recipe=r['input']['recipe'],
        seconds=r['elapsed_seconds'],reciprocity_steps=r['work'].get('reciprocity_steps',0),
        fibonacci_reciprocity_steps=r['fibonacci_floor_work'].get('reciprocity_steps',0)) for r in large])),flush=True)


if __name__ == '__main__':
    main()
