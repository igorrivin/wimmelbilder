#!/usr/bin/env python3
"""Independent finite replay of the fixed shared-separator quotient.

Uses the frozen independently audited eight-state moments.  No producer
module is imported and no full seven-variable enumeration is performed.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
SEPARATOR=(1,2,3)
PRIVATE=((0,4),(5,6))
MOMENTS=[tuple(indices) for degree in range(3) for indices in combinations(range(7),degree)]


def load_json(path,maximum=4<<20):
    assert path.stat().st_size<=maximum
    raw=path.read_bytes()
    return json.loads(raw),dict(path=str(path.relative_to(HERE)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def syndrome(word):
    u,v,w=((word>>i)&1 for i in range(3))
    return (u^v)+2*(u^w)


def acquire_fibers():
    fibers=[[s for s in range(8) if syndrome(s)==q] for q in range(4)]
    reps=[next(s for s in fiber if not s&1) for fiber in fibers]
    masks=[sum(1<<s for s in fiber) for fiber in fibers]
    assert reps==[0,2,4,6] and masks==[129,36,24,66]
    assert all(len(fiber)==2 for fiber in fibers)
    assert sorted(s for fiber in fibers for s in fiber)==list(range(8))
    assert all(fiber[0]^fiber[1]==7 for fiber in fibers)
    return fibers,reps,masks


def acquire_messages(base,fibers,reps):
    records=base['result']['local_moment_tables']
    assert len(records)==2
    invariant={};exception=None;checks=0
    for side,record in enumerate(records):
        assert record['private']==list(PRIVATE[side])
        masks=record['validity_masks'];assert len(masks)==8
        for subset in range(4):
            table=record['subset_tables'][str(subset)]
            # Independent set counting from the inherited validity masks.
            expected=[sum(bool(mask>>word&1) and word&subset==subset for word in range(4)) for mask in masks]
            assert table==expected
            descends=True
            for fiber in fibers:
                values=[table[s] for s in fiber];checks+=len(fiber)
                if len(set(values))!=1:descends=False
            if descends:invariant[(side,subset)]=[table[r] for r in reps]
            else:
                assert exception is None and (side,subset)==(0,3)
                exception=dict(side=side,subset=subset,table=table,
                    orbit_sums=[sum(table[s] for s in fiber) for fiber in fibers])
    assert len(invariant)==7 and checks==64
    assert exception['table']==[1,1,1,1,0,1,1,1]
    assert exception['orbit_sums']==[2,2,1,2]
    wrong=[2*exception['table'][r] for r in reps]
    actual=sum(x*y for x,y in zip(exception['orbit_sums'],invariant[(1,0)]))
    sampled=sum(x*y for x,y in zip(wrong,invariant[(1,0)]))
    assert actual==25 and sampled==22
    return invariant,exception,dict(local_subset_counts_verified=64,fiber_value_checks=checks,
        invariant_messages=7,exceptional_messages=1,exceptional_moment_correct=actual,
        incorrect_representative_times_two_moment=sampled,
        exception_cannot_be_pointwise_sampled=True)


def acquire_multiplicities(fibers):
    result={}
    for count in range(3):
        for positions in combinations(range(3),count):
            values=[sum(all(s>>i&1 for i in positions) for s in fiber) for fiber in fibers]
            if not positions:assert values==[2]*4
            elif len(positions)==1:assert values==[1]*4
            else:
                i,j=positions
                expected=[]
                for q in range(4):
                    r,t=q&1,(q>>1)&1
                    parity=r if (i,j)==(0,1) else t if (i,j)==(0,2) else r^t
                    expected.append(1-parity)
                assert values==expected
            result[positions]=values
    # Verify the stronger stated fiber rule for every pin value, separately
    # from the all-one moment channels actually consumed by production.
    checked=0
    for count in range(3):
        for positions in combinations(range(3),count):
            for bits in product((0,1),repeat=count):
                for q,fiber in enumerate(fibers):
                    literal=sum(all(((s>>i)&1)==b for i,b in zip(positions,bits)) for s in fiber)
                    if count==0:expected=2
                    elif count==1:expected=1
                    else:
                        r,t=q&1,(q>>1)&1
                        parity=r if positions==(0,1) else t if positions==(0,2) else r^t
                        expected=int((bits[0]^bits[1])==parity)
                    assert literal==expected;checked+=1
    return result,checked


def independent_moments(invariant,exception,multiplicities):
    records=[];values={}
    for indices in MOMENTS:
        subsets=[sum(1<<j for j,i in enumerate(private) if i in indices) for private in PRIVATE]
        shared=tuple(j for j,i in enumerate(SEPARATOR) if i in indices)
        if subsets[0]==3:
            assert indices==(0,4) and not shared and subsets[1]==0
            terms=[a*b for a,b in zip(exception['orbit_sums'],invariant[(1,0)])]
            mode='exceptional_pushforward'
        else:
            terms=[weight*a*b for weight,a,b in zip(multiplicities[shared],
                invariant[(0,subsets[0])],invariant[(1,subsets[1])])]
            mode='invariant_fiber'
        total=sum(terms);values[indices]=total
        records.append(dict(variables=list(indices),private_subsets=subsets,
            separator_positions=list(shared),contributions=terms,count=total,mode=mode))
    assert len(values)==29 and values[()]==84 and values[(0,4)]==25
    return records,values


def independent_queries(values):
    rows=[]
    for degree in range(3):
        for indices in combinations(range(7),degree):
            for bits in product((0,1),repeat=degree):
                # Inclusion-exclusion over zero pins, independent of the
                # producer's four explicit two-pin branches.
                ones=tuple(i for i,b in zip(indices,bits) if b)
                zeros=tuple(i for i,b in zip(indices,bits) if not b)
                count=0
                for size in range(len(zeros)+1):
                    for chosen in combinations(zeros,size):
                        count+=(-1)**size*values[tuple(sorted(ones+chosen))]
                rows.append(dict(pins=[list(pin) for pin in zip(indices,bits)],count=count,parity=count%2))
    assert len(rows)==99
    return rows


def verify(saved,base,prior):
    fibers,reps,masks=acquire_fibers()
    invariant,exception,local_checks=acquire_messages(base,fibers,reps)
    multiplicities,fiber_pin_checks=acquire_multiplicities(fibers)
    moments,values=independent_moments(invariant,exception,multiplicities)
    queries=independent_queries(values)
    result=saved['result'];assert result['status']=='complete' and result['total']==84
    assert result['invariant_messages']==[dict(side=side,subset=subset,values=table,checked_pairs=4)
                                         for (side,subset),table in invariant.items()]
    assert result['exceptional_message']==dict(side=0,subset=3,source_values=exception['table'],
        fiber_sums=exception['orbit_sums'],representative_values=[exception['table'][s] for s in reps])
    assert result['multiplicities']==[dict(shared_positions=list(positions),counts=counts)
                                     for positions,counts in multiplicities.items()]
    expected=[];active=doublings=0
    for moment,old in zip(moments,base['result']['moments']):
        assert moment['variables']==old['variables']
        exceptional=moment['mode']=='exceptional_pushforward'
        mu=[1]*4 if exceptional else multiplicities[tuple(moment['separator_positions'])]
        active+=sum(bool(x) for x in mu);doublings+=sum(x==2 for x in mu)
        # Every new contribution equals the sum of the two old contributions
        # in this fiber, not merely the same eventual total.
        grouped=[sum(old['separator_contributions'][s] for s in fiber) for fiber in fibers]
        assert moment['contributions']==grouped and moment['count']==old['count']
        expected.append(dict(variables=moment['variables'],shared_positions=moment['separator_positions'],
            private_subsets=moment['private_subsets'],mode='pushed_noninvariant_left' if exceptional else 'invariant_messages',
            applied_multiplicities=mu,quotient_contributions=moment['contributions'],count=moment['count']))
    assert active==110 and doublings==40
    assert result['moments']==expected
    assert [dict(variables=m['variables'],count=m['count']) for m in moments]==prior['checked_moments']
    assert result['queries']==queries==base['result']['queries']
    assert [dict(pins=q['pins'],count=q['count']) for q in queries]==prior['checked_queries']
    assert result['work']==dict(source_separator_labels_checked=8,local_count_entries_inspected=64,
        scalar_invariance_comparisons=28,exceptional_fiber_additions=4,multiplicity_table_entries=28,
        moment_plans=29,quotient_plan_visits=116,conditional_products=110,conditional_additions=110,
        multiplicity_doublings=40,query_additions=21,query_subtractions=91,
        new_polynomial_evaluations=0,new_full_assignment_evaluations=0)
    comparison=result['comparison']
    assert {key:comparison[key] for key in ('moment_agreements','query_agreements','old_products',
        'new_products','old_separator_visits','new_quotient_visits')}==dict(moment_agreements=29,
        query_agreements=99,old_products=154,new_products=110,old_separator_visits=232,new_quotient_visits=116)
    assert result['correctness_control']==dict(private_pair=[0,4],correct_pushforward=25,
        wrong_representative_times_two=22,extra_diagnostic_products=4,
        extra_diagnostic_doublings=4,extra_diagnostic_additions=4)
    assert result['logical_representation']==dict(quotient_local_entries=32,count_bits=4,
        multiplicity_entries=28,multiplicity_bits=2,retained_moments=29,moment_bits=8,
        optional_contributions=116,contribution_bits=6,materialized_queries=99,query_count_bits=8)
    assert all(0<=x<16 for table in invariant.values() for x in table)
    assert all(0<=x<16 for x in exception['orbit_sums'])
    assert all(0<=x<64 for m in moments for x in m['contributions'])
    assert all(0<=x<256 for x in values.values())
    return dict(all_passed=True,fibers=fibers,representatives=reps,fiber_masks=masks,
        local_messages=local_checks,fiber_pin_cases=fiber_pin_checks,
        all_one_multiplicity_entries=28,grouped_contribution_equalities=116,
        matched_moments=29,matched_queries=99,matched_query_parities=99,total=84,
        zero_queries=sum(q['count']==0 for q in queries),odd_queries=sum(q['parity'] for q in queries),
        full_assignment_evaluations=0,polynomial_evaluations=0,
        checked_moments=[dict(variables=m['variables'],count=m['count']) for m in moments],
        checked_queries=queries,production_work=result['work'],diagnostic_control=result['correctness_control'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=HERE/'results/shared-boundary-syndrome-checks.json')
    parser.add_argument('--output',type=Path,default=HERE/'results/shared-boundary-syndrome-audit.json')
    args=parser.parse_args()
    saved,binding=load_json(args.input)
    assert saved['schema']=='shared-boundary-syndrome-v1' and saved['all_completed']
    assert sha256((HERE/'shared_boundary_syndrome.py').read_bytes()).hexdigest()==saved['source_sha256']
    base,base_binding=load_json(HERE/saved['inherited_moments']['path'])
    prior,prior_binding=load_json(HERE/saved['inherited_independent_audit']['path'])
    assert base_binding==saved['inherited_moments'] and prior_binding==saved['inherited_independent_audit']
    assert base['schema']=='shared-boundary-moments-v1' and base['all_completed']
    assert prior['schema']=='shared-boundary-moments-audit-v1' and prior['all_passed']
    assert prior['producer_result_binding']==base_binding
    assert prior['producer_source_sha256']==base['source_sha256']
    assert sha256((HERE/'shared_boundary_moments.py').read_bytes()).hexdigest()==base['source_sha256']
    assert sha256((HERE/'check_shared_boundary_moments.py').read_bytes()).hexdigest()==prior['auditor_sha256']
    assert saved['inherited_work']==base['result']['work']
    assert saved['inherited_acquisition']==base['inherited_acquisition']
    # Verify the retained earlier input chain without rerunning its literal
    # validation or importing any producer.
    shared,shared_binding=load_json(HERE/base['inherited_result']['path'])
    assert shared_binding==base['inherited_result']==prior['frozen_shared_input_binding']
    assert sha256((HERE/'shared_boundary_tensor.py').read_bytes()).hexdigest()==shared['source_sha256']
    for field in ('inherited_result','inherited_audit'):
        _,old_binding=load_json(HERE/shared[field]['path'])
        assert old_binding==shared[field]
    declaration=saved['declaration']
    assert declaration['separator']==list(SEPARATOR) and declaration['private']==[list(p) for p in PRIVATE]
    assert declaration['quotient_forms']==[[0,1],[0,2]]
    assert declaration['representatives']==[0,2,4,6] and declaration['fiber_masks']==[129,36,24,66]
    assert declaration['exceptional_message']==dict(side=0,subset=3)
    checks=verify(saved,base,prior)
    audit=dict(schema='shared-boundary-syndrome-audit-v1',all_passed=True,no_producer_imports=True,
        auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        producer_source_sha256=saved['source_sha256'],producer_result_binding=binding,
        inherited_moment_binding=base_binding,inherited_independent_audit_binding=prior_binding,
        inherited_auditor_source_sha256=prior['auditor_sha256'],checks=checks,
        scope='Independent finite-fiber reconstruction and comparison with all previously certified moments/queries. No new polynomial or full-assignment enumeration; no factor-count inference from relaxation counts.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,total=checks['total'],moments=29,queries=99,
        invariant_messages=7,exceptional_messages=1,fiber_pin_cases=checks['fiber_pin_cases'],
        grouped_contributions=116,wrong_moment=22,correct_moment=25,
        full_assignment_evaluations=0),sort_keys=True))


if __name__=='__main__':
    main()
