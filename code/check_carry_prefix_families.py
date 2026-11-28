#!/usr/bin/env python3
"""Literal prefix partitions, comparator tensors and exact affine-escape laws."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from check_parallel_coset_compiler import reference_rows,row_value
from check_affine_rank_spread import degree

HERE=Path(__file__).resolve().parent


def pieces(k,with_tie_bit):
    output=[];prefix=[]
    for bit in reversed(range(k)):
        u=1 << (bit+1);v=1 << (k+bit+1)
        output.append(tuple(prefix+[u,v^1]))
        prefix.append(u^v)
    if with_tie_bit:prefix.append((1 << (2*k+1))^1)
    output.append(tuple(prefix))
    return output


def tensor_accept(u,v,k,tie):
    state=0
    for bit in reversed(range(k)):
        if state==0:
            a=(u >> bit)&1;b=(v >> bit)&1
            state=1 if b>a else -1 if b<a else 0
    return int(state==1 or (state==0 and tie))


def family(k,with_tie_bit):
    V=2*k+int(with_tie_bit)
    rows=[reference_rows(t,V) for t in pieces(k,with_tie_bit)]
    ranks=[len(t) for t in rows]
    actual=[];term_sizes=[0]*len(rows);truth=0
    for word in range(1 << V):
        u=word & ((1 << k)-1);v=(word >> k)&((1 << k)-1)
        tie=(word >> (2*k))&1 if with_tie_bit else 1
        expected=int(v>u or (v==u and tie))
        labels=[i for i,t in enumerate(rows) if all(row_value(r,word)==0 for r in t)]
        assert len(labels)==expected
        assert tensor_accept(u,v,k,tie)==expected
        if labels:term_sizes[labels[0]]+=1
        if expected:actual.append(word);truth|=1 << word
    R=max(ranks);phi=sum(1 << (R-r) for r in ranks)
    assert term_sizes==[1 << (V-r) for r in ranks]
    assert len(rows)==k+1
    assert len(actual)==(1 << (2*k) if with_tie_bit else (1 << k)*((1 << k)+1)//2)
    if k:
        assert degree(truth,V)==k+1
        assert phi==(1 << k)+(0 if with_tie_bit else 1)
        assert Fraction(len(actual))*(Fraction(2)**(degree(truth,V)-V))==phi
    else:assert phi==1
    escape=[]
    for form in range(1,1 << (V+1)):
        hits=sum(row_value(form,word) for word in actual)
        if hits:escape.append(Fraction(hits,len(actual)))
    minimum=min(escape)
    assert minimum>=Fraction(1,4 if with_tie_bit else 5)
    return dict(k=k,variables=V,with_tie_bit=with_tie_bit,terms=len(rows),ranks=ranks,
                phi=phi,boolean_degree=degree(truth,V),support_size=len(actual),
                min_nonzero_affine_escape=[minimum.numerator,minimum.denominator],
                affine_forms_checked=(1 << (V+1))-1)


def run():
    records=[family(k,tie) for k in range(5) for tie in (False,True)]
    carry_cases=0;carry_points=0
    for m in range(2,8):
        k=m-2;actual=set()
        for a in range((1 << (m-1))+1,1 << m,2):
            for C in range(a):
                nu=1;sigma=(nu+(C&1))&1
                D=(C+sigma*a-nu)//2
                if sigma==1 and D < 1 << (m-1):
                    assert D>=1 << (m-2)
                    u=(a-(1 << (m-1))-1)//2
                    v=D-(1 << (m-2))
                    assert C==2*(v-u) and v>=u
                    actual.add((u,v));carry_points+=1
        expected={(u,v) for u in range(1 << k) for v in range(1 << k) if v>=u}
        assert actual==expected
        carry_cases+=1
    names=('check_carry_prefix_families.py','check_parallel_coset_compiler.py','check_affine_rank_spread.py')
    return dict(schema='carry-prefix-family-controls-v1',all_passed=True,records=records,
                fixed_digit_carry_widths=carry_cases,fixed_digit_carry_points=carry_points,
                sources={name:sha256((HERE/name).read_bytes()).hexdigest() for name in names},
                scope='Finite exact prefix/three-state identities, degree/profile values and uniform-support affine-escape probabilities. An isolated carry marginal is checked; no full-factor-chain contraction or randomized factor rate.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
