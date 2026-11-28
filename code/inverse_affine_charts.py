#!/usr/bin/env python3
"""Capped exact inverse-interval counts by acquired low-bit charts.

The output count exists only on status=complete. No factor fixtures are read.
All intervals are half open. The modulus is 2**m and N must be odd.
The arithmetic meter is a conservative selected-bit-work proxy, not CPU time.
"""

from carry_interval_counts import count_modular_progression


DEFAULT_CAPS = {
    "max_word_bits": 4096,
    "max_input_bits": 8192,
    "max_nodes": 100000,
    "max_trace_records": 100000,
    "max_bit_work": 2000000000,
}


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps) - set(self.caps):
                raise ValueError("unknown caps")
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError("caps must be nonnegative integers")
        self.work = {"bit_work": 0, "nodes": 0, "splits": 0,
                     "affine_leaves": 0, "newton_steps": 0,
                     "product_prunes": 0, "product_tightenings": 0,
                     "max_pending_nodes": 0, "max_integer_bits": 0}

    def charge(self, amount):
        self.work["bit_work"] += amount
        if self.work["bit_work"] > self.caps["max_bit_work"]:
            raise ResourceLimit("max_bit_work")

    def op(self, *values, quadratic=False):
        width = max((abs(v).bit_length() for v in values), default=1)
        width = max(1, width)
        self.work["max_integer_bits"] = max(self.work["max_integer_bits"], width)
        self.charge(width * width if quadratic else width)

    def ceil_div(self, a, b):
        self.op(a, b, quadratic=True)
        return -((-a) // b)


class FloorWork(dict):
    """Interrupt the frozen floor-sum helper at its existing work charges."""
    def __init__(self, meter):
        super().__init__()
        self.meter = meter

    def __setitem__(self, key, value):
        amount = value - self.get(key, 0) if key.endswith("work_proxy") else 1
        self.meter.charge(max(1, amount))
        super().__setitem__(key, value)


def _integer(value, label):
    if type(value) is not int:
        raise ValueError(label + " must be an integer")


def _interval(interval, modulus, label):
    if not isinstance(interval, (tuple, list)) or len(interval) != 2:
        raise ValueError(label + " must be a pair")
    lo, hi = interval
    _integer(lo, label)
    _integer(hi, label)
    if not 0 <= lo <= hi <= modulus:
        raise ValueError(label + " must lie in [0,2**m]")
    return lo, hi


def _ap_range(interval, residue, step, size, meter):
    """Indices of residue+step*t in the supplied interval, 0<=t<size."""
    lo = max(0, meter.ceil_div(interval[0] - residue, step))
    hi = min(size, meter.ceil_div(interval[1] - residue, step))
    return lo, max(lo, hi)


def _inverse_lift(a, inverse, known_bits, target_bits, meter):
    """Newton lift of an already supplied odd inverse; no inverse oracle."""
    while known_bits < target_bits:
        next_bits = min(2 * known_bits, target_bits)
        meter.op(a, inverse, quadratic=True)
        product = a * inverse
        meter.op(inverse, 2 - product, quadratic=True)
        value = inverse * (2 - product)
        meter.charge(next_bits)
        inverse = value % (1 << next_bits)
        known_bits = next_bits
        meter.work["newton_steps"] += 1
    return inverse


def count_inverse_intervals(N, m, incoming, target, *, caps=None):
    """Count odd a in incoming with (N*inverse(a,2**m))%2**m in target.

    Policy: full/empty chart aggregation; necessary product-range pruning;
    one simultaneous unique-product interval tightening; singleton tests;
    affine floor-sum leaves at 2*s>=m; otherwise low-bit bisection.
    Every visited chart and incomplete active event is retained in the trace.
    Resource exits contain no count or parity, even after completed subtrees.
    """
    meter = Meter(caps)
    trace = []
    floor_work = FloorWork(meter)
    current = None
    pending = []
    stage = "preflight"
    try:
        _integer(N, "N")
        _integer(m, "m")
        if m < 1 or N % 2 != 1:
            raise ValueError("m>=1 and odd N required")
        if m > meter.caps["max_word_bits"]:
            raise ResourceLimit("max_word_bits")
        if abs(N).bit_length() > meter.caps["max_input_bits"]:
            raise ResourceLimit("max_input_bits")
        meter.charge(m + max(1, abs(N).bit_length()))
        modulus = 1 << m
        for label, interval in (("incoming", incoming), ("target", target)):
            if not isinstance(interval, (tuple, list)) or len(interval) != 2:
                raise ValueError(label + " must be a pair")
            for endpoint in interval:
                _integer(endpoint, label)
                if abs(endpoint).bit_length() > meter.caps["max_input_bits"]:
                    raise ResourceLimit("max_input_bits")
                meter.charge(max(1, abs(endpoint).bit_length()))
        left = _interval(incoming, modulus, "incoming")
        right = _interval(target, modulus, "target")
        meter.op(N, modulus, quadratic=True)
        reduced_N = N % modulus
        # (s, residue, inverse modulo 2**s, left interval, right interval).
        pending.append((1, 1, 1, left, right))
        total = 0
        stage = "charts"
        while pending:
            meter.work["max_pending_nodes"] = max(
                meter.work["max_pending_nodes"], len(pending))
            if meter.work["nodes"] >= meter.caps["max_nodes"]:
                raise ResourceLimit("max_nodes")
            if len(trace) >= meter.caps["max_trace_records"]:
                raise ResourceLimit("max_trace_records")
            s, residue, inverse, left, right = pending.pop()
            current = {"id": len(trace), "s": s, "residue": residue,
                       "inverse": inverse, "incoming": list(left),
                       "target": list(right), "decision": "incomplete"}
            trace.append(current)
            meter.work["nodes"] += 1
            meter.charge(8 * (m + 1))  # chart/stack/trace integer payload proxy
            step, size = 1 << s, 1 << (m - s)
            meter.op(reduced_N, inverse, quadratic=True)
            b_residue = (reduced_N * inverse) % step
            current["target_residue"] = b_residue
            current["size"] = size

            def ranges():
                ar = _ap_range(left, residue, step, size, meter)
                br = _ap_range(right, b_residue, step, size, meter)
                current["a_indices"], current["b_indices"] = list(ar), list(br)
                return ar, br

            (al, ah), (bl, bh) = ranges()
            na, nb = ah - al, bh - bl
            if not na or not nb:
                current.update(decision="empty", count=0)
                continue
            if na == size or nb == size:
                count = nb if na == size else na
                current.update(decision="full_image", count=count)
                meter.op(total, count)
                total += count
                continue

            # Both AP endpoints are positive odd integers. These bounds are
            # necessary only: no claim that all intermediate products occur.
            meter.op(step, ah + bh + al + bl, quadratic=True)
            amin, amax = residue + step * al, residue + step * (ah - 1)
            bmin, bmax = b_residue + step * bl, b_residue + step * (bh - 1)
            meter.op(amin, bmin, amax, bmax, quadratic=True)
            minimum, maximum = amin * bmin, amax * bmax
            meter.op(minimum, maximum, reduced_N, modulus, quadratic=True)
            first_product = reduced_N + modulus * meter.ceil_div(minimum - reduced_N, modulus)
            current["product_range"] = [minimum, maximum]
            current["first_possible_product"] = first_product
            if first_product > maximum:
                meter.work["product_prunes"] += 1
                current.update(decision="product_empty", count=0)
                continue
            if first_product + modulus > maximum:
                product = first_product
                meter.op(product, amin, bmin, quadratic=True)
                new_left = (max(left[0], meter.ceil_div(product, bmax)),
                            min(left[1], product // bmin + 1))
                new_right = (max(right[0], meter.ceil_div(product, amax)),
                             min(right[1], product // amin + 1))
                current["unique_product"] = product
                current["tightened_incoming"] = list(new_left)
                current["tightened_target"] = list(new_right)
                meter.work["product_tightenings"] += 1
                # Empty real intervals imply empty AP intersections.
                if new_left[0] >= new_left[1] or new_right[0] >= new_right[1]:
                    current.update(decision="tightening_empty", count=0)
                    continue
                left, right = new_left, new_right
                (al, ah), (bl, bh) = ranges()
                na, nb = ah - al, bh - bl
                if not na or not nb:
                    current.update(decision="tightening_empty", count=0)
                    continue

            if na == 1:
                meter.op(step, al, quadratic=True)
                a = residue + step * al
                full_inverse = _inverse_lift(a, inverse, s, m, meter)
                meter.op(reduced_N, full_inverse, quadratic=True)
                b = (reduced_N * full_inverse) % modulus
                meter.op(b, *right)
                count = int(right[0] <= b < right[1])
                current.update(decision="a_singleton", a=a, b=b, count=count)
            elif nb == 1:
                meter.op(step, bl, quadratic=True)
                b = b_residue + step * bl
                # Invert b starting from its universal inverse modulo 2.
                full_inverse = _inverse_lift(b, 1, 1, m, meter)
                meter.op(reduced_N, full_inverse, quadratic=True)
                a = (reduced_N * full_inverse) % modulus
                meter.op(a, *left)
                count = int(left[0] <= a < left[1])
                current.update(decision="b_singleton", a=a, b=b, count=count)
            elif 2 * s >= m:
                full_inverse = _inverse_lift(residue, inverse, s, m, meter)
                meter.op(reduced_N, full_inverse, quadratic=True)
                b0 = (reduced_N * full_inverse) % modulus
                meter.op(full_inverse, quadratic=True)
                square = full_inverse * full_inverse
                meter.op(reduced_N, square, quadratic=True)
                slope = (-reduced_N * square) % size
                meter.op(b0, step, quadratic=True)
                offset = b0 // step
                current.update(affine_modulus=size, affine_slope=slope,
                               affine_offset=offset)
                count = count_modular_progression(
                    size, slope, offset, al, 1, na, (bl, bh), work=floor_work)
                meter.work["affine_leaves"] += 1
                current.update(decision="affine", count=count)
            else:
                # Newton's one-bit lift. The other child inverse differs by q.
                meter.op(residue, inverse, quadratic=True)
                correction = ((residue * inverse) >> s) & 1
                inverse0 = inverse + correction * step
                inverse1 = inverse0 ^ step
                meter.charge(12 * (m + 1))
                pending.append((s + 1, residue + step, inverse1, left, right))
                pending.append((s + 1, residue, inverse0, left, right))
                meter.work["splits"] += 1
                current.update(decision="split", children_residues=[residue, residue + step])
                continue
            meter.op(total, count)
            total += count
        return {"status": "complete", "count": total, "parity": total % 2,
                "caps": meter.caps, "work": meter.work,
                "floor_work": dict(floor_work), "trace": trace}
    except ResourceLimit as exc:
        return {"status": "resource_limit", "reason": str(exc), "stage": stage,
                "caps": meter.caps, "work": meter.work,
                "floor_work": dict(floor_work), "trace": trace,
                "active_node": current, "pending_nodes": len(pending)}
