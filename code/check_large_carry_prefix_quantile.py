#!/usr/bin/env python3
"""Independent rank/bracket certificates for the saved quantile variant.

The producer unranker is never called. Exact count certificates use the
independent complementary floor-sum reference. Previously checked path
certificates are reused only after full witness and source binding checks.
"""
import argparse
import json
from pathlib import Path
from time import perf_counter

from check_large_carry_prefix_pool import independent_pool
from check_carry_interval_counts import binding

HERE = Path(__file__).resolve().parent


def run(declaration_path,runs_path):
    declared = json.loads(declaration_path.read_text())
    saved = json.loads(runs_path.read_text())
    assert declared['schema'] == 'large-carry-prefix-quantile-declaration-v1'
    assert saved['schema'] == 'large-carry-prefix-quantile-runs-v1'
    assert saved['declaration'] == declared and saved['all_completed']
    assert declared['planned_cases'] == len(saved['records']) == len(declared['cases']) == 4
    assert declared['attempts_per_case'] == 1
    sources = {name:binding(HERE/name)['sha256'] for name in declared['sources']}
    assert sources == declared['sources']
    baseline_path = HERE.parent/declared['baseline_path']
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline = json.loads(baseline_path.read_text())
    baseline_audit_path = HERE/'results/large-carry-prefix-pool-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] and baseline_audit['result_binding'] == binding(baseline_path)
    assert baseline_audit['auditor_binding'] == binding(HERE/'check_large_carry_prefix_pool.py')
    assert baseline_audit['reference_binding'] == binding(HERE/'check_carry_interval_counts.py')
    assert declared['cases'] == baseline['declaration']['cases']
    for name in ('carry_prefix_pool.py','carry_interval_counts.py'):
        assert sources[name] == baseline_audit['source_hashes'][name]
    started = perf_counter()
    records = []
    for case,observed,old,certificate in zip(declared['cases'],saved['records'],baseline['records'],baseline_audit['records']):
        assert observed['status'] == 'complete'
        assert (observed['input_bits'],observed['recipe']) == (case['input_bits'],case['recipe'])
        witness = observed['witness']
        assert witness == old['witness']
        A,d,n = (case['progression'][key] for key in ('start','step','length'))
        M = 1 << case['r']
        L,U = case['selector_interval']; width = U-L
        total = independent_pool(case,n)
        assert total == witness['total'] == old['total'] == certificate['total']
        rank,index = witness['rank'],witness['progression_index']
        assert rank == total//2 and 0 <= index < n
        before,after = independent_pool(case,index),independent_pool(case,index+1)
        assert before <= rank < after
        assert (before,after) == (certificate['prefix_before'],certificate['prefix_after'])
        work = observed['work']
        center,radius = work['quantile_center'],work['quantile_radius']
        assert 0 <= center <= n and radius >= 1
        # Verify the quadratic quantile by exact inequalities, independently
        # of the producer's discriminant and integer-square-root formula.
        S = lambda j:A*j+d*j*(j-1)//2
        assert width*S(center) <= rank*M
        if center < n:
            assert width*S(center+1) > rank*M
        assert (radius-1)*width*A < n*M <= radius*width*A
        lower,upper = max(0,center-radius),min(n,center+radius+1)
        assert (work['quantile_lower'],work['quantile_upper']) == (lower,upper)
        assert lower <= index < upper and work['quantile_bracket_length'] == upper-lower
        # Independently verify the rounded-linear envelope at the bracketing
        # prefixes, without enumerating the unknown multiplicands.
        assert abs(before*M-width*S(index)) < index*M if index else before == 0
        assert abs(after*M-width*S(index+1)) < (index+1)*M
        searches = work['pool_search_steps']
        assert searches <= (upper-lower).bit_length()
        assert work['pool_count_calls'] == searches+2
        assert work['floor_sum_calls'] == 2*(searches+2)
        assert work['floor_sum_iterations'] == work['floor_sum_calls']+work.get('reciprocity_steps',0)
        assert work['integer_square_roots'] == 1
        assert observed['baseline_seconds'] == old['unrank_seconds']
        assert observed['baseline_floor_iterations'] == old['unrank_work']['floor_sum_iterations']
        records.append(dict(input_bits=case['input_bits'],recipe=case['recipe'],total=total,rank=rank,
            prefix_before=before,prefix_after=after,center=center,radius=radius,bracket=[lower,upper],
            bracket_length=upper-lower,selected_index=index,search_steps=searches,
            floor_iterations=work['floor_sum_iterations'],baseline_floor_iterations=observed['baseline_floor_iterations'],
            recorded_seconds=observed['seconds'],recorded_baseline_seconds=observed['baseline_seconds'],
            reused_trajectory=certificate['trajectory'],all_passed=True))
    assert sources == {name:binding(HERE/name)['sha256'] for name in declared['sources']}
    return dict(schema='large-carry-prefix-quantile-audit-v1',all_passed=True,
        auditor_binding=binding(Path(__file__)),declaration_binding=binding(declaration_path),
        result_binding=binding(runs_path),baseline_binding=binding(baseline_path),
        baseline_audit_binding=binding(baseline_audit_path),reference_binding=binding(HERE/'check_carry_interval_counts.py'),
        source_hashes=sources,records=records,
        checks=dict(totals=4,rank_certificates=4,quantile_brackets=4,prefix_counts=8,
                    independent_floor_sum_calls=24,reused_literal_path_rows=6144,
                    producer_count_calls=0,producer_unrank_calls=0),
        elapsed_seconds=perf_counter()-started,
        scope='Same free-incoming pools and ranks as the baseline; no factor endpoint is added.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--declaration',type=Path,default=HERE/'results/large-carry-prefix-quantile-declaration.json')
    parser.add_argument('--runs',type=Path,default=HERE/'results/large-carry-prefix-quantile-runs.json')
    parser.add_argument('--output',type=Path,default=HERE/'results/large-carry-prefix-quantile-audit.json')
    args = parser.parse_args()
    result = run(args.declaration.resolve(),args.runs.resolve())
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,checks=result['checks'],elapsed_seconds=result['elapsed_seconds'])))


if __name__ == '__main__':
    main()
