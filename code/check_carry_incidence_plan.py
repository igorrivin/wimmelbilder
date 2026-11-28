#!/usr/bin/env python3
"""Independent source enumeration and interval-minimality checks for raw ownership."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import carry_state_source as source
import carry_incidence_plan as subject

HERE=Path(__file__).resolve().parent


def intervals(start,stop):
    out=[(start,stop)]
    if stop-start>1:
        middle=(start+stop)//2
        out+=intervals(start,middle)+intervals(middle,stop)
    return out


def run():
    counts=Counter()
    for alpha in range(2,9):
        for beta in range(2,10):
            candidates=sorted(set(((1 << (alpha+beta-1))+1,
                (1 << (alpha+beta))-1, ((1 << alpha)-1)*((1 << beta)-1))))
            for N in candidates:
                V=alpha*beta
                seen=[[] for _ in range(V)]
                meter=source.SparseMeter(1000000)
                for index,record in enumerate(source.iter_rows(N,alpha,beta,meter=meter)):
                    polys=[record['polynomial']]
                    if record['witness'] is not None:polys+=list(record['witness'].values())
                    scope={v for poly in polys for monomial in poly for v in monomial}
                    for v in scope:seen[v].append(index)
                leaves=index+1
                assert leaves==V+3
                nodes=intervals(0,leaves)
                result=subject.acquire(N,alpha,beta)
                expected_owners=Counter()
                for variable,occurrences in enumerate(seen):
                    assert occurrences
                    first,last=subject.occurrence_span(variable,alpha,beta)
                    assert (first,last)==(min(occurrences),max(occurrences))
                    containing=[node for node in nodes if all(node[0]<=i<node[1] for i in occurrences)]
                    expected=min(containing,key=lambda node:node[1]-node[0])
                    actual=subject.owner_interval(first,last,leaves)
                    assert tuple(actual[:2])==expected
                    if variable>=alpha:expected_owners[expected]+=1
                    counts['variables']+=1
                assert {tuple(item['interval']):item['variables'] for item in result['owner_counts']}==expected_owners
                midpoint=leaves//2
                cross=sum(any(i<midpoint for i in seq) and any(i>=midpoint for i in seq) for seq in seen)
                assert result['root_shared_variables']==cross
                counts['source_cases']+=1
                counts['rows_enumerated']+=leaves
                counts['source_steps']+=meter.work['steps']
    capped=subject.acquire(15,2,2,max_variables=3)
    assert capped['status']=='resource_limit' and capped['visited_variables']==0
    return dict(schema='carry-incidence-plan-audit-v1',all_passed=True,counts=dict(counts),
                sources={name:sha256((HERE/name).read_bytes()).hexdigest() for name in
                    ('check_carry_incidence_plan.py','carry_incidence_plan.py','carry_state_source.py','quadratic_phase_compiler.py')},
                scope='Complete independent raw-source enumeration through alpha=8,beta=9; no large contraction or factor experiment.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=run();args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
