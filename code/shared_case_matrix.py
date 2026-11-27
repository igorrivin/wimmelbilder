#!/usr/bin/env python3
"""Capped inherited-degree case matrices with one retained base echelon basis.

Branches add (ell+c)*m for deg(m)<=D-1. They do not gain larger original
generator multiplier budgets after restriction. Only new pivots are rolled
back. Outputs are sound affine consequences, not counts or solved instances.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path

import boolean_linear_closure as baseline
import case_split_examples as examples


CAPS = dict(max_variables=48, max_degree=2, max_equations=1536,
            max_selectors=16, max_columns=2000, max_rows=5000,
            max_matrix_bits=5000000, max_term_operations=1000000,
            max_bitset_xors=1000000, max_xor_bit_work=1000000000,
            max_affine_merge_bit_work=10000000)


class Limit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(generated_rows=0, term_operations=0, pivot_tests=0,
                         bitset_xors=0, xor_bit_work=0, peak_basis_rows=0)

    def terms(self, count):
        if self.work['term_operations']+count > self.caps['max_term_operations']:
            raise Limit('term_operations')
        self.work['term_operations'] += count

    def xor(self, a, b):
        bits = max(a.bit_length(), b.bit_length())
        if self.work['bitset_xors'] >= self.caps['max_bitset_xors']:
            raise Limit('bitset_xors')
        if self.work['xor_bit_work']+bits > self.caps['max_xor_bit_work']:
            raise Limit('xor_bit_work')
        self.work['bitset_xors'] += 1
        self.work['xor_bit_work'] += bits
        return a ^ b


def masks(variables, degree):
    for d in range(min(variables, degree)+1):
        for subset in combinations(range(variables), d):
            yield sum(1 << i for i in subset)


def normalized(poly, variables, max_degree):
    if not isinstance(poly, (tuple, list)):
        raise ValueError('polynomial must be an explicit monomial list')
    for term in poly:
        if type(term) is not int or term < 0 or term.bit_length() > variables or term.bit_count() > max_degree:
            raise ValueError('monomial outside declared degree/variables')
    return baseline.parity_poly(*poly)


def pool(variables, equations, selectors, degree=2, *, caps=None):
    limits = dict(CAPS)
    if caps:
        if any(key not in limits for key in caps):
            raise ValueError('unknown cap')
        limits.update(caps)
    for name, value in limits.items():
        if type(value) is not int or value < 0:
            raise ValueError(f'{name} must be a nonnegative integer')
    if type(variables) is not int or variables < 0 or type(degree) is not int or degree < 1:
        raise ValueError('invalid variables/degree')
    meter = Meter(limits)
    common = dict(variables=variables, degree=degree, caps=limits)
    plan = None

    def resource(reason):
        return dict(common, status='resource_limit', reason=reason, plan=plan, work=meter.work)

    if variables > limits['max_variables'] or degree > limits['max_degree']:
        return resource('dimension')
    if not isinstance(equations, (list, tuple)) or not isinstance(selectors, (list, tuple)):
        raise ValueError('equations/selectors must be explicit lists')
    if len(equations) > limits['max_equations'] or len(selectors) > limits['max_selectors']:
        return resource('input_count')
    raw_terms = sum(len(g) for g in equations)+sum(len(ell) for ell in selectors)
    if raw_terms > limits['max_term_operations']:
        return resource('input_terms')
    generators = sorted({normalized(g, variables, 2) for g in equations}-{()})
    forms = [normalized(ell, variables, 1) for ell in selectors]
    if any(not any(term != 0 for term in ell) for ell in forms):
        raise ValueError('selectors must be nonconstant affine functionals')
    C = sum(comb(variables, j) for j in range(min(variables, degree)+1))
    P = sum(comb(variables, j) for j in range(min(variables, degree-1)+1))
    R = sum(sum(comb(variables, j) for j in range(min(variables, degree-max(t.bit_count() for t in g))+1))
            for g in generators if max(t.bit_count() for t in g) <= degree)
    rows = R+2*len(forms)*P
    # One evolving basis, rollback IDs, columns/index metadata, and stored affine rows.
    matrix_bits = ((C+4)*C+2*C*(variables+1)+4*(len(forms)+1)*(variables+1)**2
                   +2*len(forms)*C*max(1, C.bit_length()))
    merge_bound = 8*(len(forms)+1)*(variables+1)**3
    plan = dict(columns=C, base_rows=R, pin_rows_per_branch=P, selectors=len(forms),
                total_generated_rows=rows, logical_matrix_bit_bound=matrix_bits,
                fresh_matrix_generated_rows=2*len(forms)*(R+P),
                affine_merge_bit_bound=merge_bound)
    if C > limits['max_columns']:
        return resource('columns')
    if rows > limits['max_rows']:
        return resource('rows')
    if matrix_bits > limits['max_matrix_bits']:
        return resource('matrix_bits')
    if merge_bound > limits['max_affine_merge_bit_work']:
        return resource('affine_merge_bit_work')
    columns = list(masks(variables, degree))
    index = {term: at for at, term in enumerate(columns)}
    basis, base_record, split_records = {}, None, []

    def insert(g, multiplier):
        meter.terms(len(g))
        row = 0
        for term in g:
            row = meter.xor(row, 1 << index[term | multiplier])
        meter.work['generated_rows'] += 1
        while row:
            meter.work['pivot_tests'] += 1
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                meter.work['peak_basis_rows'] = max(meter.work['peak_basis_rows'], len(basis))
                return pivot
            row = meter.xor(row, basis[pivot])
        return None

    def extract():
        affine = []
        for pivot, row in sorted(basis.items()):
            if columns[pivot].bit_count() > 1:
                continue
            terms = []
            while row:
                bit = row & -row
                terms.append(columns[bit.bit_length()-1])
                row = meter.xor(row, bit)
            affine.append(baseline.affine_row(terms))
        return affine

    try:
        for g in generators:
            dg = max(term.bit_count() for term in g)
            if dg <= degree:
                for multiplier in masks(variables, degree-dg):
                    insert(g, multiplier)
        base_record = dict(rank=len(basis), digest=baseline.basis_digest(basis), work=dict(meter.work))
        for selector_index, ell in enumerate(forms):
            branches = []
            for value in (0, 1):
                before = dict(meter.work)
                added = []
                pin = ell if value == 0 else baseline.parity_poly(*ell, 0)
                for multiplier in masks(variables, degree-1):
                    pivot = insert(pin, multiplier)
                    if pivot is not None:
                        added.append(pivot)
                affine = extract()
                branch = dict(value=value, pin=list(pin), affine_rows=affine,
                              rank=len(basis), basis_digest=baseline.basis_digest(basis),
                              added_pivots=list(added),
                              work={key: meter.work[key]-before[key] for key in meter.work
                                    if key != 'peak_basis_rows'})
                branches.append(branch)
                for pivot in reversed(added):
                    del basis[pivot]
                assert len(basis) == base_record['rank']
                assert baseline.basis_digest(basis) == base_record['digest']
            merged = examples.intersect_row_spaces(branches[0]['affine_rows'], branches[1]['affine_rows'], variables+1)
            split_records.append(dict(index=selector_index, selector=list(ell), branches=branches,
                                      merged_affine_rows=merged))
        pooled = list(examples.row_basis([row for record in split_records for row in record['merged_affine_rows']]).values())
        if not forms:
            pooled = extract()
        return dict(common, status='complete', plan=plan, work=meter.work,
                    normalized_generators=[list(g) for g in generators],
                    base=base_record, splits=split_records, pooled_affine_rows=pooled,
                    affine_merge_count=len(forms)+1,
                    affine_merge_bit_bound=merge_bound,
                    interpretation='sound affine consequences only; not a count')
    except Limit as exc:
        return resource(exc.reason)


def fresh_comparison(result):
    """Frozen independent generator-plus-pin matrices, with fresh bases."""
    assert result['status'] == 'complete'
    variables, degree = result['variables'], result['degree']
    generated_rows = bitset_xors = xor_bits = 0
    records = []
    for split in result['splits']:
        for branch in split['branches']:
            caps = dict(baseline.DEFAULT_CAPS)
            caps.update(max_columns=2000, max_generated_rows=5000,
                        max_matrix_bits=5000000, max_term_operations=1000000,
                        max_bitset_xors=1000000, max_xor_bit_work=1000000000)
            meter = baseline.Meter(caps)
            affine, plan = baseline.macaulay_affine(
                result['normalized_generators']+[branch['pin']], list(range(variables)), degree, meter)
            assert examples.same_span(affine, branch['affine_rows'])
            assert plan['basis_digest'] == branch['basis_digest']
            assert meter.work['generated_rows'] == result['plan']['base_rows']+result['plan']['pin_rows_per_branch']
            generated_rows += meter.work['generated_rows']
            bitset_xors += meter.work['bitset_xors']
            xor_bits += meter.work['xor_bit_work']
            records.append(dict(split=split['index'], value=branch['value'], plan=plan, work=meter.work))
    s = len(result['splits'])
    assert generated_rows-result['work']['generated_rows'] == (2*s-1)*result['plan']['base_rows']
    assert bitset_xors-result['work']['bitset_xors'] == (2*s-1)*result['base']['work']['bitset_xors']
    assert xor_bits-result['work']['xor_bit_work'] == (2*s-1)*result['base']['work']['xor_bit_work']
    return dict(records=records, generated_rows=generated_rows, bitset_xors=bitset_xors,
                xor_bit_work=xor_bits, source_repetitions_avoided=2*s-1)


def public_preprocessing_control():
    """One predeclared public N/length-class run; its cost is retained."""
    prefix_caps = dict(max_variables=256, max_columns=2000, max_generated_rows=5000,
                       max_matrix_bits=5000000, max_term_operations=1000000,
                       max_bitset_xors=1000000, max_xor_bit_work=1000000000)
    run = baseline.solve_length_class(2491, 6, 6, degree=2, caps=prefix_caps)
    assert run['status'] == 'inconclusive' and run['reason'] == 'degree_stalled'
    circuit, closure = run['circuit'], run['closure']
    free = baseline.active_variables(closure['expressions'])
    assert len(free) == 38
    relabel = {old: new for new, old in enumerate(free)}
    meter = baseline.Meter(dict(baseline.DEFAULT_CAPS, **prefix_caps))
    equations = sorted({baseline.substitute_equation(g, closure['expressions'], meter)
                        for g in circuit['equations']}-{()})

    def convert(poly):
        out = []
        for monomial in poly:
            value = 0
            for old in free:
                if monomial >> old & 1:
                    value |= 1 << relabel[old]
            assert all(old in relabel for old in range(monomial.bit_length()) if monomial >> old & 1)
            out.append(value)
        return tuple(out)

    equations = [convert(g) for g in equations]
    selectors, selected_bits = [], []
    for bit, variable in enumerate(circuit['x_variables']):
        expression = closure['expressions'][variable]
        if expression >> 1:
            selectors.append(convert(baseline.affine_to_polynomial(expression)))
            selected_bits.append(bit)
            if len(selectors) == 3:
                break
    assert selected_bits == [1, 2, 3]
    result = pool(len(free), equations, selectors)
    assert result['status'] == 'complete'
    fresh = fresh_comparison(result)
    # Exactly one predeclared refresh, with the same degree/caps and no new selectors.
    added_affine = [baseline.affine_to_polynomial(row) for row in result['pooled_affine_rows']]
    refresh = baseline.linear_closure(len(free), equations+added_affine, degree=2, caps=prefix_caps)
    old_chart = [baseline.affine_row(convert(baseline.affine_to_polynomial(closure['expressions'][variable])))
                 for variable in circuit['x_variables']]
    new_chart = refresh.get('expressions', [1 << (i+1) for i in range(len(free))])
    composed = []
    for expression in old_chart:
        value = expression & 1
        for i in range(len(free)):
            if expression >> (i+1) & 1:
                value ^= new_chart[i]
        composed.append(value)

    def projection(chart):
        ambient = len(chart)
        used = baseline.active_variables(chart)
        directions = [sum(((expression >> (i+1)) & 1) << j for j, expression in enumerate(chart))
                      for i in used]
        return dict(ambient_bits=ambient, origin=sum((expression & 1) << j for j, expression in enumerate(chart)),
                    directions=list(examples.row_basis(directions).values()),
                    rank=len(examples.row_basis(directions)), expressions=chart)

    return dict(public_parameters=dict(N=2491, alpha=6, beta=6, degree=2),
                prefix_run=run, prefix_substitution_work=meter.work,
                free_original_variables=free, selected_first_factor_bits=selected_bits,
                matrix_input_equations=[list(g) for g in equations],
                matrix_selectors=[list(ell) for ell in selectors],
                shared=result, fresh=fresh, no_factor_supplied=True,
                one_refresh=dict(added_affine_equations=[list(g) for g in added_affine],
                                 result=refresh, baseline_projection=projection(old_chart),
                                 refreshed_projection=projection(composed),
                                 full_residual_before=len(free),
                                 full_residual_after=len(baseline.active_variables(new_chart)),
                                 selector_refreshes=0, iteration_count=1))


def checks():
    synthetic = []
    for k in (1, 2, 4):
        names, equations, _, targets, _ = examples.family(k)
        result = pool(len(names), equations, [(1,)])
        assert result['status'] == 'complete'
        assert examples.same_span(result['pooled_affine_rows'], targets)
        synthetic.append(dict(k=k, shared=result, fresh=fresh_comparison(result), expected_relations=targets))
    actual = public_preprocessing_control()
    caps = []
    names, equations, _, _, _ = examples.family(1)
    for overrides, reason in [({'max_variables': 0}, 'dimension'), ({'max_selectors': 0}, 'input_count'),
                              ({'max_columns': 0}, 'columns'), ({'max_rows': 0}, 'rows'),
                              ({'max_matrix_bits': 0}, 'matrix_bits'), ({'max_term_operations': 0}, 'input_terms'),
                              ({'max_bitset_xors': 0}, 'bitset_xors'), ({'max_xor_bit_work': 0}, 'xor_bit_work'),
                              ({'max_affine_merge_bit_work': 0}, 'affine_merge_bit_work')]:
        result = pool(len(names), equations, [(1,)], caps=overrides)
        assert result['status'] == 'resource_limit' and result['reason'] == reason
        assert 'pooled_affine_rows' not in result
        caps.append(dict(overrides=overrides, result=result))
    source = Path(__file__)
    return dict(schema='shared-case-matrix-v1', source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('boolean_linear_closure.py', 'case_split_examples.py')},
                synthetic=synthetic, actual_arithmetic_control=actual, resource_records=caps,
                summary=dict(synthetic_models=len(synthetic), actual_models=1, resource_caps=len(caps),
                             actual_free_variables=38, actual_columns=actual['shared']['plan']['columns'],
                             actual_pooled_affine_rank=len(examples.row_basis(actual['shared']['pooled_affine_rows'])),
                             actual_shared_rows=actual['shared']['work']['generated_rows'],
                             actual_fresh_rows=actual['fresh']['generated_rows'],
                             actual_refresh_status=actual['one_refresh']['result']['status'],
                             actual_refresh_full_dimension=actual['one_refresh']['full_residual_after'],
                             projected_rank_before=actual['one_refresh']['baseline_projection']['rank'],
                             projected_rank_after=actual['one_refresh']['refreshed_projection']['rank'],
                             prefix_acquisition_charged=True, no_count_claim=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
