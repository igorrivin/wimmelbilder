#!/usr/bin/env python3
"""Literal tests of rounded-quadratic localization and exact unranking."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from carry_prefix_pool import OddProgression,count_free_incoming
from carry_prefix_quantile import unrank_quantile

HERE=Path(__file__).resolve().parent


def run():
    counts=dict(pools=0,ranks=0,rounding_bounds=0,centers=0,brackets=0)
    # Includes sparse progressions with negative 2*A-d, empty selector
    # windows, r=0, zero-weight rows and rank endpoints.
    for A,d,n in ((1,2,4),(1,12,5),(3,4,3),(5,2,4),(1,2,1)):
        P=OddProgression(A,d,n)
        for r in range(4):
            M=1 << r
            for v in range(M):
                for L in range(M+1):
                    for U in range(L,M+1):
                        truth=[(a,D,(M*D+v)%a,(M*D+v)//a,i)
                               for i in range(n) for a in (A+d*i,)
                               for D in range(a) if L <= (M*D+v)//a < U]
                        assert count_free_incoming(P,r,v,(L,U))==len(truth)
                        for j in range(n+1):
                            C=sum(item[4]<j for item in truth)
                            F=Fraction((U-L)*(A*j+d*j*(j-1)//2),M)
                            assert abs(C-F) <= j and (j==0 or abs(C-F)<j)
                            counts['rounding_bounds']+=1
                        counts['pools']+=1
                        for rank,wanted in enumerate(truth):
                            work={};actual=unrank_quantile(P,r,v,(L,U),rank,work=work)
                            assert (actual['a'],actual['outgoing'],actual['incoming'],actual['selector'],
                                    actual['progression_index'])==wanted
                            center=max(j for j in range(n+1) if
                                       (U-L)*(A*j+d*j*(j-1)//2)<=rank*M)
                            assert work['quantile_center']==center
                            assert work['quantile_lower']<=wanted[4]<work['quantile_upper']
                            counts['ranks']+=1;counts['centers']+=1;counts['brackets']+=1
    names=('carry_prefix_quantile.py','carry_prefix_pool.py','carry_interval_counts.py','check_carry_prefix_quantile.py')
    return dict(schema='carry-prefix-quantile-controls-v1',all_passed=True,counts=counts,
                sources={n:sha256((HERE/n).read_bytes()).hexdigest() for n in names})


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();result=run();args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
