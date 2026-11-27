#!/usr/bin/env python3
"""Exact integer size accounting for the proved prime-sum search.

This computes bounds; it never allocates the represented search tables.
Actual gaps in fixture diagnostics are not inputs to the factor search.
"""
from hashlib import sha256
from decimal import Decimal, localcontext
import argparse
import json
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ceil_sqrt(x):
    return 0 if x == 0 else 1 + isqrt(x - 1)


def ceil_log2(x):
    if x < 1:
        raise ValueError('Positive integer required')
    return (x - 1).bit_length()


def public_gap_window(N, gap_upper):
    """A supplied upper bound D<=gap_upper gives a guaranteed sum interval."""
    if type(N) is not int or N < 1 or type(gap_upper) is not int or gap_upper < 0:
        raise ValueError('Positive N and nonnegative integer gap bound required')
    lower = ceil_sqrt(4*N)
    upper = isqrt(4*N + gap_upper*gap_upper)
    width = max(0, upper-lower+1)
    return {'lower': lower, 'upper': upper, 'width': width,
            'baby_size': ceil_sqrt(width)}


def bit_gap_bound(bits, gap_bits):
    """Uniform bound for bitlength(N)=bits and D<2**gap_bits.

    If S=p+q and L=ceil(sqrt(4N)), then
      2L(S-L) <= (S-L)(S+L) <= D^2.
    Consequently the integer calculation below bounds S-L uniformly.
    """
    if any(type(x) is not int for x in (bits, gap_bits)) or not 1 <= gap_bits <= bits <= 16384:
        raise ValueError('Require 1 <= gap_bits <= bits <= 16384')
    lower_N = 1 << (bits-1)
    lower_L = ceil_sqrt(4*lower_N)
    gap_upper = (1 << gap_bits)-1
    Y_bound = gap_upper*gap_upper // (2*lower_L)
    width = Y_bound+1
    baby = ceil_sqrt(width)
    return {'input_bits': bits, 'gap_bits_upper': gap_bits,
            'sum_offset_upper_is_zero': Y_bound == 0,
            'window_upper_ceil_log2': ceil_log2(width),
            'baby_upper_ceil_log2': ceil_log2(baby),
            'leading_window_exponent': max(0, 2*gap_bits-bits/2),
            'leading_baby_exponent': max(0, gap_bits-bits/4),
            'fifth_root_exponent_upper': [bits, 5],
            'scope': 'upper bounds on list dimensions; polynomial bit factors and doubling constants separate'}


def checks():
    identities = bound_cases = 0
    for p in range(1, 80):
        for q in range(p, 80):
            N, D, S = p*q, q-p, p+q
            L = ceil_sqrt(4*N)
            assert S*S-4*N == D*D
            assert 0 <= S-L and 2*L*(S-L) <= D*D
            fourth = isqrt(isqrt(N))
            assert fourth**4 <= N < (fourth+1)**4
            if p % 2 and q % 2:
                mean = S//2
                assert mean >= ceil_sqrt(N) and mean*mean-N == (D//2)**2
            exact = public_gap_window(N, D)
            assert exact['upper'] == S and exact['width'] == S-L+1
            for extra in (0, 1, 5, 31):
                plan = public_gap_window(N, D+extra)
                assert plan['lower'] <= S <= plan['upper']
                assert plan['baby_size']**2 >= plan['width']
                bound_cases += 1
            if D:
                b, g = N.bit_length(), D.bit_length()
                model = bit_gap_bound(b, g)
                assert S-L+1 <= 1 << model['window_upper_ceil_log2']
                assert ceil_sqrt(S-L+1) <= 1 << model['baby_upper_ceil_log2']
                if model['sum_offset_upper_is_zero']:
                    assert S == L
            identities += 1
    assert bit_gap_bound(2048, 500)['sum_offset_upper_is_zero']
    assert bit_gap_bound(4096, 500)['sum_offset_upper_is_zero']
    return {'all_passed': True, 'integer_product_identities': identities,
            'gap_bound_windows': bound_cases, 'large_500_bit_gap_implications': 2}


def report():
    scenarios = [(2048, 500), (2048, 700), (2048, 1000),
                 (4096, 500), (4096, 1100), (4096, 1400)]
    diagnostics = []
    for name in ('orders-inputs.json', 'weighted-close-inputs.json'):
        raw = (HERE/'fixtures'/name).read_bytes()
        fixture = json.loads(raw)
        for model in fixture['models']:
            p, q = sorted(model['diagnostic_factors'])
            N, D, S = model['N'], q-p, p+q
            plan = public_gap_window(N, D)
            Y = S-plan['lower']
            assert plan['width'] == Y+1
            fourth = isqrt(isqrt(N))
            assert fourth**4 <= N < (fourth+1)**4
            with localcontext() as ctx:
                ctx.prec = 25
                ratio = format(Decimal(D)/Decimal(fourth), '.12E')
            diagnostics.append({
                'fixture': name, 'fixture_sha256': sha256(raw).hexdigest(),
                'input_bits': N.bit_length(), 'actual_gap_bits': D.bit_length(),
                'actual_sum_offset_bits': Y.bit_length(),
                'D_over_floor_fourth_root_approx': ratio,
                'fermat_candidates_through_true_pair': S//2-ceil_sqrt(N)+1,
                'balanced_baby_size_for_minimal_window': plan['baby_size'],
                'balanced_baby_ceil_log2_for_minimal_window': ceil_log2(plan['baby_size']),
                'factor_use': 'known factors only for diagnostic cost calculation',
                'search_executed': False})
    return {'checks': checks(), 'bit_scenarios': [bit_gap_bound(*s) for s in scenarios],
            'fixture_diagnostics': diagnostics,
            'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = report()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
