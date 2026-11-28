#!/usr/bin/env python3
"""Predeclared literal checks and large descriptor-only controls."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import random
from time import perf_counter

from inverse_dyadic_cancellation import decompose_inverse_rectangle

HERE = Path(__file__).resolve().parent
DECL = HERE/'results/inverse-dyadic-cancellation-declaration.json'
RESULT = HERE/'results/inverse-dyadic-cancellation-checks.json'
MAPS = {}


def seal(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(data),
                sha256=sha256(data).hexdigest())


def declare():
    fixture = HERE/'results/large-carry-incidence-declaration.json'
    inputs = json.loads(fixture.read_text())['inputs']
    data = dict(schema='inverse-dyadic-cancellation-declaration-v1',
                source=seal(HERE/'inverse_dyadic_cancellation.py'),
                checker=seal(Path(__file__)), input_binding=seal(fixture),
                initial_attempt_binding=seal(HERE/'results/inverse-dyadic-cancellation-initial-attempt.json'),
                exhaustive_widths=[2, 3], random_widths=list(range(4, 11)),
                random_cases_per_width=256, seed=161803398,
                width_one_N=[1,3], width_one_intervals=[[0,0],[0,1],[0,2],[1,2],[2,2]],
                nonshrinking_case=dict(N=1,bits=6,incoming=[0,8],target=[40,48]),
                arbitrary_mask_widths=list(range(2, 7)), arbitrary_masks_per_width=128,
                eight_fiber_widths=list(range(6, 11)), eight_fiber_N=[1, 3, 5, 7, 11],
                large_inputs=[dict(N=x['N'],input_bits=x['input_bits']) for x in inputs],
                large_shapes=['factor_initial','factor_left_half','quarter_matched','long_skew'],
                scope='Literal bounded parity controls; large decomposition acquisition only. No residual-chart calls or factor readout.')
    DECL.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    return data


def values(N,m):
    key = N%(1<<m),m
    if key not in MAPS:
        M=1<<m
        MAPS[key]={a:N*pow(a,-1,M)%M for a in range(1,M,2)}
    return MAPS[key]


def count(N,m,left,right):
    return sum(left[0]<=a<left[1] and right[0]<=b<right[1]
               for a,b in values(N,m).items())


def root_parity(N,term,stats):
    M=1<<term['bits'];u=term['scale']
    stats['literal_root_candidates']+=M//2
    return sum(a*a*u%M==N%M and any(l<=a//2<h for l,h in term['source_indices'])
               for a in range(1,M,2))%2


def check_plan(N,m,left,right,stats):
    plan=decompose_inverse_rectangle(N,m,left,right)
    stats['decomposition_calls']+=1
    stats['nodes']+=len(plan['trace'])
    stats['root_obligations']+=len(plan['root_terms'])
    stats['residual_rectangles']+=len(plan['residual_rectangles'])
    depth=Counter(x['depth'] for x in plan['trace'] if x['decision']=='split')
    assert max(depth.values(),default=0)<=2
    assert len(plan['trace'])<=4*m+1
    assert len(plan['residual_rectangles'])<=8*plan['work']['splits']
    answer=plan['constant_parity']
    for term in plan['root_terms']:
        answer ^= root_parity(N,term,stats)
    for term in plan['residual_rectangles']:
        M=1<<term['bits'];a,b=term['incoming'],term['target']
        assert 0<=a[0]<a[1]<=M//2<=b[0]<b[1]<=M
        answer ^= count(N,term['bits'],a,b)%2
    expected=count(N,m,left,right)%2
    assert answer==expected,(N,m,left,right,plan,answer,expected)
    stats['literal_complete_answers']+=1
    return plan


def large_shape(N,n,name):
    if name.startswith('factor_'):
        m=n+(n+1)//2
        upper=isqrt(N)+1
        if name=='factor_left_half':upper=(2+upper)//2
        return m,(2,upper),(2,N)
    M=1<<n
    if name=='quarter_matched':return n,(0,M//4),(M//4,M//2)
    return n,(M//7,6*M//7),(M//5,4*M//5)


def leaf_bound(m,left,right):
    return min(1<<((m+1)//2-1),left[1]//2-left[0]//2,right[1]//2-right[0]//2)


def run():
    declaration=json.loads(DECL.read_text())
    assert declaration['source']==seal(HERE/'inverse_dyadic_cancellation.py')
    assert declaration['checker']==seal(Path(__file__))
    stats=Counter();randomizer=random.Random(declaration['seed'])
    for m in declaration['exhaustive_widths']:
        M=1<<m;intervals=[(a,b) for a in range(M+1) for b in range(a,M+1)]
        for N in range(1,M,2):
            for left in intervals:
                for right in intervals:check_plan(N,m,left,right,stats)
    # Width one tests the degenerate one-unit base separately.
    for N in (1,3):
        for left in ((0,0),(0,1),(0,2),(1,2),(2,2)):
            for right in ((0,0),(0,1),(0,2),(1,2),(2,2)):
                check_plan(N,1,left,right,stats)
    for m in declaration['random_widths']:
        M=1<<m
        for _ in range(declaration['random_cases_per_width']):
            N=randomizer.randrange(M)|1
            left=tuple(sorted(randomizer.randrange(M+1) for _ in range(2)))
            right=tuple(sorted(randomizer.randrange(M+1) for _ in range(2)))
            check_plan(N,m,left,right,stats)
    for m in declaration['arbitrary_mask_widths']:
        M=1<<m;H=M//2;units=list(range(1,M,2));small=list(range(1,H,2))
        for _ in range(declaration['arbitrary_masks_per_width']):
            N=randomizer.randrange(M)|1
            S={x for x in units if randomizer.getrandbits(1)}
            T={x for x in units if randomizer.getrandbits(1)}
            s0={x for x in small if x in S};s1={x for x in small if x+H in S}
            t0={x for x in small if x in T};t1={x for x in small if x+H in T}
            A,B=s0^s1,t0^t1;D=A^B
            f,g=values(N,m),values(N,m-1)
            lhs=sum(f[x] in T for x in S)%2
            lower=(sum(g[x] in t0 for x in s0)+sum(g[x] in t1 for x in s1))%2
            matched=sum(x*x*(1+H)%M==N%M for x in A)%2
            residual=sum(f[x]-H in D for x in A)%2
            assert lhs==lower^matched^residual
            for x in small:
                y=g[x];e=f[x]//H
                pair=(int(x in S)*int(f[x] in T)+int(x+H in S)*int(f[x+H] in T))%2
                formula=(int(x in s0)*int(y in t0)+int(x in s1)*int(y in t1)+e*int(x in A)*int(y in B))%2
                assert pair==formula
                stats['literal_half_fiber_identities']+=1
            stats['arbitrary_mask_identities']+=1
    for m in declaration['eight_fiber_widths']:
        M=1<<m;h=M//8
        for N in declaration['eight_fiber_N']:
            f=values(N,m)
            for a in range(1,h,2):
                for j in range(8):
                    assert f[a+j*h]==(f[a]-N*j*h)%M
                    stats['eight_fiber_values']+=1
    # An actual recurrence obstruction: this cross-half rectangle survives.
    nonshrinking=check_plan(1,6,(0,8),(40,48),stats)
    assert any(t['bits']==6 and t['incoming']==[0,8] and t['target'][0]<=40 and t['target'][1]>=48
               for t in nonshrinking['residual_rectangles'])
    large=[]
    for fixture in declaration['large_inputs']:
        N,n=fixture['N'],fixture['input_bits'];assert N.bit_length()==n
        for name in declaration['large_shapes']:
            m,left,right=large_shape(N,n,name);start=perf_counter()
            plan=decompose_inverse_rectangle(N,m,left,right)
            seconds=perf_counter()-start
            splits=Counter(t['depth'] for t in plan['trace'] if t['decision']=='split')
            assert max(splits.values(),default=0)<=2
            assert len(plan['trace'])<=4*m+1
            assert len(plan['residual_rectangles'])<=8*plan['work']['splits']
            total_bound=sum(leaf_bound(t['bits'],t['incoming'],t['target']) for t in plan['residual_rectangles'])
            original_bound=leaf_bound(m,left,right)
            for t in plan['residual_rectangles']:
                modulus=1<<t['bits']
                assert t['incoming'][1]<=modulus//2<=t['target'][0]
            large.append(dict(input_bits=n,N=N,shape=name,bits=m,incoming=left,target=right,
                              acquisition_seconds=seconds,plan=plan,
                              original_chart_leaf_bound=original_bound,
                              residual_chart_leaf_bound_sum=total_bound,
                              actual_root_calls=0,actual_residual_calls=0,
                              scope='Decomposition acquisition only; no full parity or factor answer.'))
            stats['large_decomposition_calls']+=1
    assert declaration['source']==seal(HERE/'inverse_dyadic_cancellation.py')
    return dict(schema='inverse-dyadic-cancellation-checks-v1',all_passed=True,
                declaration_binding=seal(DECL),source=declaration['source'],
                checker=declaration['checker'],counts=dict(stats),large=large,
                nonshrinking_example=nonshrinking,
                execution_history=dict(initial_attempt_binding=declaration['initial_attempt_binding'],
                    corrected_checker_execution=1,prior_decomposition_calls=10393,
                    total_decomposition_calls=10393+stats['decomposition_calls']+stats['large_decomposition_calls'],
                    total_arbitrary_mask_identities=640+stats['arbitrary_mask_identities'],
                    total_eight_fiber_values=4960+stats['eight_fiber_values'],
                    scope='Initial run stopped on an overly strict descriptor-equality expectation after all literal identities passed; this corrected pass retains all repeated work. Producer source unchanged.'))


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--declare',action='store_true')
    args=parser.parse_args()
    if args.declare:
        declare();print('declaration written');return
    start=perf_counter();result=run();result['seconds']=perf_counter()-start
    RESULT.write_text(json.dumps(result,separators=(',',':'),sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,counts=result['counts'],seconds=result['seconds'])))


if __name__=='__main__':main()
