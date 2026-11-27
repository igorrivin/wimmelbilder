#!/usr/bin/env python3
"""Bounded quadratic witnesses for case-split affine-hull deductions.

No integer factorization input or hidden solution is supplied to closure.
This is a diagnostic certificate suite, not a general split-search solver.
The frozen degree-two/three closure is called only on the declared small
synthetic systems. Literal enumeration checks their complete solution sets.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

import boolean_linear_closure as baseline


def xor_polys(*polynomials):
    result = set()
    for polynomial in polynomials:
        result.symmetric_difference_update(polynomial)
    return tuple(sorted(result))


def multiply(a, b):
    result = set()
    for x in a:
        for y in b:
            monomial = x | y
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return tuple(sorted(result))


def row_basis(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length()-1
            if pivot in basis:
                row ^= basis[pivot]
            else:
                basis[pivot] = row
                break
    return basis


def nullspace(rows, width):
    basis = row_basis(rows)
    result = []
    for free in range(width):
        if free in basis:
            continue
        vector = 1 << free
        for pivot, row in sorted(basis.items()):
            if (row & vector).bit_count() & 1:
                vector ^= 1 << pivot
        assert all((row & vector).bit_count() % 2 == 0 for row in rows)
        result.append(vector)
    return result


def intersect_row_spaces(a, b, width):
    return nullspace(nullspace(a, width)+nullspace(b, width), width)


def same_span(a, b):
    basis = row_basis(a)
    return len(basis) == len(row_basis(b)) == len(row_basis(a+b))


def affine_equations(points, width):
    # A relation has constant bit 0, variable i in bit i+1.
    return nullspace([1 | (point << 1) for point in points], width+1)


def affine_hull_dimension(points, width):
    return None if not points else width-len(affine_equations(points, width))


def shared_pin_spaces(variables, equations, selector, degree=2,
                      max_columns=2000, max_rows=20000):
    """One common inherited-budget basis; two rollback pin extensions.

    This intentionally does not upgrade multiplier budgets when a restricted
    generator drops degree. It is weaker than general iterative restriction.
    """
    if type(variables) is not int or not 1 <= variables <= 13 or degree not in (2, 3):
        raise ValueError('bounded inherited-matrix parameter cap')
    if any(term.bit_count() > 1 or term.bit_length() > variables for term in selector):
        raise ValueError('selector must be affine')

    def masks(bound):
        return [sum(1 << i for i in subset) for d in range(min(bound, variables)+1)
                for subset in combinations(range(variables), d)]

    columns = masks(degree)
    if len(columns) > max_columns:
        raise ValueError('inherited-matrix column cap')
    row_bound = sum(len(masks(degree-max((m.bit_count() for m in g), default=0))) for g in equations)
    pin_multipliers = masks(degree-1)
    row_bound += 2*len(pin_multipliers)
    if row_bound > max_rows:
        raise ValueError('inherited-matrix row cap')
    index = {monomial: i for i, monomial in enumerate(columns)}
    basis = {}
    work = dict(row_insertions=0, pivot_tests=0, bitset_xors=0, xor_operand_bits=0,
                polynomial_term_visits=0, peak_basis_rows=0, rolled_back_pivots=0)

    def insert(poly):
        row = 0
        for monomial in poly:
            row ^= 1 << index[monomial]
            work['polynomial_term_visits'] += 1
        work['row_insertions'] += 1
        while row:
            work['pivot_tests'] += 1
            pivot = row.bit_length()-1
            if pivot in basis:
                work['bitset_xors'] += 1
                work['xor_operand_bits'] += max(row.bit_length(), basis[pivot].bit_length())
                row ^= basis[pivot]
            else:
                basis[pivot] = row
                work['peak_basis_rows'] = max(work['peak_basis_rows'], len(basis))
                return pivot
        return None

    for g in equations:
        dg = max((m.bit_count() for m in g), default=0)
        for multiplier in masks(degree-dg):
            insert(multiply((multiplier,), g))
    initial = dict(basis)
    branches = []
    for value in (0, 1):
        added = []
        pin = selector if value == 0 else xor_polys(selector, (0,))
        for multiplier in pin_multipliers:
            pivot = insert(multiply((multiplier,), pin))
            if pivot is not None:
                added.append(pivot)
        affine = [row for pivot, row in sorted(basis.items()) if pivot <= variables]
        branches.append(dict(value=value, affine_rows=affine, new_pivots=list(added)))
        for pivot in reversed(added):
            del basis[pivot]
            work['rolled_back_pivots'] += 1
        assert basis == initial
    merged = intersect_row_spaces(branches[0]['affine_rows'], branches[1]['affine_rows'], variables+1)
    assert work['row_insertions'] == row_bound
    return dict(degree=degree, columns=len(columns), generated_rows=row_bound,
                pin_rows_per_branch=len(pin_multipliers), initial_rank=len(initial),
                branches=branches, merged_affine_rows=merged, work=work,
                logical_matrix_bit_bound=len(columns)**2+len(columns)*variables)


def literal_points(variables, equations, max_assignments=16384):
    if type(variables) is not int or not 0 <= variables <= 13:
        raise ValueError('bounded diagnostic variable cap')
    if (1 << variables) > max_assignments:
        raise ValueError('bounded literal assignment cap')
    return [point for point in range(1 << variables)
            if all(baseline.evaluate(equation, point) == 0 for equation in equations)]


def cover_points(result):
    if result.get('reason') == 'derived_contradiction':
        return []
    expressions = result['expressions']
    variables = baseline.active_variables(expressions)
    if len(variables) > 13:
        raise ValueError('affine cover enumeration cap')
    out = []
    for values in product((0, 1), repeat=len(variables)):
        parameters = 1 | sum(value << (variable+1) for variable, value in zip(variables, values))
        out.append(sum(((expression & parameters).bit_count() & 1) << i
                       for i, expression in enumerate(expressions)))
    return sorted(out)


def family(k):
    if type(k) is not int or not 1 <= k <= 4:
        raise ValueError('declared family has 1 <= k <= 4')
    names = ['b']
    equations, certificates, expected_relations = [], [], []
    observed = [0]
    for j in range(k):
        z, x, y = len(names), len(names)+1, len(names)+2
        names += [f'z{j}', f'x{j}', f'y{j}']
        g1 = (1 << x, (1 << z) | 1)
        g2 = (1, 1 << y, (1 << x) | 1)
        g1, g2 = tuple(sorted(g1)), tuple(sorted(g2))
        equations.extend((g1, g2))
        target = tuple(sorted((1, 1 << x, 1 << y)))
        lifted = xor_polys(multiply((0, 1), g1), g2)
        assert lifted == target
        certificates.append(dict(generator_indices=[2*j, 2*j+1], multipliers=[[0, 1], [0]],
                                 target=list(target), identity=list(lifted),
                                 maximum_pre_reduction_product_degree=3))
        expected_relations.append((1 << 1) | (1 << (x+1)) | (1 << (y+1)))
        observed += [x, y]
    return names, equations, certificates, expected_relations, observed


def run_family(k):
    names, equations, certificates, target_rows, observed = family(k)
    variables = len(names)
    base = baseline.linear_closure(variables, equations, degree=2)
    assert base['status'] == 'inconclusive' and base['reason'] == 'degree_stalled'
    assert base['residual_dimension'] == variables
    assert all(record['affine_rank'] == 0 for record in base['rounds'])
    points = literal_points(variables, equations)
    assert len(points) == 1 << (k+1)
    branches = []
    for value in (0, 1):
        pin = (1,) if value == 0 else (0, 1)
        result = baseline.linear_closure(variables, equations+[pin], degree=2)
        assert result['status'] in ('complete', 'inconclusive')
        actual = [point for point in points if point & 1 == value]
        cover = cover_points(result)
        assert cover == actual and len(actual) == 1 << k
        branches.append(dict(value=value, pin=list(pin), closure=result,
                             points=actual, affine_relations=affine_equations(cover, variables)))
    merged = intersect_row_spaces(branches[0]['affine_relations'],
                                  branches[1]['affine_relations'], variables+1)
    literal_rows = affine_equations(points, variables)
    assert same_span(merged, target_rows) and same_span(merged, literal_rows)
    inherited = shared_pin_spaces(variables, equations, (1,))
    assert same_span(inherited['merged_affine_rows'], target_rows)
    assert affine_hull_dimension(points, variables) == 1+2*k
    projection = sorted({sum(((point >> variable) & 1) << i for i, variable in enumerate(observed))
                         for point in points})
    assert len(projection) == (1 << k)+1
    assert affine_hull_dimension(projection, len(observed)) == k+1
    assert all({(point >> i) & 1 for point in projection} == {0, 1} for i in range(len(observed)))
    degree3 = baseline.linear_closure(variables, equations, degree=3)
    assert degree3['status'] == 'inconclusive' and degree3['residual_dimension'] == 1+2*k
    assert same_span(affine_equations(cover_points(degree3), variables), target_rows)
    work_comparison = {
        'degree2_unsplit': base['work'],
        'degree2_two_branches_total': {
            key: sum(branch['closure']['work'][key] for branch in branches)
            for key in base['work'] if not key.startswith('maximum_')},
        'degree2_branches_peak_columns': max(branch['closure']['work']['maximum_columns'] for branch in branches),
        'degree3_unsplit': degree3['work'],
        'scope': 'declared systems only; no global dominance claim'}
    return dict(k=k, names=names, equations=[list(g) for g in equations], baseline=base,
                branches=branches, merged_affine_relations=merged,
                expected_relations=target_rows, exact_solution_points=points,
                shared_inherited_matrix=inherited,
                certificates=certificates, original_affine_hull_dimension=1+2*k,
                observed_variables=observed, projected_points=projection,
                projected_hull_dimension=k+1, degree3=degree3, work_comparison=work_comparison)


def affine_split_control():
    # Names a,c,z,x,y, with the selector l=a+c.
    a, c, z, x, y = (1 << i for i in range(5))
    selector = (a, c)
    g1 = xor_polys((x,), multiply(selector, (z,)))
    g2 = xor_polys((y,), multiply(selector, (0, x)))
    equations = [g1, g2]
    base = baseline.linear_closure(5, equations, degree=2)
    assert base['residual_dimension'] == 5 and base['reason'] == 'degree_stalled'
    points = literal_points(5, equations)
    individual = []
    for variable in (0, 1):
        branches = []
        for value in (0, 1):
            pin = (1 << variable,) if value == 0 else (0, 1 << variable)
            closure = baseline.linear_closure(5, equations+[pin], degree=2)
            assert closure['reason'] == 'degree_stalled' and closure['residual_dimension'] == 4
            branches.append(closure)
        merged = intersect_row_spaces(
            affine_equations(cover_points(branches[0]), 5),
            affine_equations(cover_points(branches[1]), 5), 6)
        assert not merged
        individual.append(dict(variable=variable, branches=branches, merged_relations=merged))
    branches = []
    for value in (0, 1):
        pin = selector if value == 0 else xor_polys(selector, (0,))
        closure = baseline.linear_closure(5, equations+[pin], degree=2)
        actual = [point for point in points if baseline.evaluate(selector, point) == value]
        assert cover_points(closure) == actual
        branches.append(dict(value=value, pin=list(pin), closure=closure, points=actual))
    merged = intersect_row_spaces(affine_equations(branches[0]['points'], 5),
                                  affine_equations(branches[1]['points'], 5), 6)
    target = xor_polys(selector, (x, y))
    target_row = (a | c | x | y) << 1
    assert same_span(merged, [target_row])
    certificate = xor_polys(multiply(xor_polys((0,), selector), g1), g2)
    assert certificate == target
    inherited = shared_pin_spaces(5, equations, selector)
    assert same_span(inherited['merged_affine_rows'], [target_row])
    return dict(names=['a', 'c', 'z', 'x', 'y'], equations=[list(g) for g in equations],
                selector=list(selector), baseline=base, individual_observed_bit_splits=individual,
                affine_branches=branches, merged_relations=merged,
                expected_relation=target_row, certificate=list(certificate), exact_points=points,
                shared_inherited_matrix=inherited,
                scope='splitting a or c alone fails here; no claim about all other coordinate splits')


def verify_hyperplane_counts():
    records = []
    # The image basis is deliberately embedded in a larger ambient space.
    for r in (2, 3, 4):
        ambient = r+2
        basis = [(1 << j) | (1 << r) for j in range(r)]
        difference = basis[0]
        counts = {}
        for w in range(1 << ambient):
            label = sum(((w & direction).bit_count() & 1) << i for i, direction in enumerate(basis))
            counts[label] = counts.get(label, 0)+1
        assert set(counts) == set(range(1 << r)) and set(counts.values()) == {1 << (ambient-r)}
        admitted = [w for w in range(1 << ambient)
                    if any((w & direction).bit_count() & 1 for direction in basis)]
        good = [w for w in admitted if (w & difference).bit_count() % 2 == 0]
        assert len(good)*(2**r-1) == len(admitted)*(2**(r-1)-1)
        records.append(dict(ambient_dimension=ambient, cover_dimension=r, basis=basis,
                            nonzero_difference=difference, restriction_histogram=counts,
                            accepted=len(admitted), annihilating=len(good),
                            fraction=[2**(r-1)-1, 2**r-1],
                            raw_acceptance_fraction=[2**r-1, 2**r]))
    return records


def checks():
    source = Path(__file__)
    dependency = source.parent/'boolean_linear_closure.py'
    families = [run_family(k) for k in (1, 2, 3, 4)]
    affine = affine_split_control()
    hyperplanes = verify_hyperplane_counts()
    cap_records = []
    for action, reason in [(lambda: family(5), 'family'), (lambda: literal_points(14, []), 'variables'),
                           (lambda: literal_points(5, [], max_assignments=16), 'assignments')]:
        try:
            action()
        except ValueError as exc:
            cap_records.append(dict(control=reason, message=str(exc)))
        else:
            raise AssertionError('declared diagnostic cap was not enforced')
    return dict(schema='case-split-examples-v1', source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={'boolean_linear_closure.py': sha256(dependency.read_bytes()).hexdigest()},
                families=families, affine_functional_control=affine,
                hyperplane_controls=hyperplanes, cap_records=cap_records,
                summary=dict(family_models=4, affine_functional_models=1,
                             literal_assignments=sum(1 << len(f['names']) for f in families)+(1 << 5),
                             full_solution_points=sum(len(f['exact_solution_points']) for f in families)+len(affine['exact_points']),
                             degree3_certificates=sum(len(f['certificates']) for f in families)+1,
                             hyperplane_models=len(hyperplanes), cap_controls=len(cap_records),
                             no_factorization_inputs=True))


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
