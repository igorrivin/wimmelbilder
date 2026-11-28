#!/usr/bin/env python3
"""Independent finite replay of shared-boundary moments and pin queries.

No producer module is imported.  Full seven-bit enumeration below is
explicitly an audit operation performed after production, never an input
to the local-table moment computation.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
SHARED=HERE/'results/shared-boundary-tensor-checks.json'
SEPARATOR=(1,2,3)
PRIVATE=((0,4),(5,6))
MOMENT_MASKS=[0]+[1<<i for i in range(7)]+[(1<<i)|(1<<j) for i,j in combinations(range(7),2)]


def load_json(path,limit=4<<20):
    assert path.stat().st_size<=limit
    raw=path.read_bytes()
    return json.loads(raw),dict(path=str(path.relative_to(HERE)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def value(polynomial,point):
    return sum(int(point&term==term) for term in polynomial)%2


def embed(indices,word):
    answer=0
    for j,index in enumerate(indices):
        if word>>j&1:answer |= 1<<index
    return answer


def support(polynomial):
    return tuple(i for i in range(7) if any(term>>i&1 for term in polynomial))


def query_family():
    queries=[()]
    queries.extend(((i,bit),) for i in range(7) for bit in (0,1))
    queries.extend(((i,a),(j,b)) for i,j in combinations(range(7),2) for a,b in product((0,1),repeat=2))
    assert len(queries)==len(set(queries))==99
    return queries


def independently_acquire(shared):
    assert shared['schema']=='shared-boundary-tensor-v1' and shared['all_passed']
    old_source=HERE/'shared_boundary_tensor.py'
    assert sha256(old_source.read_bytes()).hexdigest()==shared['source_sha256']
    source,source_binding=load_json(HERE/shared['inherited_result']['path'])
    prior,prior_binding=load_json(HERE/shared['inherited_audit']['path'])
    assert source_binding==shared['inherited_result'] and prior_binding==shared['inherited_audit']
    assert prior['all_passed'] and prior['producer_result_binding']['decoded_sha256']==source_binding['sha256']
    assert sha256((HERE/'higher_boundary_completion.py').read_bytes()).hexdigest()==source['source_sha256']
    assert sha256((HERE/'check_higher_boundary_completion.py').read_bytes()).hexdigest()==prior['auditor_sha256']
    diagnostic=next(t for t in prior['trials'] if t['source_trial']==14)['exact_boundary_diagnostics']
    polys=diagnostic['endpoint_reduced_polynomials']
    assert len(polys)==2 and diagnostic['exact_boundary_zero_count']==84
    local=[];tests=evaluations=0
    for private in PRIVATE:
        scope=tuple(sorted(SEPARATOR+private))
        polynomial=next(p for p in polys if support(p)==scope)
        masks=[];counts=[];valid_words=[];moments=[]
        for s in range(8):
            valid=[]
            for word in range(4):
                point=embed(SEPARATOR,s)|embed(private,word)
                evaluations+=1;tests+=len(polynomial)
                if value(polynomial,point)==0:valid.append(word)
            mask=sum(1<<word for word in valid)
            masks.append(mask);counts.append(len(valid));valid_words.append(valid)
            # Ordinary finite set counting, independently of packed-popcount
            # acquisition in the new producer.
            moments.append([sum(word&required==required for word in valid) for required in range(4)])
        stored=next(row for row in shared['contraction']['local_factors'] if row['private']==list(private))
        assert stored['polynomial']==polynomial and stored['scope']==list(scope)
        assert stored['separator']==list(SEPARATOR)
        assert stored['table']==counts and stored['private_validity_masks']==masks
        local.append(dict(private=list(private),polynomial=polynomial,scope=list(scope),
            valid_words=valid_words,masks=masks,counts=counts,moments=moments))
    total=sum(a*b for a,b in zip(local[0]['counts'],local[1]['counts']))
    assert total==shared['contraction']['shared_count']==84
    return local,dict(local_polynomial_evaluations=evaluations,local_monomial_tests=tests,
        validated_source_masks=16,validated_local_counts=16,prior_independent_count=84,
        inherited_producer_source_sha256=shared['source_sha256'],
        prior_independent_audit_binding=prior_binding,prior_source_result_binding=source_binding)


def conditional_moments(local):
    moments={};visits=active=0
    for mask in MOMENT_MASKS:
        total=0
        for s in range(8):
            visits+=1
            shared=embed(SEPARATOR,s)
            shared_required=mask & sum(1<<i for i in SEPARATOR)
            if shared&shared_required!=shared_required:continue
            active+=1
            count=[]
            for factor,private in zip(local,PRIVATE):
                selected=sum(((mask>>i)&1)<<j for j,i in enumerate(private))
                count.append(factor['moments'][s][selected])
            total+=count[0]*count[1]
        moments[mask]=total
    assert visits==232 and active==154 and moments[0]==84
    return moments,dict(moment_count=29,separator_plan_visits=visits,compatible_contributions=active)


def conditional_query(local,pins):
    total=0
    for s in range(8):
        shared=embed(SEPARATOR,s)
        if any(((shared>>i)&1)!=bit for i,bit in pins if i in SEPARATOR):continue
        counts=[]
        for factor,private in zip(local,PRIVATE):
            local_pins=[(private.index(i),bit) for i,bit in pins if i in private]
            counts.append(sum(all(((word>>j)&1)==bit for j,bit in local_pins)
                              for word in factor['valid_words'][s]))
        total+=counts[0]*counts[1]
    return total


def inverse_moment_query(moments,pins):
    if not pins:return moments[0]
    if len(pins)==1:
        i,b=pins[0]
        return moments[1<<i] if b else moments[0]-moments[1<<i]
    (i,a),(j,b)=pins
    ij=moments[(1<<i)|(1<<j)]
    if a and b:return ij
    if a:return moments[1<<i]-ij
    if b:return moments[1<<j]-ij
    return moments[0]+ij-moments[1<<i]-moments[1<<j]


def literal_audit(local,moments):
    """Independent post-result enumeration, explicitly charged here."""
    valid=[];tests=0
    for point in range(128):
        zero=[]
        for row in local:
            tests+=len(row['polynomial'])
            zero.append(value(row['polynomial'],point)==0)
        if all(zero):valid.append(point)
    assert len(valid)==84
    literal_moments={mask:sum(point&mask==mask for point in valid) for mask in MOMENT_MASKS}
    assert literal_moments==moments
    queries=[];pin_checks=0
    for pins in query_family():
        count=0
        for point in valid:
            accepted=True
            for i,bit in pins:
                pin_checks+=1
                if ((point>>i)&1)!=bit:accepted=False;break
            count+=accepted
        coupled=conditional_query(local,pins)
        inverted=inverse_moment_query(moments,pins)
        assert count==coupled==inverted
        queries.append(dict(pins=[list(pin) for pin in pins],count=count))
    return queries,dict(full_assignment_evaluations=128,full_local_polynomial_evaluations=256,
        full_monomial_tests=tests,literal_valid_words=len(valid),literal_moment_tests=29*len(valid),
        literal_query_candidate_visits=99*len(valid),literal_pin_tests=pin_checks,
        conditional_query_comparisons=99,
        valid_word_sha256=sha256(bytes(valid)).hexdigest(),
        scope='Independent post-production audit; no full assignment enumeration is attributed to production.')


def verify_result(saved,local,moments,queries):
    assert saved['status']=='complete' and saved['total']==84
    assert len(saved['local_moment_tables'])==2
    for actual,expected in zip(saved['local_moment_tables'],local):
        assert actual==dict(private=expected['private'],validity_masks=expected['masks'],
            subset_tables={str(subset):[row[subset] for row in expected['moments']] for subset in range(4)})
    assert len(saved['moments'])==29
    bit_tests=0;contribution_entries=0
    for mask,record in zip(MOMENT_MASKS,saved['moments']):
        indices=[i for i in range(7) if mask>>i&1]
        subsets=[sum(((mask>>i)&1)<<j for j,i in enumerate(private)) for private in PRIVATE]
        expected=[]
        for s in range(8):
            accepted=True
            for j,i in enumerate(SEPARATOR):
                if mask>>i&1:
                    bit_tests+=1
                    if not s>>j&1:accepted=False;break
            count=0 if not accepted else local[0]['moments'][s][subsets[0]]*local[1]['moments'][s][subsets[1]]
            expected.append(count);contribution_entries+=1
        assert record==dict(variables=indices,private_subsets=subsets,
                           separator_contributions=expected,count=moments[mask])
    assert contribution_entries==232 and bit_tests==156
    assert len(saved['queries'])==99
    assert saved['queries']==[dict(row,parity=row['count']%2) for row in queries]
    expected_work=dict(reused_empty_count_checks=16,private_mask_intersections=48,
        private_mask_popcounts=48,moment_plans=29,moment_variable_occurrences=49,
        separator_plan_visits=232,separator_bit_tests=156,conditional_products=154,
        conditional_additions=154,query_additions=21,query_subtractions=91,
        new_polynomial_evaluations=0,new_full_assignment_evaluations=0)
    assert saved['work']==expected_work
    assert saved['logical_representation']==dict(inherited_validity_bits=64,
        local_subset_count_entries=64,count_entry_bits=3,newly_constructed_local_count_entries=48,
        retained_global_moments=29,moment_count_bits=8,materialized_query_records=99,
        query_count_bits=8,optional_contribution_records=232,contribution_bits=5)
    assert all(0<=x<=4 for factor in local for row in factor['moments'] for x in row)
    assert all(0<=x<128 for x in moments.values())
    assert all(0<=row['count']<=84 for row in queries)
    return dict(verified_local_subset_counts=64,verified_global_moments=29,
        verified_separator_contributions=232,verified_queries=99,
        verified_query_parities=99,baseline_queries=1,unary_queries=14,two_distinct_bit_queries=84,
        first_moments=[moments[1<<i] for i in range(7)],
        unary_count_range=[min(row['count'] for row in queries if len(row['pins'])==1),
                           max(row['count'] for row in queries if len(row['pins'])==1)],
        binary_count_range=[min(row['count'] for row in queries if len(row['pins'])==2),
                            max(row['count'] for row in queries if len(row['pins'])==2)],
        zero_queries=sum(row['count']==0 for row in queries),
        odd_queries=sum(row['count']%2 for row in queries),
        production_work_verified=expected_work,
        scope='Exact restricted counts for the acquired two-relation relaxation only; no original factor-pair count or recovery inference.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=HERE/'results/shared-boundary-moments-checks.json')
    parser.add_argument('--output',type=Path,default=HERE/'results/shared-boundary-moments-audit.json')
    args=parser.parse_args()
    saved,binding=load_json(args.input)
    assert saved['schema']=='shared-boundary-moments-v1' and saved['all_completed']
    producer_path=HERE/'shared_boundary_moments.py'
    assert sha256(producer_path.read_bytes()).hexdigest()==saved['source_sha256']
    base,base_binding=load_json(SHARED)
    assert saved['inherited_result']==base_binding
    assert saved['inherited_producer_sha256']==base['source_sha256']
    assert saved['inherited_preimage']==base['inherited_result']
    assert saved['inherited_audit']==base['inherited_audit']
    assert saved['inherited_acquisition']['extraction']==base['extraction']
    assert saved['inherited_acquisition']['local_work']==base['contraction']['work']
    plan=saved['declaration']
    assert plan['variables']==7 and plan['separator']==list(SEPARATOR)
    assert plan['private']==[list(p) for p in PRIVATE]
    assert plan['moments']==[[i for i in range(7) if mask>>i&1] for mask in MOMENT_MASKS]
    assert plan['queries']==[dict(pins=[list(pin) for pin in pins]) for pins in query_family()]
    local,acquisition=independently_acquire(base)
    moments,contraction=conditional_moments(local)
    queries,literal=literal_audit(local,moments)
    verification=verify_result(saved['result'],local,moments,queries)
    result=dict(schema='shared-boundary-moments-audit-v1',all_passed=True,no_producer_imports=True,
        auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        producer_source_sha256=saved['source_sha256'],producer_result_binding=binding,
        frozen_shared_input_binding=base_binding,independent_mask_reconstruction=acquisition,
        independent_conditional_contraction=contraction,independent_literal_audit=literal,
        verification=verification,
        checked_moments=[dict(variables=[i for i in range(7) if mask>>i&1],count=moments[mask]) for mask in MOMENT_MASKS],
        checked_queries=queries,
        scopes=dict(production_new_polynomial_evaluations=0,production_full_assignment_evaluations=0,
            audit_only_local_polynomial_evaluations=64,audit_only_full_assignment_evaluations=128,
            masks_and_moments_replayed_without_factors=True,
            inherited_acquisition_costs_remain_separate=True,
            counts_are_for_acquired_relaxation_not_complete_multiplication=True))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,total=moments[0],moments=29,queries=99,
        first_moments=verification['first_moments'],unary_range=verification['unary_count_range'],
        binary_range=verification['binary_count_range'],zero_queries=verification['zero_queries'],
        odd_queries=verification['odd_queries'],audit_full_words=128),sort_keys=True))


if __name__=='__main__':
    main()
