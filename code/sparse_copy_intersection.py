#!/usr/bin/env python3
"""Exact, capped intersection of two scaled disjoint-interval atom spaces.

Source-only prototype: no CLI, domain enumeration, fingerprints, or count
preflight.  Complete components describe a basis; resource prefixes are
certificates of committed operations only.  The integer boundary test is
explained in notes/sparse-copy-component-acquisition.md.
"""

import heapq

from inverse_involution_parity import inverse_odd_mod_power_two


SCHEMA = "sparse-copy-intersection-v1"
DEFAULT_CAPS = {
    "max_word_bits": 8192,
    "max_input_bits": 16384,
    "max_intermediate_bits": 65536,
    "max_atoms": 16384,
    "max_comparisons": 32768,
    "max_terms": 131072,
    "max_total_terms": 8388608,
    "max_member_visits": 2097152,
    "max_heap_pops": 131072,
    "max_membership_queries": 131072,
    "max_history": 32768,
    "max_output_components": 16384,
    "max_payload_bits": 536870912,
    "max_certificate_bits": 268435456,
    "max_bit_work": 10**18,
}

# Fixed, independently prepaid diagnostic/header allowance, including capped
# outcomes with max_payload_bits or max_bit_work equal to zero.  It is not an
# allocation loophole for inputs, comparison tables, or output components.
DIAGNOSTIC_BITS = 32768
DIAGNOSTIC_BIT_WORK = 131072


class ResourceLimit(Exception):
    pass


def _caps(overrides):
    result = dict(DEFAULT_CAPS)
    if overrides is None:
        return result
    if type(overrides) is not dict or len(overrides) > len(result):
        raise ValueError("caps must be a bounded dictionary")
    for key, value in overrides.items():
        if type(key) is not str or len(key) > 64 or key not in result:
            raise ValueError("unknown cap")
        if type(value) is not int or value < 0 or value.bit_length() > 64:
            raise ValueError("caps must be nonnegative integers of at most 64 bits")
        result[key] = value
    return result


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.rejected = None
        self.work = {
            "charged_bit_work": 0,
            "diagnostic_prepaid_bit_work": DIAGNOSTIC_BIT_WORK,
            "diagnostic_reserved_bits": DIAGNOSTIC_BITS,
            "live_payload_bits": 0,
            "peak_payload_bits": 0,
            "certificate_bits": 0,
            "maximum_input_bits": 0,
            "validated_atoms": 0,
            "helper_calls": 0,
            "helper_completed_calls": 0,
            "comparisons_entered": 0,
            "comparisons_completed": 0,
            "committed_events": 0,
            "selected_atom_visits": 0,
            "output_atom_visits": 0,
            "raw_terms": 0,
            "grouped_terms": 0,
            "heap_pops": 0,
            "membership_queries_entered": 0,
            "membership_queries_completed": 0,
            "sealed_vertices": 0,
            "forced_vertices": 0,
            "active_components": 0,
        }

    def guard(self, key, value):
        if value > self.caps[key]:
            self.rejected = {"cap": key, "requested": value,
                             "limit": self.caps[key]}
            raise ResourceLimit(key)

    def charge(self, key, value):
        # An unsuccessful precharge is retained and labelled by rejected;
        # the operation it would have authorized is not performed.
        self.work[key] = self.work.get(key, 0) + value
        self.work["charged_bit_work"] += value
        self.guard("max_bit_work", self.work["charged_bit_work"])

    def reserve(self, value, *, certificate=False):
        total = self.work["live_payload_bits"] + value
        cert = self.work["certificate_bits"] + (value if certificate else 0)
        self.guard("max_payload_bits", total)
        self.guard("max_certificate_bits", cert)
        self.charge("allocation_bit_work", value)
        self.work["live_payload_bits"] = total
        self.work["peak_payload_bits"] = max(self.work["peak_payload_bits"], total)
        self.work["certificate_bits"] = cert

    def release(self, value):
        self.work["live_payload_bits"] -= value
        assert self.work["live_payload_bits"] >= 0

    def integer(self, value):
        if type(value) is not int:
            raise ValueError("integer input required")
        width = max(1, value.bit_length())
        self.work["maximum_input_bits"] = max(self.work["maximum_input_bits"], width)
        self.guard("max_input_bits", width)
        self.guard("max_intermediate_bits", width)
        self.charge("input_validation_bit_work", width + 64)
        return width


class Intersection:
    def __init__(self, caps):
        self.meter = Meter(caps)
        self.stage = "validation"
        self.active_operation = None
        self.pending = None
        self.helper_work = {}
        self.certificate = {"input": {"atoms": []}, "normalization": {},
                            "history": [], "components": []}

    def result(self, status, reason=None):
        result = {"schema": SCHEMA, "status": status, "reason": reason,
                  "stage": self.stage, "active_operation": self.active_operation,
                  "caps": self.meter.caps, "work": self.meter.work,
                  "helper_work": self.helper_work, "rejected": self.meter.rejected,
                  "certificate": self.certificate, "pending": self.pending}
        if status == "complete":
            result["intersection_dimension"] = len(self.certificate["components"])
            result["all_vertices_classified"] = True
        return result

    def inverse(self, value, name):
        meter = self.meter
        self.active_operation = name
        # The immutable helper's entire Newton tower and final verification
        # are prepaid.  Returned helper counters are descriptive, not added
        # again to charged_bit_work.  Its arithmetic uses at most 4(n+1) bits.
        meter.charge("inverse_prepaid_bit_work", 128 * (self.bits + 1)**2)
        meter.work["helper_calls"] += 1
        answer = inverse_odd_mod_power_two(value, self.bits, work=self.helper_work)
        meter.work["helper_completed_calls"] += 1
        self.certificate["normalization"][name] = answer
        return answer

    def initialize(self, bits, atoms, left_scale, right_scale):
        meter = self.meter
        # Width parameters and cap values share a bounded metadata encoding.
        # Otherwise rejecting an enormous bits integer could itself retain
        # that integer in rejected.requested beyond the fixed header budget.
        if type(bits) is not int or bits.bit_length() > 64:
            raise ValueError("bits parameter must fit 64 bits")
        meter.integer(bits)
        if bits < 1:
            raise ValueError("bits must be positive")
        meter.guard("max_word_bits", bits)
        meter.guard("max_intermediate_bits", 4 * (bits + 1) + 16)
        self.bits = bits
        if type(atoms) not in (list, tuple):
            raise ValueError("atoms must be a list or tuple")
        self.r = len(atoms)
        meter.guard("max_atoms", self.r)
        self.ib = max(1, (2 * self.r + 1).bit_length())
        lw, rw = meter.integer(left_scale), meter.integer(right_scale)
        meter.charge("input_validation_bit_work", lw + rw + 128)
        if left_scale % 2 != 1 or right_scale % 2 != 1:
            raise ValueError("scales must be odd")
        # Fixed-width arithmetic workspace is retained for the whole run.
        # Raw-input normalization additionally reserves its actual widths.
        meter.reserve(32 * (bits + 1) + 4096)
        scratch = 8 * (lw + rw + bits + 1) + 1024
        meter.reserve(scratch)
        try:
            meter.reserve(lw + rw + 16 * (bits + 1) + 4096, certificate=True)
            meter.charge("normalization_bit_work", 8 * (lw + rw + bits + 1)**2)
            self.K = 1 << bits
            self.P = self.K >> 1
            self.mask = self.P - 1
            self.a = left_scale % self.K
            self.b = right_scale % self.K
            self.certificate["input"].update(bits=bits, expected_atoms=self.r,
                                              left_scale=left_scale,
                                              right_scale=right_scale)
            self.certificate["normalization"].update(
                modulus=self.K, index_domain=self.P,
                left_scale=self.a, right_scale=self.b)
        finally:
            meter.release(scratch)
        self.atoms = self.certificate["input"]["atoms"]
        previous = 0
        for index, atom in enumerate(atoms):
            self.active_operation = {"kind": "validate_atom", "index": index}
            if type(atom) not in (list, tuple) or len(atom) != 2:
                raise ValueError("an atom must be an endpoint pair")
            lo, hi = atom
            low_width, high_width = meter.integer(lo), meter.integer(hi)
            meter.charge("input_validation_bit_work", 8 * (low_width + high_width + bits + 1))
            if not 0 <= lo < hi <= self.P or lo < previous:
                raise ValueError("atoms must be nonempty, ordered and disjoint in the index domain")
            meter.reserve(2 * (bits + 1) + 512, certificate=True)
            self.atoms.append((lo, hi))
            previous = hi
            meter.work["validated_atoms"] += 1
        self.stage = "normalization"
        binv = self.inverse(self.b, "right_inverse")
        meter.charge("normalization_bit_work", 8 * (bits + 1)**2)
        self.beta = (binv * self.a) % self.K
        self.offset = (self.beta - 1) // 2
        self.certificate["normalization"].update(beta=self.beta, offset=self.offset)
        self.beta_inverse = self.inverse(self.beta, "relative_inverse")
        self.stage = "components"
        self.active_operation = "initialize_components"
        total = 2 * self.r
        self.OUT = total
        # Eight runtime arrays and a queue arena covering every initial entry
        # and every possible merge insertion.  Stale entries are retained in
        # this bound; heap pops are separately charged.
        arena = (total + 1) * (16 * self.ib + 2048)
        arena += (2 * total + 1) * (4 * self.ib + 768)
        meter.reserve(arena)
        meter.charge("component_initialization_bit_work", arena)
        self.parent = list(range(total + 1))
        self.size = [1] * total + [0]
        self.minimum = list(range(total + 1))
        self.head = list(range(total + 1))
        self.tail = list(range(total + 1))
        self.next = [-1] * (total + 1)
        self.active = [True] * total + [False]
        self.sealed = [False] * (total + 1)
        self.heap = [(1, i, i) for i in range(total)]
        # The initial list is already in heap order.
        self.active_count = total
        meter.work["active_components"] = total
        self.active_operation = None

    def find(self, vertex):
        meter = self.meter
        while True:
            meter.charge("component_lookup_bit_work", self.ib + 64)
            parent = self.parent[vertex]
            if parent == vertex:
                return vertex
            vertex = parent

    def atom_at(self, value):
        lo, hi = 0, self.r
        while lo < hi:
            self.meter.charge("interval_lookup_bit_work", self.bits + self.ib + 64)
            mid = (lo + hi) // 2
            if self.atoms[mid][0] <= value:
                lo = mid + 1
            else:
                hi = mid
        if lo:
            self.meter.charge("interval_lookup_bit_work", self.bits + self.ib + 64)
            if value < self.atoms[lo - 1][1]:
                return lo - 1
        return None

    def pop_smallest(self):
        meter = self.meter
        while self.heap:
            meter.guard("max_heap_pops", meter.work["heap_pops"] + 1)
            meter.charge("queue_bit_work", 16 * (self.ib + 1)**2)
            size, minimum, root = heapq.heappop(self.heap)
            meter.work["heap_pops"] += 1
            if (self.parent[root] == root and self.active[root]
                    and size == self.size[root] and minimum == self.minimum[root]):
                return root
        raise AssertionError("active component missing from queue")

    def probe(self, index, root):
        meter = self.meter
        meter.guard("max_membership_queries", meter.work["membership_queries_entered"] + 1)
        meter.work["membership_queries_entered"] += 1
        self.active_operation = {"kind": "membership", "index": index}
        meter.charge("membership_arithmetic_bit_work", 16 * (self.bits + 1)**2)
        left_index = ((self.beta_inverse * (2 * index + 1)) % self.K - 1) // 2
        left_atom, right_atom = self.atom_at(left_index), self.atom_at(index)
        left_vertex = left_atom
        right_vertex = None if right_atom is None else self.r + right_atom
        left_root = self.OUT if left_vertex is None else self.find(left_vertex)
        right_root = self.OUT if right_vertex is None else self.find(right_vertex)
        value = int(right_root == root) - int(left_root == root)
        record = {"index": index, "left_index": left_index,
                  "left_atom": left_atom, "right_atom": right_atom,
                  "left_root": left_root, "right_root": right_root, "difference": value}
        self.pending["probes"].append(record)
        meter.work["membership_queries_completed"] += 1
        return record

    def boundary(self, root):
        meter = self.meter
        count = self.size[root]
        term_count = 4 * count
        meter.guard("max_terms", term_count)
        meter.guard("max_total_terms", meter.work["raw_terms"] + term_count)
        meter.guard("max_member_visits", meter.work["selected_atom_visits"] + count)
        scratch = term_count * (self.bits + self.ib + 1024) + 4096
        meter.reserve(scratch)
        terms = None
        try:
            terms = []
            vertex = self.head[root]
            while vertex != -1:
                self.active_operation = {"kind": "boundary_atom", "vertex": vertex}
                meter.charge("boundary_bit_work", 32 * (self.bits + 1)**2 + 32 * (self.ib + 1))
                lo, hi = self.atoms[vertex % self.r]
                if vertex < self.r:
                    low = (self.offset + self.beta * lo) & self.mask
                    high = (self.offset + self.beta * hi) & self.mask
                    terms.extend(((low, -1), (high, 1),
                                  ((low + 1) & self.mask, 1), ((high + 1) & self.mask, -1)))
                else:
                    terms.extend(((lo & self.mask, 1), (hi & self.mask, -1),
                                  ((lo + self.beta) & self.mask, -1),
                                  ((hi + self.beta) & self.mask, 1)))
                meter.work["raw_terms"] += 4
                meter.work["selected_atom_visits"] += 1
                self.pending["boundary_atoms_completed"] += 1
                vertex = self.next[vertex]
            assert len(terms) == term_count
            self.active_operation = "sort_boundary"
            meter.charge("boundary_sort_bit_work",
                         16 * term_count * (term_count.bit_length() + 1)
                         * (self.bits + self.ib + 1))
            terms.sort()
            self.pending["boundary_sorted"] = True
            # Pay for the entire grouping scan before even its equality
            # comparisons; an early nonzero group can use only a prefix.
            meter.charge("boundary_group_bit_work",
                         16 * term_count * (self.bits + self.ib + 1))
            i = 0
            while i < term_count:
                exponent = terms[i][0]
                coefficient = 0
                while i < term_count and terms[i][0] == exponent:
                    coefficient += terms[i][1]
                    i += 1
                    meter.work["grouped_terms"] += 1
                    self.pending["grouped_terms"] += 1
                self.pending["groups_checked"] += 1
                if coefficient:
                    self.pending["boundary_nonzero"] = {"index": exponent, "coefficient": coefficient}
                    return exponent
            self.pending["boundary_zero"] = True
            return None
        finally:
            # Delete the live arrays before releasing their logical arena.
            del terms
            meter.release(scratch)

    def seal_members(self, root):
        meter = self.meter
        count = self.size[root]
        meter.guard("max_output_components", len(self.certificate["components"]) + 1)
        meter.reserve(count * (self.ib + 256) + 4096, certificate=True)
        meter.charge("output_member_bit_work", count * (8 * self.ib + 256))
        left, right = [], []
        vertex = self.head[root]
        while vertex != -1:
            (left if vertex < self.r else right).append(vertex if vertex < self.r else vertex - self.r)
            meter.work["output_atom_visits"] += 1
            vertex = self.next[vertex]
        return {"id": len(self.certificate["components"]), "root": root,
                "minimum": self.minimum[root], "size": count,
                "left_atoms": left, "right_atoms": right}

    def compare(self, root):
        meter = self.meter
        meter.guard("max_comparisons", meter.work["comparisons_entered"] + 1)
        meter.guard("max_history", len(self.certificate["history"]) + 1)
        # Includes all four completed probes, pending decision and event keys.
        # The pending dictionary becomes the committed history record in place.
        meter.reserve(64 * (self.bits + 1) + 128 * self.ib + 32768, certificate=True)
        meter.charge("comparison_metadata_bit_work", 2048 + 32 * self.ib)
        self.pending = {"event": len(self.certificate["history"]), "root": root,
                        "size": self.size[root], "minimum": self.minimum[root],
                        "boundary_atoms_completed": 0, "boundary_sorted": False,
                        "grouped_terms": 0, "groups_checked": 0,
                        "boundary_zero": False, "boundary_nonzero": None,
                        "probes": [], "decision": None, "prepared_component": None}
        meter.work["comparisons_entered"] += 1
        index = self.boundary(root)
        witness = None
        if index is None:
            candidate = self.probe(0, root)
            if candidate["difference"]:
                witness = candidate
        else:
            for shift in (0, 1, self.beta, 1 + self.beta):
                candidate = self.probe((index - shift) & self.mask, root)
                if candidate["difference"]:
                    witness = candidate
                    break
            assert witness is not None
        meter.work["comparisons_completed"] += 1
        component = None
        if witness is None:
            decision = {"kind": "seal", "component": len(self.certificate["components"])}
            self.pending["decision"] = decision
            component = self.seal_members(root)
            self.pending["prepared_component"] = component
        else:
            meter.charge("witness_point_bit_work", 8 * (self.bits + 1)**2)
            point = self.b * (2 * witness["index"] + 1) % self.K
            other = witness["left_root"] if witness["right_root"] == root else witness["right_root"]
            assert other != root
            if other != self.OUT:
                assert not self.sealed[other]
                assert self.active[other] and self.size[other] >= self.size[root]
            decision = {"kind": "force" if other == self.OUT else "merge",
                        "other": other, "point": point}
            self.pending["decision"] = decision
        # All cap checks, memory reservations and preparation happen above or
        # in this final precharge.  No cap check interrupts the commit below.
        self.active_operation = "commit_event"
        meter.charge("commit_bit_work", 8192 + 64 * (self.ib + 1)**2)
        selected_size = self.size[root]
        if decision["kind"] == "seal":
            self.active[root] = False
            self.sealed[root] = True
            self.certificate["components"].append(component)
            self.pending["prepared_component"] = None
            meter.work["sealed_vertices"] += selected_size
        elif decision["kind"] == "force":
            self.parent[root] = self.OUT
            self.active[root] = False
            self.size[self.OUT] += selected_size
            meter.work["forced_vertices"] += selected_size
        else:
            other = decision["other"]
            keep, drop = other, root
            if self.size[other] == self.size[root] and self.minimum[root] < self.minimum[other]:
                keep, drop = root, other
            self.parent[drop] = keep
            self.active[drop] = False
            self.next[self.tail[keep]] = self.head[drop]
            self.tail[keep] = self.tail[drop]
            self.size[keep] += self.size[drop]
            self.minimum[keep] = min(self.minimum[keep], self.minimum[drop])
            decision.update(keep=keep, drop=drop)
            heapq.heappush(self.heap, (self.size[keep], self.minimum[keep], keep))
        self.active_count -= 1
        meter.work["active_components"] = self.active_count
        self.certificate["history"].append(self.pending)
        meter.work["committed_events"] += 1
        self.pending = None
        self.active_operation = None

    def run(self, bits, atoms, left_scale, right_scale):
        self.initialize(bits, atoms, left_scale, right_scale)
        self.stage = "acquisition"
        while self.active_count:
            self.active_operation = "select_smallest"
            root = self.pop_smallest()
            self.active_operation = {"kind": "selected", "root": root,
                                     "size": self.size[root]}
            self.compare(root)
        self.stage = "finalization"
        self.active_operation = "complete_answer"
        meter = self.meter
        meter.charge("finalization_bit_work", 2048 + 8 * self.ib)
        assert meter.work["sealed_vertices"] + meter.work["forced_vertices"] == 2 * self.r
        assert meter.work["committed_events"] <= 2 * self.r
        self.stage = "complete"
        self.active_operation = None
        return self.result("complete")


def acquire_copy_intersection(bits, odd_index_atoms, left_scale, right_scale, caps=None):
    """Acquire the exact pairwise intersection basis, or a paid prefix.

    Atoms are ordered disjoint nonempty half-open intervals in [0,2^(bits-1)).
    Adjacent atoms remain distinct.  Complete basis records are stored once
    in certificate.components; each gives left/right original atom labels.
    A resource_limit/invalid_input result never includes a final dimension.
    Bad cap dictionaries raise ValueError before an invocation is created.
    All other expected failures retain the invocation's bounded work prefix.
    """
    state = Intersection(_caps(caps))
    try:
        return state.run(bits, odd_index_atoms, left_scale, right_scale)
    except ResourceLimit as error:
        return state.result("resource_limit", str(error))
    except ValueError:
        return state.result("invalid_input", "input contract violated")
    except (ArithmeticError, AssertionError, MemoryError):
        return state.result("error", "internal arithmetic or allocation failure")
