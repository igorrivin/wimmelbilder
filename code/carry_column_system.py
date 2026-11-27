#!/usr/bin/env python3
"""Stream an exact quadratic multiplication system with binary column carries.

All variables have Boolean domains. The coefficient modulus enforces exact
bounded column sums; it is separate from the modulus of a solution count.
No solver or general factorization claim is supplied by this compiler.
"""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from time import perf_counter


def make_plan(N, alpha, beta, *, max_input_bits=8192, max_terms=64000000):
    if any(type(v) is not int for v in (N, alpha, beta, max_input_bits, max_terms)):
        raise ValueError('integer parameters required')
    if N < 3 or N % 2 == 0 or min(alpha, beta) < 2:
        raise ValueError('odd N and factor lengths at least two required')
    if min(max_input_bits, max_terms) < 0:
        raise ValueError('caps must be nonnegative')
    n = N.bit_length()
    if alpha+beta not in (n, n+1):
        raise ValueError('factor lengths must sum to n or n+1')
    if n > max_input_bits:
        return dict(status='resource_limit', reason='input_bits')
    columns = alpha+beta
    width = (min(alpha, beta)-1).bit_length()
    C = (1 << width)-1
    modulus = 2*(C+1)
    variables = columns+(columns-1)*width
    terms = alpha*beta+2*(columns-1)*width+N.bit_count()
    result = dict(N=N, alpha=alpha, beta=beta, input_bits=n,
                  columns=columns, carry_bits=width, carry_max=C,
                  coefficient_modulus=modulus, variables=variables,
                  term_count=terms, product_terms=alpha*beta,
                  maximum_column_terms=min(alpha, beta)+2*width+1,
                  pins=[[0, 1], [alpha-1, 1], [alpha, 1], [columns-1, 1]],
                  max_input_bits=max_input_bits, max_terms=max_terms,
                  variable_domain='Boolean; not all residues of the coefficient ring')
    if terms > max_terms:
        return dict(result, status='resource_limit', reason='terms')
    return dict(result, status='ready')


def carry_variable(plan, column, bit):
    return plan['columns']+(column-1)*plan['carry_bits']+bit


def column_equations(plan):
    """Yield explicit (coefficient, monomial-variable-list) rows one at a time."""
    if plan['status'] != 'ready':
        raise ValueError('a completed construction plan is required')
    alpha, beta = plan['alpha'], plan['beta']
    L, width, modulus = plan['columns'], plan['carry_bits'], plan['coefficient_modulus']
    for k in range(L):
        row = []
        for i in range(max(0, k-beta+1), min(alpha-1, k)+1):
            row.append((1, (i, alpha+k-i)))
        if k:
            row.extend((1 << t, (carry_variable(plan, k, t),)) for t in range(width))
        if k+1 < L:
            row.extend(((-(2 << t)) % modulus, (carry_variable(plan, k+1, t),))
                       for t in range(width))
        if (plan['N'] >> k) & 1:
            row.append((modulus-1, ()))
        yield row


def assignment_from_pair(plan, x, y):
    """Diagnostic construction of the unique ordinary multiplication carries."""
    alpha, beta = plan['alpha'], plan['beta']
    if not (0 <= x < 1 << alpha and 0 <= y < 1 << beta):
        raise ValueError('pair outside declared bit lengths')
    bits = [(x >> i) & 1 for i in range(alpha)]+[(y >> j) & 1 for j in range(beta)]
    carry = 0
    for k in range(plan['columns']):
        total = carry+sum(bits[i]*bits[alpha+k-i]
                          for i in range(max(0, k-beta+1), min(alpha-1, k)+1))
        carry = total//2
        assert carry <= min(alpha, beta)-1 <= plan['carry_max']
        if k+1 < plan['columns']:
            bits.extend((carry >> t) & 1 for t in range(plan['carry_bits']))
    assert carry == 0 and len(bits) == plan['variables']
    return bits


def row_value(row, bits, modulus):
    total = 0
    for coefficient, monomial in row:
        value = coefficient
        for variable in monomial:
            value *= bits[variable]
        total += value
    return total % modulus


def stream_certificate(plan, diagnostic_assignments=()):
    """Hash all acquired coefficients with only one column table retained."""
    h = sha256()
    count = maximum = 0
    violations = [0]*len(diagnostic_assignments)
    start = perf_counter()
    for row in column_equations(plan):
        h.update(json.dumps(row, separators=(',', ':')).encode()+b'\n')
        count += len(row)
        maximum = max(maximum, len(row))
        for j, bits in enumerate(diagnostic_assignments):
            violations[j] += bool(row_value(row, bits, plan['coefficient_modulus']))
    assert count == plan['term_count']
    assert maximum <= plan['maximum_column_terms']
    return dict(equation_sha256=h.hexdigest(), acquired_terms=count,
                maximum_live_column_terms=maximum, diagnostic_violated_columns=violations,
                seconds=perf_counter()-start,
                scope='Complete streamed coefficient acquisition; no solution search.')


def checks():
    records = []
    assignments = 0
    for N, alpha, beta in ((15, 2, 3), (21, 2, 3), (35, 3, 3), (77, 3, 4)):
        plan = make_plan(N, alpha, beta)
        rows = list(column_equations(plan))
        accepted, expected = [], []
        for x in range((1 << (alpha-1))+1, 1 << alpha, 2):
            for y in range((1 << (beta-1))+1, 1 << beta, 2):
                if x*y == N:
                    expected.append([x, y])
                for carries in product(range(plan['carry_max']+1), repeat=plan['columns']-1):
                    assignments += 1
                    bits = [(x >> i) & 1 for i in range(alpha)]
                    bits += [(y >> i) & 1 for i in range(beta)]
                    bits += [(c >> t) & 1 for c in carries for t in range(plan['carry_bits'])]
                    if all(row_value(row, bits, plan['coefficient_modulus']) == 0 for row in rows):
                        assert bits == assignment_from_pair(plan, x, y)
                        accepted.append([x, y])
        assert accepted == expected
        records.append(dict(plan=plan, exact_pairs=accepted, stream=stream_certificate(plan)))
    caps = [make_plan(77, 3, 4, max_input_bits=6), make_plan(77, 3, 4, max_terms=1)]
    assert all(r['status']=='resource_limit' for r in caps)
    return dict(all_passed=True, small_records=records, cap_records=caps,
                summary=dict(exhaustive_carry_assignments=assignments, models=len(records), caps=len(caps)))


def large_streams():
    fixture = Path(__file__).with_name('fixtures')/'orders-inputs.json'
    models = json.loads(fixture.read_text())['models']
    records = []
    for model in models:
        N = int(model['N'])
        n = N.bit_length()
        alpha, beta = n//2, n-n//2
        plan = make_plan(N, alpha, beta)
        # Diagnostics only: neither the plan nor its coefficients use factors.
        p, q = map(int, model['diagnostic_factors'])
        assert p*q == N and p.bit_length() == alpha and q.bit_length() == beta
        witness = assignment_from_pair(plan, p, q)
        perturbation = assignment_from_pair(plan, p ^ 2, q)
        stream = stream_certificate(plan, [witness, perturbation])
        assert stream['diagnostic_violated_columns'][0] == 0
        assert stream['diagnostic_violated_columns'][1] > 0
        assert all(witness[v] == value for v, value in plan['pins'])
        records.append(dict(plan=plan, stream=stream,
                            diagnostics='Existing certified factors verify the acquired equations only; '
                                        'the second assignment flips bit one of the first factor.'))
    return dict(all_passed=True, fixture_sha256=sha256(fixture.read_bytes()).hexdigest(),
                records=records,
                summary=dict(actual_input_bits=[r['plan']['input_bits'] for r in records],
                             acquired_terms=[r['stream']['acquired_terms'] for r in records],
                             variables=[r['plan']['variables'] for r in records]),
                scope='Actual large-input coefficient streams with diagnostic assignment checks, '
                      'not factorization runs or counting experiments.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['checks', 'large'])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks() if args.mode == 'checks' else large_streams()
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
