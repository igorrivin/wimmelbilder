"""Auxiliary-partition extension of the immutable retained core.

No producer or arithmetic helper runs at import. A conditional length class
requires an additional factor-in-class premise; a false class is not certified
empty by any status. The caller verifies every proposed proper divisor.
"""
import math

import retained_prefix_alignment_readout as retained


frozen = retained.frozen
SCHEMA = "auxiliary-prefix-alignment-readout-v1"
DEFAULT_CAPS = dict(retained.DEFAULT_CAPS, max_auxiliary_endpoints=4096)


class Meter(retained.Meter):
    def __init__(self, overrides):
        if overrides is not None:
            if type(overrides) is not dict or len(overrides) > len(DEFAULT_CAPS):
                raise ValueError("bounded cap dictionary required")
            for key, value in overrides.items():
                if type(key) is not str or len(key) > 64 or key not in DEFAULT_CAPS:
                    raise ValueError("unknown cap")
                if type(value) is not int or value < 0 or value.bit_length() > 64:
                    raise ValueError("caps must be nonnegative 64-bit integers")
        inherited = None if overrides is None else {
            key: value for key, value in overrides.items()
            if key != "max_auxiliary_endpoints"}
        super().__init__(inherited)
        self.caps["max_auxiliary_endpoints"] = (DEFAULT_CAPS["max_auxiliary_endpoints"]
            if overrides is None else overrides.get("max_auxiliary_endpoints",
                DEFAULT_CAPS["max_auxiliary_endpoints"]))


class AuxiliaryReadout(retained.RetainedReadout):
    def __init__(self, caps):
        # Reuse the exact inherited state shape with one extended meter;
        # do not allocate a parent state or pay a second diagnostic header.
        self.m = Meter(caps)
        self.stage, self.active = "input", None
        self.primitive_work = {}
        self.pending_child = None
        self.menus = {}
        self.cert = dict(input=None, geometry=None, point_data=None,
            primitive_records=[], catalogue=[], scales=[], graphs=[],
            rows=[], proof_nodes=[], obligations=[], upper=None,
            original_zero_maps=[], baseline_row_end=None, menu_progress={},
            separator_events=[], dual_signatures=[], inconsistency=None,
            cut_input=None, retained_semantics=None)

    def result(self, status, reason=None):
        result = super().result(status, reason)
        result["schema"] = SCHEMA
        request = self.cert["cut_input"]
        result["scope"] = ("Original safe source-label queries embedded in an auxiliary-refined "
            "full partition. Unconditioned A/B/C menus and separately conditioned retained "
            "semantics. Formal witnesses need not be inverse graphs.")
        result["class_premise"] = dict(
            mode=None if request is None else request["mode"],
            class_h=None if request is None else request["class_h"],
            source_domain=None if request is None else request["source_domain"],
            truth_checked=False,
            condition="In conditional_class mode the smaller prime belongs to the declared class; supplied, not tested",
            false_class_policy="No outcome certifies a false class empty or validates its count-one premise",
            caller_verification="Return a factor only after checking 1 < d < N and N % d == 0; this core returns no factor")
        return result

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
        raw_cuts, target_cut, raw_auxiliary, exclusions, class_h = self.request
        if type(raw_cuts) not in (list, tuple) or type(raw_auxiliary) not in (list, tuple):
            raise ValueError("concrete source-cut and auxiliary-endpoint lists or tuples required")
        count, auxiliary_count = len(raw_cuts), len(raw_auxiliary)
        # Length guards precede either traversal or retained-list copy.
        m.guard("max_retained_cuts", count)
        m.guard("max_auxiliary_endpoints", auxiliary_count)
        m.reserve(32 * (count + auxiliary_count + 4) * (self.n + 256) + 32768,
                  certificate=True)
        record = dict(state="validating_class", mode=None, class_h=None,
            source_domain=None, retained_cuts=[], target_cut=None,
            auxiliary_endpoints=[], excluded_labels=None, normalized_cuts=None,
            normalized_auxiliary_endpoints=None, auxiliary_index_cuts=None,
            source_label_count=None)
        self.cert["cut_input"] = record
        self.stage = "class_input"
        self.active = dict(kind="class_parameter")
        m.charge("geometry_bit_work", 64 * (self.n + 1)**2)
        S = math.isqrt(N)
        m.charge("geometry_bit_work", 16 * (self.n + 1))
        self.K, self.P = 1 << self.n, 1 << (self.n - 1)
        if class_h is None:
            domain_lo, domain_hi = 2, S
            base_source_bound = self.n
            record["mode"] = "global"
        else:
            if type(class_h) is not int:
                raise ValueError("integer class index or None required")
            width = max(1, class_h.bit_length())
            m.guard("max_input_bits", width)
            m.charge("class_validation_bit_work", 16 * (width + self.n + 1))
            # This guard precedes every exponent-sized allocation.
            if not 1 <= class_h < self.n:
                raise ValueError("class index outside possible source width")
            m.charge("class_geometry_bit_work", 16 * (self.n + 1))
            domain_lo = 1 << class_h
            if domain_lo > S:
                raise ValueError("class starts above source domain")
            domain_hi = min(2 * domain_lo - 1, S)
            base_source_bound = 1
            record.update(mode="conditional_class", class_h=class_h)
        record.update(source_domain=[domain_lo, domain_hi], state="validating_cuts")
        self.stage = "cut_input"
        for i, cut in enumerate(raw_cuts):
            self.active = dict(kind="retained_cut", index=i)
            if type(cut) is not int:
                raise ValueError("integer retained cuts required")
            width = max(1, cut.bit_length())
            m.guard("max_input_bits", width)
            m.charge("cut_validation_bit_work", 16 * (width + self.n + 1))
            if not 2 <= cut <= S + 1:
                raise ValueError("retained cut outside source domain")
            record["retained_cuts"].append(cut)
        for name, value in (("target_cut", target_cut), ("excluded_labels", exclusions)):
            self.active = dict(kind="cut_parameter", name=name)
            if type(value) is not int:
                raise ValueError("integer target and exclusion mask required")
            width = max(1, value.bit_length())
            m.guard("max_input_bits", width)
            m.charge("cut_validation_bit_work", 16 * (width + self.n + 1))
            if name == "target_cut":
                if not 2 <= value <= S + 1:
                    raise ValueError("target cut outside source domain")
            elif value < 0:
                raise ValueError("nonnegative original-label exclusion mask required")
            m.reserve(width + 512, certificate=True)
            record[name] = value
        record["state"] = "validating_auxiliary"
        self.stage = "auxiliary_input"
        for i, endpoint in enumerate(raw_auxiliary):
            self.active = dict(kind="auxiliary_endpoint", index=i)
            if type(endpoint) is not int:
                raise ValueError("integer auxiliary physical endpoints required")
            width = max(1, endpoint.bit_length())
            m.guard("max_input_bits", width)
            m.charge("auxiliary_validation_bit_work", 16 * (width + self.n + 1))
            if not 0 <= endpoint <= self.K:
                raise ValueError("auxiliary endpoint outside full physical domain")
            record["auxiliary_endpoints"].append(endpoint)
        self.stage = "input_normalization"
        self.active = dict(kind="source_and_auxiliary_normalization")
        m.charge("cut_sort_bit_work", 32 * (count + 2)**2 * (self.n + 1))
        normalized = sorted(set(record["retained_cuts"] + [target_cut]))
        record["normalized_cuts"] = normalized
        m.charge("auxiliary_sort_bit_work", 64 * (auxiliary_count + 1)**2 * (self.n + 1))
        normalized_auxiliary = sorted(set(record["auxiliary_endpoints"]))
        record["normalized_auxiliary_endpoints"] = normalized_auxiliary
        auxiliary_indices = sorted(set(endpoint // 2 for endpoint in normalized_auxiliary))
        record.update(state="validated", auxiliary_index_cuts=auxiliary_indices)
        self.excluded_labels = exclusions
        self.stage = "geometry"
        # A class has one initial source interval, not n intervals. Reserve
        # all pre-tensor list/set/sort storage from this bound and raw inputs.
        source_bound = base_source_bound + count + 1
        structures = 16 * (source_bound + auxiliary_count + 8)
        m.reserve(structures * (8 * (self.n + 1) + 2048), certificate=True)
        source, windows, lo, cursor = [], [], domain_lo, 0
        g = dict(state="source", mode=record["mode"], class_h=record["class_h"],
            source_domain=record["source_domain"], bits=self.n, modulus=self.K,
            index_domain=self.P, S=S, cut=target_cut, source=source, windows=windows,
            target=None, target_span=None, target_cuts=None, base_partition_cuts=None,
            auxiliary_index_cuts=auxiliary_indices, partition_cuts=None,
            auxiliary_processed=0,
            source_labels_before_auxiliary=None, source_labels_after_auxiliary=None,
            query_kind="weighted_safe_obligations")
        self.cert["geometry"] = g
        while lo <= domain_hi:
            m.charge("geometry_bit_work", 16 * (self.n + 1)**2)
            hi, start = min(2 * lo - 1, domain_hi), lo
            while cursor < len(normalized) and normalized[cursor] <= lo:
                m.charge("cut_refinement_bit_work", 8 * (self.n + 1))
                cursor += 1
            while cursor < len(normalized) and normalized[cursor] <= hi:
                cut = normalized[cursor]
                self.active = dict(kind="source_split", annulus_left=lo, cut=cut)
                m.charge("cut_refinement_bit_work", 16 * (self.n + 1))
                m.guard("max_source_cells", len(source) + 1)
                source.append((start, cut - 1))
                start, cursor = cut, cursor + 1
            self.active = dict(kind="source_tail", annulus_left=lo, left=start, right=hi)
            m.guard("max_source_cells", len(source) + 1)
            source.append((start, hi))
            lo *= 2
        q = len(source)
        g["source_labels_before_auxiliary"] = q
        m.charge("exclusion_validation_bit_work", q + max(1, exclusions.bit_length()) + 128)
        if exclusions.bit_length() > q:
            raise ValueError("excluded_labels exceeds new original-source label count")
        record.update(state="complete", source_label_count=q)
        g["state"] = "windows"
        for i, (lo, hi) in enumerate(source):
            self.active = dict(kind="safe_window", obligation=i)
            m.charge("geometry_bit_work", 32 * (self.n + 1)**2)
            windows.append(((N + hi - 1) // hi, N // lo))
        self.active = dict(kind="target_partition")
        m.charge("geometry_bit_work", 32 * (self.n + 1)**2)
        blo, bhi = (N + domain_hi - 1) // domain_hi, N // domain_lo
        target_cuts = {blo, bhi + 1}
        for lo, hi in windows:
            m.charge("endpoint_acquisition_bit_work", 16 * (self.n + 1))
            target_cuts.update((lo, hi + 1))
        m.charge("geometry_sort_bit_work", 32 * (len(target_cuts) + 1)**2 * (self.n + 1))
        target_cuts = sorted(target_cuts)
        target = [(lo, hi - 1) for lo, hi in zip(target_cuts, target_cuts[1:])
                  if blo <= lo < hi <= bhi + 1]
        g.update(state="partition", target=target, target_span=[blo, bhi], target_cuts=target_cuts)
        # Index 1 is explicit: conditional classes do not necessarily have
        # physical source endpoint 2, but {1} remains a public singleton.
        index_cuts = {0, 1, self.P}
        for intervals in (source, target):
            for lo, hi in intervals:
                m.charge("endpoint_acquisition_bit_work", 16 * (self.n + 1))
                index_cuts.update((lo // 2, (hi + 1) // 2))
        for endpoint in target_cuts:
            m.charge("endpoint_acquisition_bit_work", 8 * (self.n + 1))
            index_cuts.add(endpoint // 2)
        m.charge("geometry_sort_bit_work", 32 * (len(index_cuts) + 1)**2 * (self.n + 1))
        g["base_partition_cuts"] = sorted(index_cuts)
        self.active = dict(kind="auxiliary_partition", processed=0)
        for i, endpoint in enumerate(auxiliary_indices):
            m.charge("auxiliary_partition_bit_work", 8 * (self.n + 1))
            index_cuts.add(endpoint)
            self.active["processed"] = i + 1
            g["auxiliary_processed"] = i + 1
        m.charge("geometry_sort_bit_work", 32 * (len(index_cuts) + 1)**2 * (self.n + 1))
        self.cuts = sorted(index_cuts)
        self.E = len(self.cuts) - 1
        self.V = self.E * self.E
        g.update(state="partition_complete", partition_cuts=self.cuts,
            source_labels_after_auxiliary=q, cells=self.E, full_variables=self.V)
        m.guard("max_cells", self.E)
        m.guard("max_variables", self.V)
        self.ib = max(1, (max(self.V, m.caps["max_rows"], m.caps["max_proof_nodes"]) + 1).bit_length())
        # Include every actual cell-incidence list, including source masks
        # split by auxiliary cuts, before making those lists.
        incidence_lists = q + len(target)
        m.reserve(64 * (self.V + self.n + self.ib + 128) +
                  (self.V + self.E + 1) * (8 * self.ib + 1024) +
                  (incidence_lists + 1) * (self.E + 1) * (self.ib + 256),
                  certificate=True)
        m.charge("partition_mapping_bit_work", 32 * (self.E + 1) * (self.n + self.ib + 1))
        self.atoms = list(zip(self.cuts, self.cuts[1:]))
        self.point_cells = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo == 1]
        self.kept = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo != 1]
        self.local = [-1] * self.E
        for j, i in enumerate(self.kept):
            self.local[i] = j
        self.C, self.W = len(self.kept), len(self.kept)**2
        m.charge("target_incidence_bit_work", 16 * (q + 1) * (q + self.n + 1))
        coefficients = sum(1 << i for i, (lo, hi) in enumerate(source) if lo >= target_cut)
        g.update(point_cells=self.point_cells, kept_cells=self.kept,
                 upper_coefficients=coefficients, state="incidences")
        self.source_ids, self.target_ids = [], []
        g["source_cells"], g["target_cells"] = self.source_ids, self.target_ids
        for i, interval in enumerate(source):
            self.active = dict(kind="source_incidence", index=i)
            self.source_ids.append(self.interval_ids(*interval))
        for i, interval in enumerate(target):
            self.active = dict(kind="target_incidence", index=i)
            self.target_ids.append(self.interval_ids(*interval))
        g["state"] = "complete"


def readout_auxiliary_prefix(N, retained_cuts, target_cut, auxiliary_endpoints=(),
                            excluded_labels=0, class_h=None, caps=None):
    """Exact global/conditional-class safe queries on a refined full domain.

    Auxiliary boundaries never split original source labels. Class count-one
    and supplied original-valued exclusions are premises, not checked facts.
    Bad caps raise before entry. All other outcomes retain their paid prefix.
    """
    state = AuxiliaryReadout(caps)
    state.request = (retained_cuts, target_cut, auxiliary_endpoints, excluded_labels, class_h)
    try:
        return state.run(N)
    except frozen.Limit as error:
        return state.result("resource_limit", str(error))
    except frozen.Inconsistent as error:
        return state.result("inconsistent_selected_rows", str(error))
    except frozen.PremiseViolation as error:
        return state.result("inconsistent_semiprime_premise", str(error))
    except ValueError:
        return state.result("invalid_input", "odd input/class/source-cut/auxiliary/exclusion contract violated")
    except (ArithmeticError, AssertionError, MemoryError):
        return state.result("internal_error", "internal arithmetic or allocation failure")
