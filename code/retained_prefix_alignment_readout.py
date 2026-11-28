"""Source-only retained-cut readout using the immutable complete-alignment core.

Importing this module performs no arithmetic or producer calls.  Supplied
exclusions are additional original-valued premises, never inferred facts.
The unconditioned A/B/C menus and conditioned semantic results are separate.
"""
from bisect import bisect_right
import math

import prefix_alignment_readout as frozen


SCHEMA = "retained-prefix-alignment-readout-v1"
DEFAULT_CAPS = dict(frozen.DEFAULT_CAPS, max_retained_cuts=4096)


class Meter(frozen.Meter):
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
            key: value for key, value in overrides.items() if key != "max_retained_cuts"}
        super().__init__(inherited)
        self.caps["max_retained_cuts"] = (DEFAULT_CAPS["max_retained_cuts"]
            if overrides is None else overrides.get("max_retained_cuts", DEFAULT_CAPS["max_retained_cuts"]))


class RetainedReadout(frozen.Readout):
    def __init__(self, caps):
        # Same initial state as the frozen class, with a separately validated
        # extended meter. No parent meter or diagnostic header is duplicated.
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
        result["scope"] = ("Retained safe-annulus refinement and weighted safe-obligation query. "
            "Unconditioned full-partition A/B/C menus; separately conditioned retained semantics. "
            "Formal witnesses need not be inverse graphs.")
        result["retained_premise"] = ("Every supplied excluded_labels bit names an original "
            "refined obligation of value zero; its prior certificate is supplied externally.")
        if status == "complete":
            result["retained_semantics"] = self.cert["retained_semantics"]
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
        raw_cuts, target_cut, exclusions = self.request
        if type(raw_cuts) not in (list, tuple):
            raise ValueError("concrete retained-cut list or tuple required")
        count = len(raw_cuts)
        m.guard("max_retained_cuts", count)
        # The caller's input objects are external. This pays for retained
        # validated copies, sorted normalization, and bounded token scratch.
        m.reserve(32 * (count + 2) * (self.n + 256) + 8192, certificate=True)
        record = dict(state="validating", retained_cuts=[], target_cut=None,
                      excluded_labels=None, normalized_cuts=None)
        self.cert["cut_input"] = record
        self.stage = "cut_input"
        m.charge("geometry_bit_work", 64 * (self.n + 1)**2)
        S = math.isqrt(N)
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
        m.charge("cut_sort_bit_work", 32 * (count + 2)**2 * (self.n + 1))
        normalized = sorted(set(record["retained_cuts"] + [target_cut]))
        record.update(state="validated", normalized_cuts=normalized)
        self.excluded_labels = exclusions
        self.stage = "geometry"
        # q=O(n+count). This replaces the parent's width-only geometry arena.
        span = self.n + count + 2
        m.reserve(128 * span * (span + 512), certificate=True)
        self.K, self.P = 1 << self.n, 1 << (self.n - 1)
        source, windows, lo, cursor = [], [], 2, 0
        g = dict(state="source", bits=self.n, modulus=self.K, index_domain=self.P,
                 S=S, cut=target_cut, source=source, windows=windows, target=None,
                 target_cuts=None, partition_cuts=None, query_kind="weighted_safe_obligations")
        self.cert["geometry"] = g
        while lo <= S:
            m.charge("geometry_bit_work", 16 * (self.n + 1)**2)
            hi, start = min(2 * lo - 1, S), lo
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
            m.guard("max_source_cells", len(source) + 1)
            source.append((start, hi))
            lo *= 2
        q = len(source)
        m.charge("exclusion_validation_bit_work", q + max(1, exclusions.bit_length()) + 128)
        if exclusions.bit_length() > q:
            raise ValueError("excluded_labels exceeds new original-source label count")
        record.update(state="complete", source_label_count=q)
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
        m.reserve(64 * (self.V + self.n + self.ib + 128) +
                  (self.V + self.E + 1) * (8 * self.ib + 1024))
        self.atoms = list(zip(self.cuts, self.cuts[1:]))
        self.point_cells = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo == 1]
        self.kept = [i for i, (lo, hi) in enumerate(self.atoms) if hi - lo != 1]
        self.local = [-1] * self.E
        for j, i in enumerate(self.kept):
            self.local[i] = j
        self.C, self.W = len(self.kept), len(self.kept)**2
        m.charge("target_incidence_bit_work", 16 * (q + 1) * (q + self.n + 1))
        coefficients = sum(1 << i for i, (lo, hi) in enumerate(source) if lo >= target_cut)
        g.update(point_cells=self.point_cells, kept_cells=self.kept, upper_coefficients=coefficients)
        self.source_ids = [self.interval_ids(*a) for a in source]
        self.target_ids = [self.interval_ids(*b) for b in target]
        g["source_cells"] = self.source_ids
        g["target_cells"] = self.target_ids
        g["state"] = "complete"

    def baseline(self):
        """Inherited baseline rows, with an actual weighted-safe query tensor."""
        self.stage = "baseline"
        self.full = frozen.Rows(self, self.V, "full")
        self.projected = frozen.Rows(self, self.W, "projected")
        g = self.cert["geometry"]
        for i, ids in enumerate(self.source_ids):
            right = self.interval_ids(*g["windows"][i])
            self.m.reserve(2 * self.V + 8 * self.ib + 2048, certificate=True)
            self.cert["obligations"].append(dict(index=i, source_cells=ids,
                target_cells=right, full_coeff=self.rectangle(ids, right)))
        self.m.reserve(4 * self.V + 8 * self.ib + 4096, certificate=True)
        upper = dict(full_coeff=0, obligation_coefficients=g["upper_coefficients"],
                     zero_rows=[], difference=0, kind="weighted_safe_obligations", cursor=0)
        self.cert["upper"] = upper
        promise = 0
        for i, obligation in enumerate(self.cert["obligations"]):
            self.active = dict(kind="safe_target_sum", obligation=i)
            self.m.charge("promise_bit_work", self.V + 128)
            promise ^= obligation["full_coeff"]
            self.m.charge("safe_target_bit_work", self.V + len(self.source_ids) + 128)
            if (g["upper_coefficients"] >> i) & 1:
                upper["full_coeff"] ^= obligation["full_coeff"]
            upper["cursor"] = i + 1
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

    def retained_snapshot(self):
        self.stage = "retained_semantics"
        q = len(self.cert["obligations"])
        self.m.reserve(16 * (q + 1) * (self.n + self.ib + 1024), certificate=True)
        retained = dict(state="acquiring", excluded_labels=self.excluded_labels,
                        original_zero_indices=[], menus={}, source_label_count=q)
        self.cert["retained_semantics"] = retained
        for i in range(q):
            self.active = dict(kind="retained_zero_premise", obligation=i)
            self.m.charge("retained_semantic_bit_work", 4 * (q + self.ib + 128))
            if (self.excluded_labels >> i) & 1:
                retained["original_zero_indices"].append(i)
        target = self.cert["upper"]["obligation_coefficients"]
        source = self.cert["geometry"]["source"]
        for name in ("A", "B", "C"):
            candidates = self.cert["menu_progress"][name]["one_hot"]["candidate_indices"]
            record = dict(state="acquiring", candidate_indices=[], removed_indices=[],
                candidate_intervals=[], candidate_odd_point_mass=0, processed=0,
                target_determined=None, target_value=None, readable_dimension=None)
            retained["menus"][name] = record
            for cursor, i in enumerate(candidates):
                self.active = dict(kind="retained_candidate", menu=name, candidate=cursor, obligation=i)
                self.m.charge("retained_semantic_bit_work", 16 * (q + self.n + self.ib + 128))
                if (self.excluded_labels >> i) & 1:
                    record["removed_indices"].append(i)
                else:
                    lo, hi = source[i]
                    mass = (hi + 1) // 2 - lo // 2
                    assert mass > 0
                    record["candidate_indices"].append(i)
                    record["candidate_intervals"].append([lo, hi])
                    record["candidate_odd_point_mass"] += mass
                record["processed"] = cursor + 1
            survivors = record["candidate_indices"]
            if not survivors:
                record["state"] = "inconsistent_premise"
                self.cert["inconsistency"] = dict(kind="retained_one_hot", menu=name,
                                                  excluded_labels=self.excluded_labels)
                raise frozen.PremiseViolation("supplied exclusions remove every original factor candidate")
            self.m.charge("retained_semantic_bit_work", 8 * (q + 1) * (q + self.ib + 128))
            value = (target >> survivors[0]) & 1
            determined = all(((target >> i) & 1) == value for i in survivors)
            record.update(state="complete", target_determined=determined,
                target_value=value if determined else None, readable_dimension=q - len(survivors) + 1)
        retained["state"] = "complete"

    def finish(self):
        # Complete and retain all inherited unconditioned fields first. The
        # temporary returned header is not exposed before retained acquisition.
        super().finish()
        self.retained_snapshot()
        self.m.charge("retained_finalization_bit_work", 16384 + 32 * len(self.source_ids))
        self.stage, self.active = "complete", None
        return self.result("complete")


def readout_retained_prefix(N, retained_cuts, target_cut, excluded_labels=0, caps=None):
    """Complete exact menus at supplied retained cuts; no random/adaptive loop.

    excluded_labels supplies original-valued zero premises on NEW labels.
    Completed unconditioned menus and conditioned semantics are distinct.
    Bad caps raise before entry. Other prefixes follow the frozen policy.
    """
    state = RetainedReadout(caps)
    state.request = (retained_cuts, target_cut, excluded_labels)
    try:
        return state.run(N)
    except frozen.Limit as error:
        return state.result("resource_limit", str(error))
    except frozen.Inconsistent as error:
        return state.result("inconsistent_selected_rows", str(error))
    except frozen.PremiseViolation as error:
        return state.result("inconsistent_semiprime_premise", str(error))
    except ValueError:
        return state.result("invalid_input", "odd promised input/retained-cut/exclusion contract violated")
    except (ArithmeticError, AssertionError, MemoryError):
        return state.result("internal_error", "internal arithmetic or allocation failure")
