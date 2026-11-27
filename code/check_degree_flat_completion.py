#!/usr/bin/env python3
"""Independent bounded comparisons for the degree-D helper, plus cap checks."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import random

import degree_flat_completion as subject
import check_quadratic_saturation as independent


def naive(v, degree, polynomials):
    assert v <= 9 and degree <= 4
    high = independent.columns(v,degree+1)
    index = {m:j for j,m in enumerate(high)}
    current = independent.row_basis(independent.encoded(p,index) for p in polynomials)
    ranks=[len(current)]
    for _ in range(subject.column_count(v,degree)+1):
        old=[independent.decoded(row,high) for row in current.values()]
        source=old+[independent.multiply_variable(p,i) for p in old for i in range(v)]
        enlarged=independent.row_basis(independent.encoded(p,index) for p in source)
        current={pivot:row for pivot,row in enlarged.items() if high[pivot].bit_count()<=degree}
        ranks.append(len(current))
        if len(current)==len(old):
            return [independent.decoded(row,high) for row in current.values()],ranks
        assert len(current)>len(old)
    raise AssertionError('finite-rank termination')


def literal(v, polynomials):
    return [x for x in range(1 << v) if all(
        sum((m & x)==m for m in p)%2==0 for p in polynomials)]


def audit_trace(v, degree, equations, result):
    cols=result['columns'];index={m:j for j,m in enumerate(cols)}
    rows=[]
    for rid,record in enumerate(result['records']):
        assert rid==record['id'] and record['earlier_rows'].bit_length()<=rid
        origin=record['origin']
        if 'generator' in origin:
            poly=equations[origin['generator']]
        else:
            assert origin['parent']<rid
            parent=independent.decoded(rows[origin['parent']],cols)
            assert all(m.bit_count()<=degree for m in parent)
            poly=independent.multiply_variable(parent,origin['variable'])
        row=independent.encoded(poly,index)
        for j in range(rid):
            if record['earlier_rows'] >> j & 1:
                row ^= rows[j]
        assert row==record['row'] and row.bit_length()-1==record['pivot']
        assert all(record['pivot']!=prior['pivot'] for prior in result['records'][:rid])
        rows.append(row)
    if result['status']=='complete':
        basis=independent.row_basis(rows)
        for rid in result['low_ids']:
            poly=independent.decoded(rows[rid],cols)
            for i in range(v):
                assert independent.member(independent.encoded(independent.multiply_variable(poly,i),index),basis)
        assert result['queue_position']==len(result['low_ids'])


def run():
    digest=sha256();counts=dict(cases=0,flat=0,nonflat=0,nontrivial_repairs=0,
                               nonliteral_units=0,certified_worklist_rows=0)
    categories={}
    def check(v,D,polys,label,seed=None):
        initial=[tuple(p) for p in polys]
        expected,ranks=naive(v,D,initial)
        sat=subject.saturated_space(v,D,initial)
        assert sat['status']=='complete'
        audit_trace(v,D,initial,sat)
        cols=independent.columns(v,D);index={m:j for j,m in enumerate(cols)}
        assert independent.same_span([independent.encoded(p,index) for p in expected],
                                     [independent.encoded(p,index) for p in sat['polynomials']])
        points=literal(v,initial)
        assert literal(v,sat['polynomials'])==points
        result=subject.complete(v,D,initial,section_seed=seed)
        counts['cases']+=1;categories[label]=categories.get(label,0)+1
        counts['certified_worklist_rows']+=len(sat['records'])
        if result['status']=='not_flat':
            counts['nonflat']+=1
        else:
            assert result['status']=='complete'
            counts['flat']+=1
            counts['nontrivial_repairs']+=result['invariant_rank']>0
            e=result['normal_table'][0]
            unit=0
            for j,column in enumerate(result['section']):
                if e >> j & 1:unit ^= column
            counts['nonliteral_units']+=unit!=1
            assert independent.same_span([independent.encoded(p,index) for p in expected],
                                         [independent.encoded(p,index) for p in result['polynomials']])
            assert result['final_quotient_dimension']==len(points)
            readout=subject.points(result,max_candidates=subject.column_count(v,D-1))
            assert readout['status']=='complete' and readout['points']==points
            for rid,c in enumerate(result['invariant_certificates']):
                assert c['earlier_rows'].bit_length()<=rid
                value=c['original']
                for j in range(rid):
                    if c['earlier_rows'] >> j & 1:value ^= result['invariant_certificates'][j]['row']
                assert value==c['row']
        digest.update(json.dumps([v,D,initial,seed,result,sat],sort_keys=True).encode())

    for lower in range(128):
        cols=independent.columns(3,3)
        check(3,3,[(7,)+tuple(cols[j] for j in range(7) if lower >> j & 1)],
              'all_v3_cubic_normal_forms')
    rng=random.Random(20261127)
    for v,D in ((4,3),(5,3),(5,4),(6,4)):
        low=independent.columns(v,D-1)
        top=[m for m in independent.columns(v,D) if m.bit_count()==D]
        for planted in range(3):
            targets=[] if planted==0 else ([0] if planted==1 else [0,(1 << v)-1])
            for trial in range(8):
                def constrained_form(values):
                    row=rng.getrandbits(len(low))
                    if targets:
                        row=(row & ~1)|values[0]
                    if len(targets)==2 and row.bit_count()%2!=values[1]:
                        row ^= 2
                    return tuple(m for j,m in enumerate(low) if row >> j & 1)
                polys=[(m,)+constrained_form([int(m & x==m) for x in targets]) for m in top]
                polys += [constrained_form([0]*len(targets)) for _ in range(2)]
                check(v,D,polys,'fixed_higher_degree_sections',100*v+10*D+trial)
    for v,D in ((0,1),(0,3),(1,1),(3,1),(4,2),(4,3),(7,4),(9,3)):
        polys=[(m,) for m in independent.columns(v,D) if m.bit_count()==D]
        check(v,D,polys,'zero_high_monomials')
    for v,D,polys in ((0,1,[(0,)]),(3,3,[]),(4,2,[(3,4)]),
                       (3,2,[(1,),(2,),(3,4),(5,),(6,)])):
        check(v,D,polys,'empty_nonflat_alias')
    cap_records=[]
    for key,value in (('max_variables',0),('max_degree',0),('max_columns',0),
                      ('max_generated_rows',0),('max_term_visits',0),
                      ('max_xors',0),('max_bit_work',0),('max_logical_bits',0)):
        for function in (subject.saturated_space,subject.complete):
            result=function(3,3,[(7,1)],caps={key:value})
            assert result['status']=='resource_limit'
            if function is subject.saturated_space and result['columns']:
                audit_trace(3,3,[(7,1)],result)
            cap_records.append(dict(function=function.__name__,cap=key,reason=result['reason']))
    flat9=subject.complete(9,3,[(m,) for m in independent.columns(9,3) if m.bit_count()==3])
    rejected=subject.points(flat9,max_candidates=16)
    accepted=subject.points(flat9,max_candidates=46)
    assert rejected['status']=='resource_limit' and rejected['reason']=='candidates'
    assert accepted['status']=='complete' and len(accepted['points'])==46
    large=[]
    for bits in (2048,4096):
        alpha=bits//2
        large.append(dict(input_bits=bits,observed_bits=alpha,
                          flat_degree3_candidate_bound=subject.column_count(alpha,2),
                          low_degree3_columns=subject.column_count(alpha,3),
                          high_degree4_columns=subject.column_count(alpha,4),
                          scope='Exact dimensions only; no matrix allocation or factoring run.'))
    return dict(all_passed=True,counts=counts,categories=categories,
                comparison_digest=digest.hexdigest(),caps=cap_records,
                degree3_full_affine_rank_example=dict(variables=9,points=46,old_cap16_rejects=True),
                large_dimension_controls=large,
                scope='Bounded algebraic comparisons and local row certificates; not arithmetic completeness.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=dict(schema='degree-flat-completion-checks-v1',
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={Path(m.__file__).name:sha256(Path(m.__file__).read_bytes()).hexdigest()
                              for m in (subject,independent)},checks=run())
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result['checks']['counts'],sort_keys=True))


if __name__=='__main__':
    main()
