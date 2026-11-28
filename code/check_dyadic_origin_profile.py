#!/usr/bin/env python3
"""Declared all-origin small verification and separate large symbolic controls."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import random
from time import perf_counter

from dyadic_origin_profile import acquire_level, acquire_profile
from translated_inverse_reference import level_scores

HERE=Path(__file__).resolve().parent
DECL=HERE/'results/dyadic-origin-profile-declaration.json'
SMALL=HERE/'results/dyadic-origin-profile-small.json'
LARGE=HERE/'results/dyadic-origin-profile-large.json.gz'


def binding(path):
    data=path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)),bytes=len(data),sha256=sha256(data).hexdigest())


def declare():
    fixture=HERE/'results/large-carry-incidence-declaration.json'
    data=dict(schema='dyadic-origin-profile-declaration-v1',
              sources={name:binding(HERE/name) for name in ('dyadic_origin_profile.py',
                  'check_dyadic_origin_profile.py','translated_inverse_reference.py','inverse_dyadic_cancellation.py')},
              reference_checks=binding(HERE/'results/translated-inverse-reference-checks.json'),
              exhaustive_widths=[2,3],random_widths=list(range(4,9)),
              random_cases_per_width=12,seed=141421356,
              cap_case=dict(bits=6,incoming=[3,49],target=[9,60],r=5),
              cap_controls={'max_bits':[0,2],'max_executions':[0,1,2,3],
                            'max_cells':[0,1,2],'max_symbolic_operations':[0,1,3,10,100,1000]},
              large_fixture_binding=binding(fixture),
              large_inputs=[dict(N=x['N'],input_bits=x['input_bits'])
                            for x in json.loads(fixture.read_text())['inputs']],
              large_policy='All levels for public initial factor intervals: bits=n+ceil(n/2), I=[2,isqrt(N)+1), J=[2,N).',
              score='Each translated-back ordinary residual contributes 1+min(chart L,D_id,D_neg,D_half,D_neg_half).',
              scope='Symbolic all-origin cost profiles. No inverse/root/residual-count calls or factor answer.')
    DECL.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')


def load_declaration():
    data=json.loads(DECL.read_text())
    for name,seal in data['sources'].items():assert seal==binding(HERE/name)
    return data


def inspect_cells(result):
    assert result['status']=='complete'
    r=result['r'];last=0
    for cell in result['cells']:
        assert set(cell)=={'lo','hi','slope','intercept'}
        assert all(type(x) is int for x in cell.values())
        assert cell['lo']==last<cell['hi']<=1<<r
        assert min(cell['slope']*cell['lo']+cell['intercept'],
                   cell['slope']*(cell['hi']-1)+cell['intercept'])>=0
        last=cell['hi']
    assert last==1<<r
    work=result['work']
    assert work['raw_cells']==work['parameter_splits']+1
    assert work['symbolic_executions']==2*work['parameter_splits']+1
    assert work['merged_cells']==len(result['cells'])
    assert all(work[key]==0 for key in ('numerical_origin_evaluations','inverse_calls','root_calls','residual_calls'))


def evaluate(cells,word):
    for cell in cells:
        if cell['lo']<=word<cell['hi']:
            return cell['slope']*word+cell['intercept']
    raise AssertionError('uncovered word')


def small():
    data=load_declaration();stats=Counter();rng=random.Random(data['seed']);maximum={}
    current=None;started=perf_counter();caps=[]
    def check(bits,left,right):
        nonlocal current
        current=dict(bits=bits,incoming=left,target=right)
        profile=acquire_profile(bits,left,right)
        stats['profile_calls']+=1;stats['level_calls']+=len(profile['records'])
        assert profile['status']=='complete',(current,profile)
        for record in profile['records']:
            inspect_cells(record)
            for key,value in record['work'].items():stats['work_'+key]+=value
            if len(record['cells'])>maximum.get('cells',0):
                maximum.update(cells=len(record['cells']),case=current,r=record['r'])
        for w in range(1<<(bits-1)):
            reference=level_scores(bits,left,right,2*w);stats['reference_origin_calls']+=1
            for r,expected in reference.items():
                actual=evaluate(profile['levels'][r-1],w% (1<<r))
                assert actual==expected,(current,w,r,actual,expected,profile['levels'][r-1])
                stats['all_origin_level_comparisons']+=1
    try:
        for bits in data['exhaustive_widths']:
            M=1<<bits;intervals=[(a,b) for a in range(M+1) for b in range(a,M+1)]
            for left in intervals:
                for right in intervals:check(bits,left,right)
        for bits in data['random_widths']:
            M=1<<bits
            for _ in range(data['random_cases_per_width']):
                left=tuple(sorted(rng.randrange(M+1) for _ in range(2)))
                right=tuple(sorted(rng.randrange(M+1) for _ in range(2)))
                check(bits,left,right)
        case=data['cap_case']
        for name,budgets in data['cap_controls'].items():
            for budget in budgets:
                current=dict(case,cap=name,budget=budget)
                result=acquire_level(case['bits'],case['incoming'],case['target'],case['r'],caps={name:budget})
                stats['cap_level_calls']+=1
                if result['status']=='complete':
                    inspect_cells(result)
                    for w in range(1<<(case['bits']-1)):
                        expected=level_scores(case['bits'],case['incoming'],case['target'],2*w)[case['r']]
                        stats['reference_origin_calls']+=1
                        assert evaluate(result['cells'],w%(1<<case['r']))==expected
                        stats['all_origin_level_comparisons']+=1
                else:
                    assert result['status']=='resource_limit' and 'cells' not in result
                    stats['resource_exits']+=1
                caps.append(dict(name=name,budget=budget,result=result))
    except Exception as error:
        failed=dict(schema='dyadic-origin-profile-failed-controls-v1',declaration=binding(DECL),
                    counts=dict(stats),current=current,error=repr(error),seconds=perf_counter()-started)
        (HERE/'results/dyadic-origin-profile-failed-controls.json').write_text(json.dumps(failed,indent=2,sort_keys=True)+'\n')
        raise
    result=dict(schema='dyadic-origin-profile-small-v1',all_passed=True,declaration=binding(DECL),
                sources=data['sources'],counts=dict(stats),maximum_cells=maximum,cap_controls=caps,
                seconds=perf_counter()-started,
                scope='Every origin checked on each declared small interval pair; independent numeric reference, no inverse count run.')
    SMALL.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,counts=dict(stats),maximum_cells=maximum,seconds=result['seconds'])),flush=True)


def large():
    data=load_declaration();prior=json.loads(SMALL.read_text())
    assert prior['all_passed'] and prior['sources']==data['sources']
    records=[];stats=Counter();started=perf_counter()
    for fixture in data['large_inputs']:
        N,n=fixture['N'],fixture['input_bits'];assert N.bit_length()==n
        bits=n+(n+1)//2;left=(2,isqrt(N)+1);right=(2,N)
        levels=[];level_records=[];start=perf_counter()
        for r in range(1,bits):
            result=acquire_level(bits,left,right,r)
            stats['level_calls']+=1
            assert result['status']=='complete',(n,r,result)
            inspect_cells(result);levels.append(result['cells']);level_records.append(result)
            for key,value in result['work'].items():stats[key]+=value
            if r%256==0:print(json.dumps(dict(input_bits=n,r=r,elapsed=perf_counter()-start)),flush=True)
        record=dict(input_bits=n,N=N,bits=bits,incoming=left,target=right,levels=levels,
                    records=level_records,acquisition_seconds=perf_counter()-start,
                    max_cells=max(map(len,levels)),total_cells=sum(map(len,levels)),
                    exact_scope='Profiles only; no admission pool, residual count, or factor answer.')
        records.append(record)
        print(json.dumps(dict(input_bits=n,status='complete',cells=record['total_cells'],max_cells=record['max_cells'],seconds=record['acquisition_seconds'])),flush=True)
    result=dict(schema='dyadic-origin-profile-large-v1',all_passed=True,declaration=binding(DECL),
                small_checks=binding(SMALL),sources=data['sources'],records=records,
                work=dict(stats),seconds=perf_counter()-started)
    raw=json.dumps(result,separators=(',',':'),sort_keys=True).encode()+b'\n'
    packed=gzip.compress(raw,compresslevel=9,mtime=0);LARGE.write_bytes(packed)
    summary=dict(schema='dyadic-origin-profile-large-summary-v1',all_passed=True,
                 full_record=binding(LARGE),uncompressed_sha256=sha256(raw).hexdigest(),
                 uncompressed_bytes=len(raw),work=dict(stats),seconds=result['seconds'],
                 records=[{k:v for k,v in x.items() if k not in ('N','incoming','target','records','levels')}
                          for x in records])
    (HERE/'results/dyadic-origin-profile-large-summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    print(json.dumps(summary),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=['declare','small','large'])
    phase=parser.parse_args().phase
    {'declare':declare,'small':small,'large':large}[phase]()


if __name__=='__main__':main()
