#!/usr/bin/env python3
"""Finite row/block identities for the shared-parameter carry assessment."""
from collections import Counter
from hashlib import sha256
import argparse
import json
from pathlib import Path


def row(a, digit, incoming):
    selector=(digit+incoming)&1
    numerator=incoming+selector*a-digit
    assert numerator >= 0 and numerator%2==0
    return numerator//2,selector


def block(a, length, digits, incoming):
    state=incoming
    word=0
    for j in range(length):
        state,selector=row(a,(digits >> j)&1,state)
        assert 0 <= state < a
        word |= selector << j
    return state,word


def run():
    counts=Counter()
    moduli=list(range(1,16,2))
    labels=[(length,digits) for length in range(4) for digits in range(1 << length)]
    for a in moduli:
        for digit in range(2):
            image=[]
            for incoming in range(a):
                outgoing,selector=row(a,digit,incoming)
                literal=[(d,s) for d in range(a) for s in range(2)
                         if 2*d+digit==incoming+s*a]
                assert literal==[(outgoing,selector)]
                assert [d for d in range(a) if (2*d+digit-incoming)%a==0]==[outgoing]
                image.append(outgoing)
                counts['row_inputs'] += 1
            assert sorted(image)==list(range(a))
            counts['permutation_rows'] += 1
        for length,digits in labels:
            for incoming in range(a):
                outgoing,word=block(a,length,digits,incoming)
                assert [d for d in range(a) if ((1 << length)*d+digits-incoming)%a==0]==[outgoing]
                assert (1 << length)*outgoing+digits==incoming+a*word
                assert 0 <= word < (1 << length)
                counts['block_inputs'] += 1
        for r,v in labels:
            for s,w in labels:
                combined=v+(w << r)
                for incoming in range(a):
                    middle,leftword=block(a,r,v,incoming)
                    outgoing,rightword=block(a,s,w,middle)
                    direct,word=block(a,r+s,combined,incoming)
                    assert direct==outgoing and word==leftword+(rightword << r)
                    for candidate in range(a):
                        convolution=sum(
                            ((1 << r)*z+v-incoming)%a==0 and
                            ((1 << s)*candidate+w-z)%a==0
                            for z in range(a))
                        expected=int(((1 << (r+s))*candidate+combined-incoming)%a==0)
                        assert convolution==expected
                        counts['natural_convolution_entries'] += 1
                    counts['concatenated_inputs'] += 1
    # These fixed examples explain the exact membership/range cautions.
    permutation=[row(3,0,c)[0] for c in range(3)]
    assert permutation==[0,2,1]
    assert any(d<c for c,d in enumerate(permutation))
    outgoing,selector=row(3,0,3)
    assert (outgoing,selector)==(3,1) and outgoing >= 3
    counts['scope_counterexamples']=2
    here=Path(__file__)
    return dict(schema='comparator-carry-embedding-controls-v1',status='pass',
                declaration=dict(odd_a=moduli,label_lengths=[0,1,2,3],
                                 all_digits_and_incoming_states=True),
                counts=dict(counts),source_sha256=sha256(here.read_bytes()).hexdigest(),
                fixed_examples=dict(nontriangular_permutation=permutation,
                                    unguarded_row=dict(a=3,digit=0,incoming=3,outgoing=outgoing,selector=selector)),
                scope='Exact finite symbolic-row and natural block-convolution controls. No unknown factor input, factor search, or arithmetic-circuit count acquisition.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
