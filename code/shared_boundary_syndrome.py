#!/usr/bin/env python3
"""Predetermined four-state quotient for the certified 29-moment family.

Seven local messages descend pointwise. The exceptional private-pair
message is summed over fibers. No polynomial evaluation or factor search.
"""
import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=HERE/'results/shared-boundary-moments-checks.json'
AUDIT=HERE/'results/shared-boundary-moments-audit.json'
SEPARATOR=(1,2,3)
PRIVATE=((0,4),(5,6))
REPRESENTATIVES=(0,2,4,6)
FIBER_MASKS=(129,36,24,66)


def label(word):
    u=word&1;v=word>>1&1;w=word>>2&1
    return (u^v) | ((u^w)<<1)


def declared_multiplicities(positions):
    if not positions:return [2]*4
    if len(positions)==1:return [1]*4
    assert len(positions)==2
    if positions==(0,1):return [1-(z&1) for z in range(4)]
    if positions==(0,2):return [1-(z>>1) for z in range(4)]
    assert positions==(1,2)
    return [1-((z&1)^(z>>1)) for z in range(4)]


def produce(base):
    old=base['result']
    assert old['status']=='complete'
    assert base['declaration']['separator']==list(SEPARATOR)
    assert base['declaration']['private']==[list(p) for p in PRIVATE]
    moment_plan=[list(s) for degree in range(3) for s in combinations(range(7),degree)]
    assert moment_plan==base['declaration']['moments']
    assert all(label(s)==z for z,mask in enumerate(FIBER_MASKS) for s in range(8) if mask>>s&1)
    assert all(label(s)==z for z,s in enumerate(REPRESENTATIVES))
    quotient=[];invariance=[]
    for side in range(2):
        local={}
        for subset in range(4):
            values=old['local_moment_tables'][side]['subset_tables'][str(subset)]
            assert len(values)==8 and all(type(x) is int and 0<=x<=4 for x in values)
            if (side,subset)==(0,3):
                pushed=[values[s]+values[s^7] for s in REPRESENTATIVES]
                assert any(values[s]!=values[s^7] for s in REPRESENTATIVES)
                exceptional=dict(side=side,subset=subset,source_values=values,
                    fiber_sums=pushed,representative_values=[values[s] for s in REPRESENTATIVES])
            else:
                table=[values[s] for s in REPRESENTATIVES]
                assert all(values[s^7]==value for s,value in zip(REPRESENTATIVES,table))
                local[str(subset)]=table
                invariance.append(dict(side=side,subset=subset,values=table,checked_pairs=4))
        quotient.append(local)
    multiplicities={positions:declared_multiplicities(positions) for degree in range(3)
                    for positions in combinations(range(3),degree)}
    work=dict(source_separator_labels_checked=8,local_count_entries_inspected=64,
        scalar_invariance_comparisons=28,exceptional_fiber_additions=4,
        multiplicity_table_entries=28,moment_plans=29,quotient_plan_visits=0,
        conditional_products=0,conditional_additions=0,multiplicity_doublings=0,
        query_additions=0,query_subtractions=0,new_polynomial_evaluations=0,
        new_full_assignment_evaluations=0)
    moments=[];counts={}
    for variables in moment_plan:
        shared=tuple(j for j,i in enumerate(SEPARATOR) if i in variables)
        private=[sum(1<<j for j,i in enumerate(pair) if i in variables) for pair in PRIVATE]
        if private[0]==3:
            assert variables==list(PRIVATE[0]) and not shared and private[1]==0
            left=exceptional['fiber_sums'];mu=[1]*4;mode='pushed_noninvariant_left'
        else:
            left=quotient[0][str(private[0])];mu=multiplicities[shared];mode='invariant_messages'
        right=quotient[1][str(private[1])]
        total=0;contributions=[]
        for z in range(4):
            work['quotient_plan_visits']+=1
            value=0
            if mu[z]:
                value=left[z]*right[z];work['conditional_products']+=1
                if mu[z]==2:
                    value <<= 1;work['multiplicity_doublings']+=1
                else:
                    assert mu[z]==1
                total+=value;work['conditional_additions']+=1
            contributions.append(value)
        counts[tuple(variables)]=total
        moments.append(dict(variables=variables,shared_positions=list(shared),private_subsets=private,
            mode=mode,applied_multiplicities=mu,quotient_contributions=contributions,count=total))
    Z=counts[()];queries=[]
    for declared in base['declaration']['queries']:
        pins=declared['pins']
        if not pins:count=Z
        elif len(pins)==1:
            i,bit=pins[0]
            if bit:count=counts[(i,)]
            else:count=Z-counts[(i,)];work['query_subtractions']+=1
        else:
            (i,a),(j,b)=pins;pair=counts[(i,j)]
            if a and b:count=pair
            elif a:count=counts[(i,)]-pair;work['query_subtractions']+=1
            elif b:count=counts[(j,)]-pair;work['query_subtractions']+=1
            else:
                count=Z+pair-counts[(i,)]-counts[(j,)]
                work['query_additions']+=1;work['query_subtractions']+=2
        assert 0<=count<=Z
        queries.append(dict(pins=pins,count=count,parity=count&1))
    assert work['quotient_plan_visits']==116
    assert work['conditional_products']==work['conditional_additions']==110
    assert work['multiplicity_doublings']==40
    assert work['query_additions']==21 and work['query_subtractions']==91
    # Compare only after the declared quotient computation is complete.
    assert [m['count'] for m in moments]==[m['count'] for m in old['moments']]
    assert queries==old['queries']
    wrong=sum(2*a*b for a,b in zip(exceptional['representative_values'],quotient[1]['0']))
    assert wrong!=counts[PRIVATE[0]]
    return dict(status='complete',invariant_messages=invariance,exceptional_message=exceptional,
        multiplicities=[dict(shared_positions=list(k),counts=v) for k,v in multiplicities.items()],
        moments=moments,queries=queries,total=Z,work=work,
        comparison=dict(moment_agreements=29,query_agreements=99,
            old_products=old['work']['conditional_products'],new_products=work['conditional_products'],
            old_separator_visits=old['work']['separator_plan_visits'],new_quotient_visits=work['quotient_plan_visits'],
            scope='Extra quotient acquisition/doublings are charged; this is not a measured total-runtime speedup.'),
        correctness_control=dict(private_pair=list(PRIVATE[0]),correct_pushforward=counts[PRIVATE[0]],
            wrong_representative_times_two=wrong,extra_diagnostic_products=4,
            extra_diagnostic_doublings=4,extra_diagnostic_additions=4),
        logical_representation=dict(quotient_local_entries=32,count_bits=4,
            multiplicity_entries=28,multiplicity_bits=2,retained_moments=29,moment_bits=8,
            optional_contributions=116,contribution_bits=6,materialized_queries=99,query_count_bits=8),
        scope='Fixed supplied rank-two separator quotient, preserving every declared query by exact fiber sums. No general low-rank acquisition or factor-readout claim.')


def read_bound(path):
    if path.stat().st_size>131072:raise ValueError('fixed artifact limit exceeded')
    raw=path.read_bytes()
    return json.loads(raw),dict(path=str(path.relative_to(HERE)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/shared-boundary-syndrome-checks.json')
    args=parser.parse_args()
    base,binding=read_bound(BASE);audit,audit_binding=read_bound(AUDIT)
    assert base['all_completed'] and audit['all_passed']
    assert sha256((HERE/'shared_boundary_moments.py').read_bytes()).hexdigest()==base['source_sha256']
    result=produce(base)
    saved=dict(schema='shared-boundary-syndrome-v1',all_completed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        declaration=dict(separator=list(SEPARATOR),private=[list(p) for p in PRIVATE],
            quotient_forms=[[0,1],[0,2]],representatives=list(REPRESENTATIVES),
            fiber_masks=list(FIBER_MASKS),exceptional_message=dict(side=0,subset=3),
            selection='Fixed analytic quotient and query-aware exception from the syndrome-message derivation; all29 moments and99 pin queries retained.'),
        inherited_moments=binding,inherited_independent_audit=audit_binding,
        inherited_work=base['result']['work'],inherited_acquisition=base['inherited_acquisition'],
        result=result,
        accounting_scope='Selected arithmetic and logical coefficient dimensions; inherited acquisition, parsing, validation, bookkeeping, serialization and Python memory remain separate.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(total=result['total'],comparison=result['comparison'],work=result['work'],control=result['correctness_control']),sort_keys=True))


if __name__=='__main__':
    main()
