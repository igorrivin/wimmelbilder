#!/usr/bin/env python3
"""Exact shared-separator contraction of two frozen arithmetic cubic rows.

The public table compiler evaluates two five-variable scopes, never the
full seven-variable assignment set.  Known factors are not compiler inputs.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULT = HERE/'results/higher-boundary-completion-checks.json'
AUDIT = HERE/'results/higher-boundary-completion-audit.json'
SOURCE_TRIAL = 14
SEPARATOR = (1, 2, 3)
PRIVATE = ((0, 4), (5, 6))


def read_bound(path, maximum=4 << 20):
    size=path.stat().st_size
    if size>maximum:
        raise ValueError('fixed input-artifact cap exceeded')
    raw=path.read_bytes()
    return json.loads(raw),dict(path=str(path.relative_to(HERE)),bytes=size,
                               sha256=sha256(raw).hexdigest())


def xor_normalize(terms):
    present=set()
    for term in terms:
        if term in present:present.remove(term)
        else:present.add(term)
    return tuple(sorted(present))


def support(polynomial):
    union=0
    for term in polynomial:union |= term
    return tuple(i for i in range(union.bit_length()) if union>>i&1)


def extract_rows(result):
    """Use only the public trial identity, source forms and preimage rows."""
    assert result['schema']=='higher-boundary-completion-v1'
    trial=next(t for t in result['trials'] if t['source_trial_index']==SOURCE_TRIAL)
    assert trial['public_parameters']['N']==130813
    assert trial['public_parameters']['alpha']==9 and trial['public_parameters']['tree_seed'] is None
    boundary=trial['boundary'];assert boundary['boundary_variables']==9
    forms=boundary['observed_forms']
    assert forms[0]==forms[-1]==1
    assert len(set(forms[1:-1]))==7 and all(f>1 and f&(f-1)==0 for f in forms[1:-1])
    # Endpoint bits are one.  Every remaining index is shifted down by one.
    substituted=[xor_normalize((term & 254)>>1 for term in polynomial)
                 for polynomial in boundary['boundary_relations']]
    columns=sorted(range(128),key=lambda m:(m.bit_count(),m))
    columns=[m for m in columns if m.bit_count()<=3]
    positions={m:j for j,m in enumerate(columns)}
    basis={};xors=0;terms=0
    for polynomial in substituted:
        value=0
        for term in polynomial:
            value ^= 1<<positions[term];terms+=1
        while value:
            pivot=value.bit_length()-1
            if pivot not in basis:
                basis[pivot]=value;break
            value ^= basis[pivot];xors+=1
    # Canonical systematic basis, independent of redundant input rows.
    for pivot in sorted(basis):
        for other in sorted(basis):
            if other!=pivot and basis[other]>>pivot&1:
                basis[other]^=basis[pivot];xors+=1
    rows=[tuple(sorted(m for j,m in enumerate(columns) if value>>j&1)) for value in basis.values()]
    assert len(rows)==2
    ordered=[]
    for private in PRIVATE:
        target=tuple(sorted(SEPARATOR+private))
        matches=[row for row in rows if support(row)==target]
        assert len(matches)==1
        ordered.append(matches[0])
    assert ordered[0]!=ordered[1]
    assert set(support(ordered[0])) & set(support(ordered[1]))==set(SEPARATOR)
    return ordered,dict(source_trial=SOURCE_TRIAL,public_parameters=trial['public_parameters'],
        boundary_rows=len(boundary['boundary_relations']),endpoint_substitutions=len(substituted),
        source_term_visits=sum(len(p) for p in boundary['boundary_relations']),
        substituted_term_visits=terms,elimination_xors=xors,nonalias_rank=2,
        acquisition_scope='Endpoint substitution and exact row-space extraction from the frozen source preimage.')


def assignment(positions, word):
    return sum(((word>>j)&1)<<position for j,position in enumerate(positions))


def compile_local_table(polynomial, private):
    assert support(polynomial)==tuple(sorted(SEPARATOR+private))
    table=[];truth_patterns=[];term_tests=0;local_evaluations=0;integer_additions=0
    for shared_word in range(8):
        shared=assignment(SEPARATOR,shared_word)
        count=0;pattern=0
        for private_word in range(4):
            point=shared | assignment(private,private_word)
            value=0
            for monomial in polynomial:
                value ^= int(point & monomial == monomial)
                term_tests+=1
            valid=1^value
            pattern |= valid<<private_word
            count+=valid;integer_additions+=1;local_evaluations+=1
        assert count==pattern.bit_count()
        table.append(count);truth_patterns.append(pattern)
    assert local_evaluations==32
    return dict(polynomial=list(polynomial),scope=list(support(polynomial)),
        separator=list(SEPARATOR),private=list(private),table=table,
        private_validity_masks=truth_patterns,local_zero_count=sum(table),
        local_assignment_count=32,work=dict(local_evaluations=local_evaluations,
        monomial_tests=term_tests,parity_xors=term_tests,integer_additions=integer_additions,
        table_entries=8),indexing='Bit j of each table index is separator[j]; bit j of each four-bit validity mask is private assignment j.')


def contract(rows):
    """Compile first, then contract the common separator exactly once."""
    assert len(rows)==2
    local=[compile_local_table(row,private) for row,private in zip(rows,PRIVATE)]
    products=[];total=0
    for left,right in zip(local[0]['table'],local[1]['table']):
        value=left*right;products.append(value);total+=value
    separate=[row['local_zero_count'] for row in local]
    lifted=[4*value for value in separate]
    # This comparison is exact arithmetic, not an independence assumption.
    product_prediction=Fraction(lifted[0]*lifted[1],128)
    return dict(status='complete',local_factors=local,entrywise_products=products,
        shared_count=total,separator_assignments=8,full_variable_count=7,
        separate_local_counts=separate,separate_lifted_counts=lifted,
        independent_separator_product_count=separate[0]*separate[1],
        product_of_marginals_prediction=dict(numerator=product_prediction.numerator,
            denominator=product_prediction.denominator),
        discrepancy_from_product_of_marginals=dict(numerator=(Fraction(total)-product_prediction).numerator,
            denominator=(Fraction(total)-product_prediction).denominator),
        work=dict(local_evaluations=64,monomial_tests=sum(x['work']['monomial_tests'] for x in local),
            parity_xors=sum(x['work']['parity_xors'] for x in local),local_integer_additions=64,
            local_total_additions=16,local_mask_popcount_checks=16,
            shared_coordinate_bit_reads=48,private_coordinate_bit_reads=128,
            local_assignment_or_operations=64,
            contraction_integer_multiplications=8,contraction_integer_additions=8,
            full_assignment_evaluations=0),
        representation=dict(input_monomial_masks=sum(len(row) for row in rows),mask_width_bits=7,
            input_mask_payload_bits=7*sum(len(row) for row in rows),compiled_count_entries=16,
            count_entry_bound_bits=3,compiled_count_payload_bits=48,
            optional_local_validity_bits=64,product_entries=8,product_bound_bits=5,
            output_count_bound_bits=8),
        scope='One shared separator; local tables use64 five-bit evaluations in total. No full seven-bit assignment enumeration, factor readout, or claimed general width bound.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/shared-boundary-tensor-checks.json')
    args=parser.parse_args()
    source,source_binding=read_bound(RESULT)
    prior,prior_binding=read_bound(AUDIT)
    assert prior['all_passed'] and prior['producer_result_binding']['decoded_sha256']==source_binding['sha256']
    assert sha256((HERE/'higher_boundary_completion.py').read_bytes()).hexdigest()==source['source_sha256']
    assert sha256((HERE/'check_higher_boundary_completion.py').read_bytes()).hexdigest()==prior['auditor_sha256']
    rows,extraction=extract_rows(source)
    result=contract(rows)
    # Existing independent exhaustive diagnostics are read only after the
    # table contraction. They provide no local table or factor input.
    diagnostic=next(t for t in prior['trials'] if t['source_trial']==SOURCE_TRIAL)['exact_boundary_diagnostics']
    assert {tuple(row) for row in diagnostic['endpoint_reduced_polynomials']}==set(rows)
    assert diagnostic['genuine_projected_relation_rank']==2
    expected=diagnostic['exact_boundary_zero_count']
    assert result['shared_count']==expected==84
    saved=dict(schema='shared-boundary-tensor-v1',all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        declaration=dict(source_trial=SOURCE_TRIAL,selection='The two previously identified source14 cubic rows; no search or tuning.',
            separator=list(SEPARATOR),private=[list(p) for p in PRIVATE],local_evaluations_per_factor=32),
        inherited_result=source_binding,inherited_audit=prior_binding,
        inherited_producer_source_sha256=source['source_sha256'],inherited_auditor_source_sha256=prior['auditor_sha256'],
        extraction=extraction,contraction=result,
        validation=dict(preexisting_independent_literal_count=expected,exact_agreement=True,
            no_new_full_assignment_enumeration=True,no_factors_supplied=True),
        accounting_scope='Logical coefficient/count payload and exact loop operation counts; JSON/provenance, extraction and Python object overhead remain separate.')
    args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,count=result['shared_count'],tables=[x['table'] for x in result['local_factors']],
        separate_local_counts=result['separate_local_counts'],prediction=result['product_of_marginals_prediction']),sort_keys=True))


if __name__=='__main__':
    main()
