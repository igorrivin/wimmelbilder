#!/usr/bin/env python3
"""Complete a supplied flat Boolean quadratic space by quotient operators.

The input space must already be flat. This does not acquire flatness for
multiplication. Bounded controls compare with an independent repeated-L
implementation and literal Boolean solutions; no factoring run is claimed.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import random


def monomials(v):
    return [0] + [1 << i for i in range(v)] + sorted(
        (1 << i) | (1 << j) for i, j in combinations(range(v), 2))


def reduced_rows(rows, width):
    """Full reduced echelon form, descending columns, separate from auditor."""
    rows = list(rows)
    rank, pivots = 0, []
    for column in range(width-1, -1, -1):
        at = next((j for j in range(rank, len(rows)) if rows[j] >> column & 1), None)
        if at is None:
            continue
        rows[rank], rows[at] = rows[at], rows[rank]
        for j in range(len(rows)):
            if j != rank and rows[j] >> column & 1:
                rows[j] ^= rows[rank]
        pivots.append(column)
        rank += 1
    return list(zip(pivots, rows[:rank]))


def apply(columns, vector):
    value = 0
    while vector:
        bit = vector & -vector
        value ^= columns[bit.bit_length()-1]
        vector ^= bit
    return value


def flat_completion(v, equations, *, section_shift_seed=None):
    """Return the exact least L-stable space if the supplied space is flat.

    V<=8 is a diagnostic implementation cap, not the mathematical bound.
    The optional seed chooses affine representatives only; completed output
    is required to be invariant under these choices.
    """
    if type(v) is not int or not 0 <= v <= 8:
        raise ValueError('diagnostic variable cap: 0..8')
    cols = monomials(v)
    index = {term: i for i, term in enumerate(cols)}
    if len(equations) > len(cols)**2:
        raise ValueError('diagnostic input row cap')
    encoded = []
    for poly in equations:
        row = 0
        for term in poly:
            if term not in index:
                raise ValueError('not a quadratic Boolean monomial')
            row ^= 1 << index[term]
        encoded.append(row)
    basis = reduced_rows(encoded, len(cols))
    pivots = {p for p, _ in basis}
    free = [j for j in range(len(cols)) if j not in pivots]
    affine_rows = [row for pivot, row in basis if pivot <= v]
    defect = len(free) - (v+1-len(affine_rows))
    assert defect >= 0
    if defect:
        return dict(status='not_flat', variables=v, flatness_defect=defect,
                    quadratic_rank=len(basis), affine_rank=len(affine_rows))
    assert all(j <= v for j in free)
    d = len(free)

    def normal(row):
        for pivot, old in basis:
            if row >> pivot & 1:
                row ^= old
        assert row.bit_length() <= v+1
        return sum(((row >> col) & 1) << j for j, col in enumerate(free))

    sections = [1 << col for col in free]
    if section_shift_seed is not None:
        rng = random.Random(section_shift_seed)
        for j in range(d):
            for row in affine_rows:
                if rng.getrandbits(1):
                    sections[j] ^= row
    assert all(normal(row) == 1 << j for j, row in enumerate(sections))

    def product_normal(variable, affine):
        row = 0
        while affine:
            bit = affine & -affine
            col = bit.bit_length()-1
            assert col <= v
            row ^= 1 << index[cols[col] | (1 << variable)]
            affine ^= bit
        return normal(row)

    operators = [[product_normal(i, row) for row in sections] for i in range(v)]
    defects = []
    for i in range(v):
        for j, row in enumerate(affine_rows):
            defects.append((dict(kind='alias', variable=i, affine_row=j), product_normal(i, row)))
        for j in range(d):
            defects.append((dict(kind='idempotence', variable=i, column=j),
                            apply(operators[i], operators[i][j]) ^ operators[i][j]))
    for i, j in combinations(range(v), 2):
        for k in range(d):
            defects.append((dict(kind='commutator', first=i, second=j, column=k),
                            apply(operators[i], operators[j][k]) ^
                            apply(operators[j], operators[i][k])))

    invariant_basis, invariant_rows, certificates = {}, [], []

    def insert(vector, origin):
        original, reduction = vector, 0
        while vector:
            pivot = vector.bit_length()-1
            if pivot not in invariant_basis:
                rid = len(invariant_rows)
                invariant_basis[pivot] = rid
                invariant_rows.append(vector)
                certificates.append(dict(row=vector, original=original, origin=origin,
                                         prior_row_mask=reduction))
                assert len(invariant_rows) <= d
                return
            rid = invariant_basis[pivot]
            vector ^= invariant_rows[rid]
            reduction ^= 1 << rid

    for origin, vector in defects:
        insert(vector, origin)
    cursor = 0
    while cursor < len(invariant_rows):
        for i in range(v):
            insert(apply(operators[i], invariant_rows[cursor]),
                   dict(kind='operator', variable=i, parent=cursor))
        cursor += 1
    added_affines = [apply(sections, row) for row in invariant_rows]
    final = reduced_rows([row for _, row in basis] + added_affines, len(cols))
    polys = [tuple(term for j, term in enumerate(cols) if row >> j & 1) for _, row in final]
    e = normal(1)
    return dict(status='completed', variables=v, initial_rank=len(basis),
                quotient_dimension=d, affine_rank=len(affine_rows), flatness_defect=0,
                free_columns=free, section=sections, operators=operators,
                shifted_unit=apply(sections, e) != 1,
                defect_vectors=len(defects), nonzero_defect_vectors=sum(bool(x) for _, x in defects),
                invariant_rank=len(invariant_rows), invariant_queue_processed=cursor,
                invariant_certificates=certificates, added_affines=added_affines,
                final_rank=len(final), final_quotient_dimension=d-len(invariant_rows),
                polynomials=polys)


def controls():
    import check_quadratic_saturation as independent
    digest, total, shifted, nontrivial, empty = sha256(), 0, 0, 0, 0
    categories, examples = {}, []

    def check(v, equations, label, seed=None):
        nonlocal total, shifted, nontrivial, empty
        actual = flat_completion(v, equations, section_shift_seed=seed)
        assert actual['status'] == 'completed'
        reference = independent.naive_saturation(v, equations)
        cols = independent.columns(v, 2)
        index = {term: j for j, term in enumerate(cols)}
        a = [independent.encoded(poly, index) for poly in actual['polynomials']]
        b = [independent.encoded(poly, index) for poly in reference['polynomials']]
        assert independent.same_span(a, b)
        points = [x for x in range(1 << v)
                  if all(sum((term & x) == term for term in poly) % 2 == 0 for poly in equations)]
        assert all(all(sum((term & x) == term for term in poly) % 2 == 0
                       for poly in actual['polynomials']) for x in points)
        assert actual['final_quotient_dimension'] == len(points)
        assert len(points) <= v+1
        for rid, cert in enumerate(actual['invariant_certificates']):
            assert cert['prior_row_mask'].bit_length() <= rid
            value = cert['original']
            for j in range(rid):
                if cert['prior_row_mask'] >> j & 1:
                    value ^= actual['invariant_certificates'][j]['row']
            assert value == cert['row']
        total += 1
        shifted += actual['shifted_unit']
        nontrivial += actual['invariant_rank'] > 0
        empty += not points
        categories[label] = categories.get(label, 0)+1
        digest.update(json.dumps([v, equations, seed, actual], sort_keys=True).encode())
        if len(examples) < 8 and (actual['shifted_unit'] or actual['invariant_rank']):
            examples.append(dict(input=[list(poly) for poly in equations], label=label,
                                 section_seed=seed, actual=actual, literal_points=points))

    # Every reduced subspace of the affine forms in two variables.
    affine_spaces = {tuple(reduced_rows([j+1 for j in range(7) if mask >> j & 1], 3))
                     for mask in range(128)}
    assert len(affine_spaces) == 16
    for basis in sorted(affine_spaces):
        for table in range(8):
            rows = [row for _, row in basis] + [(1 << 3) ^ table]
            equations = [tuple(term for j, term in enumerate(monomials(2)) if row >> j & 1)
                         for row in rows]
            for seed in (None, 17):
                check(2, equations, 'all_v2_affine_spaces_and_quadratic_tables', seed)
    # Every affine normal-form table for the three pair monomials in V=3.
    for table in product(range(16), repeat=3):
        rows = [(1 << (4+j)) ^ affine for j, affine in enumerate(table)]
        equations = [tuple(term for j, term in enumerate(monomials(3)) if row >> j & 1)
                     for row in rows]
        check(3, equations, 'all_v3_affine_quadratic_tables')
    # Fixed generated controls, with zero through three planted points;
    # seeds here exercise algebraic sections, not a factoring probability law.
    rng = random.Random(20261127)
    for v in (4, 5, 6):
        affine_terms = monomials(v)[:v+1]
        for count in range(4):
            for trial in range(4):
                points = rng.sample(range(1 << v), count)
                equations = []
                for quad in monomials(v)[v+1:]:
                    choices = [a for a in range(1 << (v+1)) if all(
                        sum(bool(a >> j & 1) and (term & x) == term for j, term in enumerate(affine_terms)) % 2
                        == ((quad & x) == quad) for x in points)]
                    a = rng.choice(choices)
                    equations.append(tuple([quad]+[term for j, term in enumerate(affine_terms) if a >> j & 1]))
                choices = [a for a in range(1 << (v+1)) if all(
                    sum(bool(a >> j & 1) and (term & x) == term for j, term in enumerate(affine_terms)) % 2 == 0
                    for x in points)]
                for _ in range(2):
                    a = rng.choice(choices)
                    equations.append(tuple(term for j, term in enumerate(affine_terms) if a >> j & 1))
                check(v, equations, 'fixed_generated_v4_v5_v6', 100*v+10*count+trial)
    for v, equations in ((0, []), (0, [(0,)]), (1, []), (1, [(1,)])):
        check(v, equations, 'zero_and_one_variable')
    # Alias defects are essential even for a nonempty solution set:
    # x=y=0, xy=z, xz=yz=0 has the sole solution (0,0,0).
    # Its chosen operators already commute and are idempotent, while
    # the alias image nu(y*x)=nu(z) still has to be removed.
    alias_equations = [(1,), (2,), (3, 4), (5,), (6,)]
    alias = flat_completion(3, alias_equations)
    assert alias['quotient_dimension'] == 2 and alias['invariant_rank'] == 1
    for op in alias['operators']:
        assert all(apply(op, column) == column for column in op)
    for left, right in combinations(alias['operators'], 2):
        assert all(apply(left, right[j]) == apply(right, left[j]) for j in range(2))
    check(3, alias_equations, 'necessary_alias_defect')
    rejected = flat_completion(3, [(3, 4)])
    assert rejected['status'] == 'not_flat' and rejected['flatness_defect'] > 0
    return dict(all_passed=True, cases=total, categories=categories,
                section_unit_not_literal_one=shifted, cases_requiring_repair=nontrivial,
                empty_solution_cases=empty, comparison_digest=digest.hexdigest(),
                independent_library_sha256=sha256(Path(independent.__file__).read_bytes()).hexdigest(),
                nonflat_rejection=rejected, alias_necessity_witness=alias, examples=examples,
                scope='Exact bounded comparisons with repeated L and literal points; no arithmetic flatness acquisition theorem.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(schema='flat-quotient-completion-v1',
                  source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(), controls=controls())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({key: value for key, value in result['controls'].items()
                      if key not in ('examples', 'alias_necessity_witness')}, sort_keys=True))


if __name__ == '__main__':
    main()
