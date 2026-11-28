#!/usr/bin/env python3
"""All one/two-bit restrictions from one frozen shared-separator tensor.

Reuses local validity masks; performs no new polynomial evaluations or
full-assignment enumeration. Independent replay is a separate program.
"""
import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE/'results/shared-boundary-tensor-checks.json'
SEPARATOR = (1,2,3)
PRIVATE = ((0,4),(5,6))


def declaration():
    moments = [list(indices) for degree in range(3) for indices in combinations(range(7),degree)]
    queries = [dict(pins=list(zip(indices,values))) for degree in range(3)
               for indices in combinations(range(7),degree)
               for values in product((0,1),repeat=degree)]
    assert len(moments)==29 and len(queries)==99
    return dict(variables=7,separator=list(SEPARATOR),private=[list(x) for x in PRIVATE],
        moments=moments,queries=queries,selection='Every subset of at most two distinct middle bits, with every Boolean pin value; fixed before contraction.')


def compile_moments(base,plan):
    source=base['contraction']
    assert source['separator_assignments']==8 and source['full_variable_count']==7
    local=[]
    for entry,private in zip(source['local_factors'],PRIVATE):
        assert tuple(entry['separator'])==SEPARATOR and tuple(entry['private'])==private
        masks=entry['private_validity_masks']
        assert len(masks)==8 and all(type(m) is int and 0<=m<16 for m in masks)
        assert entry['table']==[m.bit_count() for m in masks]
        tables={0:list(entry['table'])}
        # Assignment index is bit0 + 2*bit1. These masks select the
        # monomials x0, x1 and x0*x1 of the private pair.
        for subset,filter_mask in ((1,10),(2,12),(3,8)):
            tables[subset]=[(mask & filter_mask).bit_count() for mask in masks]
        local.append(dict(private=list(private),validity_masks=list(masks),
                          subset_tables={str(k):v for k,v in tables.items()}))
    assert len(local)==2
    work=dict(reused_empty_count_checks=16,private_mask_intersections=48,
        private_mask_popcounts=48,moment_plans=29,moment_variable_occurrences=49,
        separator_plan_visits=0,separator_bit_tests=0,
        conditional_products=0,conditional_additions=0,
        query_additions=0,query_subtractions=0,
        new_polynomial_evaluations=0,new_full_assignment_evaluations=0)
    records=[];values={}
    for indices in plan['moments']:
        shared_positions=[j for j,i in enumerate(SEPARATOR) if i in indices]
        private_subsets=[sum(1<<j for j,i in enumerate(private) if i in indices) for private in PRIVATE]
        contributions=[];total=0
        for shared_word in range(8):
            work['separator_plan_visits']+=1
            compatible=True
            for position in shared_positions:
                work['separator_bit_tests']+=1
                if not (shared_word>>position&1):
                    compatible=False
                    break
            value=0
            if compatible:
                left=local[0]['subset_tables'][str(private_subsets[0])][shared_word]
                right=local[1]['subset_tables'][str(private_subsets[1])][shared_word]
                value=left*right
                total+=value
                work['conditional_products']+=1
                work['conditional_additions']+=1
            contributions.append(value)
        records.append(dict(variables=indices,private_subsets=private_subsets,
                            separator_contributions=contributions,count=total))
        values[tuple(indices)]=total
    Z=values[()]
    assert Z==source['shared_count']
    queries=[]
    for query in plan['queries']:
        pins=query['pins']
        if not pins:
            count=Z
        elif len(pins)==1:
            i,bit=pins[0]
            if bit:
                count=values[(i,)]
            else:
                count=Z-values[(i,)];work['query_subtractions']+=1
        else:
            (i,left),(j,right)=pins
            pair=values[(i,j)]
            if left and right:
                count=pair
            elif left:
                count=values[(i,)]-pair;work['query_subtractions']+=1
            elif right:
                count=values[(j,)]-pair;work['query_subtractions']+=1
            else:
                count=Z+pair-values[(i,)]-values[(j,)]
                work['query_additions']+=1;work['query_subtractions']+=2
        assert 0<=count<=Z
        queries.append(dict(pins=pins,count=count,parity=count&1))
    assert work['separator_plan_visits']==232
    assert work['conditional_products']==work['conditional_additions']==154
    assert work['query_additions']==21 and work['query_subtractions']==91
    return dict(status='complete',local_moment_tables=local,moments=records,
        queries=queries,total=Z,work=work,
        logical_representation=dict(inherited_validity_bits=64,
            local_subset_count_entries=64,count_entry_bits=3,
            newly_constructed_local_count_entries=48,
            retained_global_moments=29,moment_count_bits=8,
            materialized_query_records=99,query_count_bits=8,
            optional_contribution_records=232,contribution_bits=5),
        scope='Exact queries for the acquired two-relation boundary; no new cubic evaluations, full-domain enumeration, factor search or general representation-width claim.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/shared-boundary-moments-checks.json')
    args=parser.parse_args()
    plan=declaration()
    if BASE.stat().st_size > 131072:
        raise ValueError('fixed inherited artifact cap exceeded')
    raw=BASE.read_bytes();base=json.loads(raw)
    assert base['schema']=='shared-boundary-tensor-v1' and base['all_passed']
    producer=HERE/'shared_boundary_tensor.py'
    assert sha256(producer.read_bytes()).hexdigest()==base['source_sha256']
    result=compile_moments(base,plan)
    saved=dict(schema='shared-boundary-moments-v1',all_completed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        declaration=plan,inherited_result=dict(path=str(BASE.relative_to(HERE)),
            bytes=len(raw),sha256=sha256(raw).hexdigest()),
        inherited_producer_sha256=base['source_sha256'],
        inherited_preimage=base['inherited_result'],inherited_audit=base['inherited_audit'],
        inherited_acquisition=dict(extraction=base['extraction'],local_work=base['contraction']['work'],
            scope='Paid earlier source acquisition, exact preimage and64 local cubic evaluations; reuse does not erase those costs.'),
        result=result,
        accounting_scope='Selected exact loop operations and packed payload dimensions; inherited work, Python objects, parsing, validation, record construction and serialization are separate.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(total=result['total'],moments=len(result['moments']),queries=len(result['queries']),work=result['work']),sort_keys=True))


if __name__=='__main__':
    main()
