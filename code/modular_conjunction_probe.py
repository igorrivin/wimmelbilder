#!/usr/bin/env python3
"""Exact bounded controls for modular conjunctions and unit-relation tensors.

Shared variables remain shared across every modulus. The rank controls use
complete unit-residue sets, not the interval-restricted counting domain.
Large records contain integer dimensions only; no large tensor is allocated.
All arithmetic uses the Python standard library.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd, isqrt, prod
from pathlib import Path


def digest(value):
    return sha256(json.dumps(value, sort_keys=True,
                             separators=(',', ':')).encode()).hexdigest()


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')


def is_prime(value):
    return value >= 2 and all(value % d for d in range(2, isqrt(value)+1))


def coprime_moduli(moduli):
    if not isinstance(moduli, (list, tuple)) or not moduli:
        raise ValueError('a nonempty explicit modulus list is required')
    for modulus in moduli:
        integer(modulus, 'modulus', 2)
    if any(gcd(a, b) != 1 for a, b in combinations(moduli, 2)):
        raise ValueError('the declared moduli must be pairwise coprime')


def shared_conjunction(N, lo, hi, moduli, *, max_pairs=4096,
                       max_moduli=16, max_input_bits=8192):
    """Enumerate one common assignment domain, and compare separate counts."""
    for value, name, minimum in ((N, 'N', 1), (lo, 'lo', 1), (hi, 'hi', 1),
                                 (max_pairs, 'max_pairs', 0),
                                 (max_moduli, 'max_moduli', 0),
                                 (max_input_bits, 'max_input_bits', 1)):
        integer(value, name, minimum)
    if hi < lo:
        raise ValueError('the candidate interval must be nonempty')
    if not isinstance(moduli, (list, tuple)):
        raise ValueError('moduli must be an explicit list')
    common = dict(N=N, lo=lo, hi=hi, moduli=list(moduli),
                  limits=dict(max_pairs=max_pairs, max_moduli=max_moduli,
                              max_input_bits=max_input_bits))
    if len(moduli) > max_moduli:
        return dict(common, status='resource_limit', reason='modulus_count')
    coprime_moduli(moduli)
    if max(N.bit_length(), hi.bit_length(),
           *(modulus.bit_length() for modulus in moduli)) > max_input_bits:
        return dict(common, status='resource_limit', reason='input_bits')
    count = (hi-lo+1)**2
    if count > max_pairs:
        return dict(common, status='resource_limit', reason='assignment_count')
    assignments = [(x, y, x*y) for x in range(lo, hi+1) for y in range(lo, hi+1)]
    survivors = assignments
    cumulative_modulus = 1
    steps = []
    separate_counts = []
    checks = incremental_checks = 0
    for modulus in moduli:
        separate = [(x, y) for x, y, xy in assignments if (xy-N) % modulus == 0]
        incremental_checks += len(survivors)
        survivors = [(x, y, xy) for x, y, xy in survivors if (xy-N) % modulus == 0]
        cumulative_modulus *= modulus
        direct = [(x, y) for x, y, xy in assignments
                  if (xy-N) % cumulative_modulus == 0]
        assert direct == [(x, y) for x, y, _ in survivors]
        separate_counts.append(len(separate))
        steps.append(dict(modulus=modulus, separate_count=len(separate),
                          cumulative_modulus=cumulative_modulus,
                          shared_count=len(survivors), shared_assignments=direct))
        checks += count
    exact = [(x, y) for x, y, xy in assignments if xy == N]
    bound = max(abs(lo*lo-N), abs(hi*hi-N))
    separates_equality = cumulative_modulus > bound
    if separates_equality:
        assert [(x, y) for x, y, _ in survivors] == exact
    independent_prediction = Fraction(prod(separate_counts), count**(len(moduli)-1))
    return dict(common, status='complete', assignment_count=count, steps=steps,
                separate_counts=separate_counts,
                product_of_separate_counts=prod(separate_counts),
                independence_predicted_shared_count=[independent_prediction.numerator,
                                                     independent_prediction.denominator],
                exact_product_assignments=exact, exact_product_count=len(exact),
                maximum_absolute_difference=bound,
                cumulative_modulus_exceeds_difference_bound=separates_equality,
                shared_congruence_count=len(survivors),
                work=dict(candidate_integer_products=count,
                          individual_modulus_checks=checks,
                          cumulative_modulus_checks=checks,
                          incremental_filter_modulus_checks=incremental_checks,
                          total_modular_remainder_checks=2*checks+incremental_checks),
                scope='Separate counts contract different copies of the variables; '
                      'their product is not the shared conjunction count.')


def field_rank(matrix, prime):
    """Literal Gaussian elimination over a verified small prime field."""
    if not is_prime(prime):
        raise ValueError('rank modulus must be prime')
    width = len(matrix[0]) if matrix else 0
    if any(len(row) != width for row in matrix):
        raise ValueError('ragged matrix')
    rows = [[entry % prime for entry in row] for row in matrix]
    rank, pivots, updates = 0, [], 0
    for column in range(width):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [(entry*inverse) % prime for entry in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [(a-scale*b) % prime for a, b in zip(rows[i], rows[rank])]
                updates += 1
        pivots.append(column)
        rank += 1
        if rank == len(rows):
            break
    return dict(field=prime, rank=rank, pivot_columns=pivots,
                row_updates=updates, inversions=rank,
                reduced_matrix_sha256=digest(rows))


def unit_relation(N, moduli, *, fields=(2, 3, 5), max_modulus=512,
                  max_dimension=64, max_matrix_cells=4096):
    """Build the full unit-residue multiplication relation and actual ranks."""
    integer(N, 'N', 1)
    coprime_moduli(moduli)
    for cap, name in ((max_modulus, 'max_modulus'), (max_dimension, 'max_dimension'),
                      (max_matrix_cells, 'max_matrix_cells')):
        integer(cap, name)
    M = prod(moduli)
    common = dict(N=N, moduli=list(moduli), modulus=M, fields=list(fields),
                  limits=dict(max_modulus=max_modulus, max_dimension=max_dimension,
                              max_matrix_cells=max_matrix_cells))
    if M > max_modulus:
        return dict(common, status='resource_limit', reason='modulus')
    if gcd(N, M) != 1:
        return dict(common, status='unsupported_nonunit_target', gcd=gcd(N, M))
    units = [x for x in range(M) if gcd(x, M) == 1]
    dimension = len(units)
    if dimension > max_dimension or dimension**2 > max_matrix_cells:
        return dict(common, dimension=dimension, status='resource_limit', reason='matrix_size')
    matrix = [[int((x*y-N) % M == 0) for y in units] for x in units]
    assert all(sum(row) == 1 for row in matrix)
    assert all(sum(row[j] for row in matrix) == 1 for j in range(dimension))
    row_matching = [N*pow(x, -1, M) % M for x in units]
    assert all(matrix[i][units.index(y)] == 1 for i, y in enumerate(row_matching))
    local_units = [[x for x in range(modulus) if gcd(x, modulus) == 1]
                   for modulus in moduli]
    local_matrices = [[[int((x*y-N) % modulus == 0) for y in group] for x in group]
                      for modulus, group in zip(moduli, local_units)]
    crt_rows = [tuple(x % modulus for modulus in moduli) for x in units]
    assert set(crt_rows) == set(product(*local_units))
    crt_checks = 0
    for i, x in enumerate(units):
        for j, y in enumerate(units):
            tensor_entry = prod(int((x*y-N) % modulus == 0) for modulus in moduli)
            assert matrix[i][j] == tensor_entry
            crt_checks += 1
    ranks = [field_rank(matrix, field) for field in fields]
    individual = [dict(modulus=modulus, units=group, matrix=local_matrix,
                       ranks=[field_rank(local_matrix, field) for field in fields])
                  for modulus, group, local_matrix in zip(moduli, local_units, local_matrices)]
    for field_index, record in enumerate(ranks):
        assert record['rank'] == dimension == prod(len(group) for group in local_units)
        assert record['rank'] == prod(row['ranks'][field_index]['rank'] for row in individual)
    return dict(common, status='complete', units=units, dimension=dimension,
                matrix=matrix, row_matching=row_matching, ranks=ranks,
                individual_relations=individual, crt_coordinates=crt_rows,
                crt_entry_checks=crt_checks,
                scope='Full unit-residue matrix; no interval restriction or small-rank inference.')


def primorial_dimension(input_bits, *, max_prime=10000, max_input_bits=8192):
    """Exact dimension arithmetic only, with no matrix/assignment allocation."""
    integer(input_bits, 'input_bits', 1)
    integer(max_prime, 'max_prime', 2)
    integer(max_input_bits, 'max_input_bits', 1)
    common = dict(input_bits=input_bits, target_modulus_power=input_bits+1,
                  max_prime=max_prime, max_input_bits=max_input_bits,
                  scope='Symbolic tensor dimension, not a large contraction or factoring run.',
                  matrices_allocated=0)
    if input_bits > max_input_bits:
        return dict(common, status='resource_limit', reason='input_bits')
    primes, M, phi, previous = [], 1, 1, 1
    target = 1 << (input_bits+1)
    for prime in range(2, max_prime+1):
        if is_prime(prime):
            primes.append(prime)
            previous, M = M, M*prime
            phi *= prime-1
            if M >= target:
                assert previous < target
                assert 2*phi*phi >= M
                return dict(common, status='complete', primes=primes,
                            prime_count=len(primes), modulus=str(M),
                            modulus_bits=M.bit_length(), phi=str(phi),
                            phi_bits=phi.bit_length(), matrix_cell_count_bits=(phi*phi).bit_length(),
                            previous_product_bits=previous.bit_length(),
                            previous_product_below_threshold=True,
                            modulus_reaches_threshold=True,
                            twice_phi_squared_ge_modulus=True)
    return dict(common, status='resource_limit', reason='prime_cutoff',
                primes=primes, reached_modulus_bits=M.bit_length())


def checks():
    shared = shared_conjunction(77, 2, 15, [2, 3, 5, 13])
    assert shared['exact_product_count'] == shared['shared_congruence_count'] == 2
    assert shared['product_of_separate_counts'] != 2
    assert shared['independence_predicted_shared_count'] != [2, 1]
    matrices = [unit_relation(11, subset) for size in range(1, 4)
                for subset in combinations([3, 5, 7], size)]
    dimensions = [primorial_dimension(n) for n in (2048, 4096)]
    resources = [shared_conjunction(77, 2, 15, [2, 3, 5, 13], max_pairs=195),
                 shared_conjunction(77, 2, 15, [2, 3, 5, 13], max_moduli=3),
                 unit_relation(11, [3, 5, 7], max_dimension=47),
                 unit_relation(11, [3, 5, 7], max_modulus=104),
                 primorial_dimension(4096, max_prime=7),
                 primorial_dimension(4096, max_input_bits=2048)]
    assert all(row['status'] == 'resource_limit' for row in resources)
    unsupported = unit_relation(5, [3, 5])
    assert unsupported['status'] == 'unsupported_nonunit_target'
    return dict(schema='modular-conjunction-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                inputs=dict(count=dict(N=77, candidates=[2, 15], moduli=[2, 3, 5, 13]),
                            unit_rank=dict(N=11, prime_moduli=[3, 5, 7], fields=[2, 3, 5]),
                            dimension_bits=[2048, 4096]),
                shared_assignment_control=shared, unit_relation_controls=matrices,
                symbolic_dimension_controls=dimensions, resource_records=resources,
                unsupported_target=unsupported,
                summary=dict(shared_assignments=shared['assignment_count'],
                             cumulative_filters=len(shared['steps']),
                             matrices=len(matrices),
                             global_matrix_field_rank_checks=sum(len(row['ranks']) for row in matrices),
                             local_matrix_field_rank_checks=sum(len(local['ranks']) for row in matrices
                                                                for local in row['individual_relations']),
                             crt_entry_checks=sum(row['crt_entry_checks'] for row in matrices),
                             resource_records=len(resources)),
                scope='Exact finite controls distinguish conjunction on common assignments '
                      'from a product of separately contracted counts. No independence, '
                      'general low-rank compression, or factoring success law is asserted.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
