#!/usr/bin/env python3
"""Independent interval ownership, boundary, and affine-profile audit."""
import argparse
import ast
from collections import Counter
from fractions import Fraction
from math import isqrt
from itertools import product
import json
from pathlib import Path
import random
from hashlib import sha256

import check_protected_carry_compiler as boundary_reference
import check_common_hull_compiler as hull_reference
import check_parallel_coset_compiler as affine_reference
from quadratic_phase_compiler import Term, ResourceLimit


HERE = Path(__file__).resolve().parent
binding = boundary_reference.binding


def row_scope(rows):
    mask = 0
    for row in rows:
        mask |= row >> 1
    return mask


def term_scope(terms):
    mask = 0
    for term in terms:
        mask |= row_scope(term['rows'])
    return mask


def profile(terms):
    ranks = [len(term['rows']) for term in terms]
    return sum(1 << (max(ranks) - rank) for rank in ranks) if ranks else 0


def literal_list(terms, word):
    return sum(all(affine_reference.row_value(row, word) == 0 for row in term['rows'])
               for term in terms) % 2


def interval_lca(first, last, leaves):
    assert 0 <= first <= last < leaves
    lo, hi = 0, leaves
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if last < middle:
            hi = middle
        elif first >= middle:
            lo = middle
        else:
            break
    return lo, hi


def expected_ownership(scopes, free_variables, factor_width):
    owners, occurrences = {}, {}
    for variable in free_variables:
        positions = [i for i, scope in enumerate(scopes) if scope >> variable & 1]
        occurrences[variable] = positions
        if variable >= factor_width:
            owners[variable] = (interval_lca(positions[0], positions[-1], len(scopes))
                                if positions else (0, len(scopes)))
    return owners, occurrences


def expected_intervals(leaves):
    result = []
    def visit(lo, hi):
        if hi - lo > 1:
            middle = (lo + hi) // 2
            visit(lo, middle)
            visit(middle, hi)
        result.append((lo, hi))
    visit(0, leaves)
    return result


def interface_trace(rows, shared_mask, variables):
    coordinate_forms = (1,) + tuple(1 << (i + 1) for i in range(variables) if shared_mask >> i & 1)
    return hull_reference.independent_intersection(tuple(rows), coordinate_forms)


def literal_consistent_pairs(left, right, variables):
    rows, overlaps = [], []
    for a, b in product(left, right):
        reduced = boundary_reference.carry_reference.reference_rref(tuple(a['rows']) + tuple(b['rows']), variables)
        if reduced is not None:
            rows.append(dict(rows=list(reduced), weight=1))
            overlaps.append(len(a['rows']) + len(b['rows']) - len(reduced))
    return rows, overlaps


INTERSECTION_CACHE = {}


def common_rows(left, right):
    key = tuple(left), tuple(right)
    if key not in INTERSECTION_CACHE:
        INTERSECTION_CACHE[key] = hull_reference.independent_intersection(*key)
    return INTERSECTION_CACHE[key]


def reduce_form(row, equations):
    for equation in equations:
        if row >> (equation.bit_length() - 1) & 1:
            row ^= equation
    return row


def independent_parent(left, right, common, variables):
    u = next((value for row in left if (value := reduce_form(row, common))), 0)
    v = next((value for row in right if (value := reduce_form(row, common))), 0)
    return boundary_reference.carry_reference.reference_rref(tuple(common) + (u ^ v ^ 1,), variables)


def independent_coalesce(terms, variables):
    """Same declared partner policy, independent linear algebra and storage."""
    retained = []
    for incoming in terms:
        if incoming is None:
            continue
        assert incoming['weight'] == 1
        rows = tuple(incoming['rows'])
        assert boundary_reference.carry_reference.reference_rref(rows, variables) == rows
        while rows is not None:
            if rows in retained:
                retained.remove(rows)
                rows = None
                break
            direction = tuple(row >> 1 for row in rows)
            parallel = next((other for other in retained if tuple(r >> 1 for r in other) == direction), None)
            if parallel is not None:
                retained.remove(parallel)
                rows = independent_parent(rows, parallel, common_rows(rows, parallel), variables)
                assert rows is not None
                continue
            match = None
            for rank in range(max(0, len(rows) - 1), len(rows) + 2):
                for other in retained:
                    if len(other) != rank:
                        continue
                    common = common_rows(rows, other)
                    if max(len(rows) - len(common), len(other) - len(common)) <= 1:
                        match = other, common
                        break
                if match is not None:
                    break
            if match is None:
                retained.append(rows)
                break
            other, common = match
            retained.remove(other)
            rows = independent_parent(rows, other, common, variables)
            assert rows is not None
    return [dict(rows=list(rows), weight=1) for rows in sorted(retained)]


def independent_projection(terms, variable, variables):
    projected = []
    bit = 1 << (variable + 1)
    for term in terms:
        rows = tuple(term['rows'])
        pivot_row = next((row for row in rows if row & bit), None)
        if pivot_row is None:
            continue  # Two extensions cancel in F2.
        remaining = [row ^ pivot_row if row & bit else row for row in rows if row != pivot_row]
        reduced = boundary_reference.carry_reference.reference_rref(remaining, variables)
        assert reduced is not None and len(reduced) + 1 == len(rows)
        assert all(not row & bit for row in reduced)
        projected.append(dict(rows=list(reduced), weight=1))
    return independent_coalesce(projected, variables)


def reference_interface(left, right, variables):
    assert left and right  # Empty joins have profile zero and no overlap range.
    shared = term_scope(left) & term_scope(right)
    a = [interface_trace(term['rows'], shared, variables) for term in left]
    b = [interface_trace(term['rows'], shared, variables) for term in right]
    core = None
    for rows in a + b:
        core = rows if core is None else common_rows(core, rows)
    core = () if core is None else core
    left_max, right_max = max(map(len, a), default=0), max(map(len, b), default=0)
    return dict(shared_mask=shared, left_traces=a, right_traces=b, core_rows=core,
                left_max_rank=left_max, right_max_rank=right_max,
                omega_bound=min(left_max, right_max) - len(core))


def reference_self_checks():
    rng, counts = random.Random(3464101), Counter()
    for variables in range(5):
        family = affine_reference.affine_supports(variables)
        for _ in range(64):
            terms = [dict(rows=list(rng.choice(family)['rows']), weight=1)
                     for _ in range(rng.randrange(0, 9))]
            normalized = independent_coalesce(terms, variables)
            assert profile(normalized) <= profile(terms)
            for word in range(1 << variables):
                assert literal_list(normalized, word) == literal_list(terms, word)
                counts['coalescence_literal_points'] += 1
            counts['coalescence_lists'] += 1
            if variables:
                variable = rng.randrange(variables)
                projected = independent_projection(normalized, variable, variables)
                assert profile(projected) <= profile(normalized)
                for word in range(1 << variables):
                    expected = literal_list(normalized, word & ~(1 << variable)) ^ literal_list(normalized, word | (1 << variable))
                    assert literal_list(projected, word) == expected
                    counts['projection_literal_points'] += 1
                counts['projection_lists'] += 1
            left = [dict(rows=list(rng.choice(family)['rows']), weight=1) for _ in range(rng.randrange(1, 5))]
            right = [dict(rows=list(rng.choice(family)['rows']), weight=1) for _ in range(rng.randrange(1, 5))]
            raw, overlaps = literal_consistent_pairs(left, right, variables)
            acquired = reference_interface(left, right, variables)
            if overlaps:
                omega = max(overlaps) - min(overlaps)
                assert omega <= acquired['omega_bound']
                assert profile(raw) <= (1 << omega) * profile(left) * profile(right)
                counts['nonempty_join_profiles'] += 1
            else:
                assert profile(raw) == 0
                counts['empty_join_profiles'] += 1
    return dict(counts)


def expected_profile(terms):
    ranks = [len(term['rows']) for term in terms]
    if not ranks:
        return dict(terms=0, phi=0, min_rank=None, max_rank=None, spread=0, rank_histogram=[])
    return dict(terms=len(ranks), phi=profile(terms), min_rank=min(ranks), max_rank=max(ranks),
                spread=max(ranks) - min(ranks), rank_histogram=[list(row) for row in sorted(Counter(ranks).items())])


def as_terms(rows):
    return [dict(rows=list(row), weight=1) for row in rows]


def producer_terms(terms):
    return tuple(Term(Fraction(1), tuple(term['rows']), ()) for term in terms)


def expected_plan(scopes, live, width):
    live = sorted(live)
    protected_mask = sum(1 << i for i in live if i < width)
    live_mask = sum(1 << i for i in live)
    nodes = []
    def create(lo, hi):
        index = len(nodes)
        node = dict(id=index, lo=lo, hi=hi, children=[], private=[], union_scope=0)
        nodes.append(node)
        if hi - lo > 1:
            mid = (lo + hi) // 2
            node['children'] = [create(lo, mid), create(mid, hi)]
        for scope in scopes[lo:hi]:
            node['union_scope'] |= scope
        return index
    root = create(0, len(scopes))
    occurrences = []
    for variable in live:
        positions = [i for i, scope in enumerate(scopes) if scope >> variable & 1]
        owner = None
        if variable >= width:
            if positions:
                containing = [node for node in nodes if all(node['lo'] <= i < node['hi'] for i in positions)]
                owner = min(containing, key=lambda node: node['hi'] - node['lo'])['id']
                assert (nodes[owner]['lo'], nodes[owner]['hi']) == interval_lca(positions[0], positions[-1], len(scopes))
            else:
                owner = root
            nodes[owner]['private'].append(variable)
        occurrences.append(dict(variable=variable, first=positions[0] if positions else None,
                                last=positions[-1] if positions else None, owner=owner, protected=variable < width))
    for node in nodes:
        contained = [other for other in nodes if node['lo'] <= other['lo'] and other['hi'] <= node['hi']]
        eliminated = sum(1 << variable for other in contained for variable in other['private'])
        node['eliminated_scope'] = eliminated
        node['boundary_scope'] = (node['union_scope'] | protected_mask) & ~eliminated
    assigned = [v for node in nodes for v in node['private']]
    assert len(assigned) == len(set(assigned)) and set(assigned) == {i for i in live if i >= width}
    return dict(root=root, nodes=nodes, occurrences=occurrences, protected_scope=protected_mask,
                live_scope=live_mask, empty_identity_root=not scopes)


def primitive_controls(subject):
    counts = Counter()
    for variables in range(4):
        for leaves in range(5):
            for scopes in product(range(1 << variables), repeat=leaves):
                for width in range(variables + 1):
                    expected = expected_plan(list(scopes), range(variables), width)
                    actual = subject.build_plan(list(scopes), set(range(variables)), width, subject.Meter())
                    assert actual == expected
                    counts['exhaustive_plans'] += 1
    assert counts['exhaustive_plans'] == 19814
    rng = random.Random(3605551)
    for _ in range(128):
        variables = rng.randrange(1, 11)
        live = [i for i in range(variables) if rng.randrange(2)]
        live_mask = sum(1 << i for i in live)
        scopes = [rng.randrange(1 << variables) & live_mask for _ in range(rng.randrange(0, 8))]
        width = rng.randrange(variables + 1)
        assert subject.build_plan(scopes, live, width, subject.Meter()) == expected_plan(scopes, live, width)
        counts['gapped_domain_plans'] += 1
    for variables in range(4):
        family = affine_reference.affine_supports(variables)
        for support in family:
            rows = support['rows']
            for allowed in range(1 << (variables + 1)):
                basis = tuple(1 << i for i in range(variables + 1) if allowed >> i & 1)
                expected = hull_reference.independent_intersection(rows, basis)
                assert subject.coordinate_trace(rows, allowed, subject.Meter()) == expected
                counts['coordinate_traces'] += 1
        for _ in range(128):
            left = [dict(rows=list(rng.choice(family)['rows']), weight=1) for _ in range(rng.randrange(1, 6))]
            right = [dict(rows=list(rng.choice(family)['rows']), weight=1) for _ in range(rng.randrange(1, 6))]
            assert subject.profile(producer_terms(left), subject.Meter()) == expected_profile(left)
            expected = reference_interface(left, right, variables)
            actual = subject.interface_bound(producer_terms(left), producer_terms(right), subject.Meter())
            wanted = dict(shared_scope=expected['shared_mask'], shared_variables=expected['shared_mask'].bit_count(),
                          left_trace_ranks=list(map(len, expected['left_traces'])),
                          right_trace_ranks=list(map(len, expected['right_traces'])),
                          max_left_trace_rank=expected['left_max_rank'], max_right_trace_rank=expected['right_max_rank'],
                          common_rows=list(expected['core_rows']), common_rank=len(expected['core_rows']),
                          omega_upper=expected['omega_bound'])
            assert actual == wanted
            _, overlaps = literal_consistent_pairs(left, right, variables)
            if overlaps:
                assert max(overlaps) - min(overlaps) <= actual['omega_upper']
            counts['interface_bounds'] += 1
            counts['profile_calls'] += 1
    assert subject.profile((), subject.Meter()) == expected_profile([])
    counts['profile_calls'] += 1
    return dict(counts)


def check_preprocessing(built, result):
    reference = boundary_reference.carry_reference
    canonical = [dict(row, polynomial=tuple(sorted(reference.padd(row['polynomial'])))) for row in built['rows']]
    reported = result.get('preprocessing')
    if reported is None:
        assert result['status'] == 'resource_limit'
        return None, Counter()
    prep = reference.independent_preprocess(built['variables'], canonical)
    if prep is None:
        assert reported == 'inconsistent' and result['status'] == 'complete' and result['boundary']['zero']
        return None, Counter()
    poly_digest = sha256(json.dumps(prep['polynomials'], sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    expected = dict(affine_rank=len(prep['rows']), rows=list(prep['rows']), free_variables=len(prep['variables']),
                    nonlinear_equations=len(prep['polynomials']), passes=prep['passes'],
                    remaining_variables=prep['variables'], polynomial_digest=poly_digest)
    assert reported == expected
    chosen = {}
    for index, row in enumerate(canonical):
        reduced = tuple(sorted(reference.substitute(row['polynomial'], prep['rows'])))
        if reduced and reduced not in chosen:
            assert reference.affine_row(reduced) is None and row['witness'] is not None
            chosen[reduced] = dict(source_index=index, witness={key: reference.affine_row(
                reference.substitute(reference.form(value), prep['rows'])) for key, value in row['witness'].items()})
    assert set(chosen) == set(prep['polynomials'])
    ordered = sorted(chosen, key=lambda poly: chosen[poly]['source_index'], reverse=result['order'] == 'descending')
    counters = Counter()
    for index, (certificate, poly) in enumerate(zip(result.get('source_certificates', []), ordered)):
        assert certificate['polynomial'] == list(poly)
        assert certificate['source_index'] == chosen[poly]['source_index']
        assert certificate['witness'] == chosen[poly]['witness']
        assert certificate['source'] == result['source'] and certificate['leaf_index'] == index
        counters['witness_image_assignments'] += reference.check_piece_certificate(built['variables'], certificate)
        counters['transported_certificates'] += 1
    assert len(result.get('source_certificates', [])) <= len(ordered)
    if 'tree_plan' in result:
        assert len(result['source_certificates']) == len(ordered)
    if 'tracked_rows' in result:
        tracked = [reduce_form(1 << (i + 1), prep['rows']) for i in range(built['alpha'])]
        assert result['tracked_rows'] == tracked
    return prep, counters


def validate_rows(rows, variables):
    for row in rows:
        assert type(row) is int and row >= 2 and row.bit_length() <= variables + 1
    assert boundary_reference.carry_reference.reference_rref(tuple(rows), variables) == tuple(rows)


def literal_node_check(event, plan_node, certificates, live):
    eliminated = plan_node['eliminated_scope']
    expected = {}
    polynomials = [certificate['polynomial'] for certificate in certificates[plan_node['lo']:plan_node['hi']]]
    for label in range(1 << len(live)):
        word = sum((label >> i & 1) << variable for i, variable in enumerate(live))
        boundary_word = word & ~eliminated
        value = int(all(affine_reference.polynomial_value(poly, word) == 0 for poly in polynomials))
        expected[boundary_word] = expected.get(boundary_word, 0) ^ value
    output = as_terms(event['output_rows'])
    for word, value in expected.items():
        assert literal_list(output, word) == value
    return dict(node_literal_assignments=1 << len(live), node_literal_boundary_values=len(expected))


def inspect_tree(built, result, *, literal=False):
    variables, width = built['variables'], built['alpha']
    prep, counts = check_preprocessing(built, result)
    hull_checks = hull_reference.inspect_hull_trace(result, variables)
    counts.update({f'hull_{key}': value for key, value in hull_checks.items()})
    if 'tree_plan' not in result:
        assert not result['trace']
        return counts
    assert prep is not None
    certificates = result['source_certificates']
    leaves = [certificate['normalized_pieces'] for certificate in certificates]
    scopes = [term_scope(terms) for terms in leaves]
    expected = expected_plan(scopes, prep['variables'], width)
    plan = result['tree_plan']
    assert plan == expected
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
    return counts


def small_system_controls(builder, subject):
    sources, source_totals = boundary_reference.carry_reference.small_sources(builder)
    systems = [built for built, _ in sources]
    rng = random.Random(2449489)
    for _ in range(128):
        variables = rng.randrange(0, 8)
        width = rng.randrange(variables + 1)
        records = []
        for _ in range(rng.randrange(0, 6)):
            witness = {key: rng.randrange(1 << (variables + 1))
                       for key in boundary_reference.carry_reference.WITNESS_KEYS}
            records.append(dict(polynomial=tuple(sorted(boundary_reference.carry_reference.witness_polynomial(witness))),
                                witness=witness))
        if rng.randrange(2):
            records.append(boundary_reference.affine_record(rng.randrange(1 << (variables + 1))))
        systems.append(dict(variables=variables, alpha=width, rows=records))
    product_row, affine_row = boundary_reference.product_record, boundary_reference.affine_record
    witness = dict(L=8, u0=2, v0=4, ell0=0, u1=2, v1=4, ell1=0)
    witness_only = dict(polynomial=tuple(sorted(boundary_reference.carry_reference.witness_polynomial(witness))), witness=witness)
    named = {
        'zero_variable_unit': (0, 0, []),
        'free_protected': (2, 2, []),
        'free_private': (2, 1, []),
        'all_private': (2, 0, [product_row(0, 1)]),
        'protected_equal_coordinates': (3, 2, [affine_row(6), product_row(0, 2)]),
        'parity_only_constraint': (2, 1, [product_row(0, 1)]),
        'join_without_private': (3, 3, [product_row(0, 1), product_row(1, 2)]),
        'contradictory_input': (2, 2, [affine_row(2), affine_row(3)]),
        'disjoint_private_pairs': (4, 0, [product_row(0, 1), product_row(2, 3)]),
        'shared_private_at_root': (3, 1, [product_row(0, 1), product_row(1, 2)]),
        'nonadjacent_occurrences': (6, 2, [product_row(0, 2), product_row(1, 3), product_row(2, 4), product_row(3, 5)]),
        'witness_only_private': (3, 1, [witness_only]),
        'unused_protected': (3, 2, [product_row(0, 2)]),
        'gapped_preprocessing': (5, 2, [affine_row(22), product_row(3, 2), product_row(2, 4)]),
        'original_factor_pin': (3, 2, [affine_row(5), product_row(0, 2)]),
    }
    for name, (variables, width, rows) in named.items():
        systems.append(dict(variables=variables, alpha=width, rows=rows, audit_name=name))
    totals = Counter(systems=len(systems), literal_source_assignments=source_totals['literal_assignments'])
    named_results = {}
    for built in systems:
        expected = boundary_reference.literal_boundary(built['variables'], built['rows'], built['alpha'])
        for source, order in product(('disjoint', 'overlap'), ('ascending', 'descending')):
            result = subject.contract(built['variables'], built['rows'], factor_width=built['alpha'], source=source, order=order)
            assert result['status'] == 'complete', (built, source, order, result)
            totals.update(boundary_reference.check_boundary(built, result, expected))
            totals.update(inspect_tree(built, result, literal=True))
            totals['contract_calls'] += 1
            if 'audit_name' in built:
                named_results[f"{built['audit_name']}:{source}:{order}"] = result
    for source, order in product(('disjoint', 'overlap'), ('ascending', 'descending')):
        private = named_results[f'free_private:{source}:{order}']
        assert private['boundary']['zero']
        assert private['tree_plan']['empty_identity_root']
        assert private['trace'][0]['eliminations'][0]['variable'] == 1
        protected = named_results[f'free_protected:{source}:{order}']
        assert protected['boundary']['live'] == [0, 1]
        disjoint = named_results[f'disjoint_private_pairs:{source}:{order}']
        assert not disjoint['boundary']['zero'] and disjoint['boundary']['terms'] == as_terms([[]])
        assert all(event['output_profile']['phi'] == 1 for event in disjoint['trace'])
        unused = named_results[f'unused_protected:{source}:{order}']
        assert unused['boundary']['live'] == [0, 1]
        assert next(row for row in unused['tree_plan']['occurrences'] if row['variable'] == 1)['owner'] is None
    return dict(summary=dict(totals), named_controls=named_results)


def cap_controls(subject):
    rows = [boundary_reference.product_record(0, 1), boundary_reference.product_record(1, 2)]
    built = dict(variables=3, alpha=1, rows=rows)
    full = subject.contract(3, rows, factor_width=1)
    assert full['status'] == 'complete' and not full['boundary']['zero']
    complete_steps = full['work']['steps']
    stages, partial_checks = Counter(), Counter()
    for limit in range(complete_steps):
        capped = subject.contract(3, rows, factor_width=1, caps=dict(max_steps=limit))
        assert capped['status'] == 'resource_limit' and capped['reason'] == 'steps'
        assert 'boundary' not in capped
        partial_checks.update(inspect_tree(built, capped, literal=True))
        stages[capped['stage']] += 1
    other = []
    for caps, reason in ((dict(max_variables=2), 'input_variables'),
                         (dict(max_equations=1), 'input_equations'),
                         (dict(max_terms=0), 'list_terms'),
                         (dict(max_term_products=0), 'term_products'),
                         (dict(max_coefficient_bits=0), 'coefficient_bits')):
        capped = subject.contract(3, rows, factor_width=3, caps=caps)
        assert capped['status'] == 'resource_limit' and capped['reason'] == reason
        assert 'boundary' not in capped
        if reason == 'term_products':
            assert capped['stage'] == 'tree_join'
        other.append(capped)
    malformed = [dict(factor_width=None), dict(factor_width=-1), dict(factor_width=4),
                 dict(factor_width=True), dict(factor_width=1, order='states_forward'),
                 dict(factor_width=1, source='unknown')]
    for kwargs in malformed:
        try:
            subject.contract(3, rows, **kwargs)
        except (ValueError, TypeError):
            pass
        else:
            raise AssertionError('invalid balanced-tree arguments accepted')
    try:
        subject.contract(3, rows)
    except TypeError:
        pass
    else:
        raise AssertionError('missing protected width accepted')
    return dict(full_steps=complete_steps, step_cap_calls=complete_steps, other_cap_calls=len(other),
                malformed_calls=len(malformed) + 1, step_cap_stages=dict(stages),
                partial_trace_checks=dict(partial_checks), other_caps=other)


def replay_trial(builder, compiler, moments, trial, declared, truth_cache, counts):
    N, source, order = (trial[key] for key in ('N', 'source', 'order'))
    classes, decisions, used_steps = [], [], 0
    def finish(status, **details):
        contractions = [record['contraction']['work'] for record in classes if 'contraction' in record]
        readouts = [record['readout']['work'] for record in classes if 'readout' in record]
        result = dict(N=N, input_bits=N.bit_length(), source=source, order=order, status=status,
            classes=classes, decisions=decisions,
            work=dict(class_calls=len(classes), contraction_steps=sum(w['steps'] for w in contractions),
                moment_steps=sum(w['steps'] for w in readouts), total_steps=used_steps,
                term_products=sum(w['term_products'] for w in contractions)), **details)
        assert json.loads(json.dumps(result)) == trial, (N, source, order, status)
        return dict(N=N, source=source, order=order, status=status, work=result['work'],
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
                                   source=source, order=order, caps=dict(declared['class_caps'], max_steps=budget))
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


def node_statistics(trials):
    records = [dict(N=t['N'], source=t['source'], order=t['order'], event=event)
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
                    source=winner['source'], order=winner['order'], node_id=event['node_id'], interval=event['interval'])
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


def audit_public_trials(builder, compiler, moments, declaration_path, result_path):
    declared, saved = json.loads(declaration_path.read_text()), json.loads(result_path.read_text())
    assert declared['schema'] == 'balanced-carry-factor-declaration-v1'
    assert saved['schema'] == 'balanced-carry-factor-runs-v1'
    assert saved['declaration'] == declared and saved['public_attempts'] == 1
    assert declared['trials'] == len(saved['trials']) == declared['declared_trials'] == 40
    baseline_path = HERE / declared['baseline_path']
    baseline = json.loads(baseline_path.read_text())
    assert binding(baseline_path)['sha256'] == declared['baseline_sha256']
    baseline_audit_path = HERE / 'results/common-hull-compiler-audit.json'
    baseline_audit = json.loads(baseline_audit_path.read_text())
    assert baseline_audit['all_passed'] is True
    assert baseline_audit['public_trials']['result_binding'] == binding(baseline_path)
    for key in ('fixtures', 'compiler_sources', 'orders', 'trials', 'class_order', 'public_arguments',
                'class_caps', 'source_caps', 'max_classes', 'max_trial_steps', 'stop_policy', 'readout_policy'):
        assert declared[key] == baseline['declaration'][key]
    hashes = {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    assert hashes == declared['sources']
    for name, digest in hashes.items():
        if name in baseline['declaration']['sources']:
            assert digest == baseline['declaration']['sources'][name]
    expected_order = [(f['N'], source, order) for f in declared['fixtures']
                      for source in declared['compiler_sources'] for order in declared['orders']]
    assert [(t['N'], t['source'], t['order']) for t in saved['trials']] == expected_order
    counts, truth_cache, records = Counter(), {}, []
    for i, trial in enumerate(saved['trials']):
        records.append(replay_trial(builder, compiler, moments, trial, declared, truth_cache, counts))
        if (i + 1) % 10 == 0:
            print(json.dumps(dict(public_trials_replayed=i + 1, completed_nodes_checked=counts['completed_nodes_checked'])), flush=True)
    summaries, acquisition = {}, {}
    for source in declared['compiler_sources']:
        for order in declared['orders']:
            group = [t for t in saved['trials'] if t['source'] == source and t['order'] == order]
            key = source + ':' + order
            summaries[key] = dict(trials=len(group), factors=sum(t['status'] == 'factor' for t in group),
                **{name: sum(t['work'][name] for t in group) for name in
                   ('class_calls', 'contraction_steps', 'moment_steps', 'total_steps', 'term_products')})
            build_work = Counter()
            for trial in group:
                for row in trial['classes']:
                    build_work.update(row.get('build_work', row.get('source_record', {}).get('work', {})))
            acquisition[key] = dict(source_builds=sum(len(t['classes']) for t in group), build_work=dict(build_work))
    assert summaries == saved['summary']
    comparisons = []
    for old, new in zip(baseline['trials'], saved['trials']):
        assert (old['N'], old['source'], old['order']) == (new['N'], new['source'], new['order'])
        comparisons.append(dict(N=new['N'], source=new['source'], order_label=new['order'],
            baseline_status=old['status'], tree_status=new['status'],
            baseline_steps=old['work']['total_steps'], tree_steps=new['work']['total_steps']))
    assert hashes == {name: binding(HERE / name)['sha256'] for name in declared['sources']}
    return dict(declaration_binding=binding(declaration_path), result_binding=binding(result_path),
        baseline_binding=binding(baseline_path), baseline_audit_binding=binding(baseline_audit_path), source_hashes=hashes,
        records=records, summaries=summaries, audit_replay_work=dict(counts), node_statistics=node_statistics(saved['trials']),
        independent_integer_references=[dict(N=key[0], alpha=key[1], beta=key[2], **truth)
                                       for key, (truth, _) in sorted(truth_cache.items())],
        separately_aggregated_source_acquisition=acquisition, policy_label_comparisons=comparisons,
        changed_order_semantics=declared['order_semantics'], baseline_arithmetic_replays=0)


def public_branches(builder, compiler, moments, algorithm, declared):
    counts, truth_cache, records, public_work = Counter(), {}, [], Counter()
    for N, class_count in ((51, 4), (15, 2), (49, 0), ((1 << 33) + 1, 0)):
        trial = json.loads(json.dumps(algorithm.factor(N, source='disjoint', order='ascending')))
        replay = replay_trial(builder, compiler, moments, trial, declared, truth_cache, counts)
        assert len(trial['classes']) == class_count
        if N in (51, 15):
            assert trial['status'] == 'factor' and trial['divisor'] == 3 and trial['partner'] == N // 3
            assert trial['method'] == 'shared_first_moment'
            assert all(row['mode'] == 'zero_moments_empty_under_promise' for row in trial['decisions'][:-1])
        elif N == 49:
            assert trial['status'] == 'factor' and trial['divisor'] == trial['partner'] == 7
            assert trial['method'] == 'public_square_check'
        else:
            assert trial['status'] == 'resource_limit' and trial['reason'] == 'input_bits'
        public_work.update(trial['work'])
        records.append(dict(public_result=trial, independent_replay=replay))
    assert counts['contract_calls'] == counts['public_moment_calls'] == 6
    return dict(cases=records, additional_public_factor_calls=4, additional_public_work=dict(public_work),
                independent_replay_work=dict(counts), scope='Four separate audit branch controls, with independent replay of all six acquired classes.')


def driver_import_check():
    old_path, new_path = HERE / 'public_common_hull_factor.py', HERE / 'public_balanced_carry_factor.py'
    old, new = ast.parse(old_path.read_text()), ast.parse(new_path.read_text())
    for tree in (old, new):
        tree.body = tree.body[1:]  # Module docstring only.
    replacements = 0
    for node in ast.walk(new):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == 'balanced_carry_tree':
                    alias.name = 'common_hull_carry_compiler'
                    replacements += 1
    assert replacements == 1 and ast.dump(old) == ast.dump(new)
    return dict(old=binding(old_path), new=binding(new_path), sole_executable_change='compiler import')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/balanced-carry-tree-audit.json')
    parser.add_argument('--declaration', type=Path, default=HERE / 'results/balanced-carry-factor-declaration.json')
    parser.add_argument('--runs', type=Path, default=HERE / 'results/balanced-carry-factor-runs.json')
    args = parser.parse_args()
    import balanced_carry_tree as subject
    import carry_state_source as builder
    import affine_boundary_moments as moments
    import public_balanced_carry_factor as algorithm
    paths = [Path(module.__file__) for module in
             (subject, builder, moments, algorithm, boundary_reference, hull_reference, affine_reference)]
    before = {p.name: binding(p) for p in paths}
    result = dict(schema='balanced-carry-tree-audit-v1', auditor_binding=binding(Path(__file__)), source_bindings=before,
        independent_reference_controls=reference_self_checks(), primitives=primitive_controls(subject),
        small_systems=small_system_controls(builder, subject), caps=cap_controls(subject),
        driver_import_check=driver_import_check(),
        public_trials=audit_public_trials(builder, subject, moments, args.declaration, args.runs),
        public_branches=public_branches(builder, subject, moments, algorithm, json.loads(args.declaration.read_text())),
        all_passed=True)
    assert before == {p.name: binding(p) for p in paths}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(all_passed=True, primitives=result['primitives'], small_systems=result['small_systems']['summary'],
        public=result['public_trials']['summaries'], replay=result['public_trials']['audit_replay_work'],
        node_statistics=result['public_trials']['node_statistics']), sort_keys=True))


if __name__ == '__main__':
    main()
