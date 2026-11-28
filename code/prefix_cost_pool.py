#!/usr/bin/env python3
"""Count/rank/unrank words with supplied nonnegative low-prefix costs.

All arithmetic is exact. Geometry acquiring the supplied piece tables is
outside this module. Caps return no count/rank/word. A pool shares its
cache and cumulative selected-work budget across calls; a capped pool
remains capped. Python dictionary costs below are logical key-work
proxies, not a guarantee against adversarial hash collisions.
"""

DEFAULT_CAPS = {
    "max_word_bits": 4096, "max_input_bits": 8192, "max_budget": 64,
    "max_pieces": 32768, "max_level_intervals": 262144,
    "max_states": 250000, "max_payload_bits": 268435456,
    "max_work": 2000000000,
}


class ResourceLimit(Exception):
    pass


def _integer(value, name):
    if type(value) is not int:
        raise ValueError(name + " must be an integer")


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps) - set(self.caps):
                raise ValueError("unknown caps")
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError("caps must be nonnegative integers")
        self.work = {"steps": 0, "input_pieces": 0, "allowed_pieces": 0,
                     "level_intervals": 0, "states_started": 0,
                     "states_completed": 0, "cache_lookups": 0,
                     "state_transitions": 0, "max_stack": 0,
                     "payload_bits": 0, "peak_payload_bits": 0}

    def tick(self, name, amount=1):
        self.work[name] = self.work.get(name, 0) + amount
        self.work["steps"] += amount
        if self.work["steps"] > self.caps["max_work"]:
            raise ResourceLimit("max_work")

    def add(self, a, b):
        self.tick("arithmetic_bit_work", max(1, abs(a).bit_length(), abs(b).bit_length()) + 1)
        return a + b

    def mul(self, a, b):
        self.tick("arithmetic_bit_work", max(1, abs(a).bit_length()) * max(1, abs(b).bit_length()))
        return a * b

    def divmod(self, a, b):
        self.tick("arithmetic_bit_work", max(1, abs(a).bit_length()) * max(1, abs(b).bit_length()))
        return divmod(a, b)

    def reserve(self, bits):
        if self.work["payload_bits"] + bits > self.caps["max_payload_bits"]:
            raise ResourceLimit("max_payload_bits")
        self.tick("payload_acquisition_work", bits)
        self.work["payload_bits"] += bits
        self.work["peak_payload_bits"] = max(self.work["peak_payload_bits"], self.work["payload_bits"])

    def release(self, bits):
        self.work["payload_bits"] -= bits
        assert self.work["payload_bits"] >= 0


class PrefixCostPool:
    """A single cumulative acquisition session.

    levels[k-1] is a sorted, gap-free partition of [0,2**k), supplied as
    dicts {lo,hi,slope,intercept}; h_k(x)=slope*x+intercept is nonnegative
    throughout each integer interval. Optional allowed[k-1] is None or a
    sorted disjoint list of half-open integer intervals at that width.
    No numeric word or cost-level domain is enumerated except t=0..budget.
    """

    def __init__(self, levels, budget, *, allowed=None, caps=None):
        self.meter = Meter(caps)
        _integer(budget, "budget")
        if budget < 0:
            raise ValueError("budget must be nonnegative")
        if not isinstance(levels, (list, tuple)):
            raise ValueError("levels must be a list")
        if allowed is not None and (not isinstance(allowed, (list, tuple)) or len(allowed) != len(levels)):
            raise ValueError("allowed must have one entry per level")
        self.m = len(levels)
        self.budget = budget
        self.raw_levels = levels
        self.raw_allowed = allowed
        self.levels = [[]]
        self.cache = {}
        self.prepared = False
        self.failed = None
        self.stage = "input"
        self.active_state = None

    def _snapshot(self, **answer):
        return dict(answer, word_bits=self.m, budget=self.budget,
                    caps=dict(self.meter.caps), work=dict(self.meter.work),
                    cache_entries=len(self.cache))

    def _run(self, operation, action):
        if self.failed is not None:
            return self._snapshot(status="resource_limit", reason=self.failed,
                                  operation=operation, stage=self.stage,
                                  active_state=self.active_state)
        try:
            self._prepare()
            self.stage = operation
            answer = action()
            return self._snapshot(status="complete", operation=operation, **answer)
        except ResourceLimit as exc:
            self.failed = str(exc)
            return self._snapshot(status="resource_limit", reason=self.failed,
                                  operation=operation, stage=self.stage,
                                  active_state=self.active_state)

    def _read_integer(self, value, label):
        _integer(value, label)
        bits = max(1, abs(value).bit_length())
        if bits > self.meter.caps["max_input_bits"]:
            raise ResourceLimit("max_input_bits")
        self.meter.tick("input_bit_work", bits)

    def _emit(self, output, lo, hi, cost, k):
        if lo >= hi:
            return
        if self.meter.work["level_intervals"] >= self.meter.caps["max_level_intervals"]:
            raise ResourceLimit("max_level_intervals")
        self.meter.reserve(2 * (k + 1) + max(1, self.budget.bit_length()) + 8)
        self.meter.tick("level_intervals")
        output.append((lo, hi, cost))

    def _prepare(self):
        if self.prepared:
            return
        meter = self.meter
        if self.m > meter.caps["max_word_bits"]:
            raise ResourceLimit("max_word_bits")
        if self.budget > meter.caps["max_budget"]:
            raise ResourceLimit("max_budget")
        self._read_integer(self.budget, "budget")
        total_pieces = 0
        for k, pieces in enumerate(self.raw_levels, 1):
            if not isinstance(pieces, (list, tuple)) or not pieces:
                raise ValueError("each cost level needs a total partition")
            total_pieces += len(pieces)
            masks = None if self.raw_allowed is None else self.raw_allowed[k - 1]
            if masks is not None:
                if not isinstance(masks, (list, tuple)):
                    raise ValueError("allowed level must be a list or None")
                total_pieces += len(masks)
            meter.tick("piece_preflight")
            if total_pieces > meter.caps["max_pieces"]:
                raise ResourceLimit("max_pieces")
        self.stage = "level_acquisition"
        for k, pieces in enumerate(self.raw_levels, 1):
            meter.tick("width_acquisition_work", k + 1)
            ceiling = 1 << k
            checked = []
            temporary_bits = 0
            previous = 0
            for piece in pieces:
                if not isinstance(piece, dict) or set(piece) != {"lo", "hi", "slope", "intercept"}:
                    raise ValueError("piece fields must be lo,hi,slope,intercept")
                lo, hi, slope, intercept = (piece[name] for name in ("lo", "hi", "slope", "intercept"))
                for label, value in piece.items():
                    self._read_integer(value, label)
                meter.tick("validation_bit_work", 4 * (k + 1))
                if lo != previous or not lo < hi <= ceiling:
                    raise ValueError("cost pieces must be sorted and partition the entire level")
                first = meter.add(meter.mul(slope, lo), intercept)
                last = meter.add(meter.mul(slope, hi - 1), intercept)
                if min(first, last) < 0:
                    raise ValueError("costs must be nonnegative on every integer point")
                bits = sum(max(1, abs(v).bit_length()) for v in (lo, hi, slope, intercept)) + 8
                meter.reserve(bits)
                temporary_bits += bits
                checked.append((lo, hi, slope, intercept))
                meter.tick("input_pieces")
                previous = hi
            if previous != ceiling:
                raise ValueError("cost partition must end at 2**k")
            masks = None if self.raw_allowed is None else self.raw_allowed[k - 1]
            if masks is None:
                masks = [(0, ceiling)]
            else:
                previous = 0
                for interval in masks:
                    if not isinstance(interval, (tuple, list)) or len(interval) != 2:
                        raise ValueError("allowed intervals must be pairs")
                    lo, hi = interval
                    self._read_integer(lo, "allowed lower")
                    self._read_integer(hi, "allowed upper")
                    meter.tick("validation_bit_work", 3 * (k + 1))
                    if not 0 <= lo < hi <= ceiling or lo < previous:
                        raise ValueError("allowed intervals must be sorted, disjoint, nonempty")
                    previous = hi
                    meter.tick("allowed_pieces")
            output = []
            i = j = 0
            while i < len(checked) and j < len(masks):
                lo, hi, slope, intercept = checked[i]
                lower, upper = masks[j]
                meter.tick("piece_intersection_work", 6 * (k + 1))
                left, right = max(lo, lower), min(hi, upper)
                if left < right:
                    if slope == 0:
                        if intercept <= self.budget:
                            self._emit(output, left, right, intercept, k)
                    else:
                        # Increasing word order, including negative affine slopes.
                        costs = range(self.budget + 1) if slope > 0 else range(self.budget, -1, -1)
                        for cost in costs:
                            meter.tick("cost_level_tests")
                            word, remainder = meter.divmod(meter.add(cost, -intercept), slope)
                            meter.tick("level_membership_work", 2 * (k + 1))
                            if remainder == 0 and left <= word < right:
                                self._emit(output, word, word + 1, cost, k)
                if hi <= upper:
                    i += 1
                if upper <= hi:
                    j += 1
            assert all(output[j][1] <= output[j + 1][0] for j in range(len(output) - 1))
            self.levels.append(output)
            meter.release(temporary_bits)
        self.raw_levels = None
        self.raw_allowed = None
        self.prepared = True

    def _lookup(self, key):
        k, x, b = key
        self.meter.tick("cache_lookups")
        self.meter.tick("key_bit_work", max(1, k.bit_length()) + max(1, x.bit_length()) + max(1, b.bit_length()))
        if x == 0:
            return 0
        if k == 0:
            assert x == 1
            return 1
        return self.cache.get(key)

    def _push_frame(self, stack, key):
        k, x, b = key
        if self.meter.work["states_started"] >= self.meter.caps["max_states"]:
            raise ResourceLimit("max_states")
        key_bits = max(1, k.bit_length()) + max(1, x.bit_length()) + max(1, b.bit_length())
        cache_bits = key_bits + k + 1 + 8
        frame_bits = 6 * (k + 1) + 4 * max(1, b.bit_length()) + 32
        self.meter.reserve(cache_bits + frame_bits)
        self.meter.tick("states_started")
        stack.append({"key": key, "index": 0, "total": 0,
                      "deps": None, "position": 0, "frame_bits": frame_bits})
        self.meter.work["max_stack"] = max(self.meter.work["max_stack"], len(stack))

    def _evaluate(self, k, x, b):
        key = (k, x, b)
        known = self._lookup(key)
        if known is not None:
            return known
        stack = []
        self._push_frame(stack, key)
        try:
            while stack:
                frame = stack[-1]
                k, x, b = frame["key"]
                self.active_state = {"k": k, "x": x, "budget": b,
                                     "piece_index": frame["index"], "stack_depth": len(stack)}
                if frame["deps"] is not None:
                    if frame["position"] < len(frame["deps"]):
                        coefficient, child = frame["deps"][frame["position"]]
                        value = self._lookup(child)
                        if value is None:
                            self._push_frame(stack, child)
                            continue
                        frame["total"] = self.meter.add(frame["total"], self.meter.mul(coefficient, value))
                        frame["position"] += 1
                        continue
                    frame["deps"] = None
                    frame["position"] = 0
                    frame["index"] += 1
                    continue
                pieces = self.levels[k]
                if frame["index"] >= len(pieces) or pieces[frame["index"]][0] >= x:
                    value = frame["total"]
                    assert 0 <= value <= x
                    self.meter.tick("key_bit_work", k + max(1, b.bit_length()) + 1)
                    self.cache[frame["key"]] = value
                    self.meter.tick("states_completed")
                    self.meter.release(frame["frame_bits"])
                    stack.pop()
                    continue
                lo, hi, cost = pieces[frame["index"]]
                self.meter.tick("state_transitions")
                self.meter.tick("transition_bit_work", 6 * (k + 1) + max(1, b.bit_length()))
                if cost > b:
                    frame["index"] += 1
                    continue
                half = 1 << (k - 1)
                left, right = min(x, lo), min(x, hi)
                left_q, left_r = divmod(left, half)
                right_q, right_r = divmod(right, half)
                deps = []
                if right_q != left_q:
                    deps.append((right_q - left_q, (k - 1, half, b - cost)))
                if right_r != left_r:
                    if right_r:
                        deps.append((1, (k - 1, right_r, b - cost)))
                    if left_r:
                        deps.append((-1, (k - 1, left_r, b - cost)))
                frame["deps"] = deps
            self.active_state = None
            return self.cache[key]
        finally:
            # Cached state payload remains charged. Temporary DFS frames are gone.
            for frame in stack:
                self.meter.release(frame["frame_bits"])

    def count(self):
        return self._run("count", lambda: {"count": self._evaluate(self.m, 1 << self.m, self.budget)})

    def count_below(self, endpoint):
        _integer(endpoint, "endpoint")
        def action():
            self.meter.tick("query_validation_work", self.m + 1)
            if not 0 <= endpoint <= 1 << self.m:
                raise ValueError("endpoint outside word domain")
            return {"count": self._evaluate(self.m, endpoint, self.budget)}
        return self._run("count_below", action)

    def rank(self, word):
        _integer(word, "word")
        def action():
            self.meter.tick("query_validation_work", self.m + 1)
            if not 0 <= word < 1 << self.m:
                raise ValueError("word outside domain")
            spent = 0
            for k in range(1, self.m + 1):
                self.meter.tick("membership_work", k + 1)
                low = word % (1 << k)
                found = None
                for lo, hi, cost in self.levels[k]:
                    self.meter.tick("membership_work", 2 * (k + 1))
                    if lo <= low < hi:
                        found = cost
                        break
                    if lo > low:
                        break
                if found is None:
                    return {"member": False}
                spent = self.meter.add(spent, found)
                if spent > self.budget:
                    return {"member": False}
            return {"member": True, "rank": self._evaluate(self.m, word, self.budget), "total_cost": spent}
        return self._run("rank", action)

    def unrank(self, rank):
        _integer(rank, "rank")
        def action():
            count = self._evaluate(self.m, 1 << self.m, self.budget)
            self.meter.tick("query_validation_work", self.m + 1)
            if not 0 <= rank < count:
                raise ValueError("rank outside acquired pool")
            remainder = rank
            k, lo, hi, b = self.m, 0, 1 << self.m, self.budget
            word = 0
            while k:
                half = 1 << (k - 1)
                chosen = None
                for left, right, cost in self.levels[k]:
                    self.meter.tick("unrank_piece_work", 6 * (k + 1))
                    if cost > b:
                        continue
                    lower, upper = max(lo, left), min(hi, right)
                    if lower >= upper:
                        continue
                    for sheet in (0, 1):
                        start, end = max(lower, sheet * half), min(upper, (sheet + 1) * half)
                        self.meter.tick("unrank_piece_work", 4 * (k + 1))
                        if start >= end:
                            continue
                        a, z = start - sheet * half, end - sheet * half
                        mass = self.meter.add(self._evaluate(k - 1, z, b - cost),
                                              -self._evaluate(k - 1, a, b - cost))
                        if remainder < mass:
                            chosen = (a, z, b - cost, sheet)
                            break
                        remainder = self.meter.add(remainder, -mass)
                    if chosen is not None:
                        break
                assert chosen is not None
                lo, hi, b, sheet = chosen
                self.meter.tick("word_assembly_work", self.m + 1)
                word += sheet * half
                k -= 1
            assert lo == 0 and hi == 1 and remainder == 0
            return {"word": word, "rank": rank, "total_cost": self.budget - b}
        return self._run("unrank", action)
