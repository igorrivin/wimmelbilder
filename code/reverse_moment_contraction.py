#!/usr/bin/env python3
"""Capped symbolic residue contraction and reverse first/mixed moments.

The circuit is over F2[t_0,...,t_(n-1)], not Boolean functions modulo t_i^2=t_i.
Only formal zero/one and XOR-identical-wire simplifications are used.  Reverse
evaluation uses either F2 or its two-bit dual-number algebra.  Circuit
acquisition, graph storage, and index loops are explicitly charged.
For acquisition work A and final arithmetic-gate count W, the two evaluations
add O(W+n) constant-bit coefficient operations; integer indices and graph
metadata retain their separate bit-length costs.
"""

import argparse
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path
from time import perf_counter

import shared_residue_network as shared
import residue_moment_contraction as packed


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class LimitReached(Exception):
    def __init__(self, reason):
        self.reason = reason


def dag_encoding_bits(node_count, width, id_bits=None):
    """Fixed-width logical records: opcode, two fields, input IDs, output ID."""
    bits = max(1, node_count.bit_length(), width.bit_length()) if id_bits is None else id_bits
    return node_count*(3+2*bits)+(width+1)*bits


class CircuitBuilder:
    """No evaluation, no hash-consing, no Boolean-idempotence simplification."""

    def __init__(self, width, *, max_nodes, max_edges, max_requests, max_tape_bits,
                 live_guard=lambda bits: None):
        self.width = width
        self.nodes, self.inputs = [], []
        self.edges = self.requests = self.add_requests = self.mul_requests = 0
        self.folded_requests = 0
        self.max_nodes, self.max_edges, self.max_requests = max_nodes, max_edges, max_requests
        self.max_tape_bits = max_tape_bits
        self.id_bits = max(1, max_nodes.bit_length(), width.bit_length())
        self.live_guard = live_guard
        self.append('zero', 0, 0)
        self.append('one', 0, 0)
        for bit in range(width):
            self.inputs.append(self.append('input', bit, 0))

    def append(self, op, a, b):
        new_count = len(self.nodes)+1
        new_edges = self.edges+(2 if op in ('add', 'mul') else 0)
        if new_count > self.max_nodes:
            raise LimitReached('nodes')
        if new_edges > self.max_edges:
            raise LimitReached('edges')
        storage = dag_encoding_bits(new_count, self.width, self.id_bits)
        if storage > self.max_tape_bits:
            raise LimitReached('tape_bits')
        self.live_guard(storage)
        self.nodes.append([op, a, b])
        self.edges = new_edges
        return new_count-1

    def operation(self, op, a, b):
        if self.requests >= self.max_requests:
            raise LimitReached('arithmetic_requests')
        self.requests += 1
        if op == 'add':
            self.add_requests += 1
            if a == b:
                out = 0
            elif a == 0:
                out = b
            elif b == 0:
                out = a
            else:
                return self.append(op, a, b)
        else:
            self.mul_requests += 1
            if a == 0 or b == 0:
                out = 0
            elif a == 1:
                out = b
            elif b == 1:
                out = a
            else:
                # In particular a == b is NOT simplified.
                return self.append(op, a, b)
        self.folded_requests += 1
        return out

    def add(self, a, b):
        return self.operation('add', a, b)

    def multiply(self, a, b):
        return self.operation('mul', a, b)

    def finish(self, output):
        return dict(width=self.width, nodes=self.nodes, input_nodes=self.inputs, output=output)


def acquire_circuit(network, *, width=None, x_pins=None, y_pins=None,
                    max_width=128, max_variables=512, max_factors=2048,
                    max_domain=64, max_input_entries=200000,
                    max_join_states=100000, max_output_entries=65536,
                    max_total_join_states=2000000, max_index_updates=50000000,
                    max_steps=1024, max_nodes=200000, max_edges=400000,
                    max_arithmetic_requests=10000000, max_tape_bits=20000000,
                    max_live_bits=50000000):
    """Compile a fixed elimination order with shared formal unary bit weights.

    All branches involving a wire use its syntactic identity, never its value
    at t=0. Input 0/1 tables reuse the canonical constant wire IDs. Metadata
    bounds describe logical fixed-width storage, not Python object overhead.
    """
    if network.get('status') != 'complete':
        return dict(status='resource_limit', reason='network_unavailable')
    width = network['parameters']['N'].bit_length() if width is None else width
    integer(width, 'width')
    limits = dict(max_width=max_width, max_variables=max_variables, max_factors=max_factors,
                  max_domain=max_domain, max_input_entries=max_input_entries,
                  max_join_states=max_join_states, max_output_entries=max_output_entries,
                  max_total_join_states=max_total_join_states, max_index_updates=max_index_updates,
                  max_steps=max_steps, max_nodes=max_nodes, max_edges=max_edges,
                  max_arithmetic_requests=max_arithmetic_requests, max_tape_bits=max_tape_bits,
                  max_live_bits=max_live_bits)
    for name, value in limits.items():
        integer(value, name)
    common = dict(width=width, limits=limits)
    work = dict(join_states=0, index_updates=0, eliminated_variables=0,
                source_indicator_checks=0, peak_live_wire_entries=0,
                peak_live_logical_bits=0, peak_output_entries=0, peak_join_states=0,
                temporary_wire_slots=128, incidence_factor_visits=0,
                incidence_scope_tests_upper_bound=0, projection_entries=0,
                hashed_output_wire_entries=0, largest_join_index_bits=1)
    trace, pending, builder = [], None, None
    started = perf_counter()
    live = pending_output = 0
    id_bits = max(1, max_nodes.bit_length(), width.bit_length())

    def stamp():
        if builder is not None:
            work.update(node_count=len(builder.nodes), edge_count=builder.edges,
                        add_requests=builder.add_requests, multiply_requests=builder.mul_requests,
                        arithmetic_requests=builder.requests, folded_requests=builder.folded_requests,
                        reserved_tape_bits=dag_encoding_bits(len(builder.nodes), width, id_bits),
                        canonical_tape_bits=dag_encoding_bits(len(builder.nodes), width),
                        wire_id_bound_bits=id_bits)

    def resource(reason):
        stamp()
        return dict(common, status='resource_limit', reason=reason, work=work,
                    trace=trace, pending=pending, elapsed_seconds=perf_counter()-started)

    def guard_live(tape_bits):
        bound = tape_bits+(live+pending_output+128)*id_bits
        if bound > max_live_bits:
            raise LimitReached('live_bits')
        work['peak_live_logical_bits'] = max(work['peak_live_logical_bits'], bound)

    if width > max_width:
        return resource('width')
    domains = network['domains']
    if not isinstance(domains, list):
        raise ValueError('domains must be an explicit list')
    if len(domains) > max_variables:
        return resource('network_size')
    for domain in domains:
        integer(domain, 'domain', 1)
        if domain > max_domain:
            return resource('domain')
    for pins in (x_pins, y_pins):
        if pins is not None and not isinstance(pins, dict):
            raise ValueError('pins must be dictionaries')
    if len(network['factors'])+width+len(x_pins or {})+len(y_pins or {}) > max_factors:
        return resource('network_size')
    input_entries = 0
    for factor in network['factors']:
        scope, values = factor['scope'], factor['values']
        if not isinstance(scope, list) or not isinstance(values, list) or len(set(scope)) != len(scope):
            raise ValueError('factor scopes must be distinct explicit variable lists')
        if any(type(v) is not int or not 0 <= v < len(domains) for v in scope):
            raise ValueError('factor variable outside range')
        if len(values) != prod(domains[v] for v in scope):
            raise ValueError('factor table shape mismatch')
        input_entries += len(values)
        if input_entries > max_input_entries:
            return resource('input_entries')
    digits = network['metadata']['operand_digits'][0]
    block_bits = network['parameters']['block_bits']
    pin_entries = 0
    for operand, pin_map in enumerate((x_pins or {}, y_pins or {})):
        operand_digits = network['metadata']['operand_digits'][operand]
        for bit, value in pin_map.items():
            integer(bit, 'pin bit')
            if type(value) is not int or value not in (0, 1):
                raise ValueError('pin values must be bits')
            block = bit//block_bits
            pin_entries += 1 if block >= len(operand_digits) else domains[operand_digits[-1-block]]
    specifications = []
    for bit in range(width):
        block, shift = divmod(bit, block_bits)
        variable = None if block >= len(digits) else digits[-1-block]
        specifications.append((variable, shift))
    input_entries += pin_entries+sum(1 if v is None else domains[v] for v, _ in specifications)
    if input_entries > max_input_entries:
        return resource('input_entries')
    for factor in network['factors']:
        for value in factor['values']:
            if type(value) is not int or value not in (0, 1):
                raise ValueError('source constraints must be Boolean indicators')
            work['source_indicator_checks'] += 1
    order = network['elimination_order']
    if not isinstance(order, list) or sorted(order) != list(range(len(domains))):
        raise ValueError('order must list each variable once')
    live = input_entries
    work['retained_source_wire_entries'] = input_entries
    work['peak_live_wire_entries'] = live
    try:
        builder = CircuitBuilder(width, max_nodes=max_nodes, max_edges=max_edges,
                                 max_requests=max_arithmetic_requests, max_tape_bits=max_tape_bits,
                                 live_guard=guard_live)
        pins = shared.pin_factors(network, x_pins, y_pins)
        weights = []
        for bit, (variable, shift) in enumerate(specifications):
            if variable is None:
                scope, values = [], [1]
            else:
                weight = builder.add(1, builder.inputs[bit])
                scope = [variable]
                values = [weight if (label >> shift) & 1 else 1 for label in range(domains[variable])]
            weights.append(dict(scope=scope, values=values))
        supplied = network['factors']+pins+weights
        active, scalar = {}, 1
        for index, factor in enumerate(supplied):
            if factor['scope']:
                active[index] = (factor['scope'], factor['values'])
            else:
                scalar = builder.multiply(scalar, factor['values'][0])
        next_index = len(supplied)

        def complete(reason='all_variables_eliminated'):
            stamp()
            dag = builder.finish(scalar)
            return dict(common, status='complete', reason=reason, dag=dag,
                        dag_sha256=digest(dag), source_network_sha256=digest(network),
                        work=work, trace=trace, elapsed_seconds=perf_counter()-started,
                        timing_scope='acquisition including validation and construction; digest serialization included')

        if scalar == 0:
            return complete('structural_zero')
        for variable in order:
            if work['eliminated_variables'] >= max_steps:
                return resource('steps')
            work['incidence_factor_visits'] += len(active)
            work['incidence_scope_tests_upper_bound'] += sum(len(scope) for scope, _ in active.values())
            incident = [i for i, (scope, _) in active.items() if variable in scope]
            if not incident:
                scalar = builder.multiply(scalar, domains[variable] & 1)
                work['eliminated_variables'] += 1
                trace.append(dict(variable=variable, kind='unused_variable', domain=domains[variable], scalar_wire=scalar))
                if scalar == 0:
                    return complete('structural_zero')
                continue
            output_scope = sorted(set().union(*(set(active[i][0]) for i in incident))-{variable})
            union = output_scope+[variable]
            out_size = prod(domains[v] for v in output_scope)
            joins = out_size*domains[variable]
            pending = dict(variable=variable, incident_factors=incident, output_scope=output_scope,
                           output_entries=out_size, join_states=joins, live_wire_entries_before=live)
            if out_size > max_output_entries:
                return resource('output_entries')
            if joins > max_join_states:
                return resource('join_states')
            if work['join_states']+joins > max_total_join_states:
                return resource('total_join_states')
            pending_output = out_size
            guard_live(dag_encoding_bits(len(builder.nodes), width, id_bits))
            positions = {v: j for j, v in enumerate(union)}
            inputs = [(scope, values, [positions[v] for v in scope])
                      for i in incident for scope, values in [active[i]]]
            work['projection_entries'] += sum(len(scope) for scope, _, _ in inputs)
            work['largest_join_index_bits'] = max(work['largest_join_index_bits'], joins.bit_length())
            table = []
            before = (len(builder.nodes), builder.requests, work['index_updates'])
            work['peak_live_wire_entries'] = max(work['peak_live_wire_entries'], live+out_size)
            work['peak_output_entries'] = max(work['peak_output_entries'], out_size)
            work['peak_join_states'] = max(work['peak_join_states'], joins)
            for outside in product(*(range(domains[v]) for v in output_scope)):
                value = 0
                for label in range(domains[variable]):
                    assignment = outside+(label,)
                    term = 1
                    work['join_states'] += 1
                    for scope, values, projection in inputs:
                        at = 0
                        for v, offset in zip(scope, projection):
                            if work['index_updates'] >= max_index_updates:
                                raise LimitReached('index_updates')
                            at = at*domains[v]+assignment[offset]
                            work['index_updates'] += 1
                        term = builder.multiply(term, values[at])
                        if term == 0:  # Only the exact constant-zero wire.
                            break
                    value = builder.add(value, term)
                table.append(value)
            removed = sum(len(active[i][1]) for i in incident if i >= len(supplied))
            del inputs, values, scope, projection
            for index in incident:
                del active[index]
            live -= removed
            if output_scope:
                active[next_index] = (output_scope, table)
                next_index += 1
                live += len(table)
            else:
                scalar = builder.multiply(scalar, table[0])
            pending_output = 0
            work['eliminated_variables'] += 1
            work['hashed_output_wire_entries'] += len(table)
            trace.append(dict(pending, kind='elimination', output_nonconstant=sum(v > 1 for v in table),
                              output_nonzero_wires=sum(v != 0 for v in table), output_sha256=digest(table),
                              new_nodes=len(builder.nodes)-before[0], arithmetic_requests=builder.requests-before[1],
                              index_updates=work['index_updates']-before[2], scalar_wire=scalar))
            if scalar == 0 or not any(table):
                scalar = 0
                return complete('structural_zero')
            if not output_scope:
                del table
        assert not active
        return complete()
    except LimitReached as exc:
        return resource(exc.reason)


def dual_product(a, b):
    return ((a & 1) & (b & 1)) ^ (((((a >> 1) & (b & 1)) ^ ((b >> 1) & (a & 1))) & 1) << 1)


def reverse_evaluate(dag, *, anchor=None, max_nodes=200000, max_edges=400000,
                     max_tape_bits=20000000, max_coefficient_bit_work=10000000):
    """Forward values plus reverse adjoints, with one- or two-bit coefficients."""
    limits = dict(max_nodes=max_nodes, max_edges=max_edges, max_tape_bits=max_tape_bits,
                  max_coefficient_bit_work=max_coefficient_bit_work)
    for name, value in limits.items():
        integer(value, name)
    width = integer(dag['width'], 'width')
    if anchor is not None and (type(anchor) is not int or not 0 <= anchor < width):
        raise ValueError('anchor outside observed bits')
    nodes = dag['nodes']
    if not isinstance(nodes, list):
        raise ValueError('nodes must be an explicit list')
    bits = 1 if anchor is None else 2
    common = dict(anchor=anchor, coefficient_bits=bits, limits=limits)
    if len(nodes) > max_nodes:
        return dict(common, status='resource_limit', reason='nodes')
    if width+2 > len(nodes):
        raise ValueError('declared input width exceeds available node records')
    # Include graph metadata, both full tapes, returned vectors and temporaries.
    validation_map_bits = 2*width*max(1, len(nodes).bit_length(), width.bit_length())
    storage = dag_encoding_bits(len(nodes), width)+validation_map_bits+(2*len(nodes)+8*width+32)*bits
    if storage > max_tape_bits:
        return dict(common, status='resource_limit', reason='tape_bits', required_bits=storage)
    if len(nodes) < 2 or nodes[:2] != [['zero', 0, 0], ['one', 0, 0]]:
        raise ValueError('canonical constants missing')
    inputs, additions, multiplications = {}, 0, 0
    for index, node in enumerate(nodes):
        if not isinstance(node, list) or len(node) != 3:
            raise ValueError('malformed node')
        op, a, b = node
        if type(a) is not int or type(b) is not int:
            raise ValueError('node fields must be integers')
        if op in ('add', 'mul'):
            if not 0 <= a < index or not 0 <= b < index:
                raise ValueError('graph is not in acyclic topological order')
            additions += op == 'add'
            multiplications += op == 'mul'
        elif op == 'input':
            if not 0 <= a < width or b != 0 or a in inputs:
                raise ValueError('bad or repeated input node')
            inputs[a] = index
        elif index > 1 or op not in ('zero', 'one'):
            raise ValueError('unknown node opcode')
    if sorted(inputs) != list(range(width)) or dag['input_nodes'] != [inputs[i] for i in range(width)]:
        raise ValueError('input interface mismatch')
    output = dag['output']
    if type(output) is not int or not 0 <= output < len(nodes):
        raise ValueError('output wire outside graph')
    edge_count = 2*(additions+multiplications)
    if edge_count > max_edges:
        return dict(common, status='resource_limit', reason='edges')
    # Reverse adds both contributions even when the two child IDs coincide.
    arithmetic_adds = 3*additions+2*multiplications
    arithmetic_mults = 3*multiplications
    bit_work = arithmetic_adds*bits+arithmetic_mults*(1 if bits == 1 else 8)+(2*len(nodes)+8*width+32)*bits
    work = dict(node_count=len(nodes), edge_count=edge_count, addition_nodes=additions,
                multiplication_nodes=multiplications, coefficient_additions=arithmetic_adds,
                coefficient_multiplications=arithmetic_mults, coefficient_bit_work_bound=bit_work,
                live_tape_logical_bits=storage, validation_node_records=len(nodes),
                validation_map_bits=validation_map_bits,
                forward_node_visits=len(nodes), reverse_node_visits=len(nodes), coefficient_bits=bits)
    if bit_work > max_coefficient_bit_work:
        return dict(common, status='resource_limit', reason='coefficient_bit_work', work=work)
    started = perf_counter()
    values = [0]*len(nodes)
    multiply = (lambda a, b: a & b) if bits == 1 else dual_product
    for index, (op, a, b) in enumerate(nodes):
        if op == 'one':
            values[index] = 1
        elif op == 'input':
            values[index] = 2 if a == anchor else 0
        elif op == 'add':
            values[index] = values[a] ^ values[b]
        elif op == 'mul':
            values[index] = multiply(values[a], values[b])
    adjoints = [0]*len(nodes)
    adjoints[output] = 1
    for index in range(len(nodes)-1, -1, -1):
        op, a, b = nodes[index]
        if op == 'add':
            adjoints[a] ^= adjoints[index]
            adjoints[b] ^= adjoints[index]
        elif op == 'mul':
            adjoints[a] ^= multiply(adjoints[index], values[b])
            adjoints[b] ^= multiply(adjoints[index], values[a])
    gradient = [adjoints[i] for i in dag['input_nodes']]
    result = dict(common, status='complete', value=values[output], gradient=gradient,
                  work=work, elapsed_seconds=perf_counter()-started,
                  timing_scope='forward and reverse sweeps; excludes validation/preflight',
                  forward_values=values, reverse_adjoints=adjoints)
    if anchor is None:
        result['first_moments'] = gradient
    else:
        result['first_moments'] = [g & 1 for g in gradient]
        result['hessian_column'] = [(g >> 1) & 1 for g in gradient]
        result['second_moment_row'] = result['hessian_column'].copy()
        result['second_moment_row'][anchor] = result['first_moments'][anchor]
    return result


def recover_reverse(N, network, *, acquisition_limits=None, evaluation_limits=None):
    integer(N, 'N', 2)
    if (network.get('status') != 'complete' or network['parameters']['N'] != N or
        network['parameters']['x_interval'] != [2, N-1] or
        network['parameters']['y_interval'] != [2, N-1] or
        not network['metadata']['congruence_implies_equality']):
        return dict(status='unsupported', reason='full_proper_factor_network_required')
    acquisition = acquire_circuit(network, width=N.bit_length(), **(acquisition_limits or {}))
    if acquisition['status'] != 'complete':
        return dict(status='oracle_inconclusive', acquisition=acquisition, evaluations=[])
    first = reverse_evaluate(acquisition['dag'], **(evaluation_limits or {}))
    if first['status'] != 'complete':
        return dict(status='oracle_inconclusive', acquisition=acquisition, evaluations=[first])
    choices = [i for i, value in enumerate(first['first_moments']) if value]
    if not choices:
        return dict(status='no_isolating_moment', acquisition=acquisition, evaluations=[first])
    anchor = choices[0]
    second = reverse_evaluate(acquisition['dag'], anchor=anchor, **(evaluation_limits or {}))
    if second['status'] != 'complete':
        return dict(status='oracle_inconclusive', acquisition=acquisition, evaluations=[first, second], anchor=anchor)
    assert first['first_moments'] == second['first_moments']
    assert first['value'] == (second['value'] & 1)
    assert second['hessian_column'][anchor] == 0
    candidate = sum(bit << i for i, bit in enumerate(second['second_moment_row']))
    common = dict(acquisition=acquisition, evaluations=[first, second], anchor=anchor, candidate=candidate)
    if 1 < candidate < N and N % candidate == 0:
        return dict(common, status='factor', divisor=candidate, partner=N//candidate)
    return dict(common, status='no_checked_factor')


def explicit_polynomials(dag, max_monomials=65536):
    """Independent ordinary exponent-tuples, never Boolean idempotence."""
    n = dag['width']; one = (0,)*n
    values = []
    for op, a, b in dag['nodes']:
        if op == 'zero':
            result = set()
        elif op == 'one':
            result = {one}
        elif op == 'input':
            powers = [0]*n; powers[a] = 1; result = {tuple(powers)}
        elif op == 'add':
            result = values[a] ^ values[b]
        else:
            result = set()
            for x in values[a]:
                for y in values[b]:
                    powers = tuple(i+j for i, j in zip(x, y))
                    if powers in result:
                        result.remove(powers)
                    else:
                        result.add(powers)
                    if len(result) > max_monomials:
                        raise ValueError('literal polynomial cap')
        if len(result) > max_monomials:
            raise ValueError('literal polynomial cap')
        values.append(result)
    return values


def literal_assignment_polynomial(witnesses, width):
    result = set()
    for x, _ in witnesses:
        bits = [i for i in range(width) if (x >> i) & 1]
        for choices in product((0, 1), repeat=len(bits)):
            exponent = [0]*width
            for bit, value in zip(bits, choices):
                exponent[bit] = value
            monomial = tuple(exponent)
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return result


def check_formal_gradient(dag, first, second):
    polynomial = explicit_polynomials(dag)[dag['output']]
    width, anchor = dag['width'], second['anchor']
    constant = (0,)*width
    expected_first, expected_column = [], []
    for j in range(width):
        exponent = [0]*width; exponent[j] = 1
        expected_first.append(int(tuple(exponent) in polynomial))
        if j == anchor:
            expected_column.append(0)
        else:
            exponent[anchor] += 1
            expected_column.append(int(tuple(exponent) in polynomial))
    assert first['value'] == int(constant in polynomial)
    assert first['first_moments'] == expected_first
    assert second['first_moments'] == expected_first
    assert second['hessian_column'] == expected_column
    assert second['value'] == first['value'] ^ (expected_first[anchor] << 1)
    return sorted(map(list, polynomial))


def run_checks():
    source = Path(__file__)
    dependencies = {name: sha256((source.parent/name).read_bytes()).hexdigest()
                    for name in ('shared_residue_network.py', 'residue_moment_contraction.py',
                                 'parity_factor_recovery.py')}
    net15 = shared.build_shared_residue_network(15, [2, 14], [2, 14], [13, 17])
    recovery = recover_reverse(15, net15)
    assert recovery['status'] == 'factor' and recovery['divisor'] == 3
    models = []
    declarations = [
        ('symmetric15', 15, [2, 14], [2, 14], [13, 17], 1, {}),
        ('base_four35', 35, [2, 8], [2, 8], [2, 3, 13], 2, {}),
        ('symmetric77', 77, [2, 15], [2, 15], [2, 3, 5, 13], 1, {}),
        ('congruence_only77', 77, [2, 15], [2, 15], [2, 3], 1, {}),
        ('oriented_unsat15', 15, [2, 2], [4, 14], [13, 17], 1, {}),
        ('oriented15', 15, [2, 3], [4, 14], [13, 17], 1, {}),
        ('two_pins35', 35, [2, 8], [2, 8], [2, 3, 13], 2, {0: 1, 1: 0}),
        ('high_pin15', 15, [2, 14], [2, 14], [13, 17], 1, {9: 1})]
    for name, N, xi, yi, moduli, block, pins in declarations:
        network = net15 if name == 'symmetric15' else shared.build_shared_residue_network(N, xi, yi, moduli, block_bits=block)
        acquisition = recovery['acquisition'] if name == 'symmetric15' else acquire_circuit(network, x_pins=pins)
        assert acquisition['status'] == 'complete'
        dag = acquisition['dag']
        first = recovery['evaluations'][0] if name == 'symmetric15' else reverse_evaluate(dag)
        assert first['status'] == 'complete'
        anchor = next((i for i, x in enumerate(first['first_moments']) if x), 0)
        second = recovery['evaluations'][1] if name == 'symmetric15' else reverse_evaluate(dag, anchor=anchor)
        assert second['status'] == 'complete'
        literal = shared.literal_count(N, xi, yi, moduli, pins)
        polynomial = check_formal_gradient(dag, first, second)
        assert set(map(tuple, polynomial)) == literal_assignment_polynomial(literal['shared_witnesses'], N.bit_length())
        literal_values = packed.literal_moments(literal['shared_witnesses'], N.bit_length())
        assert first['value'] == literal_values['count_mod2']
        assert first['first_moments'] == literal_values['first_moments']
        assert second['second_moment_row'] == literal_values['second_moments'][anchor]
        packed_first = packed.contract_moments(network, x_pins=pins)
        packed_second = packed.contract_moments(network, anchor=anchor, x_pins=pins)
        assert packed_first['status'] == packed_second['status'] == 'complete'
        assert first['first_moments'] == packed_first['moments']['first_moments']
        assert second['second_moment_row'] == packed_second['moments']['second_moment_row']
        models.append(dict(name=name, parameters=network['parameters'], pins=pins, acquisition=acquisition,
                           first=first, second=second, literal=literal, polynomial_exponents=polynomial,
                           packed_comparison=dict(first_value=packed_first['packed_value'], second_value=packed_second['packed_value'],
                                                  first_work=packed_first['work'], second_work=packed_second['work'])))
    # Explicit ordinary polynomial tests distinguish t^2 from t as polynomials.
    formal_controls = []
    for case in ('square', 'mixed', 'cancel', 'constant_plus_mixed', 'shared_child', 'disconnected_zero'):
        b = CircuitBuilder(2, max_nodes=128, max_edges=256, max_requests=1000, max_tape_bits=100000)
        x, y = b.inputs
        if case == 'square':
            out = b.multiply(x, x)
        elif case == 'mixed':
            out = b.multiply(x, y)
        elif case == 'cancel':
            out = b.add(x, x)
        elif case == 'constant_plus_mixed':
            out = b.multiply(b.add(1, x), b.add(1, y))
        elif case == 'shared_child':
            z = b.add(x, y); out = b.multiply(z, z)
        else:
            out = b.multiply(b.multiply(x, y), 0)
        dag = b.finish(out)
        first = reverse_evaluate(dag)
        second = reverse_evaluate(dag, anchor=0)
        polynomial = check_formal_gradient(dag, first, second)
        if case == 'square':
            assert polynomial == [[2, 0]] and first['gradient'] == [0, 0]
        formal_controls.append(dict(case=case, dag=dag, first=first, second=second, polynomial_exponents=polynomial))
    # Compare coefficient arithmetic directly with the frozen packed E algebra.
    dual_checks = []
    ring = packed.MomentAlgebra(1, 0)
    for a, b in product(range(4), repeat=2):
        assert dual_product(a, b) == ring.multiply(a, b)
        dual_checks.append([a, b, dual_product(a, b)])
    acquisition_caps = []
    for kwargs, reason in [({'max_width': 3}, 'width'), ({'max_nodes': 0}, 'nodes'),
                           ({'max_edges': 0}, 'edges'), ({'max_tape_bits': 0}, 'tape_bits'),
                           ({'max_live_bits': 0}, 'live_bits'), ({'max_arithmetic_requests': 0}, 'arithmetic_requests'),
                           ({'max_input_entries': 0}, 'input_entries'), ({'max_join_states': 0}, 'join_states'),
                           ({'max_output_entries': 0}, 'output_entries'), ({'max_total_join_states': 0}, 'total_join_states'),
                           ({'max_index_updates': 0}, 'index_updates'), ({'max_steps': 0}, 'steps')]:
        result = acquire_circuit(net15, **kwargs)
        assert result['status'] == 'resource_limit' and result['reason'] == reason and 'dag' not in result
        acquisition_caps.append(dict(overrides=kwargs, result=result))
    evaluation_caps = []
    for kwargs, reason in [({'max_nodes': 0}, 'nodes'), ({'max_edges': 0}, 'edges'),
                           ({'max_tape_bits': 0}, 'tape_bits'), ({'max_coefficient_bit_work': 0}, 'coefficient_bit_work')]:
        result = reverse_evaluate(recovery['acquisition']['dag'], **kwargs)
        assert result['status'] == 'resource_limit' and result['reason'] == reason and 'gradient' not in result
        evaluation_caps.append(dict(overrides=kwargs, result=result))
    recovery_caps = [recover_reverse(15, net15, acquisition_limits={'max_nodes': 0}),
                     recover_reverse(15, net15, evaluation_limits={'max_nodes': 0}),
                     recover_reverse(15, net15, evaluation_limits={'max_coefficient_bit_work':
                         recovery['evaluations'][0]['work']['coefficient_bit_work_bound']})]
    assert all(r['status'] == 'oracle_inconclusive' for r in recovery_caps)
    assert [r['status'] for r in recovery_caps[-1]['evaluations']] == ['complete', 'resource_limit']
    comparison = dict(acquisitions=1, forward_reverse_evaluations=2,
                      dag_nodes=recovery['acquisition']['work']['node_count'],
                      dag_edges=recovery['acquisition']['work']['edge_count'],
                      acquisition_join_states=recovery['acquisition']['work']['join_states'],
                      acquisition_index_updates=recovery['acquisition']['work']['index_updates'],
                      acquisition_arithmetic_requests=recovery['acquisition']['work']['arithmetic_requests'],
                      acquisition_peak_logical_bits=recovery['acquisition']['work']['peak_live_logical_bits'],
                      post_acquisition_coefficient_bit_work_bound=sum(r['work']['coefficient_bit_work_bound'] for r in recovery['evaluations']),
                      post_acquisition_peak_tape_logical_bits=max(r['work']['live_tape_logical_bits'] for r in recovery['evaluations']),
                      packed_two_pass_join_states=sum(models[0]['packed_comparison'][key]['join_states'] for key in ('first_work', 'second_work')),
                      same_fixed_order=True, no_polynomial_circuit_acquisition_claim=True)
    return dict(schema='reverse-moment-v1', source_sha256=sha256(source.read_bytes()).hexdigest(), dependencies=dependencies,
                models=models, formal_controls=formal_controls, dual_product_checks=dual_checks,
                actual_recovery=recovery, acquisition_caps=acquisition_caps, evaluation_caps=evaluation_caps,
                recovery_caps=recovery_caps, comparison=comparison,
                summary=dict(network_models=len(models), literal_pairs=sum(r['literal']['candidate_pairs'] for r in models),
                             formal_polynomial_controls=len(formal_controls), dual_products=len(dual_checks),
                             acquisition_caps=len(acquisition_caps), evaluation_caps=len(evaluation_caps),
                             recovery_caps=len(recovery_caps), largest_input_N=77, divisor=3, partner=5))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['checks'])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run_checks()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(summary=result['summary'], comparison=result['comparison']), indent=2))


if __name__ == '__main__':
    main()
