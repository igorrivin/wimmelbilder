#!/usr/bin/env python3
"""Declared affine-direction controls on the capped case-closure backend.

Each direction is one fresh ambient word; constant directions are charged
failed trials. Directions can repeat. Factors enter only literal validation
after the public computation. Fixed seeds are reproducibility controls.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import random

import adder_presentations as presentations
import affine_case_closure as cases


MODELS = [(2491, 6, 6), (10403, 7, 7), (60491, 8, 8)]
SEEDS = [0, 1]
DRAWS = 8


def dot(mask, value):
    return (mask & value).bit_count() & 1


def run_checks():
    records = []
    for N, alpha, beta in MODELS:
        plan = presentations.compression_plan(alpha, beta, None)
        assert plan['status'] == 'complete'
        circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan)
        assert circuit['status'] == 'built'
        for seed in SEEDS:
            rng = random.Random(seed)
            masks = [rng.getrandbits(alpha) for _ in range(DRAWS)]
            result = cases.case_closure(circuit['variables'], circuit['equations'],
                                        circuit['x_variables'], degree=2,
                                        split_masks=masks, caps={'max_sweeps': 1})
            initial = result.get('baseline_cover')
            final = result['final_cover']
            baseline = cases.divisor_readout(circuit, initial, max_candidates=16)
            readout = cases.divisor_readout(circuit, final, max_candidates=16)
            # This reference is acquired after every public draw and closure.
            literal = presentations.literal_pairs(N, alpha, beta, {})
            assert len(literal) == 2
            for cover in [initial, final]:
                if cover is not None:
                    assert all(cases.contains(cover, x) for x, _ in literal)
            for outcome in (baseline, readout):
                if outcome['status'] == 'complete':
                    assert sorted(outcome['factor_pairs']) == sorted(literal)
            diagnostics = []
            for step in result['steps']:
                mask = step['linear_mask']
                factor_values = [dot(mask, x) for x, _ in literal]
                assert any(dot(mask, v) for v in step['before']['directions'])
                empty_halves = []
                for branch in step['branches']:
                    actual = [x for x, _ in literal if dot(mask, x) == branch['value']]
                    assert all(cases.contains(branch['cover'], x) for x in actual)
                    if branch['cover']['empty']:
                        assert not actual
                        empty_halves.append(branch['value'])
                diagnostics.append(dict(mask=mask, before_rank=step['before']['dimension'],
                                        after_rank=step['merged_cover']['dimension'],
                                        factor_values=factor_values,
                                        same_half=factor_values[0] == factor_values[1],
                                        certified_empty_halves=empty_halves,
                                        rank_gain=step['strict_gain']))
            covered_draws = len(result['steps'])+result['work']['skipped_fixed_bits']
            assert covered_draws <= DRAWS
            records.append(dict(N=N, alpha=alpha, beta=beta, direction_seed=seed,
                                compression_seed=None, presentation='direct',
                                public_masks=masks, source_random_bits=DRAWS*alpha,
                                source_logical_mask_bits=DRAWS*alpha,
                                construction_plan=plan, circuit_sha256=circuit['circuit_digest'],
                                result=result, baseline_readout=baseline, final_readout=readout,
                                diagnostics=diagnostics, literal_pairs=literal,
                                unfinished_or_unvisited_masks=DRAWS-covered_draws))
    dependencies = {name: sha256((Path(__file__).parent/name).read_bytes()).hexdigest()
                    for name in ('affine_case_closure.py', 'adder_presentations.py',
                                 'boolean_linear_closure.py')}
    summary = dict(trials=len(records), raw_words=len(records)*DRAWS,
                   completed_splits=sum(len(r['diagnostics']) for r in records),
                   skipped_constant_masks=sum(r['result']['work']['skipped_fixed_bits'] for r in records),
                   same_half_splits=sum(d['same_half'] for r in records for d in r['diagnostics']),
                   splits_with_certified_empty_half=sum(bool(d['certified_empty_halves']) for r in records for d in r['diagnostics']),
                   strict_projected_gains=sum(d['rank_gain'] for r in records for d in r['diagnostics']),
                   baseline_complete=sum(r['baseline_readout']['status'] == 'complete' for r in records),
                   final_complete=sum(r['final_readout']['status'] == 'complete' for r in records),
                   closure_calls=sum(r['result']['work']['closure_calls'] for r in records),
                   statuses=[r['result']['status'] for r in records],
                   ranks=[[r['N'], r['direction_seed'], r['result']['baseline_cover']['dimension'],
                           r['result']['final_cover']['dimension']] for r in records])
    return dict(schema='random-affine-case-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies=dependencies, declared_models=MODELS,
                declared_seeds=SEEDS, raw_draws_per_trial=DRAWS,
                sampling_scope='One sweep of fresh ambient words; repeated and zero masks retained.',
                probability_scope='Finite controls only; no uniform empty-half refutation rate asserted.',
                records=records, summary=summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run_checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
