"""Declared retained-prefix central-rank checker; no calls on import.

The independent all-unit physical oracle and immutable reference fragments
are adapted from the reviewed first-prefix checker. The explicit CLI requires
separate reviewed preparation/declaration before arithmetic. Source availability
is not authorization to execute any phase.
"""
from collections import Counter
import math
from fractions import Fraction
import argparse
import gzip
import json
from pathlib import Path
import time

import check_root_lift_packets as packaging
import check_sparse_copy_intersection as sparse_reference
import check_prefix_alignment_readout_v2 as framing
import retained_prefix_alignment_readout as subject

CAPS = dict(max_reference_operations=10**9, max_audit_bit_work=10**20,
    max_payload_bits=4000000000, max_literal_bits=10,
    max_literal_cells=32, max_target_labels=8)
READY = True  # Explicit CLI only; arithmetic requires the bound declaration.
INPUTS = (589, 667, 703, 713, 851, 899)
FACTORS = ((19, 31), (23, 29), (19, 37), (23, 31), (23, 37), (29, 31))
GEOMETRY_CAPS = dict(max_retained_cuts=16, max_source_cells=8, max_cells=32,
    max_variables=1024, max_raw_candidates=4096, max_scales=512, max_sparse_calls=512)
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
PREFIX = 'retained-prefix-central-rank-'
PREP = RESULTS / (PREFIX + 'preparation.json')
DECL = RESULTS / (PREFIX + 'declaration.json')
PROTOCOL = dict(control_calls=16, main_calls_at_most=60, first_rank_calls_at_most=29,
    second_rank_calls_at_most=25, second_rank_input=899, max_depth=2,
    threshold='max(4,n//2)', retries=0, producer_cache=False,
    policy_arena_bits=64000000, summary_arena_bits=64000000,
    per_entry_allowance=1048576, max_decode_bytes=8388608,
    phase_seconds=7200, max_total_archive_bytes=2147483648,
    max_total_packaging_bit_work=10**18, max_total_json_objects=500000000,
    max_total_producer_bit_work=10**20,
    archive_schema='prefix-alignment-shard-v2', wide_calls=0)
SOURCES = ('check_retained_prefix_alignment.py', 'retained_prefix_alignment_readout.py',
    'prefix_alignment_readout.py', 'check_prefix_alignment_readout_v2.py',
    'sparse_copy_intersection.py', 'check_sparse_copy_intersection.py',
    'inverse_involution_parity.py', 'check_root_lift_packets.py', 'root_lift_packets.py')
SPECS = ('retained-prefix-alignment-readout-plan.md', 'retained-prefix-central-rank-controls-plan.md')
FROZEN = {
    'retained_prefix_alignment_readout.py': 'e53d68c3de94f3f197fca91db1a68bf35ac4e037dade25cb4524816687620f34',
    'prefix_alignment_readout.py': '32f9b29240bfc58a9fa1ba8224bd0c8b897711c7b87ebfbb895ff07eeda06994',
    'check_prefix_alignment_readout_v2.py': '084611ecca8f40ca6fdc820369d812eadb18486203fd5218b4b98169aa097601',
    'sparse_copy_intersection.py': '47b1a891bc59e43743334a14efd7b3dd4db27ad4d37e2d7863347752f144e5ec',
    'check_sparse_copy_intersection.py': 'cdd2363a30b5de1e1bbc8c6fade00ca45f46170210537de8b6b3ed79837b340b',
    'inverse_involution_parity.py': '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
    'check_root_lift_packets.py': '3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py': '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869'}

class Audit(Counter):
    def __init__(self):
        super().__init__()
        self.active = None

    def charge(self, key, amount=1, unit=1):
        assert amount >= 0 and unit >= 0
        self[key] += amount
        self['operations'] += amount
        self['bit_work'] += amount * unit
        if self['operations'] > CAPS['max_reference_operations']:
            raise packaging.Limit('audit_operations')
        if self['bit_work'] > CAPS['max_audit_bit_work']:
            raise packaging.Limit('audit_bit_work')

    def reserve(self, bits):
        if self['live_bits'] + bits > CAPS['max_payload_bits']:
            raise packaging.Limit('audit_payload_bits')
        self.charge('reference_storage', unit=bits + 128)
        self['live_bits'] += bits
        self['peak_bits'] = max(self['peak_bits'], self['live_bits'])

    def release(self, bits):
        assert 0 <= bits <= self['live_bits']
        self['live_bits'] -= bits

class Rows:
    """Independent lowest-pivot valued row span; no producer reduction used."""
    def __init__(self, audit, width):
        self.audit, self.width, self.pivots = audit, width, {}
        self.reserved = 1024 * (width + 1)
        audit.reserve(self.reserved)

    def reduce(self, row, rhs=0):
        assert type(row) is int and 0 <= row and row.bit_length() <= self.width
        assert rhs in (0, 1)
        while row:
            self.audit.charge('row_lookup', unit=16 * (self.width + 128))
            pivot = (row & -row).bit_length() - 1
            entry = self.pivots.get(pivot)
            if entry is None:
                break
            self.audit.charge('row_xor', unit=16 * (self.width + 128))
            row ^= entry[0]
            rhs ^= entry[1]
        return row, rhs

    def add(self, row, rhs):
        row, rhs = self.reduce(row, rhs)
        if row == 0:
            assert rhs == 0, 'independent valued menu inconsistent'
            return False
        cost = 8 * (self.width + 256)
        self.audit.reserve(cost)
        self.reserved += cost
        self.pivots[(row & -row).bit_length() - 1] = (row, rhs)
        return True

    def close(self):
        self.pivots.clear()
        self.audit.release(self.reserved)
        self.reserved = 0

def parity(value, audit, width):
    audit.charge('parity', unit=8 * (width + 128))
    return value.bit_count() & 1

def xor_selected(rows, mask, audit, width):
    answer = 0
    for i, row in enumerate(rows):
        audit.charge('combination_scan', unit=8 * (width + len(rows) + 128))
        if (mask >> i) & 1:
            answer ^= row
    return answer

def geometry(N, retained_cuts, target_cut, audit, literal=True):
    """Independent global-boundary refinement, not the producer annulus loop."""
    assert type(N) is int and N >= 15 and N % 2 == 1
    h = N.bit_length()
    if literal:
        assert h <= CAPS['max_literal_bits']
    assert type(retained_cuts) in (list, tuple) and len(retained_cuts) <= 16
    audit.reserve(128 * (h + len(retained_cuts) + 2) * (h + len(retained_cuts) + 512))
    audit.charge('geometry_setup', unit=128 * (h + 1)**2)
    K, P, S = 1 << h, 1 << (h - 1), math.isqrt(N)
    assert S*S <= N < (S+1)*(S+1)
    assert type(target_cut) is int and 2 <= target_cut <= S+1
    assert all(type(c) is int and 2 <= c <= S+1 for c in retained_cuts)
    audit.charge('source_cut_sort', unit=128*(h+len(retained_cuts)+2)**2*(h+1))
    cuts = sorted(set([2, S+1, target_cut] + list(retained_cuts) +
                      [1 << e for e in range(1, S.bit_length())]))
    source = [[a,b-1] for a,b in zip(cuts,cuts[1:]) if 2 <= a < b <= S+1]
    windows=[]
    for lo,hi in source:
        audit.charge('cofactor_geometry', unit=128*(h+1)**2)
        windows.append([(N-1)//hi+1,N//lo])
    blo,bhi=(N-1)//S+1,N//2
    endpoints=[blo,bhi+1]
    for lo,hi in windows:endpoints.extend((lo,hi+1))
    audit.charge('endpoint_sort', unit=128*(len(endpoints)+1)**2*(h+1))
    endpoints=sorted(set(endpoints))
    target=[[a,b-1] for a,b in zip(endpoints,endpoints[1:]) if blo <= a < b <= bhi+1]
    cuts=[0,P]+[e//2 for e in endpoints]
    for lo,hi in source:cuts.extend((lo//2,(hi+1)//2))
    audit.charge('full_partition_sort', unit=128*(len(cuts)+1)**2*(h+1))
    cuts=sorted(set(cuts));E=len(cuts)-1
    assert cuts[0]==0 and cuts[-1]==P
    if literal:
        assert E <= CAPS['max_literal_cells'] and len(source) <= CAPS['max_target_labels']
    atoms=list(zip(cuts,cuts[1:]));points=[i for i,(a,b) in enumerate(atoms) if b-a==1]
    return dict(N=N,h=h,K=K,P=P,S=S,cut=target_cut,source=source,windows=windows,
        target=target,target_cuts=endpoints,cuts=cuts,atoms=atoms,E=E,width=E*E,
        point_cells=points,normalized_cuts=sorted(set(list(retained_cuts)+[target_cut])))


def cell_union(g, interval, audit):
    lo, hi = interval
    selected = []
    for i, (start, stop) in enumerate(g['atoms']):
        audit.charge('interval_cells', unit=64 * (g['h'] + 1))
        first, last = 2 * start + 1, 2 * stop - 1
        if lo <= first <= last <= hi:
            selected.append(i)
        else:
            assert last < lo or first > hi, 'partition omitted an interval cut'
    return selected

def rectangle(g, left, right, audit):
    answer = 0
    for i in left:
        for j in right:
            audit.charge('rectangle_entries', unit=16 * (g['width'] + 128))
            answer ^= 1 << (i * g['E'] + j)
    return answer

def no_product_lift(g, A, B, audit):
    """Range exclusion, not the stronger absence of literal inverse points."""
    audit.charge('range_exclusion', unit=128 * (g['h'] + 1)**2)
    amin = A[0] + int(A[0] % 2 == 0)
    amax = A[1] - int(A[1] % 2 == 0)
    bmin = B[0] + int(B[0] % 2 == 0)
    bmax = B[1] - int(B[1] % 2 == 0)
    if amin > amax or bmin > bmax:
        return True
    low, high = amin * bmin, amax * bmax
    first_lift = low + (g['N'] - low) % g['K']
    return first_lift > high

def literal_kernel(g, audit):
    """Scan physical pairs; do not invoke inverses or root helpers."""
    assert g['h'] <= CAPS['max_literal_bits']
    E, P, K = g['E'], g['P'], g['K']
    audit.reserve(4096 * (P + E * E + 1))
    labels, values = [], [0] * (E * E)
    for u in range(P):
        audit.charge('literal_atom_membership', E, 64 * (g['h'] + 1))
        hits = [i for i, (lo, stop) in enumerate(g['atoms']) if lo <= u < stop]
        assert len(hits) == 1
        labels.append(hits[0])
    for u in range(P):
        for v in range(P):
            audit.charge('literal_kernel_pairs', unit=128 * (g['h'] + 1)**2)
            if (2 * u + 1) * (2 * v + 1) % K == g['N']:
                values[labels[u] * E + labels[v]] ^= 1
    truth = 0
    for index, bit in enumerate(values):
        audit.charge('literal_tensor_encoding', unit=16 * (g['width'] + 128))
        truth |= bit << index
    return truth, labels

def evaluate(g, row, truth, audit):
    return parity(row & truth, audit, g['width'])

def literal_components(g, scale, labels, audit):
    """All physical point images, then ordinary BFS on the full bipartite graph."""
    E, K = g['E'], g['K']
    assert g['h'] <= CAPS['max_literal_bits'] and 0 < scale < K and scale % 2
    audit.charge('literal_graph_setup', unit=2048 * (E + 1)**2)
    adjacent = [set() for _ in range(2 * E)]
    for u, left in enumerate(labels):
        audit.charge('literal_scale_images', unit=128 * (g['h'] + 1)**2)
        image = ((scale * (2 * u + 1)) % K - 1) // 2
        right = E + labels[image]
        adjacent[left].add(right)
        adjacent[right].add(left)
    seen, groups = set(), []
    for initial in range(2 * E):
        if initial in seen:
            continue
        queue, position = [initial], 0
        seen.add(initial)
        while position < len(queue):
            vertex = queue[position]
            position += 1
            for other in sorted(adjacent[vertex]):
                audit.charge('literal_graph_edges', unit=256 * (E + 1))
                if other not in seen:
                    seen.add(other)
                    queue.append(other)
        groups.append(sorted(queue))
    components = [dict(left=[v for v in group if v < E],
                       right=[v - E for v in group if v >= E]) for group in groups]
    assert all(c['left'] and c['right'] for c in components)
    left_labels, right_labels = [None] * E, [None] * E
    for c, component in enumerate(components):
        for i in component['left']:
            left_labels[i] = c
        for j in component['right']:
            right_labels[j] = c
    roots = [0] * len(components)
    for u, cell in enumerate(labels):
        audit.charge('literal_scaled_roots', unit=128 * (g['h'] + 1)**2)
        if scale * (2 * u + 1)**2 % K == g['N']:
            roots[left_labels[cell]] ^= 1
    return dict(scale=scale, components=components, left=left_labels,
                right=right_labels, root_values=roots)

def baseline_rows(g, truth, audit):
    E = g['E']
    audit.reserve(4096 * (E + 1)**2 + 16 * (g['width'] + 256) * (4 * E * E + 8 * E + 32))
    rows, zero_pairs = [], set()
    for i, (lo, stop) in enumerate(g['atoms']):
        diagonal = 1 << (i * E + i)
        rows.append((diagonal, evaluate(g, diagonal, truth, audit), 'diagonal'))
        for j in range(i + 1, E):
            audit.charge('symmetric_rows', unit=16 * (g['width'] + 128))
            rows.append(((1 << (i * E + j)) | (1 << (j * E + i)), 0, 'symmetry'))
        row = rectangle(g, [i], range(E), audit)
        col = rectangle(g, range(E), [i], audit)
        rows.extend(((row, (stop - lo) % 2, 'margin'),
                     (col, (stop - lo) % 2, 'margin')))
        for j, (jl, js) in enumerate(g['atoms']):
            if no_product_lift(g, [2 * lo + 1, 2 * stop - 1],
                               [2 * jl + 1, 2 * js - 1], audit):
                rows.append((1 << (i * E + j), 0, 'range_zero'))
                zero_pairs.add((min(i, j), max(i, j)))
    obligations = [rectangle(g, cell_union(g, A, audit), cell_union(g, B, audit), audit)
                   for A, B in zip(g['source'], g['windows'])]
    promise = xor_selected(obligations, (1 << len(obligations)) - 1, audit, g['width'])
    rows.append((promise, 1, 'annular_promise'))
    original_zeros = 0
    for A in g['source']:
        for B in g['target']:
            if no_product_lift(g, A, B, audit):
                row = rectangle(g, cell_union(g, A, audit), cell_union(g, B, audit), audit)
                rows.append((row, 0, 'original_zero'))
                original_zeros |= row
    incidence = sum(1 << i for i, (lo, _) in enumerate(g['source']) if lo >= g['cut'])
    upper = xor_selected(obligations, incidence, audit, g['width'])
    for row, rhs, _ in rows:
        assert evaluate(g, row, truth, audit) == rhs
    return rows, obligations, upper, incidence, promise, zero_pairs

def relation_table(g, rows, obligations, audit):
    q = len(obligations)
    assert q <= CAPS['max_target_labels']
    table = []
    for mask in range(1 << q):
        row = xor_selected(obligations, mask, audit, g['width'])
        residual, rhs = rows.reduce(row)
        table.append(rhs if residual == 0 else None)
    count = sum(value is not None for value in table)
    assert count > 0 and count & (count - 1) == 0
    return dict(values=table, relation_dimension=count.bit_length() - 1,
                defect=q - (count.bit_length() - 1))

def one_hot_postprocess(table, q, upper_mask, audit):
    """All feasible one-hot assignments, from COMPLETE valued relations only."""
    candidates = []
    for column in range(q):
        possible = True
        for mask, rhs in enumerate(table['values']):
            audit.charge('one_hot_relation_entries', unit=16 * (q + 128))
            if rhs is not None and (mask >> column & 1) != rhs:
                possible = False
        if possible:
            candidates.append(column)
    assert candidates, 'semiprime promise contradicts complete relation table'
    assert table['values'][(1 << q) - 1] == 1
    semantic = []
    for mask, linear in enumerate(table['values']):
        audit.charge('one_hot_semantic_table', len(candidates), 16 * (q + 128))
        bits = {mask >> column & 1 for column in candidates}
        value = next(iter(bits)) if len(bits) == 1 else None
        assert linear is None or linear == value
        semantic.append(value)
    dimension = q - len(candidates) + 1
    assert sum(value is not None for value in semantic) == 1 << dimension
    return dict(candidates=candidates, excluded=[i for i in range(q) if i not in candidates],
        semantic_dimension=dimension, values=semantic,
        upper_determined=semantic[upper_mask] is not None, upper_value=semantic[upper_mask],
        scope='one-hot semiprime consequence, distinct from linear menu membership')

class ForestOracle:
    """Incidence/cycle oracle independent of both dense valued eliminations."""
    def __init__(self, g, truth, promise, zero_pairs, with_points, audit):
        self.g, self.truth, self.audit = g, truth, audit
        E = g['E']
        self.known = set(zero_pairs)
        if with_points:
            for i in g['point_cells']:
                self.known.update((min(i, j), max(i, j)) for j in range(E))
        self.edges = [(i, j) for i in range(E) for j in range(i + 1, E)
                      if (i, j) not in self.known]
        audit.reserve(4096 * (E + 1)**2)
        adjacent = [[] for _ in range(E)]
        for e, (i, j) in enumerate(self.edges):
            adjacent[i].append((e, j))
            adjacent[j].append((e, i))
        self.paths, seen, components = [0] * E, set(), 0
        for root in range(E):
            if root in seen:
                continue
            components += 1
            queue, position = [root], 0
            seen.add(root)
            while position < len(queue):
                i = queue[position]
                position += 1
                for e, j in adjacent[i]:
                    audit.charge('forest_edges', unit=16 * (len(self.edges) + 128))
                    if j not in seen:
                        seen.add(j)
                        self.paths[j] = self.paths[i] ^ (1 << e)
                        queue.append(j)
        self.components = components
        self.cycles = [self.paths[i] ^ self.paths[j] ^ (1 << e)
                       for e, (i, j) in enumerate(self.edges)]
        self.margin = []
        for i, (lo, stop) in enumerate(g['atoms']):
            audit.charge('corrected_margins', E + 1, 16 * (g['width'] + 128))
            value = (stop - lo) % 2 ^ (truth >> (i * E + i) & 1)
            for j in range(E):
                if i != j and (min(i, j), max(i, j)) in self.known:
                    value ^= truth >> (i * E + j) & 1
            self.margin.append(value)
        self.promise, correction = self.correct(promise)
        self.promise_value = 1 ^ correction
        self.promise_signature = self.signature(self.promise)

    def correct(self, row):
        E, audit, g = self.g['E'], self.audit, self.g
        correction = 0
        for i in range(E):
            audit.charge('forest_diagonal_correction', unit=16 * (g['width'] + 128))
            correction ^= (row >> (i * E + i) & 1) & (self.truth >> (i * E + i) & 1)
            for j in range(i + 1, E):
                audit.charge('forest_known_correction', unit=16 * (g['width'] + 128))
                if (i, j) in self.known:
                    coefficient = (row >> (i * E + j) ^ row >> (j * E + i)) & 1
                    correction ^= coefficient & (self.truth >> (i * E + j) & 1)
        vector = 0
        for e, (i, j) in enumerate(self.edges):
            audit.charge('forest_edge_coefficients', unit=16 * (g['width'] + 128))
            vector |= (((row >> (i * E + j)) ^ (row >> (j * E + i))) & 1) << e
        return vector, correction

    def signature(self, vector):
        out = 0
        for e, cycle in enumerate(self.cycles):
            out |= parity(vector & cycle, self.audit, len(self.edges)) << e
        return out

    def test(self, row):
        vector, correction = self.correct(row)
        omega, pi = self.signature(vector), self.promise_signature
        if omega == 0 or omega == pi:
            epsilon = int(omega != 0)
            cut = vector ^ (self.promise if epsilon else 0)
            potential = [parity(cut & path, self.audit, len(self.edges)) for path in self.paths]
            for e, (i, j) in enumerate(self.edges):
                assert (cut >> e & 1) == potential[i] ^ potential[j]
            value = correction ^ (epsilon * self.promise_value)
            for bit, marginal in zip(potential, self.margin):
                value ^= bit & marginal
            return dict(determined=True, value=value, potential=potential,
                        promise_coefficient=epsilon, correction=correction)
        first = next((e for e in range(len(self.edges))
                      if omega >> e & 1 and not pi >> e & 1), None)
        if first is not None:
            indices = [first]
        else:
            e = next(e for e in range(len(self.edges)) if omega >> e & 1)
            f = next(e for e in range(len(self.edges)) if pi >> e & 1 and not omega >> e & 1)
            indices = [e, f]
        dual = 0
        for e in indices:
            dual ^= self.cycles[e]
        assert parity(dual & vector, self.audit, len(self.edges)) == 1
        assert parity(dual & self.promise, self.audit, len(self.edges)) == 0
        incidence = [0] * self.g['E']
        for e, (i, j) in enumerate(self.edges):
            if dual >> e & 1:
                incidence[i] ^= 1
                incidence[j] ^= 1
        assert not any(incidence)
        return dict(determined=False, value=None, cycle_indices=indices,
                    edge_dual=dual, correction=correction)

def literal_oracle(case, factors, audit):
    """All-unit component menu; factors are control-only, never producer input."""
    N = case['N']
    p, q = factors
    audit.charge('fixture_promise', unit=4096)
    assert p != q and p * q == N and p % 2 == q % 2 == 1
    for prime in factors:
        for trial in range(2, prime):
            audit.charge('fixture_trial_division', unit=4096)
            assert prime % trial != 0
    g = geometry(N, case['retained_cuts'], case['target_cut'], audit)
    # The arena precedes graph matrices, row lists, temporary bins and tables.
    audit.reserve(32000000)
    truth, labels = literal_kernel(g, audit)
    base, obligations, upper, upper_mask, promise, zeros = baseline_rows(g, truth, audit)
    menus = {name: Rows(audit, g['width']) for name in ('A', 'B', 'C')}
    for name in menus:
        for row, rhs, _ in base:
            menus[name].add(row, rhs)
    for i in range(g['E']):
        for j in range(g['E']):
            if i in g['point_cells'] or j in g['point_cells']:
                audit.charge('point_star_rows', unit=16 * (g['width'] + 128))
                row = 1 << (i * g['E'] + j)
                rhs = evaluate(g, row, truth, audit)
                menus['B'].add(row, rhs)
                menus['C'].add(row, rhs)
    forests = {name: ForestOracle(g, truth, promise, zeros, name == 'B', audit)
               for name in ('A', 'B')}
    graphs = []
    for scale in range(1, g['K'], 2):
        audit.active = dict(stage='literal_all_unit_menu', N=N, scale=scale)
        graph = literal_components(g, scale, labels, audit)
        graphs.append(graph)
        for c, comp in enumerate(graph['components']):
            row = rectangle(g, comp['left'], comp['right'], audit)
            rhs = graph['root_values'][c]
            assert evaluate(g, row, truth, audit) == rhs
            menus['C'].add(row, rhs)
            for other in graph['components'][c + 1:]:
                row = rectangle(g, comp['left'], other['right'], audit)
                row ^= rectangle(g, other['left'], comp['right'], audit)
                assert evaluate(g, row, truth, audit) == 0
                menus['C'].add(row, 0)
    tables = {name: relation_table(g, rows, obligations, audit) for name, rows in menus.items()}
    one_hot = {name: one_hot_postprocess(table, len(obligations), upper_mask, audit)
               for name, table in tables.items()}
    odd_counts = [(hi + 1) // 2 - lo // 2 for lo, hi in g['source']]
    for semantic in one_hot.values():
        audit.charge('candidate_point_mass', len(odd_counts) + 1, 128 * (g['h'] + 1))
        semantic['candidate_odd_point_mass'] = sum(odd_counts[i] for i in semantic['candidates'])
    for name, forest in forests.items():
        for mask, expected in enumerate(tables[name]['values']):
            row = xor_selected(obligations, mask, audit, g['width'])
            checked = forest.test(row)
            assert checked['determined'] == (expected is not None)
            assert checked['value'] == expected
    upper_results = {}
    for name, rows in menus.items():
        residual, value = rows.reduce(upper)
        expected = value if residual == 0 else None
        assert expected == tables[name]['values'][upper_mask]
        if expected is not None:
            assert expected == evaluate(g, upper, truth, audit)
        upper_results[name] = dict(determined=residual == 0, value=expected)
        semantic = one_hot[name]['upper_value']
        assert semantic is None or semantic == evaluate(g, upper, truth, audit)
        if name in forests:
            assert forests[name].test(upper)['value'] == expected
    return dict(geometry=g, truth=truth, labels=labels, graphs=graphs,
        baseline_rows=base, obligations=obligations, upper=upper,
        upper_coefficients=upper_mask, menus=menus, tables=tables,
        upper_results=upper_results, forests=forests, one_hot=one_hot)

def projected(g, row, truth, audit):
    """Independent coordinate quotient using explicit original point stars."""
    points = set(g['point_cells'])
    kept = [i for i in range(g['E']) if i not in points]
    lookup = {i: j for j, i in enumerate(kept)}
    vector, correction = 0, 0
    for i in range(g['E']):
        for j in range(g['E']):
            audit.charge('projection_reference', unit=16 * (g['width'] + 128))
            bit = row >> (i * g['E'] + j) & 1
            if i in points or j in points:
                correction ^= bit & (truth >> (i * g['E'] + j) & 1)
            else:
                vector |= bit << (lookup[i] * len(kept) + lookup[j])
    return vector, correction

def lift_dual(g, dual, is_projected, audit):
    if not is_projected:
        return dual
    kept = [i for i in range(g['E']) if i not in g['point_cells']]
    answer = 0
    for a, i in enumerate(kept):
        for b, j in enumerate(kept):
            audit.charge('dual_lift', unit=16 * (g['width'] + 128))
            answer |= (dual >> (a * len(kept) + b) & 1) << (i * g['E'] + j)
    return answer

def check_geometry_prefix(g, supplied, audit):
    if supplied is None:
        return
    state = supplied['state']
    assert state in ('source', 'windows', 'partition', 'partition_complete', 'complete')
    if state in ('partition_complete', 'complete'):
        for key in ('bits', 'modulus', 'index_domain', 'S', 'cut', 'source', 'windows',
                'target', 'target_cuts', 'partition_cuts', 'cells', 'full_variables'):
            assert key in supplied and supplied[key] is not None
    for key, expected in (('bits', g['h']), ('modulus', g['K']), ('index_domain', g['P']),
            ('S', g['S']), ('cut', g['cut']), ('cells', g['E']), ('full_variables', g['width'])):
        audit.charge('geometry_prefix_metadata', unit=64 * (g['h'] + 1))
        if key in supplied:
            assert supplied[key] == expected
    for key in ('source', 'windows'):
        prefix = [list(pair) for pair in supplied[key]]
        assert prefix == g[key][:len(prefix)]
        if state in ('partition', 'partition_complete', 'complete') or (key == 'source' and state == 'windows'):
            assert prefix == g[key]
    for key in ('target', 'target_cuts', 'partition_cuts'):
        if supplied.get(key) is not None:
            expected = g['cuts'] if key == 'partition_cuts' else g[key]
            actual = [list(pair) for pair in supplied[key]] if key == 'target' else supplied[key]
            assert actual == expected
    if supplied['state'] == 'complete':
        assert supplied['point_cells'] == g['point_cells']
        assert supplied['kept_cells'] == [i for i in range(g['E']) if i not in g['point_cells']]
        assert supplied['source_cells'] == [cell_union(g, a, audit) for a in g['source']]
        assert supplied['target_cells'] == [cell_union(g, b, audit) for b in g['target']]

def check_catalogue(g, cert, audit):
    """Solve the endpoint congruences by tiny exhaustive integer search."""
    P, E = g['P'], g['E']
    raw = []
    for event_id, entry in enumerate(cert['catalogue']):
        bi, pi = divmod(event_id, E)
        assert bi < E and entry['b'] == bi and entry['p'] == pi
        b, p = g['cuts'][bi], g['cuts'][pi]
        two, zero, one = [], [], []
        for u in range(P):
            audit.charge('literal_endpoint_congruence', unit=128 * (g['h'] + 1)**2)
            if (2 * u - (b - p - 1)) % P == 0:
                two.append(u)
            if ((2 * p + 1) * u - (b - p)) % P == 0:
                zero.append(u)
            if ((2 * p + 1) * u - (b - p - 1)) % P == 0:
                one.append(u)
        assert len(zero) == len(one) == 1
        assert entry['slope_two'] == two and entry['odd_zero'] == zero[0] and entry['odd_one'] == one[0]
        raw.extend(two + zero + one)
    if cert['scales']:
        assert len(cert['catalogue']) == E * E
        expected = sorted({2 * u + 1 for u in raw})
        assert cert['scales'] == expected[:len(cert['scales'])]
    return len(raw)

def verify_sparse_prefix(c,result,audit,large=False):
    assert result['status']==c['status']
    if result['status']=='raised':
        assert c['kind']=='api' and result['exception']=='ValueError'; return dict(status='raised')
    assert result['schema']==sparse_reference.subject.SCHEMA and result['caps']==c['caps']
    work=result['work']; cert=result['certificate']; status=result['status']
    assert work['charged_bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work') and k not in ('charged_bit_work','diagnostic_prepaid_bit_work'))
    assert work['diagnostic_prepaid_bit_work']==sparse_reference.subject.DIAGNOSTIC_BIT_WORK
    assert work['diagnostic_reserved_bits']==sparse_reference.subject.DIAGNOSTIC_BITS
    assert 0<=work['live_payload_bits']<=work['peak_payload_bits']<=c['caps']['max_payload_bits']
    assert work['certificate_bits']<=c['caps']['max_certificate_bits']
    assert work['helper_completed_calls']<=work['helper_calls']<=2
    if status!='complete': assert 'intersection_dimension' not in result and 'all_vertices_classified' not in result
    if status=='resource_limit':
        rejection=result['rejected']; assert result['reason']==rejection['cap']
        assert rejection['limit']==c['caps'][rejection['cap']] and rejection['requested']>rejection['limit']
        # Nested budgets intentionally override several parent-derived limits.
        # The actual rejected field/value remains checked above; the old
        # one-overridden-cap fixture restriction is inapplicable here.
    else: assert result['rejected'] is None
    for key,cap in (('comparisons_entered','max_comparisons'),('committed_events','max_history'),
            ('selected_atom_visits','max_member_visits'),('raw_terms','max_total_terms'),
            ('heap_pops','max_heap_pops'),('membership_queries_entered','max_membership_queries')):
        assert work[key]<=c['caps'][cap]
    assert len(cert['components'])<=c['caps']['max_output_components']
    if work['charged_bit_work']>c['caps']['max_bit_work']:
        assert status=='resource_limit' and result['reason']=='max_bit_work'
    if status=='invalid_input':
        assert not cert['history'] and not cert['components'] and result['pending'] is None
        assert work['helper_calls']==work['helper_completed_calls']==0 and not result['helper_work']
        admitted=1 if c['label']=='invalid-overlap' else 0
        assert work['validated_atoms']==admitted
        expected_prefix=[tuple(x) for x in c['atoms'][:admitted]] if admitted else []
        assert cert['input']['atoms']==expected_prefix
        if cert['normalization']:
            h=c['bits']; audit.charge('invalid_prefix_reference',unit=128*(h+1)**2)
            K=1<<h
            assert cert['normalization']==dict(modulus=K,index_domain=K//2,
                left_scale=c['left_scale']%K,right_scale=c['right_scale']%K)
        return dict(status=status,validated_atoms=admitted)
    h=c['bits']; atoms=[tuple(x) for x in c['atoms']]; r=len(atoms); K=1<<h; P=K//2
    supplied=cert['input']; normalized=cert['normalization']
    assert supplied['atoms']==atoms[:work['validated_atoms']]
    if 'bits' in supplied:
        assert all(supplied[k]==c[v] for k,v in (('bits','bits'),('left_scale','left_scale'),('right_scale','right_scale')))
        assert supplied['expected_atoms']==r
    audit.charge('normalization_reference',unit=128*(h+1)**3)
    a,b=c['left_scale']%K,c['right_scale']%K; beta=a*pow(b,-1,K)%K; offset=(beta-1)//2
    expected=dict(modulus=K,index_domain=P,left_scale=a,right_scale=b,
        right_inverse=pow(b,-1,K),beta=beta,offset=offset,relative_inverse=pow(beta,-1,K))
    assert all(expected[k]==v for k,v in normalized.items())
    assert work['helper_completed_calls']==sum(k in normalized for k in ('right_inverse','relative_inverse'))
    hw=Counter()
    for name,value in (('right_inverse',b),('relative_inverse',beta)):
        if name not in normalized: continue
        hw['inverse_calls']+=1; hw['max_integer_bits']=max(hw['max_integer_bits'],h)
        precision=1
        while precision<h:
            audit.charge('helper_counter_reference',unit=32*(h+1)**2)
            precision=min(h,2*precision)
            hw['inverse_newton_steps']+=1
            hw['inverse_bit_work_proxy']+=8*precision*precision+4*value.bit_length()
        hw['inverse_verification_bit_work_proxy']+=value.bit_length()*h
    assert dict(hw)==result['helper_work']
    assert sum(v for key,v in hw.items() if key.endswith('_bit_work_proxy'))<=work.get('inverse_prepaid_bit_work',0)
    if work['validated_atoms']<r or 'relative_inverse' not in normalized:
        assert not cert['history'] and not cert['components'] and result['pending'] is None
        return dict(status=status,validated_atoms=work['validated_atoms'],committed_events=0)
    graph=sparse_reference.graph_components(atoms,a,b,h,audit,not large)
    groups={i:[i] for i in range(2*r)}; root_of=list(range(2*r)); sealed=set(); forced=set(); OUT=2*r
    sealed_output=[]; committed_selected=0; committed_grouped=0; committed_probes=0
    def probe(index,root):
        audit.charge('point_probe_reference',unit=64*(h+1)**2+256*(r+1))
        left_index=((expected['relative_inverse']*(2*index+1))%K-1)//2
        li=next((i for i,(lo,hi) in enumerate(atoms) if lo<=left_index<hi),None)
        ri=next((i for i,(lo,hi) in enumerate(atoms) if lo<=index<hi),None)
        lr=OUT if li is None else root_of[li]; rr=OUT if ri is None else root_of[r+ri]
        return dict(index=index,left_index=left_index,left_atom=li,right_atom=ri,
            left_root=lr,right_root=rr,difference=int(rr==root)-int(lr==root))
    def check_event(event,committed):
        nonlocal committed_selected,committed_grouped,committed_probes
        active=[v for v in groups if v not in sealed]
        audit.charge('minimum_active_scan',len(active)+1,unit=256*(r+1))
        root=min(active,key=lambda v:(len(groups[v]),min(groups[v])))
        members=groups[root]; count=len(members)
        assert event['root']==root and event['size']==count and event['minimum']==min(members)
        F,raw,ordered,nonzero=sparse_reference.boundary_groups(members,atoms,beta,offset,P,audit,h)
        stop=len(ordered) if nonzero is None else ordered.index(nonzero)+1
        expected_grouped=sum(raw[x] for x in ordered[:stop])
        assert 0<=event['boundary_atoms_completed']<=count
        if event['boundary_sorted']: assert event['boundary_atoms_completed']==count
        assert 0<=event['groups_checked']<=stop and 0<=event['grouped_terms']<=expected_grouped
        finished=event['boundary_zero'] or event['boundary_nonzero'] is not None
        if committed: assert finished
        if finished:
            assert event['boundary_atoms_completed']==count and event['boundary_sorted']
            assert event['groups_checked']==stop and event['grouped_terms']==expected_grouped
            assert event['boundary_zero']==(nonzero is None)
            assert event['boundary_nonzero']==(None if nonzero is None else dict(index=nonzero,coefficient=F[nonzero]))
        probes=event['probes']; expected_probes=[]; witness=None
        if finished:
            indices=[0] if nonzero is None else [(nonzero-s)%P for s in (0,1,beta,1+beta)]
            for index in indices:
                p=probe(index,root); expected_probes.append(p)
                if p['difference']: witness=p; break
            assert probes==expected_probes[:len(probes)]
        else: assert not probes
        decision=event['decision']; complete_decision=finished and len(probes)==len(expected_probes)
        if decision is not None:
            assert complete_decision
            if witness is None:
                expected_decision=dict(kind='seal',component=len(sealed_output))
                assert decision==expected_decision
                assert set(members) in graph['good']
                component=dict(id=len(sealed_output),root=root,minimum=min(members),size=count,
                    left_atoms=[v for v in members if v<r],right_atoms=[v-r for v in members if v>=r])
                if committed:
                    assert cert['components'][len(sealed_output)]==component
                    sealed_output.append(component); sealed.add(root)
                elif event['prepared_component'] is not None: assert event['prepared_component']==component
            else:
                other=witness['left_root'] if witness['right_root']==root else witness['right_root']
                expected_decision=dict(kind='force' if other==OUT else 'merge',other=other,
                    point=b*(2*witness['index']+1)%K)
                assert other!=root and other not in sealed
                if other!=OUT:
                    assert len(groups[other])>=count
                    keep,drop=other,root
                    if len(groups[other])==count and min(members)<min(groups[other]): keep,drop=root,other
                    if committed: expected_decision.update(keep=keep,drop=drop)
                assert decision==expected_decision
                if committed:
                    if other==OUT:
                        assert set(members)<=graph['bad']
                        for v in members: root_of[v]=OUT; forced.add(v)
                        del groups[root]
                    else:
                        groups[keep]+=groups[drop]
                        for v in groups[drop]: root_of[v]=keep
                        del groups[drop]
        else: assert not committed and event['prepared_component'] is None
        if committed:
            assert event['prepared_component'] is None
            committed_selected+=count; committed_grouped+=expected_grouped; committed_probes+=len(probes)
        return complete_decision
    for i,event in enumerate(cert['history']):
        assert event['event']==i; check_event(event,True)
    pending=result['pending']; pending_complete=False
    if pending is not None:
        assert pending['event']==len(cert['history']); pending_complete=check_event(pending,False)
    elif type(result['active_operation']) is dict and result['active_operation'].get('kind')=='selected':
        active=[v for v in groups if v not in sealed]
        audit.charge('pending_selection_reference',len(active)+1,unit=256*(r+1))
        selected=min(active,key=lambda v:(len(groups[v]),min(groups[v])))
        assert result['active_operation']==dict(kind='selected',root=selected,size=len(groups[selected]))
    assert cert['components']==sealed_output
    assert work['committed_events']==len(cert['history'])<=2*r
    assert work['sealed_vertices']==sum(x['size'] for x in sealed_output) and work['forced_vertices']==len(forced)
    assert work['output_atom_visits']==work['sealed_vertices']+(pending['prepared_component']['size']
        if pending and pending['prepared_component'] is not None else 0)
    assert work['comparisons_entered']==len(cert['history'])+int(pending is not None)
    assert work['comparisons_completed']==len(cert['history'])+int(pending_complete)
    assert work['selected_atom_visits']==committed_selected+(pending['boundary_atoms_completed'] if pending else 0)
    assert work['raw_terms']==4*work['selected_atom_visits']
    assert work['grouped_terms']==committed_grouped+(pending['grouped_terms'] if pending else 0)
    assert work['membership_queries_completed']==committed_probes+(len(pending['probes']) if pending else 0)
    assert work['membership_queries_completed']<=work['membership_queries_entered']<=work['membership_queries_completed']+1
    assert work['active_components']==len(groups)-len(sealed)
    if status=='complete':
        assert not pending and work['active_components']==0 and len(forced)==len(graph['bad'])
        assert result['all_vertices_classified'] and result['intersection_dimension']==len(graph['good'])==len(sealed_output)
        assert len(cert['history'])<=2*r
        assert work['selected_atom_visits']<=2*r*((max(1,2*r)).bit_length()+1)
    return dict(status=status,atoms=r,committed_events=len(cert['history']),sealed_components=len(sealed_output),
        reference_dimension=len(graph['good']),dimension=result.get('intersection_dimension'),
        graph_kind='floor-count' if large else 'literal-and-floor',point_domain_enumerated=not large,
        pending_comparison=pending is not None,selected_atom_visits=work['selected_atom_visits'])

def check_graphs(g, cert, oracle, audit):
    reference = {graph['scale']: graph for graph in oracle['graphs']}
    checked = {}
    for graph_index, record in enumerate(cert['graphs']):
        scale_id = record['scale_id']
        assert scale_id not in checked and record['scale'] == cert['scales'][scale_id]
        scale, child = record['scale'], record['child']
        if child is not None:
            assert child['status'] in ('complete', 'resource_limit')
            arena = 8000000 + 16 * (g['E'] + 1)**2 * (g['h'] + 128)
            audit.reserve(arena)
            try:
                verify_sparse_prefix(dict(label='prefix-child', kind='regular', status=child['status'],
                    bits=g['h'], atoms=g['atoms'], left_scale=scale, right_scale=1,
                    caps=record['child_caps']), child, audit, large=True)
            finally:
                audit.release(arena)
        if record['state'] != 'complete':
            assert graph_index == len(cert['graphs']) - 1
            continue
        components = record['components'] if child is None else child['certificate']['components']
        actual = {(tuple(sorted(c['left_atoms'])), tuple(sorted(c['right_atoms']))) for c in components}
        expected = {(tuple(c['left']), tuple(c['right'])) for c in reference[scale]['components']}
        assert actual == expected and record['component_count'] == len(components)
        left, right = [None] * g['E'], [None] * g['E']
        for i, component in enumerate(components):
            for cell in component['left_atoms']:
                assert left[cell] is None
                left[cell] = i
            for cell in component['right_atoms']:
                assert right[cell] is None
                right[cell] = i
        assert record['source_labels'] == left and record['target_labels'] == right
        assert record['moved_nonsingleton_cells'] == [i for i in range(g['E'])
            if i not in g['point_cells'] and left[i] != right[i]]
        if record['root_data'] is not None:
            roots, parities = [], [0] * len(components)
            for u, cell in enumerate(oracle['labels']):
                audit.charge('selected_root_reference', unit=128 * (g['h'] + 1)**2)
                if scale * (2 * u + 1)**2 % g['K'] == g['N']:
                    roots.append(2 * u + 1)
                    parities[left[cell]] ^= 1
            data = record['root_data']
            assert data['roots'] == roots and data['parities'] == parities
            assert data['inverse'] * scale % g['K'] == 1
            assert data['target'] == g['N'] * data['inverse'] % g['K']
        checked[scale_id] = dict(record=record, components=components, left=left, right=right)
    return checked

def expected_source_row(row, g, oracle, graphs, audit):
    kind, E = row['kind'], g['E']
    if kind == 'annular_promise':
        return xor_selected(oracle['obligations'], (1 << len(oracle['obligations'])) - 1,
                            audit, g['width']), 1
    if kind == 'full_cell_range_zero':
        i, j = row['left'], row['right']
        A, B = g['atoms'][i], g['atoms'][j]
        assert row['product_min'] == (2 * A[0] + 1) * (2 * B[0] + 1)
        assert row['product_max'] == (2 * A[1] - 1) * (2 * B[1] - 1)
        assert no_product_lift(g, [2 * A[0] + 1, 2 * A[1] - 1],
                               [2 * B[0] + 1, 2 * B[1] - 1], audit)
        return 1 << (i * E + j), 0
    if kind in ('left_margin', 'right_margin'):
        i = row['cell']
        left, right = ([i], range(E)) if kind == 'left_margin' else (range(E), [i])
        return rectangle(g, left, right, audit), (g['atoms'][i][1] - g['atoms'][i][0]) % 2
    if kind == 'whole_domain':
        return rectangle(g, range(E), range(E), audit), g['P'] % 2
    if kind == 'ordinary_diagonal':
        vector = 1 << (row['cell'] * E + row['cell'])
        return vector, evaluate(g, vector, oracle['truth'], audit)
    if kind == 'ordinary_polar':
        i, j = row['left'], row['right']
        assert i < j
        return (1 << (i * E + j)) | (1 << (j * E + i)), 0
    assert kind in ('alignment_diagonal', 'alignment_polar')
    graph = graphs[row['scale_id']]
    a, b = row['components']
    first, second = graph['components'][a], graph['components'][b]
    vector = rectangle(g, first['left_atoms'], second['right_atoms'], audit)
    if kind == 'alignment_diagonal':
        assert a == b
        return vector, graph['record']['root_data']['parities'][a]
    assert a < b
    return vector ^ rectangle(g, second['left_atoms'], first['right_atoms'], audit), 0

def replay_separators(g, cert, oracle, graphs, projected_rows, audit):
    events = cert['separator_events']
    if not events:
        assert not cert['dual_signatures']
        return dict(events=0, hits=0, misses=0, completed_bin_updates=0)
    initial = cert['menu_progress']['B']['obligation_reductions']
    working = [(row['coeff'], row['constant']) for row in initial]
    q, known_end = len(working), cert['baseline_row_end']
    misses, hits, updates = [], 0, 0
    for index, event in enumerate(events):
        assert event['id'] == index and event['coefficients'].bit_length() <= q
        selected = event['coefficients']
        remainder = xor_selected([v for v, _ in working], selected, audit, g['width'])
        assert remainder != 0 and event['remainder'] == remainder
        assert all(parity(signature & selected, audit, q) == 0 for signature in misses)
        dual = event['dual']
        if dual is None:
            assert index == len(events) - 1 and event['state'] == 'dual'
            continue
        assert parity(dual & remainder, audit, g['width']) == 1
        full_dual = lift_dual(g, dual, True, audit)
        for row in cert['rows'][:known_end]:
            assert parity(full_dual & row['full_coeff'], audit, g['width']) == 0
        E, edges = g['E'], []
        for i in range(E):
            assert full_dual >> (i * E + i) & 1 == 0
            for j in range(i + 1, E):
                a, b = full_dual >> (i * E + j) & 1, full_dual >> (j * E + i) & 1
                assert a == b
                if a:
                    edges.append((i, j))
        if 'supported_edges' in event:
            assert event['supported_edges'] == len(edges)
        for scale_id in range(event['scales_completed']):
            graph = graphs[scale_id]
            count = len(graph['components'])
            audit.charge('separator_bin_setup', unit=1024 * (count + 1)**2)
            bins = [[0] * count for _ in range(count)]
            for i, j in edges:
                audit.charge('separator_bin_reference', unit=1024 * (E + 1))
                for x, y in ((graph['left'][i], graph['right'][j]),
                             (graph['left'][j], graph['right'][i])):
                    a, b = min(x, y), max(x, y)
                    bins[a][b] ^= 1
            updates += 2 * len(edges)
            nonzero = [(a, b) for a in range(count) for b in range(count) if bins[a][b]]
            if event['hit'] is not None and scale_id == event['hit']['scale_id']:
                assert scale_id + 1 == event['scales_completed'] and nonzero
                assert event['hit'] == dict(scale_id=scale_id,
                    left_component=nonzero[0][0], right_component=nonzero[0][1])
            else:
                assert not nonzero
        if event['selected_row'] is not None:
            row_id = event['selected_row']
            assert row_id == known_end and event['hit'] is not None
            row = cert['rows'][row_id]
            assert row['scale_id'] == event['hit']['scale_id']
            assert row['components'] == [event['hit']['left_component'], event['hit']['right_component']]
            assert parity(row['projection']['coeff'] & dual, audit, g['width']) == 1
            entry = row['projected_reduction']
            assert entry['pivot'] is not None
            assert 0 <= event['update_cursor'] <= q
            for i in range(event['update_cursor']):
                vector, constant = working[i]
                if vector >> entry['pivot'] & 1:
                    vector ^= entry['coeff']
                    constant ^= entry['rhs']
                working[i] = vector, constant
            if event['state'] == 'hit_complete':
                assert event['update_cursor'] == q
            else:
                assert index == len(events) - 1 and event['state'] == 'row_committed'
            known_end += 1
            hits += 1
        elif event['state'] == 'full_menu_dual':
            assert event['hit'] is None and event['scales_completed'] == len(cert['scales'])
            # Stronger independent completeness check against every odd scale,
            # via a basis of the all-unit physical-cell oracle menu.
            for row, _ in oracle['menus']['C'].pivots.values():
                assert parity(full_dual & row, audit, g['width']) == 0
            signature = 0
            for i, (vector, _) in enumerate(working):
                signature |= parity(vector & dual, audit, g['width']) << i
            recorded = cert['dual_signatures'][len(misses)]
            assert recorded['separator'] == index and recorded['dual'] == dual
            assert recorded['signature'] == signature
            assert recorded['reduced_signature'] != 0
            basis = Rows(audit, q)
            for old in misses:
                basis.add(old, 0)
            assert basis.reduce(signature)[0] != 0
            assert basis.reduce(recorded['reduced_signature'] ^ signature)[0] == 0
            basis.close()
            misses.append(signature)
        else:
            assert index == len(events) - 1
    assert len(misses) == len(cert['dual_signatures'])
    assert hits <= g['width'] and len(misses) <= q
    stored = cert.get('working_obligation_reductions')
    if stored is not None:
        assert [(row['coeff'], row['constant']) for row in stored] == working
    return dict(events=len(events), hits=hits, misses=len(misses), completed_bin_updates=updates)

def replay_producer(case, result, oracle, audit):
    status = result['status']
    assert status in case.get('allowed_statuses', [case.get('status')])
    if status == 'raised':
        assert result['exception'] == 'ValueError'
        return dict(status=status)
    assert result['schema'] == 'retained-prefix-alignment-readout-v1' and result['caps'] == case['caps']
    cert, work = result['certificate'], result['work']
    assert work['charged_bit_work'] == sum(value for key, value in work.items()
        if key.endswith('_bit_work') and key not in ('charged_bit_work', 'diagnostic_prepaid_bit_work'))
    assert work['diagnostic_reserved_bits'] == 32768 and work['diagnostic_prepaid_bit_work'] == 131072
    assert 0 <= work['live_payload_bits'] <= work['peak_payload_bits'] <= case['caps']['max_payload_bits']
    assert work['certificate_bits'] <= case['caps']['max_certificate_bits']
    for key, cap in (('rows', 'max_rows'), ('proof_nodes', 'max_proof_nodes'),
            ('elimination_steps', 'max_elimination_steps'), ('primitive_calls', 'max_primitive_calls'),
            ('sparse_calls', 'max_sparse_calls'), ('raw_candidates', 'max_raw_candidates'),
            ('scales', 'max_scales'), ('bin_updates', 'max_bin_updates')):
        assert work.get(key, 0) <= case['caps'][cap]
    if status != 'complete':
        assert not any(key in result for key in ('menus', 'point_relation_gain', 'alignment_relation_gain', 'retained_semantics'))
    if status == 'resource_limit':
        rejected = result['rejected']
        if rejected is None:
            assert result['reason'] == 'sparse_child_resource_limit'
            assert cert['graphs'] and cert['graphs'][-1]['child']['status'] == 'resource_limit'
        else:
            assert result['reason'] == rejected['cap']
            assert rejected['limit'] == case['caps'][rejected['cap']] and rejected['requested'] > rejected['limit']
        if case.get('expected_cap') is not None:
            assert result['reason'] == case['expected_cap']
    else:
        assert result['rejected'] is None
    if cert['input'] is not None:
        assert cert['input'] == dict(N=case['N'], bits=case['N'].bit_length())
    check_request_prefix(case, result, audit)
    if status == 'invalid_input':
        assert not cert['rows'] and not cert['graphs'] and not cert['primitive_records']
        return dict(status=status, cut_input_state=None if cert['cut_input'] is None else cert['cut_input']['state'])
    g = oracle['geometry'] if oracle is not None else geometry(
        case['N'], case['retained_cuts'], case['target_cut'], audit, literal=False)
    check_geometry_prefix(g, cert['geometry'], audit)
    if cert['geometry'] is None or cert['geometry']['state'] != 'complete':
        assert status == 'resource_limit' and not cert['rows'] and not cert['graphs']
        return dict(status=status, geometry_state=None if cert['geometry'] is None else cert['geometry']['state'])
    truth = oracle['truth']
    if 'unit_root_parities' in cert:
        assert cert['unit_root_parities'] == [truth >> (i * g['E'] + i) & 1 for i in range(g['E'])]
    for primitive in cert['primitive_records']:
        if primitive['state'] == 'complete':
            bits, value = primitive['bits'], primitive['value']
            audit.charge('primitive_reference', unit=128 * (bits + 1)**3)
            if primitive['kind'] == 'inverse':
                assert primitive['result'] == pow(value, -1, 1 << bits)
            else:
                assert primitive['kind'] == 'roots'
                roots = [x for x in range(1, 1 << bits, 2) if x * x % (1 << bits) == value]
                audit.charge('primitive_literal_roots', 1 << (bits - 1), 128 * (bits + 1)**2)
                assert primitive['result'] == roots
        else:
            assert primitive is cert['primitive_records'][-1]
    assert work['primitive_calls'] == len(cert['primitive_records'])
    assert work['primitive_completed_calls'] == sum(x['state'] == 'complete' for x in cert['primitive_records'])
    proxy = sum(v for k, v in result['primitive_work'].items() if k.endswith('_bit_work_proxy') or k.endswith('_bit_proxy'))
    assert proxy <= work.get('primitive_prepaid_bit_work', 0)
    point_data = cert['point_data']
    if point_data is not None:
        expected_mask = 0
        for i, point in enumerate(point_data['points']):
            cell = g['point_cells'][i]
            p = 2 * g['atoms'][cell][0] + 1
            assert point['cell'] == cell and point['point'] == p
            assert p * point['inverse'] % g['K'] == 1
            partner = g['N'] * point['inverse'] % g['K']
            other = oracle['labels'][partner // 2]
            assert point['partner'] == partner and point['partner_cell'] == other
            expected_mask |= (1 << (cell * g['E'] + other)) | (1 << (other * g['E'] + cell))
        assert point_data['removed_graph_mask'] == expected_mask
    assert work['raw_candidates'] == check_catalogue(g, cert, audit)
    assert work['catalogue_events'] == len(cert['catalogue']) and work['scales'] == len(cert['scales'])
    graphs = check_graphs(g, cert, oracle, audit)
    assert work['completed_scales'] == len(graphs)
    assert work['sparse_calls'] == sum('child_caps' in graph for graph in cert['graphs'])
    assert work['sparse_returned_calls'] == work['sparse_adopted_calls'] == sum(graph['child'] is not None for graph in cert['graphs'])
    assert work['sparse_complete_calls'] == sum(graph['child'] is not None and graph['child']['status'] == 'complete' for graph in cert['graphs'])
    assert work.get('sparse_operational_bit_work', 0) == sum(graph['child']['work']['charged_bit_work'] for graph in cert['graphs'] if graph['child'] is not None)
    projected_rows = []
    for index, row in enumerate(cert['rows']):
        assert row['id'] == index
        vector, value = expected_source_row(row, g, oracle, graphs, audit)
        assert (row['full_coeff'], row['rhs']) == (vector, value)
        reduced, correction = projected(g, vector, truth, audit)
        projected_rows.append((reduced, value ^ correction))
        if row['projection'] is not None:
            assert row['projection'] == dict(coeff=reduced, correction=correction, rhs=value ^ correction)
    assert work['rows'] == len(cert['rows'])
    assert work['completed_rows'] == sum(row['projected_reduction'] is not None for row in cert['rows'])
    audit.reserve((len(cert['proof_nodes']) + 1) * (4 * g['width'] + 2048))
    proofs = []
    def proof_value(pointer, is_projected):
        if pointer is None:
            return 0, 0
        assert type(pointer) is int and 0 <= pointer < len(proofs)
        row = proofs[pointer]
        return (row[2], row[3]) if is_projected else (row[0], row[1])
    for index, node in enumerate(cert['proof_nodes']):
        audit.charge('proof_node_reference', unit=32 * (g['width'] + 128))
        if node['kind'] == 'source':
            row = cert['rows'][node['row']]
            reduced, value = projected_rows[node['row']]
            proofs.append((row['full_coeff'], row['rhs'], reduced, value))
        else:
            assert node['kind'] == 'xor' and 0 <= node['left'] < index and 0 <= node['right'] < index
            a, b = proofs[node['left']], proofs[node['right']]
            proofs.append(tuple(x ^ y for x, y in zip(a, b)))
    assert work['proof_nodes'] == len(proofs)
    for row in cert['rows']:
        if row['source_proof'] is not None:
            assert cert['proof_nodes'][row['source_proof']] == dict(kind='source', row=row['id'])
        for field, proj in (('full_reduction', False), ('projected_reduction', True)):
            if row[field] is not None:
                entry = row[field]
                assert proof_value(entry['proof'], proj) == (entry['coeff'], entry['rhs'])
                assert entry['pivot'] == (entry['coeff'].bit_length() - 1 if entry['coeff'] else None)
    for i, obligation in enumerate(cert['obligations']):
        assert obligation['index'] == i and obligation['full_coeff'] == oracle['obligations'][i]
        assert obligation['source_cells'] == cell_union(g, g['source'][i], audit)
        assert obligation['target_cells'] == cell_union(g, g['windows'][i], audit)
    expected_maps = []
    zero_ids = {row['full_coeff']: row['id'] for row in cert['rows'] if row['kind'] == 'full_cell_range_zero'}
    for i, A in enumerate(g['source']):
        for j, B in enumerate(g['target']):
            if no_product_lift(g, A, B, audit):
                expected_maps.append((i, j))
    for entry, (i, j) in zip(cert['original_zero_maps'], expected_maps):
        assert entry['source'] == i and entry['target'] == j
        expected_refs = [zero_ids[1 << (x * g['E'] + y)]
                        for x in cell_union(g, g['source'][i], audit)
                        for y in cell_union(g, g['target'][j], audit)]
        assert entry['rows'] == expected_refs
    assert len(cert['original_zero_maps']) <= len(expected_maps)
    if cert['baseline_row_end'] is not None:
        assert len(cert['original_zero_maps']) == len(expected_maps)
    if cert['upper'] is not None:
        upper = cert['upper']
        assert upper['kind'] == 'weighted_safe_obligations'
        assert upper['obligation_coefficients'] == oracle['upper_coefficients']
        assert 0 <= upper['cursor'] <= len(oracle['obligations'])
        partial = oracle['upper_coefficients'] & ((1 << upper['cursor']) - 1)
        assert upper['full_coeff'] == xor_selected(oracle['obligations'], partial, audit, g['width'])
        assert upper['difference'] == 0 and upper['zero_rows'] == []
        if cert['rows']:
            assert upper['cursor'] == len(oracle['obligations']) and upper['full_coeff'] == oracle['upper']
    for name, menu in cert['menu_progress'].items():
        is_projected = name != 'A'
        for i, reduction in enumerate(menu['obligation_reductions']):
            original = oracle['obligations'][i]
            vector, correction = projected(g, original, truth, audit) if is_projected else (original, 0)
            known, value = proof_value(reduction['proof'], is_projected)
            assert reduction['index'] == i and reduction['initial_correction'] == correction
            assert reduction['coeff'] == vector ^ known and reduction['constant'] == correction ^ value
        relation_rows = Rows(audit, len(oracle['obligations']))
        for relation in menu['relations']:
            original = xor_selected(oracle['obligations'], relation['coefficients'], audit, g['width'])
            vector, correction = projected(g, original, truth, audit) if is_projected else (original, 0)
            known, value = proof_value(relation['proof'], is_projected)
            assert vector == known and relation['value'] == correction ^ value
            assert relation_rows.add(relation['coefficients'], relation['value'])
        if menu['upper_reduction'] is not None:
            upper = menu['upper_reduction']
            vector, correction = projected(g, oracle['upper'], truth, audit) if is_projected else (oracle['upper'], 0)
            known, value = proof_value(upper['proof'], is_projected)
            assert upper['coeff'] == vector ^ known and upper['constant'] == correction ^ value
            assert upper['initial_correction'] == correction
            if upper['witness'] is not None:
                full_dual = lift_dual(g, upper['witness'], is_projected, audit)
                assert parity(full_dual & oracle['upper'], audit, g['width']) == 1
                for row in cert['rows'][:menu['source_row_end']]:
                    assert parity(full_dual & row['full_coeff'], audit, g['width']) == 0
        if menu['state'] == 'complete':
            expected = oracle['tables'][name]
            assert menu['relation_dimension'] == expected['relation_dimension'] and menu['defect'] == expected['defect']
            for mask, rhs in enumerate(expected['values']):
                residual, value = relation_rows.reduce(mask)
                assert (residual == 0) == (rhs is not None)
                if not residual:
                    assert value == rhs
            bank = Rows(audit, menu['variables'])
            for row in cert['rows'][:menu['source_row_end']]:
                vector, value = projected_rows[row['id']] if is_projected else (row['full_coeff'], row['rhs'])
                bank.add(vector, value)
            assert menu['known_rank'] == len(bank.pivots)
            bank.close()
            if menu.get('one_hot', {}).get('state') == 'complete':
                hot = menu['one_hot']; expected_hot = oracle['one_hot'][name]
                assert hot['candidate_indices'] == expected_hot['candidates']
                assert hot['target_determined'] == expected_hot['upper_determined']
                assert hot['target_value'] == expected_hot['upper_value']
                assert hot['readable_dimension'] == expected_hot['semantic_dimension']
        relation_rows.close()
    separators = replay_separators(g, cert, oracle, graphs, projected_rows, audit)
    assert work.get('bin_updates', 0) >= separators['completed_bin_updates']
    if status == 'complete':
        assert work.get('bin_updates', 0) == separators['completed_bin_updates']
    for name, menu in cert['menu_progress'].items():
        hot = menu.get('one_hot')
        if hot is None:
            continue
        examined = list(hot['candidate_indices']) + [x['index'] for x in hot['exclusions']]
        assert sorted(examined) == list(range(len(examined)))
        assert len(set(examined)) == len(examined)
        for i in hot['candidate_indices']:
            assert all((row['coefficients'] >> i & 1) == row['value'] for row in menu['relations'])
        for exclusion in hot['exclusions']:
            i, j = exclusion['index'], exclusion['relation']
            first = next(k for k, row in enumerate(menu['relations'])
                         if (row['coefficients'] >> i & 1) != row['value'])
            assert j == first
        if hot['state'] == 'complete':
            assert len(examined) == len(oracle['obligations'])
    if status == 'complete':
        assert set(result['menus']) == {'A', 'B', 'C'}
        for name, menu in result['menus'].items():
            record = cert['menu_progress'][name]
            assert menu['materialized_known_rank'] == record['known_rank']
            assert menu['variables'] == record['variables']
            assert menu['value_proof'] == record['upper_reduction']['proof']
            assert menu['homogeneous_witness'] == record['upper_reduction']['witness']
            expected, hot = oracle['tables'][name], oracle['one_hot'][name]
            assert menu['relation_dimension'] == expected['relation_dimension'] and menu['defect'] == expected['defect']
            assert menu['target_determined'] == oracle['upper_results'][name]['determined']
            assert menu['target_value'] == oracle['upper_results'][name]['value']
            assert menu['candidate_indices'] == hot['candidates']
            assert menu['semantic_target_determined'] == hot['upper_determined']
            assert menu['semantic_target_value'] == hot['upper_value']
            assert menu['semantic_readable_dimension'] == hot['semantic_dimension']
        assert result['point_relation_gain'] == oracle['tables']['B']['relation_dimension'] - oracle['tables']['A']['relation_dimension']
        assert result['alignment_relation_gain'] == oracle['tables']['C']['relation_dimension'] - oracle['tables']['B']['relation_dimension']
    retained = replay_retained_semantics(case, result, oracle, audit)
    return dict(status=status, bits=g['h'], cells=g['E'], source_labels=len(g['source']),
        all_unit_scales=len(oracle['graphs']), complete_oracle=True, separators=separators,
        linear_tables=oracle['tables'] if status == 'complete' else None,
        one_hot=oracle['one_hot'] if status == 'complete' else None,
        retained_semantics=retained)

def check_request_prefix(case, result, audit):
    """Original request binding, including invalid and pre-window exits."""
    cert = result['certificate']
    record = cert['cut_input']
    if record is None:
        assert not cert['rows'] and not cert['graphs']
        return
    raw, target, excluded = case['retained_cuts'], case['target_cut'], case['excluded_labels']
    assert type(raw) in (list, tuple)
    n, S = case['N'].bit_length(), math.isqrt(case['N'])
    audit.charge('request_prefix', len(raw) + 3, 128 * (n + 1)**2)
    admitted = record['retained_cuts']
    assert admitted == list(raw[:len(admitted)])
    assert all(type(c) is int and 2 <= c <= S+1 for c in admitted)
    if record['target_cut'] is not None:
        assert len(admitted) == len(raw)
        assert type(target) is int and 2 <= target <= S+1 and record['target_cut'] == target
    if record['excluded_labels'] is not None:
        assert record['target_cut'] is not None
        assert type(excluded) is int and excluded >= 0 and record['excluded_labels'] == excluded
    if record['normalized_cuts'] is not None:
        assert len(admitted) == len(raw) and record['excluded_labels'] is not None
        assert record['normalized_cuts'] == sorted(set(list(raw) + [target]))
    assert record['state'] in ('validating', 'validated', 'complete')
    if record['state'] != 'validating':
        assert record['normalized_cuts'] is not None
    if cert['geometry'] is not None:
        g = geometry(case['N'], raw, target, audit, literal=False)
        check_geometry_prefix(g, cert['geometry'], audit)
        assert cert['geometry']['query_kind'] == 'weighted_safe_obligations'
        if result['status'] == 'invalid_input':
            assert record['state'] == 'validated'
            assert cert['geometry']['state'] == 'source'
            assert [list(p) for p in cert['geometry']['source']] == g['source']
            assert not cert['geometry']['windows'] and excluded.bit_length() > len(g['source'])
        if record['state'] == 'complete':
            assert record['source_label_count'] == len(g['source'])
            assert excluded.bit_length() <= len(g['source'])


def replay_retained_semantics(case, result, oracle, audit):
    cert, g = result['certificate'], oracle['geometry']
    retained = cert['retained_semantics']
    if retained is None:
        assert result['status'] != 'complete'
        return None
    q, mask = len(g['source']), case['excluded_labels']
    assert retained['source_label_count'] == q and retained['excluded_labels'] == mask
    zeros = [i for i in range(q) if mask >> i & 1]
    assert retained['original_zero_indices'] == zeros[:len(retained['original_zero_indices'])]
    expected_menus = {}
    for name, record in retained['menus'].items():
        assert name in ('A', 'B', 'C')
        assert retained['original_zero_indices'] == zeros
        original = oracle['one_hot'][name]['candidates']
        assert 0 <= record['processed'] <= len(original)
        selected = original[:record['processed']]
        survivors = [i for i in selected if not (mask >> i & 1)]
        removed = [i for i in selected if mask >> i & 1]
        intervals = [g['source'][i] for i in survivors]
        audit.charge('retained_semantic_reference', len(original) + 1,
                     256 * (g['h'] + q + 1)**2)
        mass = sum((hi+1)//2-lo//2 for lo,hi in intervals)
        assert record['candidate_indices'] == survivors and record['removed_indices'] == removed
        assert record['candidate_intervals'] == intervals and record['candidate_odd_point_mass'] == mass
        assert all((hi+1)//2-lo//2 > 0 for lo,hi in intervals)
        assert record['state'] in ('acquiring', 'complete', 'inconsistent_premise')
        if record['state'] != 'acquiring':
            assert record['processed'] == len(original)
        if record['state'] == 'inconsistent_premise':
            assert not survivors and result['status'] == 'inconsistent_semiprime_premise'
            assert cert['inconsistency'] == dict(kind='retained_one_hot', menu=name, excluded_labels=mask)
        if record['state'] == 'complete':
            assert survivors
            values = {oracle['upper_coefficients'] >> i & 1 for i in survivors}
            value = next(iter(values)) if len(values) == 1 else None
            assert record['target_determined'] == (value is not None) and record['target_value'] == value
            assert record['readable_dimension'] == q-len(survivors)+1
            expected_menus[name] = dict(candidates=survivors, intervals=intervals, mass=mass,
                target_determined=value is not None, target_value=value,
                semantic_dimension=q-len(survivors)+1)
        else:
            assert record['target_determined'] is None and record['target_value'] is None
            assert record['readable_dimension'] is None
    if result['status'] == 'complete':
        assert retained['state'] == 'complete' and set(expected_menus) == {'A','B','C'}
        assert result['retained_semantics'] == retained
    else:
        assert 'retained_semantics' not in result
    return dict(state=retained['state'], menus=expected_menus, supplied_zero_labels=zeros)


def interval_mass(intervals, audit, bits):
    total, previous = 0, 1
    for lo, hi in intervals:
        audit.charge('policy_interval_mass', unit=128 * (bits + 1))
        assert type(lo) is int and type(hi) is int and previous < lo <= hi
        count = (hi + 1)//2 - lo//2
        assert count > 0
        total += count
        previous = hi
    return total


def policy_source_cells(N, retained_cuts, target_cut, audit):
    n = N.bit_length()
    audit.charge('policy_public_geometry', unit=256 * (n + len(retained_cuts) + 2)**2)
    S, cells, lo = math.isqrt(N), [], 2
    cuts = sorted(set(list(retained_cuts) + [target_cut]))
    while lo <= S:
        hi = min(2*lo-1, S)
        internal = [c for c in cuts if lo < c <= hi]
        boundaries = [lo] + internal + [hi+1]
        for a,b in zip(boundaries,boundaries[1:]):
            audit.charge('policy_source_cell', unit=128 * (n + 1))
            cells.append([a,b-1])
        lo *= 2
    return cells


def exclusion_mask(source, old_intervals, audit, bits):
    mask = 0
    for i,(lo,hi) in enumerate(source):
        audit.charge('policy_exclusion_mapping', len(old_intervals)+1, 128*(bits+1))
        first, last = lo + (lo % 2 == 0), hi - (hi % 2 == 0)
        if first > last:
            mask |= 1 << i
            continue
        contained = any(a <= first <= last <= b for a,b in old_intervals)
        overlaps = any(max(first, a + (a % 2 == 0)) <= min(last, b - (b % 2 == 0))
                       for a,b in old_intervals)
        assert contained or not overlaps, 'retained boundary lost inside an old candidate interval'
        if not contained:
            mask |= 1 << i
    return mask


def central_choices(state, audit):
    n, intervals = state['N'].bit_length(), state['intervals']
    M = interval_mass(intervals, audit, n)
    assert M == state['mass'] and M > max(4, n//2)
    low, high = (M+2)//3, (2*M)//3
    choices = []
    audit.active=dict(stage='central_unranking',parent=state['label'],choices=choices)
    for rank in range(low, high+1):
        offset, candidate, block = rank-1, None, None
        for i,(lo,hi) in enumerate(intervals):
            audit.charge('policy_unranking', unit=128*(n+1))
            size=(hi+1)//2-lo//2
            if offset < size:
                candidate = lo + (lo % 2 == 0) + 2*offset
                block = i
                break
            offset -= size
        assert candidate is not None
        cut=candidate+1
        audit.charge('policy_rank_partition_check', len(intervals)+1, 128*(n+1))
        left=sum(max(0,(min(hi,cut-1)+1)//2-lo//2) for lo,hi in intervals if lo < cut)
        assert left == rank and low <= M-left <= high
        choices.append(dict(rank=rank, cut=cut, candidate=candidate, interval=block,
            within_interval_rank=offset, old_requested_cut=cut in state['cuts'],
            old_source_cut=any(cut == a or cut == b+1 for a,b in state['source_cells']),
            new_odd_split=offset+1 < (intervals[block][1]+1)//2-intervals[block][0]//2))
    assert 1 <= len(choices) <= 5
    return choices


def terminal_check(state, audit):
    N, n = state['N'], state['N'].bit_length()
    assert 1 <= state['mass'] <= max(4,n//2)
    evidence=[]
    audit.active=dict(stage='terminal_divisions',N=N,intervals=state['intervals'],tests=evidence)
    for lo,hi in state['intervals']:
        first=lo+(lo%2==0)
        for candidate in range(first,hi+1,2):
            audit.charge('policy_terminal_division', unit=128*(n+1)**2)
            quotient,remainder=divmod(N,candidate)
            evidence.append(dict(candidate=candidate,quotient=quotient,remainder=remainder))
            if remainder == 0 and 1 < candidate < N:
                assert candidate*quotient==N
                return dict(verified=True,factor=candidate,cofactor=quotient,tests=evidence)
    raise AssertionError('sound terminal candidate set contained no divisor')


def refinement_check(previous, oracle, audit):
    """Whole old rows survive refinement; no pointwise truth substitutes for zeros."""
    if previous is None:
        return
    g, old = oracle['geometry'], previous['geometry']
    assert set(old['cuts']) <= set(g['cuts'])
    assert set(old['target_cuts']) <= set(g['target_cuts'])
    zero_mask=0
    for row,_,kind in oracle['baseline_rows']:
        if kind=='range_zero': zero_mask |= row
    images=[]
    for A,B in zip(old['source'],old['windows']):
        audit.charge('policy_refinement', unit=128*(g['width']+128))
        selected=[i for i,(lo,hi) in enumerate(g['source']) if A[0] <= lo <= hi <= A[1]]
        assert selected and g['source'][selected[0]][0]==A[0] and g['source'][selected[-1]][1]==A[1]
        mask=sum(1<<i for i in selected);images.append(mask)
        old_row=rectangle(g,cell_union(g,A,audit),cell_union(g,B,audit),audit)
        children=xor_selected(oracle['obligations'],mask,audit,g['width'])
        assert (old_row ^ children) & ~zero_mask == 0
    for relation in previous['relations']:
        transformed=xor_selected(images,relation['coefficients'],audit,len(g['source']))
        assert oracle['tables']['C']['values'][transformed]==relation['value']
    for i in oracle['one_hot']['C']['candidates']:
        lo,hi=g['source'][i]
        first,last=lo+(lo%2==0),hi-(hi%2==0)
        assert any(a <= first <= last <= b for a,b in previous['intervals'])


def point_cleaning(oracle, audit):
    g, candidates=oracle['geometry'],oracle['one_hot']['C']['candidates']
    for i in candidates:
        lo,hi=g['source'][i]
        if (hi+1)//2-lo//2==1:
            audit.charge('policy_point_cleaning', unit=128*(g['h']+1)**2)
            point=lo+(lo%2==0)
            assert g['N'] % point==0
            assert len(candidates)==1 and oracle['one_hot']['C']['candidate_odd_point_mass']==1


def probability_record(value):
    return dict(numerator=value.numerator,denominator=value.denominator)


def probability_value(value):
    return Fraction(value['numerator'],value['denominator'])


def state_view(state):
    """Small persistent policy state; no oracle, factor or producer certificate."""
    return {key:state[key] for key in ('label','N','depth','cuts','source_cells',
        'intervals','mass','terminal','terminal_evidence','probability','transition')}


def initial_state(N,audit):
    source=policy_source_cells(N,[],2,audit)
    intervals=[list(p) for p in source if (p[1]+1)//2-p[0]//2]
    return dict(label='N%d-public'%N,N=N,depth=-1,cuts=[],source_cells=source,
        intervals=intervals,mass=interval_mass(intervals,audit,N.bit_length()),
        last_complete=None,terminal=False,terminal_evidence=None,
        probability=probability_record(Fraction(1)),transition=None)


def transition(parent,case,result,checked,oracle,choice,index,policy,audit):
    """Route only from an acquired checked result or the previous sound set."""
    N,n=case['N'],case['N'].bit_length()
    assert parent['N']==N and case['retained_cuts']==parent['cuts']
    cuts=sorted(set(parent['cuts']+[case['target_cut']]))
    source=policy_source_cells(N,parent['cuts'],case['target_cut'],policy)
    expected_mask=exclusion_mask(source,parent['intervals'],policy,n)
    if choice is None:
        assert parent['depth']==-1 and case['target_cut']==2 and case['excluded_labels']==0
    else:
        assert case['excluded_labels']==expected_mask
        assert case['target_cut']==choice['cut']
    old_mass=interval_mass(parent['intervals'],policy,n)
    policy.charge('policy_transition_storage',unit=1048576)
    complete=result['status']=='complete'
    conditioned=None;R=False;last_complete=parent['last_complete']
    if complete:
        assert oracle is not None
        # Only actual ancestor acquisitions reach this check. API controls with
        # arbitrary supplied zero premises never become policy states.
        refinement_check(last_complete,oracle,audit)
        point_cleaning(oracle,audit)
        supplied=result['retained_semantics']['menus']['C']
        intervals=[list(p) for p in supplied['candidate_intervals']]
        assert intervals==checked['retained_semantics']['menus']['C']['intervals']
        conditioned={name:dict(mass=record['candidate_odd_point_mass'],
            candidates=list(record['candidate_indices']),
            target_determined=record['target_determined'],target_value=record['target_value'])
            for name,record in result['retained_semantics']['menus'].items()}
        R=supplied['target_determined']
        g=oracle['geometry']
        # Store only small public geometry and original-valued C relations.
        # The independent physical graph/table is not retained as a policy oracle.
        last_complete=dict(case_index=index,
            geometry={key:[list(p) if isinstance(p,list) else p for p in g[key]]
                for key in ('source','windows','cuts','target_cuts')},
            relations=[dict(coefficients=row['coefficients'],value=row['value'])
                for row in result['certificate']['menu_progress']['C']['relations']],
            intervals=[list(g['source'][i]) for i in oracle['one_hot']['C']['candidates']])
    else:
        assert result['status']=='resource_limit'
        # Repartition the unchanged odd union at the retained cut. This matters
        # for the next history's actual odd-mask-split diagnostic.
        intervals=[list(cell) for i,cell in enumerate(source) if not(expected_mask>>i&1)]
    mass=interval_mass(intervals,policy,n)
    assert 1<=mass<=old_mass
    for lo,hi in intervals:
        first,last=lo+(lo%2==0),hi-(hi%2==0)
        assert any(a<=first<=last<=b for a,b in parent['intervals'])
        assert [lo,hi] in source
    if not complete:assert mass==old_mass
    G=complete and 3*mass<=2*old_mass
    if choice is not None and R:assert G,'readable central cut did not contract'
    state=dict(label=case['label'],N=N,depth=parent['depth']+1,cuts=cuts,
        source_cells=source,intervals=intervals,mass=mass,last_complete=last_complete,
        terminal=mass<=max(4,n//2),terminal_evidence=None,
        probability=None,transition=None)
    if state['terminal']:state['terminal_evidence']=terminal_check(state,policy)
    state['transition']=dict(case_index=index,parent=parent['label'],status=result['status'],
        old_mass=old_mass,new_mass=mass,mass_ratio=probability_record(Fraction(mass,old_mass)),
        readable=R,gain=G,conditioned_menus=conditioned,
        cut_choice=choice,source_labels=len(source),
        acquired_cells=None if result.get('certificate',{}).get('geometry') is None
            else result['certificate']['geometry'].get('cells'),
        retained_cut_count=len(cuts),threshold_entered=state['terminal'],
        verified_factor=None if state['terminal_evidence'] is None else state['terminal_evidence']['factor'],
        terminal_evidence=state['terminal_evidence'])
    return state


def request(label, N, cuts, target, excluded=0, status=None, changes=None, expected_cap=None):
    return dict(label=label, N=N, retained_cuts=cuts, target_cut=target,
        excluded_labels=excluded, status=status,
        allowed_statuses=[status] if status else ['complete','resource_limit'],
        caps=dict(subject.DEFAULT_CAPS, **dict(GEOMETRY_CAPS, **(changes or {}))),
        expected_cap=expected_cap)


def fixed_controls():
    cases=[
        request('full-duplicate',899,[16,10,16,2,30],2,status='complete'),
        request('empty-duplicate',899,[16,10,16,2,30],30,status='complete'),
        request('redundant-zero',899,[14],14,1,status='complete'),
        request('all-excluded',899,[14],14,31,status='inconsistent_semiprime_premise'),
        request('invalid-container',899,{},14,status='invalid_input'),
        request('invalid-boolean',899,[True],14,status='invalid_input'),
        request('invalid-low-cut',899,[1],14,status='invalid_input'),
        request('invalid-high-target',899,[],31,status='invalid_input'),
        request('invalid-negative-mask',899,[14],14,-1,status='invalid_input'),
        request('invalid-mask-width',899,[14],14,32,status='invalid_input')]
    for label,value in (('negative',-1),('oversized',1<<65)):
        c=request('constructor-'+label,899,[],14,status='raised')
        c['caps']={'max_retained_cuts':value};cases.append(c)
    for label,cuts,key,value in (
            ('retained-count',[14],'max_retained_cuts',0),
            ('variables',[],'max_variables',0),
            ('source-prefix',[3,10],'max_source_cells',1),
            ('promise-prefix',[14],'max_rows',1)):
        cases.append(request('cap-'+label,899,cuts,14,status='resource_limit',
                             changes={key:value},expected_cap=key))
    assert len(cases)==PROTOCOL['control_calls']
    return cases


def source_bindings(io):
    found={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items():assert found[name]['sha256']==digest
    return found


def design(io):
    io['recipe_reserved_bits']=PROTOCOL['policy_arena_bits']
    io['recipe_acquisition_bit_work']+=10**9;io['bit_work']+=10**9
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('recipe_acquisition')
    return dict(schema='retained-prefix-central-declaration-v1',
        sources=source_bindings(io),
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),
        inputs=list(INPUTS), control_factors=[list(pair) for pair in FACTORS],
        controls=fixed_controls(), producer_defaults=subject.DEFAULT_CAPS,
        geometry_caps=GEOMETRY_CAPS, audit_caps=CAPS,
        packaging_caps=packaging.CAPS, framing_caps=framing.CAPS, protocol=PROTOCOL)


def require_ready():
    if not READY:raise RuntimeError('source-only draft: protocol not yet enabled')


def prepare():
    require_ready()
    directory=RESULTS/(PREFIX+'preparation-artifacts')
    failure=RESULTS/(PREFIX+'preparation-failure.json')
    if any(p.exists() for p in (PREP,directory,failure)):
        raise FileExistsError('fresh preparation destinations required')
    io,audit,archive,checks=Counter(),Audit(),None,[]
    try:
        audit.reserve(PROTOCOL['policy_arena_bits'])
        sample=dict(finite_seconds=0.125,integer=1<<8191,
            records=[dict(index=i,payload='q'*100) for i in range(1024)],
            proofs=[dict(left=i,right=i+1) for i in range(2000)],
            factors=[list(pair) for pair in FACTORS])
        archive=packaging.Archive(directory,io);progress={}
        framing.archive_result(archive,0,sample,audit,progress)
        manifest=archive.finish();records=[]
        assert len(manifest['chunks'])==1
        for chunk in manifest['chunks']:
            path=ROOT/chunk['path']
            assert packaging.binding(path,io)['sha256']==chunk['sha256']
            audit.reserve(64*chunk['raw_bytes']+1048576)
            with gzip.open(path,'rb') as stream:raw=stream.read(chunk['raw_bytes']+1)
            assert len(raw)==chunk['raw_bytes']
            for line in raw.splitlines():
                row=framing.decode_record(line,audit)
                if row['schema']=='prefix-alignment-shard-v2':records.append(row)
        assert any(r['kind']=='slice' for r in records)
        assert framing.restore_shards(records,audit)==sample
        checks.append('structural-shards-roundtrip')
        for value in (float('nan'),float('inf'),-float('inf')):
            try:packaging.encode(dict(value=value),io,1024)
            except ValueError:checks.append('nonfinite-rejected')
            else:raise AssertionError('nonfinite accepted')
        for value,limit,label in ((1<<16384,1024,'integer-cap-rejected'),('x'*128,16,'byte-cap-rejected')):
            try:packaging.encode(dict(value=value),io,limit)
            except packaging.Limit:checks.append(label)
            else:raise AssertionError('metadata cap missed')
        output=dict(schema='retained-prefix-central-preparation-v1',checks=checks,
            producer_calls=0,arithmetic_reference_calls=0,sources=source_bindings(io),
            archive=manifest,metadata_audit=dict(audit),packaging_work=dict(io))
        bound=packaging.write_json(PREP,output,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),metadata_audit=dict(audit))))
    except Exception as error:
        retained=framing.archive_prefix(archive);close_error=None
        if archive is not None:
            try:retained=archive.finish()
            except Exception as extra:close_error=repr(extra)[:2048]
        fio=Counter()
        try:
            packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
                producer_calls=0,arithmetic_reference_calls=0,archive=retained,
                close_error=close_error,audit=dict(audit),packaging_work=dict(io),no_retry=True),fio,failure=True)
        finally:print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def declare():
    require_ready()
    failure=RESULTS/(PREFIX+'declaration-failure.json')
    if DECL.exists() or failure.exists():raise FileExistsError('fresh declaration required')
    io,loading=Counter(),Audit()
    try:
        if (RESULTS/(PREFIX+'preparation-failure.json')).exists():raise ValueError('preparation failure exists')
        spec=design(io)
        prep=packaging.load(PREP,loading,PROTOCOL['max_decode_bytes'])
        assert prep['sources']==spec['sources'] and len(prep['checks'])==6
        assert prep['producer_calls']==prep['arithmetic_reference_calls']==0
        for chunk in prep['archive']['chunks']:
            found=packaging.binding(ROOT/chunk['path'],io)
            assert all(found[k]==chunk[k] for k in ('path','bytes','sha256'))
        encoded=packaging.encode(spec,io,packaging.CAPS['max_metadata_bytes'])
        assert framing.decode_record(encoded,loading)==spec
        bound=packaging.write_json(DECL,spec,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),loading_work=dict(loading))))
    except Exception as error:
        fio=Counter()
        try:
            packaging.write_json(failure,dict(error=repr(error)[:4096],packaging_work=dict(io),
                loading_work=dict(loading),producer_calls=0,arithmetic_reference_calls=0,
                partial_declaration=DECL.exists(),no_retry=True),fio,failure=True)
        finally:print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


class PhaseArchive(packaging.Archive):
    """Per-case frozen writer, with a prepaid whole-phase byte guard."""
    def __init__(self, directory, ledger, driver):
        self.driver=driver
        super().__init__(directory,ledger)

    def emit(self,value):
        # The additional complete preflight is charged. It checks the global
        # byte ceiling BEFORE the frozen writer emits this record.
        raw=packaging.encode(value,self.ledger,packaging.CAPS['max_record_bytes'])
        if self.driver.closed_archive_bytes+self.total+len(raw)>PROTOCOL['max_total_archive_bytes']:
            raise packaging.Limit('whole_phase_archive_bytes')
        self.driver.check_packaging()
        super().emit(value)
        self.driver.check_packaging()


class Driver:
    def __init__(self,phase):
        self.phase=phase;self.stem=RESULTS/(PREFIX+phase)
        suffixes=('.json','-progress.json','-progress.json.pending','-failure.json',
                  '-failed-summary.json','-artifacts','-failure-artifacts')
        if any(Path(str(self.stem)+s).exists() for s in suffixes):
            raise FileExistsError('all phase destinations must be fresh')
        self.io,self.loading=Counter(),Audit()
        self.audit,self.policy,self.shards=Audit(),Audit(),Audit()
        self.case_io=Counter();self.closed_case_io=Counter();self.closed_archive_bytes=0
        self.archive=None;self.current_result=None;self.current_case=None
        self.current_index=-1;self.entered=False;self.acquired=False;self.shard_progress={}
        self.stage='declaration';self.pending=None;self.started=time.perf_counter()
        self.summary=dict(schema='retained-prefix-central-controls-v1',phase=phase,calls=0,
            completed_checks=0,statuses=Counter(),producer_work=Counter(),primitive_work=Counter(),
            parent_entry_work=Counter(),outcomes=[],histories=[],all_passed=False)

    def clock(self):
        if time.perf_counter()-self.started>PROTOCOL['phase_seconds']:
            raise packaging.Limit('phase_seconds')

    def check_packaging(self):
        if sum(c['bit_work'] for c in (self.io,self.closed_case_io,self.case_io))>PROTOCOL['max_total_packaging_bit_work']:
            raise packaging.Limit('whole_phase_packaging_bit_work')
        if sum(c['json_objects'] for c in (self.io,self.closed_case_io,self.case_io))>PROTOCOL['max_total_json_objects']:
            raise packaging.Limit('whole_phase_json_objects')

    def start(self):
        if (RESULTS/(PREFIX+'declaration-failure.json')).exists():raise ValueError('declaration failure exists')
        spec=packaging.load(DECL,self.loading,PROTOCOL['max_decode_bytes'])
        assert spec==design(self.io)
        self.summary['declaration']=packaging.binding(DECL,self.io)
        if self.phase=='main':
            if (RESULTS/(PREFIX+'controls-failure.json')).exists():raise ValueError('controls failure exists')
            path=RESULTS/(PREFIX+'controls.json')
            prior=packaging.load(path,self.loading,PROTOCOL['max_decode_bytes'])
            assert prior['all_passed'] and prior['calls']==PROTOCOL['control_calls']
            assert prior['declaration']==self.summary['declaration']
            for outcome in prior['outcomes']:
                for chunk in outcome['archive']['chunks']:
                    found=packaging.binding(ROOT/chunk['path'],self.io)
                    assert all(found[k]==chunk[k] for k in ('path','bytes','sha256'))
            self.summary['accepted_controls']=packaging.binding(path,self.io)
        self.policy.reserve(PROTOCOL['policy_arena_bits'])
        self.audit.reserve(PROTOCOL['summary_arena_bits'])
        self.audit_floor=self.audit['live_bits']
        self.directory=Path(str(self.stem)+'-artifacts');self.directory.mkdir()
        return spec

    def call(self,case,parent=None,choice=None,probability=Fraction(1)):
        maximum=PROTOCOL['control_calls'] if self.phase=='controls' else PROTOCOL['main_calls_at_most']
        assert self.summary['calls']<maximum
        self.current_case=case;self.current_result=None;self.entered=False;self.acquired=False
        self.current_index=self.summary['calls'];self.shard_progress={};self.case_io=Counter()
        self.stage='case_header';self.clock()
        self.archive=PhaseArchive(self.directory/('case-%04d'%self.current_index),self.case_io,self)
        self.archive.emit(dict(schema='retained-prefix-case-v1',index=self.current_index,
            case=case,parent=None if parent is None else parent['label'],choice=choice,
            probability=probability_record(probability)))
        self.policy.charge('invocation_entry_prepaid',unit=PROTOCOL['per_entry_allowance'])
        self.summary['parent_entry_work']['entered_allowances']+=1
        self.summary['parent_entry_work']['selected_bit_work']+=PROTOCOL['per_entry_allowance']
        self.stage='producer';self.entered=True;self.summary['calls']+=1
        tick=time.perf_counter()
        try:
            result=subject.readout_retained_prefix(case['N'],case['retained_cuts'],case['target_cut'],
                excluded_labels=case['excluded_labels'],caps=case['caps'])
        except ValueError as error:
            if case['status']!='raised':raise
            result=dict(status='raised',exception='ValueError',reason=str(error),work={})
        seconds=time.perf_counter()-tick;self.current_result=result
        for key,value in result['work'].items():
            if key in ('live_payload_bits','peak_payload_bits','certificate_bits'):
                self.summary['producer_work'][key]=max(self.summary['producer_work'][key],value)
            else:self.summary['producer_work'][key]+=value
        for key,value in result.get('primitive_work',{}).items():
            if key=='max_integer_bits':self.summary['primitive_work'][key]=max(self.summary['primitive_work'][key],value)
            else:self.summary['primitive_work'][key]+=value
        self.stage='archive_acquired';before_shards=self.shards['bit_work']
        locator=framing.archive_result(self.archive,self.current_index,result,self.shards,self.shard_progress)
        self.acquired=True;self.clock()
        if (self.summary['producer_work']['charged_bit_work']+
                self.summary['producer_work']['diagnostic_prepaid_bit_work']>PROTOCOL['max_total_producer_bit_work']):
            raise packaging.Limit('whole_phase_producer_bit_work')
        assert result['status'] in case['allowed_statuses'],'unexpected producer outcome'
        self.stage='independent_reference';self.audit.active=dict(case=case['label'],stage=self.stage)
        before_audit=self.audit['bit_work'];before_policy=self.policy['bit_work']
        cert=result.get('certificate',{})
        g=cert.get('geometry');oracle=None
        if g is not None and g['state']=='complete':
            oracle=literal_oracle(case,FACTORS[INPUTS.index(case['N'])],self.audit)
        checked=replay_producer(case,result,oracle,self.audit)
        self.clock();next_state=None
        if parent is not None:
            self.stage='policy_transition'
            next_state=transition(parent,case,result,checked,oracle,choice,self.current_index,self.policy,self.audit)
            next_state['probability']=probability_record(probability)
        outcome=dict(label=case['label'],status=result['status'],reason=result.get('reason'),
            producer_seconds=seconds,checked=checked,acquired=locator,
            probability=probability_record(probability),
            reference_bit_work=self.audit['bit_work']-before_audit,
            transition_bit_work=self.policy['bit_work']-before_policy,
            shard_bit_work=self.shards['bit_work']-before_shards,
            producer_selected_bit_work=result['work'].get('charged_bit_work',0)+result['work'].get('diagnostic_prepaid_bit_work',0),
            transition=None if next_state is None else next_state['transition'])
        self.stage='archive_checked'
        self.archive.emit(dict(schema='retained-prefix-checked-v1',index=self.current_index,
            outcome=outcome,audit_work=dict(self.audit),policy_work=dict(self.policy),shard_work=dict(self.shards)))
        manifest=self.archive.finish();self.check_packaging()
        self.closed_archive_bytes+=manifest['raw_bytes'];outcome['archive']=manifest
        outcome['case_packaging']=dict(self.case_io)
        self.closed_case_io.update(self.case_io);self.case_io=Counter()
        self.summary['statuses'][result['status']]+=1;self.summary['completed_checks']+=1
        self.summary['outcomes'].append(outcome)
        oracle=None
        self.audit['live_bits']=self.audit_floor
        self.archive=None;self.current_result=None;self.acquired=False
        self.stage='case_complete';self.clock()
        if self.summary['completed_checks']%4==0:
            self.progress()
        return next_state,outcome

    def progress(self):
        self.snapshot()
        packaging.write_json(Path(str(self.stem)+'-progress.json'),self.summary,self.io,replace=True)
        self.check_packaging()
        print(json.dumps(dict(calls=self.summary['calls'],completed=self.summary['completed_checks'],stage=self.stage)),flush=True)

    def snapshot(self):
        self.summary.update(audit_work=dict(self.audit),policy_work=dict(self.policy),
            shard_work=dict(self.shards),loading_work=dict(self.loading),
            metadata_packaging=dict(self.io),case_packaging=dict(self.closed_case_io),
            raw_archive_bytes=self.closed_archive_bytes,pending=self.pending)
        self.summary['policy_active']=self.policy.active

    def finish(self):
        assert self.summary['calls']==self.summary['completed_checks']
        self.stage='finalization';self.pending=None;self.policy.active=None;self.clock();self.snapshot()
        self.summary.update(all_passed=True,seconds=time.perf_counter()-self.started)
        bound=packaging.write_json(Path(str(self.stem)+'.json'),self.summary,self.io)
        self.check_packaging()
        print(json.dumps(dict(binding=bound,closing_metadata_packaging=dict(self.io),
            closing_case_packaging=dict(self.closed_case_io),closing_loading=dict(self.loading),
            closing_policy=dict(self.policy),closing_shards=dict(self.shards))))

    def fail(self,error):
        self.summary['all_passed']=False
        retained=framing.archive_prefix(self.archive);close_error=None
        if self.archive is not None:
            try:retained=self.archive.finish()
            except Exception as extra:close_error=repr(extra)[:2048];retained=framing.archive_prefix(self.archive)
        emergency=None;emergency_manifest=None;emergency_error=None;emergency_io=Counter();emergency_audit=Audit()
        if self.current_result is not None and (not self.acquired or close_error is not None):
            try:
                emergency=packaging.Archive(Path(str(self.stem)+'-failure-artifacts'),emergency_io)
                prefix={}
                for row in framing.shard_records(self.current_result,self.current_index,emergency_audit,prefix):
                    emergency.emit(row)
                    if emergency_io['bit_work']>packaging.CAPS['max_failure_packaging_bit_work']:
                        raise packaging.Limit('emergency_archive_work')
                emergency.emit(dict(schema='prefix-alignment-acquired-footer-v2',case_index=self.current_index,
                    node_records=prefix['nodes'],acquired_complete=True))
                emergency_manifest=emergency.finish()
                if emergency_io['bit_work']>packaging.CAPS['max_failure_packaging_bit_work']:
                    raise packaging.Limit('emergency_archive_work')
            except Exception as extra:
                emergency_error=repr(extra)[:2048]
                if emergency is not None:
                    try:emergency_manifest=emergency.finish()
                    except Exception as extra:emergency_error+='; close: '+repr(extra)[:1024];emergency_manifest=framing.archive_prefix(emergency)
        self.snapshot()
        capsule=dict(stage=self.stage,error=repr(error)[:4096],case=self.current_case,
            case_index=self.current_index,call_entered=self.entered,acquired_footer_emitted=self.acquired,
            retained_archive=retained,archive_close_error=close_error,
            emergency_archive=emergency_manifest,emergency_error=emergency_error,
            emergency_packaging=dict(emergency_io),emergency_shards=dict(emergency_audit),
            active_case_packaging=dict(self.case_io),shard_prefix=self.shard_progress,
            audit_active=self.audit.active,summary=self.summary,no_retry=True)
        final=Path(str(self.stem)+'.json')
        if final.exists():
            failed=Path(str(self.stem)+'-failed-summary.json')
            try:final.rename(failed);capsule['failed_summary_path']=str(failed.relative_to(ROOT))
            except OSError as extra:capsule['invalid_summary_path']=str(final.relative_to(ROOT));capsule['rename_error']=repr(extra)[:1024]
        fio=Counter()
        try:packaging.write_json(Path(str(self.stem)+'-failure.json'),capsule,fio,failure=True)
        except Exception as extra:print(json.dumps(dict(failure_capsule_error=repr(extra)[:2048],retained_archive=retained,emergency_archive=emergency_manifest)))
        finally:print(json.dumps(dict(failure_capsule_packaging=dict(fio),emergency_packaging=dict(emergency_io),
            active_case_packaging=dict(self.case_io),closed_case_packaging=dict(self.closed_case_io),metadata_packaging=dict(self.io))))


def run_controls(driver):
    cases=fixed_controls()
    for i,case in enumerate(cases):
        driver.pending=dict(stage='controls',pending_cases_including_active=cases[i:])
        driver.call(case)
    assert driver.summary['calls']==PROTOCOL['control_calls']


def expand_history(driver,parent):
    """Every child uses the same checked parent, never a previous sibling."""
    before=driver.policy['bit_work']
    choices=central_choices(parent,driver.policy)
    setup=driver.policy['bit_work']-before
    history=dict(parent=state_view(parent),rank_count=len(choices),choices=choices,
        rank_setup_bit_work=setup,children=[],complete=False)
    driver.summary['histories'].append(history)
    children=[];count=len(choices)
    for j,choice in enumerate(choices):
        driver.pending.update(active_history=parent['label'],pending_ranks_including_active=choices[j:])
        before=driver.policy['bit_work']
        source=policy_source_cells(parent['N'],parent['cuts'],choice['cut'],driver.policy)
        excluded=exclusion_mask(source,parent['intervals'],driver.policy,parent['N'].bit_length())
        case=request(parent['label']+'/r%d'%choice['rank'],parent['N'],list(parent['cuts']),
            choice['cut'],excluded)
        acquisition=driver.policy['bit_work']-before
        probability=probability_value(parent['probability'])/count
        child,outcome=driver.call(case,parent,choice,probability)
        children.append(child)
        # These are conditional costs of rebuilding this child. Rank-set setup
        # is shared metadata acquisition and is reported separately, not free.
        costs=dict(producer=outcome['producer_selected_bit_work'],
            reference=outcome['reference_bit_work'],policy=acquisition+outcome['transition_bit_work']+
                PROTOCOL['per_entry_allowance'],shards=outcome['shard_bit_work'],
            case_packaging=outcome['case_packaging']['bit_work'])
        costs['sum_selected']=sum(costs.values())
        history['children'].append(dict(state=state_view(child),case_index=child['transition']['case_index'],
            conditional_probability=probability_record(Fraction(1,count)),
            path_probability=child['probability'],costs=costs))
    means={}
    for key in ('producer','reference','policy','shards','case_packaging','sum_selected'):
        means[key]=probability_record(Fraction(sum(c['costs'][key] for c in history['children']),count))
    ratios=sum((Fraction(c['state']['mass'],parent['mass']) for c in history['children']),Fraction(0))/count
    history.update(complete=True,conditional_mean_costs=means,
        mean_mass_ratio=probability_record(ratios),
        readable_probability=probability_record(Fraction(sum(c['state']['transition']['readable'] for c in history['children']),count)),
        gain_probability=probability_record(Fraction(sum(c['state']['transition']['gain'] for c in history['children']),count)),
        terminal_probability=probability_record(Fraction(sum(c['state']['terminal'] for c in history['children']),count)))
    assert sum((probability_value(c['conditional_probability']) for c in history['children']),Fraction(0))==1
    return children


def run_main(driver):
    initials=[];first_children=[];leaves=[]
    # Public state containers fit the prepaid policy arena; the entire oracle
    # remains in the separate audit arena and is released after each case.
    driver.summary['initial_states']=[]
    for i,N in enumerate(INPUTS):
        driver.pending=dict(stage='initial',pending_inputs_including_active=list(INPUTS[i:]),
            later_rule='all nonterminal first ranks; N899 nonterminal second ranks')
        parent=initial_state(N,driver.policy)
        case=request('N%d-initial'%N,N,[],2)
        state,_=driver.call(case,parent)
        initials.append(state);driver.summary['initial_states'].append(state_view(state))
    first_calls=0
    for i,state in enumerate(initials):
        driver.pending=dict(stage='first_ranks',remaining_parents=[state_view(s) for s in initials[i:]],
            later_rule='all nonterminal N899 first children expand one more rank level')
        if state['terminal']:
            leaves.append(state);continue
        children=expand_history(driver,state)
        first_calls+=len(children);first_children.extend(children)
        if state['N']!=PROTOCOL['second_rank_input']:
            leaves.extend(children)
    assert first_calls<=PROTOCOL['first_rank_calls_at_most']
    second_parents=[s for s in first_children if s['N']==PROTOCOL['second_rank_input']]
    second_calls=0
    for i,state in enumerate(second_parents):
        driver.pending=dict(stage='second_ranks',remaining_parents=[state_view(s) for s in second_parents[i:]],
            later_rule='stop after this rank level; unfinished branches are horizon stops')
        if state['terminal']:
            leaves.append(state);continue
        children=expand_history(driver,state)
        second_calls+=len(children);leaves.extend(children)
    assert second_calls<=PROTOCOL['second_rank_calls_at_most']
    assert driver.summary['calls']==len(INPUTS)+first_calls+second_calls
    driver.summary['tree_counts']=dict(initial=len(INPUTS),first_rank_calls=first_calls,
        second_rank_calls=second_calls,total_main_calls=driver.summary['calls'])
    driver.summary['leaves']=[dict(state=state_view(s),
        stop='verified_terminal' if s['terminal'] else 'declared_horizon') for s in leaves]
    distributions=[]
    for N in INPUTS:
        selected=[s for s in leaves if s['N']==N]
        total=sum((probability_value(s['probability']) for s in selected),Fraction(0))
        assert total==1
        terminal=sum((probability_value(s['probability']) for s in selected if s['terminal']),Fraction(0))
        mean=sum((probability_value(s['probability'])*s['mass'] for s in selected),Fraction(0))
        distributions.append(dict(N=N,total_probability=probability_record(total),
            verified_terminal_probability=probability_record(terminal),
            horizon_probability=probability_record(1-terminal),mean_leaf_mass=probability_record(mean)))
    driver.summary['leaf_distributions']=distributions


def run(phase):
    require_ready()
    driver=Driver(phase)
    try:
        driver.start()
        if phase=='controls':run_controls(driver)
        else:
            assert phase=='main';run_main(driver)
        driver.finish()
    except BaseException as error:
        driver.fail(error)
        raise


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=('prepare','declare','controls','main'))
    args=parser.parse_args()
    if args.command=='prepare':prepare()
    elif args.command=='declare':declare()
    else:run(args.command)
