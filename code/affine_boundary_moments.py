#!/usr/bin/env python3
"""Two exact moment passes on an acquired affine boundary XOR list.

The supplied chart retains original-coordinate identities on its live
coordinates. Complete list acquisition is a caller obligation. High
dimensions are ignored only for these specified degree-at-most-two
moments; the remaining terms need not represent the full function.
"""
from collections import Counter
from quadratic_phase_compiler import DEFAULT_CAPS, ResourceLimit
from affine_parity_compiler import Meter


def canonical_rows(rows, live_mask, meter):
    """Check a supplied RREF in linear row scans, without acquiring it."""
    pivots, pivot_mask = [], 0
    for row in rows:
        if type(row) is not int or row < 2 or (row >> 1) & ~live_mask:
            raise ValueError("support row outside live domain")
        pivot = row.bit_length()-2
        if pivots and pivot >= pivots[-1]:
            raise ValueError("support rows not in decreasing pivot order")
        pivots.append(pivot)
        pivot_mask |= 1 << pivot
        meter.tick("moment_row_validation_bit_proxy", max(1,row.bit_length()))
    for row, pivot in zip(rows,pivots):
        meter.tick("moment_pivot_validation_bit_proxy", max(1,row.bit_length()))
        if (row >> 1) & pivot_mask != 1 << pivot:
            raise ValueError("support not reduced in its pivot columns")
    return tuple(rows)


def transport_word(word, tracked, meter, *, affine):
    result = 0
    for index, row in enumerate(tracked):
        meter.tick("moment_form_evaluation_bit_proxy", 1+max(word.bit_length(),row.bit_length()))
        bit = (((row >> 1) & word).bit_count() & 1) ^ ((row & 1) if affine else 0)
        if bit:
            result = meter.xor(result,1 << index)
    return result


def small_chart(rows, live, tracked, meter):
    """Return original-word offset and at most two independent directions."""
    pivots = {row.bit_length()-2 for row in rows}
    free = [i for i in live if i not in pivots]
    meter.tick("moment_chart_coordinate_tests",len(live))
    if len(free) > 2:
        raise ValueError("small chart requires dimension at most two")
    base = 0
    for row in rows:
        meter.tick("moment_chart_base_rows")
        if row & 1:
            base = meter.xor(base,1 << (row.bit_length()-2))
    vectors = []
    for variable in free:
        direction = 1 << variable
        for row in rows:
            meter.tick("moment_chart_direction_bit_proxy",max(1,row.bit_length()))
            if row & (1 << (variable+1)):
                direction = meter.xor(direction,1 << (row.bit_length()-2))
        vectors.append(transport_word(direction,tracked,meter,affine=False))
    offset = transport_word(base,tracked,meter,affine=True)
    meter.tick("moment_small_charts")
    return offset, tuple(vectors)


def readout(boundary, *, caps=None):
    """Return Z, first-word A and, when needed, the selected mixed row."""
    meter = Meter(caps)
    metadata = dict(stage="moment_input",caps=meter.caps,coefficient_ring="F2")
    try:
        if boundary["zero"] is True:
            if boundary["live"] or boundary["tracked_rows"] or boundary["terms"]:
                raise ValueError("zero boundary has nonempty descriptors")
            meter.tick("moment_zero_boundary")
            return dict(metadata,status="complete",total_parity=0,first_word=0,
                        anchor=None,second_word=None,candidate=None,
                        dimension_counts={},work=meter.work)
        if boundary["zero"] is not False:
            raise ValueError("Boolean zero flag required")
        live, tracked, terms = boundary["live"], boundary["tracked_rows"], boundary["terms"]
        width = len(tracked)
        if width > meter.caps["max_variables"]:
            raise ResourceLimit("input_variables")
        if any(type(i) is not int or not 0 <= i < width for i in live) or live != sorted(set(live)):
            raise ValueError("invalid boundary live coordinates")
        live_mask = sum(1 << i for i in live)
        for row in tracked:
            if type(row) is not int or row < 0 or (row >> 1) & ~live_mask:
                raise ValueError("invalid tracked affine form")
            meter.tick("moment_tracked_validation_bit_proxy",max(1,row.bit_length()))
        if any(tracked[i] != 1 << (i+1) for i in live):
            raise ValueError("live coordinate is not retained by the original-word chart")
        meter.tick("moment_live_identity_checks",len(live))
        meter.list_size(len(terms))
        supports = []
        dimensions = Counter()
        for term in terms:
            if term["weight"] != 1:
                raise ValueError("unit F2 boundary coefficients required")
            meter.coefficient(term["weight"])
            rows = canonical_rows(term["rows"],live_mask,meter)
            dimension = len(live)-len(rows)
            assert dimension >= 0
            supports.append((rows,dimension))
            dimensions[dimension] += 1
            meter.tick("moment_input_terms")
        metadata["stage"] = "first_moment_pass"
        total, first = 0,0
        for rows, dimension in supports:
            meter.tick("moment_first_pass_terms")
            if dimension > 1:
                continue
            offset, directions = small_chart(rows,live,tracked,meter)
            if dimension == 0:
                total ^= 1
                first = meter.xor(first,offset)
            else:
                first = meter.xor(first,directions[0])
        anchor, second = None,None
        candidate = first if total else None
        if not total and first:
            metadata["stage"] = "second_moment_pass"
            anchor = (first & -first).bit_length()-1
            meter.tick("moment_anchor_bit_proxy",max(1,first.bit_length()))
            second = 0
            for rows, dimension in supports:
                meter.tick("moment_second_pass_terms")
                if dimension > 2:
                    continue
                offset, directions = small_chart(rows,live,tracked,meter)
                if dimension == 0:
                    if (offset >> anchor) & 1:
                        second = meter.xor(second,offset)
                elif dimension == 1:
                    u = directions[0]
                    uh, vh = (u >> anchor)&1, (offset >> anchor)&1
                    if uh:
                        second = meter.xor(second,offset)
                    if vh ^ uh:
                        second = meter.xor(second,u)
                else:
                    u,w = directions
                    if (u >> anchor)&1:
                        second = meter.xor(second,w)
                    if (w >> anchor)&1:
                        second = meter.xor(second,u)
            candidate = second
        metadata["stage"] = "moment_output"
        meter.tick("moment_output_bit_proxy",1+first.bit_length()+(second.bit_length() if second is not None else 0))
        return dict(metadata,status="complete",total_parity=total,first_word=first,
                    anchor=anchor,second_word=second,candidate=candidate,
                    dimension_counts=dict(dimensions),work=meter.work)
    except ResourceLimit as error:
        return dict(metadata,status="resource_limit",reason=str(error),work=meter.work)
