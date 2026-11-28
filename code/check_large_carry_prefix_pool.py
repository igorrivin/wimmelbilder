#!/usr/bin/env python3
"""Independent totals/rank certificates for saved large free-incoming pools.

No producer counter or unranking function is called. Totals and the two
bracketing prefix counts use a complementary Euclidean recurrence. The
selected trajectory is checked by the original bit-row equations.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from check_carry_interval_counts import reference_floor_sum, binding

HERE = Path(__file__).resolve().parent


def independent_pool(case, length):
    modulus = 1 << case['r']
    lower,upper = case['selector_interval']
    start,step = case['progression']['start'],case['progression']['step']
    shift = modulus-1-case['v']
    upper_sum = reference_floor_sum(length,modulus,step*upper,start*upper+shift)
    lower_sum = reference_floor_sum(length,modulus,step*lower,start*lower+shift)
    return upper_sum-lower_sum


def check_trajectory(case, witness):
    a,C,D,b = (witness[key] for key in ('a','incoming','outgoing','selector'))
    incoming = C
    digest = sha256()
    byte_width = (a.bit_length()+7)//8
    for j in range(case['r']):
        digit,selector = (case['v']>>j)&1,(b>>j)&1
        assert selector == (C+digit)%2
        numerator = C+selector*a-digit
        assert numerator%2 == 0
        outgoing = numerator//2
        assert 0 <= outgoing < a
        assert 2*outgoing+digit == C+selector*a
        digest.update(C.to_bytes(byte_width,'little'))
        digest.update(bytes((digit,selector)))
        digest.update(outgoing.to_bytes(byte_width,'little'))
        C = outgoing
    assert C == D
    assert (1 << case['r'])*D+case['v'] == incoming+a*b
    return dict(rows=case['r'],state_byte_width=byte_width,sha256=digest.hexdigest())


def run(declaration_path, runs_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(runs_path.read_text())
    assert declared['schema'] == 'large-carry-prefix-pool-declaration-v1'
    assert saved['schema'] == 'large-carry-prefix-pool-runs-v1'
    assert saved['declaration'] == declared and saved['all_completed']
    assert declared['planned_cases'] == len(declared['cases']) == len(saved['records']) == 4
    assert declared['attempts_per_case'] == 1
    source_hashes = {name:binding(HERE/name)['sha256'] for name in declared['sources']}
    assert source_hashes == declared['sources']
    input_path = HERE.parent/declared['input_path']
    assert binding(input_path)['sha256'] == declared['input_sha256']
    inputs = json.loads(input_path.read_text())['inputs']
    reference_controls = json.loads((HERE/'results/carry-interval-counts-controls.json').read_text())
    assert reference_controls['all_passed']
    assert reference_controls['declaration']['bindings']['checker'] == binding(HERE/'check_carry_interval_counts.py')
    assert reference_controls['declaration']['bindings']['producer']['sha256'] == source_hashes['carry_interval_counts.py']
    records = []
    started = perf_counter()
    for index,(case,record) in enumerate(zip(declared['cases'],saved['records'])):
        original = inputs[index//2]
        assert (case['N'],case['alpha'],case['r']) == (original['N'],original['alpha'],original['beta'])
        assert case['input_bits'] == case['N'].bit_length() == original['input_bits']
        alpha,r,v = case['alpha'],case['r'],case['v']
        modulus = 1 << r
        assert alpha == r and v == case['N']%modulus
        progression = case['progression']
        assert progression == dict(start=(1 << (alpha-1))+1,step=2,length=1 << (alpha-2))
        expected_interval = ([5*(modulus//8),6*(modulus//8)] if index%2 == 0
                             else [v//3,v//3+modulus//4])
        assert case['selector_interval'] == expected_interval
        assert case['recipe'] == ('leading_101' if index%2 == 0 else 'digit_window')
        assert (record['input_bits'],record['recipe'],record['status']) == (case['input_bits'],case['recipe'],'complete')
        total = independent_pool(case,progression['length'])
        assert total == record['total'] > 0 and record['count_bits'] == total.bit_length()
        witness = record['witness']
        assert witness['total'] == total and witness['rank'] == total//2
        selected = witness['progression_index']
        assert 0 <= selected < progression['length']
        assert witness['a'] == progression['start']+progression['step']*selected
        before = independent_pool(case,selected)
        after = independent_pool(case,selected+1)
        rank = witness['rank']
        assert before <= rank < after
        a = witness['a']
        lower,upper = expected_interval
        first_D = -(-(a*lower-v)//modulus)
        last_D = -(-(a*upper-v)//modulus)
        assert 0 <= first_D <= last_D <= a
        assert after-before == last_D-first_D
        assert witness['outgoing'] == first_D+rank-before
        assert 0 <= witness['incoming'] < a and lower <= witness['selector'] < upper
        assert a.bit_length() == alpha and a%2 == 1
        count_work,unrank_work = record['count_work'],record['unrank_work']
        assert count_work['pool_count_calls'] == 1 and count_work['floor_sum_calls'] == 2
        searches = unrank_work['pool_search_steps']
        assert searches <= progression['length'].bit_length()
        assert unrank_work['pool_count_calls'] == searches+2
        assert unrank_work['floor_sum_calls'] == 2*(searches+2)
        for work in (count_work,unrank_work):
            assert work['floor_sum_iterations'] == work.get('reciprocity_steps',0)+work['floor_sum_calls']
        trajectory = check_trajectory(case,witness)
        records.append(dict(input_bits=case['input_bits'],recipe=case['recipe'],total=total,
            rank=rank,prefix_before=before,prefix_after=after,
            selected_row_first=first_D,selected_row_end=last_D,
            independent_floor_sum_calls=6,trajectory=trajectory,all_passed=True))
    assert source_hashes == {name:binding(HERE/name)['sha256'] for name in declared['sources']}
    return dict(schema='large-carry-prefix-pool-audit-v1',all_passed=True,
        auditor_binding=binding(Path(__file__)),reference_binding=binding(HERE/'check_carry_interval_counts.py'),
        reference_control_binding=binding(HERE/'results/carry-interval-counts-controls.json'),
        declaration_binding=binding(declaration_path),result_binding=binding(runs_path),
        input_binding=binding(input_path),source_hashes=source_hashes,records=records,
        checks=dict(totals=4,rank_certificates=4,prefix_counts=8,independent_floor_sum_calls=24,
                    literal_path_rows=sum(item['trajectory']['rows'] for item in records),
                    producer_count_calls=0,producer_unrank_calls=0),
        elapsed_seconds=perf_counter()-started,
        scope='Exact free-incoming pools; no initial-zero condition or final factor endpoint is inferred.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--declaration',type=Path,default=HERE/'results/large-carry-prefix-pool-declaration.json')
    parser.add_argument('--runs',type=Path,default=HERE/'results/large-carry-prefix-pool-runs.json')
    parser.add_argument('--output',type=Path,default=HERE/'results/large-carry-prefix-pool-audit.json')
    args = parser.parse_args()
    result = run(args.declaration.resolve(),args.runs.resolve())
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,checks=result['checks'],elapsed_seconds=result['elapsed_seconds'])))


if __name__ == '__main__':
    main()
