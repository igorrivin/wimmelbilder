#!/usr/bin/env python3
"""Declared raw incidence-plan acquisition at saved 2048/4096-bit inputs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter
import carry_incidence_plan as planner

HERE=Path(__file__).resolve().parent
INPUT=HERE/'results/carry-column-large.json'


def source_hashes():
    return {name:sha256((HERE/name).read_bytes()).hexdigest() for name in
            ('run_large_carry_incidence.py','carry_incidence_plan.py','carry_state_source.py','quadratic_phase_compiler.py')}


def declaration():
    data=INPUT.read_bytes();saved=json.loads(data)
    inputs=[]
    for index,bits in enumerate((2048,4096)):
        plan=saved['records'][index]['plan']
        N,alpha,beta=(plan[k] for k in ('N','alpha','beta'))
        assert N.bit_length()==bits and alpha==beta==bits//2
        inputs.append(dict(input_record=index,N=N,input_bits=bits,alpha=alpha,beta=beta))
    return dict(schema='large-carry-incidence-declaration-v1',inputs=inputs,
                sources=source_hashes(),input_path=str(INPUT.relative_to(HERE.parent)),
                input_sha256=sha256(data).hexdigest(),max_variables=4194304,traversals=2,
                policy='Raw generator order; all polynomial/witness incidences; midpoint interval tree; exact first/last formulas and LCA ownership. No normalization or preprocessing.',
                encoding='SHA256 of >6I big-endian unsigned fields variable,first,last,owner_start,owner_stop,protected for every variable.',
                scope='Acquires the raw source incidence ownership plan at actual input sizes. Does not build all source rows, acquire normalized leaves, contract messages or factor N.')


def run(declared,output):
    assert declared==declaration()
    records=[]
    for item in declared['inputs']:
        started=perf_counter()
        result=planner.acquire(item['N'],item['alpha'],item['beta'],max_variables=declared['max_variables'])
        result.update(input_bits=item['input_bits'],alpha=item['alpha'],beta=item['beta'],
                      wall_seconds=perf_counter()-started)
        records.append(result)
        output.with_suffix('.partial.json').write_text(json.dumps(dict(declaration=declared,records=records),sort_keys=True)+'\n')
        print(json.dumps(dict(input_bits=item['input_bits'],status=result['status'],
            visited_variables=result['visited_variables'],root_shared=result.get('root_shared_variables'),
            seconds=result['wall_seconds'])),flush=True)
    assert source_hashes()==declared['sources']
    assert sha256(INPUT.read_bytes()).hexdigest()==declared['input_sha256']
    return dict(schema='large-carry-incidence-runs-v1',declaration=declared,records=records,
                all_completed=all(r['status']=='complete' for r in records),
                summary=dict(traversals=len(records),variables=sum(r['visited_variables'] for r in records),
                    descriptor_bytes_hashed=sum(r['work']['descriptor_bytes_hashed'] for r in records),
                    lca_comparisons=sum(r['work']['lca_comparisons'] for r in records),
                    elapsed_seconds=sum(r['wall_seconds'] for r in records)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--declare-only',action='store_true')
    parser.add_argument('--declaration',type=Path)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.declare_only:result=declaration()
    else:
        if args.declaration is None:parser.error('--declaration required')
        result=run(json.loads(args.declaration.read_text()),args.output)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    if 'summary' in result:
        args.output.with_suffix('.partial.json').unlink()
        print(json.dumps(result['summary'],sort_keys=True))


if __name__=='__main__':main()
