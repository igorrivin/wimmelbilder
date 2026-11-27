#!/usr/bin/env python3
"""Uniform binary graph matrices subject to a public Jacobi constraint.

The successful output is a certified proper subgroup of the generated unit
group, not a factor or a positive annihilator. Raw gcd factors are retained.
The public routine receives no factors, element orders, or square classes.
"""
import argparse
from collections import deque
from hashlib import sha256
from itertools import product
import json
from math import gcd
from pathlib import Path
import random
from time import perf_counter


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd denominator required')
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def parity(x):
    return x.bit_count() % 2


def constrained_column(alpha, beta, k, free):
    """A bijection from k-1 bits to {v : beta dot v = alpha}."""
    if not (alpha in (0, 1) and 0 < beta < 1 << k and 0 <= free < 1 << (k - 1)):
        raise ValueError('invalid binary affine-fiber coordinates')
    pivot = (beta & -beta).bit_length() - 1
    low = free & ((1 << pivot) - 1)
    column = low | ((free >> pivot) << (pivot + 1))
    return column | ((alpha ^ parity(beta & column)) << pivot)


def product_plan(k):
    """Choose a bounded block width minimizing the explicit worst-case count."""
    candidates = []
    for h in range(1, max(1, k.bit_length()-1)+1):
        whole, remainder = divmod(k, h)
        blocks = whole + bool(remainder)
        precompute = whole*((1 << h)-h-1)
        if remainder:
            precompute += (1 << remainder)-remainder-1
        candidates.append(dict(block_width=h, blocks=blocks,
                               table_multiplication_bound=precompute,
                               output_multiplication_bound=k*blocks,
                               multiplication_bound=precompute+k*blocks+k))
    return min(candidates, key=lambda row: row['multiplication_bound'])


def blocked_products(N, a, b, columns, width, work):
    """One subset table at a time; byte slices avoid repeated long shifts."""
    k = len(a)
    byte_width = (k+7)//8
    encoded = [column.to_bytes(byte_width, 'little') for column in columns]
    work['encoded_matrix_bytes'] = k*byte_width
    c = list(a)
    for start in range(0, k, width):
        h = min(width, k-start)
        table = [1]*(1 << h)
        work['table_entries_constructed'] += 1 << h
        for mask in range(1, 1 << h):
            low = mask & -mask
            bit = low.bit_length()-1
            rest = mask ^ low
            if rest == 0:
                table[mask] = b[start+bit]
            else:
                table[mask] = table[rest]*b[start+bit] % N
                work['table_multiplications'] += 1
                work['modular_multiplications'] += 1
        first, last = start//8, (start+h+7)//8
        for i in range(k):
            small = int.from_bytes(encoded[i][first:last], 'little')
            mask = (small >> (start % 8)) & ((1 << h)-1)
            work['block_lookups'] += 1
            if mask:
                c[i] = c[i]*table[mask] % N
                work['output_multiplications'] += 1
                work['modular_multiplications'] += 1
    return c


def compile_subgroup(N, a, b, *, seed=None, free_columns=None,
                     max_k=256, max_modulus_bits=8192,
                     max_matrix_bits=100_000, max_storage_bits=10_000_000):
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError('odd N >= 3 required')
    if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
        raise ValueError('explicit generator lists required')
    k = len(a)
    if k < 1 or len(b) != k:
        raise ValueError('two nonempty lists of equal length required')
    caps = (max_k, max_modulus_bits, max_matrix_bits, max_storage_bits)
    if any(type(c) is not int or c < 0 for c in caps):
        raise ValueError('nonnegative integer caps required')
    if seed is not None and (type(seed) is not int or seed < 0):
        raise ValueError('nonnegative integer seed required')
    n = N.bit_length()
    work = dict(gcd_calls=0, jacobi_calls=0, random_bits=0,
                supplied_free_bits=0, modular_multiplications=0,
                table_multiplications=0, output_multiplications=0,
                table_entries_constructed=0, block_lookups=0,
                encoded_matrix_bytes=0)
    out = dict(N=N, k=k, seed=seed, work=work,
               plan=dict(matrix_bits=k*k, free_bits=k*(k-1),
                         storage_bits=4*k*k + (12*k+32)*n),
               output_scope='proper subgroup of <a,b>; no annihilator claimed')
    for bad, name in ((k > max_k, 'k'), (n > max_modulus_bits, 'modulus_bits'),
                      (k*k > max_matrix_bits, 'matrix_bits'),
                      (out['plan']['storage_bits'] > max_storage_bits, 'storage_bits')):
        if bad:
            return dict(out, status='resource_limit', reason=name)
    out['plan'].update(product_plan(k))
    out.update(a=list(a), b=list(b))
    if any(type(x) is not int or not 1 <= x < N for x in (*a, *b)):
        raise ValueError('canonical positive generators required')
    if free_columns is not None:
        if seed is not None or len(free_columns) != k or any(
                type(v) is not int or not 0 <= v < 1 << (k-1) for v in free_columns):
            raise ValueError('use a seed or k explicit (k-1)-bit coordinates')
    for x in (*a, *b):
        g = gcd(x, N)
        work['gcd_calls'] += 1
        if g != 1:
            assert 1 < g < N and N % g == 0
            return dict(out, status='factor', factor=g, reason='raw_nonunit')
    chars = []
    for x in (*a, *b):
        chars.append(0 if jacobi(x, N) == 1 else 1)
        work['jacobi_calls'] += 1
    alpha, beta_bits = chars[:k], chars[k:]
    beta = sum(v << j for j, v in enumerate(beta_bits))
    out.update(alpha=alpha, beta=beta, beta_bits=beta_bits)
    if beta == 0:
        return dict(out, status='no_character_pivot')
    pivot = (beta & -beta).bit_length() - 1
    rng = random.Random(seed) if seed is not None else random.SystemRandom()
    if free_columns is None:
        free_columns = [rng.getrandbits(k-1) for _ in range(k)]
        work['random_bits'] = k*(k-1)
    else:
        work['supplied_free_bits'] = k*(k-1)
    columns = [constrained_column(alpha[i], beta, k, free_columns[i]) for i in range(k)]
    c = blocked_products(N, a, b, columns, out['plan']['block_width'], work)
    squares = [x*x % N for x in b]
    work['modular_multiplications'] += k
    for x in (*c, *squares):
        assert jacobi(x, N) == 1
        work['jacobi_calls'] += 1
    assert all(parity(beta & columns[i]) == alpha[i] for i in range(k))
    assert work['table_multiplications'] == out['plan']['table_multiplication_bound']
    assert work['output_multiplications'] <= out['plan']['output_multiplication_bound']
    assert work['modular_multiplications'] <= out['plan']['multiplication_bound']
    return dict(out, status='proper_subgroup', columns=columns,
                free_columns=list(free_columns), c=c, b_squares=squares,
                properness_witness=dict(index=pivot, unit=b[pivot], jacobi=-1),
                matrix_family_log2=k*(k-1))


def subgroup(N, generators):
    if N > 1000:
        raise ValueError('literal subgroup enumeration is diagnostic only')
    seen, queue = {1}, deque([1])
    while queue:
        x = queue.popleft()
        for g in generators:
            y = x*g % N
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return seen


def compile_kernel(N, generators, *, max_generators=512,
                   max_modulus_bits=8192, max_storage_bits=10_000_000):
    """Exact character kernel using positive index-two Schreier corrections.

    The result is K intersect ker(Jacobi), not necessarily the square subgroup.
    No random matrix is sampled and no element order is computed.
    """
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError('odd N >= 3 required')
    if not isinstance(generators, (list, tuple)) or not generators:
        raise ValueError('nonempty explicit generator list required')
    if any(type(c) is not int or c < 0 for c in
           (max_generators, max_modulus_bits, max_storage_bits)):
        raise ValueError('nonnegative integer caps required')
    m, n = len(generators), N.bit_length()
    work = dict(gcd_calls=0, jacobi_calls=0, modular_inversions=0,
                corrective_multiplications=0, modular_multiplications=0)
    out = dict(N=N, generator_count=m, work=work,
               plan=dict(storage_bits=(6*m+16)*n,
                         multiplication_bound=m,
                         jacobi_bound=2*m),
               output_scope='exact K intersect ker(Jacobi); no annihilator claimed')
    for bad, name in ((m > max_generators, 'generators'),
                      (n > max_modulus_bits, 'modulus_bits'),
                      (out['plan']['storage_bits'] > max_storage_bits, 'storage_bits')):
        if bad:
            return dict(out, status='resource_limit', reason=name)
    if any(type(g) is not int or not 1 <= g < N for g in generators):
        raise ValueError('canonical positive generators required')
    out['generators'] = list(generators)
    signs = []
    for g in generators:
        divisor = gcd(g, N)
        work['gcd_calls'] += 1
        if divisor != 1:
            assert 1 < divisor < N and N % divisor == 0
            return dict(out, status='factor', factor=divisor, reason='raw_nonunit')
        signs.append(jacobi(g, N))
        work['jacobi_calls'] += 1
    out['jacobi_signs'] = signs
    if -1 not in signs:
        return dict(out, status='kernel_is_whole_group',
                    kernel_generators=list(generators))
    pivot = signs.index(-1)
    t = generators[pivot]
    square = t*t % N
    work['modular_multiplications'] += 1
    corrected = []
    for i, g in enumerate(generators):
        if signs[i] == 1:
            corrected.append(g)
        elif i == pivot:
            corrected.append(square)
        else:
            corrected.append(g*t % N)
            work['corrective_multiplications'] += 1
            work['modular_multiplications'] += 1
    result_generators = corrected
    for h in result_generators:
        assert jacobi(h, N) == 1
        work['jacobi_calls'] += 1
    assert work['modular_multiplications'] <= out['plan']['multiplication_bound']
    assert work['modular_multiplications'] == signs.count(-1)
    assert work['jacobi_calls'] <= out['plan']['jacobi_bound']
    return dict(out, status='proper_kernel', pivot=pivot, pivot_unit=t,
                corrected=corrected, pivot_square=square,
                correction_sign=1,
                kernel_generators=result_generators)


def check():
    affine = []
    for k in (1, 2, 3):
        cases = 0
        for beta in range(1, 1 << k):
            for alpha in (0, 1):
                actual = [constrained_column(alpha, beta, k, f) for f in range(1 << (k-1))]
                expected = [v for v in range(1 << k) if parity(v & beta) == alpha]
                assert len(set(actual)) == len(actual) and set(actual) == set(expected)
                cases += 1
        affine.append(dict(k=k, affine_fibers=cases, each_cardinality=1 << (k-1)))
    symbol_checks = 0
    for p, q in ((3, 5), (3, 7), (5, 7), (7, 11), (5, 13)):
        for x in range(p*q):
            def legendre(r):
                t = pow(x, (r-1)//2, r)
                return -1 if t == r-1 else t
            assert jacobi(x, p*q) == legendre(p)*legendre(q)
            symbol_checks += 1
    arithmetic = []
    models = ((15, [2, 4], [7, 11]), (21, [2, 5], [10, 13]),
              (35, [2, 3], [11, 17]), (77, [2, 3], [5, 6]))
    for N, a, b in models:
        for free in product(range(2), repeat=2):
            result = compile_subgroup(N, a, b, free_columns=free)
            if N == 35:
                assert result['status'] == 'no_character_pivot'
                arithmetic.append(dict(result=result))
                continue
            assert result['status'] == 'proper_subgroup'
            K = subgroup(N, a+b)
            S = subgroup(N, result['c']+result['b_squares'])
            squares = {x*x % N for x in K}
            assert squares <= S < K
            assert all(jacobi(x, N) == 1 for x in S)
            for i, column in enumerate(result['columns']):
                direct = a[i]
                for j in range(2):
                    direct = direct*pow(b[j], (column >> j) & 1, N) % N
                assert result['c'][i] == direct
                rhs = a[i]*a[i] % N
                for j in range(2):
                    if column >> j & 1:
                        rhs = rhs*result['b_squares'][j] % N
                assert result['c'][i]**2 % N == rhs
            arithmetic.append(dict(result=result, K=sorted(K), S=sorted(S),
                                   square_subgroup=sorted(squares)))
    kernel_records = []
    for N, a, b in models:
        record = compile_kernel(N, a+b)
        K = subgroup(N, a+b)
        H = subgroup(N, record['kernel_generators'])
        assert H == {x for x in K if jacobi(x, N) == 1}
        assert record['status'] == 'proper_kernel' and len(H)*2 == len(K)
        assert record['corrected'] == [
            g*(record['pivot_unit'] if sign == -1 else 1) % N
            for g, sign in zip(a+b, record['jacobi_signs'])]
        kernel_records.append(dict(result=record, K=sorted(K), kernel=sorted(H)))
    whole = compile_kernel(15, [1, 2])
    assert whole['status'] == 'kernel_is_whole_group'
    assert subgroup(15, whole['kernel_generators']) == subgroup(15, [1, 2])
    kernel_raw = compile_kernel(77, [2, 7])
    assert kernel_raw['status'] == 'factor' and kernel_raw['factor'] == 7
    kernel_caps = []
    for key, value in (('max_generators', 1), ('max_modulus_bits', 3),
                       ('max_storage_bits', 1)):
        record = compile_kernel(77, [2, 3], **{key: value})
        assert record['status'] == 'resource_limit' and not any(record['work'].values())
        kernel_caps.append(dict(cap={key: value}, result=record))
    raw = compile_subgroup(77, [2, 7], [5, 6], seed=0)
    assert raw['status'] == 'factor' and raw['factor'] == 7
    absent = compile_subgroup(15, [2], [1], seed=0)
    assert absent['status'] == 'no_character_pivot'
    caps = []
    for key, value in (('max_k', 1), ('max_modulus_bits', 3),
                       ('max_matrix_bits', 3), ('max_storage_bits', 1)):
        record = compile_subgroup(77, [2, 3], [5, 6], seed=0, **{key: value})
        assert record['status'] == 'resource_limit' and not any(record['work'].values())
        caps.append(dict(cap={key: value}, result=record))
    # Pointwise halving check on every Jacobi-positive unit of a Blum modulus.
    blum = []
    for p, q in ((3, 7), (7, 11)):
        N, E = p*q, (p-1)*(q-1)
        odd = E >> ((E & -E).bit_length()-1)
        sources = []
        for u in range(1, N):
            if gcd(u, N) == 1 and jacobi(u, N) == 1:
                z = pow(u, odd, N)
                assert z in (1, N-1)
                sources.append(u)
        blum.append(dict(N=N, diagnostic_annihilator=E,
                         jacobi_positive_sources=sources, halving_factors=0))
    # Nontrivial block widths, cross-byte slices, and final short blocks.
    block_controls = []
    for k in (1, 2, 3, 7, 8, 9, 11, 12, 17, 32, 65, 256):
        rng = random.Random(917000+k)
        N = 143
        units = [x for x in range(1, N) if gcd(x, N) == 1]
        a = [rng.choice(units) for _ in range(k)]
        b = [rng.choice(units) for _ in range(k)]
        b[0] = next(x for x in units if jacobi(x, N) == -1)
        record = compile_subgroup(N, a, b, seed=1000+k)
        assert record['status'] == 'proper_subgroup'
        naive = k
        for i, column in enumerate(record['columns']):
            direct = a[i]
            for j in range(k):
                if column >> j & 1:
                    direct = direct*b[j] % N
                    naive += 1
            assert record['c'][i] == direct
        block_controls.append(dict(k=k, plan=record['plan'], work=record['work'],
                                   naive_multiplications=naive,
                                   outputs_sha256=sha256(json.dumps(record['c']).encode()).hexdigest()))
    return dict(all_passed=True, affine_checks=affine, jacobi_checks=symbol_checks,
                arithmetic_records=arithmetic, raw_factor=raw, absent_pivot=absent,
                resource_records=caps, blum_readout_controls=blum,
                block_controls=block_controls,
                kernel_records=kernel_records, kernel_whole_control=whole,
                kernel_raw_control=kernel_raw, kernel_caps=kernel_caps,
                scope='Subgroup-filter guarantees; not a semiprime factoring success law.')


def large():
    """One predeclared raw draw per certified input size; no factor diagnostics."""
    fixture = json.loads((Path(__file__).parent/'fixtures/orders-inputs.json').read_text())
    records = []
    for model, seed in zip(fixture['models'], (2026112701, 2026112702)):
        N = int(model['N'])
        n, k = N.bit_length(), (N.bit_length()-1).bit_length()
        rng = random.Random(seed)
        started = perf_counter()
        a = [rng.randrange(1, N) for _ in range(k)]
        b = [rng.randrange(1, N) for _ in range(k)]
        free = [rng.getrandbits(k-1) for _ in range(k)]
        result = compile_subgroup(N, a, b, free_columns=free)
        elapsed = perf_counter()-started
        kernel_started = perf_counter()
        kernel_result = compile_kernel(N, a+b)
        kernel_elapsed = perf_counter()-kernel_started
        records.append(dict(bits=n, k=k, seed=seed, elapsed_seconds=elapsed,
                            raw_draws=2*k, result=result,
                            kernel_elapsed_seconds=kernel_elapsed,
                            kernel_result=kernel_result))
    return dict(source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                records=records, factors_supplied_to_public_routine=False,
                no_factorization_success_claim=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('check', 'large'))
    parser.add_argument('--output')
    args = parser.parse_args()
    data = check() if args.mode == 'check' else large()
    if args.output:
        Path(args.output).write_text(json.dumps(data, indent=2)+'\n')
    if args.mode == 'check':
        print(json.dumps(dict(all_passed=data['all_passed'],
                              arithmetic_records=len(data['arithmetic_records']),
                              affine_fibers=sum(r['affine_fibers'] for r in data['affine_checks']))))
    else:
        print(json.dumps([dict(bits=r['bits'], k=r['k'], seconds=r['elapsed_seconds'],
                               status=r['result']['status'], work=r['result']['work'],
                               kernel_seconds=r['kernel_elapsed_seconds'],
                               kernel_status=r['kernel_result']['status'],
                               kernel_work=r['kernel_result']['work'])
                          for r in data['records']]))


if __name__ == '__main__':
    main()
