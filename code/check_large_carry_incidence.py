#!/usr/bin/env python3
"""Independent full raw-incidence and ancestor-path replay of the large plans.

The reference enumerates the variable sets in raw witness rows from their
neighbor coordinates; small generator comparisons certify that formula.
It does not call the producer's occurrence-span or owner functions.
"""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from struct import pack
from time import perf_counter

HERE=Path(__file__).resolve().parent


def reference(alpha,beta):
    V=alpha*beta;leaves=V+3
    first=array('i',[-1])*V;last=array('i',[-1])*V
    visits=0
    for j in range(beta):
        for i in range(alpha):
            row=j*alpha+i
            scope={i}
            if i+1<alpha:scope.add(i+1)
            if j:
                scope.update((j*alpha,j*alpha+i))
                if i+1<alpha:scope.add(j*alpha+i+1)
            if j+1<beta:
                scope.add((j+1)*alpha+i)
                if i:scope.add((j+1)*alpha+i-1)
            for variable in scope:
                if first[variable]<0:first[variable]=row
                last[variable]=row
                visits+=1
    for row,variable in ((V,0),(V+1,alpha-1),(V+2,(beta-1)*alpha)):
        if first[variable]<0:first[variable]=row
        last[variable]=row
        visits+=1
    owners=Counter();depths=Counter();digest=sha256()
    crossing=protected_crossing=ancestor_steps=0
    for variable in range(V):
        assert first[variable]>=0
        path=[];start,stop=0,leaves
        while True:
            path.append((start,stop));ancestor_steps+=1
            if stop-start==1:break
            middle=(start+stop)//2
            if first[variable]<middle:stop=middle
            else:start=middle
        chosen=next((depth,node) for depth,node in reversed(list(enumerate(path)))
                    if node[0]<=first[variable] and last[variable]<node[1])
        depth,(start,stop)=chosen
        protected=variable<alpha
        cross=first[variable]<leaves//2<=last[variable]
        crossing+=cross;protected_crossing+=protected and cross
        if not protected:owners[(start,stop)]+=1;depths[depth]+=1
        digest.update(pack('>6I',variable,first[variable],last[variable],start,stop,int(protected)))
    return dict(ownership_sha256=digest.hexdigest(),root_shared_variables=crossing,
                root_shared_protected=protected_crossing,owner_counts=owners,
                private_owner_depths=depths,reference_incidence_visits=visits,
                reference_ancestor_steps=ancestor_steps)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    record_path=HERE/'results/large-carry-incidence-runs.json'
    declaration_path=HERE/'results/large-carry-incidence-declaration.json'
    data=json.loads(record_path.read_text());decl=json.loads(declaration_path.read_text())
    assert data['all_completed'] and data['declaration']==decl
    for name,digest in decl['sources'].items():assert sha256((HERE/name).read_bytes()).hexdigest()==digest
    assert sha256((HERE.parent/decl['input_path']).read_bytes()).hexdigest()==decl['input_sha256']
    checks=[]
    for given,actual in zip(decl['inputs'],data['records']):
        started=perf_counter();r=reference(given['alpha'],given['beta'])
        for key in ('ownership_sha256','root_shared_variables','root_shared_protected'):
            assert r[key]==actual[key],(given['input_bits'],key)
        assert dict(r['owner_counts'])=={tuple(v['interval']):v['variables'] for v in actual['owner_counts']}
        assert dict(r['private_owner_depths'])=={int(k):v for k,v in actual['private_owner_depths'].items()}
        assert actual['visited_variables']==given['alpha']*given['beta']
        check=dict(input_bits=given['input_bits'],variables=actual['visited_variables'],
                   full_ownership_hash_equal=True,all_owner_counts_equal=True,
                   reference_incidence_visits=r['reference_incidence_visits'],
                   reference_ancestor_steps=r['reference_ancestor_steps'],
                   wall_seconds=perf_counter()-started)
        checks.append(check);print(json.dumps(check,sort_keys=True),flush=True)
    assert len(checks)==2
    result=dict(schema='large-carry-incidence-audit-v1',all_passed=True,checks=checks,
                sources={'check_large_carry_incidence.py':sha256(Path(__file__).read_bytes()).hexdigest()},
                declaration_sha256=sha256(declaration_path.read_bytes()).hexdigest(),
                result_sha256=sha256(record_path.read_bytes()).hexdigest(),
                scope='Full independent raw neighbor-incidence reconstruction and ancestor-path ownership replay. No normalized source, contraction, profile or factor readout.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')


if __name__=='__main__':main()
