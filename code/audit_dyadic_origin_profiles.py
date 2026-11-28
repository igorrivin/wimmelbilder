#!/usr/bin/env python3
"""Read-only coverage, ledger and all-origin-barrier audit of saved profiles.

No profile producer, per-origin reference, root or residual solver imported.
This does not independently rederive every large symbolic cell formula.
"""
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
from time import perf_counter

HERE=Path(__file__).resolve().parent


def binding(path):
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def run():
    fullpath=HERE/'results/dyadic-origin-profile-large.json.gz'
    summarypath=HERE/'results/dyadic-origin-profile-large-summary.json'
    smallpath=HERE/'results/dyadic-origin-profile-small.json'
    declarationpath=HERE/'results/dyadic-origin-profile-declaration.json'
    summary=json.loads(summarypath.read_text());small=json.loads(smallpath.read_text())
    declaration=json.loads(declarationpath.read_text())
    packed=fullpath.read_bytes();raw=gzip.decompress(packed)
    assert sha256(raw).hexdigest()==summary['uncompressed_sha256']
    assert len(raw)==summary['uncompressed_bytes']
    assert binding(fullpath)==summary['full_record']
    full=json.loads(raw)
    assert full['all_passed'] and small['all_passed']
    assert full['declaration']==small['declaration']==binding(declarationpath)
    assert full['sources']==small['sources']==declaration['sources']
    for name,seal in full['sources'].items():assert seal==binding(HERE/name)
    records=[];whole=Counter();total_cells=0;level_count=0
    for saved in full['records']:
        N,n,m=saved['N'],saved['input_bits'],saved['bits']
        assert N.bit_length()==n and m==n+(n+1)//2
        assert saved['incoming']==[2,isqrt(N)+1] and saved['target']==[2,N]
        assert len(saved['levels'])==len(saved['records'])==m-1
        aggregate=Counter();peak=0;top_min=None;top_word=None
        for r,(cells,record) in enumerate(zip(saved['levels'],saved['records']),1):
            assert record['status']=='complete' and record['r']==r and record['cells']==cells
            last=0;previous=None
            for cell in cells:
                assert all(type(value) is int for value in cell.values())
                lo,hi,a,b=(cell[key] for key in ('lo','hi','slope','intercept'))
                assert lo==last<hi<=1<<r
                value=min(a*lo+b,a*(hi-1)+b)
                assert value>=0
                assert previous is None or (a,b)!=previous
                previous=a,b;last=hi
                if r==m-1 and (top_min is None or value<top_min):
                    top_min=value;top_word=lo if a>=0 else hi-1
            assert last==1<<r
            w=record['work'];aggregate.update(w);whole.update(w)
            peak=max(peak,w['max_integer_bits'])
            assert w['raw_cells']==w['parameter_splits']+1
            assert w['symbolic_executions']==2*w['parameter_splits']+1
            assert w['merged_cells']==len(cells)
            assert len(record['parameter_cuts'])==w['parameter_splits']
            assert len(set(record['parameter_cuts']))==len(record['parameter_cuts'])
            assert all(0<x<1<<r for x in record['parameter_cuts'])
            assert all(w[key]==0 for key in ('numerical_origin_evaluations','inverse_calls','root_calls','residual_calls'))
            total_cells+=len(cells);level_count+=1
        assert saved['total_cells']==aggregate['merged_cells']
        assert saved['max_cells']==max(map(len,saved['levels']))
        M=1<<m;I,J=saved['incoming'],saved['target']
        assert 0<=J[0]<=I[0]<=I[1]<=J[1]<=M//4
        a=I[1]//2-I[0]//2;b=(J[1]//2-J[0]//2)-a
        cap=1<<((m+1)//2-1)
        assert a>0 and b>0 and a<=cap
        bound=min(a,b)
        assert top_min>=bound+1
        summed_max=aggregate.pop('max_integer_bits')
        records.append(dict(input_bits=n,bits=m,levels=m-1,work=dict(aggregate),
                            summed_per_level_max_integer_bits=summed_max,
                            peak_integer_bits=peak,total_cells=saved['total_cells'],
                            max_cells=saved['max_cells'],acquisition_seconds=saved['acquisition_seconds'],
                            source_odd_mass=a,target_difference_odd_mass=b,
                            theorem_lower_bound=bound,top_profile_minimum=top_min,
                            minimum_excess_over_theorem=top_min-bound,
                            top_profile_minimizing_index_origin=top_word,
                            score_admission_empty_below=top_min,
                            scope='Exact minimum of the saved top affine profile; lower bound on total nonnegative score, not on actual residual counting.'))
    assert {k:v for k,v in full['work'].items() if k!='level_calls'}==dict(whole)
    assert full['work']['level_calls']==level_count
    capwork=Counter()
    for row in small['cap_controls']:capwork.update(row['result']['work'])
    return dict(schema='dyadic-origin-profile-audit-v1',all_passed=True,
                auditor=binding(Path(__file__)),full_record=binding(fullpath),
                summary_binding=binding(summarypath),small_binding=binding(smallpath),
                declaration_binding=binding(declarationpath),records=records,
                checked_levels=level_count,checked_cells=total_cells,
                small_cap_work_sums=dict(capwork),producer_calls=0,
                numeric_origin_reference_calls=0,root_calls=0,residual_calls=0,
                accounting='Original generic aggregate max_integer_bits is a sum of per-level maxima; this audit labels that sum and supplies the true peak separately.',
                scope='Coverage and saved-ledger audit plus exact affine-minimum/all-origin-barrier certificates. Large cell semantics rely on the symbolic acquisition proof and separately recorded all-origin small checks; no full large semantic replay is claimed.')


def main():
    start=perf_counter();result=run();result['seconds']=perf_counter()-start
    path=HERE/'results/dyadic-origin-profile-audit.json'
    path.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,levels=result['checked_levels'],cells=result['checked_cells'],
                         barrier_excesses=[x['minimum_excess_over_theorem'] for x in result['records']],seconds=result['seconds'])))


if __name__=='__main__':main()
