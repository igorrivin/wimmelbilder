#!/usr/bin/env python3
"""Bounded exact checks of the two shared restricted-pivot updates.

This is a linear-algebra primitive, not an eligible-cubic arithmetic engine.
Matrices use binary row integers. Transform rows retain all zero rows,
whose coefficients form the exact kernel of the supplied source rows.
"""
import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random

import check_quadratic_saturation as independent


def combination(rows, coefficients):
    answer = 0
    for j,row in enumerate(rows):
        if coefficients >> j & 1:
            answer ^= row
    return answer


class Systematic:
    def __init__(self, rows):
        self.values = list(rows)
        self.transform = [1 << j for j in range(len(rows))]
        self.pivots = {}
        self.operations = 0
        for j in range(len(rows)):
            self.repair(j)
        self.operations = 0

    def copy(self):
        other = object.__new__(Systematic)
        other.values = list(self.values)
        other.transform = list(self.transform)
        other.pivots = dict(self.pivots)
        other.operations = 0
        return other

    def row_xor(self, target, source):
        self.values[target] ^= self.values[source]
        self.transform[target] ^= self.transform[source]
        self.operations += 1

    def repair(self, target):
        assert target not in self.pivots
        for row,pivot in list(self.pivots.items()):
            if self.values[target] >> pivot & 1:
                self.row_xor(target,row)
        if not self.values[target]:
            return target
        pivot = self.values[target].bit_length()-1
        self.pivots[target] = pivot
        for row in range(len(self.values)):
            if row != target and self.values[row] >> pivot & 1:
                self.row_xor(row,target)
        return None

    def forbidden(self, pivot, new_projection):
        """H -> H + H[:,pivot] * new_projection; new_projection[pivot]=1."""
        assert new_projection >> pivot & 1
        chosen = next((j for j,row in enumerate(self.values) if row >> pivot & 1),None)
        if chosen is None:
            return None
        # Exchange its old pivot for the supplied column, then remove it
        # when the rank-one correction cancels that column in this row.
        del self.pivots[chosen]
        for j,row in enumerate(self.values):
            if j != chosen and row >> pivot & 1:
                self.row_xor(j,chosen)
        self.values[chosen] ^= new_projection
        self.operations += 1
        return self.repair(chosen)

    def allowed(self, old_column, new_projection):
        """H -> [H + old_column * new_projection; new_projection]."""
        old_size = len(self.values)
        for j,t in enumerate(self.transform):
            self.transform[j] = t | (((t & old_column).bit_count() & 1) << old_size)
        self.values.append(new_projection)
        self.transform.append(1 << old_size)
        return self.repair(old_size)


def fresh_kernel(rows):
    basis, kernel = {},[]
    for j,row in enumerate(rows):
        witness = 1 << j
        while row:
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row,witness
                break
            prior,mask = basis[pivot]
            row ^= prior
            witness ^= mask
        if not row:
            kernel.append(witness)
    return kernel


def audit(table, source):
    size = len(source)
    assert len(table.values)==len(table.transform)==size
    assert len(independent.row_basis(table.transform))==size
    assert table.values==[combination(source,t) for t in table.transform]
    assert len(table.pivots)==len(independent.row_basis(source))
    assert set(table.pivots)=={j for j,row in enumerate(table.values) if row}
    for j,pivot in table.pivots.items():
        assert all((row >> pivot & 1)==int(j==k) for k,row in enumerate(table.values))
    kernel = [t for row,t in zip(table.values,table.transform) if row==0]
    assert independent.same_span(kernel,fresh_kernel(source))
    return kernel


def run():
    counts = dict(initial_matrices=0,allowed_updates=0,forbidden_updates=0,
                  new_kernel_directions=0,unchanged_kernel_dimensions=0,
                  checked_systematic_row_operations=0)
    maxima = dict(allowed_row_operations=0,forbidden_row_operations=0)
    digest = sha256()

    def check(source,width,allowed,forbidden):
        table = Systematic(source)
        audit(table,source)
        counts['initial_matrices'] += 1
        zeros = [j for j,row in enumerate(table.values) if row==0]
        size = len(source)
        for old_column,new_projection in allowed:
            current = table.copy()
            added = current.allowed(old_column,new_projection)
            expected = [row ^ (new_projection if old_column >> j & 1 else 0)
                        for j,row in enumerate(source)]+[new_projection]
            new_kernel = audit(current,expected)
            for j in zeros:
                t = table.transform[j]
                assert current.transform[j]==t | (((t & old_column).bit_count() & 1) << size)
                assert current.values[j]==0
            assert len(new_kernel)-len(zeros)==int(added is not None)
            assert added is None or added==size
            assert current.operations <= 2*size
            counts['allowed_updates'] += 1
            counts['new_kernel_directions'] += added is not None
            counts['unchanged_kernel_dimensions'] += added is None
            counts['checked_systematic_row_operations'] += current.operations
            maxima['allowed_row_operations'] = max(maxima['allowed_row_operations'],current.operations)
            digest.update(json.dumps(['allowed',source,old_column,new_projection,current.values,current.transform],separators=(',',':')).encode())
        for pivot,new_projection in forbidden:
            assert 0<=pivot<width and new_projection >> pivot & 1
            current = table.copy()
            added = current.forbidden(pivot,new_projection)
            expected = [row ^ (new_projection if row >> pivot & 1 else 0) for row in source]
            new_kernel = audit(current,expected)
            for j in zeros:
                assert current.values[j]==0 and current.transform[j]==table.transform[j]
            assert len(new_kernel)-len(zeros)==int(added is not None)
            assert added is None or added not in zeros
            assert current.operations <= max(0,3*size-1)
            counts['forbidden_updates'] += 1
            counts['new_kernel_directions'] += added is not None
            counts['unchanged_kernel_dimensions'] += added is None
            counts['checked_systematic_row_operations'] += current.operations
            maxima['forbidden_row_operations'] = max(maxima['forbidden_row_operations'],current.operations)
            digest.update(json.dumps(['forbidden',source,pivot,new_projection,current.values,current.transform],separators=(',',':')).encode())

    # Exhaust every source matrix and both admissible updates in these sizes.
    for size in range(4):
        for width in range(4):
            allowed = list(product(range(1 << size),range(1 << width)))
            forbidden = [(p,w) for p in range(width) for w in range(1 << width) if w >> p & 1]
            for source in product(range(1 << width),repeat=size):
                check(list(source),width,allowed,forbidden)
    exhaustive = dict(counts)
    # Additional fixed larger matrices; the seed chooses algebraic controls,
    # never arithmetic inputs or a claimed progress distribution.
    rng = random.Random(20261127)
    for _ in range(128):
        size,width = rng.randrange(4,13),rng.randrange(4,33)
        source = [rng.getrandbits(width) for _ in range(size)]
        allowed = [(rng.getrandbits(size),rng.getrandbits(width)) for _ in range(8)]
        forbidden = []
        for _ in range(8):
            p = rng.randrange(width)
            forbidden.append((p,rng.getrandbits(width) | (1 << p)))
        check(source,width,allowed,forbidden)
    return dict(schema='restricted-pivot-update-checks-v1',all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        independent_elimination_sha256=sha256(Path(independent.__file__).read_bytes()).hexdigest(),
        exhaustive_dimensions=dict(max_rows=3,max_columns=3),
        larger_controls=dict(matrices=128,max_rows=12,max_columns=32,seed=20261127),
        exhaustive_counts=exhaustive,counts=counts,maxima=maxima,
        comparison_digest=digest.hexdigest(),
        checked_claims=['Exact transported matrix and invertible coefficient transformation',
            'Identity pivot columns; canonical numerical ordering is not required',
            'Exact kernel agrees with fresh independent elimination',
            'Old zero-row vectors transport unchanged as physical source combinations',
            'At most one new independent kernel generator in either update',
            'At most2a row operations for allowed and3a-1 for nonempty forbidden update'],
        scope='Bounded linear-algebra primitive checks only; no global eligible-cubic engine, arithmetic input, factoring run or asymptotic implementation measurement.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result['counts'],sort_keys=True))


if __name__=='__main__':
    main()
