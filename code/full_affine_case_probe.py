#!/usr/bin/env python3
"""Compare projected and full-variable case hulls on a fixed sparse schedule.

All original constraints and prior sound affine information remain charged.
Full internal dimension and first-factor image dimension are reported apart.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import affine_case_closure as cases
import adder_presentations as presentations
import boolean_linear_closure as closure


DECLARED_TREES = [None, 0]


def project_full(cover, observed, meter):
    if cover is None:
        return None
    if cover['empty']:
        return cases.empty_cover(len(observed))

    def project(value):
        out = 0
        for j, v in enumerate(observed):
            meter.tick('coordinate_tests', cover['width'])
            out |= ((value >> v) & 1) << j
        return out

    return cases.cover_from_span(project(cover['offset']),
                                 [project(v) for v in cover['directions']],
                                 len(observed), meter)


def checks():
    records = []
    for seed in DECLARED_TREES:
        plan = presentations.compression_plan(7, 7, seed)
        circuit = presentations.build_presentation(10403, 7, 7, 'direct', plan)
        assert circuit['status'] == 'built'
        prefix = cases.case_closure(circuit['variables'], circuit['equations'],
                                    circuit['x_variables'], caps={'max_sweeps': 0})
        cover = prefix['final_cover']
        assert cover is not None and not cover['empty'] and cover['dimension'] == 5
        pivots = {row.bit_length()-2 for row in cover['equations']}
        free = [i for i in range(7) if i not in pivots]
        assert len(free) == 5
        labels = [None]+free
        masks = [sum(1 << labels[j] for j in (a, b) if labels[j] is not None)
                 for a, b in combinations(range(len(labels)), 2)]
        assert len(masks) == 15
        augmented = circuit['equations']+[
            closure.affine_to_polynomial(row) for row in prefix['root_affine_rows']]
        variants = []
        for kind in ('projected', 'full'):
            observed = circuit['x_variables'] if kind == 'projected' else list(range(circuit['variables']))
            scope_masks = masks if kind == 'projected' else [
                sum(((mask >> i) & 1) << v for i, v in enumerate(circuit['x_variables'])) for mask in masks]
            answer = cases.case_closure(circuit['variables'], augmented, observed,
                                        split_masks=scope_masks, caps={'max_sweeps': 1})
            projection_meter = cases.AffineMeter(cases.STAGE_CAPS)
            # A postprocessing resource exit cannot create a candidate cover.
            try:
                projected = answer['final_cover'] if kind == 'projected' else project_full(
                    answer['final_cover'], circuit['x_variables'], projection_meter)
                projection_status = 'complete'
            except cases.StageLimit:
                projected, projection_status = None, 'resource_limit'
            readout = cases.divisor_readout(circuit, projected, max_candidates=16)
            variants.append(dict(kind=kind, result=answer, projected_cover=projected,
                                 projection_status=projection_status,
                                 projection_work=projection_meter.work, divisor_readout=readout))
        # Only after both public computations, enumerate small reference pairs.
        literal = presentations.literal_pairs(10403, 7, 7, {})
        assert len(literal) == 2
        for variant in variants:
            answer = variant['result']
            for x, y in literal:
                assignment = presentations.simulate(circuit, x, y)
                genuine = x if variant['kind'] == 'projected' else assignment
                for candidate in [answer['baseline_cover'], answer['final_cover']]:
                    if candidate is not None:
                        assert cases.contains(candidate, genuine)
                for step in answer['steps']:
                    for candidate in (step['before'], step['merged_cover']):
                        assert cases.contains(candidate, genuine)
                    for branch in step['branches']:
                        if (genuine & step['linear_mask']).bit_count() % 2 == branch['value']:
                            assert cases.contains(branch['cover'], genuine)
                augmented_word = 1 | (assignment << 1)
                assert all((row & augmented_word).bit_count() % 2 == 0
                           for row in answer['root_affine_rows'])
                if variant['projected_cover'] is not None:
                    assert cases.contains(variant['projected_cover'], x)
            readout = variant['divisor_readout']
            if readout['status'] == 'complete':
                assert sorted(readout['factor_pairs']) == literal
        records.append(dict(N=10403, alpha=7, beta=7, tree_seed=seed,
                            construction_plan=plan, circuit_sha256=circuit['circuit_digest'],
                            build_work=circuit['build_work'], build_caps=circuit['caps'],
                            common_prefix=prefix, free_first_factor_bits=free,
                            fixed_first_factor_masks=masks, variants=variants, literal_pairs=literal))
    source = Path(__file__)
    return dict(schema='full-affine-case-v1', all_passed=True,
                source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies={name: sha256((source.parent/name).read_bytes()).hexdigest()
                              for name in ('affine_case_closure.py', 'adder_presentations.py',
                                           'boolean_linear_closure.py')},
                declared_trees=DECLARED_TREES, declared_sweeps=1, candidate_cap=16,
                records=records,
                summary=[dict(tree_seed=r['tree_seed'], variants=[
                    dict(kind=v['kind'], status=v['result']['status'], reason=v['result']['reason'],
                         initial_observed_rank=v['result']['baseline_cover']['dimension'],
                         final_observed_rank=v['result']['final_cover']['dimension'],
                         first_factor_rank=None if v['projected_cover'] is None else v['projected_cover']['dimension'],
                         closure_calls=v['result']['work']['closure_calls'],
                         affine_bit_work=v['result']['affine_work']['bit_work_bound'],
                         readout_status=v['divisor_readout']['status']) for v in r['variants']]) for r in records])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
