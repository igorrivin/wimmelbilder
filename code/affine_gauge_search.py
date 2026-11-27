#!/usr/bin/env python3
"""Bounded exact binary-edge gauge search for an affine parity skeleton.

This checks a specified tensorization.  It does not search over gate fusion,
elimination, auxiliary wires, or other tractable classes.  A negative search
result is not a statement about the complexity of multiplication or factoring.
The CSP search is explicitly capped and can be exponential in its edge count.
"""

import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


I = (1, 0, 0, 1)
X = (0, 1, 1, 0)
L = (1, 0, 1, 1)
U = (1, 1, 0, 1)


def matmul(a, b, modulus=2):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % modulus
                 for i in range(2) for j in range(2))


MATRICES = (I, X, L, matmul(X, L), U, matmul(X, U))
MATRIX_NAMES = ('I', 'X', 'L', 'XL', 'U', 'XU')


def inverse_transpose(a, modulus=2):
    determinant = (a[0]*a[3]-a[1]*a[2]) % modulus
    inverse = pow(determinant, -1, modulus)
    return tuple(inverse*x % modulus for x in (a[3], -a[2], -a[1], a[0]))


DUAL = tuple(MATRICES.index(inverse_transpose(a)) for a in MATRICES)


def integer(x, name, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return x


def transform(tensor, gauges, modulus=2):
    """Apply one 2 by 2 matrix on each leg, first leg most significant."""
    n = len(gauges)
    if len(tensor) != 1 << n:
        raise ValueError('tensor size does not match its legs')
    current = [x % modulus for x in tensor]
    for leg, matrix in enumerate(gauges):
        bit = 1 << (n-1-leg)
        out = current.copy()
        for i in range(1 << n):
            if i & bit:
                continue
            a, b = current[i], current[i | bit]
            out[i] = (matrix[0]*a+matrix[1]*b) % modulus
            out[i | bit] = (matrix[2]*a+matrix[3]*b) % modulus
        current = out
    return tuple(current)


def binary_rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def affine_support(tensor):
    support = [i for i, x in enumerate(tensor) if x % 2]
    if not support:
        return dict(affine=True, empty=True, dimension=None, support=[])
    dimension = binary_rank(i ^ support[0] for i in support)
    return dict(affine=len(support) == 1 << dimension, empty=False,
                dimension=dimension, support=support)


def truth_table(arity, predicate):
    return tuple(int(predicate(*bits)) for bits in product((0, 1), repeat=arity))


COPY = truth_table(3, lambda a, b, c: a == b == c)
AND = truth_table(3, lambda a, b, c: c == (a & b))
XOR = truth_table(3, lambda a, b, c: c == (a ^ b))
EQUALITY = (1, 0, 0, 1)
FUSED_AND_COPY = truth_table(4, lambda a, b, c, d: c == d == (a & b))
TENSORS = dict(copy=COPY, and_gate=AND, xor_gate=XOR,
               equality=EQUALITY, any=(1, 1), zero=(1, 0), one=(0, 1),
               fused_and_copy=FUSED_AND_COPY)


@lru_cache(maxsize=64)
def allowed_gauges(tensor):
    n = len(tensor).bit_length()-1
    if not tensor or len(tensor) != 1 << n or n > 4:
        raise ValueError('local classification supports at most four binary legs')
    return tuple(indices for indices in product(range(6), repeat=n)
                 if affine_support(transform(tensor, [MATRICES[i] for i in indices]))['affine'])


def flattening(tensor, row_legs):
    n = len(tensor).bit_length()-1
    row_legs = tuple(row_legs)
    column_legs = tuple(i for i in range(n) if i not in row_legs)
    rows = [0] * (1 << len(row_legs))
    for index, coefficient in enumerate(tensor):
        if coefficient % 2:
            bits = [(index >> (n-1-i)) & 1 for i in range(n)]
            r = sum(bits[i] << (len(row_legs)-1-j) for j, i in enumerate(row_legs))
            c = sum(bits[i] << (len(column_legs)-1-j) for j, i in enumerate(column_legs))
            rows[r] ^= 1 << c
    return dict(row_legs=list(row_legs), column_legs=list(column_legs),
                rows=rows, rank=binary_rank(rows))


def network(nodes, edges):
    return dict(nodes=[dict(name=name, tensor=list(t)) for name, t in nodes],
                edges=[[list(a), list(b)] for a, b in edges])


def validate_network(net):
    if not isinstance(net, dict) or not isinstance(net.get('nodes'), list) or not isinstance(net.get('edges'), list):
        raise ValueError('expected nodes and edges lists')
    arities = []
    for node in net['nodes']:
        t = node['tensor']
        if not isinstance(t, list) or not t or any(type(x) is not int for x in t):
            raise ValueError('tensor must be a nonempty integer list')
        arity = len(t).bit_length()-1
        if len(t) != 1 << arity:
            raise ValueError('tensor size must be a power of two')
        arities.append(arity)
    ports = {}
    for edge, ends in enumerate(net['edges']):
        if not isinstance(ends, list) or len(ends) != 2:
            raise ValueError('each edge needs two ports')
        for side, port in enumerate(ends):
            if not isinstance(port, list) or len(port) != 2:
                raise ValueError('each port is a node/leg pair')
            node, leg = port
            integer(node, 'node'); integer(leg, 'leg')
            if node >= len(arities) or leg >= arities[node] or (node, leg) in ports:
                raise ValueError('invalid or repeated port')
            ports[node, leg] = edge, side
    if len(ports) != sum(arities):
        raise ValueError('every tensor leg must have exactly one edge')
    return arities, ports


def transformed_network(net, solution):
    arities, ports = validate_network(net)
    transformed = []
    for node, arity in enumerate(arities):
        gauges = []
        for leg in range(arity):
            edge, side = ports[node, leg]
            matrix = MATRICES[solution[edge]]
            gauges.append(inverse_transpose(matrix, 4) if side else matrix)
        value = transform(net['nodes'][node]['tensor'], gauges, 4)
        affine = affine_support(value)
        assert affine['affine']
        transformed.append(dict(name=net['nodes'][node]['name'],
                                tensor_mod4=list(value), parity=affine))
    return transformed


def library_gauges(net, *, max_nodes=10000, max_edges=20000):
    """Exact O(nodes+edges) compiler for COPY3, XOR3, AND and unary parities.

    The coefficient ring is Z/4.  The library specifies only tensor parities:
    arbitrary even corrections are admitted.  An unsupported local parity is
    returned explicitly; it is not asserted to be ungaugeable.
    """
    integer(max_nodes, 'max_nodes'); integer(max_edges, 'max_edges')
    arities, ports = validate_network(net)
    work = dict(coefficient_entries=0, edge_domain_tests=0)
    result = dict(work=work)
    if len(arities) > max_nodes or len(net['edges']) > max_edges:
        return dict(result, status='resource_limit', reason='network_size')
    domains = {}
    classifications = []
    for node, arity in enumerate(arities):
        if arity > 3:
            return dict(result, status='unsupported', node=node, reason='arity')
        parity = tuple(x % 2 for x in net['nodes'][node]['tensor'])
        work['coefficient_entries'] += len(parity)
        if arity <= 1:
            kind, leg_domains = 'scalar_or_unary', [tuple(range(6))]*arity
        elif parity == COPY:
            kind, leg_domains = 'copy', [(0, 1)]*3
        elif parity == XOR:
            kind, leg_domains = 'xor', [(0, 1)]*3
        elif parity == AND:
            kind, leg_domains = 'and', [(2, 3), (2, 3), (4, 5)]
        else:
            return dict(result, status='unsupported', node=node, reason='local_parity')
        classifications.append(kind)
        for leg, domain in enumerate(leg_domains):
            domains[node, leg] = domain
    solution = []
    for edge, (first, second) in enumerate(net['edges']):
        left, right = domains[tuple(first)], domains[tuple(second)]
        candidates = []
        for gauge in range(6):
            work['edge_domain_tests'] += 1
            if gauge in left and DUAL[gauge] in right:
                candidates.append(gauge)
        if not candidates:
            return dict(result, status='unsatisfiable',
                        contradiction=dict(edge=edge, first=first, second=second,
                                           first_allowed=list(left), second_allowed=list(right),
                                           required_at_first=sorted(DUAL[g] for g in right)))
        solution.append(candidates[0])
    return dict(result, status='satisfiable', classifications=classifications,
                edge_gauges=solution, transformed=transformed_network(net, solution))


def solve_gauges(net, *, max_nodes=64, max_edges=64, max_arity=4,
                 max_local_tuples=20000, max_search_nodes=1000):
    """Complete finite CSP if it finishes; otherwise resource_limit, never a miss.

    Edge gauge M acts on the first endpoint and M^{-T} on the second.
    Arc consistency is followed by deterministic depth-first branching.
    """
    for name, value in locals().copy().items():
        if name.startswith('max_'):
            integer(value, name)
    arities, ports = validate_network(net)
    plan = dict(nodes=len(arities), edges=len(net['edges']),
                max_arity=max(arities, default=0),
                local_tuple_bound=sum(6**n for n in arities),
                search_node_cap=max_search_nodes)
    # Coverage counts local cases certified; the cache can reuse a prior
    # tensor classification, so this is not an actual repeated-work counter.
    work = dict(local_tuple_coverage=0, search_nodes=0, arc_row_tests=0)
    base = dict(plan=plan, work=work)
    for actual, cap, reason in ((plan['nodes'], max_nodes, 'nodes'),
                                (plan['edges'], max_edges, 'edges'),
                                (plan['max_arity'], max_arity, 'arity'),
                                (plan['local_tuple_bound'], max_local_tuples, 'local_tuples')):
        if actual > cap:
            return dict(base, status='resource_limit', reason=reason)
    if plan['max_arity'] > 4:
        return dict(base, status='resource_limit', reason='implemented_arity')
    constraints = []
    for node, arity in enumerate(arities):
        tensor = tuple(x % 2 for x in net['nodes'][node]['tensor'])
        work['local_tuple_coverage'] += 6**arity
        node_edges = tuple(sorted({ports[node, leg][0] for leg in range(arity)}))
        rows = set()
        for gauges in allowed_gauges(tensor):
            row = {}
            for leg, gauge in enumerate(gauges):
                edge, side = ports[node, leg]
                value = DUAL[gauge] if side else gauge
                if edge in row and row[edge] != value:
                    break
                row[edge] = value
            else:
                rows.add(tuple(row[e] for e in node_edges))
        constraints.append((node_edges, tuple(sorted(rows))))

    class SearchLimit(Exception):
        pass

    first_contradiction = None

    def visit(domains):
        nonlocal first_contradiction
        if work['search_nodes'] >= max_search_nodes:
            raise SearchLimit
        work['search_nodes'] += 1
        changed = True
        while changed:
            changed = False
            for node, (edges, rows) in enumerate(constraints):
                compatible = []
                for row in rows:
                    work['arc_row_tests'] += 1
                    if all(value in domains[e] for e, value in zip(edges, row)):
                        compatible.append(row)
                if not compatible:
                    if first_contradiction is None:
                        first_contradiction = dict(node=node, name=net['nodes'][node]['name'],
                                                   edge_domains={str(e): sorted(domains[e]) for e in edges})
                    return None
                for column, edge in enumerate(edges):
                    smaller = domains[edge] & {row[column] for row in compatible}
                    if smaller != domains[edge]:
                        domains[edge] = smaller
                        changed = True
        remaining = [i for i, domain in enumerate(domains) if len(domain) > 1]
        if not remaining:
            return [next(iter(domain)) for domain in domains]
        edge = min(remaining, key=lambda e: (len(domains[e]), e))
        for value in sorted(domains[edge]):
            child = [set(domain) for domain in domains]
            child[edge] = {value}
            result = visit(child)
            if result is not None:
                return result
        return None

    try:
        solution = visit([set(range(6)) for _ in net['edges']])
    except SearchLimit:
        return dict(base, status='resource_limit', reason='search_nodes')
    if solution is None:
        return dict(base, status='unsatisfiable', first_contradiction=first_contradiction)
    return dict(base, status='satisfiable', edge_gauges=solution,
                transformed=transformed_network(net, solution))


def contract_literal(net, tensors=None, max_edges=16):
    arities, ports = validate_network(net)
    if len(net['edges']) > max_edges:
        raise ValueError('literal contraction edge cap')
    if tensors is None:
        tensors = [node['tensor'] for node in net['nodes']]
    total = 0
    for assignment in range(1 << len(net['edges'])):
        term = 1
        for node, arity in enumerate(arities):
            index = 0
            for leg in range(arity):
                edge, _ = ports[node, leg]
                index = 2*index+((assignment >> edge) & 1)
            term *= tensors[node][index]
        total += term
    return total % 4


def circuit_network(gates, inputs, outputs, output_value=None):
    """Expand each three-occurrence wire into COPY3; no eliminations performed."""
    nodes, occurrences = [], {}

    def add(name, tensor, wires):
        node = len(nodes)
        nodes.append((name, tensor))
        for leg, wire in enumerate(wires):
            occurrences.setdefault(wire, []).append((node, leg))

    for name, kind, wires in gates:
        add(name, TENSORS[kind], wires)
    for wire in inputs:
        add('input_'+wire, (1, 1), [wire])
    for bit, wire in enumerate(outputs):
        tensor = (1, 1) if output_value is None else ((0, 1) if (output_value >> bit) & 1 else (1, 0))
        add('output_'+wire, tensor, [wire])
    edges = []
    for wire, ends in occurrences.items():
        if len(ends) == 2:
            edges.append(ends)
        elif len(ends) == 3:
            node = len(nodes)
            nodes.append(('copy_'+wire, COPY))
            edges.extend([[end, (node, leg)] for leg, end in enumerate(ends)])
        else:
            raise ValueError('this circuit builder requires wire multiplicity two or three')
    return network(nodes, edges)


def checks():
    local = []
    for name, tensor in TENSORS.items():
        arity = len(tensor).bit_length()-1
        allowed = allowed_gauges(tensor)
        local.append(dict(name=name, tensor=list(tensor), arity=arity,
                          tested=6**arity, allowed=[list(g) for g in allowed]))
        # Separate affine criterion: a nonempty set is an affine coset iff
        # it is closed under x XOR y XOR the chosen support basepoint.
        independently_allowed = []
        for gauges in product(range(6), repeat=arity):
            value = transform(tensor, [MATRICES[g] for g in gauges])
            support = {i for i, v in enumerate(value) if v}
            affine = not support or all(x ^ y ^ min(support) in support
                                        for x in support for y in support)
            if affine:
                independently_allowed.append(gauges)
        assert tuple(independently_allowed) == allowed
    assert set(allowed_gauges(COPY)) == set(product((0, 1), repeat=3))
    assert set(allowed_gauges(XOR)) == set(product((0, 1), repeat=3))
    assert set(allowed_gauges(AND)) == set(product((2, 3), (2, 3), (4, 5)))
    assert not allowed_gauges(FUSED_AND_COPY)
    assert transform(COPY, (L, L, U)) == AND
    assert set(MATRICES) == {m for m in product((0, 1), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % 2}

    # Exhaust ALL four-bit affine subsets, generated by translating each
    # binary linear span; independently test every two-versus-two cut rank.
    affine_sets = set()
    for basis in product(range(16), repeat=4):
        span = {0}
        for vector in basis:
            span |= {x ^ vector for x in tuple(span)}
        affine_sets.add(tuple(sorted(span)))
    translates = {tuple(sorted(x ^ b for x in span)) for span in affine_sets for b in range(16)}
    rank_controls = []
    for row_legs in ((0, 1), (0, 2), (0, 3)):
        histogram = {}
        for support in translates:
            tensor = tuple(int(i in support) for i in range(16))
            rank = flattening(tensor, row_legs)['rank']
            assert rank in (1, 2, 4)
            histogram[rank] = histogram.get(rank, 0)+1
        rank_controls.append(dict(row_legs=list(row_legs), affine_sets=len(translates),
                                  rank_histogram=histogram))
    fused_cut = flattening(FUSED_AND_COPY, (0, 2))
    assert fused_cut['rank'] == 3

    two_gate_links = []
    for left_name, right_name in product(('copy', 'xor_gate', 'and_gate'), repeat=2):
        for left_leg, right_leg in product(range(3), repeat=2):
            nodes = [(left_name, TENSORS[left_name]), (right_name, TENSORS[right_name])]
            edges = [[(0, left_leg), (1, right_leg)]]
            for node, omit in ((0, left_leg), (1, right_leg)):
                for leg in range(3):
                    if leg != omit:
                        leaf = len(nodes)
                        nodes.append((f'leaf_{leaf}', (1, 1)))
                        edges.append([(node, leg), (leaf, 0)])
            net = network(nodes, edges)
            library, search = library_gauges(net), solve_gauges(net)
            assert library['status'] == search['status']
            two_gate_links.append(dict(left=left_name, right=right_name,
                                       left_leg=left_leg, right_leg=right_leg,
                                       status=library['status']))

    positive_chain = circuit_network(
        [('a', 'and_gate', ('x', 'y', 't')), ('b', 'and_gate', ('t', 'z', 'o'))],
        ('x', 'y', 'z'), ('o',))
    positive_cycle = circuit_network(
        [('a', 'and_gate', ('x', 'a', 'y')), ('b', 'and_gate', ('y', 'b', 'x'))],
        ('a', 'b'), ())
    and_copy = network([('and', AND), ('copy', COPY)]+[(str(i), (1, 1)) for i in range(4)],
                       [[(0, 2), (1, 0)], [(0, 0), (2, 0)], [(0, 1), (3, 0)],
                        [(1, 1), (4, 0)], [(1, 2), (5, 0)]])
    and_xor = network([('and', AND), ('xor', XOR)]+[(str(i), (1, 1)) for i in range(4)],
                      [[(0, 2), (1, 0)], [(0, 0), (2, 0)], [(0, 1), (3, 0)],
                       [(1, 1), (4, 0)], [(1, 2), (5, 0)]])
    with_wire = network([('and', AND), ('wire', EQUALITY), ('copy', COPY)] +
                        [(str(i), (1, 1)) for i in range(4)],
                        [[(0, 2), (1, 0)], [(1, 1), (2, 0)], [(0, 0), (3, 0)],
                         [(0, 1), (4, 0)], [(2, 1), (5, 0)], [(2, 2), (6, 0)]])
    fused = network([('fused', FUSED_AND_COPY)]+[(str(i), (1, 1)) for i in range(4)],
                    [[(0, i), (i+1, 0)] for i in range(4)])
    multiplier_gates = [
        ('p00', 'and_gate', ('a0', 'b0', 'p00')),
        ('p01', 'and_gate', ('a0', 'b1', 'p01')),
        ('p10', 'and_gate', ('a1', 'b0', 'p10')),
        ('p11', 'and_gate', ('a1', 'b1', 'p11')),
        ('s1', 'xor_gate', ('p01', 'p10', 's1')),
        ('c1', 'and_gate', ('p01', 'p10', 'c1')),
        ('s2', 'xor_gate', ('p11', 'c1', 's2')),
        ('c2', 'and_gate', ('p11', 'c1', 'c2'))]
    multiplier = circuit_network(multiplier_gates, ('a0', 'a1', 'b0', 'b1'),
                                 ('p00', 's1', 's2', 'c2'))
    multiplier_six = circuit_network(multiplier_gates, ('a0', 'a1', 'b0', 'b1'),
                                     ('p00', 's1', 's2', 'c2'), 6)
    weighted = json.loads(json.dumps(positive_chain))
    for i, node in enumerate(weighted['nodes']):
        node['tensor'] = [(value+2*((j+i) % 3 == 0)) % 4 for j, value in enumerate(node['tensor'])]
    networks = []
    for name, net, expected in [('and_chain', positive_chain, True),
                                ('and_cycle', positive_cycle, True),
                                ('weighted_mod4_and_chain', weighted, True),
                                ('and_copy_edge', and_copy, False),
                                ('and_xor_edge', and_xor, False),
                                ('and_equality_copy_path', with_wire, False),
                                ('fused_and_copy', fused, False),
                                ('two_bit_multiplier_open', multiplier, False),
                                ('two_bit_multiplier_output_six', multiplier_six, False)]:
        result = solve_gauges(net)
        assert result['status'] == ('satisfiable' if expected else 'unsatisfiable')
        record = dict(name=name, network=net, result=result)
        library = library_gauges(net)
        record['library_result'] = library
        if library['status'] != 'unsupported':
            assert library['status'] == result['status']
        if expected:
            before = contract_literal(net)
            after = contract_literal(net, [t['tensor_mod4'] for t in result['transformed']])
            assert before == after
            record['contraction_mod4'] = [before, after]
            library_after = contract_literal(net, [t['tensor_mod4'] for t in library['transformed']])
            assert before == library_after
            record['library_contraction_mod4'] = library_after
        networks.append(record)
    literal_products = []
    for a, b in product(range(4), repeat=2):
        values = dict(a0=a & 1, a1=a >> 1, b0=b & 1, b1=b >> 1)
        for _, kind, (x, y, out) in multiplier_gates:
            values[out] = values[x] & values[y] if kind == 'and_gate' else values[x] ^ values[y]
        value = sum(values[wire] << bit for bit, wire in enumerate(('p00', 's1', 's2', 'c2')))
        assert value == a*b
        literal_products.append([a, b, value])

    cap_records = []
    for kwargs in (dict(max_nodes=0), dict(max_edges=0), dict(max_arity=2),
                   dict(max_local_tuples=0), dict(max_search_nodes=0)):
        result = solve_gauges(positive_chain, **kwargs)
        assert result['status'] == 'resource_limit'
        cap_records.append(dict(limits=kwargs, result=result))
    library_caps = []
    for kwargs in (dict(max_nodes=0), dict(max_edges=0)):
        result = library_gauges(positive_chain, **kwargs)
        assert result['status'] == 'resource_limit'
        library_caps.append(dict(limits=kwargs, result=result))
    return dict(schema='affine-gauge-search-v1', all_passed=True,
                matrices=[dict(name=name, entries=list(m), dual=DUAL[i])
                          for i, (name, m) in enumerate(zip(MATRIX_NAMES, MATRICES))],
                scope=dict(local_arity_cap=4, fixed_tensorization_only=True,
                           no_fusion_or_elimination_search=True,
                           csp_is_capped_not_a_polynomial_algorithm=True,
                           library_compiler_is_linear_in_nodes_plus_edges=True),
                local_classifications=local, affine_rank_controls=rank_controls,
                fused_cut=fused_cut, two_gate_links=two_gate_links, networks=networks,
                literal_two_bit_products=literal_products, resource_records=cap_records,
                library_resource_records=library_caps,
                summary=dict(local_gauge_tuples=sum(row['tested'] for row in local),
                             affine_four_leg_sets=len(translates),
                             affine_cut_rank_checks=len(translates)*3,
                             networks=len(networks), positive_networks=3,
                             negative_networks=6, literal_multiplier_inputs=16,
                             library_supported_networks=sum(row['library_result']['status'] != 'unsupported'
                                                            for row in networks),
                             two_gate_links=len(two_gate_links),
                             compatible_two_gate_links=sum(row['status'] == 'satisfiable'
                                                           for row in two_gate_links),
                             caps=len(cap_records)+len(library_caps)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=result['all_passed'], **result['summary']), sort_keys=True))


if __name__ == '__main__':
    main()
