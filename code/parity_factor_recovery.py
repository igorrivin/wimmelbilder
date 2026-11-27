#!/usr/bin/env python3
"""Recover a proper factor using a supplied, charged parity evaluator.

The evaluator counts proper ordered factor pairs satisfying at most two
unary pins on the first factor. On the distinct-semiprime promise, one bit
isolates a unique pair. This module supplies no efficient parity evaluator. Its own
bounded checks use explicitly charged literal enumeration as the reference.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path


def recover_with_parity(N, parity_query):
    """Use at most 2*bitlength(N)-1 queries, and verify the returned divisor.

    Callback: parity_query({bit_index: value}) returns a dict with status
    'complete', value_mod2 in {0,1}, and optional work accounting. Any other
    status is returned as oracle_inconclusive; it is never treated as zero.
    Neither primality nor the two-solution promise is tested here.
    """
    if type(N) is not int or N < 4:
        raise ValueError('N must be an integer at least four')
    if not callable(parity_query):
        raise ValueError('parity_query must be callable')
    width = N.bit_length()
    queries = []

    def ask(pins, phase):
        result = parity_query(dict(pins))
        if not isinstance(result, dict) or not isinstance(result.get('status'), str):
            raise ValueError('the evaluator must return a status dictionary')
        record = dict(phase=phase, pins=sorted(pins.items()), status=result['status'])
        if 'work' in result:
            record['work'] = result['work']
        if result['status'] != 'complete':
            if 'reason' in result:
                record['reason'] = result['reason']
            queries.append(record)
            return None
        value = result.get('value_mod2')
        if type(value) is not int or value not in (0, 1):
            raise ValueError('a completed parity must be integer zero or one')
        record['value_mod2'] = value
        queries.append(record)
        return value

    def finish(status, **extra):
        assert len(queries) <= 2*width-1
        assert all(len(query['pins']) <= 2 for query in queries)
        return dict(N=N, status=status, width=width,
                    query_bound=2*width-1, query_count=len(queries),
                    maximum_pins_per_query=max((len(q['pins']) for q in queries), default=0),
                    queries=queries, **extra)

    isolated = None
    for bit in range(width):
        value = ask({bit: 1}, 'isolation')
        if value is None:
            return finish('oracle_inconclusive')
        if value == 1:
            isolated = bit
            break
    if isolated is None:
        return finish('no_isolating_bit')

    bits = {isolated: 1}
    for bit in reversed(range(width)):
        if bit == isolated:
            continue
        value = ask({isolated: 1, bit: 1}, 'recovery')
        if value is None:
            return finish('oracle_inconclusive', isolated_bit=isolated)
        bits[bit] = value
    divisor = sum(value << bit for bit, value in bits.items())
    if 1 < divisor < N and N % divisor == 0:
        return finish('factor', isolated_bit=isolated,
                      divisor=divisor, partner=N//divisor)
    return finish('verification_failed', isolated_bit=isolated, candidate=divisor)


def literal_parity_query(N, pins):
    """Small reference only: enumerate every possible proper first factor."""
    if N > 4096:
        return dict(status='resource_limit', reason='literal_reference_modulus')
    parity = 0
    divisibility_tests = pin_tests = 0
    for divisor in range(2, N):
        divisibility_tests += 1
        if N % divisor:
            continue
        matches = True
        for bit, value in pins.items():
            pin_tests += 1
            if ((divisor >> bit) & 1) != value:
                matches = False
                break
        parity ^= int(matches)
    return dict(status='complete', value_mod2=parity,
                work=dict(divisibility_tests=divisibility_tests, pin_tests=pin_tests))


def checks():
    records = []
    for N in (15, 21, 35, 77, 143, 221, 323, 437):
        result = recover_with_parity(N, lambda pins: literal_parity_query(N, pins))
        assert result['status'] == 'factor'
        assert result['divisor']*result['partner'] == N
        assert result['query_count'] <= result['query_bound']
        records.append(result)

    zero = recover_with_parity(77, lambda pins: dict(status='complete', value_mod2=0))
    assert zero['status'] == 'no_isolating_bit'
    capped = recover_with_parity(77, lambda pins: dict(status='resource_limit', reason='control'))
    assert capped['status'] == 'oracle_inconclusive' and capped['query_count'] == 1
    wrong = recover_with_parity(77, lambda pins: dict(status='complete', value_mod2=1))
    assert wrong['status'] == 'verification_failed'

    # All single flipped answers of one exact transcript: errors can change
    # subsequent queries, but the arithmetic readout cannot accept a nonfactor.
    noisy = []
    baseline = recover_with_parity(77, lambda pins: literal_parity_query(77, pins))
    for flip in range(1, baseline['query_count']+1):
        calls = [0]

        def query(pins):
            result = literal_parity_query(77, pins)
            calls[0] += 1
            if calls[0] == flip:
                result = dict(result, value_mod2=1-result['value_mod2'])
            return result

        result = recover_with_parity(77, query)
        if result['status'] == 'factor':
            assert 1 < result['divisor'] < 77 and 77 % result['divisor'] == 0
        noisy.append(dict(flipped_call=flip, result=result))
    return dict(schema='parity-factor-recovery-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                records=records, inconclusive=capped, all_zero=zero,
                wrong_readout=wrong, single_flip_controls=noisy,
                scope='Literal reference counts are charged and limited to small N; '
                      'no efficient general parity evaluator is supplied.',
                summary=dict(exact_factor_controls=len(records),
                             single_flip_controls=len(noisy),
                             completed_query_counts=[r['query_count'] for r in records]))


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
