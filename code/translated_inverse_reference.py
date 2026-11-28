#!/usr/bin/env python3
"""Per-origin reference for the conjugated inverse decomposition.

This performs ordinary endpoint arithmetic at one supplied even origin.
It is independent of the symbolic all-origins profile compiler. Only
empty/full nodes stop early; there are no matched-ancestor shortcuts.
No inverse, root, or residual-count routine is called by this producer.
"""

from inverse_dyadic_cancellation import shifted, xor_intervals


DEFAULT_CAPS = {"max_word_bits": 8192, "max_input_bits": 16384,
                "max_nodes": 100000, "max_residuals": 1000000}


def _clip_union(family, lo, hi):
    return xor_intervals([(max(a, lo)-lo, min(b, hi)-lo)
                          for a, b in family if max(a, lo) < min(b, hi)])


def _shift_union(family, amount, size):
    return xor_intervals(*(shifted(interval, amount, size) for interval in family))


def _length(family):
    return sum(b-a for a, b in family)


def _image(interval, size, negative, half_turn):
    if negative:
        interval = (size-interval[1], size-interval[0])
    return shifted(interval, size//2 if half_turn else 0, size)


def rectangle_score(bits, left, right):
    """Indices of odd residues; score one ordinary residual rectangle."""
    size = 1 << (bits-1)
    na, nb = left[1]-left[0], right[1]-right[0]
    if not na or not nb:
        return 0, 0, {}
    chart = min(1 << ((bits+1)//2-1), na, nb)
    boundary = {}
    # These four maps are involutions of the ORIGINAL inverse coordinates.
    for negative, half_turn, label in ((False, False, "identity"),
            (True, False, "negative"), (False, True, "half_turn"),
            (True, True, "negative_half_turn")):
        image = _image(right, size, negative, half_turn)
        intersection = sum(max(0, min(left[1], b)-max(left[0], a)) for a, b in image)
        boundary[label] = na+nb-2*intersection
    return min(chart, *boundary.values())+1, chart, boundary


def decompose_translated(N, bits, incoming, target, origin, *, caps=None):
    limits = dict(DEFAULT_CAPS)
    if caps is not None:
        if not isinstance(caps, dict) or set(caps)-set(limits):
            raise ValueError("unknown caps")
        limits.update(caps)
    if any(type(x) is not int or x < 0 for x in limits.values()):
        raise ValueError("nonnegative integer caps required")
    if type(N) is not int or N % 2 != 1 or type(bits) is not int or bits < 1:
        raise ValueError("odd numerator and positive word width required")
    if type(origin) is not int or origin % 2:
        raise ValueError("even integer origin required")
    work = {"nodes": 0, "splits": 0, "root_terms": 0,
            "residual_rectangles": 0, "max_pending": 0,
            "descriptor_bit_proxy": 0, "root_calls": 0, "residual_calls": 0}
    roots, residuals, trace = [], [], []
    result = {"bits": bits, "caps": limits, "work": work,
              "root_terms": roots, "residual_rectangles": residuals, "trace": trace}

    def limit(reason):
        return dict(result, status="resource_limit", reason=reason)

    if bits > limits["max_word_bits"]:
        return limit("max_word_bits")
    if max(abs(N).bit_length(), abs(origin).bit_length()) > limits["max_input_bits"]:
        return limit("max_input_bits")
    modulus = 1 << bits
    for interval in (incoming, target):
        if not isinstance(interval, (tuple, list)) or len(interval) != 2:
            raise ValueError("interval pair required")
        if any(type(x) is not int for x in interval):
            raise ValueError("integer endpoints required")
        if any(abs(x).bit_length() > limits["max_input_bits"] for x in interval):
            return limit("max_input_bits")
        if not 0 <= interval[0] <= interval[1] <= modulus:
            raise ValueError("interval outside modulus")
    input_bit_work = bits + max(1, abs(N).bit_length()) + max(1, abs(origin).bit_length())
    N, origin = N % modulus, origin % modulus
    result.update(N=N, origin=origin, incoming=list(incoming), target=list(target))
    size = modulus//2
    source = shifted((incoming[0]//2, incoming[1]//2), -origin//2, size)
    destination = shifted((target[0]//2, target[1]//2), -origin//2, size)
    source, destination = xor_intervals(source), xor_intervals(destination)
    pending = [(bits, source, destination, 0)]
    constant = 0
    scores = {r: 0 for r in range(1, bits)}
    while pending:
        if work["nodes"] >= limits["max_nodes"]:
            return limit("max_nodes")
        work["max_pending"] = max(work["max_pending"], len(pending))
        k, left, right, offset = pending.pop()
        size, M = 1 << (k-1), 1 << k
        v = origin % M
        event = {"id": len(trace), "bits": k, "global_index_block": [offset, offset+size],
                 "incoming_indices": [list(x) for x in left],
                 "target_indices": [list(x) for x in right]}
        trace.append(event)
        work["nodes"] += 1
        work["descriptor_bit_proxy"] += (8+2*len(left)+2*len(right))*(bits+1)
        if not left or not right:
            event.update(decision="empty", contribution=0)
            continue
        if left == [(0, size)] or right == [(0, size)]:
            other = right if left == [(0, size)] else left
            contribution = _length(other) % 2
            constant ^= contribution
            event.update(decision="full_image", contribution=contribution)
            continue
        assert k >= 2
        half = size//2
        left0, left1 = _clip_union(left, 0, half), _clip_union(left, half, size)
        right0, right1 = _clip_union(right, 0, half), _clip_union(right, half, size)
        A, B = xor_intervals(left0, left1), xor_intervals(right0, right1)
        difference = xor_intervals(A, B)
        event.update(decision="split", A=[list(x) for x in A], B=[list(x) for x in B],
                     difference=[list(x) for x in difference], root_index=None, residual_indices=[])
        work["splits"] += 1
        if A:
            event["root_index"] = len(roots)
            roots.append({"bits": k, "target": (N+M//2) % M, "translation": v,
                          "source_indices": [list(x) for x in A], "origin": event["id"]})
            work["root_terms"] += 1
            work["descriptor_bit_proxy"] += (5+2*len(A))*(k+1)
        for a in A:
            for d in difference:
                target_piece = (half+d[0], half+d[1])
                for physical_a in shifted(a, v//2, size):
                    for physical_b in shifted(target_piece, v//2, size):
                        if work["residual_rectangles"] >= limits["max_residuals"]:
                            return limit("max_residuals")
                        score, chart, boundary = rectangle_score(k, physical_a, physical_b)
                        event["residual_indices"].append(len(residuals))
                        residuals.append({"bits": k, "incoming": [2*x for x in physical_a],
                                          "target": [2*x for x in physical_b],
                                          "chart_leaf_bound": chart, "boundary_sizes": boundary,
                                          "score": score, "origin": event["id"]})
                        scores[k-1] += score
                        work["residual_rectangles"] += 1
                        work["descriptor_bit_proxy"] += 14*(k+1)
        for l, r, child_offset in ((left1, right1, offset+half), (left0, right0, offset)):
            if l and r:
                pending.append((k-1, l, r, child_offset))
    work["acquisition_bit_upper_model"] = (
        input_bit_work + 65536*(bits+1)*(work["nodes"]+1))
    return dict(result, status="complete", constant_parity=constant,
                level_scores=scores, total_score=sum(scores.values()),
                scope="Exact decomposition and geometric score only; no full parity or factor readout.")


def level_scores(bits, incoming, target, origin):
    result = decompose_translated(1, bits, incoming, target, origin)
    if result["status"] != "complete":
        raise RuntimeError("reference resource limit: "+result["reason"])
    return result["level_scores"]
