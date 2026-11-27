#!/usr/bin/env python3
"""Dynamic singleton/pair affine splits with one shared trial budget.

Every direction uses the current cover's actual free factor coordinates.
The frozen one-split wrapper is reused, so repeated baseline acquisition is
charged. Counts and hashes never substitute for exact affine operations.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import random

import affine_case_closure as cases
import adder_presentations as presentations
import boolean_linear_closure as closure


MODELS = [(2491, 6, 6), (10403, 7, 7), (60491, 8, 8)]
SEEDS = [0, 1]
ATTEMPTS = 8
RANDOM_WORD_CAP = 128


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def fraction(x):
    return [x.numerator, x.denominator]


class SamplingLimit(Exception):
    pass


class PairSampler:
    def __init__(self, seed, *, max_words=RANDOM_WORD_CAP, max_width=4096):
        cases.integer(seed, 'seed')
        cases.integer(max_words, 'max_words')
        cases.integer(max_width, 'max_width')
        self.rng = random.Random(seed)
        self.seed, self.max_words, self.max_width = seed, max_words, max_width
        self.words = []
        self.work = dict(raw_words=0, random_bits=0, rejected_words=0,
                         bounded_draws=0, coordinate_validation_entries=0,
                         coordinate_validation_bit_bound=0,
                         explicit_mask_bit_work_bound=0, completed_pairs=0)

    def below(self, bound):
        width = (bound-1).bit_length()
        while True:
            if len(self.words) >= self.max_words:
                raise SamplingLimit('random_words')
            value = self.rng.getrandbits(width)
            accepted = value < bound
            self.words.append(dict(bound=bound, bits=width, value=value, accepted=accepted))
            self.work['raw_words'] += 1
            self.work['random_bits'] += width
            self.work['rejected_words'] += int(not accepted)
            if accepted:
                self.work['bounded_draws'] += 1
                return value

    def direction(self, coordinates, ambient_width):
        cases.integer(ambient_width, 'ambient_width', 1)
        if ambient_width > self.max_width:
            raise SamplingLimit('sampler_width')
        if not isinstance(coordinates, list) or len(coordinates) < 2:
            raise ValueError('at least two explicit free coordinates required')
        if len(coordinates) > ambient_width:
            raise ValueError('more coordinate positions than ambient coordinates')
        previous = -1
        for coordinate in coordinates:
            self.work['coordinate_validation_entries'] += 1
            self.work['coordinate_validation_bit_bound'] += 4*max(1, ambient_width.bit_length())
            if type(coordinate) is not int or not previous < coordinate < ambient_width:
                raise ValueError('coordinates must be increasing valid ambient positions')
            previous = coordinate
        rank = len(coordinates)
        start = len(self.words)
        i = self.below(rank+1)
        compressed_j = self.below(rank)
        j = compressed_j+(compressed_j >= i)
        labels = sorted((i, j))
        positions = [coordinates[label-1] for label in labels if label]
        mask = 0
        for position in positions:
            mask ^= 1 << position
            self.work['explicit_mask_bit_work_bound'] += 2*ambient_width
        self.work['completed_pairs'] += 1
        return dict(rank=rank, ordered_labels=[i, j], unordered_labels=labels,
                    factor_bit_positions=positions, mask=mask,
                    raw_word_start=start, raw_word_end=len(self.words))


def free_coordinates(cover, meter):
    if cover['empty']:
        return []
    pivots = set()
    width = cover['width']
    for row in cover['equations']:
        meter.tick('row_tests', width+1)
        assert row != 1
        if row:
            pivots.add(row.bit_length()-2)
    coordinates = []
    for bit in range(width):
        meter.tick('coordinate_tests', width+1)
        if bit not in pivots:
            coordinates.append(bit)
    assert len(coordinates) == cover['dimension']
    return coordinates


def dynamic_sparse_cover(variables, equations, observed, *, seed, max_attempts=ATTEMPTS,
                         max_random_words=RANDOM_WORD_CAP, caps=None, per_call_caps=None):
    """Consequence probe; no factor values or diagnostic solution set enter."""
    cases.integer(max_attempts, 'max_attempts')
    if max_attempts > ATTEMPTS:
        raise ValueError('this bounded probe permits at most eight attempts')
    limits = dict(cases.STAGE_CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown shared cap')
        limits.update(caps)
    for key, value in limits.items():
        cases.integer(value, key)
    single_caps = dict(closure.DEFAULT_CAPS)
    if per_call_caps:
        if set(per_call_caps)-set(single_caps):
            raise ValueError('unknown single-call cap')
        single_caps.update(per_call_caps)
    for key, value in single_caps.items():
        cases.integer(value, key)
    cases.integer(variables, 'variables')
    input_work = dict(equation_shape_checks=0, monomial_checks=0, copied_equations=0,
                      copied_terms=0, observed_coordinate_checks=0)

    def preflight_resource(reason):
        return dict(status='resource_limit', reason=reason, final_cover=None,
                    baseline_cover=None, attempts=[], batches=[], input_work=input_work)

    if variables > single_caps['max_variables']:
        return preflight_resource('input_variables')
    if not isinstance(observed, list):
        raise ValueError('observed coordinates must be an explicit list')
    if len(observed) > single_caps['max_variables']:
        return preflight_resource('observed_width')
    seen = set()
    for variable in observed:
        input_work['observed_coordinate_checks'] += 1
        if type(variable) is not int or not 0 <= variable < variables or variable in seen:
            raise ValueError('observed coordinates must be distinct valid variables')
        seen.add(variable)
    if not isinstance(equations, (list, tuple)):
        raise ValueError('equations must be an explicit list')
    if len(equations) > single_caps['max_equations']:
        return preflight_resource('input_equations')
    term_count = 0
    for polynomial in equations:
        input_work['equation_shape_checks'] += 1
        if not isinstance(polynomial, (list, tuple)):
            raise ValueError('polynomials must be explicit monomial lists')
        if len(polynomial) > single_caps['max_polynomial_terms']:
            return preflight_resource('input_polynomial_terms')
        term_count += len(polynomial)
        if term_count > min(single_caps['max_term_operations'], limits['max_term_operations']):
            return preflight_resource('input_terms')
    for polynomial in equations:
        for monomial in polynomial:
            input_work['monomial_checks'] += 1
            if type(monomial) is not int or monomial < 0 or monomial.bit_length() > variables or monomial.bit_count() > 2:
                raise ValueError('monomial outside the quadratic Boolean system')
    original = [tuple(poly) for poly in equations]
    input_work.update(copied_equations=len(original), copied_terms=term_count)
    total = {key: 0 for key in cases.TRACKED}
    total.update(closure_calls=0, case_affine_operations=0, case_affine_bit_work=0,
                 repeated_baseline_calls=0, all_closure_counters={},
                 installed_rank_gains=0, generated_directions=0,
                 completed_attempts=0, free_coordinate_acquisitions=0)
    outer = cases.AffineMeter(limits)
    sampler = PairSampler(seed, max_words=max_random_words)
    result = dict(variables=variables, observed=observed, seed=seed,
                  max_attempts=max_attempts, max_random_words=max_random_words,
                  caps=limits, per_call_caps=single_caps, degree=2,
                  immutable_original_sha256=digest(original), attempts=[], batches=[],
                  work=total, outer_affine_work=outer.work, sampling_work=sampler.work,
                  random_words=sampler.words, baseline_cover=None, input_work=input_work)
    current, root_rows = None, []

    def update_outer_limit():
        outer.caps = dict(limits,
                          max_affine_operations=limits['max_affine_operations']-total['case_affine_operations'],
                          max_affine_bit_work=limits['max_affine_bit_work']-total['case_affine_bit_work'])

    def remaining_caps():
        local = dict(limits, max_sweeps=1)
        local['max_calls'] = limits['max_calls']-total['closure_calls']
        if local['max_calls'] <= 0:
            raise cases.StageLimit('shared_calls')
        for key in cases.TRACKED:
            local['max_'+key] = limits['max_'+key]-total[key]
            if local['max_'+key] <= 0:
                raise cases.StageLimit('shared_'+key)
        local['max_affine_operations'] -= total['case_affine_operations']+outer.work['operations']
        local['max_affine_bit_work'] -= total['case_affine_bit_work']+outer.work['bit_work_bound']
        if min(local['max_affine_operations'], local['max_affine_bit_work']) <= 0:
            raise cases.StageLimit('shared_affine_work')
        return local

    def consume(answer):
        work = answer['work']
        total['closure_calls'] += work.get('closure_calls', 0)
        for key in cases.TRACKED:
            total[key] += work.get(key, 0)
            assert total[key] <= limits['max_'+key]
        total['case_affine_operations'] += answer['affine_work']['operations']
        total['case_affine_bit_work'] += answer['affine_work']['bit_work_bound']
        for key, value in work.get('all_closure_counters', {}).items():
            if key.startswith('maximum_'):
                total['all_closure_counters'][key] = max(total['all_closure_counters'].get(key, 0), value)
            else:
                total['all_closure_counters'][key] = total['all_closure_counters'].get(key, 0)+value
        assert total['closure_calls'] <= limits['max_calls']
        assert total['case_affine_operations']+outer.work['operations'] <= limits['max_affine_operations']
        assert total['case_affine_bit_work']+outer.work['bit_work_bound'] <= limits['max_affine_bit_work']
        update_outer_limit()

    def invoke(mask, role):
        nonlocal current, root_rows
        update_outer_limit()
        projected_rows = [] if current is None else cases.lift_rows(current['equations'], observed, outer)
        inherited = cases.reduced_rows(root_rows+projected_rows, variables, outer)
        added = [closure.affine_to_polynomial(row) for row in inherited]
        local = remaining_caps()
        local['max_sweeps'] = 0 if mask is None else 1
        answer = cases.case_closure(variables, original+added, observed, degree=2,
                                    split_masks=[] if mask is None else [mask],
                                    caps=local, per_call_caps=single_caps)
        consume(answer)  # Failed calls are paid before deciding whether to install.
        record = dict(role=role, mask=mask, inherited_affine_rows=inherited,
                      immutable_original_equations=len(original), result=answer, installed=False)
        index = len(result['batches'])
        result['batches'].append(record)
        if role != 'baseline':
            total['repeated_baseline_calls'] += sum(c['role'] == 'baseline' for c in answer['calls'])
        if answer['status'] == 'resource_limit' or answer['final_cover'] is None:
            raise cases.StageLimit('inner_'+answer['reason'])
        candidate = answer['final_cover']
        merged = candidate if current is None else cases.intersect(current, candidate, outer)
        lifted = cases.lift_rows(merged['equations'], observed, outer)
        new_rows = cases.reduced_rows(root_rows+answer['root_affine_rows']+lifted, variables, outer)
        # Neither current nor root_rows changes until every merge operation
        # and its budget check finishes. A late cap retains the previous pair.
        old_rank = None if current is None else current['dimension']
        current, root_rows = merged, new_rows
        record.update(installed=True, installed_cover=current.copy(), retained_root_rows=root_rows)
        if old_rank is not None and (current['empty'] or current['dimension'] < old_rank):
            total['installed_rank_gains'] += 1
        return index

    def finish(status, reason):
        total['combined_affine_operations'] = total['case_affine_operations']+outer.work['operations']
        total['combined_affine_bit_work'] = total['case_affine_bit_work']+outer.work['bit_work_bound']
        return dict(result, status=status, reason=reason, final_cover=current, root_affine_rows=root_rows)

    try:
        invoke(None, 'baseline')
        result['baseline_cover'] = current.copy()
        for index in range(max_attempts):
            if current['empty'] or current['dimension'] <= 1:
                return finish('small_cover', 'rank_at_most_one')
            update_outer_limit()
            coordinates = free_coordinates(current, outer)
            total['free_coordinate_acquisitions'] += 1
            attempt = dict(index=index, before=current.copy(), free_coordinates=coordinates,
                           root_rows_before=root_rows, raw_word_start=len(sampler.words), installed=False)
            result['attempts'].append(attempt)
            draw = sampler.direction(coordinates, len(observed))
            attempt.update(draw=draw, raw_word_end=len(sampler.words))
            total['generated_directions'] += 1
            # No conditional rejection or historical mask filtering occurs.
            nonconstant = False
            for vector in current['directions']:
                outer.tick('direction_tests', len(observed))
                nonconstant |= bool((vector & draw['mask']).bit_count() & 1)
            assert nonconstant
            batch = invoke(draw['mask'], 'attempt')
            attempt.update(batch=batch, installed=True, after=current.copy())
            total['completed_attempts'] += 1
        return finish('attempt_limit', 'declared_attempts_finished')
    except (cases.StageLimit, SamplingLimit) as exc:
        if result['attempts']:
            result['attempts'][-1]['raw_word_end'] = len(sampler.words)
        return finish('resource_limit', str(exc))


def sampler_laws():
    records = []
    ordered_pairs = difference_tests = 0
    for r in range(2, 9):
        fibers = {}
        for i in range(r+1):
            for j in range(r+1):
                if i == j:
                    continue
                mask = (0 if i == 0 else 1 << (i-1)) ^ (0 if j == 0 else 1 << (j-1))
                fibers[mask] = fibers.get(mask, 0)+1
                ordered_pairs += 1
        assert len(fibers) == comb(r+1, 2) and set(fibers.values()) == {2}
        by_weight = {}
        for delta in range(1, 1 << r):
            t = delta.bit_count()
            good = sum(not ((mask & delta).bit_count() & 1) for mask in fibers)
            expected = comb(r+1-t, 2)+comb(t, 2)
            assert good == expected and 3*good >= len(fibers)
            by_weight.setdefault(t, good)
            assert by_weight[t] == good
            difference_tests += 1
        minimum = min(Fraction(g, len(fibers)) for g in by_weight.values())
        assert minimum == Fraction(r//2, 2*(r//2)+1)
        records.append(dict(rank=r, ordered_pairs=r*(r+1), distinct_masks=len(fibers),
                            ordered_preimages_per_mask=2, good_counts_by_weight=by_weight,
                            minimum_rate=fraction(minimum)))
    # Non-coordinate direction vectors, but actual free ambient coordinates.
    meter = cases.AffineMeter(cases.STAGE_CAPS)
    chart = cases.cover_from_rows([11, 36], 5, meter)
    coordinates = free_coordinates(chart, meter)
    points = cases.all_points(chart)
    images = [sum(((x >> bit) & 1) << i for i, bit in enumerate(coordinates)) for x in points]
    assert sorted(images) == list(range(1 << chart['dimension']))
    return dict(records=records, ordered_label_pairs_checked=ordered_pairs,
                nonzero_difference_checks=difference_tests,
                nontrivial_chart=dict(cover=chart, free_coordinates=coordinates, points=points,
                                      coordinate_images=images))


def large_sampler_controls():
    records = []
    for width in (2048, 4096):
        coordinates = list(range(1, width-1))
        for seed in SEEDS:
            sampler = PairSampler(seed)
            draws = [sampler.direction(coordinates, width) for _ in range(2)]
            for draw in draws:
                assert draw['mask'].bit_count() in (1, 2)
                assert all(1 <= bit < width-1 for bit in draw['factor_bit_positions'])
            records.append(dict(observed_word_bits=width,
                                public_chart=dict(low_bit=1, high_bit=1,
                                                  free_range=[1, width-1], rank=width-2),
                                seed=seed, actual_draws=draws, work=sampler.work,
                                raw_words=sampler.words, dense_two_word_random_bits=2*width,
                                scope='Actual sparse sampler only; no N, closure, contraction or factorization.'))
    return records


def diagnostics(trial, literal):
    output = []
    for attempt in trial['attempts']:
        if 'draw' not in attempt:
            continue
        mask = attempt['draw']['mask']
        values = [(x & mask).bit_count() & 1 for x, _ in literal]
        same = len(set(values)) == 1
        actual_empty = 1-values[0] if same else None
        certified, completed_split = [], False
        if 'batch' in attempt:
            batch = trial['batches'][attempt['batch']]['result']
            for step in batch['steps']:
                completed_split = True
                for branch in step['branches']:
                    valid = [x for x, _ in literal if ((x & mask).bit_count() & 1) == branch['value']]
                    assert all(cases.contains(branch['cover'], x) for x in valid)
                    if branch['cover']['empty']:
                        assert not valid
                        certified.append(branch['value'])
        output.append(dict(attempt=attempt['index'], mask=mask, factor_values=values,
                           same_half=same, actual_empty_half=actual_empty,
                           completed_split=completed_split, certified_empty_halves=certified,
                           refuted_actual_empty=same and actual_empty in certified,
                           installed=attempt['installed'],
                           rank_gain=attempt['installed'] and attempt['after']['dimension'] < attempt['before']['dimension']))
    return output


def checks():
    laws = sampler_laws()
    dense_path = Path(__file__).with_name('results')/'random-affine-case-checks.json'
    dense = json.loads(dense_path.read_text())
    dense_index = {(r['N'], r['direction_seed']): r for r in dense['records']}
    records = []
    for N, alpha, beta in MODELS:
        plan = presentations.compression_plan(alpha, beta, None)
        circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan)
        for seed in SEEDS:
            trial = dynamic_sparse_cover(circuit['variables'], circuit['equations'], circuit['x_variables'],
                                          seed=seed, per_call_caps=circuit['caps'])
            # Diagnostic factors are acquired only after the public run.
            literal = presentations.literal_pairs(N, alpha, beta, {})
            assert len(literal) == 2
            for cover in [trial['baseline_cover'], trial['final_cover']]+[
                    a['after'] for a in trial['attempts'] if a['installed']]:
                assert cover is not None and all(cases.contains(cover, x) for x, _ in literal)
            for x, y in literal:
                full = presentations.simulate(circuit, x, y)
                assert all(((row & (1 | (full << 1))).bit_count() & 1) == 0 for row in trial['root_affine_rows'])
            baseline = cases.divisor_readout(circuit, trial['baseline_cover'], max_candidates=16)
            final = cases.divisor_readout(circuit, trial['final_cover'], max_candidates=16)
            for out in (baseline, final):
                assert out['status'] != 'complete' or sorted(out['factor_pairs']) == literal
                assert out['status'] == 'complete' or 'count' not in out
            diag = diagnostics(trial, literal)
            prior = dense_index[N, seed]
            comparison = dict(dense_initial_rank=prior['result']['baseline_cover']['dimension'],
                              dense_final_rank=prior['result']['final_cover']['dimension'],
                              dense_closure_calls=prior['result']['work']['closure_calls'],
                              dense_completed_splits=len(prior['diagnostics']),
                              dense_skipped_constant_masks=prior['result']['work']['skipped_fixed_bits'],
                              dense_random_bits=prior['source_random_bits'],
                              sparse_repeated_baselines=trial['work']['repeated_baseline_calls'],
                              scope='Same eight-attempt ceiling and initial presentation; different acquisition schedules and source laws.')
            records.append(dict(N=N, alpha=alpha, beta=beta, seed=seed,
                                compression_seed=None, construction_plan=plan,
                                build_work=circuit['build_work'], circuit_sha256=circuit['circuit_digest'],
                                trial=trial, baseline_readout=baseline, final_readout=final,
                                literal_pairs=literal, diagnostics=diag, dense_comparison=comparison))
            print(json.dumps(dict(N=N, seed=seed, initial_rank=trial['baseline_cover']['dimension'],
                                  final_rank=trial['final_cover']['dimension'], status=trial['status'],
                                  completed_attempts=trial['work']['completed_attempts'],
                                  calls=trial['work']['closure_calls'], final_readout=final['status'])), flush=True)
    # Same small synthetic system as the frozen case suite; only resource
    # routing is exercised here, not another arithmetic selection grid.
    toy_eq = [(3,), (4, 5), (8, 6)]
    solutions = [x for x in range(16) if not any(closure.evaluate(g, x) for g in toy_eq)]
    caps = []
    for overrides in ({'max_calls': 0}, {'max_calls': 1}, {'max_calls': 2},
                      {'max_term_operations': 0}, {'max_affine_operations': 0}, {'max_affine_bit_work': 0}):
        answer = dynamic_sparse_cover(4, toy_eq, list(range(4)), seed=0, caps=overrides)
        assert answer['status'] == 'resource_limit'
        assert answer['final_cover'] is None or all(cases.contains(answer['final_cover'], x) for x in solutions)
        caps.append(dict(overrides=overrides, result=answer))
    answer = dynamic_sparse_cover(4, toy_eq, list(range(4)), seed=0, max_random_words=0)
    assert answer['status'] == 'resource_limit' and answer['reason'] == 'random_words'
    assert answer['final_cover'] == answer['baseline_cover']
    caps.append(dict(max_random_words=0, result=answer))
    # Disclosed late-cap regression on the already published xy=1 toy.
    # Its completed one-attempt cost is492 helper bits;491 reaches and pays
    # the complete inner split but prevents the final outer installation.
    late_reference = dynamic_sparse_cover(2, [(0, 3)], [0, 1], seed=0, max_attempts=1)
    assert late_reference['work']['combined_affine_bit_work'] == 492
    late = dynamic_sparse_cover(2, [(0, 3)], [0, 1], seed=0, max_attempts=1,
                                 caps={'max_affine_bit_work': 491})
    assert late['status'] == 'resource_limit' and late['reason'] == 'affine_bit_work'
    assert late['batches'][-1]['result']['status'] != 'resource_limit'
    assert late['batches'][-1]['result']['final_cover']['dimension'] == 0
    assert not late['batches'][-1]['installed']
    assert late['final_cover'] == late['baseline_cover']
    assert late['root_affine_rows'] == late['batches'][0]['retained_root_rows']
    assert all(late['work'][key] == late_reference['work'][key] for key in cases.TRACKED+('closure_calls',))
    caps.append(dict(kind='late_outer_install', overrides={'max_affine_bit_work': 491},
                     threshold_scope='Chosen after inspecting the disclosed492-bit toy completion; no arithmetic grid change.',
                     reference=late_reference, result=late))
    width_sampler = PairSampler(0)
    try:
        width_sampler.direction([1, 2], 4097)
    except SamplingLimit as exc:
        assert str(exc) == 'sampler_width' and width_sampler.work['completed_pairs'] == 0
        caps.append(dict(kind='standalone_sampler_width', max_width=4096, requested_width=4097,
                         reason=str(exc), work=width_sampler.work))
    else:
        raise AssertionError('standalone sampler width cap missing')
    large = large_sampler_controls()
    diagnostics_flat = [d for r in records for d in r['diagnostics']]
    same_completed = [d for d in diagnostics_flat if d['same_half'] and d['completed_split']]
    refuted = sum(d['refuted_actual_empty'] for d in same_completed)
    summary = dict(trials=len(records), generated_directions=sum(r['trial']['work']['generated_directions'] for r in records),
                   completed_attempts=sum(r['trial']['work']['completed_attempts'] for r in records),
                   closure_calls=sum(r['trial']['work']['closure_calls'] for r in records),
                   repeated_baseline_calls=sum(r['trial']['work']['repeated_baseline_calls'] for r in records),
                   strict_installed_rank_gains=sum(r['trial']['work']['installed_rank_gains'] for r in records),
                   same_half_draws=sum(d['same_half'] for d in diagnostics_flat),
                   completed_same_half_splits=len(same_completed), refuted_empty_halves=refuted,
                   descriptive_refutation_fraction=fraction(Fraction(refuted, len(same_completed))) if same_completed else None,
                   baseline_complete=sum(r['baseline_readout']['status'] == 'complete' for r in records),
                   final_complete=sum(r['final_readout']['status'] == 'complete' for r in records),
                   ranks=[[r['N'], r['seed'], r['trial']['baseline_cover']['dimension'], r['trial']['final_cover']['dimension']] for r in records],
                   statuses=[r['trial']['status'] for r in records], resource_controls=len(caps),
                   sampler_law_ranks=len(laws['records']), sampler_law_differences=laws['nonzero_difference_checks'],
                   large_sampler_records=len(large), large_sampler_draws=sum(len(r['actual_draws']) for r in large))
    return dict(schema='sparse-case-closure-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={Path(m.__file__).name: sha256(Path(m.__file__).read_bytes()).hexdigest()
                              for m in (cases, presentations, closure)},
                dense_results_sha256=sha256(dense_path.read_bytes()).hexdigest(),
                declared_models=MODELS, seeds=SEEDS, maximum_attempts=ATTEMPTS,
                stage_caps=cases.STAGE_CAPS, maximum_random_words=RANDOM_WORD_CAP,
                sampler_laws=laws, large_sampler_controls=large, records=records,
                resource_records=caps, summary=summary,
                scope='Dynamic sparse directions with exact shared budgets; fixed seeds are diagnostics, not a refutation-rate theorem.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results')/'sparse-case-checks.json')
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
