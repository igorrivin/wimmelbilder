#!/usr/bin/env python3
"""Capped split-and-merge affine covers of Boolean quadratic systems.

Original equations are immutable. Branch-local equations become global only
through the affine hull of both branch projections. No stall or cap is UNSAT.
"""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as closure


MODELS = [(2491, 6, 6), (10403, 7, 7), (60491, 8, 8)]
SEEDS = [None, 0]
STAGE_CAPS = dict(max_sweeps=2, max_calls=32, max_split_masks=512, max_term_operations=4000000,
                  max_generated_rows=150000, max_bitset_xors=2000000,
                  max_xor_bit_work=300000000, max_completed_rounds=384,
                  max_affine_operations=1000000, max_affine_bit_work=200000000)
TRACKED = ('term_operations', 'generated_rows', 'bitset_xors', 'xor_bit_work', 'completed_rounds')


def digest(x):
    return sha256(json.dumps(x, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def integer(x, name, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return x


class StageLimit(Exception):
    pass


class AffineMeter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(operations=0, bit_work_bound=0, row_tests=0, row_xors=0,
                         coordinate_tests=0, direction_tests=0, spans=0, intersections=0, hulls=0)

    def tick(self, kind, bits=1):
        bits = max(1, bits)
        if self.work['operations'] >= self.caps['max_affine_operations']:
            raise StageLimit('affine_operations')
        if self.work['bit_work_bound']+bits > self.caps['max_affine_bit_work']:
            raise StageLimit('affine_bit_work')
        self.work['operations'] += 1
        self.work['bit_work_bound'] += bits
        self.work[kind] += 1

    def xor(self, a, b):
        self.tick('row_xors', max(a.bit_length(), b.bit_length()))
        return a ^ b


def reduced_rows(rows, width, meter):
    """RREF with constant at bit0; a returned contradiction is the row1."""
    basis = {}
    for row in rows:
        if type(row) is not int or row < 0 or row.bit_length() > width+1:
            raise ValueError('affine row outside coordinate space')
        while row:
            meter.tick('row_tests', width+1)
            pivot = row.bit_length()-1
            if pivot == 0:
                return [1]
            if pivot not in basis:
                basis[pivot] = row
                break
            row = meter.xor(row, basis[pivot])
    # Lower pivots are removed from every higher pivot row.
    for pivot in sorted(basis):
        for other in sorted(basis):
            if other > pivot:
                meter.tick('row_tests', width+1)
                if (basis[other] >> pivot) & 1:
                    basis[other] = meter.xor(basis[other], basis[pivot])
    return [basis[p] for p in sorted(basis)]


def empty_cover(width):
    return dict(width=width, empty=True, offset=None, directions=[], equations=[1], dimension=-1)


def cover_from_rows(rows, width, meter):
    rows = reduced_rows(rows, width, meter)
    if rows == [1]:
        return empty_cover(width)
    pivots = {r.bit_length()-1: r for r in rows}
    expressions = []
    for j in range(width):
        meter.tick('coordinate_tests', width+1)
        expressions.append((pivots[j+1] ^ (1 << (j+1))) if j+1 in pivots else 1 << (j+1))
    offset = sum((e & 1) << j for j, e in enumerate(expressions))
    free = [j for j in range(width) if j+1 not in pivots]
    directions = []
    for j in free:
        column = 0
        for i, expression in enumerate(expressions):
            meter.tick('coordinate_tests', width+1)
            column |= ((expression >> (j+1)) & 1) << i
        directions.append(column)
    return dict(width=width, empty=False, offset=offset, directions=directions,
                equations=rows, dimension=len(free))


def cover_from_span(offset, vectors, width, meter):
    meter.tick('spans')
    # A vector w is orthogonal to the directions iff vector.w=0 for each.
    orthogonal = cover_from_rows([v << 1 for v in vectors], width, meter)
    assert not orthogonal['empty'] and orthogonal['offset'] == 0
    rows = []
    for normal in orthogonal['directions']:
        meter.tick('coordinate_tests', width)
        rows.append((normal << 1) | ((normal & offset).bit_count() & 1))
    return cover_from_rows(rows, width, meter)


def intersect(a, b, meter):
    if a['width'] != b['width']:
        raise ValueError('incompatible affine spaces')
    meter.tick('intersections')
    if a['empty'] or b['empty']:
        return empty_cover(a['width'])
    return cover_from_rows(a['equations']+b['equations'], a['width'], meter)


def hull(a, b, meter):
    if a['width'] != b['width']:
        raise ValueError('incompatible affine spaces')
    meter.tick('hulls')
    if a['empty']:
        return b
    if b['empty']:
        return a
    difference = meter.xor(a['offset'], b['offset'])
    return cover_from_span(a['offset'], a['directions']+b['directions']+[difference], a['width'], meter)


def contains(cover, value):
    return not cover['empty'] and all(((row & (1 | (value << 1))).bit_count() & 1) == 0
                                    for row in cover['equations'])


def lift_rows(rows, observed, meter):
    lifted = []
    width_bound = max(len(observed)+1, max(observed, default=-1)+2)
    for row in rows:
        out = row & 1
        for j, v in enumerate(observed):
            meter.tick('coordinate_tests', width_bound)
            out |= ((row >> (j+1)) & 1) << (v+1)
        lifted.append(out)
    return lifted


def projected_cover(result, observed, meter):
    width = len(observed)
    if result['status'] == 'complete':
        solutions = result['solutions']
        if not solutions:
            return empty_cover(width), 'verified_empty'
        points = []
        for solution in solutions:
            point = 0
            for j, v in enumerate(observed):
                meter.tick('coordinate_tests', max(width, solution.bit_length()))
                point |= ((solution >> v) & 1) << j
            points.append(point)
        return cover_from_span(points[0], [p ^ points[0] for p in points], width, meter), 'verified_solution_hull'
    expressions = result.get('expressions')
    if expressions is None:
        return cover_from_rows([], width, meter), 'full_space_fallback'
    offset, active = 0, 0
    for j, v in enumerate(observed):
        meter.tick('coordinate_tests', max(width, expressions[v].bit_length()))
        offset |= (expressions[v] & 1) << j
        active |= expressions[v] >> 1
    vectors = []
    while active:
        bit = active & -active
        active ^= bit
        coordinate = bit.bit_length()
        vector = 0
        for j, v in enumerate(observed):
            meter.tick('coordinate_tests', max(width, expressions[v].bit_length()))
            vector |= ((expressions[v] >> coordinate) & 1) << j
        vectors.append(vector)
    return cover_from_span(offset, vectors, width, meter), 'retained_chart'


def root_affine_rows(result, variables, meter):
    if result['status'] == 'complete':
        return projected_cover(result, list(range(variables)), meter)[0]['equations']
    expressions = result.get('expressions')
    if expressions is None:
        return []
    rows = []
    for v, expression in enumerate(expressions):
        row = meter.xor(1 << (v+1), expression)
        if row:
            rows.append(row)
    return reduced_rows(rows, variables, meter)


def case_closure(variables, equations, observed, *, split_bits=None, split_masks=None, degree=2,
                 caps=None, per_call_caps=None):
    integer(variables, 'variables')
    integer(degree, 'degree', 1)
    limits = dict(STAGE_CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown stage cap')
        limits.update(caps)
    for name, value in limits.items():
        integer(value, name)
    call_caps = dict(closure.DEFAULT_CAPS)
    if per_call_caps:
        if set(per_call_caps)-set(call_caps):
            raise ValueError('unknown per-call cap')
        call_caps.update(per_call_caps)
    for name, value in call_caps.items():
        integer(value, name)
    # Check explicit input bounds before constructing full-space directions
    # or coordinate masks, whose total bit size is quadratic in the width.
    def preflight_resource(reason):
        return dict(status='resource_limit', reason=reason, final_cover=None,
                    variables=variables, degree=degree, caps=limits, per_call_caps=call_caps,
                    calls=[], steps=[], sweeps=[], root_affine_rows=[],
                    work=dict(closure_calls=0), affine_work=dict(operations=0, bit_work_bound=0))

    if variables > call_caps['max_variables']:
        return preflight_resource('input_variables')
    if not isinstance(observed, list):
        raise ValueError('observed coordinates must be an explicit list')
    if len(observed) > call_caps['max_variables']:
        return preflight_resource('observed_width')
    if not isinstance(equations, (list, tuple)):
        raise ValueError('equations must be an explicit list')
    if len(equations) > call_caps['max_equations']:
        return preflight_resource('input_equations')
    term_count = 0
    for g in equations:
        if not isinstance(g, (list, tuple)):
            raise ValueError('equations must contain explicit monomial lists')
        if len(g) > call_caps['max_polynomial_terms']:
            return preflight_resource('input_polynomial_terms')
        term_count += len(g)
        if term_count > min(call_caps['max_term_operations'], limits['max_term_operations']):
            return preflight_resource('input_term_operations')
    if (not isinstance(observed, list) or len(set(observed)) != len(observed) or
        any(type(v) is not int or not 0 <= v < variables for v in observed)):
        raise ValueError('observed coordinates must be distinct valid variables')
    if split_bits is not None and split_masks is not None:
        raise ValueError('choose bit positions or affine linear masks, not both')
    if split_masks is None:
        if split_bits is None:
            if len(observed) > limits['max_split_masks']:
                return preflight_resource('split_masks')
            split_bits = list(range(len(observed)))
        if isinstance(split_bits, list) and len(split_bits) > limits['max_split_masks']:
            return preflight_resource('split_masks')
        if (not isinstance(split_bits, list) or len(set(split_bits)) != len(split_bits) or
            any(type(j) is not int or not 0 <= j < len(observed) for j in split_bits)):
            raise ValueError('split bits must be distinct observed positions')
        split_masks = [1 << bit for bit in split_bits]
    else:
        if not isinstance(split_masks, list):
            raise ValueError('split masks must be an explicit list')
        if len(split_masks) > limits['max_split_masks']:
            return preflight_resource('split_masks')
        if any(type(mask) is not int or not 0 <= mask < 1 << len(observed) for mask in split_masks):
            raise ValueError('split masks must be observed-coordinate masks; repetitions are allowed')
    original = [tuple(g) for g in equations]
    result = dict(variables=variables, observed=observed, split_bits=split_bits, split_masks=split_masks,
                  degree=degree, caps=limits, per_call_caps=call_caps,
                  original_equations_sha256=digest(original), calls=[], steps=[], sweeps=[])
    affine = AffineMeter(limits)
    work = {key: 0 for key in TRACKED}
    work.update(closure_calls=0, all_closure_counters={}, root_refreshes=0,
                branch_calls=0, strict_projection_gains=0, skipped_fixed_bits=0,
                schedule_validation_entries=len(split_masks),
                schedule_validation_bit_bound=len(split_masks)*(len(observed)+1))
    result.update(work=work, affine_work=affine.work)
    current = dict(width=len(observed), empty=False, offset=0,
                   directions=[1 << i for i in range(len(observed))],
                   equations=[], dimension=len(observed))
    root_rows = []

    def call(role, extra):
        if work['closure_calls'] >= limits['max_calls']:
            raise StageLimit('calls')
        local = dict(call_caps)
        for key in TRACKED:
            left = limits['max_'+key]-work[key]
            if left <= 0:
                raise StageLimit('cumulative_'+key)
            local['max_'+key if key != 'completed_rounds' else 'max_rounds'] = min(
                local['max_'+key if key != 'completed_rounds' else 'max_rounds'], left)
        rows = root_rows+extra
        added = [closure.affine_to_polynomial(row) for row in rows]
        answer = closure.linear_closure(variables, original+added, degree, caps=local)
        work['closure_calls'] += 1
        work['branch_calls'] += int(role == 'branch')
        work['root_refreshes'] += int(role == 'refresh')
        for key in TRACKED:
            work[key] += answer['work'][key]
            assert work[key] <= limits['max_'+key]
        for key, value in answer['work'].items():
            if key.startswith('maximum_'):
                work['all_closure_counters'][key] = max(work['all_closure_counters'].get(key, 0), value)
            else:
                work['all_closure_counters'][key] = work['all_closure_counters'].get(key, 0)+value
        index = len(result['calls'])
        result['calls'].append(dict(role=role, added_affine_rows=rows,
                                    immutable_original_equation_count=len(original), result=answer))
        return answer, index

    def absorb_root(answer):
        nonlocal root_rows, current
        fresh_rows = root_affine_rows(answer, variables, affine)
        new_root = reduced_rows(root_rows+fresh_rows, variables, affine)
        new_cover, source = projected_cover(answer, observed, affine)
        merged = intersect(current, new_cover, affine)
        # Commit only complete sound updates. A helper cap cannot partially
        # install a newly derived row list or discard the prior covering set.
        root_rows, current = new_root, merged
        return source

    try:
        base, base_index = call('baseline', [])
        absorb_root(base)
        result.update(baseline_call=base_index, baseline_cover=current.copy())
        if current['empty']:
            return dict(result, status='empty', reason='root_verified_empty', final_cover=current, root_affine_rows=root_rows)
        for sweep in range(limits['max_sweeps']):
            start_rank = current['dimension']
            start_step = len(result['steps'])
            for mask in split_masks:
                if current['empty']:
                    break
                varying = False
                for vector in current['directions']:
                    affine.tick('direction_tests', len(observed))
                    varying |= bool((vector & mask).bit_count() & 1)
                if not varying:
                    work['skipped_fixed_bits'] += 1
                    continue
                before = current.copy()
                branch_covers, branch_records = [], []
                for value in (0, 1):
                    pin = (mask << 1) | value
                    known = cover_from_rows(current['equations']+[pin], len(observed), affine)
                    if known['empty']:
                        branch_covers.append(known)
                        branch_records.append(dict(value=value, call=None, cover=known, source='known_empty'))
                        continue
                    extra = lift_rows(known['equations'], observed, affine)
                    answer, index = call('branch', extra)
                    candidate, source = projected_cover(answer, observed, affine)
                    covered = intersect(known, candidate, affine)
                    branch_covers.append(covered)
                    branch_records.append(dict(value=value, call=index, cover=covered, source=source))
                merged_hull = hull(*branch_covers, affine)
                updated = intersect(current, merged_hull, affine)
                gained = updated['empty'] or updated['dimension'] < current['dimension']
                record = dict(sweep=sweep, linear_mask=mask,
                              bit=mask.bit_length()-1 if mask.bit_count() == 1 else None,
                              before=before, branches=branch_records,
                              union_hull=merged_hull, merged_cover=updated, strict_gain=gained)
                current = updated
                result['steps'].append(record)
                if gained:
                    work['strict_projection_gains'] += 1
                    if current['empty']:
                        break
                    # All previously acquired internal affine rows are kept;
                    # only projected consequences common to both cases lift.
                    extra = lift_rows(current['equations'], observed, affine)
                    root_rows = reduced_rows(root_rows+extra, variables, affine)
                    answer, index = call('refresh', [])
                    source = absorb_root(answer)
                    record.update(refresh_call=index, after_refresh=current.copy(), refresh_source=source)
            result['sweeps'].append(dict(sweep=sweep, initial_rank=start_rank,
                                         final_rank=current['dimension'], start_step=start_step,
                                         end_step=len(result['steps']), closure_calls=work['closure_calls'],
                                         cover=current.copy()))
            if current['empty']:
                return dict(result, status='empty', reason='both_cases_verified_empty', final_cover=current, root_affine_rows=root_rows)
            if current['dimension'] == start_rank:
                return dict(result, status='stalled', reason='no_projected_rank_gain', final_cover=current, root_affine_rows=root_rows)
        return dict(result, status='sweep_limit', reason='declared_sweeps_finished', final_cover=current, root_affine_rows=root_rows)
    except StageLimit as exc:
        return dict(result, status='resource_limit', reason=str(exc), final_cover=current, root_affine_rows=root_rows)


def chart_for_cover(circuit, cover):
    expressions = [1 << (v+1) for v in range(circuit['variables'])]
    for j, variable in enumerate(circuit['x_variables']):
        expressions[variable] = (cover['offset'] >> j) & 1
        for k, direction in enumerate(cover['directions']):
            expressions[variable] |= ((direction >> j) & 1) << (k+1)
    return dict(status='sound_affine_cover', reason='case_projection', expressions=expressions)


def divisor_readout(circuit, cover, *, max_candidates=16):
    if cover is None:
        return dict(status='resource_limit', reason='no_explicit_affine_cover')
    if cover['empty']:
        return dict(status='complete', reason='verified_empty_cover', count=0, factor_pairs=[], candidates=[],
                    work=dict(candidate_divisions=0))
    return presentations.projected_divisor_readout(circuit, chart_for_cover(circuit, cover),
                                                   max_candidates=max_candidates)


def all_points(cover):
    if cover['empty']:
        return []
    points = [cover['offset']]
    for direction in cover['directions']:
        points += [v ^ direction for v in points]
    assert len(set(points)) == len(points)
    return sorted(points)


def synthetic_checks():
    declarations = [
        ('gated_product', 4, [(3,), (4, 5), (8, 6)], 0, 16),
        ('one_empty_branch', 2, [(0, 3)], 0, 3),
        ('absorption', 4, [(4, 3), (8, 5)], 0, (4 << 1) | (8 << 1)),
    ]
    records = []
    for name, variables, equations, split, expected_affine in declarations:
        solutions = [x for x in range(1 << variables) if not any(closure.evaluate(g, x) for g in equations)]
        result = case_closure(variables, equations, list(range(variables)), split_bits=[split], caps={'max_sweeps': 1})
        assert result['baseline_cover']['dimension'] == variables
        assert result['final_cover']['dimension'] < variables
        assert all(contains(result['final_cover'], x) for x in solutions)
        assert all(((expected_affine & (1 | (x << 1))).bit_count() & 1) == 0
                   for x in all_points(result['final_cover']))
        rechecked = [x for x in all_points(result['final_cover']) if not any(closure.evaluate(g, x) for g in equations)]
        assert rechecked == solutions
        records.append(dict(name=name, variables=variables, equations=equations,
                            solutions=solutions, proved_affine_row=expected_affine, result=result,
                            rechecked_candidates=rechecked))
    return records


def checks():
    synthetic = synthetic_checks()
    models = []
    summary = dict(models=0, synthetic_controls=len(synthetic), initial_ranks=[], final_ranks=[],
                   status_counts={}, strict_projection_gains=0, closure_calls=0,
                   actual_solution_cover_checks=0, completed_baseline_readouts=0,
                   completed_final_readouts=0, capped_final_readouts=0)
    for N, alpha, beta in MODELS:
        for seed in SEEDS:
            plan = presentations.compression_plan(alpha, beta, seed)
            circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan)
            assert circuit['status'] == 'built'
            result = case_closure(circuit['variables'], circuit['equations'], circuit['x_variables'],
                                  per_call_caps=circuit['caps'])
            literal = presentations.literal_pairs(N, alpha, beta, {})
            assert 'baseline_cover' in result
            for x, y in literal:
                assignment = presentations.simulate(circuit, x, y)
                assert not any(closure.evaluate(g, assignment) for g in circuit['equations'])
                for cover in [result['baseline_cover'], result['final_cover']]+[
                        step['merged_cover'] for step in result['steps']]:
                    assert contains(cover, x)
                    summary['actual_solution_cover_checks'] += 1
                for row in result['root_affine_rows']:
                    assert ((row & (1 | (assignment << 1))).bit_count() & 1) == 0
            baseline = divisor_readout(circuit, result['baseline_cover'])
            final = divisor_readout(circuit, result['final_cover'])
            for readout in (baseline, final):
                if readout['status'] == 'complete':
                    assert sorted(readout['factor_pairs']) == literal
                else:
                    assert 'count' not in readout
            summary['models'] += 1
            summary['initial_ranks'].append(result['baseline_cover']['dimension'])
            summary['final_ranks'].append(result['final_cover']['dimension'])
            summary['status_counts'][result['status']] = summary['status_counts'].get(result['status'], 0)+1
            summary['strict_projection_gains'] += result['work']['strict_projection_gains']
            summary['closure_calls'] += result['work']['closure_calls']
            summary['completed_baseline_readouts'] += int(baseline['status'] == 'complete')
            summary['completed_final_readouts'] += int(final['status'] == 'complete')
            summary['capped_final_readouts'] += int(final['status'] != 'complete')
            models.append(dict(N=N, alpha=alpha, beta=beta, seed=seed, plan=plan,
                               circuit_build_work=circuit['build_work'], circuit_digest=circuit['circuit_digest'],
                               literal_pairs=literal, result=result,
                               baseline_readout=baseline, final_readout=final))
            print(json.dumps(dict(N=N, seed=seed, initial_rank=result['baseline_cover']['dimension'],
                                  final_rank=result['final_cover']['dimension'], status=result['status'],
                                  calls=result['work']['closure_calls'], final_readout=final['status'])), flush=True)
    cap_records = []
    toy = synthetic[0]
    for kwargs in ({'max_calls': 0}, {'max_calls': 2}, {'max_term_operations': 0},
                   {'max_affine_operations': 0}, {'max_affine_bit_work': 0}, {'max_sweeps': 0}):
        r = case_closure(toy['variables'], toy['equations'], list(range(toy['variables'])), split_bits=[0], caps=kwargs)
        assert r['status'] in ('resource_limit', 'sweep_limit')
        assert r['final_cover'] is None or all(contains(r['final_cover'], x) for x in toy['solutions'])
        cap_records.append(dict(overrides=kwargs, result=r))
    # Per-call exhaustion still yields a sound known branch cover; the cap
    # must not turn that branch into an empty set.
    fallback = case_closure(toy['variables'], toy['equations'], list(range(toy['variables'])),
                            split_bits=[0], caps={'max_sweeps': 1}, per_call_caps={'max_rounds': 0})
    assert fallback['final_cover']['dimension'] == toy['variables']
    assert all(contains(fallback['final_cover'], x) for x in toy['solutions'])
    cap_records.append(dict(per_call_overrides={'max_rounds': 0}, result=fallback))
    preflight = case_closure(toy['variables'], toy['equations'], list(range(toy['variables'])),
                             per_call_caps={'max_variables': 0})
    assert preflight['status'] == 'resource_limit' and preflight['final_cover'] is None
    assert preflight['work']['closure_calls'] == 0
    cap_records.append(dict(per_call_overrides={'max_variables': 0}, result=preflight))
    mask_cap = case_closure(toy['variables'], toy['equations'], list(range(toy['variables'])),
                            split_masks=[0, 0], caps={'max_split_masks': 1})
    assert mask_cap['status'] == 'resource_limit' and mask_cap['final_cover'] is None
    cap_records.append(dict(overrides={'max_split_masks': 1}, split_masks=[0, 0], result=mask_cap))
    # Generic affine-form interface control on the same declared toy, with
    # no new arithmetic model or random mask selection.
    affine_mask = case_closure(toy['variables'], toy['equations'], list(range(toy['variables'])),
                               split_masks=[3, 3, 0], caps={'max_sweeps': 1})
    assert all(contains(affine_mask['final_cover'], x) for x in toy['solutions'])
    summary['resource_controls'] = len(cap_records)
    return dict(schema='affine-case-closure-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={Path(m.__file__).name: sha256(Path(m.__file__).read_bytes()).hexdigest()
                              for m in (closure, presentations)},
                declared_models=MODELS, seeds=SEEDS, degree=2, stage_caps=STAGE_CAPS,
                candidate_threshold=dict(maximum_rank=4, maximum_candidates=16),
                selection_scope='Declared direct canonical/seed0 grid, unchanged degree2 caps, no rescue.',
                synthetic_controls=synthetic, affine_mask_control=affine_mask,
                models=models, resource_records=cap_records, summary=summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results')/'affine-case-checks.json')
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
