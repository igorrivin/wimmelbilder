#!/usr/bin/env python3
"""Declared literal and rare-pool checks; no factoring inputs or calls."""

import argparse
from collections import Counter
import hashlib
import json
from math import comb
from pathlib import Path
import random
import time

from prefix_cost_pool import DEFAULT_CAPS, PrefixCostPool


HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def popcount_levels(m):
    return [[dict(lo=0,hi=1<<(k-1),slope=0,intercept=0),
             dict(lo=1<<(k-1),hi=1<<k,slope=0,intercept=1)]
            for k in range(1,m+1)]


def literal(levels, budget, allowed):
    answer=[]
    costs={}
    for word in range(1<<len(levels)):
        total=0
        for k,pieces in enumerate(levels,1):
            low=word%(1<<k)
            if allowed is not None and allowed[k-1] is not None:
                if not any(lo<=low<hi for lo,hi in allowed[k-1]):
                    break
            piece=next(piece for piece in pieces if piece['lo']<=low<piece['hi'])
            total+=piece['slope']*low+piece['intercept']
        else:
            if total<=budget:
                answer.append(word)
                costs[word]=total
    return answer,costs


def reference_popcount_unrank(m,budget,rank):
    word=0
    for bit in range(m-1,-1,-1):
        zero=sum(comb(bit,j) for j in range(min(bit,budget)+1))
        if rank>=zero:
            rank-=zero
            word|=1<<bit
            budget-=1
            assert budget>=0
    assert rank==0
    return word


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--declaration',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    bindings={name:sha(HERE/name) for name in ('prefix_cost_pool.py','check_prefix_cost_pool.py')}
    declaration={
        'source_sha256':bindings,'caps':DEFAULT_CAPS,
        'small_random':{'seed':130363,'widths':[1,7],'models_per_width':16,'budgets':[0,1,2,3,4],
                        'pieces':'up to3 sorted affine pieces per level; slopes -2..2; nonnegative; optional hard interval unions'},
        'small_popcount':'m0..8,budget0..min(m,3),with/without low even-position bit pins',
        'small_checks':'literal all words,all accepted ranks/unranks,and every CDF endpoint',
        'large':'m2048/4096 seed words, popcount budgets0,1,2; count and ranks0,mid,last, no factoring input',
        'caps_controls':'existing m5 popcount budget2; work0..255 and every37 through count, state/level caps, and late-unrank cap total-1',
        'development':'No producer calls before this declaration; no old producer reruns',
        'scope':'supplied prefix-cost tables, not acquisition of arithmetic geometric profiles or a factoring experiment',
    }
    args.declaration.parent.mkdir(parents=True,exist_ok=True)
    args.declaration.write_text(json.dumps(declaration,indent=2)+'\n')
    start=time.perf_counter()
    totals=Counter()
    transcript=hashlib.sha256()

    def check(levels,budget,allowed=None):
        expected,costs=literal(levels,budget,allowed)
        pool=PrefixCostPool(levels,budget,allowed=allowed)
        count=pool.count()
        assert count['status']=='complete' and count['count']==len(expected),count
        for rank,word in enumerate(expected):
            decoded=pool.unrank(rank)
            assert decoded['status']=='complete' and decoded['word']==word,decoded
            assert decoded['total_cost']==costs[word]
            encoded=pool.rank(word)
            assert encoded['status']=='complete' and encoded['member'] and encoded['rank']==rank,encoded
            assert encoded['total_cost']==costs[word]
            totals['rank_unrank_pairs']+=1
        for word in range(1<<len(levels)):
            if word not in costs:
                encoded=pool.rank(word)
                assert encoded['status']=='complete' and not encoded['member']
            totals['literal_words']+=1
        for x in range((1<<len(levels))+1):
            count=pool.count_below(x)
            assert count['status']=='complete' and count['count']==sum(word<x for word in expected)
            totals['cdf_checks']+=1
        totals['small_pools']+=1
        transcript.update(json.dumps([levels,budget,allowed,expected],sort_keys=True).encode())

    for m in range(9):
        levels=popcount_levels(m)
        allowed=[[(0,1<<(k-1))] if k%2 else None for k in range(1,m+1)]
        for budget in range(min(m,3)+1):
            check(levels,budget)
            check(levels,budget,allowed)
    rng=random.Random(130363)
    for m in range(1,8):
        for _ in range(16):
            levels=[]
            allowed=[]
            for k in range(1,m+1):
                ceiling=1<<k
                cuts=[0]+sorted(rng.sample(range(1,ceiling),min(2,ceiling-1)))+[ceiling]
                pieces=[]
                for lo,hi in zip(cuts,cuts[1:]):
                    slope=rng.randrange(-2,3)
                    intercept=rng.randrange(4)-min(slope*lo,slope*(hi-1))
                    pieces.append(dict(lo=lo,hi=hi,slope=slope,intercept=intercept))
                levels.append(pieces)
                choice=rng.randrange(5)
                if choice==0:
                    allowed.append([])
                elif choice==1:
                    endpoints=sorted(rng.sample(range(ceiling+1),min(4,ceiling+1)))
                    allowed.append(list(zip(endpoints[::2],endpoints[1::2])))
                else:
                    allowed.append(None)
            for budget in range(5):
                check(levels,budget,allowed)

    large=[]
    for m in (2048,4096):
        for budget in (0,1,2):
            prepared=time.perf_counter()
            levels=popcount_levels(m)
            builder_seconds=time.perf_counter()-prepared
            input_bits=sum(max(1,abs(value).bit_length()) for pieces in levels for piece in pieces for value in piece.values())
            pool=PrefixCostPool(levels,budget)
            acquired=time.perf_counter()
            result=pool.count()
            count_seconds=time.perf_counter()-acquired
            expected=sum(comb(m,j) for j in range(budget+1))
            assert result['status']=='complete' and result['count']==expected,result
            witnesses=[]
            for rank in sorted({0,expected//2,expected-1}):
                word=reference_popcount_unrank(m,budget,rank)
                decoded=pool.unrank(rank)
                assert decoded['status']=='complete' and decoded['word']==word,decoded
                assert word.bit_count()<=budget and decoded['total_cost']==word.bit_count()
                encoded=pool.rank(word)
                assert encoded['status']=='complete' and encoded['member'] and encoded['rank']==rank,encoded
                witnesses.append(dict(rank=rank,word=word,popcount=word.bit_count(),
                                      unrank_work=decoded['work'],rank_work=encoded['work']))
            large.append(dict(word_bits=m,budget=budget,expected_count=expected,
                              input_payload_bits=input_bits,builder_seconds=builder_seconds,
                              count_seconds=count_seconds,count_result=result,witnesses=witnesses,
                              final_work=dict(pool.meter.work)))

    levels=popcount_levels(5)
    base=PrefixCostPool(levels,2)
    baseline=base.count()
    assert baseline['status']=='complete'
    unranked=base.unrank(baseline['count']//2)
    assert unranked['status']=='complete'
    cap_records=[]
    budgets=sorted(set(range(256)) | set(range(0,baseline['work']['steps']+38,37)))
    for limit in budgets:
        pool=PrefixCostPool(levels,2,caps={'max_work':limit})
        result=pool.count()
        if result['status']=='resource_limit':
            assert 'count' not in result
            again=pool.unrank(0)
            assert again['status']=='resource_limit' and 'word' not in again
        else:
            assert result['count']==baseline['count']
        cap_records.append(dict(cap='max_work',limit=limit,status=result['status'],reason=result.get('reason'),work=result['work']))
    for cap,limits in (('max_states',range(baseline['work']['states_started']+2)),
                       ('max_level_intervals',range(12))):
        for limit in limits:
            result=PrefixCostPool(levels,2,caps={cap:limit}).count()
            if result['status']=='resource_limit':assert 'count' not in result
            else:assert result['count']==baseline['count']
            cap_records.append(dict(cap=cap,limit=limit,status=result['status'],reason=result.get('reason')))
    for cap,limit in (('max_budget',1),('max_word_bits',4),('max_input_bits',1),
                      ('max_pieces',9),('max_payload_bits',baseline['work']['peak_payload_bits']-1)):
        result=PrefixCostPool(levels,2,caps={cap:limit}).count()
        assert result['status']=='resource_limit' and 'count' not in result
        cap_records.append(dict(cap=cap,limit=limit,status=result['status'],reason=result['reason']))
    limit=unranked['work']['steps']-1
    pool=PrefixCostPool(levels,2,caps={'max_work':limit})
    assert pool.count()['status']=='complete'
    result=pool.unrank(baseline['count']//2)
    assert result['status']=='resource_limit' and 'word' not in result
    cap_records.append(dict(cap='late_unrank_max_work',limit=limit,status=result['status'],reason=result['reason']))

    invalid=0
    cases=[([dict(lo=1,hi=2,slope=0,intercept=0)],None),
           ([dict(lo=0,hi=2,slope=-1,intercept=0)],None),
           ([dict(lo=0,hi=1,slope=0,intercept=0)],None),
           ([dict(lo=0,hi=2,slope=0,intercept=0)],[[(1,2),(0,1)]])]
    for pieces,allowed in cases:
        try: PrefixCostPool([pieces],1,allowed=allowed).count()
        except ValueError: invalid+=1
        else: raise AssertionError('invalid input accepted')
    output=dict(all_passed=True,source_sha256=bindings,declaration_sha256=sha(args.declaration),
                totals=dict(totals),transcript_sha256=transcript.hexdigest(),large=large,
                cap_controls=cap_records,invalid_controls=invalid,wall_seconds=time.perf_counter()-start)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(all_passed=True,totals=dict(totals),large=len(large),caps=len(cap_records),wall_seconds=output['wall_seconds'])))


if __name__=='__main__':main()
