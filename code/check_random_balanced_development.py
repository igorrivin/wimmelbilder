#!/usr/bin/env python3
"""Bounded predeclaration development controls, not an independent audit."""
from collections import Counter
from hashlib import sha256
from itertools import product
import argparse
import json
from pathlib import Path
from random import Random
import random_balanced_carry_tree as producer
from quadratic_phase_compiler import affine_polynomial, parity_terms
from rank_two_affine_compiler import polynomial_product

HERE = Path(__file__).resolve().parent


def run():
    counts = Counter()
    rng = Random(20261128)

    def witnessed(w):
        meter = producer.Meter()
        f = {k:affine_polynomial(w[k]) for k in producer.WITNESS_KEYS}
        q0 = parity_terms(polynomial_product(f['u0'],f['v0'],meter)+f['ell0'],meter)
        q1 = parity_terms(polynomial_product(f['u1'],f['v1'],meter)+f['ell1'],meter)
        q = parity_terms(q0+polynomial_product(f['L'],parity_terms(q0+q1,meter),meter),meter)
        return dict(polynomial=q,witness=w)

    def value(poly,word):
        return sum((word&m)==m for m in poly)%2

    models = [(0,0,[]),(2,2,[]),(2,1,[]),
              (2,1,[dict(polynomial=(2,),witness=None)]),
              (2,2,[dict(polynomial=(0,),witness=None)])]
    for variables in range(1,5):
        for _ in range(8):
            rows = [witnessed({k:rng.randrange(1 << (variables+1)) for k in producer.WITNESS_KEYS})
                    for _ in range(rng.randrange(1,4))]
            models.append((variables,rng.randrange(variables+1),rows))
    late_model = None
    for variables,width,records in models:
        truth = Counter()
        for word in range(1 << variables):
            if all(not value(r['polynomial'],word) for r in records):
                truth[word&((1 << width)-1)] ^= 1
        for order,source,seed in product(('ascending','descending'),('disjoint','overlap'),range(4)):
            result = producer.contract(variables,records,factor_width=width,seed=seed,
                                       order=order,source=source)
            assert result['status']=='complete',result
            actual = Counter()
            boundary = result['boundary']
            if not boundary['zero']:
                for bits in range(1 << len(boundary['live'])):
                    word = sum(((bits >> j)&1) << i for j,i in enumerate(boundary['live']))
                    original = sum((((r >> 1 & word).bit_count()+(r&1))%2) << j
                                   for j,r in enumerate(boundary['tracked_rows']))
                    answer = sum(all(((r >> 1 & word).bit_count()+(r&1))%2==0 for r in t['rows'])
                                 for t in boundary['terms'])%2
                    actual[original] ^= answer
            assert all(actual[x]==truth[x] for x in range(1 << width))
            counts['complete_contracts'] += 1
            counts['literal_boundary_values'] += 1 << width
            if result['tree_plan']['complete']:
                counts['complete_contract_plans'] += 1
            if len(result['trace'])>=3:
                late_model=(variables,width,records,order,source,seed,result)

    # Independent literal incidence calculations on a fixed bounded plan grid.
    plan_rng = Random(20261129)
    for leaves in range(13):
        for _ in range(4):
            masks=[plan_rng.randrange(8) for _ in range(leaves)]
            width=plan_rng.randrange(4)
            for seed in range(4):
                plan=producer.build_plan(masks,range(3),width,producer.Meter(),seed=seed)
                assert plan['complete']
                ledger=plan['random_ledger']
                assert ledger['proposal_limit']==(4*max(1,leaves-1)-1).bit_length()
                for cut in ledger['cuts']:
                    lo,hi=cut['lo'],cut['hi']
                    numerator=0
                    for boundary in range(cut['lower'],cut['upper']+1):
                        left=right=0
                        for mask in masks[lo:boundary]: left |= mask
                        for mask in masks[boundary:hi]: right |= mask
                        numerator += (left&right).bit_count()
                    assert cut['crossing_numerator']==numerator
                    assert cut['crossing_denominator']==cut['choices']
                    if cut['choices']==1:
                        assert cut['bits']==0 and not cut['proposals']
                    counts['local_crossing_laws'] += 1
                for variable in range(3):
                    occurrences=[i for i,mask in enumerate(masks) if mask >> variable & 1]
                    item=plan['occurrences'][variable]
                    assert item['positions']==occurrences
                    if variable < width:
                        assert item['owner'] is None
                    else:
                        containing=[n for n in plan['nodes'] if not occurrences or
                                    n['lo']<=occurrences[0]<=occurrences[-1]<n['hi']]
                        owner=plan['nodes'][item['owner']]
                        assert owner['id']==(min(containing,key=lambda n:n['hi']-n['lo'])['id']
                                             if occurrences else plan['root'])
                counts['random_plans'] += 1

    # Every finite raw stream of two proposals, including unused suffixes.
    for choices in range(1,9):
        bits=(choices-1).bit_length()
        radix=1 << bits
        accepted=Counter()
        failures=0
        for values in product(range(radix),repeat=2):
            it=iter(values)
            calls=[]
            def draw(width):
                calls.append(width)
                return next(it)
            ledger=producer.new_random_ledger(0)
            ledger.update(proposal_limit=2,leaf_count=1)
            cut=dict(choices=choices,lower=7,proposals=[],accepted_cut=None)
            try:
                result=producer.sample_cut(cut,ledger,draw,producer.Meter())
                accepted[result-7] += 1
            except producer.ResourceLimit as error:
                assert str(error)=='random_cut_proposals'
                assert cut['status']=='proposal_limit' and len(cut['proposals'])==2
                failures += 1
            assert ledger['actual_proposals']==len(calls)==len(cut['proposals'])
            assert ledger['actual_random_bits']==sum(calls)
            if choices==1: assert not calls
            counts['finite_sampler_streams'] += 1
        assert failures==(radix-choices)**2
        assert len(set(accepted.values()))==1
        assert len(accepted)==choices
        counts['finite_sampler_laws'] += 1

    # A gap is not filled by clipping global extrema to an interval.
    record={}
    producer.local_statistics([dict(variable=0,positions=[0,5],protected=False)],
                              1,5,3,3,record,producer.Meter())
    assert record['crossing_numerator']==0 and record['local_occurrences']==[]
    counts['gap_regressions'] += 1

    # Force all proposals to reject at the six-leaf root (K=3).
    plan=producer.new_plan()
    ledger=producer.new_random_ledger(0)
    try:
        producer.build_plan([1]*6,[0],0,producer.Meter(),seed=0,plan=plan,
                            random_ledger=ledger,getrandbits=lambda bits:(1 << bits)-1)
        raise AssertionError('expected sampler cap')
    except producer.ResourceLimit as error:
        assert str(error)=='random_cut_proposals'
        assert not plan['complete'] and plan['nodes'][0]['stage']=='sampling'
        assert ledger['actual_proposals']==ledger['proposal_limit']==5
        assert ledger['actual_random_bits']==10 and ledger['rejections']==5
        counts['forced_sampler_caps'] += 1

    # All step prefixes of one actual seeded plan retain the draw ledger.
    masks=[1,2,1,4,2,4]
    full_meter=producer.Meter()
    full=producer.build_plan(masks,range(3),0,full_meter,seed=0)
    for limit in range(full_meter.work['steps']):
        plan=producer.new_plan(); ledger=producer.new_random_ledger(0)
        try:
            producer.build_plan(masks,range(3),0,producer.Meter(dict(max_steps=limit)),
                                seed=0,plan=plan,random_ledger=ledger)
            raise AssertionError('expected step cap')
        except producer.ResourceLimit as error:
            assert str(error)=='steps' and not plan['complete']
            proposals=[p for c in ledger['cuts'] for p in c['proposals']]
            assert len(proposals)==ledger['actual_proposals']
            assert sum(p['bits'] for p in proposals)==ledger['actual_random_bits']
            counts['plan_step_cap_prefixes'] += 1

    assert late_model is not None
    v,w,records,order,source,seed,full=late_model
    for caps in (dict(max_steps=0),dict(max_variables=0),dict(max_equations=0),
                 dict(max_steps=full['work']['steps']-1)):
        capped=producer.contract(v,records,factor_width=w,seed=seed,order=order,source=source,caps=caps)
        assert capped['status']=='resource_limit' and 'boundary' not in capped
        assert capped['random_ledger']['seed']==seed and 'tree_plan' in capped
        counts['contract_resource_controls'] += 1
    names=('check_random_balanced_development.py','random_balanced_carry_tree.py','balanced_carry_tree.py',
           'common_hull_xor.py','carry_state_parity_compiler.py','quadratic_phase_compiler.py')
    return dict(schema='random-balanced-development-v1',status='pass',counts=dict(counts),
                sources={n:sha256((HERE/n).read_bytes()).hexdigest() for n in names},
                earlier_disclosed_smokes=dict(identity_contracts=1,six_leaf_plans=1),
                scope='Producer development controls on synthetic sources and exact finite plans; not independent audit or public factor calls.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
