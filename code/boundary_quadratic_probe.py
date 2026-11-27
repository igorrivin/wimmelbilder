#!/usr/bin/env python3
"""Project certified partial quadratics onto factor bits and saturate there.

This is a separately charged bounded continuation of saved public states.
It does not reclassify any prior cap. Literal enumeration is a diagnostic
only; the candidate readout uses a small affine cover or flat operators.
"""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import check_quadratic_saturation as linear
import check_early_quadratic_family as prior_audit
import flat_quotient_completion as flat

HERE = Path(__file__).resolve().parent
CAPS = dict(source_variables=128, observed_bits=9, residual_variables=7,
            input_bytes=64*1024*1024, candidates=16)


def dependencies(columns):
    """Kernel of a supplied column map, with exact image/dependency checks."""
    pivots, kernel = {}, []
    for j, image in enumerate(columns):
        vector, relation = image, 1 << j
        while vector:
            pivot = vector.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = vector, relation
                break
            old, witness = pivots[pivot]
            vector ^= old
            relation ^= witness
        if not vector:
            assert flat.apply(columns, relation) == 0
            kernel.append(relation)
    assert len(kernel)+len(pivots) == len(columns)
    assert len(linear.row_basis(kernel)) == len(kernel)
    return kernel, len(pivots)


def flat_points(completion):
    """Polynomial joint eigenspace splitting; no assignment enumeration."""
    assert completion['status'] == 'completed'
    v, d = completion['variables'], completion['quotient_dimension']
    w = linear.row_basis(c['row'] for c in completion['invariant_certificates'])
    free = [j for j in range(d) if j not in w]

    def project(vector):
        vector = linear.remainder(vector, w)
        return sum(((vector >> j) & 1) << k for k, j in enumerate(free))

    operators = [[project(op[j]) for j in free] for op in completion['operators']]
    size = len(free)
    assert size == completion['final_quotient_dimension']
    for op in operators:
        assert all(flat.apply(op, x) == x for x in op)
    for a, b in combinations(operators, 2):
        assert all(flat.apply(a, b[j]) == flat.apply(b, a[j]) for j in range(size))
    components = [(0, [1 << j for j in range(size)])] if size else []
    for i, op in enumerate(operators):
        children = []
        for point, basis in components:
            dimensions = 0
            for value in (0, 1):
                images = [flat.apply(op, x) ^ (x if value else 0) for x in basis]
                kernel, _ = dependencies(images)
                vectors = [flat.apply(basis, k) for k in kernel]
                assert len(linear.row_basis(vectors)) == len(vectors)
                dimensions += len(vectors)
                if vectors:
                    children.append((point | (value << i), vectors))
            assert dimensions == len(basis)
        components = children
        assert sum(len(basis) for _, basis in components) == size
    assert all(len(basis) == 1 for _, basis in components)
    points = sorted(point for point, _ in components)
    assert len(points) == size and len(set(points)) == size
    assert all(all(sum((term & x) == term for term in poly) % 2 == 0
                   for poly in completion['polynomials']) for x in points)
    return points


def affine_parameters(v, polynomials):
    rows = [linear.affine_row(poly) for poly in polynomials if all(t.bit_count() <= 1 for t in poly)]
    return prior_audit.conditional_chart([1 << (i+1) for i in range(v)], list(range(v)), rows)


def probe(N, alpha, beta, source_variables, source_rows, observed):
    if source_variables > CAPS['source_variables'] or alpha > CAPS['observed_bits']:
        return dict(status='resource_limit', reason='source_dimensions')
    assert len(observed) == alpha
    cols = linear.columns(source_variables, 2)
    index = {term: i for i, term in enumerate(cols)}
    basis = linear.row_basis(source_rows)
    assert len(basis) == len(source_rows)
    forms = [linear.affine_polynomial(f) for f in observed]
    boundary_cols = linear.columns(alpha, 2)
    images, translated = [], []
    for term in boundary_cols:
        poly = (0,)
        for i in range(alpha):
            if term >> i & 1:
                poly = linear.polynomial_product(poly, forms[i])
        row = linear.encoded(poly, index)
        translated.append(row)
        images.append(linear.remainder(row, basis))
    kernel, image_rank = dependencies(images)
    assert all(linear.remainder(flat.apply(translated, k), basis) == 0 for k in kernel)
    boundary = [linear.decoded(k, boundary_cols) for k in kernel]
    chart, anchors = affine_parameters(alpha, boundary)
    assert chart is not None, 'certified factor-containing source cannot exclude every boundary'
    v = len(anchors)
    if v > CAPS['residual_variables']:
        return dict(status='resource_limit', reason='residual_dimension', residual_variables=v)
    seed = [linear.substitute(poly, chart) for poly in boundary]
    closure = linear.naive_saturation(v, seed)
    final = closure['polynomials']
    next_chart, active = affine_parameters(v, final)
    completion = flat.flat_completion(v, final)
    flat_candidate_points = flat_points(completion) if completion['status'] == 'completed' else None
    if next_chart is None:
        parameters, method = [], 'contradiction'
    elif (1 << len(active)) <= CAPS['candidates']:
        parameters = [prior_audit.reconstruct(next_chart, k) for k in range(1 << len(active))]
        method = 'affine_cover'
    elif flat_candidate_points is not None and len(flat_candidate_points) <= CAPS['candidates']:
        parameters, method = flat_candidate_points, 'flat_operators'
    else:
        parameters, method = None, 'candidate_cap'
    factors, candidates = [], []
    if parameters is not None:
        candidates = sorted(prior_audit.reconstruct(chart, x) for x in parameters)
        assert len(set(candidates)) == len(candidates)
        for p in candidates:
            if 1 < p < N and p.bit_length() == alpha and N % p == 0:
                q = N//p
                if q.bit_length() == beta:
                    factors.append([p, q])
    # Diagnostic only: performed after the public readout, never a source
    # of a divisor candidate or a condition for altering the algorithm.
    points = [x for x in range(1 << v) if all(
        sum((term & x) == term for term in poly) % 2 == 0 for poly in seed)]
    after = [x for x in range(1 << v) if all(
        sum((term & x) == term for term in poly) % 2 == 0 for poly in final)]
    assert points == after
    if flat_candidate_points is not None:
        assert flat_candidate_points == points
    return dict(status='factor_found' if factors else 'inconclusive', method=method,
                public_parameters=dict(N=N, alpha=alpha, beta=beta),
                source_variables=source_variables, source_low_rank=len(source_rows),
                boundary_columns=len(boundary_cols), boundary_kernel_rank=len(kernel),
                boundary_image_rank=image_rank,
                affine_image_dimension=len(linear.row_basis(images[:alpha+1])),
                boundary_relations=[list(p) for p in boundary], boundary_chart=chart,
                residual_variables=v, residual_seed=[list(p) for p in seed],
                closure=closure, final_affine_rank=None if active is None else len(active),
                flatness_status=completion['status'],
                final_flatness_defect=completion.get('flatness_defect'),
                flat_candidate_points=flat_candidate_points, candidates=candidates,
                factor_pairs=factors, diagnostic_boolean_points=points,
                scope='A separately budgeted continuation; earlier acquisition and capped work remain paid.')


def small_controls():
    records = []
    for v in range(7):
        # All pair products vanish: affine rank is V but there are only V+1 points.
        polynomials = [(term,) for term in linear.columns(v, 2) if term.bit_count() == 2]
        completed = flat.flat_completion(v, polynomials)
        actual = flat_points(completed)
        expected = [0]+[1 << i for i in range(v)]
        assert actual == expected
        records.append(dict(variables=v, affine_rank=v, points=actual))
    for polys in ([(0,)], [(1,), (2,), (3, 4), (5,), (6,)]):
        completed = flat.flat_completion(3, polys) if len(polys)>1 else flat.flat_completion(0, polys)
        actual = flat_points(completed)
        assert actual == ([0] if len(polys)>1 else [])
    return dict(all_passed=True, full_affine_rank_flat_models=records,
                empty_and_alias_cases=2, all_space_splits_are_linear_algebra=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    source = HERE/'results/early-quadratic-family-checks.json'
    audit_path = HERE/'results/early-quadratic-family-audit.json'
    assert source.stat().st_size <= CAPS['input_bytes']
    digest = sha256(source.read_bytes()).hexdigest()
    audit = json.loads(audit_path.read_text())
    assert audit['all_passed'] and audit['producer_result_sha256'] == digest
    data = json.loads(source.read_text())
    trials = []
    for old_index, trial in enumerate(data['trials']):
        if 'worklist' not in trial:
            continue
        p, w = trial['public_parameters'], trial['worklist']
        observed = [trial['source_chart'][i] for i in trial['circuit']['x_variables']]
        result = probe(p['N'],p['alpha'],p['beta'],w['variables'],
                       [row['row'] for row in w['low_degree_rows']], observed)
        result.update(source_trial_index=old_index, tree_seed=p['tree_seed'],
                      prior_status=trial['status'], prior_reason=trial['reason'],
                      prior_work=dict(construction=trial['construction_work'], prefix=trial['prefix']['work'],
                                      worklist=w['work'], readout=trial['readout_work']))
        trials.append(result)
    result = dict(schema='boundary-quadratic-probe-v1',
                  source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  inherited_result_sha256=digest, inherited_audit_sha256=sha256(audit_path.read_bytes()).hexdigest(),
                  dependencies={Path(m.__file__).name:sha256(Path(m.__file__).read_bytes()).hexdigest()
                                for m in (linear, prior_audit, flat)},
                  caps=CAPS, small_controls=small_controls(), trials=trials,
                  cost_scope='Dimensions, generated rows and inherited ledgers are recorded. New complete bit-operation and physical-memory measurements are not claimed.',
                  summary=[dict(N=t['public_parameters']['N'], tree=t['tree_seed'],
                                previous=t['prior_status'], status=t['status'], method=t['method'],
                                rank_before=t['residual_variables'], rank_after=t['final_affine_rank'],
                                flatness_defect=t['final_flatness_defect'],
                                diagnostic_boundary_points=len(t['diagnostic_boolean_points'])) for t in trials])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result['summary'],indent=2))


if __name__ == '__main__':
    main()
