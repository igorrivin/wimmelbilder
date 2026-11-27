#!/usr/bin/env python3
"""Construct explicitly close, certified diagnostic semiprimes.

Reuse the first prime p and its certified large prime divisor F from each
orders-inputs model. Scan q=p+2*k*F in increasing k, capped at 10,000. FLINT's
probable-prime test is only a construction filter. Every selected q has an
independently checkable Pocklington certificate using the already proved F.

These intentionally close factors are not a random semiprime sample. The
factors and exact sum offsets are diagnostics, never inputs to public search.
"""

from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
from time import perf_counter

from order_stream import integer_digest, native_type, verify_fixture_certificates

HERE = Path(__file__).resolve().parent
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
MAX_K = 10_000


def construct_model(model, max_k, scalar_type):
    bits = model['bits']
    if bits not in (2048, 4096):
        raise ValueError('Only the declared 2048/4096-bit fixture models are supported')
    p = model['diagnostic_factors'][0]
    certificates = model['prime_certificates']
    pc = next(c for c in certificates if c['prime'] == p)
    if pc['kind'] != 'large_prime_divisor':
        raise ValueError('The inherited first prime must have a large-divisor certificate')
    F = pc['certified_divisor']
    fc = next(c for c in certificates if c['prime'] == F)
    if fc['kind'] != 'power_two':
        raise ValueError('The inherited large divisor must have the supplied Proth certificate')
    assert p == F * pc['cofactor'] + 1 and F*F > p
    rows = []
    started = perf_counter()
    screened = probable = proof_powers = 0
    selected = None
    reason = 'candidate_cap'
    for k in range(1, max_k + 1):
        q = p + 2*k*F
        N = p*q
        row = dict(k=k, candidate_sha256=integer_digest(q))
        rows.append(row)
        if N.bit_length() != bits:
            row.update(status='resource_limit', reason='requested_product_bits')
            reason = row['reason']
            break
        if F*F <= q:
            row.update(status='resource_limit', reason='Pocklington_divisor_size')
            reason = row['reason']
            break
        screened += 1
        passed_screen = bool(scalar_type(q).is_probable_prime())
        row['probable_prime_screen'] = passed_screen
        if not passed_screen:
            row['status'] = 'screen_rejected'
            continue
        probable += 1
        cofactor = pc['cofactor'] + 2*k
        assert q == F*cofactor + 1
        attempts = []
        row['Pocklington_bases'] = attempts
        for base in BASES:
            full = int(pow(scalar_type(base), scalar_type(q-1), scalar_type(q)))
            residue = int(pow(scalar_type(base), scalar_type(cofactor), scalar_type(q)))
            proof_powers += 2
            divisor = gcd(residue-1, q)
            attempts.append(dict(base=base, fermat_is_one=(full == 1), reduced_power_gcd=divisor))
            if full == 1 and divisor == 1:
                cert = dict(kind='large_prime_divisor', prime=q,
                            certified_divisor=F, cofactor=cofactor, base=base)
                root = isqrt(4*N)
                ceil_root = root + (root*root != 4*N)
                S = p+q
                offset = S-ceil_root
                assert offset >= 0 and S*S-4*N == (q-p)**2
                selected = dict(
                    bits=bits, N=N, diagnostic_factors=[p, q],
                    prime_certificates=[deepcopy(fc), deepcopy(pc), cert],
                    factors_are_diagnostic_only=True,
                    construction='First certified prime q=p+2*k*F in the declared capped scan; intentionally close factors.',
                    construction_diagnostics=dict(
                        k=k, inherited_large_prime_divisor=F, gap=q-p,
                        factor_bits=[p.bit_length(), q.bit_length()],
                        sum=S, ceil_sqrt_4N=ceil_root, sum_offset=offset,
                        Pocklington_F_squared_exceeds_q=(F*F > q),
                        public_search_inputs='N only; these factors and offsets are diagnostics'))
                row['status'] = 'selected_certified'
                break
        if selected is not None:
            break
        row['status'] = 'screen_passed_certificate_not_found'
    search = dict(
        requested_bits=bits, status='selected_certified' if selected else 'resource_limit',
        inherited_prime=p, inherited_large_prime_divisor=F,
        candidate_formula='q = p + 2*k*F', k_range=[1, max_k],
        visited_k=[r['k'] for r in rows], candidates_visited=len(rows),
        probable_prime_screens=screened, screens_passed=probable,
        certificate_modular_powers=proof_powers, declared_certificate_bases=list(BASES),
        scan_records=rows, elapsed_construction_seconds=perf_counter()-started)
    if selected:
        search['selected_k'] = selected['construction_diagnostics']['k']
    else:
        search['reason'] = reason
    return selected, search


def build(input_path, max_k):
    if type(max_k) is not int or not 1 <= max_k <= MAX_K:
        raise ValueError('max_k must lie in 1..10000')
    scalar_type, backend = native_type(required=True)
    raw = input_path.read_bytes()
    inherited = json.loads(raw)
    if [m['bits'] for m in inherited['models']] != [2048, 4096]:
        raise ValueError('Expected the declared 2048/4096-bit source models, in order')
    source_verification = verify_fixture_certificates(inherited)
    models, searches = [], []
    for prior in inherited['models']:
        model, search = construct_model(prior, max_k, scalar_type)
        searches.append(search)
        if model is not None:
            models.append(model)
    fixture = dict(
        schema='weighted-close-inputs-v1',
        all_requested_models_certified=(len(models) == 2),
        provenance=dict(
            input_fixture='code/fixtures/orders-inputs.json',
            input_fixture_sha256=sha256(raw).hexdigest(),
            generator='code/build_weighted_close_fixtures.py',
            generator_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
            construction_backend=backend,
            screening='FLINT probable-prime screening is construction-only; final primality follows from verified Proth/Pocklington certificates',
            rule='First increasing k passing the declared screen and certificate checks; all visited k retained',
            scope='Constructed close-factor diagnostic fixtures, not a random semiprime sample or a success-frequency experiment'),
        source_certificate_verification=source_verification,
        models=models, searches=searches)
    # The existing verifier uses no probable-prime result: it checks the full
    # inherited Proth/Pocklington chain and the new q certificate directly.
    fixture['certificate_verification'] = verify_fixture_certificates(fixture)
    return fixture


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=HERE/'fixtures/orders-inputs.json')
    parser.add_argument('--output', type=Path, default=HERE/'fixtures/weighted-close-inputs.json')
    parser.add_argument('--max-k', type=int, default=MAX_K)
    args = parser.parse_args()
    result = build(args.input, args.max_k)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(
        all_requested_models_certified=result['all_requested_models_certified'],
        searches=[dict(bits=r['requested_bits'], status=r['status'],
                       candidates=r['candidates_visited'], selected_k=r.get('selected_k'))
                  for r in result['searches']],
        sum_offsets=[dict(bits=m['bits'], offset=m['construction_diagnostics']['sum_offset'])
                     for m in result['models']],
        certificate_verification=result['certificate_verification']), sort_keys=True))
    if not result['all_requested_models_certified']:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
