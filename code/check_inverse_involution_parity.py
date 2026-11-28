#!/usr/bin/env python3
"""Literal scaled-square parity, root, and rank checks; fixed large controls."""
import argparse
from collections import Counter
from hashlib import sha256,shake_256
import json
from pathlib import Path
import random
from time import perf_counter

import inverse_involution_parity as subject

HERE = Path(__file__).resolve().parent


def binding(path):
    path = Path(path).resolve(); raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def units(bits):
    return [0] if bits == 0 else list(range(1,1 << bits,2))


def literal_roots(target,bits):
    modulus = 1 << bits
    return tuple(value for value in units(bits) if value*value%modulus == target%modulus)


def rank_mod_two(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length()-1
            if pivot in basis: row ^= basis[pivot]
            else:
                basis[pivot] = row
                break
    return len(basis)


def small_controls():
    counts = Counter(); rank_records = []
    for bits in range(11):
        modulus = 1 << bits
        targets = [1] if bits == 0 else units(bits)
        for target in targets:
            expected = literal_roots(target,bits)
            work = {}
            actual = subject.odd_square_roots_mod_power_two(target,bits,work=work)
            assert actual == expected
            assert work.get('root_lift_steps',0) == (bits-3 if bits>=3 and target%8==1 else 0)
            counts['root_calls'] += 1
            counts['literal_root_candidates'] += len(units(bits))
    for bits in range(13):
        modulus = 1 << bits
        for value in units(bits):
            for representative in (value-modulus,value,value+modulus):
                inverse = subject.inverse_odd_mod_power_two(representative,bits)
                assert inverse == pow(representative,-1,modulus)
                assert representative*inverse%modulus == 1%modulus
                counts['inverse_calls'] += 1
    for bits in range(5):
        modulus = 1 << bits; group = units(bits)
        for N in group:
            for scale in group:
                for pattern in range(1 << len(group)):
                    S = {a for j,a in enumerate(group) if pattern>>j&1}
                    target = {scale*a%modulus for a in S}
                    exact = sum(a*b%modulus == N for a in S for b in target)
                    out = subject.scaled_square_parity(N,bits,scale,S.__contains__)
                    roots = [a for a in S if scale*a*a%modulus == N]
                    assert out['selected_roots'] == sorted(roots)
                    assert out['fixed_point_count'] == len(roots)
                    assert out['value_mod2'] == exact%2
                    counts['arbitrary_set_parity_calls'] += 1
                    counts['literal_pair_candidates'] += len(S)*len(target)
    rng = random.Random(271828182)
    for _ in range(4096):
        bits = rng.randrange(1,10); modulus = 1 << bits
        N,scale = (2*rng.randrange(-modulus,modulus)+1 for _ in range(2))
        target = N*pow(scale,-1,modulus)%modulus
        roots = literal_roots(target,bits)
        lo,hi = sorted([rng.randrange(modulus+1),rng.randrange(modulus+1)])
        out = subject.scaled_interval_parity(N,bits,scale,(lo,hi))
        assert out['selected_roots'] == [a for a in roots if lo<=a<hi]
        start = rng.randrange(modulus+1); step = rng.randrange(1,modulus+2)
        maximum = (modulus-1-start)//step+1 if start<modulus else 0
        length = rng.randrange(maximum+1)
        out = subject.scaled_progression_parity(N,bits,scale,start,step,length)
        assert out['selected_roots'] == [a for a in roots if a in range(start,start+step*length,step)]
        mask = rng.randrange(modulus); value = rng.randrange(modulus)&mask
        out = subject.scaled_bitmask_parity(N,bits,scale,mask,value)
        assert out['selected_roots'] == [a for a in roots if a&mask==value]
        counts['interval_wrapper_calls'] += 1
        counts['progression_wrapper_calls'] += 1
        counts['bitmask_wrapper_calls'] += 1
    for bits in range(1,8):
        modulus = 1 << bits; group = units(bits)
        rows = [sum(int(u*a*a%modulus==1)<<j for j,a in enumerate(group)) for u in group]
        rank = rank_mod_two(rows)
        expected = 1 if bits<=2 else 1 << (bits-3)
        assert rank == expected
        nonzero = [row for row in rows if row]
        assert len(nonzero) == expected
        assert all(not a&b for i,a in enumerate(nonzero) for b in nonzero[i+1:])
        rank_records.append(dict(bits=bits,columns=len(group),rank=rank,
                                 nonzero_rows=len(nonzero),fiber_size=1 if bits==1 else 2 if bits==2 else 4))
    # Exact obstruction for a fixed even-cardinality source: every XOR of
    # its scaled copies has even augmentation, so cannot equal a singleton.
    group = units(4); S = {1,3}
    translates = [sum(1<<group.index(u*a%16) for a in S) for u in group]
    span = {0}
    for row in translates: span |= {old^row for old in list(span)}
    assert all(row.bit_count()%2==0 for row in span) and 1 not in span
    counts['augmentation_span_elements'] = len(span)
    # A full residue-class source generates only unions of its scaled cosets.
    for bits in range(3,8):
        modulus=1<<bits; group=units(bits); S={a for a in group if a%4==1}
        translates={sum(1<<group.index(u*a%modulus) for a in S) for u in group}
        assert len(translates)==2 and rank_mod_two(translates)==2
        span={0}
        for row in translates:span|={old^row for old in list(span)}
        half=sum(1<<j for j,a in enumerate(group) if a<modulus//2)
        assert half not in span
        counts['coset_obstruction_cases']+=1
    malformed = [lambda:subject.odd_square_roots_mod_power_two(2,4),
        lambda:subject.odd_square_roots_mod_power_two(1,-1),
        lambda:subject.inverse_odd_mod_power_two(4,3),
        lambda:subject.scaled_square_parity(2,4,1,lambda _:True),
        lambda:subject.scaled_square_parity(1,4,2,lambda _:True),
        lambda:subject.scaled_square_parity(1,4,1,lambda _:2),
        lambda:subject.scaled_interval_parity(1,4,1,(-1,16)),
        lambda:subject.scaled_progression_parity(1,4,1,1,2,9),
        lambda:subject.scaled_bitmask_parity(1,4,1,3,4),
        lambda:subject.scaled_square_parity(1,True,1,lambda _:True)]
    for call in malformed:
        try:call()
        except ValueError:pass
        else:raise AssertionError('malformed input accepted')
    counts['malformed_calls']=len(malformed)
    return dict(counts=dict(counts),rank_records=rank_records)


def large_declaration():
    path=HERE/'results/large-carry-incidence-declaration.json'
    inputs=json.loads(path.read_text())['inputs']; cases=[]
    for item in inputs:
        bits=item['input_bits'];N=item['N'];modulus=1<<bits
        assert bits in (2048,4096) and N.bit_length()==bits and N&1
        known_root=int.from_bytes(shake_256(f'involution-root-{bits}'.encode()).digest((bits+7)//8),'little')& (modulus-1)
        known_root|=1
        inverse=pow(known_root,-1,modulus)
        scale=N*inverse*inverse%modulus
        source_masks=[dict(kind='interval',name='first_quarter',interval=[0,modulus//4]),
            dict(kind='interval',name='factor_length',interval=[1<<(bits//2-1),1<<(bits//2)]),
            dict(kind='interval',name='full_units',interval=[0,modulus]),
            dict(kind='progression',name='low_three_bits',start=1,step=8,length=modulus//8),
            dict(kind='progression',name='step_thirty',start=17,step=30,length=(modulus-18)//30+1),
            dict(kind='bitmask',name='canonical_root_chart',mask=(modulus//2)|3,value=1)]
        cases.append(dict(bits=bits,N=N,scale=scale,known_root=known_root,masks=source_masks,
                          nonsquare_scale=N*pow(3,-1,modulus)%modulus))
    return dict(schema='inverse-involution-declaration-v1',source_input=binding(path),cases=cases,
        bindings=dict(producer=binding(HERE/'inverse_involution_parity.py'),checker=binding(Path(__file__))),
        scope='Scaled-copy inverse-rectangle parity; public supplied scales. No factor readout or generic rectangle decomposition.',
        policy='Two actual 2048/4096-bit public N values. Known-root scales and six masks fixed before queries; one nonsquare-scale control per width.')


def large_controls(cases):
    records=[]
    for case in cases:
        bits,N,scale=case['bits'],case['N'],case['scale'];M=1<<bits;r=case['known_root']
        known=sorted({r,(-r)%M,(r+M//2)%M,(-r+M//2)%M})
        work={};started=perf_counter();queries=[]
        for mask in case['masks']:
            kind=mask['kind']
            if kind=='interval':
                lo,hi=mask['interval']; expected=[a for a in known if lo<=a<hi]
                answer=subject.scaled_interval_parity(N,bits,scale,mask['interval'],work=work)
            elif kind=='progression':
                start,step,length=(mask[key] for key in ('start','step','length'))
                expected=[a for a in known if a>=start and (a-start)%step==0 and (a-start)//step<length]
                answer=subject.scaled_progression_parity(N,bits,scale,start,step,length,work=work)
            else:
                expected=[a for a in known if a&mask['mask']==mask['value']]
                answer=subject.scaled_bitmask_parity(N,bits,scale,mask['mask'],mask['value'],work=work)
            assert answer['roots']==known and answer['selected_roots']==expected
            assert answer['fixed_point_count']==len(expected) and answer['value_mod2']==len(expected)%2
            if mask['name'] in ('first_quarter','canonical_root_chart'):assert answer['value_mod2']==1
            if mask['name'] in ('full_units','low_three_bits'):assert answer['value_mod2']==0
            queries.append(dict(mask=mask,answer=answer))
        empty=subject.scaled_interval_parity(N,bits,case['nonsquare_scale'],(0,M),work=work)
        assert empty['target']==3 and empty['roots']==[] and empty['value_mod2']==0
        assert work['membership_calls']==24 and work['root_lift_steps']==6*(bits-3)
        records.append(dict(bits=bits,N=N,scale=scale,known_roots=known,queries=queries,
                            nonsquare_control=empty,work=work,seconds=perf_counter()-started))
    return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/inverse-involution-controls.json')
    parser.add_argument('--declaration',type=Path,default=HERE/'results/inverse-involution-declaration.json')
    args=parser.parse_args()
    declared=large_declaration();args.declaration.write_text(json.dumps(declared,indent=2,sort_keys=True)+'\n')
    started=perf_counter();small=small_controls();large=large_controls(declared['cases'])
    assert declared['bindings']==dict(producer=binding(HERE/'inverse_involution_parity.py'),checker=binding(Path(__file__)))
    result=dict(schema='inverse-involution-controls-v1',all_passed=True,declaration=declared,
        declaration_binding=binding(args.declaration),small=small,large=large,seconds=perf_counter()-started)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,counts=small['counts'],large=[dict(bits=r['bits'],seconds=r['seconds'],
        root_lift_steps=r['work']['root_lift_steps']) for r in large])))


if __name__=='__main__':main()
