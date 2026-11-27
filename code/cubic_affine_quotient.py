#!/usr/bin/env python3
"""One capped M3 affine pass on two frozen, publicly acquired residual charts.

Only nonzero generators of exact degree two are supported.  Every output
has a checked certificate in the original g and x_i*g rows.  No refresh,
factor search, new presentation, or cap rescue is performed.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path

import adder_presentations as presentations
import boolean_linear_closure as baseline
import case_split_examples as examples
import iterated_case_pool as previous


CAPS = dict(max_variables=43, max_generators=64, max_source_terms=1000,
            max_generated_rows=2100, max_active_columns=6500,
            max_raw_product_terms=25000, max_certificate_terms=25000,
            max_xors=1000000, max_bit_work=1000000000,
            max_logical_working_bits=25000000)
PRIOR = 'results/batched-case-pool-checks.json'


class Limit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(input_term_visits=0, raw_product_term_visits=0,
                         certificate_term_visits=0, source_rows=0,
                         reduced_source_terms=0, column_index_visits=0,
                         coefficient_xors=0, coefficient_xor_bit_work=0,
                         witness_xors=0, witness_xor_bit_work=0,
                         auxiliary_bit_work=0, total_bit_work=0,
                         pivot_tests=0, base_reduction_tests=0,
                         maximum_basis_rows=0)

    def bits(self, count, field='auxiliary_bit_work'):
        if self.work['total_bit_work']+count > self.caps['max_bit_work']:
            raise Limit('bit_work')
        self.work[field] += count
        self.work['total_bit_work'] += count

    def xor(self, left, right, kind):
        if self.work['coefficient_xors']+self.work['witness_xors'] >= self.caps['max_xors']:
            raise Limit('xors')
        self.bits(max(1, left.bit_length(), right.bit_length()), kind+'_xor_bit_work')
        self.work[kind+'_xors'] += 1
        return left ^ right

    def term(self, certificate=False):
        key = 'certificate_term_visits' if certificate else 'raw_product_term_visits'
        cap = 'max_certificate_terms' if certificate else 'max_raw_product_terms'
        if self.work[key] >= self.caps[cap]:
            raise Limit(key)
        self.work[key] += 1


def parity_terms(terms):
    out = set()
    for term in terms:
        if term in out:
            out.remove(term)
        else:
            out.add(term)
    return tuple(sorted(out))


def cubic_affine(variables, equations, *, caps=None):
    limits = dict(CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError('unknown cap')
        limits.update(caps)
    if any(type(v) is not int or v < 0 for v in limits.values()):
        raise ValueError('caps must be nonnegative integers')
    if type(variables) is not int or variables < 0 or not isinstance(equations, (list, tuple)):
        raise ValueError('explicit Boolean system required')
    meter, plan, outputs = Meter(limits), None, []
    common = dict(variables=variables, degree=3, caps=limits,
                  generator_scope='nonzero exact-degree-two Boolean polynomials')

    def stop(status, reason):
        return dict(common, status=status, reason=reason, plan=plan,
                    work=meter.work, verified_affine_rows=outputs,
                    complete_affine_space=False)

    if variables > limits['max_variables']:
        return stop('resource_limit', 'variables')
    if len(equations) > limits['max_generators']:
        return stop('resource_limit', 'generator_count')
    if any(not isinstance(g, (tuple, list)) for g in equations):
        raise ValueError('each polynomial must be an explicit monomial list')
    input_terms = sum(len(g) for g in equations)
    if input_terms > limits['max_source_terms']:
        return stop('resource_limit', 'input_terms')
    generators = []
    try:
        for g in equations:
            for term in g:
                if type(term) is not int or term < 0 or term.bit_length() > variables or term.bit_count() > 2:
                    raise ValueError('invalid quadratic monomial')
                meter.work['input_term_visits'] += 1
                meter.bits(max(1, variables))
            normalized = parity_terms(g)
            if normalized and max(t.bit_count() for t in normalized) != 2:
                return stop('unsupported', 'nonquadratic_nonzero_generator')
            if normalized and normalized not in generators:
                generators.append(normalized)
        generators.sort()
        rows_count = len(generators)*(variables+1)
        source_terms = sum(map(len, generators))
        raw_visits = source_terms*(variables+1)
        full_columns = sum(comb(variables, j) for j in range(min(variables, 3)+1))
        # Before constructing sparse rows, cap their largest possible payload,
        # row descriptors, and active-column labels. No dense matrix exists yet.
        sparse_bound = ((raw_visits+2*input_terms)*max(1, variables)
                        +rows_count*(variables+max(1, rows_count.bit_length()))
                        +full_columns*(variables+max(1, full_columns.bit_length()))+64)
        plan = dict(generators=len(generators), source_terms=source_terms,
                    generated_rows=rows_count, raw_product_term_bound=raw_visits,
                    full_degree_three_columns=full_columns,
                    sparse_preflight_bit_bound=sparse_bound)
        if rows_count > limits['max_generated_rows']:
            return stop('resource_limit', 'generated_rows')
        if raw_visits > limits['max_raw_product_terms']:
            return stop('resource_limit', 'raw_product_terms')
        if sparse_bound > limits['max_logical_working_bits']:
            return stop('resource_limit', 'sparse_working_bits')
        sources, active = [], set()
        for gi, g in enumerate(generators):
            for j in range(variables+1):
                multiplier = 0 if j == 0 else 1 << (j-1)
                row = set()
                for term in g:
                    meter.term()
                    meter.bits(3*max(1, variables))  # OR, membership, parity update
                    product = term | multiplier
                    if product in row:
                        row.remove(product)
                    else:
                        row.add(product)
                polynomial = tuple(sorted(row))
                for term in polynomial:
                    meter.work['column_index_visits'] += 1
                    meter.bits(2*max(1, variables))
                    active.add(term)
                sources.append((gi, multiplier, polynomial))
                meter.work['source_rows'] += 1
                meter.work['reduced_source_terms'] += len(polynomial)
        columns = sorted(active, key=lambda x: (x.bit_count(), x))
        count = len(columns)
        # Basis rows carry both coefficients and source-row certificates.
        # Include source polynomials, row/column labels, pending rows, and
        # up to v+1 returned affine certificates in the logical bit bound.
        source_payload = ((meter.work['reduced_source_terms']+2*input_terms)*max(1, variables)
                          +rows_count*(variables+max(1, rows_count.bit_length())))
        index_payload = count*(variables+max(1, count.bit_length()))
        affine_output_bound = ((variables+2)
                               *(rows_count*(1+max(1, rows_count.bit_length()))
                                 +(variables+1)**2))
        matrix_bound = ((rows_count+8)*(count+rows_count)+source_payload+index_payload
                        +affine_output_bound+64)
        plan.update(active_columns=count,
                    active_columns_by_degree={str(d): sum(t.bit_count() == d for t in columns) for d in range(4)},
                    source_table_bit_bound=source_payload,
                    column_index_bit_bound=index_payload,
                    mandatory_affine_output_bit_bound=affine_output_bound,
                    logical_matrix_witness_bit_bound=matrix_bound,
                    certificate_width=rows_count)
        if count > limits['max_active_columns']:
            return stop('resource_limit', 'active_columns')
        if matrix_bound > limits['max_logical_working_bits']:
            return stop('resource_limit', 'matrix_witness_bits')
        # Charge explicit label/index construction separately from coefficient XORs.
        meter.bits(index_payload+rows_count*max(1, rows_count.bit_length()))
        index = {term: i for i, term in enumerate(columns)}
        base, quotient = {}, {}

        def encoded(source_index):
            row = 0
            for term in sources[source_index][2]:
                meter.work['column_index_visits'] += 1
                meter.bits(max(1, count.bit_length()))
                bit = index[term]
                meter.bits(bit+1)  # creating the sparse bit in its explicit width
                row = meter.xor(row, 1 << bit, 'coefficient')
            meter.bits(source_index+1)
            return row, 1 << source_index

        def add(row, witness, table):
            while row:
                meter.work['pivot_tests'] += 1
                pivot = row.bit_length()-1
                if pivot not in table:
                    table[pivot] = (row, witness)
                    meter.work['maximum_basis_rows'] = max(
                        meter.work['maximum_basis_rows'], len(base)+len(quotient))
                    return
                old, certificate = table[pivot]
                row = meter.xor(row, old, 'coefficient')
                witness = meter.xor(witness, certificate, 'witness')

        for i, (_, multiplier, _) in enumerate(sources):
            if multiplier == 0:
                add(*encoded(i), base)
        base_order = sorted(base, reverse=True)
        for i, (_, multiplier, _) in enumerate(sources):
            if multiplier == 0:
                continue
            row, witness = encoded(i)
            for pivot in base_order:
                meter.work['base_reduction_tests'] += 1
                meter.bits(max(1, row.bit_length()))
                if row >> pivot & 1:
                    old, certificate = base[pivot]
                    row = meter.xor(row, old, 'coefficient')
                    witness = meter.xor(witness, certificate, 'witness')
            add(row, witness, quotient)
        assert set(base).isdisjoint(quotient)
        low_rank, low_payload = 0, 0
        for pivot, (row, _) in list(base.items())+list(quotient.items()):
            if columns[pivot].bit_count() <= 2:
                meter.bits(max(1, row.bit_length()))
                low_rank += 1
                low_payload += row.bit_count()*max(1, variables)+rows_count
        plan['low_degree_output_bit_bound'] = low_payload
        save_low_basis = matrix_bound+low_payload <= limits['max_logical_working_bits']
        affine_candidates, quadratic_candidates = [], []
        for pivot, (row, witness) in sorted(list(base.items())+list(quotient.items())):
            if columns[pivot].bit_count() > 2:
                continue
            if columns[pivot].bit_count() > 1 and not save_low_basis:
                continue
            meter.bits(count*max(1, row.bit_length()))
            terms = [columns[i] for i in range(count) if row >> i & 1]
            if save_low_basis:
                quadratic_candidates.append(dict(polynomial=terms, witness=witness,
                                                  certificate_status='stored_not_independently_replayed'))
            if columns[pivot].bit_count() > 1:
                continue
            assert all(term.bit_count() <= 1 for term in terms)
            meter.bits(max(1, variables+1)*len(terms))
            affine = sum(1 << (0 if term == 0 else term.bit_length()) for term in terms)
            affine_candidates.append((affine, tuple(terms), witness))
        # Independent expansion uses original generator terms and recorded
        # multiplier labels, not the already reduced/encoded source rows.
        for affine, terms, witness in affine_candidates:
            expanded = set()
            source_indices = []
            bits = witness
            while bits:
                bit = bits & -bits
                si = bit.bit_length()-1
                source_indices.append(si)
                gi, multiplier, _ = sources[si]
                for term in generators[gi]:
                    meter.term(certificate=True)
                    meter.bits(3*max(1, variables))
                    product = term | multiplier
                    if product in expanded:
                        expanded.remove(product)
                    else:
                        expanded.add(product)
                meter.bits(max(1, bits.bit_length()))
                bits ^= bit
            assert tuple(sorted(expanded)) == terms
            outputs.append(dict(affine_row=affine, polynomial=list(terms),
                                source_indices=source_indices, witness=witness,
                                certificate_verified=True))
        if save_low_basis:
            saved_quadratics = quadratic_candidates
            low_status = 'stored_not_independently_replayed'
        else:
            saved_quadratics = []
            low_status = 'not_stored_output_storage_cap'
        return dict(common, status='complete', plan=plan, work=meter.work,
                    normalized_generators=[list(g) for g in generators],
                    base_rank=len(base), quotient_rank=len(quotient),
                    full_rank=len(base)+len(quotient),
                    base_affine_rank=sum(columns[p].bit_count() <= 1 for p in base),
                    verified_affine_rows=outputs, complete_affine_space=True,
                    affine_rank=len(outputs),
                    low_degree_rank=low_rank,
                    novel_quadratic_rank=low_rank-len(base),
                    low_degree_basis=saved_quadratics, low_degree_basis_status=low_status,
                    quotient_columns=count-len(base),
                    source_row_convention='g_index*(variables+1)+j; j=0 is g, j>0 is x_(j-1)*g')
    except Limit as exc:
        return stop('resource_limit', exc.reason)


def independent_full_affine(variables, equations):
    """Tiny full-column reference: no quotient, certificates, or production meter."""
    monomials = [sum(1 << i for i in subset)
                 for d in range(min(variables, 3)+1)
                 for subset in combinations(range(variables), d)]
    index, basis = {term: i for i, term in enumerate(monomials)}, {}
    for g in equations:
        for multiplier in [0]+[1 << i for i in range(variables)]:
            row = 0
            for term in g:
                row ^= 1 << index[term | multiplier]
            while row:
                pivot = row.bit_length()-1
                if pivot in basis:
                    row ^= basis[pivot]
                else:
                    basis[pivot] = row
                    break
    affine = []
    for pivot, row in basis.items():
        if pivot <= variables:
            affine.append(row)
    return affine, len(basis)


def actual_control(record, artifact_digest):
    saved, circuit = record['result'], record['circuit']
    assert saved['reason'] == 'no_common_affine_gain'
    chart, anchors = saved['final_chart'], saved['final_anchors']
    public_equations = [tuple(g) for g in circuit['equations']]
    installed = [tuple(g) for g in saved['installed_equations']]
    acquisition_budget = previous.Budget()
    residual = previous.substitute_original(public_equations, installed, chart,
                                             acquisition_budget, 'rebuild_final_residual')
    assert residual['status'] == 'complete'
    previous_residual = saved['rounds'][-1]['substitution']['residual']
    assert residual['residual'] == previous_residual
    answer = cubic_affine(len(anchors), residual['residual'])
    lifted = [previous.lift_row(row['affine_row'], anchors) for row in answer['verified_affine_rows']]
    # These are after-result diagnostics only; none selects a row or a cap.
    p = record['public_parameters']
    literal = presentations.literal_pairs(p['N'], p['alpha'], p['beta'], {})
    checks = dict(original_equations=0, installed_equations=0, chart_reconstructions=0,
                  new_affine_evaluations=0)
    for x, y in literal:
        assignment = presentations.simulate(circuit, x, y)
        for g in public_equations:
            assert not baseline.evaluate(g, assignment)
            checks['original_equations'] += 1
        for g in installed:
            assert not baseline.evaluate(g, assignment)
            checks['installed_equations'] += 1
        parameter = sum(((assignment >> v) & 1) << i for i, v in enumerate(anchors))
        assert previous.reconstruct(chart, parameter) == assignment
        checks['chart_reconstructions'] += 1
        for g in lifted:
            assert not baseline.evaluate(g, assignment)
            checks['new_affine_evaluations'] += 1
    return dict(public_parameters=p, prior_artifact_sha256=artifact_digest,
                prior_public_acquisition_work=record['outer_budget']['used'],
                prior_public_construction_work=record['construction_work'],
                prior_public_construction_caps=record['construction_caps'],
                prior_result_status=saved['status'], prior_full_dimension=len(anchors),
                prior_projection=saved['final_projection'],
                residual_rebuild=residual, residual_rebuild_budget=acquisition_budget.record(),
                result=answer, lifted_affine_equations=[list(g) for g in lifted],
                no_factors_supplied=True, no_refresh_performed=True,
                post_result_diagnostics=dict(literal_pairs=literal, checks=checks))


def checks():
    root = Path(__file__).parent
    prior_path = root/PRIOR
    prior = json.loads(prior_path.read_text())
    assert sha256((root/'batched_case_pool.py').read_bytes()).hexdigest() == prior['source_sha256']
    for name, digest in prior['dependencies'].items():
        assert sha256((root/name).read_bytes()).hexdigest() == digest
    assert [r['public_parameters']['tree_seed'] for r in prior['arithmetic_controls']] == [None, 0]
    actual = [actual_control(r, sha256(prior_path.read_bytes()).hexdigest()) for r in prior['arithmetic_controls']]
    tiny = []
    models = [(3, [(3, 4)], 'one_AND'),
              (3, [(3, 4), (6, 1), (5, 2)], 'three_correlated_products')]
    for k in (1, 2):
        names, equations, _, _, _ = examples.family(k)
        models.append((len(names), equations, f'correlations_{k}'))
    for variables, equations, label in models:
        result = cubic_affine(variables, equations)
        reference, rank = independent_full_affine(variables, equations)
        assert result['status'] == 'complete'
        assert rank == result['full_rank']
        rows = [r['affine_row'] for r in result['verified_affine_rows']]
        assert examples.same_span(rows, reference)
        points = examples.literal_points(variables, equations)
        for row in rows:
            assert all(((row & (1 | (point << 1))).bit_count() & 1) == 0 for point in points)
        tiny.append(dict(label=label, variables=variables, equations=[list(g) for g in equations],
                         result=result, independent_affine_rows=reference, independent_rank=rank,
                         literal_solutions=len(points), exact_space_equality=True))
    caps = []
    for name in ('max_variables', 'max_generators', 'max_source_terms', 'max_generated_rows',
                 'max_active_columns', 'max_raw_product_terms', 'max_certificate_terms',
                 'max_xors', 'max_bit_work', 'max_logical_working_bits'):
        result = cubic_affine(3, [(3, 4), (6, 1), (5, 2)], caps={name: 0})
        assert result['status'] == 'resource_limit' and not result['complete_affine_space']
        caps.append(dict(overrides={name: 0}, result=result))
    unsupported = [cubic_affine(2, [g]) for g in [(0,), (1,), (0, 1)]]
    assert all(r['status'] == 'unsupported' for r in unsupported)
    return dict(schema='cubic-affine-quotient-v1', source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependencies={name: sha256((root/name).read_bytes()).hexdigest() for name in
                              ('adder_presentations.py', 'boolean_linear_closure.py', 'case_split_examples.py',
                               'iterated_case_pool.py', 'batched_case_pool.py')},
                prior_artifact=dict(path=PRIOR, sha256=sha256(prior_path.read_bytes()).hexdigest()),
                caps=CAPS, actual_controls=actual, tiny_controls=tiny,
                resource_records=caps, unsupported_records=unsupported,
                summary=dict(actual=[dict(tree_seed=r['public_parameters']['tree_seed'],
                                          variables=r['prior_full_dimension'], status=r['result']['status'],
                                          affine_rank=r['result'].get('affine_rank'),
                                          full_rank=r['result'].get('full_rank'),
                                          work=r['result']['work']) for r in actual],
                             exact_small_space_checks=len(tiny), resource_checks=len(caps),
                             unsupported_checks=len(unsupported), no_refresh=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(result['summary'], indent=2))


if __name__ == '__main__':
    main()
