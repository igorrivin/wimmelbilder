#!/usr/bin/env python3
"""Literal finite controls for normalized affine-support volume Φ."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import random
from check_parallel_coset_compiler import affine_supports

HERE = Path(__file__).resolve().parent


def profile(ranks):
    return sum(1 << (max(ranks) - r) for r in ranks) if ranks else 0


def join_control(left, right, variables, counts):
    ranks, overlaps = [], []
    for a in left:
        for b in right:
            meet = a['support'] & b['support']
            if meet:
                rank = variables - (len(meet).bit_length() - 1)
                ranks.append(rank)
                overlaps.append(len(a['rows']) + len(b['rows']) - rank)
    if not ranks:
        counts['zero_joins'] += 1
        return
    omega = max(overlaps) - min(overlaps)
    left_phi = profile([len(a['rows']) for a in left])
    right_phi = profile([len(b['rows']) for b in right])
    bound = (1 << omega) * left_phi * right_phi
    assert profile(ranks) <= bound
    counts['nonzero_join_bounds'] += 1
    counts['join_equalities'] += profile(ranks) == bound


def run():
    counts = Counter()
    for variables in range(5):
        family = affine_supports(variables)
        support_ranks = {item['support']:len(item['rows']) for item in family}
        support_ranks[frozenset()] = None
        for a, b in product(family, repeat=2):
            delta = a['support'] ^ b['support']
            if delta not in support_ranks:
                continue
            rank = support_ranks[delta]
            old_ranks = [len(a['rows']), len(b['rows'])]
            assert rank is None or rank <= max(old_ranks)
            for other_rank in range(variables + 1):
                before = old_ranks + [other_rank]
                after = ([] if rank is None else [rank]) + [other_rank]
                assert profile(after) <= profile(before)
                counts['merge_with_retained_rank'] += 1
                counts['spread_increases_but_profile_does_not'] += (
                    max(after)-min(after) > max(before)-min(before))
        for private in range(variables + 1):
            boundary = variables-private
            for item in family:
                fibers = Counter(word & ((1 << boundary)-1) for word in item['support'])
                image = frozenset(word for word, count in fibers.items() if count % 2)
                if image:
                    rank = boundary-(len(image).bit_length()-1)
                    assert rank == len(item['rows'])-private
                    counts['unique_private_projection'] += 1
                else:
                    counts['even_private_projection'] += 1
        if variables <= 3:
            for size in range(1, min(3, len(family))+1):
                for terms in combinations(family, size):
                    ranks = [len(t['rows']) for t in terms]
                    phi = profile(ranks)
                    assert phi >= len(ranks) and phi >= 1 << (max(ranks)-min(ranks))
                    support = frozenset()
                    multiplicity = Counter()
                    for term in terms:
                        support ^= term['support']
                        multiplicity.update(term['support'])
                    total = sum(multiplicity.values())
                    assert phi * (1 << variables) == total * (1 << max(ranks))
                    counts['profile_sampling_lists'] += 1
                    if support:
                        mass = sum(multiplicity[x] for x in support)
                        assert mass*phi >= total
                        counts['profile_hit_bounds'] += 1
                        for hull in [frozenset()] + [f['support'] for f in family]:
                            outside = support-hull
                            if outside:
                                outside_mass = sum(multiplicity[x] for x in outside)
                                assert 2*outside_mass*phi >= total
                                counts['profile_escape_bounds'] += 1
                    for private in range(variables+1):
                        # Equal private dimension is removed from every survivor.
                        output = []
                        for term in terms:
                            mask = (1 << (variables-private))-1
                            fibers = Counter(word & mask for word in term['support'])
                            image = [x for x,count in fibers.items() if count%2]
                            if image:
                                output.append(variables-private-(len(image).bit_length()-1))
                        assert profile(output) <= phi
                        counts['list_private_projection'] += 1
        if variables <= 2:
            lists = [(item,) for item in family] + list(combinations(family, 2))
            for left, right in product(lists, repeat=2):
                join_control(left, right, variables, counts)
        else:
            rng = random.Random(20261127 + variables)
            for _ in range(512):
                left = rng.sample(family, rng.randint(1,6))
                right = rng.sample(family, rng.randint(1,6))
                join_control(left, right, variables, counts)
    names = ('check_affine_profile.py','check_parallel_coset_compiler.py')
    return dict(schema='affine-profile-controls-v1',status='pass',counts=dict(counts),
                sources={name:sha256((HERE/name).read_bytes()).hexdigest() for name in names},
                scope='Exact finite rank, support-mass and probability controls; no factor run or randomized hull implementation.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__ == '__main__':
    main()
