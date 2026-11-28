#!/usr/bin/env python3
"""Fixed matched comparison of localized and full-range pool unranking."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter
from carry_prefix_pool import OddProgression
from carry_prefix_quantile import unrank_quantile

HERE=Path(__file__).resolve().parent
BASELINE=HERE/'results/large-carry-prefix-pool-runs.json'


def sources():
    return {n:sha256((HERE/n).read_bytes()).hexdigest() for n in
            ('run_large_carry_prefix_quantile.py','carry_prefix_quantile.py','carry_prefix_pool.py','carry_interval_counts.py')}


def declaration():
    raw=BASELINE.read_bytes();saved=json.loads(raw)
    return dict(schema='large-carry-prefix-quantile-declaration-v1',sources=sources(),
                baseline_path=str(BASELINE.relative_to(HERE.parent)),baseline_sha256=sha256(raw).hexdigest(),
                cases=saved['declaration']['cases'],planned_cases=4,attempts_per_case=1,
                policy='Identical inputs, progression, selector window and median rank as the frozen baseline. '
                       'Localize the cumulative rank by the proved quadratic envelope; no empirical search window or tuning.',
                scope=saved['declaration']['scope'])


def run(declared,output):
    assert declaration()==declared
    saved=json.loads(BASELINE.read_text());records=[]
    for case,baseline in zip(declared['cases'],saved['records']):
        work={};started=perf_counter()
        result=unrank_quantile(OddProgression(**case['progression']),case['r'],case['v'],
                              case['selector_interval'],baseline['total']//2,work=work)
        elapsed=perf_counter()-started
        assert result==baseline['witness']
        records.append(dict(input_bits=case['input_bits'],recipe=case['recipe'],witness=result,
            work=work,seconds=elapsed,baseline_seconds=baseline['unrank_seconds'],
            baseline_floor_iterations=baseline['unrank_work']['floor_sum_iterations'],status='complete'))
        output.with_suffix('.partial.json').write_text(json.dumps(dict(declaration=declared,records=records),sort_keys=True)+'\n')
        print(json.dumps(dict(input_bits=case['input_bits'],recipe=case['recipe'],seconds=elapsed,
            radius=work['quantile_radius'],bracket=work['quantile_bracket_length'],
            search_steps=work.get('pool_search_steps',0),floor_iterations=work['floor_sum_iterations'])),flush=True)
    assert sources()==declared['sources']
    return dict(schema='large-carry-prefix-quantile-runs-v1',declaration=declared,records=records,all_completed=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--declare-only',action='store_true');parser.add_argument('--declaration',type=Path)
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.declare_only:result=declaration()
    else:
        if args.declaration is None:parser.error('--declaration required')
        result=run(json.loads(args.declaration.read_text()),args.output)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    if result.get('all_completed'):args.output.with_suffix('.partial.json').unlink()


if __name__=='__main__':main()
