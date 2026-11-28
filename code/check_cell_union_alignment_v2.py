#!/usr/bin/env python3
"""Independent declared controls for the complete cell-union alignment menu.

Importing this module does not call the producer or acquire a declaration.
Small oracles enumerate actual units/unions; large replay uses independent
Euclidean interval arithmetic, exact source equations and proof DAGs.
"""

import argparse
from bisect import bisect_right
from collections import Counter
import gc
import gzip
import hashlib
import json
from itertools import chain
import math
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'cell-union-alignment-v2-declaration.json'
SOURCES = ('cell_union_alignment.py', 'check_cell_union_alignment.py', 'check_cell_union_alignment_v2.py',
           'carry_interval_counts.py', 'inverse_involution_parity.py')
SPECIFICATIONS = ('cell-union-alignment-implementation-plan.md',
                  'cell-union-alignment-checker-plan.md', 'cell-union-new-information.md',
                  'cell-union-alignment-checker-repair.md')
FROZEN = {
    'cell_union_alignment.py': '575c5ffb9e234921533caba7065cfaa50815d71153fa8aa4fe03a065500cd830',
    'check_cell_union_alignment.py': '82ec86c5880d8e7d6f3f0c40f2378c40c7baf9a2ea8da22d3ca03f5ed595d9ee',
    'carry_interval_counts.py': '99b0806afe44835ec6273ffe3b2d1419105adebdd1b84f62a43840e940238835',
    'inverse_involution_parity.py': '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
}
INHERITED = {
    'declaration': dict(path='code/results/cell-union-alignment-declaration.json',
        sha256='8aafe5e0cb63a0f66116a14704d7df779ff444cbc896e1843609952332306ab4', bytes=244310),
    'failure': dict(path='code/results/cell-union-alignment-small-driver-failure.json',
        sha256='f8a87c663d9570beeb1dfd5cbfe638331f96c0c2ccc4bc9478ac8161b08a13a0', bytes=10254),
    'case0': dict(path='code/results/cell-union-alignment-small-artifacts/case-0000.json.gz',
        sha256='863026bc57e11aff03ee56945d80b3db9c4b1c5e751733cc462f611069e38921', bytes=1722),
    'decoded': dict(sha256='afb7d2dfc37224af33be6629d50e93c1909c077739c213735800cf4aa3b71d1c', bytes=5600),
}
AUDIT_CAPS = dict(max_bits=8192, max_cells=64, max_proof_nodes=2000000,
    max_source_rows=1000000, max_audit_bits=4000000000,
    max_audit_bit_work=10**18, max_literal_bits=8, max_union_cells=6,
    max_oracle_iterations=100000000, max_artifact_bytes=536870912,
    max_failure_bytes=4194304, max_json_integer_bits=32768,
    max_json_objects=20000000, max_json_depth=128, max_json_string_chars=16384,
    max_packaging_bit_work=10**16, max_metadata_bytes=16777216,
    max_phase_artifact_bytes=4294967296, max_phase_audit_bit_work=10**20,
    max_small_wall_seconds=1800)
NO_ANSWER = ('rank', 'variables', 'full_cell_rank', 'output_results',
            'determined_mask', 'values_on_determined_outputs', 'unresolved_mask')
COUNTERS = {'bit_work', 'payload_bits', 'peak_payload_bits', 'certificate_bits',
    'raw_candidates', 'catalogue_events', 'scales', 'edge_tests', 'primitive_steps',
    'rows', 'completed_rows', 'proof_nodes', 'basis_rank', 'elimination_xors',
    'output_reductions', 'completed_graphs', 'domain_points_enumerated', 'cell_unions_enumerated'}


class AuditLimit(Exception):
    pass


class Audit(Counter):
    def __init__(self, caps):
        super().__init__()
        self.caps = caps

    def tick(self, key, count=1, bits=1):
        assert count >= 0 and bits >= 0
        self[key] += count
        self['selected_bit_work'] += count * max(1, bits)
        if self['selected_bit_work'] > self.caps['max_audit_bit_work']:
            raise AuditLimit('max_audit_bit_work')
        if self['oracle_iterations'] > self.caps['max_oracle_iterations']:
            raise AuditLimit('max_oracle_iterations')

    def reserve(self, bits):
        assert bits >= 0
        if self['retained_bits']+bits > self.caps['max_audit_bits']:
            self['rejected_reservation_bits'] = bits
            raise AuditLimit('max_audit_bits')
        self['retained_bits'] += bits
        self['peak_retained_bits'] = max(self['peak_retained_bits'], self['retained_bits'])


def binding(path, ledger=None):
    path = Path(path)
    digest, count = hashlib.sha256(), 0
    with path.open('rb') as stream:
        while block := stream.read(65536):
            if ledger is not None:
                ledger['hash_bytes'] += len(block)
            digest.update(block)
            count += len(block)
    return dict(path=str(path.relative_to(ROOT)), sha256=digest.hexdigest(), bytes=count)


def verify_binding(expected):
    assert binding(ROOT / expected['path']) == expected


def parity(x):
    return x.bit_count() & 1


def independent_floor_sum(n, modulus, slope, offset, audit):
    """Level-count reciprocity using a*(n-1)+b, independent of helper code."""
    total, sign = 0, 1
    while n:
        width = max(1, n.bit_length(), modulus.bit_length(), slope.bit_length(), offset.bit_length())
        audit.tick('independent_floor_rounds', bits=24*width*width)
        qa, slope = divmod(slope, modulus)
        qb, offset = divmod(offset, modulus)
        base = qa*n*(n-1)//2 + qb*n
        highest = (slope*(n-1)+offset)//modulus
        if highest == 0:
            return total + sign*base
        total += sign*(base + highest*n)
        n, modulus, slope, offset = highest, slope, modulus, modulus-offset+slope-1
        sign = -sign
    return total


def interval_hits(P, c, lo, hi, lower, upper, audit):
    offset, n = c*lo+(c-1)//2, hi-lo
    audit.tick('independent_interval_counts', bits=8*max(1, P.bit_length())**2)
    answer = (independent_floor_sum(n, P, c, offset+P-lower, audit) -
              independent_floor_sum(n, P, c, offset+P-upper, audit))
    assert 0 <= answer <= n
    return answer


def independent_roots(target, bits, audit):
    """Ascending complete lift tower; used only for four-scale comparison."""
    roots = [1]
    for precision in range(2, bits+1):
        modulus, half = 1 << precision, 1 << (precision-1)
        next_roots = []
        for root in roots:
            for candidate in (root, root+half):
                audit.tick('independent_root_trials', bits=4*precision*precision)
                if (candidate*candidate-target) % modulus == 0:
                    next_roots.append(candidate)
        roots = next_roots
        if not roots:
            break
    return sorted(roots)


def verify_roots(roots, target, bits, audit):
    """Distinct valid roots plus the exact odd-target root-count theorem."""
    M = 1 << bits
    expected = 1 if bits == 1 else (2 if target % 4 == 1 else 0) if bits == 2 else (4 if target % 8 == 1 else 0)
    assert roots == sorted(set(roots)) and len(roots) == expected
    for root in roots:
        audit.tick('verified_root_squares', bits=4*bits*bits)
        assert 0 <= root < M and root % 2 == 1 and root*root % M == target


def catalogue(cuts, bits, audit):
    P, events, raw = 1 << (bits-1), [], []
    if P == 1:
        return [], [1], 1
    audit.reserve(8*len(cuts)**2*(bits+128))
    for bi, b in enumerate(cuts[:-1]):
        for pi, p in enumerate(cuts[:-1]):
            audit.tick('catalogue_equations_verified', bits=16*bits*bits)
            inverse = pow(2*p+1, -1, P)
            residue = (b-p-1) % P
            two = [] if residue % 2 else [residue//2, residue//2+P//2]
            zero, one = ((b-p)*inverse) % P, ((b-p-1)*inverse) % P
            events.append(dict(b=bi, p=pi, slope_two=two,
                               odd_intercept_zero=zero, odd_intercept_one=one))
            raw.extend(two+[zero, one])
    return events, sorted({2*u+1 for u in raw}), len(raw)


def components(edges, E, audit):
    """Independent graph search; producer uses union-find."""
    audit.reserve((4*E*E+8*E+1)*(E.bit_length()+64))
    adjacency = [list(row) for row in edges] + [[] for _ in range(E)]
    for i, neighbors in enumerate(edges):
        assert neighbors == sorted(set(neighbors)) and neighbors
        for j in neighbors:
            assert 0 <= j < E
            adjacency[E+j].append(i)
    for i in range(E):
        adjacency[i] = [E+j for j in adjacency[i]]
    labels, count = [-1]*(2*E), 0
    for first in range(2*E):
        if labels[first] >= 0:
            continue
        stack, labels[first] = [first], count
        while stack:
            vertex = stack.pop()
            assert adjacency[vertex]
            for other in adjacency[vertex]:
                audit.tick('component_graph_visits')
                if labels[other] < 0:
                    labels[other] = count
                    stack.append(other)
        count += 1
    return labels[:E], labels[E:], count


def graph_data(N, bits, cuts, c, audit, *, literal=False, supplied_roots=None):
    E, P, M = len(cuts)-1, 1 << (bits-1), 1 << bits
    audit.reserve((E*E+8*E+8)*(bits+64))
    edges = []
    for i in range(E):
        neighbors = []
        for j in range(E):
            if literal:
                hits = 0
                for a in range(cuts[i], cuts[i+1]):
                    audit.tick('oracle_iterations')
                    hits += cuts[j] <= (c*a+(c-1)//2) % P < cuts[j+1]
            else:
                hits = interval_hits(P, c, cuts[i], cuts[i+1], cuts[j], cuts[j+1], audit)
            if hits:
                neighbors.append(j)
        edges.append(neighbors)
    source, target, count = components(edges, E, audit)
    audit.tick('independent_inverse_targets', bits=8*bits**3+8*max(bits, N.bit_length())**2)
    value = N * pow(c, -1, M) % M
    if literal:
        roots = []
        for a in range(1, M, 2):
            audit.tick('oracle_iterations', bits=4*bits*bits)
            if a*a % M == value:
                roots.append(a)
        if supplied_roots is not None:
            assert supplied_roots == roots
    elif supplied_roots is None:
        roots = independent_roots(value, bits, audit)
    else:
        roots = supplied_roots
        verify_roots(roots, value, bits, audit)
    parities = [0]*count
    for a in roots:
        parities[source[bisect_right(cuts, a//2)-1]] ^= 1
    return dict(edges=edges, source_labels=source, target_labels=target,
                component_count=count, root_target=value, roots=roots, root_parities=parities)


def component_rows(data, E, audit):
    count = data['component_count']
    audit.tick('component_row_cell_scans', count*(count+1)//2*E*E, bits=E*E+64)
    for a in range(count):
        for b in range(a, count):
            coeff = 0
            for i in range(E):
                for j in range(E):
                    if ((data['source_labels'][i] == a and data['target_labels'][j] == b) or
                        (a != b and data['source_labels'][i] == b and data['target_labels'][j] == a)):
                        coeff ^= 1 << (i*E+j)
            assert coeff
            yield dict(coeff=coeff, rhs=data['root_parities'][a] if a == b else 0,
                       kind='component_diagonal' if a == b else 'component_polar', components=[a, b])


class RowSpace:
    """Lowest-pivot augmented elimination, separate from producer reduction."""
    def __init__(self, width, audit):
        self.width, self.audit, self.basis = width, audit, {}

    def reduce(self, row):
        self.audit.tick('oracle_pivot_scans', len(self.basis), bits=self.width+64)
        for pivot in sorted(self.basis):
            if (row >> pivot) & 1:
                self.audit.tick('oracle_row_xors', bits=self.width)
                row ^= self.basis[pivot]
        return row

    def add(self, row):
        row = self.reduce(row)
        if row:
            pivot = (row & -row).bit_length()-1
            self.basis[pivot] = row
            self.audit.reserve(self.width+128)

    def contains(self, row):
        return self.reduce(row) == 0

    def value(self, coeff):
        answers = [rhs for rhs in (0, 1) if self.contains(coeff | (rhs << (self.width-1)))]
        assert len(answers) <= 1
        return answers[0] if answers else None


def same_span(left, right):
    assert len(left.basis) == len(right.basis)
    assert all(right.contains(row) for row in left.basis.values())
    assert all(left.contains(row) for row in right.basis.values())


def literal_union_space(N, bits, cuts, audit):
    E, P, M = len(cuts)-1, 1 << (bits-1), 1 << bits
    space = RowSpace(E*E+1, audit)
    audit.reserve(4*P*(bits+128)+4*(E*E+1)*(E*E+128))
    cells = [set(range(cuts[i], cuts[i+1])) for i in range(E)]
    for c in range(1, M, 2):
        if E > audit.caps['max_union_cells']:
            data = graph_data(N, bits, cuts, c, audit, literal=True)
            for row in component_rows(data, E, audit):
                space.add(row['coeff'] | (row['rhs'] << (E*E)))
            continue
        audit.tick('literal_image_points', P, bits=8*bits*bits)
        images = [{(c*a+(c-1)//2) % P for a in cell} for cell in cells]
        for selector in range(1 << E):
            audit.tick('oracle_iterations', bits=16*(E*E+P+1)*(bits+64))
            chosen = [i for i in range(E) if (selector >> i) & 1]
            A = set().union(*(cells[i] for i in chosen)) if chosen else set()
            B = set().union(*(images[i] for i in chosen)) if chosen else set()
            target_cells = [j for j in range(E) if cells[j] <= B]
            covered = set().union(*(cells[j] for j in target_cells)) if target_cells else set()
            if covered != B:
                continue
            coeff = sum(1 << (i*E+j) for i in chosen for j in target_cells)
            rhs = sum((c*(2*a+1)**2-N) % M == 0 for a in A) & 1
            audit.tick('literal_aligned_unions', bits=max(1, len(A))*bits*bits)
            space.add(coeff | (rhs << (E*E)))
    return space


def replay(case, result, audit, *, small):
    N, bits, cuts, outputs = (case[key] for key in ('N', 'bits', 'cuts', 'output_rows'))
    E, V, M = len(cuts)-1, (len(cuts)-1)**2, 1 << bits
    assert bits <= audit.caps['max_bits'] and E <= audit.caps['max_cells']
    assert result['schema'] == 'cell-union-alignment-v1'
    assert result['N'] == N and result['bits'] == bits and result['caps'] == case['caps']
    assert result['status'] in ('complete', 'resource_limit')
    cert, work = result['certificate'], result['work']
    assert work['domain_points_enumerated'] == work['cell_unions_enumerated'] == 0
    assert work['bit_work'] == sum(value for key, value in work.items() if key not in COUNTERS)
    assert 0 <= work['certificate_bits'] <= work['payload_bits'] <= work['peak_payload_bits']
    assert work['peak_payload_bits'] <= result['caps']['max_payload_bits']
    assert work['certificate_bits'] <= result['caps']['max_certificate_bits']
    assert work['rows'] == len(cert['rows']) and work['proof_nodes'] == len(cert['proof_nodes'])
    assert work['catalogue_events'] == len(cert['catalogue']) and work['scales'] == len(cert['scales'])
    assert work['completed_graphs'] == len(cert['graphs'])
    for counter, cap in (('rows', 'max_rows'), ('proof_nodes', 'max_proof_nodes'),
            ('raw_candidates', 'max_raw_candidates'), ('scales', 'max_scales'),
            ('edge_tests', 'max_edge_tests')):
        assert work[counter] <= result['caps'][cap]
    for counter, cap in (('bit_work', 'max_bit_work'), ('primitive_steps', 'max_primitive_steps')):
        assert work[counter] <= result['caps'][cap] or result['reason'] == cap
    assert len(cert['rows']) <= audit.caps['max_source_rows']
    assert len(cert['proof_nodes']) <= audit.caps['max_proof_nodes']
    audit.reserve((len(cert['proof_nodes'])+len(cert['rows'])+V+1)*(V+256))
    if cert['partition_cuts'] is None:
        assert cert['output_rows'] is None and not result['basis']
        assert all(not cert[key] for key in ('catalogue', 'scales', 'graphs', 'rows', 'proof_nodes'))
        assert result['status'] == 'resource_limit' and not any(key in result for key in NO_ANSWER)
        assert result['reason'] in result['caps']
        return dict(status='resource_prefix', stage=result['stage'])
    assert cert['partition_cuts'] == cuts and cert['output_rows'] == outputs
    events, scales, raw = catalogue(cuts, bits, audit)
    assert cert['catalogue'] == events[:len(cert['catalogue'])]
    assert cert['scales'] == scales[:len(cert['scales'])]
    if bits > 1:
        assert work['raw_candidates'] == sum(len(row['slope_two'])+2 for row in cert['catalogue'])
    else:
        assert work['raw_candidates'] in (0, 1)
    if cert['scales'] or cert['rows']:
        assert cert['catalogue'] == events and work['raw_candidates'] == raw
    expected = [dict(coeff=(1 << V)-1, rhs=(M//2)&1, kind='whole_domain')]
    for number, graph in enumerate(cert['graphs']):
        assert graph['scale_id'] == number and number < len(scales)
        data = graph_data(N, bits, cuts, scales[number], audit,
                          literal=small, supplied_roots=graph['roots'])
        for key, value in data.items():
            assert graph[key] == value
        assert graph['row_start'] == len(expected)
        expected.extend(dict(row, scale_id=number) for row in component_rows(data, E, audit))
        if graph['row_end'] is None:
            assert number == len(cert['graphs'])-1
        else:
            assert graph['row_end'] == len(expected)
        audit.tick('graphs_verified')
    assert len(cert['rows']) <= len(expected)
    for actual, source in zip(cert['rows'], expected):
        assert {key: actual[key] for key in source} == source
    assert len(cert['graphs'])*E*E <= work['edge_tests'] <= (len(cert['graphs'])+1)*E*E
    proof_values = []
    for index, node in enumerate(cert['proof_nodes']):
        if node['kind'] == 'source':
            assert type(node['row']) is int and 0 <= node['row'] < len(cert['rows'])
            row = cert['rows'][node['row']]
            value = row['coeff'] | (row['rhs'] << V)
        else:
            assert node['kind'] == 'xor' and 0 <= node['left'] < index and 0 <= node['right'] < index
            value = proof_values[node['left']] ^ proof_values[node['right']]
        proof_values.append(value)
        audit.tick('proof_nodes_verified', bits=V+1)
    basis, completed = [None]*V, 0
    source_space = RowSpace(V+1, audit)
    for row_id, row in enumerate(cert['rows']):
        source_space.add(row['coeff'] | (row['rhs'] << V))
        reduction = row['reduction']
        if reduction is None:
            assert row_id == len(cert['rows'])-1 and result['status'] == 'resource_limit'
            continue
        completed += 1
        assert 0 <= row['source_proof'] < len(proof_values)
        assert cert['proof_nodes'][row['source_proof']] == dict(kind='source', row=row_id)
        coeff, rhs = row['coeff'], row['rhs']
        while coeff and basis[coeff.bit_length()-1] is not None:
            prior = basis[coeff.bit_length()-1]
            audit.tick('producer_prefix_xors_verified', bits=V+1)
            coeff ^= prior['coeff']; rhs ^= prior['rhs']
        pivot = coeff.bit_length()-1 if coeff else None
        assert reduction == dict(pivot=pivot, coeff=coeff, rhs=rhs, proof=reduction['proof'])
        assert 0 <= reduction['proof'] < len(proof_values)
        assert proof_values[reduction['proof']] == coeff | (rhs << V)
        if pivot is None:
            assert rhs == 0
        else:
            basis[pivot] = dict(pivot=pivot, coeff=coeff, rhs=rhs, proof=reduction['proof'])
    assert work['completed_rows'] == completed and result['basis'] == basis
    assert work['basis_rank'] == sum(row is not None for row in basis)
    if result['status'] != 'complete':
        assert not any(key in result for key in NO_ANSWER)
        assert result['reason'] in result['caps'] and result['stage'] != 'complete'
        audit.tick('resource_prefixes_verified')
        return dict(status='resource_prefix', stage=result['stage'], completed_rows=completed)
    assert result['stage'] == 'complete' and result['active_event'] is None
    assert cert['scales'] == scales and len(cert['graphs']) == len(scales)
    assert len(cert['rows']) == len(expected) == completed and all(g['row_end'] is not None for g in cert['graphs'])
    assert work['edge_tests'] == len(scales)*E*E
    assert result['rank'] == len(source_space.basis) == work['basis_rank']
    assert result['variables'] == V and result['full_cell_rank'] == (result['rank'] == V)
    four = RowSpace(V+1, audit)
    four.add(((1 << V)-1) | (((M//2)&1) << V))
    for c in sorted({1, M-1, (1+M//2) % M, (M//2-1) % M}):
        if c % 2 == 0:
            continue
        data = graph_data(N, bits, cuts, c, audit, literal=small)
        for row in component_rows(data, E, audit):
            four.add(row['coeff'] | (row['rhs'] << V))
    assert all(source_space.contains(row) for row in four.basis.values())
    if case['expect_four_scale_span_equality']:
        same_span(source_space, four)
    if small:
        assert bits <= audit.caps['max_literal_bits']
        oracle = literal_union_space(N, bits, cuts, audit)
        same_span(source_space, oracle)
        assignment = 0
        for a in range(1, M, 2):
            b = N*pow(a, -1, M) % M
            i, j = bisect_right(cuts, a//2)-1, bisect_right(cuts, b//2)-1
            assignment ^= 1 << (i*E+j)
            audit.tick('literal_inverse_points', bits=bits*bits)
        assert all(parity(row['coeff'] & assignment) == row['rhs'] for row in cert['rows'])
    determined = values = old_determined = old_values = 0
    assert len(result['output_results']) == len(outputs)
    for output_id, (original, output) in enumerate(zip(outputs, result['output_results'])):
        audit.tick('output_certificates_verified', bits=(len(cert['rows'])+V+1)*V)
        assert output['output_id'] == output_id and output['original_row'] == original
        value, old = source_space.value(original), four.value(original)
        if old is not None:
            old_determined |= 1 << output_id; old_values |= old << output_id
        assert output['determined'] == (value is not None)
        assert output['dual_proof'] is None or 0 <= output['dual_proof'] < len(proof_values)
        proof = 0 if output['dual_proof'] is None else proof_values[output['dual_proof']]
        assert proof == (original ^ output['remainder']) | (output['constant'] << V)
        assert all(not ((output['remainder'] >> p) & 1) for p, entry in enumerate(basis) if entry is not None)
        if value is not None:
            assert output['remainder'] == 0 and output['constant'] == value and output['homogeneous_witness'] is None
            determined |= 1 << output_id; values |= value << output_id
        else:
            witness = output['homogeneous_witness']
            assert 0 <= witness < (1 << V) and parity(original & witness) == 1
            assert all(parity(row['coeff'] & witness) == 0 for row in cert['rows'])
        if small:
            assert parity(original & assignment) == output['constant'] ^ parity(output['remainder'] & assignment)
    assert result['determined_mask'] == determined and result['values_on_determined_outputs'] == values
    assert result['unresolved_mask'] == ((1 << len(outputs))-1) ^ determined
    if case.get('matched_output') is not None:
        output_id = case['matched_output']
        assert (determined >> output_id) & 1
        if case['expect_matched_new']:
            assert not ((old_determined >> output_id) & 1)
        combined = 0
        for prefix_id in case['prefix_outputs']:
            combined ^= outputs[prefix_id]
        assert combined == outputs[output_id]
        if case.get('matched_expected') is not None:
            assert (values >> output_id) & 1 == case['matched_expected']
    audit.tick('complete_spans_verified')
    return dict(status='complete', rank=result['rank'], four_scale_rank=len(four.basis),
        rank_gain=result['rank']-len(four.basis), determined_mask=determined, values=values,
        four_scale_determined_mask=old_determined, four_scale_values=old_values,
        newly_determined_mask=determined & ~old_determined,
        matched_output=case['matched_output'], prefix_outputs=case['prefix_outputs'],
        analytic_span_equality_checked=case['expect_four_scale_span_equality'],
        analytic_new_matched_checked=case['expect_matched_new'],
        oracle='all_units_all_unions' if small and E <= audit.caps['max_union_cells'] else
               'all_units_literal_components' if small else 'catalogue_theorem_and_independent_arithmetic_replay')


def ceildiv(a, b):
    return -((-a)//b)


def partition(bits, kind):
    P = 1 << (bits-1)
    if kind.startswith('uniform'):
        E = int(kind[7:])
        assert P % E == 0
        return [i*(P//E) for i in range(E+1)], None, None
    assert kind == 'scale3'
    L = P//4+1
    A = [[max(0, ceildiv(q*P-1, 3)), min(P, ceildiv(q*P+L-1, 3))] for q in range(3)]
    A = [pair for pair in A if pair[0] < pair[1]]
    return sorted({0, P, L, *(x for pair in A for x in pair)}), A, [[0, L]]


def rectangle_row(cuts, A, B):
    E = len(cuts)-1
    left = [i for i in range(E) if any(lo <= cuts[i] and cuts[i+1] <= hi for lo, hi in A)]
    right = [j for j in range(E) if any(lo <= cuts[j] and cuts[j+1] <= hi for lo, hi in B)]
    return sum(1 << (i*E+j) for i in left for j in right)


def case_record(label, N, bits, cuts, caps, *, A=None, B=None, empty_outputs=False, expected=None, kind=None):
    E, V = len(cuts)-1, (len(cuts)-1)**2
    full = (1 << V)-1
    rows = [] if empty_outputs else [0, full, sum(1 << (i*E+i) for i in range(E)),
        1 << (E-1), 1 << ((E-1)*E), (1 << (E-1)) ^ (1 << ((E-1)*E)), full]
    matched, prefix_ids, prefix_endpoints = None, [], []
    if A is not None:
        matched = len(rows)
        rows.append(rectangle_row(cuts, A, B))
        assert len(A) == 3 and A[0][0] == 0
        prefix_endpoints = [A[0][1], A[1][0], A[1][1], A[2][0], A[2][1]]
        combined = 0
        for endpoint in prefix_endpoints:
            prefix_ids.append(len(rows))
            row = rectangle_row(cuts, [[0, endpoint]], B)
            rows.append(row)
            combined ^= row
        assert combined == rows[matched]
    uniform = kind is not None and kind.startswith('uniform')
    s = E.bit_length()-1
    return dict(label=label, N=N, bits=bits, cuts=cuts, output_rows=rows, caps=dict(caps),
                kind=kind, matched_output=matched, matched_expected=expected,
                prefix_outputs=prefix_ids, prefix_endpoints=prefix_endpoints,
                expect_matched_new=A is not None and bits >= 5,
                expect_four_scale_span_equality=uniform and bits >= max(2*s, s+2))


def declaration_design():
    from cell_union_alignment import DEFAULT_CAPS
    for name, expected in FROZEN.items():
        assert binding(ROOT/'code'/name)['sha256'] == expected
    for name in ('declaration', 'failure', 'case0'):
        verify_binding(INHERITED[name])
    old = json.loads((ROOT/INHERITED['declaration']['path']).read_text())
    cases = []
    for bits in range(1, 9):
        P, M = 1 << (bits-1), 1 << bits
        kinds = ['uniform'+str(E) for E in (1, 2, 4, 8) if E <= P]
        if bits >= 4:
            kinds.append('scale3')
        targets = list(range(1, M, 2)) if bits <= 4 else sorted({1, 3, 5, 7, P+3, M-3})
        for kind in kinds:
            cuts, A, B = partition(bits, kind)
            for N in targets:
                cases.append(case_record(f'small-k{bits}-{kind}-N{N}', N, bits, cuts,
                                         DEFAULT_CAPS, A=A, B=B, kind=kind))
    cases.append(case_record('negative-numerator', -3, 5, [0, 1, 5, 8, 16], DEFAULT_CAPS))
    cases.append(case_record('no-output-rows', 3, 4, [0, 1, 3, 8], DEFAULT_CAPS, empty_outputs=True))
    base = case_record('cap-base', 3, 5, [0, 1, 3, 7, 10, 16], DEFAULT_CAPS)
    cap_values = [(key, 0) for key in DEFAULT_CAPS] + [
        ('max_rows', 1), ('max_proof_nodes', 1), ('max_scales', 1),
        ('max_edge_tests', 26), ('max_bit_work', 100000), ('max_payload_bits', 20000),
        ('max_certificate_bits', 20000)]
    cap_cases = []
    for key, value in cap_values:
        item = dict(base, label=f'cap-{key}-{value}', caps=dict(DEFAULT_CAPS, **{key: value}))
        cap_cases.append(item)
    large = []
    for bits in (2048, 4096):
        M, H = 1 << bits, 1 << (bits-1)
        for kind in ('uniform4', 'uniform8', 'scale3'):
            cuts, A, B = partition(bits, kind)
            for polarity, N in (('positive', H+3), ('negative', M-3)):
                large.append(case_record(f'large-k{bits}-{kind}-{polarity}', N, bits, cuts,
                    DEFAULT_CAPS, A=A, B=B, kind=kind,
                    expected=int(polarity == 'positive') if A is not None else None))
    assert cases == old['small_cases'] and cap_cases == old['cap_cases'] and large == old['large_cases']
    assert AUDIT_CAPS == old['audit_caps']
    return dict(schema='cell-union-alignment-declaration-v2',
        sources={name: binding(ROOT/'code'/name) for name in SOURCES}, frozen_dependencies=FROZEN,
        specifications={name: binding(ROOT/'notes'/name) for name in SPECIFICATIONS},
        inherited=INHERITED,
        artifact_locations=dict(small='code/results/cell-union-alignment-v2-small-artifacts',
            large='code/results/cell-union-alignment-v2-large-artifacts',
            summaries='code/results/cell-union-alignment-v2-{small,large}.json'),
        audit_caps=AUDIT_CAPS, small_cases=cases, cap_cases=cap_cases, large_cases=large,
        policy=dict(retries=0, cap_rescue=False, small_before_large=True,
            source_calls='Reuse and independently replay the one bound V1 case0 result; exactly199 remaining small calls and12 later large calls. No repeated producer case.',
            large_oracle='No unit, point, or cell-union enumeration; exact arithmetic and proof replay.',
            resource='Producer caps retain prefixes and continue; checker/artifact failure stops the remaining cases.',
            comparison='Universal and four-scale menus on exactly the same supplied partition; rank and queried-output gains separate.',
            accounting='Producer, independent replay, JSON packaging, metadata checkpoints and hashing have separate ledgers. '
                       'Audit reservations accumulate conservatively within one case; physical Python memory is not measured.',
            scope='Modular arithmetic representation controls, not factorization experiments.'))


def json_preflight(value, caps, ledger):
    # Iterator frames use only depth-sized scratch, not a copy of every list.
    stack = [iter((value,))]
    while stack:
        try:
            obj = next(stack[-1])
        except StopIteration:
            stack.pop()
            continue
        ledger['json_objects'] += 1
        if ledger['json_objects'] > caps['max_json_objects']:
            raise AuditLimit('max_json_objects')
        ledger['json_traversal_bit_work'] += 256
        if type(obj) is int:
            width = max(1, obj.bit_length())
            if width > caps['max_json_integer_bits']:
                raise AuditLimit('max_json_integer_bits')
            ledger['json_integer_conversion_bit_work'] += 2*width*width
        elif type(obj) is float:
            if not math.isfinite(obj):
                raise ValueError('only finite timing floats are serializable')
            # IEEE-754 binary64 conversion has a fixed bounded size. Charge
            # both serialization passes; no arithmetic certificate uses floats.
            ledger['json_float_conversion_bit_work'] += 2*64*64
        elif isinstance(obj, dict):
            # iterencode sorts these small dictionaries; reserve its key table.
            ledger['max_json_container_scratch_bits'] = max(
                ledger['max_json_container_scratch_bits'], 256*(len(obj)+len(stack)+1))
            stack.append(chain(obj.keys(), obj.values()))
        elif isinstance(obj, (list, tuple)):
            stack.append(iter(obj))
        elif isinstance(obj, str):
            if len(obj) > caps['max_json_string_chars']:
                raise AuditLimit('max_json_string_chars')
            # ensure_ascii=True uses at most two six-character surrogate
            # escapes per Unicode code point, plus the quotation marks.
            ledger['json_string_byte_bound'] += 12*len(obj)+2
            ledger['json_traversal_bit_work'] += 64*len(obj)
        elif obj is not None and type(obj) is not bool:
            raise TypeError(type(obj))
        ledger['max_json_depth'] = max(ledger['max_json_depth'], len(stack))
        if len(stack) > caps['max_json_depth']:
            raise AuditLimit('max_json_depth')
        if ledger['json_integer_conversion_bit_work']+ledger['json_float_conversion_bit_work']+ledger['json_traversal_bit_work'] > caps['max_packaging_bit_work']:
            raise AuditLimit('max_packaging_bit_work')


def measure_json(value, caps, ledger, byte_cap):
    json_preflight(value, caps, ledger)
    encoder = json.JSONEncoder(sort_keys=True, separators=(',', ':'), allow_nan=False)
    total = 0
    for chunk in encoder.iterencode(value):
        # The prewalk bounds each string/integer token before its allocation.
        size = len(chunk.encode('utf-8'))
        total += size
        ledger['json_measured_bytes'] += size
        ledger['json_serialization_bit_work'] += 8*size
        if total > byte_cap:
            raise AuditLimit('json_byte_cap')
    # Reserve the full second pass before opening an output file.
    ledger['json_serialization_bit_work'] += 8*total
    if sum(ledger[key] for key in ('json_integer_conversion_bit_work',
            'json_float_conversion_bit_work', 'json_traversal_bit_work', 'json_serialization_bit_work')) > caps['max_packaging_bit_work']:
        raise AuditLimit('max_packaging_bit_work')
    return encoder, total


def write_artifact(path, value, caps, ledger, *, remaining_bytes=None):
    path = Path(path)
    if path.exists():
        raise FileExistsError(path)
    byte_cap = caps['max_artifact_bytes']
    if remaining_bytes is not None:
        byte_cap = min(byte_cap, remaining_bytes)
    encoder, total = measure_json(value, caps, ledger, byte_cap)
    raw_hash = hashlib.sha256()
    with path.open('xb') as raw:
        with gzip.GzipFile(fileobj=raw, mode='wb', mtime=0) as stream:
            for chunk in encoder.iterencode(value):
                block = chunk.encode('utf-8')
                raw_hash.update(block)
                ledger['hash_bytes'] += len(block)
                ledger['artifact_emission_attempt_bytes'] += len(block)
                stream.write(block)
                ledger['artifact_emitted_bytes'] += len(block)
    ledger['artifact_raw_bytes'] += total
    ledger['artifact_serialization_pass_bytes'] += 2*total
    bound = binding(path, ledger)
    ledger['bounded_stream_scratch_bits'] = max(ledger['bounded_stream_scratch_bits'], 8*1048576)
    return dict(bound, decoded_bytes=total, decoded_sha256=raw_hash.hexdigest())


def write_json_new(path, value, *, byte_cap=None, replace=False):
    path, ledger = Path(path), Counter()
    encoder, total = measure_json(value, AUDIT_CAPS, ledger,
                                  AUDIT_CAPS['max_metadata_bytes'] if byte_cap is None else byte_cap)
    pending = path.with_suffix(path.suffix+'.pending') if replace else path
    with pending.open('x') as stream:
        for chunk in encoder.iterencode(value):
            stream.write(chunk)
        stream.write('\n')
    if replace:
        pending.replace(path)
    return dict(ledger, encoded_bytes=total+1)


def inherited_case0(case, audit):
    """Read the hash-bound completed call; never invoke the producer here."""
    for name in ('declaration', 'failure', 'case0'):
        verify_binding(INHERITED[name])
    path = ROOT/INHERITED['case0']['path']
    compressed_size, decoded_size = INHERITED['case0']['bytes'], INHERITED['decoded']['bytes']
    audit.reserve(8*(compressed_size+4*decoded_size)+8192)
    audit.tick('inherited_io_and_decode_bit_work', bits=64*(compressed_size+decoded_size))
    # The expected decoded length is part of the old immutable binding; read
    # at most one extra byte rather than trusting gzip's expansion length.
    with gzip.open(path, 'rb') as stream:
        raw = stream.read(decoded_size+1)
    assert len(raw) == decoded_size and hashlib.sha256(raw).hexdigest() == INHERITED['decoded']['sha256']
    data = json.loads(raw)
    assert data['case'] == case and data['result']['status'] == 'complete'
    return data


def run_phase(declaration, declaration_path, destination, phase):
    from cell_union_alignment import readout_cell_union_alignments
    destination = Path(destination)
    summary_path = destination/f'cell-union-alignment-v2-{phase}.json'
    artifact_dir = destination/f'cell-union-alignment-v2-{phase}-artifacts'
    progress_path = destination/f'cell-union-alignment-v2-{phase}-progress.json'
    if summary_path.exists() or artifact_dir.exists() or progress_path.exists():
        raise FileExistsError('fresh phase paths required before any producer call')
    artifact_dir.mkdir(parents=True)
    planned = declaration['small_cases']+declaration['cap_cases'] if phase == 'small' else declaration['large_cases']
    summary = dict(schema='cell-union-alignment-checks-v2', phase=phase,
        sources=declaration['sources'], specifications=declaration['specifications'],
        declaration_binding=binding(declaration_path),
        calls=0, results=[], all_passed=False, policy=declaration['policy'],
        inherited=declaration['inherited'], inherited_producer_calls=int(phase == 'small'),
        reused_results=0, inherited_audit_work={},
        cumulative_audit_bit_work=0, cumulative_artifact_raw_bytes=0,
        cumulative_producer_work={}, cumulative_packaging={}, max_call_peak_payload_bits=0,
        preparation=dict(bound_input_bytes=sum(item['bytes'] for item in declaration['sources'].values())+
                         sum(item['bytes'] for item in declaration['specifications'].values()),
                         declared_calls=len(planned), fixture_integer_bits=sum(
                             max(1, case['N'].bit_length())+sum(max(1, x.bit_length()) for x in case['cuts'])+
                             sum(max(1, x.bit_length()) for x in case['output_rows']) for case in planned),
                         bounded_stream_scratch_bits=8*1048576,
                         source_hash_policy='Each command hashes and binds all sources/specifications before calls.'))
    started = time.perf_counter()
    for number, case in enumerate(planned):
        audit, packaging = Audit(declaration['audit_caps']), Counter()
        result, old_data = None, None
        reused = phase == 'small' and number == 0
        call_entered = False
        stage, case_started = 'before_call', time.perf_counter()
        try:
            if phase == 'small' and time.perf_counter()-started > declaration['audit_caps']['max_small_wall_seconds']:
                raise AuditLimit('max_small_wall_seconds_between_calls')
            if reused:
                stage = 'inherited_result'
                old_data = inherited_case0(case, audit)
                result = old_data['result']
                producer_seconds = None
                summary['reused_results'] += 1
                summary['inherited_audit_work'] = old_data['audit']
            else:
                summary['calls'] += 1
                call_entered = True
                stage = 'producer'
                result = readout_cell_union_alignments(case['N'], case['bits'], case['cuts'],
                                                      case['output_rows'], caps=case['caps'])
                producer_seconds = time.perf_counter()-case_started
            stage = 'independent_replay'
            verified = replay(case, result, audit, small=phase == 'small')
            if reused:
                assert verified == old_data['verified']
            summary['cumulative_audit_bit_work'] += audit['selected_bit_work']
            if summary['cumulative_audit_bit_work'] > declaration['audit_caps']['max_phase_audit_bit_work']:
                raise AuditLimit('max_phase_audit_bit_work')
            if phase == 'small' and not case['label'].startswith('cap-'):
                assert result['status'] == 'complete'
            stage = 'artifact'
            artifact = write_artifact(artifact_dir/f'case-{number:04d}.json.gz',
                dict(case=case, result=result, verified=verified, audit=dict(audit),
                     producer_reused=reused, prior_artifact=INHERITED['case0'] if reused else None),
                declaration['audit_caps'], packaging,
                remaining_bytes=declaration['audit_caps']['max_phase_artifact_bytes']-
                                summary['cumulative_artifact_raw_bytes'])
            summary['cumulative_artifact_raw_bytes'] += artifact['decoded_bytes']
            row = dict(label=case['label'], status=result['status'], reason=result['reason'],
                stage=result['stage'], verified=verified, work=result['work'], audit=dict(audit),
                packaging=dict(packaging), artifact=artifact, producer_seconds=producer_seconds,
                producer_reused=reused,
                seconds=time.perf_counter()-case_started)
            summary['results'].append(row)
            for target, source in (('cumulative_producer_work', result['work']),
                                   ('cumulative_packaging', packaging)):
                for key, value in source.items():
                    if target == 'cumulative_producer_work' and key in ('payload_bits', 'peak_payload_bits'):
                        continue
                    summary[target][key] = summary[target].get(key, 0)+value
            summary['max_call_peak_payload_bits'] = max(summary['max_call_peak_payload_bits'], result['work']['peak_payload_bits'])
            stage = 'progress_checkpoint'
            metadata = write_json_new(progress_path, summary, replace=True)
            summary['metadata_packaging'] = dict(Counter(summary.get('metadata_packaging', {}))+Counter(metadata))
            print(json.dumps(dict(label=case['label'], status=row['status'], verified=verified)), flush=True)
            result = old_data = None
            gc.collect()
        except Exception as error:
            failure = dict(schema='cell-union-alignment-checker-failure-v1', case=case,
                driver_stage=stage, error=repr(error), attempted_fresh_calls=summary['calls'],
                inherited_producer_calls=summary['inherited_producer_calls'],
                producer_reused=reused, current_call_entered=call_entered,
                producer_work=result['work'] if result is not None else None,
                producer_status=result['status'] if result is not None else None,
                audit=dict(audit), packaging=dict(packaging),
                completed_count=len(summary['results']),
                progress_binding=binding(progress_path) if progress_path.exists() else None,
                unattempted=[item['label'] for item in planned[number+int(call_entered or reused):]],
                elapsed_seconds=time.perf_counter()-case_started,
                scope='Failed case has no verified output; no retry or changed caps.')
            if result is not None and stage not in ('artifact', 'progress_checkpoint'):
                try:
                    failure['diagnostic_artifact'] = write_artifact(artifact_dir/f'failure-{number:04d}.json.gz',
                        dict(case=case, result=result, error=repr(error)), declaration['audit_caps'], packaging,
                        remaining_bytes=declaration['audit_caps']['max_phase_artifact_bytes']-
                                        summary['cumulative_artifact_raw_bytes'])
                except (AuditLimit, OSError) as archive_error:
                    failure['diagnostic_artifact_error'] = str(archive_error)
            failure['existing_case_artifacts'] = []
            for partial in (artifact_dir/f'case-{number:04d}.json.gz',
                            artifact_dir/f'failure-{number:04d}.json.gz'):
                if partial.exists():
                    try:
                        failure['existing_case_artifacts'].append(binding(partial, packaging))
                    except OSError as io_error:
                        failure['existing_case_artifacts'].append(
                            dict(path=str(partial.relative_to(ROOT)), hash_error=str(io_error)[:1024]))
            failure['packaging'] = dict(packaging)
            failure['error'] = failure['error'][:4096]
            write_json_new(artifact_dir/f'failure-{number:04d}.json', failure,
                           byte_cap=declaration['audit_caps']['max_failure_bytes'])
            raise
    summary.update(all_passed=True, seconds=time.perf_counter()-started,
        total_distinct_producer_calls=summary['calls']+summary['inherited_producer_calls'],
        fresh_producer_calls=summary['calls'],
        complete_calls=sum(row['status'] == 'complete' for row in summary['results']),
        resource_exits=sum(row['status'] == 'resource_limit' for row in summary['results']))
    write_json_new(summary_path, summary)
    return summary


def cli():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=('declare', 'small', 'large'))
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--declaration', type=Path, default=DECL)
    parser.add_argument('--destination', type=Path, default=RESULTS)
    args = parser.parse_args()
    args.declaration = args.declaration.resolve(); args.destination = args.destination.resolve()
    args.declaration.relative_to(ROOT); args.destination.relative_to(ROOT)
    if args.phase == 'declare':
        write_json_new(args.declaration, declaration_design())
        print(json.dumps(binding(args.declaration)), flush=True)
        return
    if not args.execute:
        raise SystemExit('Reviewed frozen declaration and --execute required')
    if args.declaration.stat().st_size > AUDIT_CAPS['max_metadata_bytes']:
        raise AuditLimit('max_metadata_bytes_declaration')
    declaration = json.loads(args.declaration.read_text())
    for expected in declaration['sources'].values():
        verify_binding(expected)
    for expected in declaration['specifications'].values():
        verify_binding(expected)
    assert declaration == declaration_design()
    if args.destination != RESULTS:
        raise ValueError('artifact destination is fixed by the reviewed declaration')
    if args.phase == 'large':
        small_path = args.destination/'cell-union-alignment-v2-small.json'
        if small_path.stat().st_size > AUDIT_CAPS['max_metadata_bytes']:
            raise AuditLimit('max_metadata_bytes_small_result')
        small = json.loads(small_path.read_text())
        assert small['all_passed'] and small['declaration_binding'] == binding(args.declaration)
    run_phase(declaration, args.declaration, args.destination, args.phase)


def main():
    # A bounded policy covers the declared maximum integer width. Importing
    # this checker changes neither Python settings nor producer state.
    previous = sys.get_int_max_str_digits() if hasattr(sys, 'get_int_max_str_digits') else None
    try:
        if previous is not None:
            sys.set_int_max_str_digits(10000)
        cli()
    finally:
        if previous is not None:
            sys.set_int_max_str_digits(previous)


if __name__ == '__main__':
    main()
