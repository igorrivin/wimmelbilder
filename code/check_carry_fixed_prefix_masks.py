#!/usr/bin/env python3
"""Literal small checks and predeclared public large prefix-relaxation controls."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from random import Random
from time import perf_counter
import carry_fixed_prefix_masks as producer

HERE=Path(__file__).resolve().parent


def literal_states(a,t,v):
    state=0
    selectors=0
    states=[0]
    for j in range(t):
        digit=(v >> j)&1
        selector=(digit+state)&1
        outgoing=(state+selector*a-digit)//2
        assert 2*outgoing+digit==state+selector*a and 0<=outgoing<a
        selectors |= selector << j
        state=outgoing
        states.append(state)
    return selectors,states


def accepted(a,params,counts):
    if not a&1: return False
    selectors,states=literal_states(a,params['t'],params['v'])
    counts['literal_row_steps']+=params['t']
    if selectors!=params['c']: return False
    if any(not L<=states[j]<U for j,L,U in params.get('state_intervals',())): return False
    if any(states[j]%(1 << u)!=d for j,u,d in params.get('state_low_prefixes',())): return False
    if any((a >> int(bit))&1!=value for bit,value in params.get('factor_pins',{}).items()): return False
    return True


def call(params):
    params=dict(params)
    params['factor_pins']={int(k):v for k,v in params.get('factor_pins',{}).items()}
    return producer.acquire(**params)


def small_checks():
    counts=Counter()
    models=[]
    for t in range(1,5):
        width=t+2
        for v in range(1,1 << t,2):
            for c in range(1,1 << t,2):
                for lower,upper in ((1,1 << width),(1 << (width-1),1 << width),(3,min(11,1 << width))):
                    common=dict(t=t,v=v,c=c,lower=lower,upper=upper,word_bits=width)
                    patterns=[{},dict(state_intervals=[(t,0,1 << (width-1))]),
                              dict(state_low_prefixes=[(t,2,0)]),
                              dict(state_intervals=[(max(1,t//2),0,1 << (width-1))],
                                   state_low_prefixes=[(t,2,1)],factor_pins={1:1,width-2:0}),
                              dict(state_intervals=[(0,1,2)]),
                              dict(state_low_prefixes=[(t,1,0),(t,1,1)])]
                    models.extend(dict(common,**pattern) for pattern in patterns)
    rng=Random(20261130)
    for _ in range(128):
        t=rng.randrange(1,7); width=t+2
        lower=rng.randrange(1,1 << width); upper=rng.randrange(lower,1 << width)
        lo=rng.randrange(1 << width); hi=rng.randrange(lo,1 << width)
        u=rng.randrange(width+1)
        models.append(dict(t=t,v=rng.randrange(1,1 << t,2),c=rng.randrange(1,1 << t,2),
            lower=lower,upper=upper,word_bits=width,
            state_intervals=[(rng.randrange(t+1),lo,hi)],
            state_low_prefixes=[(rng.randrange(t+1),u,rng.randrange(1 << u))],
            factor_pins={rng.randrange(width):rng.randrange(2) for _ in range(2)}))
    for params in models:
        expected=[a for a in range(params['lower'],params['upper']) if accepted(a,params,counts)]
        result=call(params)
        assert result['status']=='complete' and result['count']==len(expected),(params,result,expected)
        actual=[]
        for rank in range(result['count']):
            word=producer.unrank(result,rank)
            assert word['status']=='complete'
            actual.append(word['a'])
        assert actual==expected
        counts['small_models']+=1
        counts['small_unranks']+=len(actual)
    example=dict(t=2,v=1,c=1,lower=1,upper=64,word_bits=6)
    full=call(example)
    for limit in range(full['work']['steps']):
        capped=producer.acquire(**example,caps=dict(max_steps=limit))
        assert capped['status']=='resource_limit' and 'count' not in capped
        counts['acquisition_step_caps']+=1
    for caps in (dict(max_word_bits=5),dict(max_masks=0)):
        capped=producer.acquire(**example,state_intervals=[(1,0,64)],caps=caps)
        assert capped['status']=='resource_limit' and 'count' not in capped
        counts['other_caps']+=1
    sampled=producer.unrank(full,3)
    for limit in range(sampled['work']['steps']):
        capped=producer.unrank(full,3,caps=dict(max_steps=limit))
        assert capped['status']=='resource_limit' and 'a' not in capped
        counts['unrank_step_caps']+=1
    for kwargs in (dict(factor_pins={6:1}),dict(state_low_prefixes=[(1,7,0)]),dict(state_intervals=[(3,0,4)])):
        try:
            producer.acquire(**example,**kwargs)
            raise AssertionError('expected invalid mask rejection')
        except ValueError: counts['invalid_masks']+=1
    return dict(counts)


def declaration():
    fixture=HERE/'fixtures/orders-inputs.json'
    public=json.loads(fixture.read_text())
    models=[]
    for entry in public['models']:
        N=int(entry['N']); bits=N.bit_length()
        assert bits in (2048,4096) and N%2
        width=bits//2; t=width//2; Q=1 << t
        for recipe,c in (('one',1),('three',3),('all_ones',Q-1)):
            for masked in (False,True):
                params=dict(t=t,v=N%Q,c=c,lower=1 << (width-1),upper=1 << width,word_bits=width)
                if masked:
                    params.update(state_intervals=[(t,0,1 << (width-1))],
                                  state_low_prefixes=[(t,3,0)],
                                  factor_pins={width-2:0,t+4:0})
                models.append(dict(input_bits=bits,N=str(N),selector_recipe=recipe,masked=masked,parameters=params))
    return dict(schema='carry-fixed-prefix-declaration-v1',fixture_sha256=sha256(fixture.read_bytes()).hexdigest(),
                producer_sha256=sha256((HERE/'carry_fixed_prefix_masks.py').read_bytes()).hexdigest(),
                checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),models=models,
                rank_rule='0, count//2, count-1, deduplicated; none for zero count',
                scope='Only public N/bit lengths read; c is one/three/all-ones, never selected from factors. Prefix relaxations, not proper-factor counts.')


def independently_count_large(model):
    p=model['parameters']; t=p['t']; v=p['v']; c=p['c']; Q=1 << t
    lower,upper=p['lower'],p['upper']
    if not model['masked']:
        modulus=Q; residue=(v*pow(c,-1,modulus))%modulus
        lo=-((-(lower-residue))//modulus)
        hi=-((-(upper-residue))//modulus)
        return hi-lo,lambda rank:residue+modulus*(lo+rank)
    # One direct congruence modulo8Q and a single original-a upper bound,
    # followed by the explicitly selected bit-one-of-index zero filter.
    modulus=8*Q; residue=(v*pow(c,-1,modulus))%modulus
    upper=min(upper,(Q*(1 << (p['word_bits']-1))+v+c-1)//c,
              (1 << (p['word_bits']-1))+(1 << (p['word_bits']-2)))
    lo=max(0,-((-(lower-residue))//modulus))
    hi=max(0,-((-(upper-residue))//modulus))
    def below(bound): return 2*(bound//4)+min(bound%4,2)
    offset=below(lo)
    count=max(0,below(hi)-offset)
    def nth(rank):
        index=offset+rank
        j=4*(index//2)+index%2
        return residue+modulus*j
    return count,nth


def run(declared):
    assert declared==json.loads(json.dumps(declaration()))
    small=small_checks()
    records=[]
    diagnostics=Counter()
    for model in declared['models']:
        start=perf_counter()
        result=call(model['parameters'])
        acquisition_seconds=perf_counter()-start
        assert result['status']=='complete'
        expected,nth=independently_count_large(model)
        assert result['count']==expected
        ranks=sorted(set((0,expected//2,expected-1))) if expected else []
        readouts=[]
        for rank in ranks:
            sample=producer.unrank(result,rank)
            assert sample['status']=='complete' and sample['a']==nth(rank)
            assert accepted(sample['a'],model['parameters'],diagnostics)
            readouts.append(sample)
        records.append(dict(model=model,acquisition=result,acquisition_seconds=acquisition_seconds,
                            independently_counted=expected,readouts=readouts))
    return dict(schema='carry-fixed-prefix-checks-v1',status='pass',declaration=declared,
                small_checks=small,large_records=records,large_diagnostics=dict(diagnostics),
                scope='Independent literal small checks and separately derived closed counts/unranking on declared public large relaxations. No factor divisibility test.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--declare',type=Path)
    group.add_argument('--small',action='store_true')
    group.add_argument('--run',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.declare:
        args.declare.parent.mkdir(parents=True,exist_ok=True)
        args.declare.write_text(json.dumps(declaration(),indent=2,sort_keys=True)+'\n')
        print(json.dumps(dict(status='declared',models=12,path=str(args.declare))))
    elif args.small:
        print(json.dumps(small_checks(),sort_keys=True))
    else:
        if not args.output: parser.error('--run requires --output')
        result=run(json.loads(args.run.read_text()))
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
        print(json.dumps(dict(status=result['status'],small=result['small_checks'],large=len(result['large_records']),
                             nonempty=sum(r['acquisition']['count']>0 for r in result['large_records']),
                             large_diagnostics=result['large_diagnostics']),sort_keys=True))
