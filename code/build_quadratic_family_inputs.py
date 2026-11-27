#!/usr/bin/env python3
"""Declared small semiprime controls; factors are certification data only.

At each factor length6..9 choose the smallest prime p, paired with either
the next prime or the largest prime of that length. No inference result
selects an input. The algorithm receives only N, lengths and tree seed.
"""

import argparse
from hashlib import sha256
from math import isqrt
import json
from pathlib import Path


DECLARED_N = [1517, 2257, 4757, 8509, 17947, 32881, 67591, 130813]


def prime_certificate(p):
    assert type(p) is int and p >= 2
    remainders = [[d, p % d] for d in range(2, isqrt(p)+1)]
    assert all(remainder for _, remainder in remainders)
    return dict(p=p, method='all integer divisors2..floor(sqrt(p))',
                last_divisor=isqrt(p), remainders=remainders)


def build():
    records, certificates = [], {}
    for length in range(6, 10):
        primes = [p for p in range(1 << (length-1), 1 << length)
                  if all(p % d for d in range(2, isqrt(p)+1))]
        p = primes[0]
        for family, q in (('next_prime', primes[1]), ('largest_same_length_prime', primes[-1])):
            for prime in (p, q):
                certificates[str(prime)] = prime_certificate(prime)
            N = p*q
            records.append(dict(N=N, alpha=length, beta=length, tree_seeds=[None, 0],
                family=family, certification=dict(p=p, q=q, exact_product=N,
                    gap=q-p, gap_bits=(q-p).bit_length(), input_bits=N.bit_length()),
                public_trial_fields=['N', 'alpha', 'beta', 'tree_seed']))
    assert [r['N'] for r in records] == DECLARED_N
    assert all(r['certification']['p'] != r['certification']['q'] for r in records)
    return dict(schema='quadratic-public-family-inputs-v1',
        recipe='For each factor length6..9: smallest prime p; next prime or largest prime q of that length.',
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        declared_before_inference=True, primes=certificates, records=records,
        scope='Construction/certification only. No factors or gaps are passed to inference or readout.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = build()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(moduli=[r['N'] for r in result['records']],
                          presentations=2*len(result['records']), certified_primes=len(result['primes']))))


if __name__ == '__main__':
    main()
