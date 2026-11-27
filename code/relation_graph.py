#!/usr/bin/env python3
"""Extract a checked modular relation from an explicitly supplied power graph.

This verifies/compiles supplied edges; it does not acquire useful edges.
Only the Python standard library is required. Run `python3 code/relation_graph.py
check` for small deterministic checks, or `... extract graph.json` for a graph
with keys N, nodes, edges (each [i,j,a,b]), and optional root/caps.
"""

import argparse
from collections import deque
import json
from math import gcd
from pathlib import Path


def _integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def extract_relation(N, nodes, edges, root=0, *, check_defects=True, max_vertices=128,
                     max_edges=512, max_modulus_bits=8192,
                     max_label_bits=8192, max_certificate_bits=1_000_000):
    """Return relation, checked factor, no_relation, invalid, or resource_limit.

    Edge [i,j,a,b] asserts nodes[i]**a == nodes[j]**b modulo N, a,b>0.
    Tree pairs are UNREDUCED: root_value**A == nodes[v]**B modulo N.
    No factors or orders are inputs. All graph construction costs are external.
    """
    _integer(N, "N", 3)
    if type(check_defects) is not bool:
        raise ValueError("check_defects must be Boolean")
    for name, value in (("max_vertices", max_vertices), ("max_edges", max_edges),
                        ("max_modulus_bits", max_modulus_bits),
                        ("max_label_bits", max_label_bits),
                        ("max_certificate_bits", max_certificate_bits)):
        _integer(value, name)
    work = dict(modular_power_calls=0, modular_power_exponent_bits=0,
                gcd_calls=0, tree_integer_multiplications=0,
                join_integer_multiplications=0, edges_verified=0,
                relation_checks=0, vertices_reached=0, integer_gcd_calls=0,
                exact_integer_divisions=0, modular_inversions=0,
                modular_multiplications=0, halving_squarings=0)
    out = {"N": N, "root": root, "check_defects": check_defects, "work": work}

    def stop(status, **fields):
        return dict(out, status=status, **fields)

    if N.bit_length() > max_modulus_bits:
        return stop("resource_limit", reason="modulus_bits")
    if not isinstance(nodes, (list, tuple)) or not nodes:
        raise ValueError("nodes must be a nonempty explicit list")
    if not isinstance(edges, (list, tuple)):
        raise ValueError("edges must be an explicit list")
    v, e = len(nodes), len(edges)
    if v > max_vertices or e > max_edges:
        return stop("resource_limit", reason="graph_size",
                    vertex_count=v, edge_count=e)
    _integer(root, "root")
    if root >= v:
        raise ValueError("root outside node list")
    for x in nodes:
        _integer(x, "node")
        if x >= N:
            raise ValueError("nodes must be canonical residues")
    label_bits = 1
    for row in edges:
        if not isinstance(row, (list, tuple)) or len(row) != 4:
            raise ValueError("edge must be [i,j,a,b]")
        i, j, a, b = row
        _integer(i, "edge source")
        _integer(j, "edge target")
        _integer(a, "a", 1)
        _integer(b, "b", 1)
        if i >= v or j >= v:
            raise ValueError("edge endpoint outside node list")
        label_bits = max(label_bits, a.bit_length(), b.bit_length())
    certificate_bits = (2 * v - 1) * label_bits + 1
    out["plan"] = dict(vertex_count=v, edge_count=e,
                       modulus_bits=N.bit_length(), label_bits=label_bits,
                       certificate_bit_bound=certificate_bits,
                       tree_product_bit_bound=(v - 1) * label_bits + 1,
                       retained_tree_product_bits_bound=
                       2 * v * ((v - 1) * label_bits + 1))
    if label_bits > max_label_bits:
        return stop("resource_limit", reason="label_bits")
    if certificate_bits > max_certificate_bits:
        return stop("resource_limit", reason="certificate_bits")

    def common(a):
        work["gcd_calls"] += 1
        return gcd(a, N)

    def power(x, a):
        work["modular_power_calls"] += 1
        work["modular_power_exponent_bits"] += a.bit_length()
        return pow(x, a, N)

    for i, x in enumerate(nodes):
        g = common(x)
        if 1 < g < N:
            return stop("factor", factor=g, reason="node_gcd", node=i)
        if g == N:
            return stop("invalid", reason="nonunit_node", node=i)
    for k, (i, j, a, b) in enumerate(edges):
        left, right = power(nodes[i], a), power(nodes[j], b)
        g = common(left - right)
        if 1 < g < N:
            return stop("factor", factor=g, reason="edge_difference", edge=k,
                        left=left, right=right)
        if g == 1:
            return stop("invalid", reason="false_edge", edge=k,
                        left=left, right=right)
        work["edges_verified"] += 1

    adjacency = [[] for _ in nodes]
    for k, (i, j, a, b) in enumerate(edges):
        adjacency[i].append((j, a, b, k, True))
        adjacency[j].append((i, b, a, k, False))
    pairs = [None] * v
    pairs[root] = dict(A=1, B=1, parent=None, edge=None, forward=None, depth=0)
    queue, visit_order = deque([root]), []
    while queue:
        i = queue.popleft()
        visit_order.append(i)
        for j, a, b, k, forward in adjacency[i]:
            if pairs[j] is not None:
                continue
            state = pairs[i]
            pairs[j] = dict(A=state["A"] * a, B=state["B"] * b,
                            parent=i, edge=k, forward=forward,
                            depth=state["depth"] + 1)
            work["tree_integer_multiplications"] += 2
            queue.append(j)
    work["vertices_reached"] = len(visit_order)
    out["tree_pairs"] = pairs
    out["visit_order"] = visit_order

    def relation(M, **witness):
        work["relation_checks"] += 1
        assert M > 0 and M.bit_length() <= certificate_bits
        residue = power(nodes[root], M)
        if residue != 1:
            raise AssertionError("internal certificate failed final modular check")
        return stop("relation", exponent=M, exponent_bits=M.bit_length(),
                    checked_residue=residue, **witness)

    for i in visit_order:
        if nodes[i] == 1:
            return relation(pairs[i]["A"], reason="identity_anchor", node=i)
    for k, (i, j, a, b) in enumerate(edges):
        if pairs[i] is None:
            continue
        assert pairs[j] is not None
        pi, pj = pairs[i], pairs[j]
        left = pi["A"] * a * pj["B"]
        right = pj["A"] * b * pi["B"]
        work["join_integer_multiplications"] += 4
        if left != right:
            return relation(abs(left - right), reason="inconsistent_edge",
                            edge=k, left_exponent=left, right_exponent=right,
                            rooted_walk_length=pi["depth"] + pj["depth"] + 1)
    # Rational consistency does not let us cancel common exponent factors.
    # Instead their cancellation defect is an explicitly annihilated unit.
    out["defects"] = defects = []
    if check_defects:
        for i in visit_order:
            pair = pairs[i]
            work["integer_gcd_calls"] += 1
            g = gcd(pair["A"], pair["B"])
            if g == 1:
                continue
            a, b = pair["A"] // g, pair["B"] // g
            work["exact_integer_divisions"] += 2
            inv = pow(nodes[i], -1, N)
            work["modular_inversions"] += 1
            h = power(nodes[root], a) * power(inv, b) % N
            work["modular_multiplications"] += 1
            assert power(h, g) == 1
            h_gcd = common(h - 1)
            defect = dict(node=i, g=g, reduced_A=a, reduced_B=b,
                          node_inverse=inv, unit=h, checked_residue=1,
                          identity_gcd=h_gcd)
            defects.append(defect)
            if 1 < h_gcd < N:
                return stop("factor", factor=h_gcd, reason="normalization_defect", node=i)
            if h_gcd == N or g % 2:
                continue
            odd, twos = g, 0
            while odd % 2 == 0:
                odd //= 2
                work["exact_integer_divisions"] += 1
                twos += 1
            z = power(h, odd)
            half = dict(odd=odd, twos=twos, initial=z, squarings=0)
            defect["halving"] = half
            if z == 1:
                half["reason"] = "odd_part_identity"
                continue
            for _ in range(twos):
                previous, z = z, z * z % N
                work["halving_squarings"] += 1
                half["squarings"] += 1
                if z == 1:
                    split = common(previous - 1)
                    half.update(previous=previous, terminal=z, gcd=split)
                    if 1 < split < N:
                        return stop("factor", factor=split, reason="defect_halving", node=i)
                    half["reason"] = "halving_miss"
                    break
            else:
                raise AssertionError("verified defect annihilator did not reach identity")
    return stop("no_relation", reason="consistent_reachable_weights")


def _check_tree(result, nodes, edges):
    N, root = result["N"], result["root"]
    for i, row in enumerate(result.get("tree_pairs", [])):
        if row is not None:
            assert pow(nodes[root], row["A"], N) == pow(nodes[i], row["B"], N)
            if row["parent"] is not None:
                parent = result["tree_pairs"][row["parent"]]
                a, b = edges[row["edge"]][2:]
                if not row["forward"]:
                    a, b = b, a
                assert (row["A"], row["B"]) == (parent["A"] * a, parent["B"] * b)
    for defect in result.get("defects", []):
        i = defect["node"]
        pair = result["tree_pairs"][i]
        assert defect["g"] == gcd(pair["A"], pair["B"]) > 1
        assert pair["A"] == defect["g"] * defect["reduced_A"]
        assert pair["B"] == defect["g"] * defect["reduced_B"]
        assert nodes[i] * defect["node_inverse"] % N == 1
        assert (defect["unit"] * pow(nodes[i], defect["reduced_B"], N)) % N == pow(nodes[root], defect["reduced_A"], N)
        assert pow(defect["unit"], defect["g"], N) == 1
        assert defect["identity_gcd"] == gcd(defect["unit"] - 1, N)
        if "halving" in defect:
            half = defect["halving"]
            assert half["odd"] % 2 and half["odd"] << half["twos"] == defect["g"]
            z = pow(defect["unit"], half["odd"], N)
            assert z == half["initial"]
            for _ in range(half["squarings"]):
                previous, z = z, pow(z, 2, N)
            if half["squarings"]:
                assert z == half["terminal"] == 1
                assert previous == half["previous"]
                assert half["gcd"] == gcd(previous - 1, N)
    if result["status"] == "relation":
        assert result["exponent"] > 0
        assert pow(nodes[root], result["exponent"], N) == 1
    if result["status"] == "factor":
        assert 1 < result["factor"] < N and N % result["factor"] == 0


def checks():
    """Bounded controls, not evidence for a general edge-acquisition rate."""
    records = []

    def case(name, N, nodes, edges, status, **caps):
        result = extract_relation(N, nodes, edges, **caps)
        assert result["status"] == status, (name, result)
        _check_tree(result, nodes, edges)
        records.append(dict(name=name, N=N, nodes=nodes, edges=edges,
                            caps=caps, result=result))
        return result

    case("balanced_power_triangle", 77, [2, 4, 16],
         [[0, 1, 2, 1], [1, 2, 2, 1], [0, 2, 4, 1]], "no_relation")
    row = case("modular_wrap_triangle", 77, [2, 4, 16],
               [[0, 1, 2, 1], [1, 2, 2, 1], [2, 0, 8, 2]], "relation")
    assert row["exponent"] == 30
    row = case("torsion_identity_anchor", 15, [14, 1], [[0, 1, 2, 2]], "relation")
    assert row["exponent"] == 2 and pow(14, 1, 15) != 1
    case("disconnected_unbalanced_cycle", 77, [2, 76], [[1, 1, 2, 4]], "no_relation")
    case("reverse_tree_edge", 77, [4, 2, 16],
         [[1, 0, 2, 1], [0, 2, 2, 1], [2, 1, 8, 2]], "relation")
    case("edge_factor", 77, [2, 9], [[0, 1, 1, 1]], "factor")
    case("node_factor", 77, [2, 7], [], "factor")
    case("false_edge", 77, [2, 3], [[0, 1, 1, 1]], "invalid")
    case("zero_node", 77, [2, 0], [], "invalid")
    huge = 1 << 4096
    row = case("large_encoded_labels", 77, [2], [[0, 0, huge + 30, huge]], "relation")
    assert row["exponent"] == 30
    case("vertex_cap", 77, [2, 4], [], "resource_limit", max_vertices=1)
    case("edge_cap", 77, [2], [[0, 0, 1, 1]], "resource_limit", max_edges=0)
    case("label_cap", 77, [2], [[0, 0, huge + 30, huge]], "resource_limit", max_label_bits=64)
    case("certificate_cap", 77, [2, 4], [[0, 1, 2, 1]], "resource_limit", max_certificate_bits=1)
    case("modulus_cap", 77, [2], [], "resource_limit", max_modulus_bits=4)
    case("balanced_torsion_factor", 77, [9, 2], [[0, 1, 2, 2]], "factor")
    row = case("balanced_torsion_halving", 77, [6, 3], [[0, 1, 30, 30]], "factor")
    assert row["reason"] == "defect_halving"
    case("balanced_odd_torsion_miss", 91, [32, 2], [[0, 1, 3, 3]], "no_relation")
    case("defect_disabled", 77, [9, 2], [[0, 1, 2, 2]], "no_relation", check_defects=False)
    for row in records:
        if row["result"]["status"] == "resource_limit":
            assert not any(row["result"]["work"].values())

    # Exact small power graphs: the closing equality may wrap by a nonzero
    # order multiple. No orders/factors are passed to the production extractor.
    finite_cases = 0
    for N in (15, 21, 35, 55, 77, 91):
        for u in range(2, N):
            if gcd(u, N) != 1:
                continue
            nodes = [u, pow(u, 2, N), pow(u, 3, N)]
            for a in range(1, 9):
                for b in range(1, 9):
                    if pow(nodes[1], a, N) != pow(nodes[2], b, N):
                        continue
                    edges = [[0, 1, 2, 1], [0, 2, 3, 1], [1, 2, a, b]]
                    result = extract_relation(N, nodes, edges)
                    _check_tree(result, nodes, edges)
                    anchored = 1 in nodes
                    assert result["status"] == ("relation" if anchored or 2 * a != 3 * b else "no_relation")
                    finite_cases += 1
    return dict(all_passed=True, explicit_controls=records,
                finite_verified_graphs=finite_cases,
                scope="Extraction checks only; no acquisition probability inferred.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "extract"))
    parser.add_argument("input", nargs="?")
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.mode == "check":
        result = checks()
    else:
        if not args.input:
            parser.error("extract requires a JSON input path")
        data = json.loads(Path(args.input).read_text())
        result = extract_relation(data["N"], data["nodes"], data["edges"],
                                  data.get("root", 0), **data.get("caps", {}))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    if args.mode == "check":
        print(json.dumps({"all_passed": True,
                          "explicit_controls": len(result["explicit_controls"]),
                          "finite_verified_graphs": result["finite_verified_graphs"]}))
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
