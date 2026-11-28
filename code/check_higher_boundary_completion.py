#!/usr/bin/env python3
"""Independent certificates for the declared cubic boundary projection stage.

Only frozen independent certificate-checking modules are imported.  The
inference producer and its new flat-completion engine are not imported.
"""

import argparse
from hashlib import sha256
import gzip
import json
from math import comb
from pathlib import Path
import sys

import check_geometric_quadratic_family as geometric

early = geometric.early
independent = geometric.independent
HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(1000000)
DECLARED_TRIALS = [11, 13, 14, 15]
SOURCE_CAPS = dict(max_variables=128,max_columns=200000,max_basis_rows=60000,
    max_source_insertions=200000,max_term_visits=20000000,max_xors=50000000,
    max_bit_work=2000000000000,max_logical_bits=4000000000,max_gzip_bytes=64<<20,
    max_decoded_bytes=256<<20,max_family_decoded_bytes=128<<20,max_observed_bits=9,
    max_boundary_degree=3,max_affine_candidates=16,max_flat_candidates=64)
BOUNDARY_CAPS = dict(max_generated_rows=1000000,max_term_visits=10000000,
    max_xors=10000000,max_bit_work=10000000000,max_logical_bits=100000000,
    max_variables=9,max_degree=4,max_columns=1024)


def encode(polynomial, index):
    result = 0
    for monomial in polynomial:
        result ^= 1 << index[monomial]
    return result


def full_normal_form(row, source_rows, source_pivots):
    """Reduce all old pivots even if an absent high coordinate remains."""
    witness = 0
    for pivot, identifier in sorted(source_pivots.items(), reverse=True):
        if row >> pivot & 1:
            row ^= source_rows[identifier]
            witness ^= 1 << identifier
    assert all(not (row >> pivot & 1) for pivot in source_pivots)
    return row, witness


def linear_combination(rows, coefficients):
    answer = 0
    while coefficients:
        bit = coefficients & -coefficients
        answer ^= rows[bit.bit_length()-1]
        coefficients ^= bit
    return answer


def independent_kernel(columns):
    """Column dependencies with independent domain witnesses and nullity."""
    pivots, kernel = {}, []
    for number, column in enumerate(columns):
        row, combination = column, 1 << number
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = (row, combination)
                break
            old_row, old_combination = pivots[pivot]
            row ^= old_row
            combination ^= old_combination
        if not row:
            assert combination
            assert linear_combination(columns, combination) == 0
            kernel.append(combination)
    assert len(independent.row_basis(kernel)) == len(kernel)
    assert len(pivots)+len(kernel) == len(columns)
    return kernel, len(pivots)


def repeated_low_closure(variables, generators, degree):
    """Independent full-universe repeated L_d, for tiny boundary controls."""
    assert 0<=variables<=9 and 1<=degree<=4
    low_columns = independent.columns(variables, degree)
    columns = independent.columns(variables, degree+1)
    index = {monomial:i for i,monomial in enumerate(columns)}
    space = independent.row_basis(encode(poly,index) for poly in generators)
    ranks = [len(space)]
    for _ in range(len(low_columns)+1):
        products = list(space.values())
        for row in space.values():
            poly = independent.decoded(row, columns)
            products.extend(encode(independent.multiply_variable(poly,i),index)
                            for i in range(variables))
        full = independent.row_basis(products)
        low = {pivot:row for pivot,row in full.items() if pivot < len(low_columns)}
        ranks.append(len(low))
        assert all(independent.member(row,low) for row in space.values())
        if independent.same_span(list(space.values()),list(low.values())):
            return list(low.values()),ranks
        space = low
    raise AssertionError('strict low-rank bound exceeded')


def verify_boundary_projection(saved, variables, initial_columns, source_rows, observed):
    """Exact quotient-kernel check, including every newly encountered cubic."""
    alpha = len(observed)
    assert 0<=variables<=128 and alpha<=9
    assert saved['observed_forms'] == observed
    assert saved['boundary_variables'] == alpha and saved['boundary_degree'] == 3
    boundary = independent.columns(alpha, 3)
    assert saved['boundary_monomials'] == boundary
    columns = list(initial_columns)
    index = {monomial:i for i,monomial in enumerate(columns)}
    pivots = {row.bit_length()-1:i for i,row in enumerate(source_rows)}
    assert len(pivots) == len(source_rows)
    translated, residues, witnesses, appended = [], [], [], []
    assert len(saved['images']) == len(boundary)
    for monomial, record in zip(boundary, saved['images']):
        polynomial = independent.substitute((monomial,),observed)
        assert all(term.bit_count() <= 3 and term.bit_length() <= variables for term in polynomial)
        for term in polynomial:
            if term not in index:
                # The supplied phase has every degree≤2 coordinate already.
                assert term.bit_count() == 3
                index[term] = len(columns)
                columns.append(term)
                appended.append(term)
        image = encode(polynomial,index)
        residue,witness = full_normal_form(image,source_rows,pivots)
        assert image == residue ^ linear_combination(source_rows,witness)
        assert record == dict(monomial=monomial,translated_hex=format(image,'x'),
            residual_hex=format(residue,'x'),source_mask_hex=format(witness,'x'))
        translated.append(image);residues.append(residue);witnesses.append(witness)
    assert saved['appended_ambient_monomials'] == appended
    assert saved['extended_ambient_columns'] == len(columns)
    assert saved['source_basis_rank'] == len(source_rows)
    kernel,image_rank = independent_kernel(residues)
    asserted = []
    for record in saved['kernel_certificates']:
        relation = record['boundary_row']
        witness = int(record['source_mask_hex'],16)
        assert relation and relation.bit_length() <= len(boundary)
        assert witness.bit_length() <= len(source_rows)
        assert linear_combination(residues,relation) == 0
        assert linear_combination(witnesses,relation) == witness
        assert linear_combination(translated,relation) == linear_combination(source_rows,witness)
        asserted.append(relation)
    assert len(independent.row_basis(asserted)) == len(asserted)
    assert independent.same_span(asserted,kernel)
    assert saved['kernel_rank'] == len(asserted) == len(boundary)-image_rank
    assert saved['image_rank'] == image_rank
    assert saved['boundary_relations'] == [[monomial for j,monomial in enumerate(boundary) if row >> j & 1]
                                          for row in asserted]
    return dict(boundary_variables=alpha,boundary_columns=len(boundary),image_rank=image_rank,
        exact_kernel_rank=len(kernel),source_basis_rank=len(source_rows),
        original_ambient_columns=len(initial_columns),appended_absent_cubics=len(appended),
        extended_ambient_columns=len(columns),checked_normal_forms=len(boundary),
        kernel_source_witnesses=len(asserted),full_pivot_reduction_checked=True,
        absent_coordinates_preserved=True,relations=[independent.decoded(row,boundary) for row in asserted])


def verify_pending_inputs(columns,old_rows,generators,processed,records):
    rows=list(old_rows)
    pivots={row.bit_length()-1:i for i,row in enumerate(rows)}
    index={monomial:i for i,monomial in enumerate(columns)}
    assert 0<=processed<=len(generators)
    assert len(records)==len(generators)-processed
    for generator_index,record in zip(range(processed,len(generators)),records):
        image=encode(generators[generator_index],index)
        remainder,witness=full_normal_form(image,rows,pivots)
        expected=dict(generator_index=generator_index,reduction_mask_hex=format(witness,'x'),new_basis_id=None)
        if remainder:
            identifier=len(rows)
            pivot=remainder.bit_length()-1
            assert pivot not in pivots
            digest=sha256(remainder.to_bytes(max(1,(remainder.bit_length()+7)//8),'little')).hexdigest()
            expected.update(new_basis_id=identifier,pivot=pivot,row_sha256=digest)
            rows.append(remainder);pivots[pivot]=identifier
        assert record==expected
    basis={pivot:rows[i] for pivot,i in pivots.items()}
    assert all(independent.member(encode(poly,index),basis) for poly in generators)
    return rows


def verify_degree_work(work,caps):
    for key in ('generated_rows','term_visits','xors','bit_work'):
        assert 0 <= work[key] <= caps['max_'+key]
    assert 0 <= work['peak_logical_bits'] <= caps['max_logical_bits']


def verify_boundary_saturation(saved,equations):
    variables,degree = saved['variables'],saved['degree']
    assert 0<=variables<=9 and 1<=degree<=4
    cols = independent.columns(variables,degree+1)
    low_count = len(independent.columns(variables,degree))
    index = {monomial:i for i,monomial in enumerate(cols)}
    verify_degree_work(saved['work'],saved['caps'])
    if not saved['columns']:
        assert saved['status']=='resource_limit' and not saved['records']
        return dict(status=saved['status'],preallocation_cap=True,certified_rows=0)
    assert saved['columns']==cols
    encoded_inputs = [encode(poly,index) for poly in equations]
    expected_normalized = [[m for j,m in enumerate(cols) if row>>j&1] for row in encoded_inputs]
    if saved['status']=='complete':
        assert saved['normalized_generators']==expected_normalized
    else:
        assert saved['normalized_generators']==expected_normalized[:len(saved['normalized_generators'])]
    rows,pivots,low,edges = [],{},[],0
    for identifier,record in enumerate(saved['records']):
        assert record['id']==identifier
        origin=record['origin']
        if 'generator' in origin:
            assert 0<=origin['generator']<len(encoded_inputs)
            value=encoded_inputs[origin['generator']]
        else:
            parent,variable=origin['parent'],origin['variable']
            assert 0<=parent<identifier and parent in low and 0<=variable<variables
            value=encode(independent.multiply_variable(independent.decoded(rows[parent],cols),variable),index)
        earlier=record['earlier_rows']
        assert earlier.bit_length()<=identifier
        value ^= linear_combination(rows,earlier)
        assert value and value==record['row']
        pivot=value.bit_length()-1
        assert pivot==record['pivot'] and pivot not in pivots
        pivots[pivot]=identifier;rows.append(value);edges+=earlier.bit_count()
        if pivot<low_count:
            low.append(identifier)
    assert saved['low_ids']==low
    assert saved['polynomials']==[[m for j,m in enumerate(cols) if rows[i]>>j&1] for i in low]
    complete=saved['status']=='complete'
    products=0
    if complete:
        assert saved['reason']=='queue_exhausted' and saved['queue_position']==len(low)
        assert saved['unfinished_origin'] is None
        full_basis={pivot:rows[i] for pivot,i in pivots.items()}
        for row in encoded_inputs:
            assert independent.member(row,full_basis)
        for i in low:
            polynomial=independent.decoded(rows[i],cols)
            for variable in range(variables):
                assert independent.member(encode(independent.multiply_variable(polynomial,variable),index),full_basis)
                products+=1
        expected,ranks=repeated_low_closure(variables,equations,degree)
        assert independent.same_span(expected,[rows[i] for i in low])
    else:
        assert saved['status']=='resource_limit'
        ranks=None
    return dict(status=saved['status'],degree=degree,variables=variables,
                certified_rows=len(rows),elimination_edges=edges,retained_low_rank=len(low),
                completed_fixed_point=complete,terminal_product_checks=products,
                independent_repeated_ranks=ranks,polynomials=saved['polynomials'])


def verify_flat_completion(saved,equations):
    variables,degree=saved['variables'],saved['degree']
    assert 0<=variables<=9 and 1<=degree<=4
    verify_degree_work(saved['work'],saved['caps'])
    if saved['status']=='resource_limit':
        return dict(status='resource_limit',completion_claimed=False)
    cols=independent.columns(variables,degree)
    index={m:i for i,m in enumerate(cols)}
    lower_count=len(independent.columns(variables,degree-1))
    inputs=[encode(poly,index) for poly in equations]
    own_basis=independent.row_basis(inputs)
    free=[j for j in range(len(cols)) if j not in own_basis]
    lower=[row for pivot,row in sorted(own_basis.items(),reverse=True) if pivot<lower_count]
    defect=len(free)-(lower_count-len(lower))
    assert defect>=0
    if saved['status']=='not_flat':
        assert saved['flatness_defect']==defect>0
        assert saved['quotient_dimension']==len(free)
        assert saved['lower_quotient_dimension']==lower_count-len(lower)
        return dict(status='not_flat',flatness_defect=defect,completion_claimed=False)
    assert saved['status']=='complete' and defect==saved['flatness_defect']==0
    assert saved['columns']==cols and saved['free_columns']==free
    assert saved['original_basis']==[row for _,row in sorted(own_basis.items(),reverse=True)]
    assert saved['lower_basis']==lower
    position={j:k for k,j in enumerate(free)}
    normal_table=[]
    for j in range(len(cols)):
        remainder=independent.remainder(1<<j,own_basis)
        assert all(not (remainder>>pivot&1) for pivot in own_basis)
        normal_table.append(sum(((remainder>>column)&1)<<i for i,column in enumerate(free)))
    assert saved['normal_table']==normal_table
    d=len(free)
    assert saved['quotient_dimension']==d
    section=saved['section']
    assert len(section)==d and all(row.bit_length()<=lower_count for row in section)
    assert all(linear_combination(normal_table,row)==1<<j for j,row in enumerate(section))

    def product_normal(variable,row):
        poly=independent.multiply_variable(independent.decoded(row,cols),variable)
        return linear_combination(normal_table,encode(poly,index))

    operators=[[product_normal(i,row) for row in section] for i in range(variables)]
    assert saved['operators']==operators
    defects=[]
    for i in range(variables):
        defects.extend(dict(origin=dict(kind='alias',variable=i,lower_row=j),row=product_normal(i,row))
                       for j,row in enumerate(lower))
        defects.extend(dict(origin=dict(kind='idempotent',variable=i,column=j),
            row=linear_combination(operators[i],operators[i][j])^operators[i][j]) for j in range(d))
    for i in range(variables):
        for j in range(i+1,variables):
            defects.extend(dict(origin=dict(kind='commutator',first=i,second=j,column=k),
                row=linear_combination(operators[i],operators[j][k])^
                    linear_combination(operators[j],operators[i][k])) for k in range(d))
    assert saved['defects']==defects
    high_cols=independent.columns(variables,degree+1)
    high_index={monomial:j for j,monomial in enumerate(high_cols)}
    one_step=list(inputs)
    for row in own_basis.values():
        polynomial=independent.decoded(row,cols)
        one_step.extend(encode(independent.multiply_variable(polynomial,i),high_index)
                        for i in range(variables))
    one_step_basis=independent.row_basis(one_step)
    assert all(independent.member(linear_combination(section,item['row']),one_step_basis)
               for item in defects)
    invariant=[]
    for identifier,record in enumerate(saved['invariant_certificates']):
        origin=record['origin']
        if 'defect' in origin:
            assert 0<=origin['defect']<len(defects)
            original=defects[origin['defect']]['row']
        else:
            assert 0<=origin['parent']<identifier and 0<=origin['variable']<variables
            original=linear_combination(operators[origin['variable']],invariant[origin['parent']])
            parent_low=linear_combination(section,invariant[origin['parent']])
            product=encode(independent.multiply_variable(independent.decoded(parent_low,cols),
                                                          origin['variable']),index)
            assert independent.member(product^linear_combination(section,original),own_basis)
        assert record['original']==original and record['earlier_rows'].bit_length()<=identifier
        row=original^linear_combination(invariant,record['earlier_rows'])
        assert row==record['row'] and row
        invariant.append(row)
    wb=independent.row_basis(invariant)
    assert len(wb)==len(invariant)==saved['invariant_rank']
    assert saved['invariant_queue_processed']==len(invariant)
    assert all(independent.member(item['row'],wb) for item in defects)
    assert all(independent.member(linear_combination(op,row),wb) for op in operators for row in invariant)
    added=[linear_combination(section,row) for row in invariant]
    assert saved['added_low_rows']==added
    final=[encode(poly,index) for poly in saved['polynomials']]
    assert independent.same_span(final,inputs+added)
    assert len(independent.row_basis(final))==len(cols)-(d-len(invariant))
    assert saved['final_quotient_dimension']==d-len(invariant)
    expected,ranks=repeated_low_closure(variables,equations,degree)
    assert independent.same_span(final,expected)
    points=[point for point in range(1<<variables)
            if all(independent.evaluate(poly,point)==0 for poly in equations)]
    final_points=[point for point in range(1<<variables)
            if all(independent.evaluate(poly,point)==0 for poly in saved['polynomials'])]
    assert points==final_points and len(points)==d-len(invariant)<=lower_count
    return dict(status='complete',completion_claimed=True,variables=variables,degree=degree,
        quotient_dimension=d,checked_defects=len(defects),invariant_rank=len(invariant),
        exact_final_quotient_dimension=len(points),literal_points=points,
        independent_repeated_ranks=ranks,normal_form_section_checked=True,
        invariant_closure_leastness_checked=True,
        initial_defects_checked_in_one_low_step=len(defects),
        operator_row_lifts_checked=True)


def verify_spectral_points(saved,completion,flat_audit):
    verify_degree_work(saved['work'],saved['caps'])
    if saved['status']=='resource_limit':
        return dict(status='resource_limit',candidate_coverage_verified=False)
    assert saved['status']=='complete' and flat_audit['completion_claimed']
    assert saved['no_assignment_enumeration']
    d=completion['quotient_dimension']
    wb=independent.row_basis(record['row'] for record in completion['invariant_certificates'])
    free=[j for j in range(d) if j not in wb]

    def project(value):
        value=independent.remainder(value,wb)
        return sum(((value>>column)&1)<<j for j,column in enumerate(free))

    operators=[[project(op[j]) for j in free] for op in completion['operators']]
    assert saved['quotient_free_columns']==free and saved['operators']==operators
    q=len(free)
    assert q==completion['final_quotient_dimension']==saved['quotient_dimension']
    assert all(linear_combination(op,column)==column for op in operators for column in op)
    for i in range(len(operators)):
        for j in range(i+1,len(operators)):
            assert all(linear_combination(operators[i],operators[j][k])==
                       linear_combination(operators[j],operators[i][k]) for k in range(q))
    points=flat_audit['literal_points']
    assert saved['points']==points and len(points)==q
    groups=[points] if points else []
    dimensions=[dict(variable=-1,component_dimensions=[q] if q else [])]
    for variable in range(completion['variables']):
        children=[]
        for group in groups:
            for bit in (0,1):
                child=[point for point in group if (point>>variable)&1==bit]
                if child:
                    children.append(child)
        groups=children
        dimensions.append(dict(variable=variable,component_dimensions=[len(group) for group in groups]))
    assert saved['split_dimensions']==dimensions
    assert all(len(group)==1 for group in groups)
    return dict(status='complete',candidate_coverage_verified=True,points=points,
                checked_joint_components=q,checked_coordinate_splits=completion['variables'],
                auditor_literal_points_only=True,producer_spectral_method_checked=True)


def reconstruct_source(phase,trace):
    """Replay the immutable source DAG without importing its producer."""
    variables=phase['variables'];cols=trace['final_columns']
    assert variables<=128 and len(cols)<=200000 and len(set(cols))==len(cols)
    low=independent.columns(variables,2)
    assert cols[:len(low)]==low
    assert all(0<=m<1<<variables and m.bit_count()<=3 for m in cols)
    index={m:j for j,m in enumerate(cols)}
    rows=[];pivots=set();edges=hash_bytes=origin_terms=0
    generators=phase['normalized_generators']
    for rid,record in enumerate(trace['basis_records']):
        assert record['id']==rid and rid<60000
        origin=record['origin']
        if 'generator' in origin:
            assert 0<=origin['generator']<len(generators)
            poly=generators[origin['generator']]
        else:
            parent,variable=origin['parent'],origin['variable']
            assert 0<=parent<rid and 0<=variable<variables
            assert rows[parent].bit_length()<=len(low)
            poly=[cols[j] | (1<<variable) for j in range(rows[parent].bit_length())
                  if rows[parent]>>j&1]
        origin_terms+=len(poly)
        row=encode(poly,index)
        mask=int(record['reduction_mask_hex'],16)
        assert mask.bit_length()<=rid
        edges+=mask.bit_count()
        row^=linear_combination(rows,mask)
        pivot=row.bit_length()-1
        assert row and pivot==record['pivot'] and pivot not in pivots
        assert cols[pivot].bit_count()==record['degree']
        raw=row.to_bytes((row.bit_length()+7)//8,'little')
        assert sha256(raw).hexdigest()==record['row_sha256']
        hash_bytes+=len(raw);pivots.add(pivot);rows.append(row)
    assert len(rows)==phase['basis_rank']
    return rows,dict(certified_rows=len(rows),certified_reduction_edges=edges,
        original_columns=len(cols),source_hash_bytes=hash_bytes,
        source_origin_term_visits=origin_terms,coefficient_payload_bits=sum(r.bit_length() for r in rows))


def verify_source_work(work,caps):
    assert all(type(x) is int and x>=0 for x in work.values())
    for key,cap in [('source_insertions','max_source_insertions'),('term_visits','max_term_visits'),
                    ('bit_work','max_bit_work'),('peak_logical_bits','max_logical_bits')]:
        assert work[key]<=caps[cap]
    assert work['coefficient_xors']+work['witness_xors']<=caps['max_xors']
    assert work['gzip_bytes']<=caps['max_gzip_bytes']
    assert work['decoded_bytes']<=caps['max_decoded_bytes']


def verify_affine_readout(saved,variables,polynomials):
    rows=[]
    for poly in polynomials:
        if all(m.bit_count()<=1 for m in poly):
            rows.append(sum(1<<(0 if m==0 else m.bit_length()) for m in poly))
    basis=independent.row_basis(rows)
    if 0 in basis:
        assert saved['status']=='complete' and saved['points']==[] and saved['reason']=='contradiction'
        return []
    free=[i for i in range(variables) if i+1 not in basis]
    chart=[independent.remainder(1<<(i+1),basis) for i in range(variables)]
    assert saved['dimension']==len(free) and saved['chart']==chart
    expected=[x for x in range(1<<variables) if all((row&(1|(x<<1))).bit_count()%2==0 for row in rows)]
    assert len(expected)==1<<len(free)
    if len(expected)>16:
        assert saved['status']=='resource_limit' and saved['reason']=='affine_candidate_cap'
        assert saved['candidate_count']==len(expected)
        return None
    assert saved['status']=='complete' and sorted(saved['points'])==expected
    return expected


def verify_candidates(saved,candidates,trial,method):
    public,circuit=trial['public_parameters'],trial['circuit']
    N,alpha,beta=public['N'],public['alpha'],public['beta']
    limit=16 if method=='affine_cover' else min(64,len(independent.columns(alpha,2)))
    assert saved['candidate_limit']==limit and len(candidates)<=limit
    assert saved['method']==method and saved['more_than_old_sixteen']==(len(candidates)>16)
    records=[];factors=[]
    for x in sorted(candidates):
        row=dict(candidate=x,accepted=False)
        if not 1<x<N or x.bit_length()!=alpha:
            row['reason']='range_or_length';records.append(row);continue
        q,remainder=divmod(N,x);row.update(quotient=q,remainder=remainder)
        if remainder or q.bit_length()!=beta:
            row['reason']='division_or_cofactor_length';records.append(row);continue
        assignment=early.simulate_direct(N,alpha,beta,trial['construction_plan'],x,q)
        valid=all(independent.evaluate(poly,assignment)==0 for poly in circuit['equations'])
        row.update(original_wire_assignment=assignment,original_equations_valid=valid)
        if valid:
            row.update(accepted=True,reason='checked_integer_factor_and_original_circuit');factors.append([x,q])
        else:row['reason']='original_equation_failure'
        records.append(row)
    assert saved['records']==records and saved['factor_pairs']==factors
    assert saved['status']==('factor_found' if factors else 'complete_no_factor')
    verify_degree_work(saved['work'],saved['caps'])
    return dict(method=method,candidate_limit=limit,checked_candidates=len(candidates),
                checked_factor_pairs=factors,original_equation_checks=len(factors)*len(circuit['equations']))


def bounded_json(path,compressed_cap=64<<20,decoded_cap=256<<20):
    path=Path(path);compressed=path.suffix=='.gz'
    assert path.stat().st_size<=(compressed_cap if compressed else decoded_cap)
    digest=sha256()
    with path.open('rb') as stream:
        while block:=stream.read(65536):digest.update(block)
    if compressed:
        with gzip.open(path,'rb') as stream:raw=stream.read(decoded_cap+1)
    else:raw=path.read_bytes()
    assert len(raw)<=decoded_cap
    binding=dict(filename=path.name,artifact_bytes=path.stat().st_size,
        artifact_sha256=digest.hexdigest(),decoded_bytes=len(raw),decoded_sha256=sha256(raw).hexdigest())
    return json.loads(raw),binding


def check_gzip_binding(saved,binding):
    assert saved['filename']==binding['filename']
    assert saved['compressed_bytes']==binding['artifact_bytes']
    assert saved['compressed_sha256']==binding['artifact_sha256']
    assert saved['decoded_bytes']==binding['decoded_bytes']
    assert saved['decoded_sha256']==binding['decoded_sha256']
    assert saved['retained_scalar_payload_bound']==8*binding['decoded_bytes']


def audit_small(saved,source_caps,boundary_caps):
    projection=[]
    for row in saved['projection']['projection_controls']:
        phase,trace=row['source_phase'],row['source_trace']
        old,stats=reconstruct_source(phase,trace)
        rows=verify_pending_inputs(trace['final_columns'],old,phase['normalized_generators'],
            phase['initial_generators_processed'],row['projection']['pending_source_insertions'])
        result=verify_boundary_projection(row['projection'],phase['variables'],trace['final_columns'],rows,
                                           row['declaration']['observed'])
        verify_source_work(row['work'],source_caps)
        assert row['work']['source_rows_reconstructed']==len(old)
        assert row['work']['proof_edges']==stats['certified_reduction_edges']
        assert row['work']['pending_inputs']==len(phase['normalized_generators'])-phase['initial_generators_processed']
        image=[int(r['translated_hex'],16) for r in row['projection']['images']]
        basis=independent.row_basis(rows)
        literal=[mask for mask in range(1<<len(image)) if independent.member(linear_combination(image,mask),basis)]
        assert len(literal)==1<<result['exact_kernel_rank']
        assert row['comparison']==dict(exhaustive_boundary_vectors=1<<len(image),kernel_cardinality=len(literal),
            exact_kernel=True,all_image_and_kernel_witnesses=True)
        result.pop('relations');projection.append(dict(name=row['declaration']['name'],**result))
    degree=[]
    for row in saved['degree']:
        closure=verify_boundary_saturation(row['closure'],row['equations'])
        completion=verify_flat_completion(row['completion'],row['closure']['polynomials'])
        literal=[x for x in range(1<<row['variables']) if all(independent.evaluate(p,x)==0 for p in row['equations'])]
        assert literal==row['literal_points']
        spectral=verify_spectral_points(row['spectral'],row['completion'],completion) if row['spectral'] else None
        degree.append(dict(name=row['name'],closure=closure,completion=completion,spectral=spectral))
    assert len(saved['projection']['resource_controls'])==10
    expected_caps=[('max_variables',2,'source_dimensions'),('max_columns',6,'source_dimensions'),
        ('max_basis_rows',0,'source_basis_rows'),('max_source_insertions',0,'source_insertions'),
        ('max_term_visits',0,'term_visits'),('max_xors',0,'xors'),('max_bit_work',0,'selected_bit_work'),
        ('max_logical_bits',0,'logical_payload'),('max_observed_bits',2,'observed_bits'),
        ('max_boundary_degree',2,'boundary_degree')]
    assert [(next(iter(row['override'])),next(iter(row['override'].values())),row['reason'])
            for row in saved['projection']['resource_controls']]==expected_caps
    for row in saved['projection']['resource_controls']:
        assert row['status']=='resource_limit' and len(row['override'])==1
        caps=source_caps|row['override']
        if row['work'] is not None:verify_source_work(row['work'],caps)
    assert len(saved['inputs'])==4 and saved['inputs'][0]['status']=='complete'
    assert all(row['status']=='resource_limit' for row in saved['inputs'][1:])
    for row in saved['inputs']:verify_source_work(row['work'],source_caps|row.get('override',{}))
    raw=json.dumps({'values':[0,1,2]}).encode();packed=gzip.compress(raw,mtime=0)
    check_gzip_binding(saved['inputs'][0]['descriptor'],dict(filename='small.json.gz',
        artifact_bytes=len(packed),artifact_sha256=sha256(packed).hexdigest(),decoded_bytes=len(raw),
        decoded_sha256=sha256(raw).hexdigest()))
    return dict(projection_controls=projection,degree_controls=degree,
        projection_resource_controls=10,bounded_reader_controls=4,
        resource_scope='Saved bounded cap exits and counters; no producer imports or arbitrary-budget completeness claim.')


def audit_actual(answer,old,trace,source_caps,boundary_caps):
    final=old['geometric']['phases'][-1];phase=final['result']
    assert answer['public_parameters']==old['public_parameters']
    assert answer['source_phase_index']==final['index'] and answer['inherited_status']==old['status']=='inconclusive'
    assert answer['inherited_reason']==old['reason'] and answer['no_prior_cap_reclassification']
    assert answer['inherited_work']==dict(construction=old['construction_work'],prefix=old['prefix']['work'],
        residual_rebuild=old.get('residual_rebuild',{}).get('work'),
        inference=old['geometric']['aggregate_work'],readout=old['readout_work'])
    assert answer['source_caps']==source_caps and answer['boundary_caps']==boundary_caps
    assert answer['inherited_phase_status']==phase['status']=='resource_limit'
    assert answer['inherited_phase_reason']==phase['reason'] and answer['no_factors_supplied']
    rows,source_audit=reconstruct_source(phase,trace)
    reconstructed=answer['reconstruction_work'];verify_source_work(reconstructed,source_caps)
    assert reconstructed['source_rows_reconstructed']==len(rows)
    assert reconstructed['proof_edges']==source_audit['certified_reduction_edges']
    assert reconstructed['hash_bytes']==source_audit['source_hash_bytes']
    assert reconstructed['term_visits']==source_audit['source_origin_term_visits']
    assert reconstructed['coefficient_xors']==source_audit['source_origin_term_visits']+source_audit['certified_reduction_edges']
    assert reconstructed['witness_xors']==0
    boundary=answer['boundary'];pending=boundary['pending_source_insertions']
    rows=verify_pending_inputs(trace['final_columns'],rows,phase['normalized_generators'],
                              phase['initial_generators_processed'],pending)
    assert reconstructed['pending_inputs']==len(pending)
    assert reconstructed['source_insertions']==phase['basis_rank']+len(pending)
    assert answer['source_summary']==dict(original_basis_rank=phase['basis_rank'],extended_basis_rank=len(rows),
        original_columns=len(trace['final_columns']),coefficient_payload_bits=sum(r.bit_length() for r in rows),
        processed_initial_generators=phase['initial_generators_processed'],pending_initial_generators=len(pending))
    observed=[final['source_chart'][i] for i in old['circuit']['x_variables']]
    projection=verify_boundary_projection(boundary,phase['variables'],trace['final_columns'],rows,observed)
    work=answer['source_and_projection_work'];verify_source_work(work,source_caps)
    assert all(work[k]>=reconstructed[k] for k in reconstructed)
    assert work['boundary_columns']==projection['boundary_columns']
    assert work['appended_coordinates']==projection['appended_absent_cubics']
    closure=verify_boundary_saturation(answer['closure'],boundary['boundary_relations'])
    completion=verify_flat_completion(answer['flat_completion'],answer['closure']['polynomials'])
    affine=verify_affine_readout(answer['affine_readout'],len(observed),answer['closure']['polynomials'])
    spectral=None;checked=None
    if affine is not None:
        method='affine_cover';candidates=affine
    elif 'spectral_readout' in answer:
        spectral=verify_spectral_points(answer['spectral_readout'],answer['flat_completion'],completion)
        method='flat_operators';candidates=spectral.get('points')
    else:candidates=None
    if candidates is not None:
        checked=verify_candidates(answer['candidate_verification'],candidates,old,method)
        assert answer['factor_pairs']==checked['checked_factor_pairs']
        assert answer['status']==('factor_found' if answer['factor_pairs'] else 'inconclusive')
    else:
        assert answer['status']=='inconclusive' and answer['factor_pairs']==[]
        assert answer['reason']=='nonflat_or_completion_cap'
    projection.pop('relations')
    diagnostic=boundary_diagnostics(boundary,answer['closure']['polynomials'])
    return dict(source_trial=answer['source_trial_index'],N=answer['public_parameters']['N'],
        tree_seed=answer['public_parameters']['tree_seed'],source_phase=final['index'],
        source=source_audit,projection=projection,closure=closure,completion=completion,
        spectral=spectral,candidate_verification=checked,status=answer['status'],reason=answer['reason'],
        inherited_costs_retained=True,inherited_cap_preserved=True,
        selected_source_chart='final frozen phase source chart',source_work=work,
        exact_boundary_diagnostics=diagnostic)


def boundary_diagnostics(boundary,closed_polynomials):
    """Bounded exhaustive audit, never an inference readout or source input."""
    alpha=boundary['boundary_variables'];assert alpha in (8,9)
    translated=[int(row['translated_hex'],16) for row in boundary['images']]
    raw_kernel,raw_rank=independent_kernel(translated)
    columns=boundary['boundary_monomials'];index={m:j for j,m in enumerate(columns)}
    relations=[encode(poly,index) for poly in boundary['boundary_relations']]
    assert all(independent.member(row,independent.row_basis(relations)) for row in raw_kernel)
    low_count=len(independent.columns(alpha,2))
    raw_low=[row for pivot,row in independent.row_basis(raw_kernel).items() if pivot<low_count]
    projected_low=[row for pivot,row in independent.row_basis(relations).items() if pivot<low_count]
    assert independent.same_span(raw_low,projected_low)
    forms=[1]+[1<<i for i in range(1,alpha-1)]+[1]
    free_columns=independent.columns(alpha-2,3);free_index={m:j for j,m in enumerate(free_columns)}
    pin_kernel,pin_rank=independent_kernel([encode(independent.substitute((m,),forms),free_index) for m in columns])
    assert independent.same_span(pin_kernel,raw_kernel) and pin_rank==raw_rank
    reduced=independent.row_basis(encode(independent.substitute(poly,forms),free_index)
                                  for poly in boundary['boundary_relations'])
    closed_reduced=independent.row_basis(encode(independent.substitute(poly,forms),free_index)
                                         for poly in closed_polynomials)
    assert len(reduced)==len(relations)-len(raw_kernel)
    zeroes=[x for x in range(1<<alpha) if all(independent.evaluate(poly,x)==0 for poly in boundary['boundary_relations'])]
    closed_zeroes=[x for x in range(1<<alpha) if all(independent.evaluate(poly,x)==0 for poly in closed_polynomials)]
    assert zeroes==closed_zeroes
    free_zeroes=[x for x in range(1<<(alpha-2)) if all(
        independent.evaluate(independent.decoded(row,free_columns),x)==0 for row in reduced.values())]
    assert len(free_zeroes)==len(zeroes)
    result=dict(raw_substitution_rank=raw_rank,endpoint_pin_alias_rank=len(raw_kernel),
        genuine_projected_relation_rank=len(reduced),projected_new_degree_at_most_two_rank=0,
        closed_nonalias_rank=len(closed_reduced),
        closed_new_degree_at_most_two_rank=sum(free_columns[p].bit_count()<=2 for p in closed_reduced),
        free_operand_bits=alpha-2,initial_affine_candidate_count=1<<(alpha-2),
        exact_boundary_zero_count=len(zeroes),exact_closed_zero_count=len(closed_zeroes),
        endpoint_reduced_polynomials=[independent.decoded(row,free_columns) for row in reduced.values()],
        literal_assignment_checks=2*(1<<alpha)+(1<<(alpha-2)),
        scope='Auditor-only complete finite enumeration after public inference; neither candidate acquisition nor a factoring claim.')
    if alpha==8:
        cubic=(3,5,6,7,9,10);quadratic=(5,6,9,10)
        assert list(reduced.values())==[encode(cubic,free_index)]
        assert independent.polynomial_product((1,2),cubic)==quadratic
        assert not independent.member(encode(quadratic,free_index),reduced)
        assert independent.member(encode(quadratic,free_index),closed_reduced)
        # Shift free indices back to first-factor bit positions 1,...,6.
        ambient=encode(tuple(m<<1 for m in quadratic),index)
        image_residual=linear_combination([int(r['residual_hex'],16) for r in boundary['images']],ambient)
        assert image_residual
        raw=image_residual.to_bytes((image_residual.bit_length()+7)//8,'little')
        result['eligible_cubic_consequence']=dict(cubic=list(cubic),multiplier=[1,2],quadratic=list(quadratic),
            exact_boolean_product_verified=True,absent_from_old_full_cubic_source_preimage=True,
            source_remainder_sha256=sha256(raw).hexdigest(),source_remainder_bits=image_residual.bit_length(),
            present_in_completed_boundary_L3=True,
            notation='masks encode x=first-factor bit1, y=bit2, z=bit3, w=bit4')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=HERE/'results/higher-boundary-completion-checks.json')
    parser.add_argument('--output',type=Path,default=HERE/'results/higher-boundary-completion-audit.json')
    parser.add_argument('--small-only',action='store_true')
    args=parser.parse_args()
    data,binding=bounded_json(args.input,decoded_cap=128<<20)
    assert data['schema']=='higher-boundary-completion-v1'
    assert data['source_caps']==SOURCE_CAPS and data['boundary_caps']==BOUNDARY_CAPS
    assert sha256((HERE/'higher_boundary_completion.py').read_bytes()).hexdigest()==data['source_sha256']
    for name,digest in data['dependencies'].items():assert sha256((HERE/name).read_bytes()).hexdigest()==digest
    bounded=audit_small(data['small_checks'],data['source_caps'],data['boundary_caps'])
    if args.small_only:
        print(json.dumps(dict(all_passed=True,projection_controls=5,degree_controls=6,resource_controls=14)))
        return
    assert data['grid_status']=='complete' and data['completed_trials']==4 and data['all_declared_cases_retained']
    archive,archive_binding=geometric.load_result(HERE/'results/geometric-quadratic-family-checks.json.gz')
    assert data['inherited_archive']['compressed_sha256']==archive_binding['artifact_sha256']
    assert data['inherited_archive']['decoded_sha256']==archive_binding['uncompressed_sha256']
    old_audit_path=HERE/'results/geometric-quadratic-family-audit.json'
    old_audit_raw=old_audit_path.read_bytes();old_audit=json.loads(old_audit_raw)
    assert data['inherited_independent_audit']['sha256']==sha256(old_audit_raw).hexdigest()
    assert old_audit['all_passed'] and old_audit['producer_result_sha256']==archive_binding['uncompressed_sha256']
    assert old_audit['producer_source_sha256']==archive['source_sha256']==data['inherited_producer_source_sha256']
    manifest_raw=(HERE/'results/geometric-quadratic-family-manifest.json').read_bytes()
    assert data['inherited_manifest']['sha256']==sha256(manifest_raw).hexdigest()
    assert data['inherited_manifest']['bytes']==len(manifest_raw)
    assert data['inherited_independent_audit']['bytes']==len(old_audit_raw)
    assert data['common_retained_input_payload']==8*(len(manifest_raw)+len(old_audit_raw)+archive_binding['uncompressed_bytes'])
    assert data['inherited_driver_extra_work']==archive['driver_validation_repair']
    verify_source_work(data['common_input_work'],data['source_caps'])
    assert [r['source_trial'] for r in data['declared_cases']]==DECLARED_TRIALS
    assert [r['source_trial_index'] for r in data['trials']]==DECLARED_TRIALS
    audited=[];proofs=[]
    for answer,declaration in zip(data['trials'],data['declared_cases']):
        number=answer['source_trial_index'];old=archive['trials'][number]
        phase=old['geometric']['phases'][-1]
        assert declaration['N']==old['public_parameters']['N'] and declaration['tree_seed']==old['public_parameters']['tree_seed']
        assert declaration['final_phase']==phase['index'] and declaration['boundary_degree']==3
        assert declaration['observed_bits']==old['public_parameters']['alpha']
        assert declaration['affine_candidate_cap']==16
        assert declaration['flat_candidate_bound']==len(independent.columns(old['public_parameters']['alpha'],2))
        assert declaration['source_variables']==phase['result']['variables']
        assert declaration['source_basis_rank']==phase['result']['basis_rank']
        assert declaration['source_columns']==phase['result']['active_columns']
        assert declaration['prior_reason']==old['reason']
        descriptor=phase['result']['proof_artifact']
        trace,pbinding=bounded_json(HERE/'results'/descriptor['directory']/descriptor['filename'])
        assert pbinding['artifact_sha256']==descriptor['sha256']
        check_gzip_binding(answer['source_proof_binding'],pbinding);proofs.append(pbinding)
        print('Auditing cubic boundary',number,old['public_parameters'],flush=True)
        audited.append(audit_actual(answer,old,trace,data['source_caps'],data['boundary_caps']))
        print('Passed',number,audited[-1]['status'],audited[-1]['reason'],flush=True)
        del trace
    fixture_path=HERE/archive['fixture']['path'];fixture_raw=fixture_path.read_bytes()
    assert sha256(fixture_raw).hexdigest()==archive['fixture']['sha256']
    fixture=json.loads(fixture_raw);fixture_check=early.verify_fixture(fixture)
    for answer,audit in zip(data['trials'],audited):
        cert=next(r for r in fixture['records'] if r['N']==answer['public_parameters']['N'])['certification']
        p,q=cert['p'],cert['q'];diag=answer['post_result_diagnostics']
        assert diag['factor_pair']==[p,q] and diag['factors_used_only_after_public_return']
        for name,key,count in [('boundary','boundary_relations','boundary_evaluations'),
                              ('closure','polynomials','closure_evaluations'),
                              ('flat_completion','polynomials','flat_evaluations')]:
            polys=answer.get(name,{}).get(key,[])
            assert all(independent.evaluate(poly,x)==0 for x in (p,q) for poly in polys)
            assert diag[count]==2*len(polys)
        if audit['candidate_verification']:
            assert all({x,y}=={p,q} for x,y in audit['candidate_verification']['checked_factor_pairs'])
    totals=dict(trials=4,source_rows=sum(x['source']['certified_rows'] for x in audited),
        source_edges=sum(x['source']['certified_reduction_edges'] for x in audited),
        quotient_normal_forms=sum(x['projection']['checked_normal_forms'] for x in audited),
        exact_kernel_rows=sum(x['projection']['exact_kernel_rank'] for x in audited),
        absent_cubic_columns=sum(x['projection']['appended_absent_cubics'] for x in audited),
        boundary_closure_rows=sum(x['closure']['certified_rows'] for x in audited),
        factors=sum(x['status']=='factor_found' for x in audited),
        inconclusive=sum(x['status']=='inconclusive' for x in audited),
        candidate_checks=sum((x['candidate_verification'] or {}).get('checked_candidates',0) for x in audited))
    assert data['summary']==[dict(N=t['public_parameters']['N'],tree_seed=t['public_parameters']['tree_seed'],
        prior_reason=t['inherited_reason'],status=t['status'],reason=t['reason'],
        kernel_rank=t.get('boundary',{}).get('kernel_rank'),closure_status=t.get('closure',{}).get('status'),
        flat_status=t.get('flat_completion',{}).get('status'),flatness_defect=t.get('flat_completion',{}).get('flatness_defect'),
        method=t.get('method'),factor_pairs=t.get('factor_pairs',[])) for t in data['trials']]
    dependencies={Path(module.__file__).name:sha256(Path(module.__file__).read_bytes()).hexdigest()
                  for module in (geometric,early,independent)}
    result=dict(schema='higher-boundary-completion-audit-v1',all_passed=True,no_current_producer_imports=True,
        auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),producer_source_sha256=data['source_sha256'],
        producer_result_binding=binding,helper_source_hashes=data['dependencies'],
        independent_dependencies=dependencies,inherited_independent_audit_sha256=sha256(old_audit_raw).hexdigest(),
        inherited_archive_binding=archive_binding,source_proofs=proofs,small_checks=bounded,
        trials=audited,summary=totals,diagnostic_fixture=fixture_check,
        scope='Final source DAGs and new certificates replayed independently; complete earlier chart acquisition is bound through the frozen independent geometric audit. Literal boundary enumeration occurs only in this bounded auditor, never the public spectral readout.')
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,**totals),sort_keys=True))


if __name__=='__main__':
    main()
