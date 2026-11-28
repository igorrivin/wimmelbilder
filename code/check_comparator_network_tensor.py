#!/usr/bin/env python3
"""Literal graph-sum controls for supplied comparator series/parallel trees."""
import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from time import perf_counter
from comparator_chain_tensor import Kernel
from comparator_network_tensor import parallel, compile_network

HERE = Path(__file__).resolve().parent


def graph(expression):
    edges = []
    vertices = 2
    def visit(node, start, end):
        nonlocal vertices
        if node[0] == "edge":
            edges.append((start, end, node[1]))
        elif node[0] == "parallel":
            visit(node[1], start, end)
            visit(node[2], start, end)
        else:
            middle = vertices
            vertices += 1
            visit(node[1], start, middle)
            visit(node[2], middle, end)
    visit(expression, 0, 1)
    return vertices, edges


def small():
    counts = dict(parallel_entries=0, graphs=0, boundary_values=0, assignments=0)
    for k in range(4):
        Q = 1 << k
        for a in range(Q):
            for b in range(Q):
                result = parallel(Kernel(k, a), Kernel(k, b))
                for u in range(Q):
                    for w in range(Q):
                        expected = int(u <= w and not ((w-u)&a) and not ((w-u)&b))
                        assert result.evaluate(u, w) == expected
                        counts["parallel_entries"] += 1
        e, f, g = ("edge", 0), ("edge", Q//2), ("edge", Q-1)
        expressions = (e, ("series", e, e), ("parallel", e, f),
            ("series", ("parallel", e, f), ("parallel", f, g)),
            ("parallel", ("series", e, f), ("series", f, e)),
            ("series", ("parallel", ("series", e, f), ("series", f, e)), g),
            ("parallel", ("series", e, ("series", f, g)), ("series", g, e)))
        for expression in expressions:
            result, work = compile_network(k, expression)
            vertices, edges = graph(expression)
            assert work["leaves"] == len(edges)
            assert work["series"] == vertices-2
            assert work["label_bit_work_proxy"] == max(1, k)*(2*len(edges)-1)
            for u in range(Q):
                for w in range(Q):
                    total = 0
                    for internal in product(range(Q), repeat=vertices-2):
                        values = (u, w)+internal
                        total ^= int(all(values[i] <= values[j] and
                            ((values[j]-values[i]) & a) == 0 for i, j, a in edges))
                        counts["assignments"] += 1
                    assert result.evaluate(u, w) == total
                    counts["boundary_values"] += 1
            counts["graphs"] += 1
    return counts


def large():
    records = []
    for k in (2048, 4096):
        Q = 1 << k
        started = perf_counter()
        # 1024 leaves, fixed alternating series/parallel levels. Acquisition of
        # this supplied decomposition is included in elapsed time.
        nodes = [("edge", (i*257) & (Q-1)) for i in range(1024)]
        for level in range(10):
            op = "series" if level % 2 == 0 else "parallel"
            nodes = [(op, nodes[i], nodes[i+1]) for i in range(0, len(nodes), 2)]
        result, work = compile_network(k, nodes[0])
        tables = result.tables()
        assert len(tables) == k
        checks = 0
        for u, w in ((0, 0), (Q-1, Q-1), (Q-1, 0), (0, Q-1), (7, 11)):
            assert result.evaluate(u, w) == int(u <= w and ((w-u) & result.mask) == 0)
            checks += 1
        records.append(dict(word_bits=k, work=work, output_states=2,
            output_local_tables=k, output_mask=result.mask, boundary_evaluations=checks,
            elapsed_seconds=perf_counter()-started,
            tensor_sha256=sha256(b"".join(t.to_bytes(2, "little") for t in tables)).hexdigest(),
            scope="Supplied decomposition acquisition and compact joins, not a large graph truth-table enumeration or factorization."))
    return records


def deep():
    expression = ("edge", 0)
    for _ in range(2500):
        expression = ("series", expression, ("edge", 0))
    result, work = compile_network(12, expression)
    assert result.mask == 2500 and work["leaves"] == 2501 and work["series"] == 2500
    return dict(depth=2500, word_bits=12, mask=result.mask, work=work)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    names = ("comparator_chain_tensor.py", "comparator_network_tensor.py", "check_comparator_network_tensor.py")
    result = dict(schema="comparator-network-tensor-controls-v1", all_passed=True,
        small=small(), large=large(), deep_decomposition=deep(),
        sources={n:sha256((HERE/n).read_bytes()).hexdigest() for n in names})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
