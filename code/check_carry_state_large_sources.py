#!/usr/bin/env python3
"""Bounded independent checks of the recorded large sparse-source traversals.

This does not rerun either full stream or independently certify its full
stream digest/timing. It binds the recorded data, checks exact size/cap
relations, verifies actual first/last anchors, and checks sparse algebra
at a fixed family of public boundary/interior coordinates.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

import carry_state_source as source


HERE = Path(__file__).resolve().parent


def binding(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def sxor(*polys):
    counter = Counter(m for poly in polys for m in poly)
    return tuple(sorted(m for m, count in counter.items() if count % 2))


def smul(a, b):
    return sxor([tuple(sorted(set(x) | set(y))) for x in a for y in b])


def expected_carry_row(N, alpha, beta, j, i):
    one, zero = ((),), ()
    def state(row, column):
        if row == 0:
            return zero
        if row == beta:
            return one if N >> (beta + column) & 1 else zero
        return ((alpha * row + column,),)
    A = state(j, i)
    digit = one if N >> j & 1 else zero
    S = digit if i == 0 else state(j + 1, i - 1)
    L = sxor(digit, state(j, 0))
    if i + 1 < alpha:
        tail = sxor(state(j + 1, i), state(j, i + 1))
        next_a = ((i + 1,),)
    else:
        tail, next_a = state(j + 1, alpha - 1), zero
    ai = ((i,),)
    # Direct recurrence coefficient, independently expanded with sparse sets.
    C = sxor(next_a, smul(ai, sxor(one, A, S)))
    t = sxor(tail, smul(A, sxor(one, S)))
    polynomial = sxor(smul(L, C), t)
    witness = dict(L=L, u0=A, v0=S, ell0=sxor(tail, A),
                   u1=sxor(A, ai), v1=sxor(S, ai), ell1=sxor(tail, A, next_a))
    q0 = sxor(smul(witness['u0'], witness['v0']), witness['ell0'])
    q1 = sxor(smul(witness['u1'], witness['v1']), witness['ell1'])
    assert polynomial == sxor(smul(sxor(one, L), q0), smul(L, q1))
    assert len(polynomial) <= 12 and all(len(monomial) <= 3 for monomial in polynomial)
    assert all(0 <= k < alpha * beta for poly in [polynomial] + list(witness.values())
               for monomial in poly for k in monomial)
    return dict(kind='carry', row=j, column=i, polynomial=polynomial, witness=witness)


def encoded(row):
    return (json.dumps(row, sort_keys=True, separators=(',', ':')) + '\n').encode()


def audit():
    declaration_path = HERE / 'results/carry-state-large-declaration.json'
    result_path = HERE / 'results/carry-state-large-sources.json'
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert declared['schema'] == 'carry-state-large-source-v1-declaration'
    assert saved['schema'] == 'carry-state-large-source-v1' and saved['declaration'] == declared
    assert saved['all_completed'] is True and len(saved['records']) == declared['traversals'] == 2
    inputs_path = HERE.parent / declared['input_path']
    inputs_binding = binding(inputs_path)
    assert inputs_binding['sha256'] == declared['input_sha256']
    assert inputs_binding['bytes'] == declared['input_file_bytes']
    old_inputs = json.loads(inputs_path.read_text())
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    assert declared['large_algebra_replay'] is False and declared['factor_diagnostics'] is False
    records = []
    for index, (plan, recorded) in enumerate(zip(declared['inputs'], saved['records'])):
        old = old_inputs['records'][index]['plan']
        N, alpha, beta = (plan[key] for key in ('N', 'alpha', 'beta'))
        assert (N, alpha, beta) == tuple(old[key] for key in ('N', 'alpha', 'beta'))
        assert N.bit_length() == plan['input_bits'] == (2048, 4096)[index]
        assert N % 2 and alpha == beta == plan['input_bits'] // 2
        V = alpha * beta
        assert V == plan['variables'] == recorded['variables']
        assert plan['expected_rows'] == recorded['rows_hashed'] == V + 3
        assert plan['expected_carry_rows'] == V
        assert recorded['status'] == 'complete'
        assert recorded['kind_counts'] == dict(carry=V, odd_a=1, leading_a=1, leading_b=1)
        assert recorded['maximum_variable_index'] == V - 1
        assert plan['source_step_cap'] == 1000 * (V + 3)
        assert plan['max_encoded_total_bytes'] == plan['max_encoded_row_bytes'] * (V + 3)
        work = recorded['source_work']
        assert work['emitted_rows'] == V + 3
        assert work['steps'] == work['emitted_rows'] + work['sparse_product_pairs'] + work['sparse_xor_visits']
        assert work['steps'] <= plan['source_step_cap']
        assert work['max_row_degree'] == 3 and work['max_row_terms'] == 12
        assert 0 <= work['output_indices'] <= work['output_index_bits']
        assert 0 < recorded['max_encoded_row_bytes'] <= plan['max_encoded_row_bytes']
        assert 0 < recorded['encoded_bytes_hashed'] <= recorded['rows_hashed'] * recorded['max_encoded_row_bytes']
        assert recorded['wall_seconds_including_encoding_hashing_and_metadata'] >= 0
        # Actual producer first row only: close the generator after this anchor.
        meter = source.SparseMeter(plan['source_step_cap'])
        stream = source.iter_rows(N, alpha, beta, meter=meter)
        first = next(stream)
        stream.close()
        assert first == expected_carry_row(N, alpha, beta, 0, 0)
        assert sha256(encoded(first)).hexdigest() == recorded['first_row_sha256']
        last_poly = sxor(((alpha * (beta - 1),),), ((),) if not (N >> (beta - 1) & 1) else ())
        last = dict(kind='leading_b', polynomial=last_poly, witness=None)
        assert sha256(encoded(last)).hexdigest() == recorded['last_row_sha256']
        positions = [(j, i) for j in sorted({0, 1, beta // 2, beta - 2, beta - 1})
                     for i in sorted({0, 1, alpha // 2, alpha - 2, alpha - 1})]
        samples = []
        for j, i in positions:
            row = expected_carry_row(N, alpha, beta, j, i)
            samples.append(dict(row=j, column=i, expected_row_sha256=sha256(encoded(row)).hexdigest(),
                                terms=len(row['polynomial'])))
        dense = source.build(N, alpha, beta, caps=plan['dense_preflight_caps'])
        assert dense == recorded['dense_preflight']
        assert dense['status'] == 'resource_limit' and dense['reason'] == 'dense_variables'
        assert dense['work']['steps'] == dense['work']['emitted_rows'] == 0
        records.append(dict(input_bits=plan['input_bits'], variables=V, rows_reported=V + 3,
            bound_recorded_stream_sha256=recorded['stream_sha256'],
            first_actual_row_verified=True, last_recorded_row_hash_verified=True,
            dense_preflight_replayed=True, sparse_coordinate_identity_controls=samples,
            audited_producer_rows=1, full_stream_replayed=False))
    summary = saved['summary']
    assert summary['traversals'] == 2
    assert summary['rows_hashed'] == sum(r['rows_hashed'] for r in saved['records'])
    assert summary['source_steps'] == sum(r['source_work']['steps'] for r in saved['records'])
    assert summary['encoded_bytes_hashed'] == sum(r['encoded_bytes_hashed'] for r in saved['records'])
    assert summary['elapsed_seconds'] >= sum(r['wall_seconds_including_encoding_hashing_and_metadata'] for r in saved['records'])
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(schema='carry-state-large-audit-v1', auditor_binding=binding(Path(__file__)),
        declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        original_inputs_binding=inputs_binding, source_hashes=hashes, records=records,
        producer_reported_summary=summary, all_passed=True, full_stream_replayed=False,
        scope='Independent input/source bindings, exact size/cap checks, two actual first rows, two last-row anchors and fifty expected sparse row identities. Full stream digests and timings are bound producer observations, not independent full replays.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/carry-state-large-audit.json')
    args = parser.parse_args()
    result = audit()
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, full_stream_replayed=False,
                         producer_rows=result['producer_reported_summary']['rows_hashed']), sort_keys=True))


if __name__ == '__main__':
    main()
