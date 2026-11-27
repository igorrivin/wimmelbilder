#!/usr/bin/env python3
"""Exact bounded checks for inherited images of compact graph subgroups.

No factors, arithmetic element orders, or subgroup bases are presumed in
the modular controls: their finite groups are literally enumerated with caps.
The matrix laws use supplied relative classes in K/K^ell. They do not claim
an efficient general algorithm for acquiring those classes.
"""

import argparse
from collections import Counter, deque
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path


def frac(x):
    return [x.numerator, x.denominator]


def integer(x, name, lo=0):
    if type(x) is not int or x < lo:
        raise ValueError(f"{name} must be an integer >= {lo}")
    return x


def field_check(ell, d, k):
    integer(ell, "ell", 2)
    integer(d, "d")
    integer(k, "k")
    if ell > 7 or d > 4 or k > 4:
        raise ValueError("diagnostic dimension cap")
    if any(ell % j == 0 for j in range(2, isqrt(ell) + 1)):
        raise ValueError("ell must be prime")
    if ell ** (k * k) > 100_000 or ell ** d > 10_000:
        raise ValueError("diagnostic enumeration cap")


def vectors(ell, d):
    return list(product(range(ell), repeat=d))


def plus(x, y, ell):
    return tuple((a + b) % ell for a, b in zip(x, y))


def span(columns, ell, d):
    out = {tuple(0 for _ in range(d))}
    for col in columns:
        out = {tuple((v[i] + t * col[i]) % ell for i in range(d))
               for v in out for t in range(ell)}
    return frozenset(out)


def dimension(S, ell):
    size, d = len(S), 0
    while size > 1 and size % ell == 0:
        size //= ell
        d += 1
    assert size == 1
    return d


def subspaces(ell, d):
    zero = frozenset({tuple(0 for _ in range(d))})
    seen, queue = {zero}, deque([zero])
    all_vectors = vectors(ell, d)
    while queue:
        S = queue.popleft()
        for v in all_vectors:
            if v in S:
                continue
            new = span(list(S) + [v], ell, d)
            if new not in seen:
                seen.add(new)
                queue.append(new)
    return sorted(seen, key=lambda S: (len(S), tuple(sorted(S))))


def cols(matrix, d, k):
    return [tuple(matrix[i][j] for i in range(d)) for j in range(k)]


def validate(ell, d, k, U, W):
    field_check(ell, d, k)
    for name, mat in (("U", U), ("W", W)):
        if not isinstance(mat, list) or len(mat) != d:
            raise ValueError(f"bad {name} row count")
        for row in mat:
            if not isinstance(row, list) or len(row) != k:
                raise ValueError(f"bad {name} column count")
            for x in row:
                integer(x, name)
                if x >= ell:
                    raise ValueError("noncanonical field entry")
    if len(span(cols(U, d, k) + cols(W, d, k), ell, d)) != ell ** d:
        raise ValueError("combined columns must span the declared V")


def exact_subspace_probability(ell, d, k, H, S):
    """The proved formula; assumes the combined-rank premise is verified."""
    if len({plus(x, y, ell) for x in S for y in H}) != ell ** d:
        return Fraction(0)
    w = dimension(H, ell)
    m, t = d - w, dimension(S & H, ell)
    n0 = k - m
    if n0 < 0 or t > n0:
        return Fraction(0)
    numerator = 1
    for i in range(t):
        numerator *= ell ** n0 - ell ** i
    return Fraction(numerator, ell ** (w * n0 + m * (w - t)))


def matrix_law(ell, d, k, U, W, *, conditioned=False):
    validate(ell, d, k, U, W)
    H = span(cols(W, d, k), ell, d)
    spaces = subspaces(ell, d)
    masses = {S: exact_subspace_probability(ell, d, k, H, S) for S in spaces}
    assert sum(masses.values()) == 1
    hist = Counter()
    for data in product(range(ell), repeat=k * k):
        A = [data[i * k:(i + 1) * k] for i in range(k)]
        C = [tuple((U[i][j] + sum(W[i][v] * A[v][j]
                                    for v in range(k))) % ell for i in range(d))
             for j in range(k)]
        hist[span(C, ell, d)] += 1
    total = ell ** (k * k)
    rows = []
    for S in spaces:
        assert Fraction(hist[S], total) == masses[S]
        rows.append(dict(vectors=[list(v) for v in sorted(S)],
                         dimension=dimension(S, ell), count=hist[S],
                         probability=frac(masses[S])))
    constrained = []
    if conditioned:
        for lam in vectors(ell, d):
            if not any(sum(lam[i] * W[i][j] for i in range(d)) % ell
                       for j in range(k)):
                continue
            kernel = frozenset(v for v in vectors(ell, d)
                               if sum(a * b for a, b in zip(lam, v)) % ell == 0)
            accepted = sum(hist[S] for S in spaces if S <= kernel)
            assert accepted == ell ** (k * (k - 1))
            conditional_rows = []
            for S in spaces:
                count = hist[S] if S <= kernel else 0
                probability = masses[S] * ell ** k if S <= kernel else Fraction(0)
                assert Fraction(count, accepted) == probability
                conditional_rows.append(dict(vectors=[list(v) for v in sorted(S)],
                                             count=count, probability=frac(probability)))
            constrained.append(dict(functional=list(lam), matrices=accepted,
                                    subspaces=conditional_rows))
    return dict(ell=ell, d=d, k=k, U=U, W=W, rank_W=dimension(H, ell),
                H=[list(v) for v in sorted(H)], matrices=total,
                column_scalar_products=d * k * k * total,
                subspaces=rows, conditioned_laws=constrained)


def canonical_pair(d, k, w):
    U, W = [[0] * k for _ in range(d)], [[0] * k for _ in range(d)]
    assert w <= min(d, k) and d - w <= k
    for j in range(w):
        W[j][j] = 1
    for j in range(d - w):
        U[w + j][j] = 1
    return U, W


def generated_group(N, gens, limit=256):
    if N.bit_length() > 20 or len(gens) > 16:
        raise ValueError("diagnostic arithmetic cap")
    if any(type(g) is not int or not 1 <= g < N or gcd(g, N) != 1 for g in gens):
        raise ValueError("arithmetic generators must be canonical units")
    seen, queue = {1}, deque([1])
    while queue:
        x = queue.popleft()
        for g in gens:
            y = x * g % N
            if y not in seen:
                if len(seen) >= limit:
                    raise ValueError("diagnostic group-state cap")
                seen.add(y)
                queue.append(y)
    return frozenset(seen)


def arithmetic_law(N, ell, a, b):
    integer(N, "N", 3)
    k = len(a)
    if len(b) != k:
        raise ValueError("generator lists must have the same length")
    field_check(ell, 2, k)
    K = generated_group(N, a + b)
    powers = frozenset(pow(x, ell, N) for x in K)
    representative = {x: min(x * y % N for y in powers) for x in K}
    basis, coordinates = [], {representative[1]: ()}
    for rep in sorted(set(representative.values())):
        if rep in coordinates:
            continue
        old = coordinates
        coordinates = {representative[x * pow(rep, t, N) % N]: v + (t,)
                       for x, v in old.items() for t in range(ell)}
        basis.append(rep)
    d = len(basis)
    assert len(coordinates) == ell ** d and d <= 2
    U = [[coordinates[representative[x]][i] for x in a] for i in range(d)]
    W = [[coordinates[representative[x]][i] for x in b] for i in range(d)]
    predicted = matrix_law(ell, d, k, U, W)
    hist, cases = Counter(), []
    for data in product(range(ell), repeat=k * k):
        A = [list(data[i * k:(i + 1) * k]) for i in range(k)]
        c = []
        for i in range(k):
            v = a[i]
            for j in range(k):
                v = v * pow(b[j], A[j][i], N) % N
            c.append(v)
        # The actual compact generator list needs only b_j^ell and c_i.
        # The expected full preimage below independently checks that it also
        # contains every a_i^ell and hence all of K^ell.
        image = generated_group(N, [pow(x, ell, N) for x in b] + c)
        C = [tuple((U[i][j] + sum(W[i][v] * A[v][j] for v in range(k))) % ell
                   for i in range(d)) for j in range(k)]
        S = span(C, ell, d)
        expected = frozenset(x for x in K if coordinates[representative[x]] in S)
        assert image == expected and powers <= image
        hist[S] += 1
        cases.append(dict(A=A, graph_generators=c, image=sorted(image)))
    assert all(hist[frozenset(map(tuple, z['vectors']))] == z['count']
               for z in predicted['subspaces'])
    return dict(N=N, ell=ell, a=a, b=b, K=sorted(K), K_powers=sorted(powers),
                quotient_basis=basis, quotient_coordinates=[dict(element=x,
                    coordinate=list(coordinates[representative[x]])) for x in sorted(K)],
                law=predicted, cases=cases)


def checks():
    binary = []
    # Exhaust every U,W of these declared dimensions; retain every admissible law.
    for d in range(3):
        for k in range(3):
            if d > 2 * k:
                continue
            for data in product(range(2), repeat=2 * d * k):
                U = [list(data[i * k:(i + 1) * k]) for i in range(d)]
                W = [list(data[d * k + i * k:d * k + (i + 1) * k]) for i in range(d)]
                if len(span(cols(U, d, k) + cols(W, d, k), 2, d)) != 2 ** d:
                    continue
                binary.append(matrix_law(2, d, k, U, W))
    general = []
    plans = [(3, d, k, w) for d in range(3) for k in (1, 2)
             for w in range(d + 1) if w <= k and d - w <= k]
    plans += [(2, 3, 3, w) for w in range(4)]
    plans += [(5, 2, 2, w) for w in range(3)]
    for ell, d, k, w in plans:
        U, W = canonical_pair(d, k, w)
        general.append(matrix_law(ell, d, k, U, W, conditioned=True))
    arithmetic = [arithmetic_law(*p) for p in (
        (15, 2, [2], [7]), (15, 2, [2, 7], [1, 1]),
        (15, 2, [1, 1], [2, 7]), (21, 2, [2], [5]),
        (35, 2, [2], [3]), (65, 2, [4], [16]),
        (65, 2, [1], [4]), (65, 2, [16], [16]),
        (65, 2, [1], [64]), (91, 3, [2], [3]),
        (91, 3, [1, 1], [2, 3]))]
    relative = next(r for r in arithmetic if r['N'] == 65 and r['b'] == [64])
    assert relative['law']['d'] == 1 and relative['K_powers'] == [1]
    assert pow(2, 2, 5) == 64 % 5 and pow(5, 2, 13) == 64 % 13
    caps = []
    for name, call in (
        ('dimension', lambda: field_check(2, 5, 1)),
        ('matrix_count', lambda: field_check(3, 2, 4)),
        ('nonprime', lambda: field_check(4, 2, 1)),
        ('group_states', lambda: generated_group(65, [2], limit=2)),
        ('modulus_bits', lambda: generated_group(2 ** 20 + 1, [1])),
        ('rank_premise', lambda: matrix_law(2, 2, 1, [[0], [0]], [[1], [0]])),
    ):
        try:
            call()
        except ValueError as e:
            caps.append(dict(name=name, status='rejected', reason=str(e)))
        else:
            raise AssertionError('missing diagnostic guard')
    summary = dict(binary_models=len(binary), general_models=len(general),
                   matrix_enumerations=sum(z['matrices'] for z in binary + general),
                   conditioned_laws=sum(len(z['conditioned_laws']) for z in general),
                   arithmetic_models=len(arithmetic),
                   arithmetic_matrices=sum(len(z['cases']) for z in arithmetic),
                   guards=len(caps))
    return dict(all_passed=True, binary_complete_laws=binary, general_laws=general,
                arithmetic_laws=arithmetic, guard_controls=caps, summary=summary,
                scope='Bounded exact inherited-image diagnostics; no subgroup-element sampler, factor search, or general acquisition claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check'])
    parser.add_argument('--output')
    args = parser.parse_args()
    result = checks()
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
