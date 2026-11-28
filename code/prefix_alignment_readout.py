"""Source-only complete alignment readout of the first upper factor prefix.

All values using the annular row are conditional on the distinct odd
semiprime premise.  No calls execute on import.  Frozen arithmetic and
pair-copy helpers are dependencies, never modified by this module.
"""
from bisect import bisect_right
import math

import sparse_copy_intersection as sparse
from inverse_involution_parity import inverse_odd_mod_power_two, odd_square_roots_mod_power_two


SCHEMA = "prefix-alignment-readout-v1"
DEFAULT_CAPS = dict(max_word_bits=8192, max_input_bits=16384,
    max_intermediate_bits=65536, max_source_cells=4096, max_cells=128,
    max_variables=16384, max_raw_candidates=65536, max_scales=65536,
    max_primitive_calls=262144, max_sparse_calls=65536, max_rows=1000000,
    max_proof_nodes=2000000, max_elimination_steps=10000000,
    max_separator_events=32768, max_bin_updates=100000000,
    max_certificate_bits=1000000000, max_payload_bits=2000000000,
    max_bit_work=10**18)
DIAGNOSTIC_BITS = 32768
DIAGNOSTIC_WORK = 131072


class Limit(Exception):
    pass


class Inconsistent(Exception):
    pass


class PremiseViolation(Exception):
    pass


class Meter:
    def __init__(self, overrides):
        self.caps = dict(DEFAULT_CAPS)
        if overrides is not None:
            if type(overrides) is not dict or len(overrides) > len(self.caps):
                raise ValueError("bounded cap dictionary required")
            for key, value in overrides.items():
                if type(key) is not str or len(key) > 64 or key not in self.caps:
                    raise ValueError("unknown cap")
                if type(value) is not int or value < 0 or value.bit_length() > 64:
                    raise ValueError("caps must be nonnegative 64-bit integers")
                self.caps[key] = value
        self.rejected = None
        self.work = dict(charged_bit_work=0, diagnostic_prepaid_bit_work=DIAGNOSTIC_WORK,
            diagnostic_reserved_bits=DIAGNOSTIC_BITS, live_payload_bits=0,
            peak_payload_bits=0, certificate_bits=0, primitive_calls=0,
            primitive_completed_calls=0, sparse_calls=0, sparse_returned_calls=0,
            sparse_adopted_calls=0, sparse_complete_calls=0, rows=0,
            completed_rows=0, proof_nodes=0, elimination_steps=0,
            raw_candidates=0, catalogue_events=0, scales=0, completed_scales=0)

    def guard(self, name, requested):
        if requested > self.caps[name]:
            self.rejected = dict(cap=name, requested=requested, limit=self.caps[name])
            raise Limit(name)

    def charge(self, name, value):
        self.work[name] = self.work.get(name, 0) + value
        self.work["charged_bit_work"] += value
        self.guard("max_bit_work", self.work["charged_bit_work"])

    def reserve(self, bits, certificate=False, paid=True):
        total = self.work["live_payload_bits"] + bits
        cert = self.work["certificate_bits"] + (bits if certificate else 0)
        self.guard("max_payload_bits", total)
        self.guard("max_certificate_bits", cert)
        if paid:
            self.charge("allocation_bit_work", bits)
        self.work["live_payload_bits"] = total
        self.work["peak_payload_bits"] = max(self.work["peak_payload_bits"], total)
        self.work["certificate_bits"] = cert

    def release(self, bits):
        self.work["live_payload_bits"] -= bits
        assert self.work["live_payload_bits"] >= 0

    def step(self):
        self.guard("max_elimination_steps", self.work["elimination_steps"] + 1)
        self.work["elimination_steps"] += 1


class Rows:
    """Highest-pivot certified binary equations in one named coordinate space."""
    def __init__(self, owner, width, name):
        self.owner, self.width, self.name = owner, width, name
        owner.m.reserve((width + 1) * 128)
        self.basis = [None] * width
        self.rank = 0

    def reduce(self, coeff, rhs=0, proof=None):
        o = self.owner
        while coeff:
            pivot = coeff.bit_length() - 1
            o.m.charge("basis_lookup_bit_work", self.width + o.ib + 128)
            entry = self.basis[pivot]
            if entry is None:
                # A nonpivot leading bit must be preserved while lower pivots
                # are reduced, so continue with the full descending scan.
                break
            o.m.step()
            proof = o.xor_node(proof, entry["proof"])
            o.m.charge("elimination_bit_work", 2 * self.width + 256)
            coeff ^= entry["coeff"]
            rhs ^= entry["rhs"]
        if coeff:
            for pivot in range(coeff.bit_length() - 2, -1, -1):
                o.m.charge("basis_lookup_bit_work", self.width + o.ib + 128)
                entry = self.basis[pivot]
                if entry is not None and (coeff >> pivot) & 1:
                    o.m.step()
                    proof = o.xor_node(proof, entry["proof"])
                    o.m.charge("elimination_bit_work", 2 * self.width + 256)
                    coeff ^= entry["coeff"]
                    rhs ^= entry["rhs"]
        return coeff, rhs, proof

    def add(self, coeff, rhs, proof):
        coeff, rhs, proof = self.reduce(coeff, rhs, proof)
        if not coeff:
            if rhs:
                self.owner.cert["inconsistency"] = dict(coordinate_space=self.name, proof=proof)
                raise Inconsistent("valued equations contradict the supplied premise")
            return dict(pivot=None, coeff=0, rhs=0, proof=proof)
        pivot = coeff.bit_length() - 1
        self.owner.m.reserve(self.width + 6 * self.owner.ib + 1024, certificate=True)
        entry = dict(pivot=pivot, coeff=coeff, rhs=rhs, proof=proof)
        self.basis[pivot] = entry
        self.rank += 1
        return entry

    def witness(self, original, residual):
        o = self.owner
        free = residual.bit_length() - 1
        assert self.basis[free] is None
        o.m.charge("witness_bit_work", self.width + 128)
        vector = 1 << free
        for entry in self.basis:
            if entry is not None:
                o.m.charge("witness_bit_work", 2 * self.width + 128)
                if (entry["coeff"] & vector).bit_count() & 1:
                    vector ^= 1 << entry["pivot"]
        o.m.charge("witness_bit_work", 2 * self.width + 128)
        assert (original & vector).bit_count() & 1
        return vector


class Readout:
    def __init__(self, caps):
        self.m = Meter(caps)
        self.stage, self.active = "input", None
        self.primitive_work = {}
        self.pending_child = None
        self.menus = {}
        self.cert = dict(input=None, geometry=None, point_data=None,
            primitive_records=[], catalogue=[], scales=[], graphs=[],
            rows=[], proof_nodes=[], obligations=[], upper=None,
            original_zero_maps=[], baseline_row_end=None, menu_progress={},
            separator_events=[], dual_signatures=[], inconsistency=None)

    def result(self, status, reason=None):
        result = dict(schema=SCHEMA, status=status, reason=reason, stage=self.stage,
            active_event=self.active, caps=self.m.caps, work=self.m.work,
            rejected=self.m.rejected, primitive_work=self.primitive_work,
            certificate=self.cert, pending_child=self.pending_child,
            premise="N is a product of two distinct odd primes; supplied, not tested",
            scope="Full-partition margins, range zeros, roots/symmetry, fixed point stars, "
                  "and complete cell-union alignment. Formal witnesses need not be inverse graphs.")
        if status == "complete":
            result["menus"] = self.menus
            result["point_relation_gain"] = self.menus["B"]["relation_dimension"] - self.menus["A"]["relation_dimension"]
            result["alignment_relation_gain"] = self.menus["C"]["relation_dimension"] - self.menus["B"]["relation_dimension"]
        return result

    def primitive(self, kind, value, bits=None):
        bits = self.n if bits is None else bits
        m = self.m
        m.guard("max_primitive_calls", m.work["primitive_calls"] + 1)
        m.reserve(8 * (self.n + 1) + 4096, certificate=True)
        m.charge("primitive_prepaid_bit_work", 256 * (self.n + 1)**2)
        record = dict(id=len(self.cert["primitive_records"]), kind=kind,
                      value=value, bits=bits, state="entered", result=None)
        self.cert["primitive_records"].append(record)
        self.active = dict(kind="primitive", record=record["id"])
        m.work["primitive_calls"] += 1
        if kind == "inverse":
            answer = inverse_odd_mod_power_two(value, bits, work=self.primitive_work)
        else:
            assert kind == "roots"
            answer = list(odd_square_roots_mod_power_two(value, bits, work=self.primitive_work))
        m.work["primitive_completed_calls"] += 1
        record.update(state="complete", result=answer)
        return answer

    def node(self, kind, **data):
        m = self.m
        m.guard("max_proof_nodes", m.work["proof_nodes"] + 1)
        m.reserve(8 * self.ib + 1024, certificate=True)
        node = len(self.cert["proof_nodes"])
        self.cert["proof_nodes"].append(dict(kind=kind, **data))
        m.work["proof_nodes"] += 1
        return node

    def xor_node(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        return self.node("xor", left=left, right=right)

    def geometry(self, N):
        m = self.m
        if type(N) is not int:
            raise ValueError("integer N required")
        self.n = max(1, N.bit_length())
        m.guard("max_input_bits", self.n)
        m.guard("max_word_bits", self.n)
        m.guard("max_intermediate_bits", 4 * (self.n + 1) + 16)
        m.charge("input_bit_work", 8 * (self.n + 1))
        if N < 15 or N % 2 != 1:
            raise ValueError("odd N at least fifteen required")
        self.N = N
        m.reserve(self.n + 4096, certificate=True)
        self.cert["input"] = dict(N=N, bits=self.n)
        self.stage = "geometry"
        # A capacity bound for all O(n) geometry arrays, their sort scratch and
        # endpoint products, before constructing any large modulus or cut set.
        m.reserve(128 * (self.n + 1) * (self.n + 512), certificate=True)
        m.charge("geometry_bit_work", 64 * (self.n + 1)**2)
        self.K, self.P = 1 << self.n, 1 << (self.n - 1)
        S = math.isqrt(N)
        cut = (2 + S) // 2 + 1
        source, lo = [], 2
        windows = []
        g = dict(state="source", bits=self.n, modulus=self.K, index_domain=self.P,
                 S=S, cut=cut, source=source, windows=windows, target=None,
                 target_cuts=None, partition_cuts=None)
        self.cert["geometry"] = g
        while lo <= S:
            m.charge("geometry_bit_work", 16 * (self.n + 1)**2)
            hi = min(2 * lo - 1, S)
            additions = [(lo, cut - 1), (cut, hi)] if lo < cut <= hi else [(lo, hi)]
            m.guard("max_source_cells", len(source) + len(additions))
            source.extend(additions)
            lo *= 2
        g["state"] = "windows"
        for lo, hi in source:
            m.charge("geometry_bit_work", 32 * (self.n + 1)**2)
            windows.append(((N + hi - 1) // hi, N // lo))
        m.charge("geometry_bit_work", 32 * (self.n + 1)**2)
        blo, bhi = (N + S - 1) // S, N // 2
        target_cuts = {blo, bhi + 1}
        for lo, hi in windows:
            target_cuts.update((lo, hi + 1))
        m.charge("geometry_sort_bit_work", 32 * (len(target_cuts) + 1)**2 * (self.n + 1))
        target_cuts = sorted(target_cuts)
        target = [(lo, hi - 1) for lo, hi in zip(target_cuts, target_cuts[1:])
                  if blo <= lo < hi <= bhi + 1]
        g.update(state="partition", target=target, target_cuts=target_cuts)
        index_cuts = {0, self.P}
        for lo, hi in source + target:
            index_cuts.update((lo // 2, (hi + 1) // 2))
        for endpoint in target_cuts:
            index_cuts.add(endpoint // 2)
        m.charge("geometry_sort_bit_work", 32 * (len(index_cuts) + 1)**2 * (self.n + 1))
        self.cuts = sorted(index_cuts)
        self.E = len(self.cuts) - 1
        self.V = self.E * self.E
        g.update(state="partition_complete", partition_cuts=self.cuts,
                 cells=self.E, full_variables=self.V)
        m.guard("max_cells", self.E)
        m.guard("max_variables", self.V)
        self.ib = max(1, (max(self.V, m.caps["max_rows"], m.caps["max_proof_nodes"]) + 1).bit_length())
        # Fixed vector scratch, atom maps and the at-most-V zero-row lookup.
        # This arena is live through every menu and is not a serialized table.
        m.reserve(64 * (self.V + self.n + self.ib + 128) +
                  (self.V + self.E + 1) * (8 * self.ib + 1024))
        self.atoms = list(zip(self.cuts, self.cuts[1:]))
        self.point_cells = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo == 1]
        self.kept = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo != 1]
        self.local = [-1] * self.E
        for j, i in enumerate(self.kept):
            self.local[i] = j
        self.C, self.W = len(self.kept), len(self.kept)**2
        g.update(point_cells=self.point_cells, kept_cells=self.kept,
                 upper_coefficients=sum(1 << i for i, (lo, hi) in enumerate(source) if lo >= cut))
        self.source_ids = [self.interval_ids(*a) for a in source]
        self.target_ids = [self.interval_ids(*b) for b in target]
        g["source_cells"] = self.source_ids
        g["target_cells"] = self.target_ids
        g["state"] = "complete"

    def interval_ids(self, lo, hi):
        self.m.charge("interval_mapping_bit_work", 8 * (self.E + 1) * (self.n + self.ib + 1))
        start, end = lo // 2, (hi + 1) // 2
        return [i for i, (a, b) in enumerate(self.atoms) if start <= a < b <= end]

    def rectangle(self, left, right):
        coeff = 0
        for i in left:
            for j in right:
                self.m.charge("tensor_incidence_bit_work", 2 * self.V + 8 * self.ib + 128)
                coeff |= 1 << (i * self.E + j)
        return coeff

    def point_setup(self):
        self.stage = "public_points"
        self.m.reserve((len(self.point_cells) + 1) * (8 * self.n + 4096) + 2 * self.V,
                       certificate=True)
        self.point_mask = 0
        points = []
        self.cert["point_data"] = dict(points=points, removed_graph_mask=0)
        for cell in self.point_cells:
            p = 2 * self.atoms[cell][0] + 1
            inv = self.primitive("inverse", p)
            self.m.charge("point_arithmetic_bit_work", 16 * (self.n + 1)**2 + 4 * self.V)
            partner = self.N * inv % self.K
            other = bisect_right(self.cuts, partner // 2) - 1
            self.point_mask |= (1 << (cell * self.E + other)) | (1 << (other * self.E + cell))
            points.append(dict(cell=cell, point=p, inverse=inv, partner=partner, partner_cell=other))
            self.cert["point_data"]["removed_graph_mask"] = self.point_mask

    def project(self, coeff):
        self.m.charge("point_projection_bit_work", 2 * self.V + 128)
        correction = (coeff & self.point_mask).bit_count() & 1
        reduced, remaining = 0, coeff
        while remaining:
            self.m.charge("point_projection_bit_work", 2 * self.V + 2 * self.W + 8 * self.ib + 128)
            bit = remaining & -remaining
            position = bit.bit_length() - 1
            i, j = divmod(position, self.E)
            if self.local[i] >= 0 and self.local[j] >= 0:
                reduced |= 1 << (self.local[i] * self.C + self.local[j])
            remaining ^= bit
        return reduced, correction

    def source_row(self, coeff, rhs, kind, baseline=False, **metadata):
        m = self.m
        m.guard("max_rows", m.work["rows"] + 1)
        m.reserve(3 * self.V + 16 * self.ib + 4096, certificate=True)
        row_id = len(self.cert["rows"])
        row = dict(id=row_id, kind=kind, full_coeff=coeff, rhs=rhs, projection=None,
                   source_proof=None, full_reduction=None, projected_reduction=None, **metadata)
        self.cert["rows"].append(row)
        m.work["rows"] += 1
        self.active = dict(kind="source_row", row=row_id)
        projected, correction = self.project(coeff)
        row["projection"] = dict(coeff=projected, correction=correction, rhs=rhs ^ correction)
        proof = self.node("source", row=row_id)
        row["source_proof"] = proof
        if baseline:
            row["full_reduction"] = self.full.add(coeff, rhs, proof)
        row["projected_reduction"] = self.projected.add(projected, rhs ^ correction, proof)
        m.work["completed_rows"] += 1
        return row_id

    def baseline(self):
        self.stage = "baseline"
        self.full = Rows(self, self.V, "full")
        self.projected = Rows(self, self.W, "projected")
        g = self.cert["geometry"]
        for i, ids in enumerate(self.source_ids):
            right = self.interval_ids(*g["windows"][i])
            self.m.reserve(2 * self.V + 8 * self.ib + 2048, certificate=True)
            self.cert["obligations"].append(dict(index=i, source_cells=ids,
                target_cells=right, full_coeff=self.rectangle(ids, right)))
        upper_left = self.interval_ids(g["cut"], g["S"])
        upper_right = self.interval_ids((self.N + g["S"] - 1) // g["S"], self.N // g["cut"])
        self.m.reserve(4 * self.V + 8 * self.ib + 4096, certificate=True)
        self.cert["upper"] = dict(full_coeff=self.rectangle(upper_left, upper_right),
            obligation_coefficients=g["upper_coefficients"], zero_rows=[], difference=None)
        promise = 0
        for obligation in self.cert["obligations"]:
            self.m.charge("promise_bit_work", self.V + 128)
            promise ^= obligation["full_coeff"]
        self.source_row(promise, 1, "annular_promise", baseline=True)
        self.zero_ids = {}
        for i, (a, b) in enumerate(self.atoms):
            for j, (c, d) in enumerate(self.atoms):
                self.active = dict(kind="range_test", left=i, right=j)
                self.m.charge("range_test_bit_work", 32 * (self.n + 1)**2)
                low, high = (2 * a + 1) * (2 * c + 1), (2 * b - 1) * (2 * d - 1)
                if -((self.N - low) // self.K) > (high - self.N) // self.K:
                    self.m.charge("tensor_incidence_bit_work", self.V + 128)
                    row = self.source_row(1 << (i * self.E + j), 0,
                        "full_cell_range_zero", baseline=True, left=i, right=j,
                        product_min=low, product_max=high)
                    self.zero_ids[i * self.E + j] = row
        # Retain the original local zero rows by explicit refined-cell maps.
        for i, left in enumerate(self.source_ids):
            for j, right in enumerate(self.target_ids):
                self.m.charge("original_range_test_bit_work", 32 * (self.n + 1)**2)
                zero = not left or not right
                if not zero:
                    low = (2 * self.atoms[left[0]][0] + 1) * (2 * self.atoms[right[0]][0] + 1)
                    high = (2 * self.atoms[left[-1]][1] - 1) * (2 * self.atoms[right[-1]][1] - 1)
                    zero = -((self.N - low) // self.K) > (high - self.N) // self.K
                if zero:
                    self.m.reserve((len(left) * len(right) + 1) * (self.ib + 256) + 1024,
                                   certificate=True)
                    refs = []
                    for x in left:
                        for y in right:
                            self.m.charge("original_zero_mapping_bit_work", self.ib + 128)
                            refs.append(self.zero_ids[x * self.E + y])
                    self.cert["original_zero_maps"].append(dict(source=i, target=j, rows=refs))
        difference = self.cert["upper"]["full_coeff"]
        for i, obligation in enumerate(self.cert["obligations"]):
            if (g["upper_coefficients"] >> i) & 1:
                self.m.charge("upper_zero_certificate_bit_work", self.V + 128)
                difference ^= obligation["full_coeff"]
        self.cert["upper"]["difference"] = difference
        remaining = difference
        while remaining:
            self.m.charge("upper_zero_certificate_bit_work", 2 * self.V + 256)
            bit = remaining & -remaining
            position = bit.bit_length() - 1
            assert position in self.zero_ids
            self.m.reserve(self.ib + 256, certificate=True)
            self.cert["upper"]["zero_rows"].append(self.zero_ids[position])
            remaining ^= bit
        all_cells = range(self.E)
        for i, (lo, hi) in enumerate(self.atoms):
            self.source_row(self.rectangle([i], all_cells), (hi - lo) & 1,
                            "left_margin", baseline=True, cell=i)
            self.source_row(self.rectangle(all_cells, [i]), (hi - lo) & 1,
                            "right_margin", baseline=True, cell=i)
        self.source_row(self.rectangle(all_cells, all_cells), self.P & 1,
                        "whole_domain", baseline=True)
        self.unit_roots = self.primitive("roots", self.N % self.K)
        self.m.reserve((self.E + 1) * 256, certificate=True)
        root_parities = [0] * self.E
        for root in self.unit_roots:
            self.m.charge("root_lookup_bit_work", 16 * (self.n + self.ib + 1)**2)
            root_parities[bisect_right(self.cuts, root // 2) - 1] ^= 1
        self.cert["unit_root_parities"] = root_parities
        for i in range(self.E):
            self.m.charge("tensor_incidence_bit_work", self.V + 128)
            self.source_row(1 << (i * self.E + i), root_parities[i],
                            "ordinary_diagonal", baseline=True, cell=i)
            for j in range(i + 1, self.E):
                self.m.charge("tensor_incidence_bit_work", 2 * self.V + 128)
                self.source_row((1 << (i * self.E + j)) | (1 << (j * self.E + i)),
                                0, "ordinary_polar", baseline=True, left=i, right=j)
        self.cert["baseline_row_end"] = len(self.cert["rows"])

    def catalogue(self):
        self.stage = "catalogue"
        capacity = 4 * self.E * self.E
        self.m.guard("max_raw_candidates", capacity)
        scratch = (capacity + self.E + 1) * (self.n + 256)
        self.m.reserve(scratch)
        raw = []
        try:
            inverses = [self.primitive("inverse", 2 * p + 1, self.n - 1) for p in self.cuts[:-1]]
            for bi, b in enumerate(self.cuts[:-1]):
                for pi, p in enumerate(self.cuts[:-1]):
                    self.active = dict(kind="catalogue_pair", b=bi, p=pi)
                    self.m.charge("catalogue_bit_work", 16 * (self.n + 1)**2)
                    residue = (b - p - 1) % self.P
                    two = [] if residue & 1 else [residue // 2, residue // 2 + self.P // 2]
                    odd0 = (b - p) * inverses[pi] % self.P
                    odd1 = (b - p - 1) * inverses[pi] % self.P
                    self.m.reserve(4 * self.n + 8 * self.ib + 2048, certificate=True)
                    self.cert["catalogue"].append(dict(b=bi, p=pi, slope_two=two,
                                                       odd_zero=odd0, odd_one=odd1))
                    raw.extend(two + [odd0, odd1])
                    self.m.work["raw_candidates"] += len(two) + 2
                    self.m.work["catalogue_events"] += 1
            self.m.charge("catalogue_sort_bit_work", 16 * (len(raw) + 1) *
                          (len(raw) + 1).bit_length() * (self.n + 1))
            raw.sort()
            for u in raw:
                self.m.charge("catalogue_dedup_bit_work", 4 * (self.n + 1))
                c = 2 * u + 1
                if not self.cert["scales"] or self.cert["scales"][-1] != c:
                    self.m.guard("max_scales", len(self.cert["scales"]) + 1)
                    self.m.reserve(self.n + 256, certificate=True)
                    self.cert["scales"].append(c)
                    self.m.work["scales"] += 1
            self.m.reserve((len(self.cert["scales"]) + 1) * 256)
            self.graph_cache = [None] * len(self.cert["scales"])
        finally:
            del raw
            self.m.release(scratch)

    def graph(self, scale_id):
        self.stage = "graph_lookup"
        self.active = dict(kind="graph_cache", scale_id=scale_id)
        self.m.charge("graph_cache_lookup_bit_work", 64 * (self.ib + 1))
        if self.graph_cache[scale_id] is not None:
            return self.graph_cache[scale_id]
        c = self.cert["scales"][scale_id]
        self.stage = "sparse_graph"
        self.active = dict(kind="graph", scale_id=scale_id)
        m, E, n = self.m, self.E, self.n
        m.reserve((2 * E + 1) * (8 * self.ib + 1024) + 16 * n + 8192, certificate=True)
        record = dict(scale_id=scale_id, scale=c, state="preparing", child=None,
                      source_labels=None, target_labels=None, components=None,
                      moved_nonsingleton_cells=None, root_data=None)
        self.cert["graphs"].append(record)
        self.pending_child = dict(graph=len(self.cert["graphs"]) - 1, scale_id=scale_id)
        if c == 1:
            m.charge("identity_graph_bit_work", 64 * (E + 1) * (self.ib + 1))
            components = [dict(left_atoms=[i], right_atoms=[i]) for i in range(E)]
            labels_left, labels_right = list(range(E)), list(range(E))
            record["identity_covered_by_baseline"] = True
            record["root_data"] = dict(target=self.N % self.K, inverse=1,
                roots=self.unit_roots, parities=self.cert["unit_root_parities"])
        else:
            m.guard("max_sparse_calls", m.work["sparse_calls"] + 1)
            ci = (2 * E + 1).bit_length()
            # Sum of explicit upper arenas in the immutable helper.  Include
            # every possible event/output and maximum one-comparison scratch.
            arena = sparse.DIAGNOSTIC_BITS + 16384 + 64 * (n + 1)
            arena += E * (2 * (n + 1) + 512)
            arena += (2 * E + 1) * (16 * ci + 2048) + (4 * E + 1) * (4 * ci + 768)
            arena += 2 * E * (64 * (n + 1) + 128 * ci + 32768)
            arena += 2 * E * (ci + 256) + E * 4096
            arena += 8 * E * (n + ci + 1024) + 4096
            m.guard("max_certificate_bits", m.work["certificate_bits"] + arena)
            m.reserve(arena, paid=False)
            m.charge("sparse_diagnostic_prepaid_bit_work", sparse.DIAGNOSTIC_BIT_WORK)
            visits = 2 * E * ((2 * E).bit_length() + 1)
            child_caps = dict(sparse.DEFAULT_CAPS, max_word_bits=n,
                max_input_bits=max(n + 1, 64), max_intermediate_bits=4 * (n + 1) + 16,
                max_atoms=E, max_comparisons=2 * E, max_terms=8 * E,
                max_total_terms=4 * visits, max_member_visits=visits,
                max_heap_pops=4 * E + 1, max_membership_queries=8 * E,
                max_history=2 * E, max_output_components=E,
                max_payload_bits=arena - sparse.DIAGNOSTIC_BITS - 4096,
                max_certificate_bits=arena - sparse.DIAGNOSTIC_BITS - 4096,
                max_bit_work=max(0, m.caps["max_bit_work"] - m.work["charged_bit_work"]))
            record.update(state="entered", child_caps=child_caps, reserved_arena_bits=arena)
            m.work["sparse_calls"] += 1
            child = sparse.acquire_copy_intersection(n, self.atoms, c, 1, caps=child_caps)
            m.work["sparse_returned_calls"] += 1
            record["child"] = child
            if child["status"] == "complete":
                m.work["sparse_complete_calls"] += 1
            retained = child["work"]["certificate_bits"] + sparse.DIAGNOSTIC_BITS + 4096
            assert retained <= arena
            m.release(arena - retained)
            m.work["certificate_bits"] += retained
            record["state"] = "adopted"
            m.work["sparse_adopted_calls"] += 1
            # Returned work and the retained child precede any outer rejection.
            m.charge("sparse_operational_bit_work", child["work"]["charged_bit_work"])
            m.guard("max_certificate_bits", m.work["certificate_bits"])
            if child["status"] == "resource_limit":
                raise Limit("sparse_child_resource_limit")
            if child["status"] != "complete":
                # A helper contract/assertion failure is not a budget cap.
                # Its original status and paid prefix remain in record.child.
                raise ArithmeticError("sparse child failed")
            assert child["work"]["forced_vertices"] == 0
            components = child["certificate"]["components"]
            m.charge("component_label_bit_work", 64 * (E + 1) * (self.ib + 1))
            labels_left, labels_right = [-1] * E, [-1] * E
            for j, component in enumerate(components):
                for i in component["left_atoms"]:
                    labels_left[i] = j
                for i in component["right_atoms"]:
                    labels_right[i] = j
            assert all(x >= 0 for x in labels_left + labels_right)
        m.charge("moved_cell_bit_work", 16 * (E + 1) * (self.ib + 1))
        record.update(state="complete", source_labels=labels_left, target_labels=labels_right,
                      components=components if c == 1 else None, component_count=len(components),
                      moved_nonsingleton_cells=[i for i in self.kept if labels_left[i] != labels_right[i]])
        self.graph_cache[scale_id] = record
        m.work["completed_scales"] += 1
        self.pending_child = None
        return record

    def alignment_row(self, graph, a, b):
        self.stage = "selected_alignment_row"
        self.active = dict(kind="alignment_row", scale_id=graph["scale_id"], components=[a, b])
        components = graph["components"] if graph["child"] is None else graph["child"]["certificate"]["components"]
        coeff = self.rectangle(components[a]["left_atoms"], components[b]["right_atoms"])
        rhs = 0
        if a != b:
            self.m.charge("tensor_incidence_bit_work", self.V + 128)
            coeff ^= self.rectangle(components[b]["left_atoms"], components[a]["right_atoms"])
        else:
            if graph["root_data"] is None:
                inv = self.primitive("inverse", graph["scale"])
                self.m.charge("root_target_bit_work", 16 * (self.n + 1)**2)
                target = self.N * inv % self.K
                roots = self.primitive("roots", target)
                parities = [0] * graph["component_count"]
                for root in roots:
                    self.m.charge("root_lookup_bit_work", 16 * (self.n + self.ib + 1)**2)
                    cell = bisect_right(self.cuts, root // 2) - 1
                    parities[graph["source_labels"][cell]] ^= 1
                graph["root_data"] = dict(inverse=inv, target=target, roots=roots, parities=parities)
            rhs = graph["root_data"]["parities"][a]
        return self.source_row(coeff, rhs, "alignment_diagonal" if a == b else "alignment_polar",
                               scale_id=graph["scale_id"], components=[a, b])

    def combine(self, rows, coefficients, proof=False):
        coeff, constant, known = 0, 0, None
        for i, row in enumerate(rows):
            self.m.charge("target_combination_bit_work", 2 * (self.V + len(rows) + 128))
            if (coefficients >> i) & 1:
                if proof:
                    known = self.xor_node(known, row["proof"])
                coeff ^= row["coeff"]
                constant ^= row["constant"]
        return coeff, constant, known

    def menu_snapshot(self, name, bank, projected):
        self.stage = "menu_" + name
        q = len(self.cert["obligations"])
        self.m.reserve((q + 1) * (6 * self.V + 8 * q + 4096), certificate=True)
        record = dict(state="acquiring", coordinate_space=bank.name, variables=bank.width,
                      known_rank=bank.rank, source_row_end=len(self.cert["rows"]),
                      obligation_reductions=[], relations=[], upper_reduction=None)
        self.cert["menu_progress"][name] = record
        local_basis = {}
        for i, obligation in enumerate(self.cert["obligations"]):
            self.active = dict(kind="obligation_reduction", menu=name, obligation=i)
            original = obligation["full_coeff"]
            vector, correction = self.project(original) if projected else (original, 0)
            coeff, value, proof = bank.reduce(vector, correction)
            reduction = dict(index=i, coeff=coeff, constant=value, proof=proof,
                             initial_correction=correction)
            record["obligation_reductions"].append(reduction)
            local, support, local_value, local_proof = coeff, 1 << i, value, proof
            while local:
                pivot = local.bit_length() - 1
                self.m.charge("local_relation_bit_work", 2 * self.V + 4 * q + 256)
                other = local_basis.get(pivot)
                if other is None:
                    local_basis[pivot] = (local, support, local_value, local_proof)
                    break
                local_proof = self.xor_node(local_proof, other[3])
                local ^= other[0]
                support ^= other[1]
                local_value ^= other[2]
            if not local:
                record["relations"].append(dict(coefficients=support, value=local_value,
                                                  proof=local_proof))
        upper = self.cert["upper"]
        vector, correction = self.project(upper["full_coeff"]) if projected else (upper["full_coeff"], 0)
        residual, constant, proof = bank.reduce(vector, correction)
        joined, joined_value, _ = self.combine(record["obligation_reductions"],
                                              upper["obligation_coefficients"])
        assert joined == residual and joined_value == constant
        witness = None if not residual else bank.witness(vector, residual)
        record["upper_reduction"] = dict(coeff=residual, constant=constant, proof=proof,
                                           initial_correction=correction, witness=witness)
        record.update(state="complete", relation_dimension=len(record["relations"]),
                      defect=q - len(record["relations"]))
        self.one_hot_snapshot(name, record)
        return record

    def one_hot_snapshot(self, name, record):
        """Exact one-pass consequence of original-valued local relations."""
        q = len(self.cert["obligations"])
        self.m.reserve((q + 1) * (4 * self.ib + 1024), certificate=True)
        semantic = dict(state="acquiring", candidate_indices=[], exclusions=[],
                        target_determined=None, target_value=None,
                        readable_dimension=None)
        record["one_hot"] = semantic
        for i in range(q):
            self.active = dict(kind="one_hot_candidate", menu=name, obligation=i)
            excluded = None
            for j, relation in enumerate(record["relations"]):
                self.m.charge("one_hot_bit_work", 4 * (q + self.ib + 128))
                if ((relation["coefficients"] >> i) & 1) != relation["value"]:
                    excluded = j
                    break
            if excluded is None:
                semantic["candidate_indices"].append(i)
            else:
                semantic["exclusions"].append(dict(index=i, relation=excluded))
        candidates = semantic["candidate_indices"]
        if not candidates:
            semantic["state"] = "inconsistent_premise"
            self.cert["inconsistency"] = dict(kind="one_hot", menu=name)
            raise PremiseViolation("no original obligation can carry the promised unique factor")
        self.m.charge("one_hot_bit_work", 8 * (q + 1) * (q + self.ib + 128))
        upper = self.cert["upper"]["obligation_coefficients"]
        value = (upper >> candidates[0]) & 1
        determined = all(((upper >> i) & 1) == value for i in candidates)
        semantic.update(state="complete", target_determined=determined,
                        target_value=value if determined else None,
                        readable_dimension=q - len(candidates) + 1)

    def signature_kernel(self, signatures, q):
        # Highest-pivot equations on the original obligation coordinates.
        self.m.charge("signature_kernel_bit_work", 32 * (q + 1)**3)
        basis = []
        for free in range(q):
            if free in signatures:
                continue
            vector = 1 << free
            for pivot in sorted(signatures):
                if (signatures[pivot] & vector).bit_count() & 1:
                    vector ^= 1 << pivot
            basis.append(vector)
        return basis

    def dual_edges(self, dual):
        edges = []
        for i in range(self.C):
            self.m.charge("dual_support_bit_work", self.W + 128)
            assert ((dual >> (i * self.C + i)) & 1) == 0
            for j in range(i + 1, self.C):
                self.m.charge("dual_support_bit_work", 2 * self.W + 128)
                a = (dual >> (i * self.C + j)) & 1
                assert a == ((dual >> (j * self.C + i)) & 1)
                if a:
                    edges.append((self.kept[i], self.kept[j]))
        return edges

    def scan(self, event, edges):
        for scale_id in range(len(self.cert["scales"])):
            graph = self.graph(scale_id)
            self.stage = "separator_scan"
            self.active = dict(kind="bins", separator=event["id"], scale_id=scale_id, edge=0)
            count = graph["component_count"]
            scratch = 8 * count * count + 4096
            self.m.reserve(scratch)
            bins = None
            try:
                self.m.charge("bin_initialization_bit_work", 64 * (count * count + 1))
                bins = bytearray(count * count)
                left, right = graph["source_labels"], graph["target_labels"]
                for edge_id, (i, j) in enumerate(edges):
                    self.active["edge"] = edge_id
                    updates = self.m.work.get("bin_updates", 0) + 2
                    self.m.guard("max_bin_updates", updates)
                    self.m.charge("bin_update_bit_work", 64 * (self.ib + 1)**2)
                    a, b = sorted((left[i], right[j]))
                    c, d = sorted((left[j], right[i]))
                    bins[a * count + b] ^= 1
                    bins[c * count + d] ^= 1
                    self.m.work["bin_updates"] = updates
                self.m.charge("bin_search_bit_work", 64 * (count * count + 1))
                hit = next((i for i, value in enumerate(bins) if value), None)
                event["scales_completed"] = scale_id + 1
                if hit is not None:
                    a, b = divmod(hit, count)
                    event["hit"] = dict(scale_id=scale_id, left_component=a, right_component=b)
                    return graph, a, b
            finally:
                del bins
                self.m.release(scratch)
        return None

    def separation(self):
        self.stage = "separator"
        initial = self.cert["menu_progress"]["B"]["obligation_reductions"]
        q = len(initial)
        self.m.reserve((q + 1) * (2 * self.W + 4096) + 8 * (q + 1)**2, certificate=True)
        working = [dict(row) for row in initial]
        self.cert["working_obligation_reductions"] = working
        signatures = {}
        current = None
        upper = self.cert["upper"]["obligation_coefficients"]
        while True:
            if current is None:
                candidates = self.signature_kernel(signatures, q)
                self.m.charge("upper_signature_bit_work", 8 * (q + 1)**2)
                if all((row & upper).bit_count() % 2 == 0 for row in signatures.values()):
                    candidates = [upper] + candidates
                for candidate in candidates:
                    residual, _, _ = self.combine(working, candidate)
                    if residual:
                        current = candidate
                        break
                if current is None:
                    break
            residual, _, _ = self.combine(working, current)
            if not residual:
                current = None
                continue
            self.stage = "separator_dual"
            self.m.guard("max_separator_events", len(self.cert["separator_events"]) + 1)
            self.m.reserve(3 * self.W + 4 * q + 16 * self.ib + 8192, certificate=True)
            event = dict(id=len(self.cert["separator_events"]), coefficients=current,
                         remainder=residual, dual=None, scales_completed=0, hit=None,
                         selected_row=None, update_cursor=0, state="dual")
            self.cert["separator_events"].append(event)
            dual = self.projected.witness(residual, residual)
            event["dual"] = dual
            scratch = (self.W + 1) * (8 * self.ib + 512)
            self.m.reserve(scratch)
            edges = None
            try:
                edges = self.dual_edges(dual)
                event.update(state="scan", supported_edges=len(edges))
                hit = self.scan(event, edges)
            finally:
                del edges
                self.m.release(scratch)
            if hit is not None:
                graph, a, b = hit
                rank = self.projected.rank
                row_id = self.alignment_row(graph, a, b)
                event.update(state="row_committed", selected_row=row_id)
                row = self.cert["rows"][row_id]
                self.m.charge("hit_verification_bit_work", 2 * self.W + 128)
                assert (row["projection"]["coeff"] & dual).bit_count() & 1
                assert self.projected.rank == rank + 1
                entry = row["projected_reduction"]
                for i, target in enumerate(working):
                    self.active = dict(kind="target_pivot_update", separator=event["id"], obligation=i)
                    self.m.charge("target_pivot_update_bit_work", self.W + 128)
                    if (target["coeff"] >> entry["pivot"]) & 1:
                        proof = self.xor_node(target["proof"], entry["proof"])
                        self.m.charge("target_pivot_update_bit_work", 2 * self.W + 128)
                        target.update(coeff=target["coeff"] ^ entry["coeff"],
                                      constant=target["constant"] ^ entry["rhs"], proof=proof)
                    event["update_cursor"] = i + 1
                event["state"] = "hit_complete"
                # Retry this same coefficient vector after the new pivot.
            else:
                signature = 0
                for i, target in enumerate(working):
                    self.m.charge("dual_signature_bit_work", 2 * self.W + q + 128)
                    if (target["coeff"] & dual).bit_count() & 1:
                        signature |= 1 << i
                assert (signature & current).bit_count() & 1
                reduced = signature
                while reduced:
                    self.m.charge("signature_elimination_bit_work", 4 * q + 128)
                    pivot = reduced.bit_length() - 1
                    if pivot not in signatures:
                        break
                    reduced ^= signatures[pivot]
                assert reduced
                self.m.reserve(self.W + 4 * q + 4096, certificate=True)
                signatures[reduced.bit_length() - 1] = reduced
                self.cert["dual_signatures"].append(dict(signature=signature,
                    reduced_signature=reduced, dual=dual, separator=event["id"]))
                event["state"] = "full_menu_dual"
                current = None
        snapshot = self.menu_snapshot("C", self.projected, True)
        assert snapshot["relation_dimension"] == q - len(signatures)
        for i, reduction in enumerate(snapshot["obligation_reductions"]):
            assert reduction["coeff"] == working[i]["coeff"]
            assert reduction["constant"] == working[i]["constant"]
        upper_record = snapshot["upper_reduction"]
        if upper_record["coeff"]:
            selected = next(row for row in self.cert["dual_signatures"]
                            if (row["signature"] & upper).bit_count() & 1)
            upper_record["witness"] = selected["dual"]
            upper_record["full_menu_separator"] = selected["separator"]
        else:
            assert all((row["signature"] & upper).bit_count() % 2 == 0
                       for row in self.cert["dual_signatures"])
        snapshot["complete_menu_relation_certified"] = True

    def finish(self):
        self.stage = "finalization"
        self.m.charge("finalization_bit_work", 16384 + 32 * self.V)
        for name, record in self.cert["menu_progress"].items():
            assert record["state"] == "complete"
            upper = record["upper_reduction"]
            self.menus[name] = dict(variables=record["variables"],
                materialized_known_rank=record["known_rank"],
                relation_dimension=record["relation_dimension"], defect=record["defect"],
                target_determined=not upper["coeff"],
                target_value=upper["constant"] if not upper["coeff"] else None,
                value_proof=upper["proof"], homogeneous_witness=upper["witness"],
                candidate_indices=record["one_hot"]["candidate_indices"],
                semantic_target_determined=record["one_hot"]["target_determined"],
                semantic_target_value=record["one_hot"]["target_value"],
                semantic_readable_dimension=record["one_hot"]["readable_dimension"])
        assert self.menus["A"]["relation_dimension"] <= self.menus["B"]["relation_dimension"]
        assert self.menus["B"]["relation_dimension"] <= self.menus["C"]["relation_dimension"]
        self.stage, self.active = "complete", None
        return self.result("complete")

    def run(self, N):
        self.geometry(N)
        self.point_setup()
        self.baseline()
        self.menu_snapshot("A", self.full, False)
        self.menu_snapshot("B", self.projected, True)
        self.catalogue()
        self.separation()
        return self.finish()


def readout_first_upper_prefix(N, caps=None):
    """Exact A/B/C first-prefix test under a supplied semiprime premise.

    A complete C result certifies all local target relations for the entire
    implicit alignment family. It does not return that family's global rank.
    Bad cap dictionaries raise before entry; all ordinary resource outcomes
    retain their paid prefix and omit final menu/target-answer fields.
    """
    state = Readout(caps)
    try:
        return state.run(N)
    except Limit as error:
        return state.result("resource_limit", str(error))
    except Inconsistent as error:
        return state.result("inconsistent_selected_rows", str(error))
    except PremiseViolation as error:
        return state.result("inconsistent_semiprime_premise", str(error))
    except ValueError:
        return state.result("invalid_input", "odd promised input/cap contract violated")
    except (ArithmeticError, AssertionError, MemoryError):
        return state.result("internal_error", "internal arithmetic or allocation failure")


