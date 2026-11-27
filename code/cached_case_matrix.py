#!/usr/bin/env python3
"""Exact pin-template cache for a fixed inherited-degree Boolean matrix.

The base normal form is a linear projection, not a ring homomorphism.
Templates multiply before reduction. Branches keep raw affine row spaces.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path

import boolean_linear_closure as baseline
import shared_case_matrix as shared
import case_split_examples as examples
import adder_presentations as presentations


CAPS = dict(shared.CAPS)
DECLARATIONS = [(2491, 6, 6, 'expanded', None, 3),
                (10403, 7, 7, 'direct', None, None),
                (10403, 7, 7, 'direct', 0, None)]
BATCH_SIZE = 8
PREFIX_CAPS = dict(max_variables=256, max_columns=2000, max_generated_rows=5000,
                   max_matrix_bits=5000000, max_term_operations=1000000,
                   max_bitset_xors=1000000, max_xor_bit_work=1000000000)


def digest(x):
    return sha256(json.dumps(x, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def differences(after, before):
    return {key: after[key]-before.get(key, 0) for key in after if key != 'peak_basis_rows'}


def cached_pool(variables, equations, independent_forms, pairs, degree=2, *, caps=None):
    """Pair labels0..r, with0 the zero form; affine constants are retained."""
    limits = dict(CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown cap')
        limits.update(caps)
    for key, value in limits.items():
        if type(value) is not int or value < 0:
            raise ValueError(f'{key} must be a nonnegative integer')
    if type(variables) is not int or variables < 0 or type(degree) is not int or degree < 1:
        raise ValueError('invalid variables/degree')
    meter = shared.Meter(limits)
    meter.work.update(base_row_instances=0, template_row_instances=0, branch_row_instances=0,
                      encoding_index_lookups=0, normal_form_pivot_tests=0,
                      residual_pivot_tests=0, cache_reads=0, extraction_row_visits=0,
                      copied_base_affine_rows=0, independence_pivot_tests=0,
                      affine_merge_reserved_bit_work=0, affine_merge_calls_completed=0,
                      completed_splits=0)
    common = dict(variables=variables, degree=degree, caps=limits)
    plan = None

    def resource(reason):
        return dict(common, status='resource_limit', reason=reason, plan=plan, work=meter.work,
                    affine_merge_reserved_bit_work=meter.work['affine_merge_reserved_bit_work'])

    if variables > limits['max_variables'] or degree > limits['max_degree']:
        return resource('dimension')
    if any(not isinstance(x, (list, tuple)) for x in (equations, independent_forms, pairs)):
        raise ValueError('all inputs must be explicit lists')
    if len(equations) > limits['max_equations'] or max(len(independent_forms), len(pairs)) > limits['max_selectors']:
        return resource('input_count')
    if any(not isinstance(poly, (list, tuple)) for poly in list(equations)+list(independent_forms)):
        raise ValueError('polynomials must be explicit monomial lists')
    input_terms = sum(map(len, equations))+sum(map(len, independent_forms))
    if input_terms > limits['max_term_operations']:
        return resource('input_terms')
    generators = sorted({shared.normalized(g, variables, 2) for g in equations}-{()})
    forms = [shared.normalized(ell, variables, 1) for ell in independent_forms]
    r, s = len(forms), len(pairs)
    for pair in pairs:
        if (not isinstance(pair, (tuple, list)) or len(pair) != 2 or
            any(type(x) is not int or not 0 <= x <= r for x in pair) or pair[0] == pair[1]):
            raise ValueError('pairs must contain distinct labels0..r; repetitions across pairs are allowed')
    C = sum(comb(variables, j) for j in range(min(variables, degree)+1))
    P = sum(comb(variables, j) for j in range(min(variables, degree-1)+1))
    R = sum(sum(comb(variables, j) for j in range(min(variables, degree-max(t.bit_count() for t in g))+1))
            for g in generators if max(t.bit_count() for t in g) <= degree)
    templates = (r+1)*P if s else 0
    total_rows = R+templates+2*s*P
    old_storage = ((C+4)*C+2*C*(variables+1)+4*(s+1)*(variables+1)**2
                   +2*s*C*max(1, C.bit_length()))
    cache_bits = templates*C
    cache_index_bits = 4*templates*max(1, (C+P+r+1).bit_length())
    matrix_bits = old_storage+cache_bits+cache_index_bits
    merge_bound = 8*(s+1)*(variables+1)**3
    plan = dict(columns=C, pin_multipliers=P, independent_forms=r, selectors=s,
                base_rows=R, template_rows=templates, branch_residual_rows=2*s*P,
                total_row_instances=total_rows, coefficient_cache_bits=cache_bits,
                cache_index_bits=cache_index_bits, logical_matrix_bit_bound=matrix_bits,
                affine_merge_bit_bound=merge_bound,
                reference_shared_rows=R+2*s*P,
                scope='All row instances including precomputed templates are charged; not a reduced-row-count claim.')
    if C > limits['max_columns']:
        return resource('columns')
    if total_rows > limits['max_rows']:
        return resource('rows')
    if matrix_bits > limits['max_matrix_bits']:
        return resource('matrix_bits')
    if merge_bound > limits['max_affine_merge_bit_work']:
        return resource('affine_merge_bit_work')
    # Reserve the entire conservative merge budget once. Keep this charge
    # even when a later arithmetic cap interrupts a partially completed pool.
    meter.work['affine_merge_reserved_bit_work'] = merge_bound
    columns = list(shared.masks(variables, degree))
    multipliers = list(shared.masks(variables, degree-1))
    index = {term: at for at, term in enumerate(columns)}
    basis, base_pivots, splits = {}, [], []

    def encode(g, multiplier):
        meter.terms(len(g))
        row = 0
        for term in g:
            meter.work['encoding_index_lookups'] += 1
            row = meter.xor(row, 1 << index[term | multiplier])
        return row

    def insert_base(row):
        while row:
            meter.work['pivot_tests'] += 1
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                meter.work['peak_basis_rows'] = max(meter.work['peak_basis_rows'], len(basis))
                return
            row = meter.xor(row, basis[pivot])

    def normal_form(row):
        # Unlike insertion, do NOT stop at a leading non-base column.
        # Every base-pivot coordinate must vanish, including lower ones.
        for pivot in base_pivots:
            meter.work['normal_form_pivot_tests'] += 1
            if (row >> pivot) & 1:
                row = meter.xor(row, basis[pivot])
        return row

    def affine_rows(echelon):
        rows = []
        for pivot, value in sorted(echelon.items()):
            meter.work['extraction_row_visits'] += 1
            if columns[pivot].bit_count() > 1:
                continue
            terms = []
            while value:
                bit = value & -value
                terms.append(columns[bit.bit_length()-1])
                value = meter.xor(value, bit)
            rows.append(baseline.affine_row(terms))
        return rows

    try:
        independent = {}
        for ell in forms:
            row = baseline.affine_row(ell) >> 1
            while row:
                meter.work['independence_pivot_tests'] += 1
                pivot = row.bit_length()-1
                if pivot not in independent:
                    independent[pivot] = row
                    break
                row = meter.xor(row, independent[pivot])
            if not row:
                raise ValueError('observed affine forms must have independent linear parts')
        before_base = dict(meter.work)
        for g in generators:
            dg = max(term.bit_count() for term in g)
            if dg <= degree:
                for multiplier in shared.masks(variables, degree-dg):
                    row = encode(g, multiplier)
                    meter.work['generated_rows'] += 1
                    meter.work['base_row_instances'] += 1
                    insert_base(row)
        base_pivots = sorted(basis, reverse=True)
        base = dict(rank=len(basis), digest=baseline.basis_digest(basis),
                    echelon_rows=[[p, basis[p]] for p in sorted(basis)],
                    phase_work=differences(meter.work, before_base))
        base_affine = affine_rows(basis)
        base['affine_rows'] = base_affine
        before_templates = dict(meter.work)
        cache = []
        if s:
            for ell in [(0,)]+forms:
                table = []
                for multiplier in multipliers:
                    table.append(normal_form(encode(ell, multiplier)))
                    meter.work['generated_rows'] += 1
                    meter.work['template_row_instances'] += 1
                cache.append(table)
        template_work = differences(meter.work, before_templates)
        for pair_index, (i, j) in enumerate(pairs):
            selector = baseline.parity_poly(*(forms[i-1] if i else ()), *(forms[j-1] if j else ()))
            branches = []
            for value in (0, 1):
                before = dict(meter.work)
                residual = {}
                for at in range(P):
                    row = 0
                    for label in (i, j):
                        if label:
                            meter.work['cache_reads'] += 1
                            row = meter.xor(row, cache[label][at])
                    if value:
                        meter.work['cache_reads'] += 1
                        row = meter.xor(row, cache[0][at])
                    meter.work['generated_rows'] += 1
                    meter.work['branch_row_instances'] += 1
                    while row:
                        meter.work['pivot_tests'] += 1
                        meter.work['residual_pivot_tests'] += 1
                        pivot = row.bit_length()-1
                        if pivot not in residual:
                            residual[pivot] = row
                            meter.work['peak_basis_rows'] = max(meter.work['peak_basis_rows'], len(basis)+len(residual))
                            break
                        row = meter.xor(row, residual[pivot])
                # The residuals have zero base-pivot coordinates. Hence base
                # plus residual echelon rows form one echelon basis, and only
                # their low-pivot rows can contribute affine polynomials.
                added_affine = affine_rows(residual)
                meter.work['copied_base_affine_rows'] += len(base_affine)
                branch_affine = base_affine+added_affine
                branches.append(dict(value=value, affine_rows=branch_affine,
                                     rank=len(basis)+len(residual), residual_rank=len(residual),
                                     residual_basis_digest=baseline.basis_digest(residual),
                                     residual_pivots=sorted(residual),
                                     work=differences(meter.work, before)))
            merged = examples.intersect_row_spaces(branches[0]['affine_rows'], branches[1]['affine_rows'], variables+1)
            meter.work['affine_merge_calls_completed'] += 1
            meter.work['completed_splits'] += 1
            splits.append(dict(index=pair_index, pair=[i, j], selector=list(selector),
                               branches=branches, merged_affine_rows=merged,
                               cumulative_work=dict(meter.work)))
        pooled = list(examples.row_basis([row for split in splits for row in split['merged_affine_rows']]).values()) if s else base_affine
        meter.work['affine_merge_calls_completed'] += 1
        assert meter.work['generated_rows'] == total_rows
        return dict(common, status='complete', plan=plan, work=meter.work,
                    normalized_generators=[list(g) for g in generators],
                    independent_forms=[list(ell) for ell in forms], pairs=[list(p) for p in pairs],
                    columns=columns, multipliers=multipliers, base=base,
                    templates=cache, template_phase_work=template_work,
                    splits=splits, pooled_affine_rows=pooled,
                    affine_merge_count=s+1, affine_merge_bit_bound=merge_bound,
                    interpretation='Exact inherited-degree raw affine row spaces; not counts or stronger refutation.')
    except shared.Limit as exc:
        return resource(exc.reason)


def compare_reference(result):
    assert result['status'] == 'complete'
    selectors = [split['selector'] for split in result['splits']]
    reference = shared.pool(result['variables'], result['normalized_generators'], selectors,
                            degree=result['degree'], caps=result['caps'])
    assert reference['status'] == 'complete'
    assert reference['base']['digest'] == result['base']['digest']
    comparisons = []
    for old, new in zip(reference['splits'], result['splits']):
        assert old['selector'] == new['selector']
        for a, b in zip(old['branches'], new['branches']):
            assert a['rank'] == b['rank']
            assert examples.same_span(a['affine_rows'], b['affine_rows'])
        assert examples.same_span(old['merged_affine_rows'], new['merged_affine_rows'])
        comparisons.append(dict(index=new['index'], branch_spaces_equal=True, merged_spaces_equal=True))
    assert examples.same_span(reference['pooled_affine_rows'], result['pooled_affine_rows'])
    return dict(reference=reference, exact_span_comparisons=comparisons,
                differences=dict(term_operations=result['work']['term_operations']-reference['work']['term_operations'],
                                 bitset_xors=result['work']['bitset_xors']-reference['work']['bitset_xors'],
                                 xor_bit_work=result['work']['xor_bit_work']-reference['work']['xor_bit_work'],
                                 cached_normal_form_pivot_tests=result['work']['normal_form_pivot_tests'],
                                 cached_residual_pivot_tests=result['work']['residual_pivot_tests'],
                                 reference_pivot_tests=reference['work']['pivot_tests']),
                scope='Positive differences are retained costs; normal-form scans are additional charged work.')


def plain_normal(row, echelon):
    for pivot, basis_row in reversed(echelon):
        if (row >> pivot) & 1:
            row ^= basis_row
    return row


def exhaustive_small():
    polynomials = [tuple(j for j in range(4) if (code >> j) & 1) for code in range(16)]
    records = []
    checks = dict(systems=0, branch_spaces=0, common_spaces=0,
                  normal_form_vectors=0, linearity_pairs=0,
                  idempotence=0, zero_pivot_checks=0, kernel_checks=0)
    # Affine constants are deliberately present in the independent forms.
    forms, pairs = [(0, 1), (2,)], [(0, 1), (0, 2), (1, 2)]
    for a in range(16):
        for b in range(16):
            result = cached_pool(2, [polynomials[a], polynomials[b]], forms, pairs)
            assert result['status'] == 'complete'
            comparison = compare_reference(result)
            echelon = result['base']['echelon_rows']
            pivot_mask = sum(1 << p for p, _ in echelon)
            span = {0}
            for _, row in echelon:
                span |= {x ^ row for x in list(span)}
            normals = [plain_normal(row, echelon) for row in range(16)]
            for row, normal in enumerate(normals):
                assert normal & pivot_mask == 0
                assert plain_normal(normal, echelon) == normal
                assert (normal == 0) == (row in span)
                assert (row ^ normal) in span
                checks['normal_form_vectors'] += 1
                checks['idempotence'] += 1
                checks['zero_pivot_checks'] += 1
                checks['kernel_checks'] += 1
            for x in range(16):
                for y in range(16):
                    assert normals[x ^ y] == normals[x] ^ normals[y]
                    checks['linearity_pairs'] += 1
            checks['systems'] += 1
            checks['branch_spaces'] += 6
            checks['common_spaces'] += 3
            records.append(dict(generator_codes=[a, b], cached=result, comparison=comparison))
    return dict(records=records, counts=checks)


def acquire_prefix(N, alpha, beta, presentation, seed, limit_forms):
    limits = dict(baseline.DEFAULT_CAPS, **PREFIX_CAPS)
    if presentation == 'expanded':
        circuit = baseline.build_multiplier(N, alpha, beta, caps=limits)
        construction = dict(scope='Frozen expanded canonical multiplier; structural construction counts, not timings',
                            build_work=dict(allocated_variables=circuit.get('variables', 0),
                                            gate_instructions=len(circuit.get('gates', [])),
                                            pins=len(circuit.get('pins', [])),
                                            emitted_equations=len(circuit.get('equations', [])),
                                            equation_monomials=sum(map(len, circuit.get('equations', [])))))
    else:
        plan = presentations.compression_plan(alpha, beta, seed)
        circuit = presentations.build_presentation(N, alpha, beta, 'direct', plan, caps=limits)
        construction = dict(plan=plan, build_work=circuit['build_work'])
    if circuit['status'] != 'built':
        return dict(status='resource_limit', reason='circuit', circuit=circuit)
    prefix = baseline.linear_closure(circuit['variables'], circuit['equations'], degree=2, caps=limits)
    if 'expressions' not in prefix:
        return dict(status='resource_limit', reason='prefix_chart', prefix=prefix)
    free = baseline.active_variables(prefix['expressions'])
    rename = {old: new for new, old in enumerate(free)}
    meter = baseline.Meter(limits)
    transform = dict(relabel_monomials=0, relabel_variable_bits=0, selector_tests=0, selector_xors=0)

    def convert(poly):
        out = []
        for monomial in poly:
            value, pending = 0, monomial
            transform['relabel_monomials'] += 1
            while pending:
                bit = pending & -pending
                old = bit.bit_length()-1
                assert old in rename
                value |= 1 << rename[old]
                pending ^= bit
                transform['relabel_variable_bits'] += 1
            out.append(value)
        return tuple(out)

    try:
        equations = sorted({baseline.substitute_equation(g, prefix['expressions'], meter)
                            for g in circuit['equations']}-{()})
    except baseline.ResourceLimit as exc:
        return dict(status='resource_limit', reason='prefix_substitution_'+exc.reason,
                    prefix=prefix, substitution_work=meter.work)
    equations = [convert(g) for g in equations]
    forms, bits, independent = [], [], {}
    for bit, variable in enumerate(circuit['x_variables']):
        ell = convert(baseline.affine_to_polynomial(prefix['expressions'][variable]))
        row = baseline.affine_row(ell) >> 1
        while row:
            transform['selector_tests'] += 1
            pivot = row.bit_length()-1
            if pivot not in independent:
                independent[pivot] = row
                forms.append(ell)
                bits.append(bit)
                break
            row ^= independent[pivot]
            transform['selector_xors'] += 1
        if limit_forms is not None and len(forms) >= limit_forms:
            break
    return dict(status='ready', N=N, alpha=alpha, beta=beta, presentation=presentation, seed=seed,
                construction=construction, prefix_caps=limits, prefix=prefix,
                substitution_work=meter.work, transformation_work=transform,
                free_original_variables=free, variables=len(free), equations=equations,
                forms=forms, selected_first_factor_bits=bits, no_factor_input=True)


def checks():
    small = exhaustive_small()
    actual = []
    for declaration in DECLARATIONS:
        prefix = acquire_prefix(*declaration)
        record = dict(declaration=declaration, prefix=prefix, batches=[])
        if prefix['status'] == 'ready':
            all_pairs = list(combinations(range(len(prefix['forms'])+1), 2))
            for start in range(0, len(all_pairs), BATCH_SIZE):
                pairs = all_pairs[start:start+BATCH_SIZE]
                cached = cached_pool(prefix['variables'], prefix['equations'], prefix['forms'], pairs)
                comparison = compare_reference(cached) if cached['status'] == 'complete' else None
                record['batches'].append(dict(start=start, pairs=pairs, cached=cached, comparison=comparison))
            print(json.dumps(dict(N=prefix['N'], tree_seed=prefix['seed'], variables=prefix['variables'],
                                  observed_forms=len(prefix['forms']), batches=[b['cached']['status'] for b in record['batches']],
                                  xor_bit_differences=[None if b['comparison'] is None else b['comparison']['differences']['xor_bit_work']
                                                       for b in record['batches']])), flush=True)
        actual.append(record)
    resource = []
    for overrides in ({'max_variables': 0}, {'max_selectors': 0}, {'max_columns': 0},
                      {'max_rows': 0}, {'max_matrix_bits': 0}, {'max_term_operations': 0},
                      {'max_bitset_xors': 0}, {'max_xor_bit_work': 0}, {'max_affine_merge_bit_work': 0}):
        answer = cached_pool(2, [(1, 3)], [(0, 1), (2,)], [(0, 1)], caps=overrides)
        assert answer['status'] == 'resource_limit' and 'pooled_affine_rows' not in answer
        resource.append(dict(overrides=overrides, result=answer))
    # Disclosed late-cap regression on the existing two-variable fixture:
    # stop at exactly the paid XOR count after its first completed split.
    toy_args = (2, [(1, 3)], [(0, 1), (2,)], [(0, 1), (0, 2), (1, 2)])
    toy_complete = cached_pool(*toy_args)
    first_split_work = toy_complete['splits'][0]['cumulative_work']
    threshold = first_split_work['bitset_xors']
    late = cached_pool(*toy_args, caps={'max_bitset_xors': threshold})
    assert late['status'] == 'resource_limit' and late['reason'] == 'bitset_xors'
    assert late['work']['completed_splits'] == 1 and 'pooled_affine_rows' not in late
    assert late['work']['affine_merge_calls_completed'] == 1
    assert late['affine_merge_reserved_bit_work'] == toy_complete['plan']['affine_merge_bit_bound']
    for key, value in first_split_work.items():
        assert late['work'][key] >= value
    resource.append(dict(overrides={'max_bitset_xors': threshold}, result=late,
                         first_completed_split_work=first_split_work,
                         threshold_scope='Selected from the completed existing toy; no arithmetic model or cap rescue added.'))
    malformed = []
    for forms, pairs in [([(1,), (0, 1)], [(0, 1)]), ([(1,)], [(1, 1)]), ([(1,)], [(0, 2)])]:
        try:
            cached_pool(2, [(1, 3)], forms, pairs)
        except ValueError as exc:
            malformed.append(str(exc))
        else:
            raise AssertionError('invalid forms or labels admitted')
    batches = [b for r in actual for b in r['batches']]
    completed = [b for b in batches if b['cached']['status'] == 'complete']
    summary = dict(small['counts'], arithmetic_models=len(actual), arithmetic_batches=len(batches),
                   completed_arithmetic_batches=len(completed), capped_arithmetic_batches=len(batches)-len(completed),
                   arithmetic_branch_spaces=sum(2*len(b['pairs']) for b in completed),
                   cached_xor_bits=sum(b['cached']['work']['xor_bit_work'] for b in completed),
                   reference_xor_bits=sum(b['comparison']['reference']['work']['xor_bit_work'] for b in completed),
                   cached_term_operations=sum(b['cached']['work']['term_operations'] for b in completed),
                   reference_term_operations=sum(b['comparison']['reference']['work']['term_operations'] for b in completed),
                   resource_controls=len(resource), malformed_controls=len(malformed))
    return dict(schema='cached-case-matrix-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={Path(m.__file__).name: sha256(Path(m.__file__).read_bytes()).hexdigest()
                              for m in (baseline, shared, examples, presentations)},
                caps=CAPS, prefix_caps=PREFIX_CAPS, declarations=DECLARATIONS, maximum_batch_size=BATCH_SIZE,
                exhaustive_small=small, arithmetic=actual, resource_records=resource,
                malformed_controls=malformed, summary=summary,
                scope='Identical inherited-degree matrix spaces with charged template caching; no new refutation or factor-rate claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results')/'cached-case-matrix-checks.json')
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
