#!/usr/bin/env python3
"""Declared small composition: symbolic profiles, exact pools, parity backends.

Origin enumeration is independent verification only. No large origin search,
factor fixture, or producer source mutation is performed.
"""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from dyadic_origin_profile import DEFAULT_CAPS as PROFILE_CAPS, acquire_profile
from prefix_cost_pool import DEFAULT_CAPS as POOL_CAPS, PrefixCostPool
from translated_inverse_reference import DEFAULT_CAPS as REFERENCE_CAPS, decompose_translated
from inverse_affine_charts import DEFAULT_CAPS as CHART_CAPS, count_inverse_intervals
from inverse_boundary_parity import DEFAULT_CAPS as BOUNDARY_CAPS, inverse_boundary_parity
from inverse_involution_parity import odd_square_roots_mod_power_two


HERE = Path(__file__).resolve().parent
SOURCES = (
    'check_origin_profile_pools.py', 'dyadic_origin_profile.py',
    'prefix_cost_pool.py', 'translated_inverse_reference.py',
    'inverse_dyadic_cancellation.py', 'inverse_affine_charts.py',
    'inverse_boundary_parity.py', 'inverse_involution_parity.py',
    'carry_interval_counts.py',
)


def binding(path):
    path = path.resolve()
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def shapes():
    result = []
    for m in (4, 6, 8):
        M = 1 << m
        for name, I, J in (
            ('nested', [2, M//8], [1, M//4]),
            ('near', [M//4, 3*M//4], [M//4+2, 3*M//4+2]),
            ('skew', [1, M//3], [M//2+1, 5*M//6]),
            ('halves', [0, M//2], [M//2, M]),
        ):
            result.append(dict(name=name, bits=m, incoming=I, target=J, N=M-3))
    return result


def cell_value(cells, word):
    for cell in cells:
        if cell['lo'] <= word < cell['hi']:
            return cell['slope']*word+cell['intercept']
    raise AssertionError('profile did not cover low word')


def selected_parity(case, word, totals):
    N, m = case['N'], case['bits']
    decomposition = decompose_translated(N, m, case['incoming'], case['target'], 2*word)
    totals['selected_reference_calls'] += 1
    assert decomposition['status'] == 'complete', decomposition
    value = decomposition['constant_parity']
    roots, residuals = [], []
    for term in decomposition['root_terms']:
        k = term['bits']
        M = 1 << k
        work = {}
        candidates = odd_square_roots_mod_power_two(term['target'], k, work=work)
        chosen = []
        for root in candidates:
            coordinate = (root-term['translation']) % M
            index = coordinate//2
            work['mask_membership_bit_proxy'] = work.get('mask_membership_bit_proxy', 0) + 2*k*len(term['source_indices'])
            if any(lo <= index < hi for lo, hi in term['source_indices']):
                chosen.append(root)
        contribution = len(chosen) % 2
        value ^= contribution
        roots.append(dict(term=term, roots=list(candidates), selected=chosen,
                          parity=contribution, work=work))
        totals['root_calls'] += 1
    labels = ('identity', 'negative', 'half_turn', 'negative_half_turn')
    for term in decomposition['residual_rectangles']:
        choices = [('chart', term['chart_leaf_bound'])]
        choices += [(name, term['boundary_sizes'][name]) for name in labels]
        method, score = min(choices, key=lambda pair: pair[1])
        k = term['bits']
        M = 1 << k
        if method == 'chart':
            record = count_inverse_intervals(N, k, term['incoming'], term['target'])
            totals['chart_calls'] += 1
            assert record['status'] == 'complete', record
            contribution = record['parity']
        else:
            scales = dict(identity=1, negative=M-1, half_turn=1+M//2,
                          negative_half_turn=(-1-M//2) % M)
            record = inverse_boundary_parity(N, k, term['incoming'], term['target'],
                                             scale=scales[method])
            totals['boundary_calls'] += 1
            assert record['status'] == 'complete', record
            contribution = record['value_mod2']
        value ^= contribution
        residuals.append(dict(term=term, method=method, cost_parameter=score,
                              parity=contribution, result=record))
    totals['selected_parity_evaluations'] += 1
    return dict(word=word, origin=2*word, value_mod2=value,
                decomposition=decomposition, roots=roots, residuals=residuals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--declaration', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    declaration = dict(
        schema='origin-profile-pool-declaration-v1',
        sources={name:binding(HERE/name) for name in SOURCES},
        cases=shapes(), budgets=[0, 1, 4, 16, 64],
        caps=dict(profile_per_level=PROFILE_CAPS, pool_per_session=POOL_CAPS,
                  decomposition_per_call=REFERENCE_CAPS, chart_per_call=CHART_CAPS,
                  boundary_per_call=BOUNDARY_CAPS),
        expected_seed_policy='Every even origin is evaluated only by the independent numeric reference; use its level_scores field.',
        pool_policy='One symbolic profile per shape; fresh cumulative shared-cache session per budget; all admitted words determine expected count; selected ranks0,mid,last.',
        parity_policy='Every selected rank is evaluated at N=2^m-3 by exact roots and the residual backend of minimum certified parameter, chart then identity/negative/half-turn/negative-half-turn tie order.',
        cap_policy='Near shape at width6: profile max_bits3/max_symbolic_operations0, pool max_work0/max_states0/max_level_intervals0, and late-unrank work baseline-minus-one.',
        work_scope='All producer result ledgers retained; literal/reference verification and call counts separate. Backend caps reset per call and profile caps per level, while each pool has one cumulative budget.',
        history='The initial declared pass passed all numerical loops but failed at final relative-path serialization. This identical grid is repeated after resolving binding paths; both passes are disclosed. No large profile DP or factor search.',
        prior_execution=binding(HERE/'results/origin-profile-pool-run-history.json'),
    )
    args.declaration.parent.mkdir(parents=True, exist_ok=True)
    args.declaration.write_text(json.dumps(declaration, indent=2, sort_keys=True)+'\n')
    started = perf_counter()
    totals = Counter()
    cases = []
    current = None
    try:
        for case in declaration['cases']:
            current = dict(case)
            m, N = case['bits'], case['N']
            M = 1 << m
            profile = acquire_profile(m, case['incoming'], case['target'])
            totals['profile_calls'] += 1
            assert profile['status'] == 'complete', profile
            expected_costs, reference_records = [], []
            for word in range(M//2):
                reference = decompose_translated(1, m, case['incoming'], case['target'], 2*word)
                totals['all_origin_reference_calls'] += 1
                assert reference['status'] == 'complete', reference
                for r, expected in reference['level_scores'].items():
                    actual = cell_value(profile['levels'][r-1], word % (1 << r))
                    assert actual == expected, (case, word, r, actual, expected)
                    totals['level_equalities'] += 1
                expected_costs.append(reference['total_score'])
                reference_records.append(reference)
            literal_count = 0
            for a in range(case['incoming'][0], case['incoming'][1]):
                if a % 2:
                    image = N*pow(a, -1, M) % M
                    literal_count += case['target'][0] <= image < case['target'][1]
                    totals['literal_inverse_evaluations'] += 1
            pools = []
            for budget in declaration['budgets']:
                expected = [word for word, cost in enumerate(expected_costs) if cost <= budget]
                pool = PrefixCostPool(profile['levels'], budget)
                count = pool.count()
                totals['pool_sessions'] += 1
                assert count['status'] == 'complete' and count['count'] == len(expected), (case, budget, count, expected)
                witnesses = []
                if not expected:
                    totals['empty_pools'] += 1
                for rank in sorted({0, len(expected)//2, len(expected)-1}) if expected else ():
                    decoded = pool.unrank(rank)
                    assert decoded['status'] == 'complete' and decoded['word'] == expected[rank], decoded
                    assert decoded['total_cost'] == expected_costs[expected[rank]]
                    encoded = pool.rank(decoded['word'])
                    assert encoded['status'] == 'complete' and encoded['member'] and encoded['rank'] == rank, encoded
                    assert encoded['total_cost'] == decoded['total_cost']
                    parity = selected_parity(case, decoded['word'], totals)
                    assert parity['value_mod2'] == literal_count % 2, (case, parity)
                    witnesses.append(dict(rank=rank, unrank=decoded, rank_result=encoded,
                                          parity=parity))
                    totals['rank_roundtrips'] += 1
                pools.append(dict(budget=budget, expected_words=expected, count=count,
                                  witnesses=witnesses, final_work=dict(pool.meter.work)))
            cases.append(dict(case=case, profile=profile, reference_records=reference_records,
                              reference_costs=expected_costs, literal_inverse_count=literal_count,
                              pools=pools))

        cap_case = next(record for record in cases if record['case']['bits'] == 6 and record['case']['name'] == 'near')
        case = cap_case['case']
        cap_records = []
        for cap, limit in (('max_bits', 3), ('max_symbolic_operations', 0)):
            result = acquire_profile(case['bits'], case['incoming'], case['target'], caps={cap:limit})
            assert result['status'] == 'resource_limit' and 'levels' not in result
            cap_records.append(dict(stage='profile', cap=cap, limit=limit, result=result))
            totals['profile_cap_calls'] += 1
        levels = cap_case['profile']['levels']
        for cap, limit in (('max_work', 0), ('max_states', 0), ('max_level_intervals', 0)):
            pool = PrefixCostPool(levels, 64, caps={cap:limit})
            result = pool.count()
            assert result['status'] == 'resource_limit' and 'count' not in result
            repeated = pool.unrank(0)
            assert repeated['status'] == 'resource_limit' and 'word' not in repeated
            cap_records.append(dict(stage='pool', cap=cap, limit=limit, result=result, repeated=repeated))
            totals['pool_cap_sessions'] += 1
        baseline = PrefixCostPool(levels, 64)
        base_count = baseline.count()
        assert base_count['status'] == 'complete' and base_count['count'] > 0
        base_rank = base_count['count']//2
        base_unrank = baseline.unrank(base_rank)
        assert base_unrank['status'] == 'complete'
        limit = base_unrank['work']['steps']-1
        capped = PrefixCostPool(levels, 64, caps={'max_work':limit})
        prior = capped.count()
        assert prior['status'] == 'complete'
        failed = capped.unrank(base_rank)
        assert failed['status'] == 'resource_limit' and 'word' not in failed
        cap_records.append(dict(stage='late_unrank', cap='max_work', limit=limit,
                                baseline_count=base_count, baseline_unrank=base_unrank,
                                prior_count=prior, result=failed))
        totals['pool_cap_sessions'] += 1
        totals['cap_baseline_sessions'] += 1
    except Exception as error:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        failed = dict(all_passed=False, declaration=binding(args.declaration),
                      current=current, totals=dict(totals), error=repr(error),
                      completed_cases=cases, seconds=perf_counter()-started)
        args.output.write_text(json.dumps(failed, indent=2, sort_keys=True)+'\n')
        raise
    output = dict(schema='origin-profile-pool-checks-v1', all_passed=True,
                  declaration=binding(args.declaration), sources=declaration['sources'],
                  totals=dict(totals), cases=cases, cap_controls=cap_records,
                  seconds=perf_counter()-started,
                  scope='Small exact composition only; no large origin pool or factor acquisition.')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True, totals=dict(totals), seconds=output['seconds'])), flush=True)


if __name__ == '__main__':
    main()
