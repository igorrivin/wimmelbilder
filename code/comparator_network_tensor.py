#!/usr/bin/env python3
"""Exact supplied two-terminal series/parallel comparator-mask networks."""
from comparator_chain_tensor import Kernel


def parallel(left, right):
    """Pointwise product; child private interiors must be disjoint."""
    if left.width != right.width:
        raise ValueError("different word widths")
    return Kernel(left.width, left.mask | right.mask)


def compile_network(width, expression):
    """The input is a decomposition tree, not an arbitrary graph recognizer.

    Every leaf is ('edge', mask). Internal nodes are ('series', A, B)
    or ('parallel', A, B). The interpreted graph uses fresh private
    vertices for every recursive occurrence, retaining its two terminals.
    """
    work = dict(leaves=0, series=0, parallel=0, label_bit_work_proxy=0)

    # Explicit postorder supports deep supplied decompositions without depending
    # on Python's recursion limit. Every occurrence receives its own interiors.
    pending, values = [(expression, False)], []
    while pending:
        node, ready = pending.pop()
        if node[0] == "edge" and len(node) == 2:
            result = Kernel(width, node[1])
            work["leaves"] += 1
        elif node[0] in ("series", "parallel") and len(node) == 3:
            if not ready:
                pending.extend(((node, True), (node[2], False), (node[1], False)))
                continue
            right, left = values.pop(), values.pop()
            result = left.join(right) if node[0] == "series" else parallel(left, right)
            work[node[0]] += 1
        else:
            raise ValueError("invalid series/parallel decomposition")
        work["label_bit_work_proxy"] += max(1, width)
        values.append(result)

    assert len(values) == 1
    return values[0], work
