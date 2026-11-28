#!/usr/bin/env python3
"""Bounded checks of the proper-divisor prefix-parity factoring reduction.

Small oracles use literal trial division.  Large oracles explicitly use
the supplied fixture factors and are simulations, not factor acquisition.
The reduction itself receives only N and a one-bit prefix oracle.
"""

import argparse
from hashlib import sha256
from math import gcd, isqrt
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
MAX_BITS=4096
SMALL_PRIME_LIMIT=101
MAX_LITERAL_SCAN=10000
FULL_PREFIX_MODELS=(15,21,35)


def dyadic_cover(N):
    assert type(N) is int and N>3 and N&1 and N.bit_length()<=MAX_BITS
    width=N.bit_length();endpoint=isqrt(N);size=endpoint+1
    blocks=[];start=0
    for exponent in range(size.bit_length()-1,-1,-1):
        if size>>exponent&1:
            assert start%(1<<exponent)==0
            length=width-exponent;prefix=start>>exponent
            stop=start+(1<<exponent)-1
            assert 0<=prefix<1<<length and stop<=endpoint
            blocks.append(dict(start=start,stop=stop,exponent=exponent,
                               prefix=prefix,prefix_length=length))
            start=stop+1
    assert start==size and len(blocks)==size.bit_count()
    assert all(a['stop']+1==b['start'] and a['exponent']>b['exponent']
               for a,b in zip(blocks,blocks[1:]))
    assert blocks[0]['start']==0 and blocks[-1]['stop']==endpoint
    return blocks


def recover_with_prefix_parity(N,oracle):
    """Promise algorithm; oracle returns C_N(prefix) modulo two only."""
    blocks=dyadic_cover(N);query_count=0;chosen=None
    for number,block in enumerate(blocks):
        bit=oracle(block['prefix'],block['prefix_length']);query_count+=1
        assert bit in (0,1)
        if bit:
            chosen=(number,block);break
    if chosen is None:
        raise ValueError('the promised unique proper divisor below sqrt(N) was not found')
    number,block=chosen;prefix=block['prefix'];length=block['prefix_length']
    descent=[]
    while length<N.bit_length():
        left=2*prefix;new_length=length+1
        answer=oracle(left,new_length);query_count+=1
        assert answer in (0,1)
        selected=left if answer else left+1
        descent.append(dict(parent_prefix=prefix,parent_length=length,
            left_prefix=left,left_length=new_length,left_parity=answer,selected_prefix=selected))
        prefix=selected;length=new_length
    sharp=(isqrt(N)+1).bit_length()
    assert query_count==number+1+block['exponent']<=sharp<=N.bit_length()//2+1
    assert 1<prefix<N and N%prefix==0
    return dict(factor=prefix,cofactor=N//prefix,query_count=query_count,
        selected_block_index=number,selected_block=block,descent=descent,
        sharp_bound=sharp,input_bit_bound=N.bit_length()//2+1,
        algorithm_inputs='N and prefix-parity answers only')


class LiteralPrefixOracle:
    def __init__(self,N,divisors,retain=True):
        self.N=N;self.width=N.bit_length();self.divisors=tuple(divisors)
        self.calls=0;self.trace=[];self.retain=retain;self.digest=sha256()

    def count(self,prefix,length):
        assert 0<=length<=self.width and 0<=prefix<1<<length
        return sum(d>>(self.width-length)==prefix for d in self.divisors)

    def __call__(self,prefix,length):
        count=self.count(prefix,length)
        row=dict(prefix_hex=format(prefix,'x'),length=length,count=count,parity=count%2)
        self.digest.update(json.dumps(row,sort_keys=True,separators=(',',':')).encode()+b'\n')
        self.calls+=1
        if self.retain:self.trace.append(row)
        return count%2


def verify_run(N,divisors,retain_trace):
    assert len(divisors)==2 and divisors[0]<divisors[1] and divisors[0]*divisors[1]==N
    oracle=LiteralPrefixOracle(N,divisors,retain_trace)
    result=recover_with_prefix_parity(N,oracle)
    blocks=dyadic_cover(N);m=isqrt(N)
    # This independent interval criterion also certifies what a padded
    # prefix means; it does not use the oracle's bit-shift test.
    counts=[sum(b['start']<=d<=b['stop'] for d in divisors) for b in blocks]
    assert sum(counts)==1 and counts.count(1)==1
    assert counts[result['selected_block_index']]==1
    assert oracle.calls==result['query_count']
    assert result['factor']==divisors[0]<=m<divisors[1]
    parent_partition_checks=0
    for row in result['descent']:
        parent=oracle.count(row['parent_prefix'],row['parent_length'])
        left=oracle.count(row['left_prefix'],row['left_length'])
        right=oracle.count(row['left_prefix']+1,row['left_length'])
        assert parent==left+right==1 and left%2==row['left_parity']
        assert oracle.count(row['selected_prefix'],row['left_length'])==1
        parent_partition_checks+=1
    if N<=MAX_LITERAL_SCAN:
        expanded=[integer for block in blocks for integer in range(block['start'],block['stop']+1)]
        assert expanded==list(range(m+1))
    # All possible stop locations obey the structural bound, whether or
    # not this particular oracle chooses them.
    assert all(j+1+block['exponent']<=(m+1).bit_length() for j,block in enumerate(blocks))
    summary=dict(N=N,bits=N.bit_length(),factor=result['factor'],cofactor=result['cofactor'],
        cover_blocks=len(blocks),cover_exponents=[b['exponent'] for b in blocks],
        selected_block_index=result['selected_block_index'],selected_block_exponent=result['selected_block']['exponent'],
        parity_queries=result['query_count'],sharp_bound=result['sharp_bound'],input_bit_bound=result['input_bit_bound'],
        independently_checked_descent_partitions=parent_partition_checks,
        trace_sha256=oracle.digest.hexdigest(),recovered_smaller_factor=True,
        query_values_are_parities_only=True)
    if retain_trace:
        summary.update(blocks=blocks,queries=oracle.trace)
    else:
        summary.update(trace_retention='Full evaluated query stream hashed; large prefixes are not serialized.',
                       full_trace_entries_evaluated=oracle.calls)
    return summary


def small_primes():
    # Independent elementary primality decisions for this bounded grid.
    return [p for p in range(3,SMALL_PRIME_LIMIT+1,2) if all(p%d for d in range(2,isqrt(p)+1))]


def all_prefix_control(N,divisors):
    oracle=LiteralPrefixOracle(N,divisors)
    padded=[format(d,f'0{N.bit_length()}b') for d in divisors]
    checked=partitions=0
    for length in range(N.bit_length()+1):
        for prefix in range(1<<length):
            text=format(prefix,f'0{length}b') if length else ''
            count=sum(word.startswith(text) for word in padded)
            assert oracle.count(prefix,length)==count
            if length<N.bit_length():
                assert count==oracle.count(prefix*2,length+1)+oracle.count(prefix*2+1,length+1)
                partitions+=1
            checked+=1
    return dict(N=N,all_padded_prefixes_checked=checked,child_partitions_checked=partitions,
        oracle_returned_only_mod_two=True)


def certify_fixture(fixture):
    proved=set();records=[];power_checks=0
    for model in fixture['models']:
        for certificate in model['prime_certificates']:
            r=int(certificate['prime']);base=int(certificate['base'])
            if certificate['kind']=='power_two':
                h,t=int(certificate['h']),int(certificate['t'])
                assert t>0 and h>0 and h&1 and h<1<<t and r==h*(1<<t)+1
                assert pow(base,(r-1)//2,r)==r-1
                power_checks+=1
            else:
                assert certificate['kind']=='large_prime_divisor'
                f,k=int(certificate['certified_divisor']),int(certificate['cofactor'])
                assert f in proved and f*f>r and r==f*k+1 and k>0
                assert pow(base,r-1,r)==1 and gcd(pow(base,k,r)-1,r)==1
                power_checks+=2
            proved.add(r);records.append(dict(kind=certificate['kind'],prime_bits=r.bit_length(),certificate_checked=True))
        p,q=map(int,model['diagnostic_factors']);N=int(model['N'])
        assert p!=q and p in proved and q in proved and p*q==N
        assert N.bit_length()==model['bits'] and model['factors_are_diagnostic_only']
    return dict(certificates=len(records),modular_power_checks=power_checks,records=records,
        proof_scope='Power-two order witnesses or a certified prime divisor exceeding sqrt(r) force every prime divisor of r above sqrt(r). This checks supplied certificates, not a factor search.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/prefix-parity-reduction-checks.json')
    args=parser.parse_args()
    primes=small_primes();assert len(primes)==25
    declaration=dict(small_prime_limit=101,small_models='All unordered pairs of distinct odd primes at most101.',
        expected_small_models=300,full_prefix_models=list(FULL_PREFIX_MODELS),
        optional_large_models='Existing 2048/4096-bit orders-inputs fixture; supplied-factor oracle simulations only.',
        max_input_bits=MAX_BITS,max_literal_divisor_scan_N=MAX_LITERAL_SCAN,
        oracle='Number of proper divisors2..N−1 with an n-bit padded binary prefix, reduced modulo2.',
        block_order='Descending dyadic sizes covering[0,isqrt(N)], then zero-child parity descent.')
    small=[];prefixes=[];trial_divisions=0
    for i,p in enumerate(primes):
        for q in primes[i+1:]:
            N=p*q;assert N<=MAX_LITERAL_SCAN
            divisors=[d for d in range(2,N) if N%d==0]
            trial_divisions+=N-2
            assert divisors==[p,q]
            small.append(verify_run(N,divisors,True))
            if N in FULL_PREFIX_MODELS:prefixes.append(all_prefix_control(N,divisors))
    assert len(small)==300 and {r['N'] for r in prefixes}==set(FULL_PREFIX_MODELS)
    fixture_path=HERE/'fixtures/orders-inputs.json'
    raw=fixture_path.read_bytes();assert len(raw)<=1<<20
    fixture=json.loads(raw);assert fixture['schema']=='orders-inputs-v1'
    certificates=certify_fixture(fixture)
    large=[]
    for model in fixture['models']:
        N=int(model['N']);assert N.bit_length() in (2048,4096)
        divisors=sorted(map(int,model['diagnostic_factors']))
        row=verify_run(N,divisors,False)
        row.update(oracle_kind='Simulation using supplied known fixture factors.',
                   factor_acquisition=False,oracle_evaluation_complexity_not_claimed=True)
        large.append(row)
    assert sorted(r['bits'] for r in large)==[2048,4096]
    result=dict(schema='prefix-parity-reduction-checks-v1',all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),declaration=declaration,
        small=small,all_prefix_controls=prefixes,large_oracle_simulations=large,
        fixture=dict(path=str(fixture_path.relative_to(HERE)),bytes=len(raw),sha256=sha256(raw).hexdigest(),
                     supplied_prime_certificates=certificates),
        summary=dict(small_distinct_odd_semiprimes=300,literal_divisor_trials=trial_divisions,
            small_parity_queries=sum(r['parity_queries'] for r in small),
            all_prefixes_checked=sum(r['all_padded_prefixes_checked'] for r in prefixes),
            small_max_queries=max(r['parity_queries'] for r in small),
            sharp_bound_equalities=sum(r['parity_queries']==r['sharp_bound'] for r in small),
            large_simulations=2,large_query_counts=[r['parity_queries'] for r in large]),
        scope='A tested conditional reduction with simulated oracles. No polynomial-time prefix-count evaluator or new large-input factor acquisition is supplied; the whole theorem is not claimed Lean-formalized.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,**result['summary']),sort_keys=True))


if __name__=='__main__':
    main()
