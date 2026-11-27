#!/usr/bin/env python3
"""Public linear splits of an explicit affine Boolean candidate cover.

Probability statements assume fresh uniform source words. Fixed PRNG seeds
are reproducible controls, not a proof about an ideal random-bit source.
This module samples directions; it does not refute branches or find factors.
"""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
from time import perf_counter


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def dot(a, b):
    return (a & b).bit_count() & 1


def sample_direction(width, offset, basis, word_source, *, max_raw_draws=8,
                     max_width=8192, max_rank=8192, max_bit_work=250000000):
    """Reject precisely the ambient forms constant on offset+span(basis).

    The returned mask defines w.x; its offset value is reported separately.
    The complete independent basis is validated before drawing. All arithmetic
    accounting concerns logical bits, not Python object storage or RSS.
    """
    for name, value in dict(width=width, offset=offset, max_raw_draws=max_raw_draws,
                            max_width=max_width, max_rank=max_rank,
                            max_bit_work=max_bit_work).items():
        integer(value, name)
    if not isinstance(basis, (list, tuple)):
        raise ValueError('basis must be an explicit sequence')
    work = dict(input_bit_reads=0, basis_xors=0, basis_xor_bits=0,
                random_words=0, random_bits=0, dot_products=0,
                dot_bit_work_bound=0, restriction_encoding_bit_work_bound=0,
                charged_bit_work=0)
    out = dict(width=width, rank=len(basis), work=work, draws=[],
               caps=dict(max_raw_draws=max_raw_draws, max_width=max_width,
                         max_rank=max_rank, max_bit_work=max_bit_work))
    if width > max_width or len(basis) > max_rank:
        return dict(out, status='resource_limit', reason='shape')
    if offset.bit_length() > width:
        raise ValueError('offset outside ambient width')

    def charge(amount):
        if work['charged_bit_work']+amount > max_bit_work:
            return False
        work['charged_bit_work'] += amount
        return True

    if not charge(width*(len(basis)+1)):
        return dict(out, status='resource_limit', reason='validation_bit_work')
    work['input_bit_reads'] = width*(len(basis)+1)
    rows = {}
    for original in basis:
        integer(original, 'basis vector', 1)
        if original.bit_length() > width:
            raise ValueError('basis vector outside ambient width')
        row = original
        while row:
            pivot = row.bit_length()-1
            if pivot not in rows:
                rows[pivot] = row
                break
            if not charge(width):
                return dict(out, status='resource_limit', reason='validation_bit_work')
            row ^= rows[pivot]
            work['basis_xors'] += 1
            work['basis_xor_bits'] += width
        if not row:
            raise ValueError('basis vectors must be linearly independent')
    out['logical_basis_bits_bound'] = width*len(basis)
    out['logical_vector_and_draw_bits_bound'] = (
        2*width*len(basis)+8*width+len(basis)+max_raw_draws*(width+len(basis)+2))
    out['logical_index_bits_bound'] = (
        4*(len(basis)+max_raw_draws+1)*max(1, width.bit_length(), max_raw_draws.bit_length()))
    if not basis:
        return dict(out, status='no_direction', reason='point_cover')
    for _ in range(max_raw_draws):
        # Charge the whole draw before requesting it, including the ambient
        # word, all basis dot products and construction of its restriction.
        draw_bound = width*(3*len(basis)+4)+len(basis)*(len(basis)+1)
        if not charge(draw_bound):
            return dict(out, status='resource_limit', reason='sampling_bit_work')
        word = word_source(width)
        integer(word, 'source word')
        if word.bit_length() > width:
            raise ValueError('source word outside ambient width')
        work['random_words'] += 1
        work['random_bits'] += width
        values = [dot(word, vector) for vector in basis]
        restriction = sum(value << i for i, value in enumerate(values))
        work['dot_products'] += len(basis)+1
        work['dot_bit_work_bound'] += 3*width*(len(basis)+1)
        work['restriction_encoding_bit_work_bound'] += len(basis)*(len(basis)+1)
        record = dict(mask_hex=hex(word), restriction_hex=hex(restriction),
                      offset_value=dot(word, offset), accepted=bool(restriction))
        out['draws'].append(record)
        if restriction:
            return dict(out, status='sampled', mask=word,
                        restriction=restriction, offset_value=record['offset_value'])
    return dict(out, status='resource_limit', reason='raw_draws')


def span(basis):
    values = [0]
    for vector in basis:
        values += [x ^ vector for x in values]
    return values


def checks():
    # Exhaustive laws on declared non-coordinate and coordinate subspaces.
    models = [(2, 0, [1, 2]), (3, 1, [3, 6]), (4, 5, [3, 5, 8]),
              (5, 17, [3, 12]), (5, 0, [1, 2, 4, 8, 16])]
    records, pair_checks, source_words = [], 0, 0
    for width, offset, basis in models:
        fibers = Counter()
        for word in range(1 << width):
            result = sample_direction(width, offset, basis, lambda _: word, max_raw_draws=1)
            source_words += 1
            if result['status'] == 'sampled':
                fibers[result['restriction']] += 1
            else:
                assert result['reason'] == 'raw_draws'
        r = len(basis)
        assert set(fibers) == set(range(1, 1 << r))
        assert set(fibers.values()) == {1 << (width-r)}
        for difference in span(basis)[1:]:
            favorable = sum(not dot(word, difference) and any(dot(word, v) for v in basis)
                            for word in range(1 << width))
            assert favorable == ((1 << (r-1))-1)*(1 << (width-r))
            assert 3*favorable >= sum(fibers.values())
            assert 4*favorable >= 1 << width
            pair_checks += 1
        records.append(dict(width=width, offset=offset, basis=basis,
                            accepted_ambient_words=sum(fibers.values()),
                            equal_fiber_size=1 << (width-r),
                            distinct_nonconstant_restrictions=len(fibers)))
    # Exact stopped-source distribution, including caps, on a two-dimensional
    # quotient in a three-dimensional ambient space. No sampling estimator.
    stopped = []
    for limit in (1, 2, 3):
        distribution, failures = Counter(), 0
        for words in product(range(8), repeat=limit):
            source = iter(words)
            result = sample_direction(3, 1, [3, 6], lambda _: next(source), max_raw_draws=limit)
            if result['status'] == 'sampled':
                distribution[result['restriction']] += 1
            else:
                failures += 1
        assert failures == 2**limit
        assert len(set(distribution.values())) == 1
        stopped.append(dict(raw_draw_cap=limit, failures=failures,
                            raw_streams=8**limit, accepted_restriction_counts=dict(distribution)))
    caps = [sample_direction(3, 0, [1, 2], lambda _: 0, max_raw_draws=0),
            sample_direction(3, 0, [1, 2], lambda _: 0, max_raw_draws=2),
            sample_direction(3, 0, [1, 2], lambda _: 1, max_width=2),
            sample_direction(3, 0, [1, 2], lambda _: 1, max_bit_work=0),
            sample_direction(3, 0, [1, 2], lambda _: 1, max_bit_work=9)]
    assert all(r['status'] == 'resource_limit' and 'mask' not in r for r in caps)
    assert sample_direction(3, 0, [], lambda _: 1)['status'] == 'no_direction'
    malformed = 0
    for width, offset, basis in [(3, 8, [1]), (3, 0, [1, 1]), (3, 0, [1, 2, 3]), (3, 0, [8])]:
        try:
            sample_direction(width, offset, basis, lambda _: 1)
        except ValueError:
            malformed += 1
        else:
            raise AssertionError('malformed basis accepted')
    return dict(schema='affine-direction-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                models=records, stopped_sources=stopped, resource_controls=caps,
                summary=dict(source_words=source_words, nonzero_difference_checks=pair_checks,
                             stopped_source_streams=sum(x['raw_streams'] for x in stopped),
                             resource_controls=len(caps), malformed_controls=malformed))


def large(fixture):
    data = json.loads(fixture.read_text())
    records = []
    for model in data['models']:
        N, width = model['N'], model['bits']
        assert N.bit_length() == width and N % 2
        # Public cover of all odd width-bit words, including leading zeroes.
        # It contains both factors; it is not itself the solution set.
        basis, offset = [1 << i for i in range(1, width)], 1
        for seed in (0, 1):
            rng = random.Random(seed)
            for draw in range(2):
                started = perf_counter()
                result = sample_direction(width, offset, basis, rng.getrandbits, max_raw_draws=1)
                elapsed = perf_counter()-started
                assert result['status'] == 'sampled'
                # Factors are used only AFTER the public direction was drawn.
                p, q = model['diagnostic_factors']
                assert p*q == N and p != q and p % 2 and q % 2
                diagnostic = dict(factor_values=[dot(result['mask'], p), dot(result['mask'], q)],
                                  same_half=dot(result['mask'], p ^ q) == 0,
                                  use='Post-sampling diagnostic only; no refutation or factor search.')
                records.append(dict(input_bits=width, N_sha256=sha256(str(N).encode()).hexdigest(),
                                    seed=seed, paired_draw=draw, result=result,
                                    elapsed_seconds=elapsed,
                                    timing_scope='Public basis validation and one capped direction draw.',
                                    diagnostic=diagnostic))
    return dict(schema='affine-direction-large-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                fixture_sha256=sha256(fixture.read_bytes()).hexdigest(),
                scope='Actual 2048/4096-bit public direction sampling only; no algebraic refutation or factoring run.',
                declared_seeds=[0, 1], paired_draws_per_seed=2, records=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['checks', 'large'])
    parser.add_argument('--fixture', type=Path, default=Path(__file__).parent/'fixtures/orders-inputs.json')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = checks() if args.command == 'checks' else large(args.fixture)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(result.get('summary', {'records': len(result.get('records', [])), 'all_passed': True})))


if __name__ == '__main__':
    main()
