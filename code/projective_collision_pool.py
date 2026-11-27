#!/usr/bin/env python3
"""Exact equality-partition laws and a zero-safe affine collision readout.

Polynomial primitives here are a schoolbook reference implementation, not
an implementation of a fast polynomial-multiplication complexity bound.
The optional large controls sample affine residues, not full projective
points, and make no factor-success or asymptotic benchmark claim.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import comb, gcd
from pathlib import Path
import random
from time import perf_counter


def integer(x, name, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return x


def fraction(q):
    return [q.numerator, q.denominator]


def falling(a, m):
    out = 1
    for j in range(m):
        out *= max(0, a-j)
    return out


def equality_partition_law(a, b, m):
    for name, value, lo in (('a', a, 1), ('b', b, 1), ('m', m, 0)):
        integer(value, name, lo)
    if a > b:
        raise ValueError('use a <= b')
    if m > 128 or max(a.bit_length(), b.bit_length()) > 1024:
        raise ValueError('diagnostic dimension cap')
    if (m+1)*(m+2)*(m*(a.bit_length()+b.bit_length())+1) > 10_000_000:
        raise ValueError('diagnostic DP-state cap')
    layers = [[1]]
    for j in range(m):
        prior = layers[-1]
        new = [0] * (min(j+1, a, b)+1)
        for d, count in enumerate(prior):
            new[d] += d*count
            if d < min(a, b):
                new[d+1] += (a-d)*(b-d)*count
        layers.append(new)
    total = (a*b)**m
    miss = Fraction(sum(layers[-1]), total)
    success = 1-miss
    local_collision = 1-Fraction(falling(a, m), a**m)
    first_collision_lower = Fraction(b-1, b)*local_collision
    pair_hit = Fraction(a+b-2, a*b)
    pair_union_upper = min(Fraction(1), comb(m, 2)*pair_hit)
    distinct_both = Fraction(falling(a, m)*falling(b, m), total)
    coincidence_correction = Fraction(comb(m, 2), a*b)
    assert first_collision_lower <= success <= pair_union_upper
    assert distinct_both <= miss <= distinct_both+coincidence_correction
    return dict(a=a, b=b, m=m, layers=layers, total=total,
                no_factor_count=sum(layers[-1]), no_factor=fraction(miss),
                success=fraction(success), pair_hit=fraction(pair_hit),
                first_collision_lower=fraction(first_collision_lower),
                pair_union_upper=fraction(pair_union_upper),
                both_distinct=fraction(distinct_both),
                global_coincidence_error_bound=fraction(coincidence_correction))


@lru_cache(maxsize=None)
def build_work(n):
    if n <= 1:
        return 0
    l, r = n//2, n-n//2
    return build_work(l)+build_work(r)+(l+1)*(r+1)


def readout_plan(N, m):
    n = N.bit_length()
    # For n distinct roots, monic remainders need at most n(n-1)
    # coefficient products; the derivative needs n. Input m is a safe bound.
    return dict(input_points=m, modulus_bits=n, max_degree=m,
                coefficient_multiplication_bound=build_work(m)+m*m,
                coefficient_addition_bound=build_work(m)+m*(m-1),
                scalar_tree_multiplication_bound=max(0, m-2),
                dedup_comparison_bound=m*(m-1)//2,
                gcd_bound=m+(max(1, m)-1).bit_length()+2,
                storage_bit_bound=12*(m+1)*(n+(m+2).bit_length())*
                    ((m+1).bit_length()+2))


def affine_collision_readout(N, values, *, max_points=256,
                             max_modulus_bits=8192,
                             max_coefficient_products=2_000_000,
                             max_storage_bits=50_000_000):
    """Factor iff some pair of canonical residues has a proper difference gcd.

    Subject to nonbinding caps; duplicate residues are removed first. No
    factorization, point distribution, or polynomial multiplication oracle
    is an input. All modular polynomial divisions are by monic polynomials.
    """
    integer(N, 'N', 2)
    if not isinstance(values, (list, tuple)):
        raise ValueError('an explicit residue list is required')
    caps = (max_points, max_modulus_bits, max_coefficient_products, max_storage_bits)
    if any(type(v) is not int or v < 0 for v in caps):
        raise ValueError('nonnegative integer caps required')
    m = len(values)
    work = dict(input_values_read=0, dedup_comparisons=0,
                coefficient_multiplications=0, coefficient_additions=0,
                polynomial_products=0, monic_divisions=0,
                scalar_multiplications=0, scalar_subtractions=0,
                gcd_calls=0, factor_division_checks=0)
    # Enforce the numerical input cap before the recursive work plan.
    if m > max_points or N.bit_length() > max_modulus_bits:
        return dict(N=N, status='resource_limit',
                    reason='points' if m > max_points else 'modulus_bits', work=work)
    plan = readout_plan(N, m)
    out = dict(N=N, plan=plan, work=work,
               backend='schoolbook monic product/remainder tree reference')
    for bad, name in ((plan['coefficient_multiplication_bound'] > max_coefficient_products,
                       'coefficient_products'),
                      (plan['storage_bit_bound'] > max_storage_bits, 'storage_bits')):
        if bad:
            return dict(out, status='resource_limit', reason=name)
    if any(type(v) is not int or not 0 <= v < N for v in values):
        raise ValueError('canonical residues in 0..N-1 required')
    out['input_values'] = list(values)
    unique, originals, labels = [], [], []
    for i, v in enumerate(values):
        work['input_values_read'] += 1
        for j, prior in enumerate(unique):
            work['dedup_comparisons'] += 1
            if prior == v:
                labels.append(j)
                break
        else:
            labels.append(len(unique))
            unique.append(v)
            originals.append(i)
    out.update(unique_values=unique, first_indices=originals, input_classes=labels)

    def trim(P):
        while P and P[-1] == 0:
            P.pop()
        return P

    def multiply(P, Q):
        work['polynomial_products'] += 1
        if not P or not Q:
            return []
        R = [0]*(len(P)+len(Q)-1)
        for i, a in enumerate(P):
            for j, b in enumerate(Q):
                R[i+j] = (R[i+j]+a*b) % N
                work['coefficient_multiplications'] += 1
                work['coefficient_additions'] += 1
        return trim(R)

    def remainder(P, Q):
        assert Q and Q[-1] == 1
        work['monic_divisions'] += 1
        R = list(P)
        degree = len(Q)-1
        while R and len(R) >= len(Q):
            coefficient = R[-1]
            shift = len(R)-len(Q)
            for j in range(degree):
                R[shift+j] = (R[shift+j]-coefficient*Q[j]) % N
                work['coefficient_multiplications'] += 1
                work['coefficient_additions'] += 1
            R.pop()
            trim(R)
        return R

    def tree(lo, hi):
        if hi-lo == 1:
            return dict(lo=lo, hi=hi, polynomial=[(-unique[lo]) % N, 1])
        middle = (lo+hi)//2
        left, right = tree(lo, middle), tree(middle, hi)
        return dict(lo=lo, hi=hi, left=left, right=right,
                    polynomial=multiply(left['polynomial'], right['polynomial']))

    def common(v):
        work['gcd_calls'] += 1
        return gcd(v, N)

    def finish(status, **fields):
        if status == 'factor':
            f = fields['factor']
            work['factor_division_checks'] += 1
            assert 1 < f < N and N % f == 0
        assert work['coefficient_multiplications'] <= plan['coefficient_multiplication_bound']
        assert work['coefficient_additions'] <= plan['coefficient_addition_bound']
        assert work['scalar_multiplications'] <= plan['scalar_tree_multiplication_bound']
        assert work['dedup_comparisons'] <= plan['dedup_comparison_bound']
        assert work['gcd_calls'] <= plan['gcd_bound']
        return dict(out, status=status, **fields)

    if not unique:
        out.update(polynomial=[1], derivative=[], derivative_values=[], derivative_gcds=[])
        return finish('miss', reason='empty_input')
    root = tree(0, len(unique))
    F = root['polynomial']
    derivative = [(i*F[i]) % N for i in range(1, len(F))]
    work['coefficient_multiplications'] += len(F)-1
    trim(derivative)
    evaluations = [0]*len(unique)

    def evaluate(P, node):
        if node['hi']-node['lo'] == 1:
            assert len(P) <= 1
            evaluations[node['lo']] = P[0] if P else 0
        else:
            for child in (node['left'], node['right']):
                evaluate(remainder(P, child['polynomial']), child)

    evaluate(derivative, root)
    out.update(polynomial=F, derivative=derivative, derivative_values=evaluations,
               derivative_gcds=[])
    for i, v in enumerate(evaluations):
        g = common(v)
        out['derivative_gcds'].append(g)
        if g == 1:
            continue
        if g < N:
            return finish('factor', factor=g, reason='derivative_gcd', row=i)
        # The derivative is a product of nonzero differences because the
        # original list was deduplicated modulo the whole N.
        differences = [(unique[i]-unique[j]) % N for j in range(len(unique)) if j != i]
        peers = [j for j in range(len(unique)) if j != i]
        work['scalar_subtractions'] += len(differences)
        assert differences and all(differences)
        scalar_nodes = []

        def scalar_tree(lo, hi):
            if hi-lo == 1:
                node = dict(lo=lo, hi=hi, value=differences[lo])
            else:
                middle = (lo+hi)//2
                left, right = scalar_tree(lo, middle), scalar_tree(middle, hi)
                node = dict(lo=lo, hi=hi, left=left, right=right,
                            value=left['value']*right['value'] % N)
                work['scalar_multiplications'] += 1
            scalar_nodes.append(dict(lo=lo, hi=hi, value=node['value']))
            return node

        node = scalar_tree(0, len(differences))
        assert node['value'] == v
        trace, current_gcd = [], N
        while node['hi']-node['lo'] > 1:
            lg = common(node['left']['value'])
            trace.append(dict(lo=node['lo'], hi=node['hi'], left_gcd=lg))
            if lg > 1:
                node, current_gcd = node['left'], lg
            else:
                node = node['right']
                # The left product is a unit, so the gcd of the right
                # product equals the known gcd of their product.
        j = peers[node['lo']]
        leaf_gcd = common(node['value'])
        assert leaf_gcd == current_gcd and 1 < leaf_gcd < N
        out['refinement'] = dict(row=i, differences=differences, peers=peers,
                                 nodes=scalar_nodes, trace=trace,
                                 leaf_pair=[i, j], leaf_difference=node['value'],
                                 leaf_gcd=leaf_gcd)
        return finish('factor', factor=leaf_gcd, reason='whole_modulus_refined', row=i)
    return finish('miss', reason='all_pair_differences_are_units')


def partition(seq):
    seen, result = {}, []
    for v in seq:
        if v not in seen:
            seen[v] = len(seen)
        result.append(seen[v])
    return tuple(result)


def naive_pair_factors(N, values):
    return [dict(pair=[i, j], gcd=gcd(values[i]-values[j], N))
            for i in range(len(values)) for j in range(i)
            if 1 < gcd(values[i]-values[j], N) < N]


def check_readout(row):
    if row['status'] == 'resource_limit':
        assert not any(row['work'].values())
        return
    N, values = row['N'], row['input_values']
    naive = naive_pair_factors(N, values)
    assert (row['status'] == 'factor') == bool(naive)
    xs = row['unique_values']
    assert len(xs) == len(set(values)) and set(xs) == set(values)
    # Independently reconstruct coefficients by appending one root at a time.
    F = [1]
    for x in xs:
        G = [0]*(len(F)+1)
        for j, v in enumerate(F):
            G[j] = (G[j]-x*v) % N
            G[j+1] = (G[j+1]+v) % N
        F = G
    assert F == row['polynomial']
    for i, x in enumerate(xs):
        expected = 1
        for j, y in enumerate(xs):
            if i != j:
                expected = expected*(x-y) % N
        assert row['derivative_values'][i] == expected
    if row['status'] == 'factor':
        assert 1 < row['factor'] < N and N % row['factor'] == 0
    if row.get('refinement'):
        r = row['refinement'];i, j = r['leaf_pair']
        assert i != j and gcd(xs[i]-xs[j], N) == r['leaf_gcd'] == row['factor']


def checks():
    laws, anchored = [], []
    plans = [(a, b, m) for a, b in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 4))
             for m in range(5)] + [(4, 6, m) for m in range(4)]
    for a, b, m in plans:
        law = equality_partition_law(a, b, m)
        miss = repeats = anchored_miss = 0
        for left in product(range(a), repeat=m):
            lp = partition(left)
            for right in product(range(b), repeat=m):
                same = lp == partition(right)
                hit = any((left[i] == left[j]) != (right[i] == right[j])
                          for i in range(m) for j in range(i))
                assert same == (not hit)
                miss += same
                repeats += same and len(set(zip(left, right))) < m
                same_anchored = partition((0,)+left) == partition((0,)+right)
                anchored_hit = hit or any((x == 0) != (y == 0)
                                         for x, y in zip(left, right))
                assert same_anchored == (not anchored_hit)
                anchored_miss += same_anchored
        assert miss == law['no_factor_count']
        assert miss-repeats == falling(a, m)*falling(b, m)
        law.update(exhaustive_no_factor=miss, no_factor_with_global_duplicates=repeats)
        laws.append(law)
        # Independent Stirling recursion for the anchor's distinguished block.
        stirling = [1]
        for j in range(m+1):
            stirling = [(stirling[d-1] if d else 0)+
                        (d*stirling[d] if d < len(stirling) else 0)
                        for d in range(j+2)]
        counts = [stirling[d+1]*falling(a-1, d)*falling(b-1, d)
                  for d in range(min(m, a-1, b-1)+1)]
        assert anchored_miss == sum(counts)
        anchor_probability = Fraction(anchored_miss, (a*b)**m)
        next_probability = Fraction(*equality_partition_law(a, b, m+1)['no_factor'])
        assert anchor_probability == next_probability
        anchored.append(dict(a=a, b=b, m=m, fixed_anchor=[0, 0],
                             total=(a*b)**m, no_factor_by_other_blocks=counts,
                             exhaustive_no_factor=anchored_miss,
                             no_factor=fraction(anchor_probability),
                             unanchored_m_plus_one=fraction(next_probability)))
    records = []
    for name, N, values in (
        ('empty', 15, []), ('singleton', 15, [7]),
        ('global_duplicates_only', 15, [2, 2, 2]),
        ('ordinary_factor', 15, [0, 3]),
        ('whole_N_mask', 15, [0, 3, 5]),
        ('duplicate_mask', 35, [0, 5, 7, 0, 5]),
        ('shifted_whole_N_mask', 77, [3, 10, 14]),
        ('all_miss', 91, [1, 2, 3, 4]),
        ('prime_control', 13, list(range(11))),
        ('prime_power_mask', 25, [0, 5, 10]),
        ('three_prime_mask', 105, [0, 3, 5, 7]),
        ('small_ring', 2, [0, 1, 0]),
    ):
        row = affine_collision_readout(N, values)
        check_readout(row)
        records.append(dict(name=name, result=row, naive_factors=naive_pair_factors(N, values)))
    assert records[4]['result']['reason'] == 'whole_modulus_refined'
    exhaustive = []
    for N in (4, 6, 9, 15):
        hits = misses = 0
        for values in product(range(N), repeat=3):
            row = affine_collision_readout(N, list(values))
            check_readout(row)
            hits += row['status'] == 'factor'
            misses += row['status'] == 'miss'
        exhaustive.append(dict(N=N, lists=N**3, factors=hits, misses=misses))
    caps = []
    for cap in ('max_points', 'max_modulus_bits', 'max_coefficient_products', 'max_storage_bits'):
        row = affine_collision_readout(77, [0, 7, 11], **{cap: 1})
        check_readout(row)
        assert row['status'] == 'resource_limit'
        caps.append(dict(cap=cap, result=row))
    malformed = []
    for name, args in (
        ('noncanonical', (15, [15])), ('negative', (15, [-1])),
        ('boolean', (15, [True])), ('not_a_list', (15, 'abc')),
    ):
        try:
            affine_collision_readout(*args)
        except ValueError as e:
            malformed.append(dict(name=name, reason=str(e)))
        else:
            raise AssertionError('invalid input accepted')
    return dict(all_passed=True, source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                equality_partition_laws=laws, anchored_partition_laws=anchored,
                public_controls=records,
                exhaustive_affine_controls=exhaustive, resource_records=caps,
                malformed_controls=malformed,
                summary=dict(partition_models=len(laws),
                             paired_label_sequences=sum(z['total'] for z in laws),
                             anchored_models=len(anchored),
                             anchored_label_sequences=sum(z['total'] for z in anchored),
                             public_controls=len(records),
                             exhaustive_lists=sum(z['lists'] for z in exhaustive),
                             caps=len(caps), malformed=len(malformed)),
                scope='Exact finite laws and schoolbook reference readout; no asymptotic benchmark claim.')


def large():
    fixture = json.loads((Path(__file__).parent/'fixtures/orders-inputs.json').read_text())
    records = []
    for model, seed in zip(fixture['models'], (2026112711, 2026112712)):
        N = int(model['N'])
        rng = random.Random(seed)
        values = [rng.randrange(N) for _ in range(32)]
        started = perf_counter()
        row = affine_collision_readout(N, values)
        elapsed = perf_counter()-started
        check_readout(row)
        records.append(dict(bits=N.bit_length(), seed=seed, sampled_residues=32,
                            distribution='precommitted seeded uniform affine residues; not full P1',
                            elapsed_readout_seconds=elapsed, result=row))
    return dict(source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                records=records, factors_supplied_to_public_routine=False,
                no_factorization_success_claim=True, no_asymptotic_benchmark_claim=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('check', 'large'))
    parser.add_argument('--output')
    args = parser.parse_args()
    result = checks() if args.mode == 'check' else large()
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    if args.mode == 'check':
        print(json.dumps(result['summary']))
    else:
        print(json.dumps([dict(bits=r['bits'], status=r['result']['status'],
                               seconds=r['elapsed_readout_seconds'], work=r['result']['work'])
                          for r in result['records']]))


if __name__ == '__main__':
    main()
