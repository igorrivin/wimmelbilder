#!/usr/bin/env python3
"""Stream the first divided-Frobenius parity polynomial of public carry columns.

Compiler inputs are only N, factor lengths, a column, and public caps.
Large known-factor assignments are constructed outside the compiler and
only evaluate its predeclared output. No tensor, term table, or factor search.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

HERE = Path(__file__).resolve().parent
CAPS = dict(max_input_bits=8192, max_variables=131072, max_source_terms=5000,
            max_emitted_terms=3000000, max_logical_live_bits=2000000)


def column_plan(N, alpha, beta, column, **overrides):
    caps = dict(CAPS, **overrides)
    if set(caps) != set(CAPS) or any(type(x) is not int or x < 0 for x in caps.values()):
        raise ValueError('nonnegative integer caps required')
    if any(type(x) is not int for x in (N, alpha, beta, column)):
        raise ValueError('integer public inputs required')
    n = N.bit_length()
    if N < 3 or N % 2 == 0 or min(alpha, beta) < 2 or alpha+beta not in (n, n+1):
        raise ValueError('odd input and valid public lengths required')
    L = alpha+beta
    if not 0 <= column < L:
        raise ValueError('column outside public range')
    b = (min(alpha, beta)-1).bit_length()
    variables, modulus = L+(L-1)*b, 1 << (b+1)
    first, last = max(0, column-beta+1), min(alpha-1, column)
    m = max(0, last-first+1)
    incoming, outgoing, constant = int(column > 0), int(column+1 < L), (N >> column) & 1
    source_terms = m+b*(incoming+outgoing)+constant
    odd = m+incoming+constant
    diagonal = incoming*int(b >= 2)+outgoing+constant
    emitted = odd*(odd-1)//2+diagonal
    degree_counts = {0: constant, 1: incoming*constant+incoming*int(b >= 2)+outgoing,
                     2: m*constant, 3: m*incoming, 4: m*(m-1)//2}
    assert sum(degree_counts.values()) == emitted
    label_bits = max(1, (variables-1).bit_length())
    label_bytes = (label_bits+7)//8
    index_bits = max(1, source_terms.bit_length())
    # Logical integer/coefficient/reference payload; excludes Python objects.
    # The source, odd/diagonal references, one emitted support and hash scratch
    # are covered. No emitted-term list is retained.
    live = n+4*source_terms*(b+1+2*label_bits+index_bits+64)+4096+32*(1+4*label_bytes)
    plan = dict(N=N, alpha=alpha, beta=beta, column=column, input_bits=n,
                columns=L, carry_bits=b, coefficient_modulus=modulus, variables=variables,
                partial_products=m, first_partial_index=first, last_partial_index=last,
                source_terms=source_terms, odd_source_terms=odd, diagonal_terms=diagonal,
                expected_emitted_terms=emitted, certified_unique_anf_terms=emitted,
                expected_degree_counts={str(k):v for k,v in degree_counts.items()},
                label_bytes=label_bytes, logical_live_bound_bits=live, caps=caps,
                uniqueness='Disjoint column products; degree and variable classes distinguish every diagonal and pair support, before operand pins.')
    for quantity, limit, reason in ((n,caps['max_input_bits'],'input_bits'),
            (variables,caps['max_variables'],'variables'),
            (source_terms,caps['max_source_terms'],'source_terms'),
            (emitted,caps['max_emitted_terms'],'emitted_terms'),
            (live,caps['max_logical_live_bits'],'logical_live_bits')):
        if quantity > limit:
            return dict(plan, status='resource_limit', reason=reason)
    return dict(plan, status='ready')


def acquire_column(plan):
    if plan['status'] != 'ready':
        raise ValueError('preflight must pass before source allocation')
    a, k, L, b, M = (plan[x] for x in ('alpha','column','columns','carry_bits','coefficient_modulus'))
    row = [(1,(i,a+k-i)) for i in range(plan['first_partial_index'],plan['last_partial_index']+1)]
    if k:
        row += [(1 << j,(L+(k-1)*b+j,)) for j in range(b)]
    if k+1 < L:
        row += [((-(2 << j)) % M,(L+k*b+j,)) for j in range(b)]
    if (plan['N'] >> k) & 1:
        row.append((M-1,()))
    assert len(row) == plan['source_terms']
    products = [s for c,s in row if len(s)==2]
    assert len(products)==plan['partial_products']
    # This small source certificate justifies unique ANF counts without
    # storing or deduplicating the potentially millions of emitted supports.
    used = [v for s in products for v in s]
    assert len(used)==len(set(used))
    assert all(c==1 and s[0]<plan['alpha']<=s[1]<L for c,s in row if len(s)==2)
    assert all(len(s)!=1 or s[0]>=L for _,s in row)
    return row


def support_union(left, right):
    i=j=0
    out=[]
    while i<len(left) or j<len(right):
        if j==len(right) or (i<len(left) and left[i]<right[j]):
            out.append(left[i]);i+=1
        elif i==len(left) or right[j]<left[i]:
            out.append(right[j]);j+=1
        else:
            out.append(left[i]);i+=1;j+=1
    return tuple(out)


def frobenius_terms(row):
    """Coefficient-one supports; valid even for general rows with duplicates."""
    for coefficient, support in row:
        if (coefficient*(coefficient-1)//2) & 1:
            yield support
    odd = [support for coefficient,support in row if coefficient & 1]
    for left,right in combinations(odd,2):
        yield support_union(left,right)


def monomial_value(support, assignment):
    return all(assignment[i] for i in support)


def measure_column(plan, diagnostic_assignments=()):
    """Measurement consumer; assignments never enter planning or compilation."""
    start=perf_counter()
    row=acquire_column(plan)
    source_seconds=perf_counter()-start
    source_bytes=json.dumps(row,separators=(',',':')).encode()
    source_hash=sha256(source_bytes).hexdigest()
    values=[sum(c*monomial_value(s,a) for c,s in row) for a in diagnostic_assignments]
    parity=[0]*len(diagnostic_assignments)
    h=sha256();count=byte_count=0;degrees=Counter()
    stream_start=perf_counter()
    for support in frobenius_terms(row):
        assert len(support)<=4
        encoded=bytes((len(support),))+b''.join(i.to_bytes(plan['label_bytes'],'little') for i in support)
        h.update(encoded);byte_count+=len(encoded);count+=1;degrees[len(support)]+=1
        for j,assignment in enumerate(diagnostic_assignments):
            parity[j]^=monomial_value(support,assignment)
    stream_seconds=perf_counter()-stream_start
    assert count==plan['expected_emitted_terms']
    assert {str(k):degrees[k] for k in range(5)}==plan['expected_degree_counts']
    expected=[(q*(q-1)//2)&1 for q in values]
    assert parity==expected
    return dict(status='completed',plan=plan,source_sha256=source_hash,
                source_serialized_bytes=len(source_bytes),source_terms_acquired=len(row),
                emitted_terms=count,unique_anf_terms=plan['certified_unique_anf_terms'],
                uniqueness_certified_not_large_deduplicated=True,
                emitted_degree_counts={str(k):degrees[k] for k in range(5)},
                stream_sha256=h.hexdigest(),stream_hash_bytes=byte_count,
                maximum_live_emitted_term_variables=4 if degrees[4] else max(degrees,default=0),
                source_acquisition_seconds=source_seconds,
                stream_hash_and_diagnostics_seconds=stream_seconds,
                total_measurement_seconds=perf_counter()-start,
                diagnostics=[dict(integer_source_value=q,source_residue=q%plan['coefficient_modulus'],
                                  expected_divided_parity=e,stream_parity=p)
                             for q,e,p in zip(values,expected,parity)],
                stream_encoding='For each coefficient-one term: one degree byte, then sorted fixed-width little-endian variable indices. No large term table.',
                cost_scope='Actual elapsed times include hash/evaluation work as labeled; logical payload excludes Python allocator overhead and is not measured resident memory.')


def checks():
    import carry_column_system as old
    records=[];assignments=0;emissions=0
    for N,a,b in ((15,2,3),(21,2,3),(35,3,3),(77,3,4),(143,4,4)):
        old_plan=old.make_plan(N,a,b)
        for k,reference in enumerate(old.column_equations(old_plan)):
            plan=column_plan(N,a,b,k);row=acquire_column(plan)
            assert row==reference
            terms=list(frobenius_terms(row));assert len(terms)==len(set(terms))==plan['certified_unique_anf_terms']
            polynomial=Counter()
            for c,s in row:
                polynomial[s]-=c
                for d,t in row:
                    polynomial[support_union(s,t)]+=c*d
            assert all(c%2==0 for c in polynomial.values())
            independent={s for s,c in polynomial.items() if (c//2)&1}
            assert independent==set(terms)
            used=sorted({i for _,s in row for i in s})
            for bits in product((0,1),repeat=len(used)):
                assignment=dict(zip(used,bits))
                q=sum(c*monomial_value(s,assignment) for c,s in row)
                value=sum(monomial_value(s,assignment) for s in terms)&1
                assert value==((q*(q-1)//2)&1)
                assert (q%4==0)==(q%2==0 and value==0)
                assignments+=1
            emissions+=len(terms)
            records.append(dict(N=N,alpha=a,beta=b,column=k,source_terms=len(row),emitted_terms=len(terms),active_assignment_variables=len(used)))
    caps=[column_plan(143,4,4,3,**{name:0}) for name in CAPS]
    assert all(p['status']=='resource_limit' for p in caps)
    return dict(all_passed=True,records=records,resource_records=caps,
                counts=dict(columns=len(records),assignments=assignments,small_emissions=emissions,cap_controls=len(caps)),
                independent_source_sha256=sha256(Path(old.__file__).read_bytes()).hexdigest())


def public_declaration():
    fixture=HERE/'fixtures/orders-inputs.json'
    inherited=HERE/'results/carry-column-large.json'
    source=json.loads(fixture.read_text());old=json.loads(inherited.read_text())
    assert old['all_passed'] and old['fixture_sha256']==sha256(fixture.read_bytes()).hexdigest()
    assert old['source_sha256']==sha256((HERE/'carry_column_system.py').read_bytes()).hexdigest()
    plans=[]
    for model,prior in zip(source['models'],old['records']):
        N=int(model['N']);a=prior['plan']['alpha'];b=prior['plan']['beta']
        assert N==prior['plan']['N'] and N.bit_length() in (2048,4096)
        for k in (0,a-1,a+b-1):
            plan=column_plan(N,a,b,k)
            assert plan['status']=='ready'
            plans.append(plan)
    assert len(plans)==6 and sorted({p['input_bits'] for p in plans})==[2048,4096]
    return dict(schema='valuation-column-declaration-v1',
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                fixture_sha256=sha256(fixture.read_bytes()).hexdigest(),
                inherited_result_sha256=sha256(inherited.read_bytes()).hexdigest(),
                inherited_compiler_sha256=old['source_sha256'],plans=plans,
                selection='For each existing certified 2048/4096-bit model, columns 0, alpha-1, alpha+beta-1, fixed before streaming; no input or column selection by outcomes.')


def large(declaration_path):
    started=perf_counter();decl=json.loads(declaration_path.read_text())
    assert decl==public_declaration()
    # Only after all six public plans are fixed and checked do diagnostic
    # factors enter the outer consumer. The source compiler never reads them.
    import carry_column_system as old
    fixture=json.loads((HERE/'fixtures/orders-inputs.json').read_text())
    diagnostics={};preparation=[]
    for model in fixture['models']:
        N=int(model['N']);plans=[p for p in decl['plans'] if p['N']==N]
        a,b=plans[0]['alpha'],plans[0]['beta'];old_plan=old.make_plan(N,a,b)
        begin=perf_counter();p,q=map(int,model['diagnostic_factors'])
        assert p*q==N and p.bit_length()==a and q.bit_length()==b
        assignments=[bytearray(old.assignment_from_pair(old_plan,p,q)),
                     bytearray(old.assignment_from_pair(old_plan,p^2,q))]
        diagnostics[N]=assignments
        preparation.append(dict(input_bits=N.bit_length(),seconds=perf_counter()-begin,
                                partial_product_visits=2*a*b,assignment_byte_payload=sum(map(len,assignments)),
                                scope='Two outer diagnostics: certified pair and first factor with bit one flipped; actual carry construction, never compiler input.'))
    records=[]
    for plan in decl['plans']:
        print(json.dumps(dict(start_input_bits=plan['input_bits'],column=plan['column'],predicted_terms=plan['expected_emitted_terms'])),flush=True)
        record=measure_column(plan,diagnostics[plan['N']])
        assert record['diagnostics'][0]['source_residue']==0 and record['diagnostics'][0]['stream_parity']==0
        records.append(record)
        print(json.dumps(dict(completed_input_bits=plan['input_bits'],column=plan['column'],emitted=record['emitted_terms'],seconds=record['total_measurement_seconds'])),flush=True)
    return dict(schema='valuation-column-large-v1',all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                declaration_sha256=sha256(declaration_path.read_bytes()).hexdigest(),
                fixture_sha256=decl['fixture_sha256'],inherited_result_sha256=decl['inherited_result_sha256'],
                inherited_compiler_sha256=decl['inherited_compiler_sha256'],
                diagnostic_preparation=preparation,records=records,total_wall_seconds=perf_counter()-started,
                scope='Actual large-input selected-column representation streams and post-plan diagnostic evaluations; no factor search, whole-system closure, tensor allocation or progress-rate inference.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('checks','declare','large'))
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--declaration',type=Path)
    args=parser.parse_args()
    if args.mode=='large' and args.declaration is None:
        parser.error('--declaration is required for an actual large run')
    result=checks() if args.mode=='checks' else public_declaration() if args.mode=='declare' else large(args.declaration)
    result.setdefault('source_sha256',sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result.get('counts',dict(records=len(result.get('records',result.get('plans',[]))))),sort_keys=True))


if __name__=='__main__':
    main()
