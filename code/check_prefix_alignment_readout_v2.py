"""Version 2 independent controls; immutable v1 stopped before arithmetic.

The literal oracle enumerates all odd scales, not the producer catalogue.
The explicit CLI gates arithmetic on a separately reviewed declaration;
source availability is not authorization to invoke a numerical phase.
Importing this module performs no producer/helper/reference/driver calls.
"""
import argparse
from collections import Counter
import gzip
import json
import math
from pathlib import Path
import time

import check_root_lift_packets as packaging
import check_sparse_copy_intersection as sparse_reference
import prefix_alignment_readout as subject


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
PREP = RESULTS / 'prefix-alignment-readout-v2-preparation.json'
DECL = RESULTS / 'prefix-alignment-readout-v2-declaration.json'
READY = True  # Explicit CLI only; reviewed declaration is required for arithmetic.
COUNTS = dict(small=37, regular=12, invalid_inputs=4, constructor_rejections=3,
              active_zero_caps=15, late_caps=3, large=2)
INPUTS = (145, 155, 161, 185, 187, 203, 205, 209, 217, 221, 247, 253)
FACTORS = ((5, 29), (5, 31), (7, 23), (5, 37), (11, 17), (7, 29),
           (5, 41), (11, 19), (7, 31), (13, 17), (13, 19), (11, 23))
CAPS = dict(max_reference_operations=10**9, max_audit_bit_work=10**19,
    max_payload_bits=4000000000, max_integer_bits=16384,
    max_decode_bytes=8388608, max_literal_bits=8, max_literal_cells=12,
    max_target_labels=4, max_phase_seconds=3600,
    max_summed_producer_bit_work=10**20, recipe_acquisition_bit_work=10**9,
    recipe_payload_bits=64000000, subtree_bytes=131072,
    max_shard_nodes=1000000, max_shard_depth=48, max_shard_key_chars=128,
    max_shard_dictionary_keys=512, shard_list_slice=32, summary_payload_bits=64000000,
    invocation_entry_prepaid_bit_work=1048576)
WIDE_GEOMETRY_CAPS = dict(max_cells=16384, max_variables=0,
    max_certificate_bits=4000000000, max_payload_bits=4000000000)
SOURCES = ('prefix_alignment_readout.py', 'check_prefix_alignment_readout_v2.py',
    'sparse_copy_intersection.py', 'check_sparse_copy_intersection.py', 'check_root_lift_packets.py',
    'root_lift_packets.py', 'inverse_involution_parity.py')
SPECS = ('prefix-alignment-readout-implementation-plan.md',
    'actual-prefix-alignment-checker-v2-plan.md', 'actual-prefix-alignment-checker-plan.md')
FROZEN = {
    'prefix_alignment_readout.py':
    '32f9b29240bfc58a9fa1ba8224bd0c8b897711c7b87ebfbb895ff07eeda06994',
    'check_sparse_copy_intersection.py':
    'cdd2363a30b5de1e1bbc8c6fade00ca45f46170210537de8b6b3ed79837b340b',
    'sparse_copy_intersection.py':
    '47b1a891bc59e43743334a14efd7b3dd4db27ad4d37e2d7863347752f144e5ec',
    'check_root_lift_packets.py':
    '3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py':
    '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py':
    '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
FIXTURES = {
    'code/fixtures/orders-inputs.json':
    '8272fd5ec84c4cfc96b850a6b55d43dad72ee83e095aa6c2ed571fc9abf52af2',
    'code/results/prefix-parity-reduction-checks.json':
    '8fdefd9d360619b40f16f18a0e34d45dafc7cc16e914a7c07dd237daf0d737fc'}
V1_EVIDENCE = {
    'code/check_prefix_alignment_readout.py':
    'b10166a6cdbf5da5617964f014b7859b947d4f3e7914b2e205345b1c0064c0de',
    'notes/actual-prefix-alignment-checker-plan.md':
    '8a8fbfa321669406a199e5ecdb9fdcb2ba89d46ee20a3d9810802a2b84d8cfbb',
    'code/results/prefix-alignment-readout-preparation.json':
    '1b4d45cb83f3484717ea2fb7494196200f6a1516afe05ddd17e30f4a2853fde1',
    'code/results/prefix-alignment-readout-preparation-artifacts/part-0000.jsonl.gz':
    '959f55ac44368b860eef82861d4abce3f4db9cf043661aa046dc4fa9f2b78f11',
    'code/results/prefix-alignment-readout-declaration.json':
    '68414858b391c3ce47ae2af407d2062ee3919349274edde852269c69c18ca81b',
    'code/results/prefix-alignment-readout-small-failure.json':
    'd16020c319290a03fde377652d10b4beec97c5af962a2a4ffe03b35a1b6f9b39',
    'code/results/prefix-alignment-readout-closing-ledgers.json':
    '56c4710c6413779dd00a4cdf4ca7668368b1ccc56b4a9486413beb5474c6c7a2'}
POLICY = dict(retries=0, cap_increases=0, small_regular_calls=12,
    wide_geometry_calls=2, small_total_calls=37,
    stopping='unexpected status, audit, wall or packaging failure stops suffix',
    large_gate='bound successful small summary and no small failure capsule',
    archive='structural subtree records, unique paths, complete case footer',
    max_record_bytes=2097152,
    scope='actual first-upper A/B/C relation/value spaces; wide geometry caps only')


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


def geometry(N, audit, literal=True):
    """Independent endpoint construction; no producer geometry is imported."""
    assert type(N) is int and N >= 15 and N % 2 == 1
    h = N.bit_length()
    if literal:
        assert h <= CAPS['max_literal_bits']
    audit.reserve(64 * (h + 1) * (h + 256))
    audit.charge('geometry_setup', unit=128 * (h + 1)**2)
    K, P, S = 1 << h, 1 << (h - 1), math.isqrt(N)
    assert S * S <= N < (S + 1) * (S + 1)
    cut = (S + 2) // 2 + 1
    source = []
    for exponent in range(1, S.bit_length()):
        audit.charge('source_geometry', unit=64 * (h + 1)**2)
        lo, hi = 1 << exponent, min(S, (1 << (exponent + 1)) - 1)
        if lo >= cut or hi < cut:
            source.append([lo, hi])
        else:
            source.extend(([lo, cut - 1], [cut, hi]))
    windows = []
    for lo, hi in source:
        audit.charge('cofactor_geometry', unit=128 * (h + 1)**2)
        windows.append([(N - 1) // hi + 1, N // lo])
    audit.charge('target_geometry', unit=128 * (h + 1)**2)
    blo, bhi = (N - 1) // S + 1, N // 2
    endpoints = [blo, bhi + 1]
    for lo, hi in windows:
        endpoints.extend((lo, hi + 1))
    audit.charge('endpoint_sort', unit=128 * (len(endpoints) + 1)**2 * (h + 1))
    endpoints = sorted(set(endpoints))
    target = [[lo, stop - 1] for lo, stop in zip(endpoints, endpoints[1:])
              if blo <= lo < stop <= bhi + 1]
    # Empty windows contribute their cuts even when no target interval remains.
    cuts = [0, P] + [x // 2 for x in endpoints]
    for lo, hi in source:
        cuts.extend((lo // 2, (hi + 1) // 2))
    audit.charge('full_partition_sort', unit=128 * (len(cuts) + 1)**2 * (h + 1))
    cuts = sorted(set(cuts))
    assert cuts[0] == 0 and cuts[-1] == P
    E = len(cuts) - 1
    if literal:
        assert E <= CAPS['max_literal_cells']
        assert len(source) <= CAPS['max_target_labels']
    atoms = list(zip(cuts, cuts[1:]))
    points = [i for i, (lo, stop) in enumerate(atoms) if stop - lo == 1]
    return dict(N=N, h=h, K=K, P=P, S=S, cut=cut, source=source,
        windows=windows, target=target, target_cuts=endpoints,
        cuts=cuts, atoms=atoms, E=E, width=E * E, point_cells=points,
        upper=[[cut, S], [(N - 1) // S + 1, N // cut]])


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
    upper = rectangle(g, cell_union(g, g['upper'][0], audit),
                      cell_union(g, g['upper'][1], audit), audit)
    incidence = sum(1 << i for i, (lo, _) in enumerate(g['source']) if lo >= g['cut'])
    difference = upper ^ xor_selected(obligations, incidence, audit, g['width'])
    assert difference & ~original_zeros == 0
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


def literal_oracle(N, factors, audit):
    """All-unit component menu; factors are control-only, never producer input."""
    p, q = factors
    audit.charge('fixture_promise', unit=4096)
    assert p != q and p * q == N and p % 2 == q % 2 == 1
    for prime in factors:
        for trial in range(2, prime):
            audit.charge('fixture_trial_division', unit=4096)
            assert prime % trial != 0
    g = geometry(N, audit)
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


def subtree_bound(value, audit, limit, depth=0):
    """Conservative JSON bound; None asks for structural subdivision."""
    if depth > CAPS['max_shard_depth']:
        raise packaging.Limit('shard_depth')
    audit.charge('shard_preflight_nodes', unit=256)
    if value is None or type(value) is bool:
        return 5
    if type(value) is int:
        audit.charge('shard_integer_width', unit=value.bit_length() + 128)
        if value.bit_length() > CAPS['max_integer_bits']:
            raise packaging.Limit('shard_integer_bits')
        return 4 + (value.bit_length() + 2) // 3
    if type(value) is float:
        if not math.isfinite(value):
            raise ValueError('nonfinite shard value')
        return 64
    if type(value) is str:
        size = 12 * len(value) + 2
        if size > CAPS['subtree_bytes']:
            raise packaging.Limit('indivisible_shard_string')
        return size if size <= limit else None
    if type(value) not in (dict, list, tuple):
        raise ValueError('unsupported shard object')
    if type(value) is dict and len(value) > CAPS['max_shard_dictionary_keys']:
        raise packaging.Limit('shard_dictionary_keys')
    if len(value) > packaging.CAPS['max_json_container']:
        # A larger list is represented by its length and indexed child records.
        if type(value) is dict:
            raise packaging.Limit('shard_dictionary_keys')
        return None
    size = 2
    items = value.items() if type(value) is dict else ((None, x) for x in value)
    for key, child in items:
        if key is not None:
            if type(key) is not str or len(key) > CAPS['max_shard_key_chars']:
                raise ValueError('bounded string shard keys required')
            size += 12 * len(key) + 3
        child_size = subtree_bound(child, audit, max(0, limit - size), depth + 1)
        if child_size is None or size + child_size + 1 > limit:
            return None
        size += child_size + 1
    return size


def shard_records(value, index, audit, progress):
    """Unique-path tree records, bounded before encoding; no giant case line."""
    progress.update(nodes=0, completed=False, pending_path=[])
    # Recursive generators retain at most one path/iterator per bounded level,
    # rather than allocating a list of every child of a large result array.
    def visit(path, item):
        if len(path) > CAPS['max_shard_depth']:
            raise packaging.Limit('shard_depth')
        progress['pending_path'] = path
        if progress['nodes'] >= CAPS['max_shard_nodes']:
            raise packaging.Limit('shard_nodes')
        size = subtree_bound(item, audit, CAPS['subtree_bytes'])
        record = dict(schema='prefix-alignment-shard-v2', case_index=index,
                      node=progress['nodes'], path=path)
        if size is not None:
            record.update(kind='value', value=item)
        else:
            if type(item) is dict:
                audit.charge('shard_dictionary_keys', len(item) + 1, 2048)
                keys = list(item)
                record.update(kind='dict', keys=keys)
            else:
                record.update(kind='list', length=len(item))
        progress['nodes'] += 1
        yield record
        if size is None:
            if type(item) is dict:
                for key, child in item.items():
                    audit.charge('shard_child_paths', unit=2048 * (len(path) + 2))
                    yield from visit(path + [key], child)
            else:
                for start in range(0, len(item), CAPS['shard_list_slice']):
                    stop = min(len(item), start + CAPS['shard_list_slice'])
                    audit.charge('shard_slice_setup', stop - start + 1,
                                 2048 * (len(path) + 2))
                    values = item[start:stop]
                    if subtree_bound(values, audit, CAPS['subtree_bytes']) is not None:
                        if progress['nodes'] >= CAPS['max_shard_nodes']:
                            raise packaging.Limit('shard_nodes')
                        progress['pending_path'] = path + [start]
                        record = dict(schema='prefix-alignment-shard-v2', case_index=index,
                            node=progress['nodes'], path=path, kind='slice', start=start, values=values)
                        progress['nodes'] += 1
                        yield record
                    else:
                        for key in range(start, stop):
                            audit.charge('shard_child_paths', unit=2048 * (len(path) + 2))
                            yield from visit(path + [key], item[key])
    audit.reserve(262144 * (CAPS['max_shard_depth'] + 1))
    try:
        yield from visit([], value)
    finally:
        audit.release(262144 * (CAPS['max_shard_depth'] + 1))
    progress.update(completed=True, pending_path=None)


def source_bindings(io):
    found = {name: packaging.binding(ROOT / 'code' / name, io) for name in SOURCES}
    for name, expected in FROZEN.items():
        assert found[name]['sha256'] == expected
    return found


def metadata_design(io, loading):
    """Bind saved certification; never recompute a prime/factor certificate."""
    if not READY:
        raise RuntimeError('unreviewed source-only protocol')
    io['recipe_reserved_bits'] = CAPS['recipe_payload_bits']
    io['recipe_acquisition_bit_work'] += CAPS['recipe_acquisition_bit_work']
    io['bit_work'] += CAPS['recipe_acquisition_bit_work']
    if io['bit_work'] > packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('recipe_acquisition')
    fixtures = {name: packaging.binding(ROOT / name, io) for name in FIXTURES}
    for name, expected in FIXTURES.items():
        assert fixtures[name]['sha256'] == expected
    inputs = packaging.load(ROOT / 'code/fixtures/orders-inputs.json', loading, CAPS['max_decode_bytes'])
    record = packaging.load(ROOT / 'code/results/prefix-parity-reduction-checks.json',
                            loading, CAPS['max_decode_bytes'])
    assert inputs['schema'] == 'orders-inputs-v1' and record['all_passed']
    assert record['fixture']['sha256'] == FIXTURES['code/fixtures/orders-inputs.json']
    certificates = record['fixture']['supplied_prime_certificates']
    assert certificates['certificates'] == 8 and certificates['modular_power_checks'] == 12
    assert all(x['certificate_checked'] for x in certificates['records'])
    assert [m['bits'] for m in inputs['models']] == [2048, 4096]
    saved = {x['bits']: x['N'] for x in record['large_oracle_simulations']}
    for model in inputs['models']:
        assert model['N'].bit_length() == model['bits'] and saved[model['bits']] == model['N']
    calls = recipes(inputs['models'])
    previous = {name: packaging.binding(ROOT / name, io) for name in V1_EVIDENCE}
    for name, expected in V1_EVIDENCE.items():
        assert previous[name]['sha256'] == expected
    return dict(schema='prefix-alignment-readout-declaration-v2',
        sources=source_bindings(io),
        specifications={name: packaging.binding(ROOT / 'notes' / name, io) for name in SPECS},
        preparation=packaging.binding(PREP, io), fixtures=fixtures, superseded_v1=previous,
        saved_certification=dict(checked_certificates=8, modular_power_checks=12,
            replayed_now=False), calls=calls, counts=COUNTS,
        control_factors=[list(pair) for pair in FACTORS], producer_caps=subject.DEFAULT_CAPS,
        checker_caps=CAPS, wide_geometry_caps=WIDE_GEOMETRY_CAPS,
        packaging_caps=packaging.CAPS, policy=POLICY)


def recipes(models):
    def case(label, N, kind='regular', status='complete', changes=None, expected_cap=None):
        return dict(label=label, N=N, kind=kind, status=status,
            caps=dict(subject.DEFAULT_CAPS, **(changes or {})), expected_cap=expected_cap)
    small = [case('N' + str(N), N) for N in INPUTS]
    for label, N in (('below', 13), ('even', 146), ('boolean', True), ('string', '145')):
        small.append(case('invalid-' + label, N, 'invalid', 'invalid_input'))
    for label, caps in (('unknown', {'unknown': 1}), ('negative', {'max_rows': -1}),
                        ('oversized', {'max_rows': 1 << 65})):
        entry = case('constructor-' + label, 145, 'api', 'raised')
        entry['caps'] = caps
        small.append(entry)
    inactive = {'max_sparse_calls', 'max_separator_events', 'max_bin_updates'}
    for key in subject.DEFAULT_CAPS:
        if key not in inactive:
            small.append(case('zero-' + key, 145, 'cap', 'resource_limit', {key: 0}, key))
    for label, key, value in (('one-source', 'max_source_cells', 1),
                              ('promise-row', 'max_rows', 1), ('two-rows', 'max_rows', 2)):
        small.append(case('late-' + label, 145, 'cap', 'resource_limit', {key: value}, key))
    large = [case('geometry-' + str(model['bits']), model['N'], 'wide_geometry',
                  'resource_limit', WIDE_GEOMETRY_CAPS, 'max_variables') for model in models]
    assert len(small) == COUNTS['small'] and len(large) == COUNTS['large']
    return dict(small=small, large=large)


def archive_prefix(archive):
    if archive is None:
        return None
    return dict(chunks=archive.chunks, raw_bytes=archive.total, lines=archive.lines,
        active_path=str(archive.path.relative_to(ROOT)) if hasattr(archive, 'path') else None)


def archive_result(archive, index, result, audit, progress):
    first = archive.lines
    for record in shard_records(result, index, audit, progress):
        archive.emit(record)
    archive.emit(dict(schema='prefix-alignment-acquired-footer-v2', case_index=index,
        first_line=first, node_records=progress['nodes'], acquired_complete=True))
    return dict(first_line=first, node_records=progress['nodes'], footer_line=archive.lines - 1)


def decode_record(raw, audit):
    if len(raw) > packaging.CAPS['max_record_bytes']:
        raise packaging.Limit('metadata_record_bytes')
    audit.reserve(64 * len(raw) + 1048576)
    audit.charge('metadata_record_bytes', len(raw), 64)
    def integer(token):
        if len(token) > CAPS['max_integer_bits'] // 3 + 3:
            raise packaging.Limit('metadata_integer_token')
        audit.charge('metadata_integer_conversion', unit=64 * len(token)**2)
        value = int(token)
        if value.bit_length() > CAPS['max_integer_bits']:
            raise packaging.Limit('metadata_integer_width')
        return value
    def number(token):
        if len(token) > 128:
            raise packaging.Limit('metadata_float_token')
        audit.charge('metadata_float_conversion', unit=8192)
        value = float(token)
        if not math.isfinite(value):
            raise ValueError('nonfinite metadata float')
        return value
    with packaging.digit_guard():
        return json.loads(raw, parse_int=integer, parse_float=number,
            parse_constant=lambda token: (_ for _ in ()).throw(ValueError(token)))


def restore_shards(records, audit):
    """Metadata-only round trip; production replay uses the acquired object."""
    root, seen = None, set()
    for index, record in enumerate(records):
        assert record['schema'] == 'prefix-alignment-shard-v2' and record['node'] == index
        path = tuple(record['path'])
        if record['kind'] == 'slice':
            parent = root
            for key in path:
                parent = parent[key]
            start, values = record['start'], record['values']
            assert type(parent) is list and 0 <= start <= start + len(values) <= len(parent)
            assert len(values) <= CAPS['shard_list_slice']
            for offset, value in enumerate(values):
                child_path = path + (start + offset,)
                assert child_path not in seen
                audit.reserve(4096 * (len(child_path) + 1))
                seen.add(child_path)
                parent[start + offset] = value
            continue
        assert len(path) <= CAPS['max_shard_depth'] and path not in seen
        audit.reserve(4096 * (len(path) + 1))
        seen.add(path)
        if record['kind'] == 'value':
            value = record['value']
        elif record['kind'] == 'dict':
            keys = record['keys']
            assert len(keys) <= CAPS['max_shard_dictionary_keys'] and len(keys) == len(set(keys))
            value = {key: None for key in keys}
        else:
            assert record['kind'] == 'list' and 0 <= record['length'] <= CAPS['max_shard_nodes']
            audit.reserve(256 * (record['length'] + 1))
            value = [None] * record['length']
        if not path:
            assert index == 0
            root = value
        else:
            parent = root
            for key in path[:-1]:
                parent = parent[key]
            parent[path[-1]] = value
    return root


def require_ready():
    if not READY:
        raise RuntimeError('source-only draft: phases disabled pending final review')


def prepare():
    require_ready()
    directory = RESULTS / 'prefix-alignment-readout-v2-preparation-artifacts'
    failure = RESULTS / 'prefix-alignment-readout-v2-preparation-failure.json'
    if any(path.exists() for path in (PREP, directory, failure)):
        raise FileExistsError('fresh preparation required')
    io, audit, archive, checks = Counter(), Audit(), None, []
    try:
        audit.reserve(CAPS['recipe_payload_bits'])
        sample = dict(finite_seconds=0.125, integer=1 << 8191,
            records=[dict(index=i, payload='q' * 100) for i in range(1024)],
            proofs=[dict(left=i, right=i + 1) for i in range(2000)],
            cursor=dict(stage='separator_scan', complete=False, value=None))
        archive = packaging.Archive(directory, io)
        progress = {}
        archive_result(archive, 0, sample, audit, progress)
        manifest = archive.finish()
        assert len(manifest['chunks']) == 1  # This fixed metadata sample is below 1 MiB.
        records = []
        for chunk in manifest['chunks']:
            path = ROOT / chunk['path']
            assert packaging.binding(path, io)['sha256'] == chunk['sha256']
            audit.reserve(64 * chunk['raw_bytes'] + 1048576)
            with gzip.open(path, 'rb') as stream:
                raw = stream.read(chunk['raw_bytes'] + 1)
            assert len(raw) == chunk['raw_bytes']
            for line in raw.splitlines():
                item = decode_record(line, audit)
                if item['schema'] == 'prefix-alignment-shard-v2':
                    records.append(item)
        assert any(record['kind'] == 'slice' for record in records)
        assert len(records) == progress['nodes'] and restore_shards(records, audit) == sample
        checks.append('structural-shards-roundtrip')
        for number in (float('nan'), float('inf'), float('-inf')):
            try:
                packaging.encode(dict(value=number), io, 1024)
            except ValueError:
                checks.append('nonfinite-rejected')
            else:
                raise AssertionError('nonfinite accepted')
        try:
            packaging.encode(dict(value=1 << 16384), io, 1024)
        except packaging.Limit:
            checks.append('integer-cap-rejected')
        else:
            raise AssertionError('integer guard missed')
        try:
            packaging.encode(dict(value='x' * 128), io, 16)
        except packaging.Limit:
            checks.append('byte-cap-rejected')
        else:
            raise AssertionError('byte guard missed')
        output = dict(schema='prefix-alignment-preparation-v2', checks=checks,
            sources=source_bindings(io), archive=manifest, producer_calls=0,
            arithmetic_reference_calls=0, metadata_audit_work=dict(audit), packaging_work=dict(io))
        bound = packaging.write_json(PREP, output, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io), metadata_audit=dict(audit))))
    except Exception as error:
        close_error = None
        if archive is not None:
            try:
                archive.finish()
            except Exception as extra:
                close_error = repr(extra)[:2048]
        fio = Counter()
        try:
            packaging.write_json(failure, dict(error=repr(error)[:4096], checks=checks,
                producer_calls=0, arithmetic_reference_calls=0, packaging_work=dict(io),
                metadata_audit_work=dict(audit), archive_prefix=archive_prefix(archive),
                close_error=close_error, partial_preparation=PREP.exists(), no_retry=True), fio, failure=True)
        finally:
            print(json.dumps(dict(failure_packaging=dict(fio), attempt_packaging=dict(io))))
        raise


def declare():
    require_ready()
    failure = RESULTS / 'prefix-alignment-readout-v2-declaration-failure.json'
    if DECL.exists() or failure.exists():
        raise FileExistsError('fresh declaration required')
    io, loading = Counter(), Audit()
    try:
        if (RESULTS / 'prefix-alignment-readout-v2-preparation-failure.json').exists():
            raise ValueError('preparation failure exists')
        spec = metadata_design(io, loading)
        prep = packaging.load(PREP, loading, CAPS['max_decode_bytes'])
        assert prep['sources'] == spec['sources'] and len(prep['checks']) == 6
        assert prep['producer_calls'] == prep['arithmetic_reference_calls'] == 0
        for chunk in prep['archive']['chunks']:
            actual = packaging.binding(ROOT / chunk['path'], io)
            assert all(actual[key] == chunk[key] for key in ('path', 'bytes', 'sha256'))
        encoded = packaging.encode(spec, io, packaging.CAPS['max_metadata_bytes'])
        assert decode_record(encoded, loading) == spec
        bound = packaging.write_json(DECL, spec, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io), loading_work=dict(loading))))
    except Exception as error:
        fio = Counter()
        try:
            packaging.write_json(failure, dict(error=repr(error)[:4096], packaging_work=dict(io),
                loading_work=dict(loading), partial_declaration=DECL.exists(),
                producer_calls=0, arithmetic_reference_calls=0, no_retry=True), fio, failure=True)
        finally:
            print(json.dumps(dict(failure_packaging=dict(fio), attempt_packaging=dict(io))))
        raise


def run(phase, declaration_path):
    require_ready()
    stem = RESULTS / ('prefix-alignment-readout-v2-' + phase)
    suffixes = ('.json', '-progress.json', '-progress.json.pending', '-failure.json',
                '-failed-summary.json', '-artifacts', '-failure-artifacts')
    if any(Path(str(stem) + suffix).exists() for suffix in suffixes):
        raise FileExistsError('all phase destinations must be fresh')
    audit, loading, shards, io = Audit(), Audit(), Audit(), Counter()
    archive = None
    current = result = cases = None
    index, entered, archived, stage = -1, False, False, 'declaration'
    shard_progress, cache, cache_live = {}, {}, 0
    started = time.perf_counter()
    summary = dict(schema='prefix-alignment-readout-controls-v2', phase=phase,
        calls=0, statuses=Counter(), producer_work=Counter(), primitive_work=Counter(),
        parent_entry_work=Counter(), outcomes=[], all_passed=False)
    def clock_check():
        if time.perf_counter() - started > CAPS['max_phase_seconds']:
            raise packaging.Limit('max_phase_seconds')
    try:
        if (RESULTS / 'prefix-alignment-readout-v2-declaration-failure.json').exists():
            raise ValueError('declaration failure exists')
        spec = packaging.load(declaration_path, loading, CAPS['max_decode_bytes'])
        assert spec == metadata_design(io, loading)
        summary['declaration'] = packaging.binding(declaration_path, io)
        cases = spec['calls'][phase]
        audit.reserve(CAPS['summary_payload_bits'])
        cache_live = audit['live_bits']
        if phase == 'large':
            small = RESULTS / 'prefix-alignment-readout-v2-small.json'
            if (RESULTS / 'prefix-alignment-readout-v2-small-failure.json').exists():
                raise ValueError('small failure exists')
            prior = packaging.load(small, loading, CAPS['max_decode_bytes'])
            assert prior['all_passed'] and prior['calls'] == COUNTS['small'] and prior['phase'] == 'small'
            assert prior['declaration'] == summary['declaration']
            summary['accepted_small'] = packaging.binding(small, io)
            for chunk in prior['archive']['chunks']:
                actual = packaging.binding(ROOT / chunk['path'], io)
                assert all(actual[key] == chunk[key] for key in ('path', 'bytes', 'sha256'))
        archive = packaging.Archive(Path(str(stem) + '-artifacts'), io)
        for index, current in enumerate(cases):
            result, entered, archived, shard_progress = None, False, False, {}
            stage = 'before_call'
            clock_check()
            archive.emit(dict(schema='prefix-alignment-case-header-v2', index=index,
                              phase=phase, case=current))
            audit.charge('invocation_entry_prepaid', unit=CAPS['invocation_entry_prepaid_bit_work'])
            summary['parent_entry_work']['entered_allowances'] += 1
            summary['parent_entry_work']['selected_bit_work'] += CAPS['invocation_entry_prepaid_bit_work']
            stage, entered = 'producer', True
            summary['calls'] += 1
            tick = time.perf_counter()
            try:
                result = subject.readout_first_upper_prefix(current['N'], caps=current['caps'])
            except ValueError as error:
                if current['status'] != 'raised':
                    raise
                result = dict(status='raised', exception='ValueError', reason=str(error), work={})
            producer_seconds = time.perf_counter() - tick
            for key, value in result['work'].items():
                if key in ('live_payload_bits', 'peak_payload_bits', 'certificate_bits'):
                    summary['producer_work'][key] = max(summary['producer_work'][key], value)
                else:
                    summary['producer_work'][key] += value
            for key, value in result.get('primitive_work', {}).items():
                if key == 'max_integer_bits':
                    summary['primitive_work'][key] = max(summary['primitive_work'][key], value)
                else:
                    summary['primitive_work'][key] += value
            # Retain the complete acquired object before independent replay.
            stage = 'archive_acquired'
            locator = archive_result(archive, index, result, shards, shard_progress)
            archived = True
            if (summary['producer_work']['charged_bit_work'] +
                    summary['producer_work']['diagnostic_prepaid_bit_work'] >
                    CAPS['max_summed_producer_bit_work']):
                raise packaging.Limit('max_summed_producer_bit_work')
            clock_check()
            stage = 'independent_reference'
            assert result['status'] == current['status'], 'unexpected producer outcome; preserve and stop'
            oracle = None
            audit.active = dict(stage=stage, case=current['label'])
            if current['kind'] in ('regular', 'cap'):
                N = current['N']
                audit.charge('oracle_cache_lookup', unit=256)
                if N in cache:
                    oracle = cache[N]
                else:
                    factors = FACTORS[INPUTS.index(N)]
                    oracle = literal_oracle(N, factors, audit)
                    if N == 145:
                        cache[N] = oracle
                        cache_live = audit['live_bits']
            checked = replay_producer(current, result, oracle, audit)
            clock_check()
            stage = 'archive_checked'
            outcome = dict(label=current['label'], status=result['status'], reason=result.get('reason'),
                producer_seconds=producer_seconds, checked=checked, acquired=locator)
            archive.emit(dict(schema='prefix-alignment-checked-footer-v2', index=index,
                outcome=outcome, audit_work=dict(audit), shard_work=dict(shards)))
            summary['statuses'][result['status']] += 1
            summary['outcomes'].append(outcome)
            oracle = None
            audit['live_bits'] = cache_live
            if index % 4 == 3 or phase == 'large':
                summary.update(audit_work=dict(audit), loading_work=dict(loading),
                               shard_work=dict(shards), packaging_work=dict(io))
                packaging.write_json(Path(str(stem) + '-progress.json'), summary, io, replace=True)
                print(json.dumps(dict(calls=summary['calls'], label=current['label'])), flush=True)
            clock_check()
        stage = 'finalization'
        assert summary['calls'] == COUNTS[phase]
        expected_statuses = ({'complete': 12, 'invalid_input': 4, 'raised': 3, 'resource_limit': 18}
                             if phase == 'small' else {'resource_limit': 2})
        assert dict(summary['statuses']) == expected_statuses
        summary.update(all_passed=True, archive=archive.finish(), audit_work=dict(audit),
            loading_work=dict(loading), shard_work=dict(shards), packaging_work=dict(io),
            seconds=time.perf_counter() - started)
        bound = packaging.write_json(Path(str(stem) + '.json'), summary, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io),
                             closing_loading=dict(loading), closing_shard_work=dict(shards))))
    except Exception as error:
        summary['all_passed'] = False
        archive_error, retained = None, archive_prefix(archive)
        if archive is not None:
            try:
                retained = archive.finish()
            except Exception as extra:
                archive_error = repr(extra)[:2048]
                retained = archive_prefix(archive)
        # Separate, predeclared failure-emission budget. It does not enlarge the
        # exhausted main archive/audit budget or resume arithmetic acquisition.
        fio, failure_shards, emergency = Counter(), Audit(), None
        emergency_manifest, emergency_error = None, None
        if result is not None and not archived:
            try:
                emergency = packaging.Archive(Path(str(stem) + '-failure-artifacts'), fio)
                failure_progress = {}
                for record in shard_records(result, index, failure_shards, failure_progress):
                    emergency.emit(record)
                    if fio['bit_work'] > packaging.CAPS['max_failure_packaging_bit_work']:
                        raise packaging.Limit('failure_archive_bit_work')
                emergency.emit(dict(schema='prefix-alignment-acquired-footer-v2',
                    case_index=index, node_records=failure_progress['nodes'], acquired_complete=True))
                emergency_manifest = emergency.finish()
            except Exception as extra:
                emergency_error = repr(extra)[:2048]
                if emergency is not None:
                    try:
                        emergency_manifest = emergency.finish()
                    except Exception as close_error:
                        emergency_error += '; close: ' + repr(close_error)[:1024]
                        emergency_manifest = archive_prefix(emergency)
        capsule = dict(stage=stage, error=repr(error)[:4096], case=current, case_index=index,
            current_call_entered=entered, full_acquired_result_archived=archived,
            acquired_status=None if result is None else result['status'], shard_prefix=shard_progress,
            archive=retained, archive_error=archive_error, emergency_archive=emergency_manifest,
            emergency_error=emergency_error, audit_work=dict(audit), audit_active=audit.active,
            loading_work=dict(loading), shard_work=dict(shards), failure_shard_work=dict(failure_shards),
            packaging_work=dict(io), failure_archive_packaging=dict(fio), summary=summary, no_retry=True,
            unattempted=[c['label'] for c in cases[max(0, index + int(entered)):]] if cases is not None else None,
            seconds=time.perf_counter() - started)
        finalpath = Path(str(stem) + '.json')
        if finalpath.exists():
            failed = Path(str(stem) + '-failed-summary.json')
            try:
                finalpath.rename(failed)
                capsule['failed_partial_summary_path'] = str(failed.relative_to(ROOT))
            except OSError as extra:
                capsule['invalid_summary_path'] = str(finalpath.relative_to(ROOT))
                capsule['failed_summary_rename_error'] = repr(extra)[:1024]
        capsule_io = Counter()
        try:
            packaging.write_json(Path(str(stem) + '-failure.json'), capsule, capsule_io, failure=True)
        except Exception as emission_error:
            print(json.dumps(dict(failure_capsule_error=repr(emission_error)[:2048],
                                  retained_archive=retained, emergency_archive=emergency_manifest)))
        finally:
            print(json.dumps(dict(failure_archive_packaging=dict(fio),
                                 failure_capsule_packaging=dict(capsule_io), attempt_packaging=dict(io),
                                 failure_shard_work=dict(failure_shards))))
        raise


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


def check_graphs(g, cert, oracle, audit):
    reference = {graph['scale']: graph for graph in oracle['graphs']}
    checked = {}
    for graph_index, record in enumerate(cert['graphs']):
        scale_id = record['scale_id']
        assert scale_id not in checked and record['scale'] == cert['scales'][scale_id]
        scale, child = record['scale'], record['child']
        if child is not None:
            assert child['status'] == 'complete', 'unplanned child failure; preserve and stop'
            arena = 8000000 + 16 * (g['E'] + 1)**2 * (g['h'] + 128)
            audit.reserve(arena)
            try:
                sparse_reference.verify(dict(label='prefix-child', kind='regular', status='complete',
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
    assert status == case['status']
    if status == 'raised':
        assert result['exception'] == 'ValueError'
        return dict(status=status)
    assert result['schema'] == 'prefix-alignment-readout-v1' and result['caps'] == case['caps']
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
        assert not any(key in result for key in ('menus', 'point_relation_gain', 'alignment_relation_gain'))
    if status == 'resource_limit':
        rejected = result['rejected']
        assert rejected is not None and result['reason'] == rejected['cap']
        assert rejected['limit'] == case['caps'][rejected['cap']] and rejected['requested'] > rejected['limit']
        assert result['reason'] == case['expected_cap']
    else:
        assert result['rejected'] is None
    if cert['input'] is not None:
        assert cert['input'] == dict(N=case['N'], bits=case['N'].bit_length())
    if status == 'invalid_input':
        assert cert['input'] is None and not cert['rows'] and not cert['graphs']
        return dict(status=status)
    g = oracle['geometry'] if oracle is not None else geometry(case['N'], audit, literal=False)
    check_geometry_prefix(g, cert['geometry'], audit)
    if case['kind'] == 'wide_geometry':
        assert status == 'resource_limit' and result['reason'] == 'max_variables'
        assert cert['geometry']['state'] == 'partition_complete'
        assert not cert['rows'] and not cert['graphs'] and not cert['primitive_records']
        return dict(status=status, bits=g['h'], cells=g['E'], variables=g['width'],
            source_labels=len(g['source']), target_intervals=len(g['target']),
            complete_geometry=True, complete_alignment=False, producer_primitive_calls=0)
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
        assert upper['full_coeff'] == oracle['upper'] and upper['obligation_coefficients'] == oracle['upper_coefficients']
        difference = oracle['upper'] ^ xor_selected(oracle['obligations'], oracle['upper_coefficients'], audit, g['width'])
        if upper['difference'] is not None:
            assert upper['difference'] == difference
            named = 0
            for row_id in upper['zero_rows']:
                row = cert['rows'][row_id]
                assert row['kind'] == 'full_cell_range_zero'
                named ^= row['full_coeff']
            assert named & ~difference == 0
            if cert['baseline_row_end'] is not None:
                assert named == difference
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
    return dict(status=status, bits=g['h'], cells=g['E'], source_labels=len(g['source']),
        all_unit_scales=len(oracle['graphs']), complete_oracle=True, separators=separators,
        linear_tables=oracle['tables'] if status == 'complete' else None,
        one_hot=oracle['one_hot'] if status == 'complete' else None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=('prepare', 'declare', 'small', 'large'))
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--declaration', type=Path, default=DECL)
    args = parser.parse_args()
    require_ready()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare()
    else:
        if not args.execute:
            parser.error('reviewed declaration and --execute required')
        run(args.phase, args.declaration)


if __name__ == '__main__':
    main()
