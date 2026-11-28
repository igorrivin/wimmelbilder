#!/usr/bin/env python3
"""Independent finite-law, random-plan, and protected-boundary audit.

The four public seeds are reproducible pseudorandom controls. Literal cut
law controls concern ideal independent uniform proposal bits separately.
"""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import isqrt
from pathlib import Path
import random
from hashlib import sha256

import check_balanced_carry_tree as frozen_reference
from check_balanced_carry_tree import (
    binding, boundary_reference, hull_reference, affine_reference,
    row_scope, term_scope, profile, literal_list, as_terms, producer_terms,
    expected_profile, reference_interface,
    literal_consistent_pairs, independent_coalesce, independent_projection,
    validate_rows, literal_node_check,
)
from quadratic_phase_compiler import ResourceLimit

HERE = Path(__file__).resolve().parent


def cut_parameters(length):
    assert length >= 2
    low, high = (length + 2) // 3, 2 * length // 3
    cardinality = high - low + 1
    bits = (cardinality - 1).bit_length()
    return low, high, cardinality, bits


def proposal_limit(leaves):
    return (4 * max(1, leaves - 1) - 1).bit_length()


def local_incidence(scopes, lo, hi):
    """Literal cuts over actual occurrences inside this interval."""
    low, high, cardinality, _ = cut_parameters(hi - lo)
    variables = sorted({v for scope in scopes[lo:hi] for v in range(scope.bit_length()) if scope >> v & 1})
    contributions = []
    for variable in variables:
        positions = [i - lo for i in range(lo, hi) if scopes[i] >> variable & 1]
        first, last = positions[0], positions[-1]
        numerator = sum(first < cut <= last for cut in range(low, high + 1))
        assert numerator == max(0, min(high, last) - max(low, first + 1) + 1)
        contributions.append(dict(variable=variable, first=first, last=last, numerator=numerator))
    histogram = Counter()
    for cut in range(low, high + 1):
        left = right = 0
        for scope in scopes[lo:lo+cut]: left |= scope
        for scope in scopes[lo+cut:hi]: right |= scope
        histogram[(left & right).bit_count()] += 1
    numerator = sum(item['numerator'] for item in contributions)
    assert numerator == sum(value * count for value, count in histogram.items())
    return dict(numerator=numerator, denominator=cardinality,
                variables=contributions, crossing_histogram=dict(histogram))


def ideal_sampler_law(cardinality, attempts):
    """Exact finite rejection law, including failure mass; no simulation."""
    assert cardinality >= 1 and attempts >= 1
    bits = (cardinality - 1).bit_length()
    alphabet = 1 << bits
    rejection = Fraction(alphabet-cardinality, alphabet)
    one_outcome = sum((rejection**j / alphabet for j in range(attempts)), Fraction())
    cap = rejection**attempts
    assert cardinality * one_outcome + cap == 1
    assert cap <= Fraction(1, 2**attempts)
    return dict(bits=bits, alphabet=alphabet, outcome=one_outcome, cap=cap)


def check_preprocessing(built, result):
    # The random compiler publishes an empty mutable plan from input onward.
    # Frozen algebra verification must not mistake this for completed source
    # acquisition. We check actual plan completion independently below.
    view = dict(result)
    view.pop('tree_plan', None)
    return frozen_reference.check_preprocessing(built, view)


def inspect_tree(built, result, *, literal=False):
    variables, width = built['variables'], built['alpha']
    prep, counts = check_preprocessing(built, result)
    hull_checks = hull_reference.inspect_hull_trace(result, variables)
    counts.update({f'hull_{key}': value for key, value in hull_checks.items()})
    if prep is None:
        assert not result['trace']
        counts.update(check_unstarted_plan(result))
        return counts
    certificates = result.get('source_certificates', [])
    leaves = [certificate['normalized_pieces'] for certificate in certificates]
    scopes = [term_scope(terms) for terms in leaves]
    plan = result['tree_plan']
    counts.update(check_random_plan(scopes, prep['variables'], width, result))
    if not plan.get('complete', False):
        assert not result['trace']
        if result['status'] == 'complete':
            assert result['boundary']['zero'] and result['zero_reason'] == 'empty_source_list'
        else:
            assert result['status'] == 'resource_limit' and 'boundary' not in result
        return counts
    counts['ownership_plans'] += 1
    counts['private_owners'] += sum(len(node['private']) for node in plan['nodes'])
    postorder = []
    def visit(index):
        for child in plan['nodes'][index]['children']:
            visit(child)
        postorder.append(index)
    visit(plan['root'])
    assert [event['node_id'] for event in result['trace']] == postorder[:len(result['trace'])]
    completed, used_private = {}, set()
    for event in result['trace']:
        index = event['node_id']
        node = plan['nodes'][index]
        assert event['completed'] is True
        assert event['interval'] == [node['lo'], node['hi']]
        assert event['children'] == node['children'] and event['private_order'] == node['private']
        assert event['cut_id'] == node.get('cut_id')
        assert event['protected_scope'] == plan['protected_scope']
        assert event['planned_boundary_scope'] == node['boundary_scope']
        denominator = None
        if node['children']:
            left_event, right_event = [completed[i] for i in node['children']]
            left, right = as_terms(left_event['output_rows']), as_terms(right_event['output_rows'])
            assert left and right
            assert event['child_profiles'] == [left_event['output_profile'], right_event['output_profile']]
            acquired = reference_interface(left, right, variables)
            wanted = dict(shared_scope=acquired['shared_mask'], shared_variables=acquired['shared_mask'].bit_count(),
                          left_trace_ranks=list(map(len, acquired['left_traces'])),
                          right_trace_ranks=list(map(len, acquired['right_traces'])),
                          max_left_trace_rank=acquired['left_max_rank'], max_right_trace_rank=acquired['right_max_rank'],
                          common_rows=list(acquired['core_rows']), common_rank=len(acquired['core_rows']),
                          omega_upper=acquired['omega_bound'])
            assert event['interface'] == wanted
            cut = result['random_ledger']['cuts'][event['cut_id']]
            raw_shared = sum(1 << entry['variable'] for entry in cut['local_occurrences'] if entry['crosses'])
            assert not wanted['shared_scope'] & ~raw_shared
            assert wanted['shared_variables'] <= cut['shared_at_cut']
            counts['actual_interface_incidence_bounds'] += 1
            raw, overlaps = literal_consistent_pairs(left, right, variables)
            assert event['raw_pairs'] == len(left) * len(right)
            assert event['raw_consistent_pairs'] == len(raw)
            assert event['raw_rank_histogram'] == [list(x) for x in sorted(Counter(len(t['rows']) for t in raw).items())]
            assert event['raw_overlap_histogram'] == [list(x) for x in sorted(Counter(overlaps).items())]
            assert event['raw_phi'] == profile(raw)
            omega = max(overlaps) - min(overlaps) if overlaps else 0
            assert event['observed_overlap_spread'] == omega
            if overlaps:
                assert omega <= wanted['omega_upper']
                assert profile(raw) <= (1 << omega) * profile(left) * profile(right)
                counts['nonzero_join_profile_bounds'] += 1
            else:
                assert profile(raw) == 0
                counts['zero_join_profiles'] += 1
            terms = independent_coalesce(raw, variables)
            assert profile(terms) <= profile(raw)
            denominator = profile(left) + profile(right)
            counts['raw_pairs_reduced_independently'] += len(left) * len(right)
            counts['interface_bounds_checked'] += 1
        else:
            terms = leaves[node['lo']] if node['hi'] > node['lo'] else as_terms([[]])
            assert event['child_profiles'] == []
            assert event['source_index'] == (certificates[node['lo']]['source_index'] if leaves else None)
            assert event['raw_pairs'] == event['raw_consistent_pairs'] == 0
        assert event['pre_projection_rows'] == [t['rows'] for t in terms]
        assert event['pre_projection_profile'] == expected_profile(terms)
        elimination_index = 0
        for variable in node['private']:
            if not terms:
                break
            before_phi = profile(terms)
            terms = independent_projection(terms, variable, variables)
            actual = event['eliminations'][elimination_index]
            assert actual == dict(variable=variable, profile=expected_profile(terms), output_rows=[t['rows'] for t in terms])
            assert profile(terms) <= before_phi
            assert variable >= width and variable not in used_private
            used_private.add(variable)
            elimination_index += 1
            counts['private_projections_checked'] += 1
        assert len(event['eliminations']) == elimination_index
        assert event['output_rows'] == [t['rows'] for t in terms]
        for term in terms:
            validate_rows(term['rows'], variables)
        assert event['output_profile'] == expected_profile(terms)
        assert event['output_scope'] == term_scope(terms)
        assert not term_scope(terms) & ~node['boundary_scope']
        ratio = None if denominator is None else dict(numerator=profile(terms), denominator=denominator)
        assert event['profile_ratio'] == ratio
        expected_term_ratio = None if denominator is None else dict(numerator=len(terms), denominator=sum(p['terms'] for p in event['child_profiles']))
        assert event['term_ratio'] == expected_term_ratio
        if ratio is not None:
            assert denominator > 0
            counts['exact_profile_ratios'] += 1
            counts['profile_ratios_above_one'] += profile(terms) > denominator
        assert profile(terms) <= event['pre_projection_profile']['phi']
        completed[index] = event
        counts['completed_nodes_checked'] += 1
        if literal:
            counts.update(literal_node_check(event, node, certificates, prep['variables']))
    work = result['work']
    assert work.get('tree_completed_nodes', 0) - len(completed) in (0, 1)
    if result['status'] == 'complete':
        assert work.get('tree_completed_nodes', 0) == len(completed)
        assert work.get('tree_private_eliminations', 0) == len(used_private)
        assert work['term_products'] == sum(event['raw_pairs'] for event in result['trace'])
        boundary = result['boundary']
        if boundary['zero']:
            assert result['zero_reason'] == 'zero_subtree'
            assert result['trace'] and result['trace'][-1]['output_rows'] == []
        else:
            assert len(completed) == len(plan['nodes']) and plan['root'] in completed
            assert used_private == {i for i in prep['variables'] if i >= width}
            assert boundary['live'] == [i for i in prep['variables'] if i < width]
            assert boundary['tracked_rows'] == result['tracked_rows']
            assert boundary['terms'] == as_terms(completed[plan['root']]['output_rows'])
    else:
        assert 'boundary' not in result
    counts.update(inspect_active_event(built,result))
    return counts



def ideal_law_controls():
    counts = Counter()
    for length in range(2, 257):
        low, high, cardinality, bits = cut_parameters(length)
        quotient, remainder = divmod(length, 3)
        assert cardinality == (quotient if remainder == 1 else quotient + 1)
        assert 4 * cardinality >= length
        assert 1 <= low <= high < length
        assert all(max(cut, length-cut) <= 2*length//3 for cut in range(low, high+1))
        assert bits == (cardinality-1).bit_length()
        counts['cut_ranges'] += 1
    for leaves in range(257):
        attempts = proposal_limit(leaves)
        assert attempts >= 2
        assert Fraction(max(0, leaves-1), 2**attempts) <= Fraction(1, 4)
        counts['global_sampler_cap_bounds'] += 1
    for cardinality in range(1, 33):
        for attempts in range(1, 9):
            law = ideal_sampler_law(cardinality, attempts)
            if cardinality == 1:
                assert law['bits'] == 0 and law['outcome'] == 1 and law['cap'] == 0
            else:
                assert (1-law['cap']) / cardinality == law['outcome']
            counts['exact_finite_laws'] += 1
    # Counterexample to clipping global extrema: the middle interval has
    # no actual occurrence of variable zero even though its global span
    # covers that entire interval.
    scopes = [1, 0, 0, 0, 0, 0, 0, 1]
    actual = local_incidence(scopes, 2, 6)
    assert actual['variables'] == [] and actual['numerator'] == 0
    low, high, cardinality, _ = cut_parameters(4)
    clipped_false_numerator = sum(0 < cut <= 3 for cut in range(low, high+1))
    assert clipped_false_numerator == cardinality
    counts['global_span_gap_regressions'] += 1
    return dict(counts)


def replay_trial(builder, compiler, moments, trial, declared, truth_cache, counts):
    N, source, order, seed = (trial[key] for key in ('N', 'source', 'order', 'seed'))
    classes, decisions, used_steps = [], [], 0
    def finish(status, **details):
        contractions = [record['contraction']['work'] for record in classes if 'contraction' in record]
        readouts = [record['readout']['work'] for record in classes if 'readout' in record]
        result = dict(N=N, input_bits=N.bit_length(), source=source, order=order, seed=seed, status=status,
            classes=classes, decisions=decisions,
            work=dict(class_calls=len(classes), contraction_steps=sum(w['steps'] for w in contractions),
                moment_steps=sum(w['steps'] for w in readouts), total_steps=used_steps,
                term_products=sum(w['term_products'] for w in contractions)), **details)
        assert json.loads(json.dumps(result)) == trial, (N, source, order, seed, status)
        return dict(N=N, source=source, order=order, seed=seed, status=status, work=result['work'],
                    divisor=result.get('divisor'), partner=result.get('partner'), reason=result.get('reason'),
                    method=result.get('method'), all_calls_replayed=True)
    if N.bit_length() > declared['source_caps']['max_input_bits']:
        return finish('resource_limit', reason='input_bits')
    root = isqrt(N)
    if root * root == N:
        return finish('factor', divisor=root, partner=root, method='public_square_check')
    for alpha, beta in boundary_reference.independent_classes(N):
        if len(classes) >= declared['max_classes']:
            return finish('resource_limit', reason='trial_class_cap')
        remaining = declared['max_trial_steps'] - used_steps
        if remaining <= 0:
            return finish('resource_limit', reason='trial_total_steps')
        budget = min(declared['class_caps']['max_steps'], remaining)
        built = builder.build(N, alpha, beta, caps=declared['source_caps'])
        counts['source_builds'] += 1
        record = dict(alpha=alpha, beta=beta, source_status=built['status'])
        classes.append(record)
        if built['status'] != 'built':
            record['source_record'] = built
            return finish('resource_limit', reason='source:' + built.get('reason', built['status']))
        record.update(source_digest=built['source_digest'], variables=built['variables'],
                      equations=built['equations'], build_work=built['work'])
        key = N, alpha, beta
        if key not in truth_cache:
            truth = boundary_reference.carry_reference.integer_source_reference(built)
            values = [0] * (1 << alpha)
            for a, b in truth['pairs']:
                assert a * b == N and a.bit_length() == alpha and b.bit_length() == beta
                values[a] ^= 1
            truth_cache[key] = truth, values
            counts.update({k: truth[k] for k in ('integer_divisions', 'source_witnesses_checked',
                'recurrence_control_assignments', 'equation_evaluations')})
            counts['independent_integer_boundaries'] += 1
        truth, values = truth_cache[key]
        result = compiler.contract(built['variables'], built['rows'], factor_width=alpha,
                                   source=source, order=order, seed=seed, caps=dict(declared['class_caps'], max_steps=budget))
        counts['contract_calls'] += 1
        counts.update(inspect_tree(built, result, literal=built['variables'] <= 9))
        record['contraction'] = result
        used_steps += result['work']['steps']
        if result['status'] != 'complete':
            assert 'boundary' not in result
            return finish('resource_limit', reason='contraction:' + result.get('reason', result['status']))
        counts.update(boundary_reference.check_boundary(built, result, values))
        counts['complete_boundaries'] += 1
        readout_budget = budget - result['work']['steps']
        assert readout_budget >= 0
        readout = moments.readout(result['boundary'], caps=dict(declared['class_caps'], max_steps=readout_budget))
        counts['public_moment_calls'] += 1
        record['readout'] = readout
        used_steps += readout['work']['steps']
        if readout['status'] != 'complete':
            assert not {'total_parity', 'first_word', 'second_word', 'anchor', 'candidate'} & readout.keys()
            return finish('resource_limit', reason='moments:' + readout.get('reason', readout['status']))
        counts.update(boundary_reference.check_moment_result(result['boundary'], readout,
                     [0] if result['boundary']['zero'] else values))
        candidate = readout['candidate']
        if candidate is None:
            assert not truth['pairs']
            decisions.append(dict(alpha=alpha, beta=beta, mode='zero_moments_empty_under_promise'))
            continue
        method = 'shared_first_moment' if readout['total_parity'] else 'shared_second_moment'
        decisions.append(dict(alpha=alpha, beta=beta, mode=method, anchor=readout['anchor']))
        if 1 < candidate < N and N % candidate == 0:
            assert candidate in [pair[0] for pair in truth['pairs']]
            return finish('factor', divisor=candidate, partner=N // candidate, method=method)
        return finish('verification_failed', candidate=candidate)
    return finish('no_factor_in_complete_classes')


def reference_random_tree(leaves, seed):
    """Independent PRNG call order; cap is part of the returned finite law."""
    rng, attempts = random.Random(seed), proposal_limit(leaves)
    nodes, cuts = [], []
    failed = False
    def visit(lo, hi):
        nonlocal failed
        index = len(nodes)
        node = dict(id=index, lo=lo, hi=hi, children=[])
        nodes.append(node)
        if hi-lo > 1:
            low, high, cardinality, bits = cut_parameters(hi-lo)
            cut = dict(id=len(cuts), node_id=index, lo=lo, hi=hi,
                       relative_min=low, relative_max=high, K=cardinality,
                       bits=bits, J=attempts, proposals=[], chosen=None)
            cuts.append(cut)
            if cardinality == 1:
                cut['chosen'] = lo+low
            else:
                for _ in range(attempts):
                    value = rng.getrandbits(bits)
                    cut['proposals'].append(value)
                    if value < cardinality:
                        cut['chosen'] = lo+low+value
                        break
            if cut['chosen'] is None:
                failed = True
                return index
            node['cut_id'] = cut['id']
            left = visit(lo, cut['chosen'])
            node['children'].append(left)
            if failed:
                return index
            right = visit(cut['chosen'], hi)
            node['children'].append(right)
            if failed:
                return index
        return index
    visit(0, leaves)
    return dict(nodes=nodes, cuts=cuts, sampler_cap=failed, J=attempts)


def expected_plan_from_cuts(scopes, live, width, cuts):
    live = sorted(live)
    protected_mask = sum(1 << i for i in live if i < width)
    live_mask = sum(1 << i for i in live)
    cut_by_interval = {(cut['lo'], cut['hi']):cut for cut in cuts}
    nodes = []
    def create(lo, hi):
        index = len(nodes)
        node = dict(id=index, lo=lo, hi=hi, children=[], private=[], union_scope=0)
        nodes.append(node)
        if hi-lo > 1:
            selected = cut_by_interval[lo, hi]
            middle = selected['chosen']
            assert middle is not None
            node['children'] = [create(lo, middle), create(middle, hi)]
            node['cut_id'] = selected['id']
        for scope in scopes[lo:hi]:
            node['union_scope'] |= scope
        return index
    root = create(0, len(scopes))
    occurrences = []
    for variable in live:
        positions = [i for i, scope in enumerate(scopes) if scope >> variable & 1]
        owner = None
        if variable >= width:
            eligible = [node for node in nodes if all(node['lo'] <= i < node['hi'] for i in positions)]
            owner = min(eligible, key=lambda node:node['hi']-node['lo'])['id'] if positions else root
            nodes[owner]['private'].append(variable)
        occurrences.append(dict(variable=variable, positions=positions,
                                first=positions[0] if positions else None,
                                last=positions[-1] if positions else None,
                                owner=owner, protected=variable < width))
    for node in nodes:
        contained = [other for other in nodes if node['lo'] <= other['lo'] and other['hi'] <= node['hi']]
        eliminated = sum(1 << variable for other in contained for variable in other['private'])
        node['eliminated_scope'] = eliminated
        node['boundary_scope'] = (node['union_scope'] | protected_mask) & ~eliminated
    assigned = [v for node in nodes for v in node['private']]
    assert len(assigned) == len(set(assigned)) and set(assigned) == {i for i in live if i >= width}
    return dict(root=root, nodes=nodes, occurrences=occurrences, protected_scope=protected_mask,
                live_scope=live_mask, empty_identity_root=not scopes)

def check_unstarted_plan(result):
    plan, ledger = result['tree_plan'], result['random_ledger']
    assert plan == dict(status='not_started', stage='not_started', complete=False,
                        root=None, nodes=[], occurrences=[], active_node=None)
    assert ledger['seed'] == result['seed']
    assert ledger['status'] == 'not_started' and ledger['cuts'] == []
    for key in ('actual_proposals', 'actual_random_bits', 'rejections', 'accepted_random_cuts', 'forced_cuts'):
        assert ledger[key] == 0
    leaves = ledger['leaf_count']
    if leaves is None:
        assert ledger['proposal_limit'] is None
    elif ledger['proposal_limit'] is not None:
        assert ledger['proposal_limit'] == proposal_limit(leaves)
    return Counter(unstarted_plans=1)


def check_random_plan(scopes, live, width, result):
    plan, ledger = result['tree_plan'], result['random_ledger']
    counts = Counter()
    assert ledger['seed'] == result['seed']
    assert ledger['prng'] == 'random.Random' and ledger['draw_method'] == 'getrandbits'
    assert ledger['bit_rule'] == '(K-1).bit_length(); rejection of values >= K'
    if plan['status'] == 'not_started':
        return check_unstarted_plan(result)
    assert len(scopes) == plan['leaf_count'] == ledger['leaf_count']
    leaves = len(scopes)
    if ledger['proposal_limit'] is None:
        assert plan['status'] == 'resource_limit' and plan['stage'] == 'budget'
        assert not plan['nodes'] and not ledger['cuts']
        return Counter(partial_budget_plans=1)
    assert ledger['proposal_limit'] == proposal_limit(leaves)
    reference = reference_random_tree(leaves, result['seed'])
    assert len(ledger['cuts']) <= len(reference['cuts'])
    variables = list(sorted(live))
    all_occurrences = [dict(variable=variable,
                            positions=[i for i, scope in enumerate(scopes) if scope >> variable & 1],
                            protected=variable < width) for variable in variables]
    assert len(plan['occurrences']) <= len(all_occurrences)
    for actual, expected in zip(plan['occurrences'], all_occurrences):
        assert actual['variable'] == expected['variable'] and actual['protected'] == expected['protected']
        positions = actual['positions']
        assert positions == expected['positions'][:len(positions)]
        assert actual['first'] == (positions[0] if positions else None)
        assert actual['last'] == (positions[-1] if positions else None)
        if actual['protected']:
            assert actual['owner'] is None
    if plan['nodes']:
        assert len(plan['occurrences']) == len(all_occurrences)
        assert all(actual['positions'] == expected['positions'] for actual, expected in zip(plan['occurrences'], all_occurrences))
    for actual, expected in zip(ledger['cuts'], reference['cuts']):
        for key in ('id', 'node_id', 'lo', 'hi'):
            assert actual[key] == expected[key]
        assert actual['relative_lower'] == expected['relative_min']
        assert actual['relative_upper'] == expected['relative_max']
        assert actual['lower'] == actual['lo'] + expected['relative_min']
        assert actual['upper'] == actual['lo'] + expected['relative_max']
        assert actual['choices'] == expected['K'] and actual['bits'] == expected['bits']
        assert actual['proposal_limit'] == expected['J']
        proposals = actual['proposals']
        assert [p['value'] for p in proposals] == expected['proposals'][:len(proposals)]
        assert len(proposals) <= expected['J']
        for index, proposal in enumerate(proposals):
            assert proposal == dict(attempt=index+1, bits=expected['bits'], value=expected['proposals'][index],
                                    accepted=expected['proposals'][index] < expected['K'])
            assert index == len(proposals)-1 or not proposal['accepted']
        if actual['accepted_cut'] is not None:
            assert actual['accepted_cut'] == expected['chosen']
            assert actual['status'] in ('accepted_random', 'accepted_forced')
            if actual['choices'] == 1:
                assert not proposals and actual['bits'] == 0 and actual['status'] == 'accepted_forced'
            else:
                assert proposals and proposals[-1]['accepted'] and actual['status'] == 'accepted_random'
        else:
            assert not any(proposal['accepted'] for proposal in proposals)
        if actual['status'] == 'before_proposal':
            assert actual['pending_attempt'] == len(proposals)+1
        if actual['status'] == 'proposal_limit':
            assert len(proposals) == expected['J'] and expected['chosen'] is None
            assert result['status'] == 'resource_limit' and result['reason'] == 'random_cut_proposals'
        mathematical = local_incidence(scopes, actual['lo'], actual['hi'])
        entries = []
        for item in all_occurrences:
            positions = [p for p in item['positions'] if actual['lo'] <= p < actual['hi']]
            if positions:
                first, last = positions[0], positions[-1]
                crossings = sum(first < cut <= last for cut in range(actual['lower'], actual['upper']+1))
                entries.append(dict(variable=item['variable'], first=first, last=last,
                                    count=len(positions), crossing_cut_count=crossings,
                                    protected=item['protected']))
        seen = actual['local_occurrences']
        assert len(seen) <= len(entries)
        for entry, wanted in zip(seen, entries):
            assert {k:entry[k] for k in wanted} == wanted
            if 'crosses' in entry:
                assert actual['accepted_cut'] is not None
                assert entry['crosses'] == (entry['first'] < actual['accepted_cut'] <= entry['last'])
        total = sum(entry['crossing_cut_count'] for entry in seen)
        private = sum(entry['crossing_cut_count'] for entry in seen if not entry['protected'])
        protected = sum(entry['crossing_cut_count'] for entry in seen if entry['protected'])
        if actual['local_statistics_complete']:
            assert len(seen) == len(entries)
            assert actual['crossing_numerator'] == total == mathematical['numerator']
            assert actual['private_crossing_numerator'] == private
            assert actual['protected_crossing_numerator'] == protected
            assert actual['crossing_denominator'] == mathematical['denominator']
            counts['exact_local_expectations'] += 1
        else:
            # The last entry is published before either metered accumulator
            # update, so an interrupted addition can lag by that entry alone.
            last = seen[-1]['crossing_cut_count'] if seen else 0
            assert total-last <= actual['crossing_numerator'] <= total
            assert private-last <= actual['private_crossing_numerator'] <= private
            assert protected-last <= actual['protected_crossing_numerator'] <= protected
        if 'realized_crossings_complete' in actual:
            computed = [entry for entry in seen if 'crosses' in entry]
            assert computed == seen[:len(computed)]
            assert actual['shared_at_cut'] == sum(entry['crosses'] for entry in computed)
            assert actual['shared_private_at_cut'] == sum(entry['crosses'] for entry in computed if not entry['protected'])
            assert actual['shared_protected_at_cut'] == sum(entry['crosses'] for entry in computed if entry['protected'])
            if actual['realized_crossings_complete']:
                assert len(computed) == len(seen)
                cut = actual['accepted_cut']
                left = right = 0
                for scope in scopes[actual['lo']:cut]: left |= scope
                for scope in scopes[cut:actual['hi']]: right |= scope
                assert actual['shared_at_cut'] == (left & right).bit_count()
                counts['realized_crossing_counts'] += 1
        counts['cut_records_checked'] += 1
    proposals = [p for cut in ledger['cuts'] for p in cut['proposals']]
    assert ledger['actual_proposals'] == len(proposals)
    assert ledger['actual_random_bits'] == sum(p['bits'] for p in proposals)
    assert ledger['rejections'] == sum(not p['accepted'] for p in proposals)
    assert ledger['accepted_random_cuts'] == sum(cut['status'] == 'accepted_random' for cut in ledger['cuts'])
    assert ledger['forced_cuts'] == sum(cut['status'] == 'accepted_forced' for cut in ledger['cuts'])
    assert len(plan['nodes']) <= len(reference['nodes'])
    for actual, expected in zip(plan['nodes'], reference['nodes']):
        assert {k:actual[k] for k in ('id','lo','hi')} == {k:expected[k] for k in ('id','lo','hi')}
        assert actual['children'] == expected['children'][:len(actual['children'])]
        if 'cut_id' in actual:
            cut = ledger['cuts'][actual['cut_id']]
            assert cut['node_id'] == actual['id']
        if 'middle' in actual:
            assert actual['middle'] == ledger['cuts'][actual['cut_id']]['accepted_cut']
        assert all(variable >= width for variable in actual['private'])
        if actual['stage'] in ('interval_complete', 'complete'):
            scope = 0
            for value in scopes[actual['lo']:actual['hi']]: scope |= value
            assert actual['union_scope'] == scope
    if plan['complete']:
        assert plan['status'] == plan['stage'] == 'complete' and plan['active_node'] is None
        assert ledger['status'] == 'plan_complete' and not reference['sampler_cap']
        assert len(plan['nodes']) == len(reference['nodes'])
        assert len(ledger['cuts']) == max(0, leaves-1)
        expected = expected_plan_from_cuts(scopes, live, width, reference['cuts'])
        for key in ('root','live_scope','protected_scope','empty_identity_root','occurrences'):
            assert plan[key] == expected[key]
        for actual, wanted in zip(plan['nodes'], expected['nodes']):
            assert all(actual[k] == v for k,v in wanted.items())
            assert actual['complete'] and actual['stage'] == 'complete'
        counts['complete_random_plans'] += 1
    else:
        assert plan['status'] == ledger['status'] == 'resource_limit'
        assert plan['reason'] == ledger['reason'] == result['reason']
        assert result['status'] == 'resource_limit' and not result['trace']
        counts['partial_random_plans'] += 1
    counts['random_proposals_checked'] += len(proposals)
    counts['random_bits_checked'] += ledger['actual_random_bits']
    counts['random_rejections_checked'] += ledger['rejections']
    return counts

def sampler_controls(subject):
    counts, laws = Counter(), []
    for cardinality in range(1, 6):
        for attempts in range(1, 4):
            law = ideal_sampler_law(cardinality, attempts)
            observed = Counter()
            for sequence in product(range(law['alphabet']), repeat=attempts):
                calls = []
                def bits(width):
                    assert width == law['bits']
                    calls.append(width)
                    return sequence[len(calls)-1]
                ledger = subject.new_random_ledger(0)
                ledger['proposal_limit'] = attempts
                cut = dict(choices=cardinality, lower=7, proposals=[], accepted_cut=None, status='test')
                try:
                    answer = subject.sample_cut(cut, ledger, bits, subject.Meter())
                    assert answer == cut['accepted_cut'] and 7 <= answer < 7+cardinality
                    observed[answer-7] += 1
                except ResourceLimit as error:
                    assert str(error) == 'random_cut_proposals'
                    assert cut['accepted_cut'] is None and len(calls) == attempts
                    observed['cap'] += 1
                assert ledger['actual_proposals'] == len(calls) == len(cut['proposals'])
                assert ledger['actual_random_bits'] == sum(calls)
                assert ledger['rejections'] == sum(not p['accepted'] for p in cut['proposals'])
                if cardinality == 1:
                    assert not calls and cut['status'] == 'accepted_forced'
                counts['finite_sampler_sequences'] += 1
            total = law['alphabet']**attempts
            assert observed['cap'] == total*law['cap']
            assert all(observed[value] == total*law['outcome'] for value in range(cardinality))
            laws.append(dict(K=cardinality,J=attempts,bits=law['bits'],sequences=total,
                             per_outcome=observed[0],caps=observed['cap']))
    # Forced rejection and success, then every charge boundary of this sampler.
    def sample_with_cap(limit=None):
        ledger = subject.new_random_ledger(0); ledger['proposal_limit'] = 3
        cut = dict(choices=3,lower=2,proposals=[],accepted_cut=None,status='test')
        calls=[]
        def bits(width):
            assert width == 2
            calls.append(width)
            return (3,1)[len(calls)-1]
        meter=subject.Meter(None if limit is None else dict(max_steps=limit))
        try:
            answer=subject.sample_cut(cut,ledger,bits,meter)
            assert answer == 3
            status='complete'
        except ResourceLimit as error:
            assert str(error) == 'steps'
            status='resource_limit'
        assert len(calls)==ledger['actual_proposals']==len(cut['proposals'])
        assert sum(calls)==ledger['actual_random_bits']
        assert [p['value'] for p in cut['proposals']]==[3,1][:len(calls)]
        return status,meter.work['steps']
    status,steps=sample_with_cap()
    assert status=='complete'
    for limit in range(steps):
        assert sample_with_cap(limit)[0]=='resource_limit'
        counts['sampler_step_cap_prefixes']+=1
    # One whole planner cap; its root has K=3 and consumes all J rejected draws.
    plan=subject.new_plan(); ledger=subject.new_random_ledger(0); calls=[]
    def rejected_bits(width):
        calls.append(width); assert width==2; return 3
    try:
        subject.build_plan([1]*6,[0],1,subject.Meter(),seed=0,plan=plan,random_ledger=ledger,getrandbits=rejected_bits)
    except ResourceLimit as error:
        assert str(error)=='random_cut_proposals'
    else:
        raise AssertionError('finite rejection cap did not terminate')
    assert len(calls)==proposal_limit(6)==5
    assert ledger['actual_random_bits']==10 and ledger['rejections']==5
    assert plan['status']=='resource_limit' and not plan['complete']
    assert ledger['cuts'][0]['accepted_cut'] is None and ledger['cuts'][0]['status']=='proposal_limit'
    assert len(plan['nodes'])==1 and not plan['nodes'][0]['children']
    counts['forced_planner_sampler_caps']+=1
    return dict(summary=dict(counts),finite_laws=laws,forced_cap_plan=plan,forced_cap_ledger=ledger)


def planner_controls(subject):
    counts=Counter()
    cases=[]
    for leaves in range(0,9):
        for pattern in range(1<<leaves):
            scopes=[(pattern>>i)&1 for i in range(leaves)]
            for width in (0,1):
                # Four seeds are tested for each incidence pattern; neither
                # independence nor a probability estimate is attached.
                for seed in (0,1,2,3): cases.append((scopes,[0],width,seed))
    rng=random.Random(5099019)
    for _ in range(64):
        variables=rng.randrange(1,9)
        live=[v for v in range(variables) if rng.randrange(2)]
        mask=sum(1<<v for v in live)
        scopes=[rng.randrange(1<<variables)&mask for _ in range(rng.randrange(0,18))]
        width=rng.randrange(variables+1)
        for seed in (0,1,2,3): cases.append((scopes,live,width,seed))
    for scopes,live,width,seed in cases:
        plan=subject.new_plan();ledger=subject.new_random_ledger(seed);meter=subject.Meter()
        try:
            subject.build_plan(scopes,live,width,meter,seed=seed,plan=plan,random_ledger=ledger)
            status='complete';extra={}
        except ResourceLimit as error:
            assert str(error)=='random_cut_proposals'
            status='resource_limit';extra={'reason':str(error)}
        view=dict(seed=seed,status=status,tree_plan=plan,random_ledger=ledger,trace=[],**extra)
        counts.update(check_random_plan(scopes,live,width,view))
        counts['planner_calls']+=1
    # Exhaustive one-variable incidence laws, evaluated on every interior
    # interval; explicit outside-only occurrences distinguish clipping.
    for leaves in range(2,9):
        for pattern in range(1<<leaves):
            scopes=[(pattern>>i)&1 for i in range(leaves)]
            occurrence=[dict(variable=0,positions=[i for i in range(leaves) if pattern>>i&1],protected=False)]
            for lo in range(leaves-1):
                for hi in range(lo+2,leaves+1):
                    low,high,K,_=cut_parameters(hi-lo)
                    cut={}
                    subject.local_statistics(occurrence,lo,hi,lo+low,lo+high,cut,subject.Meter())
                    truth=local_incidence(scopes,lo,hi)
                    assert cut['local_statistics_complete']
                    assert cut['crossing_numerator']==cut['private_crossing_numerator']==truth['numerator']
                    assert cut['protected_crossing_numerator']==0 and cut['crossing_denominator']==K
                    counts['literal_local_incidence_calls']+=1
    return dict(counts)


def small_system_controls(builder,subject):
    systems=[]
    for N,a,b in [(15,2,3),(21,2,3),(35,3,3),(51,2,5),(77,3,4),(91,3,4)]:
        built=builder.build(N,a,b)
        assert built['status']=='built'
        systems.append(built)
    rng=random.Random(6708203)
    for _ in range(32):
        variables=rng.randrange(2,8);width=rng.randrange(variables+1)
        rows=[]
        for _ in range(rng.randrange(2,10)):
            witness={key:rng.randrange(1<<(variables+1)) for key in boundary_reference.carry_reference.WITNESS_KEYS}
            poly=tuple(sorted(boundary_reference.carry_reference.witness_polynomial(witness)))
            rows.append(dict(polynomial=poly,witness=witness))
        if rng.randrange(3)==0:
            rows.append(boundary_reference.affine_record(rng.randrange(1<<(variables+1))))
        systems.append(dict(variables=variables,alpha=width,rows=rows))
    product_row,affine_row=boundary_reference.product_record,boundary_reference.affine_record
    named={
      'empty':(0,0,[]),'free_protected':(2,2,[]),'free_private':(2,1,[]),
      'private_pairs':(4,0,[product_row(0,1),product_row(2,3)]),
      'protected_equal':(3,2,[affine_row(6),product_row(0,2)]),
      'shared_private':(3,1,[product_row(0,1),product_row(1,2)]),
      'join_no_private':(3,3,[product_row(0,1),product_row(1,2)]),
      'distant_occurrences':(6,2,[product_row(0,2),product_row(1,3),product_row(2,4),product_row(3,5)]),
      'original_pin':(3,2,[affine_row(5),product_row(0,2)]),
      'gapped_chart':(5,2,[affine_row(22),product_row(3,2),product_row(2,4)]),
      'six_leaf_products':(4,4,[product_row(i,j) for i in range(4) for j in range(i+1,4)]),
      'contradiction':(2,2,[affine_row(2),affine_row(3)]),
    }
    systems.extend(dict(variables=v,alpha=w,rows=rows,audit_name=name) for name,(v,w,rows) in named.items())
    counts=Counter(systems=len(systems),source_builds=6)
    named_results={}
    for built in systems:
        truth=boundary_reference.literal_boundary(built['variables'],built['rows'],built['alpha'])
        for source,order,seed in product(('disjoint','overlap'),('ascending','descending'),(0,1,2,3)):
            result=subject.contract(built['variables'],built['rows'],factor_width=built['alpha'],source=source,order=order,seed=seed)
            counts['contract_calls']+=1
            counts.update(inspect_tree(built,result,literal=True))
            if result['status']=='complete':
                counts.update(boundary_reference.check_boundary(built,result,truth))
                counts['complete_boundaries']+=1
            else:
                assert result['reason']=='random_cut_proposals' and 'boundary' not in result
                counts['sampler_capped_boundaries']+=1
            if 'audit_name' in built:
                named_results[f"{built['audit_name']}:{source}:{order}:{seed}"]=result
    return dict(summary=dict(counts),named_controls=named_results)

def inspect_active_event(built,result):
    counts=Counter()
    completed={event['node_id']:event for event in result['trace']}
    events=[(event,True) for event in result['trace']]
    if 'active_event' in result:
        event=result['active_event']
        assert result['status']=='resource_limit' and event['node_id'] not in completed
        assert not event.get('completed',False)
        events.append((event,False));counts['active_events_checked']+=1
    for event,complete in events:
        progress=event.get('raw_progress')
        if progress is None:
            continue
        left,right=[as_terms(completed[i]['output_rows']) for i in event['children']]
        n=progress['pairs_completed']
        pairs=list(product(left,right))
        assert 0<=n<=len(pairs)
        ranks,overlaps=Counter(),Counter()
        for a,b in pairs[:n]:
            reduced=boundary_reference.carry_reference.reference_rref(tuple(a['rows'])+tuple(b['rows']),built['variables'])
            if reduced is not None:
                ranks[str(len(reduced))]+=1
                overlaps[str(len(a['rows'])+len(b['rows'])-len(reduced))]+=1
        assert progress==dict(pairs_completed=n,consistent=sum(ranks.values()),rank_counts=dict(ranks),overlap_counts=dict(overlaps))
        if complete:
            assert n==event['raw_pairs']==len(pairs)
        counts['raw_progress_histograms_checked']+=1
        counts['raw_progress_candidate_pairs_checked']+=n
    if result['status']=='resource_limit' and result.get('tree_plan',{}).get('complete'):
        attempted=result['work']['term_products']-sum(e['raw_pairs'] for e in result['trace'])
        active=result.get('active_event',{})
        finished=active.get('raw_progress',{}).get('pairs_completed',0)
        assert attempted-finished in (0,1)
    return counts


def cap_controls(subject):
    rows=[boundary_reference.product_record(0,1),boundary_reference.product_record(1,2)]
    built=dict(variables=3,alpha=1,rows=rows)
    full=subject.contract(3,rows,factor_width=1,seed=0)
    assert full['status']=='complete'
    steps=full['work']['steps'];counts=Counter();stages=Counter()
    for limit in range(steps):
        result=subject.contract(3,rows,factor_width=1,seed=0,caps=dict(max_steps=limit))
        assert result['status']=='resource_limit' and result['reason']=='steps' and 'boundary' not in result
        counts.update(inspect_tree(built,result,literal=True))
        stages[result['stage']+':'+result['tree_plan']['stage']]+=1
    other=[]
    for caps,reason in [(dict(max_variables=2),'input_variables'),(dict(max_equations=1),'input_equations'),
                        (dict(max_terms=0),'list_terms'),(dict(max_term_products=0),'term_products'),
                        (dict(max_coefficient_bits=0),'coefficient_bits')]:
        result=subject.contract(3,rows,factor_width=1,seed=0,caps=caps)
        assert result['status']=='resource_limit' and result['reason']==reason and 'boundary' not in result
        counts.update(inspect_tree(built,result,literal=True))
        other.append(result)
    malformed=[dict(seed=None),dict(seed=True),dict(seed='0'),dict(seed=0.0),
               dict(seed=0,factor_width=None),dict(seed=0,factor_width=-1),dict(seed=0,factor_width=4),
               dict(seed=0,order='states_forward'),dict(seed=0,source='unknown')]
    for kwargs in malformed:
        options=dict(factor_width=1);options.update(kwargs)
        try:subject.contract(3,rows,**options)
        except (ValueError,TypeError):pass
        else:raise AssertionError('invalid arguments accepted')
    try:subject.contract(3,rows,factor_width=1)
    except TypeError:pass
    else:raise AssertionError('required seed omitted')
    return dict(reference_contracts=1,full_steps=steps,step_cap_calls=steps,other_cap_calls=len(other),
                malformed_calls=len(malformed)+1,checks=dict(counts),stages=dict(stages),other_caps=other)


def node_statistics(trials):
    records = [dict(N=t['N'], source=t['source'], order=t['order'], seed=t['seed'], event=event)
               for t in trials for record in t['classes']
               for event in record.get('contraction', {}).get('trace', [])]
    internal = [record for record in records if record['event']['children']]
    def maximum_ratio(records, numerator, denominator):
        if not records:
            return None
        winner = max(records, key=lambda row: Fraction(numerator(row['event']), denominator(row['event'])))
        event = winner['event']
        ratio = Fraction(numerator(event), denominator(event))
        return dict(numerator=ratio.numerator, denominator=ratio.denominator, N=winner['N'],
                    source=winner['source'], order=winner['order'], seed=winner['seed'], node_id=event['node_id'], interval=event['interval'])
    return dict(completed_nodes=len(records), completed_internal_nodes=len(internal),
        recorded_private_eliminations=sum(len(row['event']['eliminations']) for row in records),
        max_output_terms=max((row['event']['output_profile']['terms'] for row in records), default=0),
        max_output_phi=max((row['event']['output_profile']['phi'] for row in records), default=0),
        max_output_spread=max((row['event']['output_profile']['spread'] for row in records), default=0),
        max_term_ratio=maximum_ratio(internal, lambda e: e['output_profile']['terms'],
                                    lambda e: sum(p['terms'] for p in e['child_profiles'])),
        max_profile_ratio=maximum_ratio(internal, lambda e: e['output_profile']['phi'],
                                       lambda e: sum(p['phi'] for p in e['child_profiles'])),
        acquired_omega_upper_histogram=dict(Counter(row['event']['interface']['omega_upper'] for row in internal)),
        observed_omega_histogram=dict(Counter(row['event']['observed_overlap_spread'] for row in internal)))


def audit_public_trials(builder,compiler,moments,declaration_path,result_path):
    declared,saved=json.loads(declaration_path.read_text()),json.loads(result_path.read_text())
    assert declared['schema']=='random-balanced-carry-factor-declaration-v1'
    assert saved['schema']=='random-balanced-carry-factor-runs-v1'
    assert saved['declaration']==declared and saved['public_attempts_per_seed']==1
    assert declared['trials']==len(saved['trials'])==160 and declared['seeds']==[0,1,2,3]
    baseline_path=HERE/declared['baseline_path'];baseline=json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256']==declared['baseline_sha256']
    baseline_audit_path=HERE/'results/balanced-carry-tree-audit.json'
    baseline_audit=json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] and baseline_audit['public_trials']['result_binding']==binding(baseline_path)
    for key in ('fixtures','compiler_sources','orders','class_order','class_caps','source_caps','max_classes','max_trial_steps'):
        assert declared[key]==baseline['declaration'][key]
    hashes={name:binding(HERE/name)['sha256'] for name in declared['sources']}
    assert hashes==declared['sources']
    for name,digest in hashes.items():
        if name in baseline['declaration']['sources']:
            assert digest==baseline['declaration']['sources'][name]
    expected=[(f['N'],s,o,seed) for f in declared['fixtures'] for s in declared['compiler_sources']
              for o in declared['orders'] for seed in declared['seeds']]
    assert [(t['N'],t['source'],t['order'],t['seed']) for t in saved['trials']]==expected
    counts,truth_cache,records=Counter(),{},[]
    for index,trial in enumerate(saved['trials']):
        records.append(replay_trial(builder,compiler,moments,trial,declared,truth_cache,counts))
        if (index+1)%10==0:
            print(json.dumps(dict(public_trials_replayed=index+1,completed_nodes_checked=counts['completed_nodes_checked'],
                                  cut_records_checked=counts['cut_records_checked'])),flush=True)
    summaries,by_seed,acquisition={},{},{}
    for source in declared['compiler_sources']:
        for order in declared['orders']:
            group=[t for t in saved['trials'] if t['source']==source and t['order']==order]
            key=source+':'+order
            summaries[key]=dict(trials=len(group),factors=sum(t['status']=='factor' for t in group),
                **{name:sum(t['work'][name] for t in group) for name in
                   ('class_calls','contraction_steps','moment_steps','total_steps','term_products')})
            work=Counter()
            for trial in group:
                for record in trial['classes']:work.update(record.get('build_work',record.get('source_record',{}).get('work',{})))
            acquisition[key]=dict(source_builds=sum(len(t['classes']) for t in group),build_work=dict(work))
            for seed in declared['seeds']:
                subset=[t for t in group if t['seed']==seed]
                by_seed[key+':'+str(seed)]=dict(trials=len(subset),factors=sum(t['status']=='factor' for t in subset),
                    **{name:sum(t['work'][name] for t in subset) for name in
                       ('class_calls','contraction_steps','moment_steps','total_steps','term_products')})
    assert summaries==saved['summary']
    old={(t['N'],t['source'],t['order']):t for t in baseline['trials']}
    comparisons=[]
    for trial in saved['trials']:
        base=old[trial['N'],trial['source'],trial['order']]
        comparisons.append(dict(N=trial['N'],source=trial['source'],order=trial['order'],seed=trial['seed'],
            baseline_status=base['status'],random_status=trial['status'],
            baseline_steps=base['work']['total_steps'],random_steps=trial['work']['total_steps']))
    ledger_totals=Counter();cap_stages=Counter();planning_stages=Counter();active_stages=Counter()
    for trial in saved['trials']:
        for record in trial['classes']:
            contraction=record.get('contraction')
            if contraction is None:continue
            ledger=contraction['random_ledger']
            for key in ('actual_proposals','actual_random_bits','rejections','accepted_random_cuts','forced_cuts'):
                ledger_totals[key]+=ledger[key]
            ledger_totals['cut_records']+=len(ledger['cuts'])
            ledger_totals['complete_plans']+=contraction['tree_plan']['complete']
            ledger_totals['sampler_caps']+=contraction.get('reason')=='random_cut_proposals'
            if contraction['status']=='resource_limit':
                cap_stages[contraction['stage']]+=1
                if contraction['stage']=='tree_planning':planning_stages[contraction['tree_plan']['stage']]+=1
                if 'active_event' in contraction:active_stages[contraction['active_event']['stage']]+=1
    assert hashes=={name:binding(HERE/name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path),result_binding=binding(result_path),
        baseline_binding=binding(baseline_path),baseline_audit_binding=binding(baseline_audit_path),source_hashes=hashes,
        records=records,summaries=summaries,by_seed=by_seed,audit_replay_work=dict(counts),
        random_ledger_totals=dict(ledger_totals),cap_stages=dict(cap_stages),planning_cap_stages=dict(planning_stages),
        active_cap_stages=dict(active_stages),node_statistics=node_statistics(saved['trials']),
        comparisons=comparisons,separately_aggregated_source_acquisition=acquisition,
        independent_integer_references=[dict(N=k[0],alpha=k[1],beta=k[2],**truth) for k,(truth,_) in sorted(truth_cache.items())],
        baseline_arithmetic_replays=0,probability_scope='Four fixed reproducibility seeds; no IID or general-success estimate.')


def public_branches(builder,compiler,moments,algorithm,declared):
    counts,truth_cache,records,public_work=Counter(),{},[],Counter()
    for N,classes in ((51,4),(15,2),(49,0),((1<<33)+1,0)):
        trial=json.loads(json.dumps(algorithm.factor(N,source='disjoint',order='ascending',seed=0)))
        replay=replay_trial(builder,compiler,moments,trial,declared,truth_cache,counts)
        assert len(trial['classes'])==classes
        if N in (51,15):
            assert trial['status']=='factor' and trial['divisor']==3 and trial['method']=='shared_first_moment'
            assert all(row['mode']=='zero_moments_empty_under_promise' for row in trial['decisions'][:-1])
        elif N==49:
            assert trial['status']=='factor' and trial['divisor']==trial['partner']==7 and trial['method']=='public_square_check'
        else:
            assert trial['status']=='resource_limit' and trial['reason']=='input_bits'
        for record in trial['classes']:
            assert record['contraction']['seed']==record['contraction']['random_ledger']['seed']==0
        public_work.update(trial['work']);records.append(dict(public_result=trial,independent_replay=replay))
    assert counts['contract_calls']==counts['public_moment_calls']==6
    return dict(cases=records,additional_public_factor_calls=4,additional_public_work=dict(public_work),
                independent_replay_work=dict(counts),scope='Separate audit branches, six acquired classes each replayed once.')


def source_bindings():
    names=['random_balanced_carry_tree.py','balanced_carry_tree.py','carry_state_source.py',
           'affine_boundary_moments.py','public_random_balanced_carry_factor.py',
           'check_balanced_carry_tree.py','check_protected_carry_compiler.py',
           'check_common_hull_compiler.py','check_parallel_coset_compiler.py','check_carry_state_compiler.py']
    return {name:binding(HERE/name) for name in names}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-only',action='store_true')
    parser.add_argument('--local-record',type=Path)
    parser.add_argument('--output',type=Path,default=HERE/'results/random-balanced-carry-audit.json')
    parser.add_argument('--declaration',type=Path,default=HERE/'results/random-balanced-carry-factor-declaration.json')
    parser.add_argument('--runs',type=Path,default=HERE/'results/random-balanced-carry-factor-runs.json')
    args=parser.parse_args()
    import random_balanced_carry_tree as subject
    import carry_state_source as builder
    import affine_boundary_moments as moments
    import public_random_balanced_carry_factor as algorithm
    before=source_bindings();self_binding=binding(Path(__file__))
    if args.local_record:
        local=json.loads(args.local_record.read_text())
        assert local['schema']=='random-balanced-carry-local-audit-v1' and local['all_passed']
        assert local['source_bindings']==before and local['auditor_binding']==self_binding
    else:
        local=dict(schema='random-balanced-carry-local-audit-v1',source_bindings=before,auditor_binding=self_binding,
            ideal_laws=ideal_law_controls(),sampler=sampler_controls(subject),plans=planner_controls(subject),
            small_systems=small_system_controls(builder,subject),caps=cap_controls(subject),all_passed=True)
    if args.local_only:
        assert not args.local_record
        result=local
    else:
        result=dict(schema='random-balanced-carry-audit-v1',source_bindings=before,auditor_binding=self_binding,
            local_record_binding=binding(args.local_record) if args.local_record else None,
            local_controls=local,
            public_trials=audit_public_trials(builder,subject,moments,args.declaration,args.runs),
            public_branches=public_branches(builder,subject,moments,algorithm,json.loads(args.declaration.read_text())),
            all_passed=True)
    assert before==source_bindings() and self_binding==binding(Path(__file__))
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,output=str(args.output),local_systems=local['small_systems']['summary'],
                         public_replays=result.get('public_trials',{}).get('audit_replay_work'))),flush=True)


if __name__=='__main__':main()
