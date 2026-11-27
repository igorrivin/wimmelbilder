#!/usr/bin/env python3
"""Exact bounded checks of joint-source collision masses and conditioning.

Integer cell weights represent repeated equally likely outcomes. Enumeration
of ordered points/pools is independent of the marginal-square formulas.
No semiprime source or probability of general factorization is inferred.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb
from pathlib import Path


def mismatch(left, right):
    return (left[0] == right[0]) != (left[1] == right[1])


def masses(a, b, weights):
    cells = list(product(range(a), range(b)))
    assert len(weights) == a*b and all(type(w) is int and w >= 0 for w in weights)
    total = sum(weights)
    rows = [sum(weights[i*b+j] for j in range(b)) for i in range(a)]
    columns = [sum(weights[i*b+j] for i in range(a)) for j in range(b)]
    h = [sum(v for other, v in zip(cells, weights) if mismatch(cell, other))
         for cell in cells]
    S = sum(w*hit for w, hit in zip(weights, h))
    A, B, Q = sum(x*x for x in rows), sum(x*x for x in columns), sum(x*x for x in weights)
    assert all(hit+2*w == rows[i]+columns[j]
               for (i, j), w, hit in zip(cells, weights, h))
    assert S+2*Q == A+B
    assert abs(A-B) <= S <= A+B and Q <= min(A, B)
    assert a*b*Q >= total*total
    uniform = len(set(rows)) == 1 and len(set(columns)) == 1
    if uniform and total:
        s = Fraction(S, total*total)
        independent = Fraction(1, a)+Fraction(1, b)-Fraction(2, a*b)
        assert s <= independent
        assert (s == independent) == (len(set(weights)) == 1)
    return dict(total=total, rows=rows, columns=columns, h=h, S=S, A=A, B=B, Q=Q,
                overlap_count=sum(w*hit*hit for w, hit in zip(weights, h)),
                uniform_marginals=uniform)


def check_pools(a, b, weights, m):
    data = masses(a, b, weights)
    total = data['total']
    assert total > 0
    active = [(cell, w) for cell, w in zip(product(range(a), range(b)), weights) if w]
    hit_mass = ez = ez2 = 0
    for entries in product(active, repeat=m):
        pool = [entry[0] for entry in entries]
        weight = 1
        for _, w in entries:
            weight *= w
        z = sum(mismatch(pool[i], pool[j]) for i in range(m) for j in range(i))
        hit_mass += weight*(z > 0)
        ez += weight*z
        ez2 += weight*z*z
    s = Fraction(data['S'], total**2)
    r = Fraction(data['overlap_count'], total**3)
    first = comb(m, 2)*s
    second = comb(m, 2)*s+6*comb(m, 3)*r+6*comb(m, 4)*s*s
    assert Fraction(ez, total**m) == first
    assert Fraction(ez2, total**m) == second
    probability = Fraction(hit_mass, total**m)
    assert probability <= min(1, first)
    lower = first*first/second if second else Fraction(0)
    assert lower <= probability
    q = lambda x: [x.numerator, x.denominator]
    return dict(a=a, b=b, weights=list(weights), m=m, s=q(s), r=q(r),
                exact_success=q(probability), second_moment_lower=q(lower))


def checks():
    grids = []
    for a, b, bound in ((2, 2, 3), (2, 3, 2)):
        tables = nonempty = uniform = conditioning_cases = 0
        for weights in product(range(bound+1), repeat=a*b):
            base = masses(a, b, weights)
            tables += 1
            if not base['total']:
                continue
            nonempty += 1
            uniform += base['uniform_marginals']
            for mask in product((0, 1), repeat=a*b):
                accepted = tuple(w*keep for w, keep in zip(weights, mask))
                sub = masses(a, b, accepted)
                if not sub['total']:
                    continue
                # Direct pair counts are monotone before normalization.
                assert sub['S'] <= base['S']
                eta = Fraction(sub['total'], base['total'])
                old_s = Fraction(base['S'], base['total']**2)
                new_s = Fraction(sub['S'], sub['total']**2)
                assert new_s <= old_s/(eta*eta)
                conditioning_cases += 1
        grids.append(dict(a=a, b=b, maximum_cell_count=bound, tables=tables,
                          nonempty_tables=nonempty, uniform_marginal_tables=uniform,
                          nonempty_conditioning_cases=conditioning_cases))
    pools = [check_pools(a, b, w, m)
             for a, b, w in ((2, 2, (1, 1, 1, 1)), (2, 2, (1, 0, 0, 1)),
                             (2, 3, (3, 0, 1, 0, 2, 1)), (1, 2, (9, 1)))
             for m in range(5)]
    for record in pools:
        if record['weights'] == [9, 1] and record['m'] >= 1:
            m = record['m']
            assert Fraction(*record['exact_success']) == 1-Fraction(9, 10)**m-Fraction(1, 10)**m
    return dict(all_passed=True, source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                grids=grids, pool_laws=pools,
                scope='Finite identities and readout probability; no efficient arithmetic source asserted.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output')
    args = parser.parse_args()
    result = checks()
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(all_passed=result['all_passed'], grids=result['grids'],
                          pool_laws=len(result['pool_laws']))))


if __name__ == '__main__':
    main()
