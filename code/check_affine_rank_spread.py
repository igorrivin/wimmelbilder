#!/usr/bin/env python3
"""Exact finite controls for the rank-spread sampling inequalities.

No factor calls or sampled successes: all probabilities below are computed
from complete truth sets, with integer-scaled sampling masses.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from check_parallel_coset_compiler import affine_supports

HERE = Path(__file__).resolve().parent


def degree(truth, variables):
    coefficients = [(truth >> word) & 1 for word in range(1 << variables)]
    for variable in range(variables):
        bit = 1 << variable
        for word in range(1 << variables):
            if word & bit:
                coefficients[word] ^= coefficients[word ^ bit]
    return max((word.bit_count() for word, value in enumerate(coefficients) if value), default=-1)


def run():
    polynomial_counts, counts = Counter(), Counter()
    for variables in range(5):
        for truth in range(1, 1 << (1 << variables)):
            d = degree(truth, variables)
            assert truth.bit_count() >= 1 << (variables - d)
            polynomial_counts[str(variables)] += 1
    equalities = Counter()
    for variables in range(4):
        family = affine_supports(variables)
        hulls = [frozenset()] + [item['support'] for item in family]
        for size in range(1, min(3, len(family)) + 1):
            for terms in combinations(family, size):
                support = frozenset()
                weights = [0] * (1 << variables)
                ranks = [len(term['rows']) for term in terms]
                spread = max(ranks) - min(ranks)
                for term, rank in zip(terms, ranks):
                    support ^= term['support']
                    for word in term['support']:
                        weights[word] += 1 << rank
                assert sum(weights) == size * (1 << variables)
                counts['lists'] += 1
                if not support:
                    counts['zero_lists'] += 1
                    continue
                counts['nonzero_lists'] += 1
                mass = sum(weights[word] for word in support)
                # Probability = mass / (size * 2^variables).
                assert mass << spread >= 1 << variables
                equalities['nonzero'] += mass << spread == 1 << variables
                for hull in hulls:
                    outside = support - hull
                    if not outside:
                        continue
                    outside_mass = sum(weights[word] for word in outside)
                    assert outside_mass << (spread + 1) >= 1 << variables
                    counts['outside_hull_inequalities'] += 1
                    equalities['outside_hull'] += outside_mass << (spread + 1) == 1 << variables
    # An irreducible three-line list still has a common affine equation.
    lines = [frozenset((0, 4)), frozenset((1, 3)), frozenset((2, 5))]
    family = affine_supports(4)
    supports = {item['support'] for item in family}
    selected = [next(item for item in family if item['support'] == line) for line in lines]
    assert all(a ^ b not in supports for a, b in combinations(lines, 2))
    assert all(all(word < 8 for word in line) for line in lines)
    assert all(len(item['rows']) == 3 for item in selected)
    assert all(16 in item['rows'] for item in selected)
    names = ('check_affine_rank_spread.py', 'check_parallel_coset_compiler.py')
    return dict(schema='affine-rank-spread-controls-v1', status='pass',
                sources={name: sha256((HERE/name).read_bytes()).hexdigest() for name in names},
                minimum_weight_nonzero_truth_tables=dict(polynomial_counts),
                sampling_inequalities=dict(counts), equality_cases=dict(equalities),
                irreducible_common_core=dict(variables=4, supports=[sorted(s) for s in lines],
                    rows=[list(t['rows']) for t in selected], common_row=16),
                scope='Exhaustive finite probability checks, not an implementation or scaling trial of the randomized hull procedure.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key not in ('sources', 'irreducible_common_core')}, sort_keys=True))


if __name__ == '__main__':
    main()
