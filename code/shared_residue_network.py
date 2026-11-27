#!/usr/bin/env python3
"""Shared-digit modular multiplication constraints and capped exact elimination.

All arithmetic predicates see the same factor digits.  The builder has
polynomial size when its explicit alphabets are polynomially bounded; no
polynomial bound on contraction intermediates is asserted.  Counts are in
Z/2 or Z/4.  Scalar components and unused declared variables are retained.
"""

import argparse
from hashlib import sha256
import importlib.util
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def operand_shape(interval, block_bits):
    lo, hi = interval
    bits = max(1, hi.bit_length())
    h = (bits+block_bits-1)//block_bits
    top_bits = bits-block_bits*(h-1)
    domains = [1 << top_bits]+[1 << block_bits]*(h-1)
    mask = (1 << block_bits)-1
    digits = lambda value: [(value >> (block_bits*(h-1-t))) & mask for t in range(h)]
    return dict(blocks=h, bits=bits, digit_domains=domains,
                lower_digits=digits(lo), upper_digits=digits(hi))


def construction_plan(x_shape, y_shape, moduli):
    h = x_shape['blocks']+y_shape['blocks']
    digit_sum = sum(x_shape['digit_domains'])+sum(y_shape['digit_domains'])
    s, sm, sm2 = len(moduli), sum(moduli), sum(m*m for m in moduli)
    # Initial states, deterministic transitions and final multiplication gates.
    cells = (digit_sum+1)*sm2+2*sm+16*digit_sum+8
    return dict(variables=(s+2)*h+2*s+2,
                factors=(s+1)*h+3*s+2, maximum_arity=3,
                local_table_entries=cells, digit_blocks=h,
                accumulator_transitions=s*h, interval_transitions=h,
                initial_state_factors=2*s+2, final_product_factors=s,
                transition_nonzero_upper_bound=digit_sum*(sm+4),
                product_predicate_entries=sm2,
                split_copy_nodes=h*max(0, s-1),
                split_copy_internal_edges=h*max(0, s-2))


def build_shared_residue_network(N, x_interval, y_interval, moduli,
                                 *, block_bits=1, max_input_bits=8192,
                                 max_blocks_per_operand=32, max_moduli=16,
                                 max_domain=64, max_variables=512,
                                 max_factors=1024, max_table_entries=200000):
    integer(N, 'N', 1); integer(block_bits, 'block_bits', 1)
    limits = dict(max_input_bits=max_input_bits, max_blocks_per_operand=max_blocks_per_operand,
                  max_moduli=max_moduli, max_domain=max_domain,
                  max_variables=max_variables, max_factors=max_factors,
                  max_table_entries=max_table_entries)
    for name, value in limits.items():
        integer(value, name)
    for interval in (x_interval, y_interval):
        if not isinstance(interval, (list, tuple)) or len(interval) != 2:
            raise ValueError('each interval must be a pair of inclusive endpoints')
        lo, hi = interval
        integer(lo, 'lower endpoint'); integer(hi, 'upper endpoint')
        if lo > hi:
            raise ValueError('empty intervals are not represented by this builder')
    if not isinstance(moduli, (list, tuple)) or not moduli:
        raise ValueError('a nonempty explicit arithmetic-modulus list is required')
    parameters = dict(N=N, x_interval=list(x_interval), y_interval=list(y_interval),
                      moduli=list(moduli), block_bits=block_bits)
    common = dict(parameters=parameters, limits=limits)
    if len(moduli) > max_moduli:
        return dict(common, status='resource_limit', reason='moduli')
    for m in moduli:
        integer(m, 'arithmetic modulus', 2)
    if any(gcd(a, b) != 1 for i, a in enumerate(moduli) for b in moduli[:i]):
        raise ValueError('arithmetic moduli must be pairwise coprime')
    if max(N.bit_length(), x_interval[1].bit_length(), y_interval[1].bit_length(),
           *(m.bit_length() for m in moduli)) > max_input_bits:
        return dict(common, status='resource_limit', reason='input_bits')
    # Avoid creating an encoded digit alphabet before checking its size.
    if block_bits >= max(1, max_domain.bit_length()) or max(moduli) > max_domain or max_domain < 4:
        return dict(common, status='resource_limit', reason='domain')
    shapes = [operand_shape(interval, block_bits) for interval in (x_interval, y_interval)]
    if max(shape['blocks'] for shape in shapes) > max_blocks_per_operand:
        return dict(common, status='resource_limit', reason='blocks')
    plan = construction_plan(*shapes, moduli)
    for actual, cap, reason in ((plan['variables'], max_variables, 'variables'),
                                (plan['factors'], max_factors, 'factors'),
                                (plan['local_table_entries'], max_table_entries, 'table_entries')):
        if actual > cap:
            return dict(common, plan=plan, status='resource_limit', reason=reason)
    variables, factors, digits, residues, range_order = [], [], [], [], []

    def variable(name, domain, role):
        index = len(variables)
        variables.append(dict(name=name, domain=domain, role=role))
        return index

    def add(name, scope, values, kind):
        assert len(values) == prod(variables[v]['domain'] for v in scope)
        factors.append(dict(name=name, scope=list(scope), values=values, kind=kind))

    for operand, shape in enumerate(shapes):
        label = 'x' if operand == 0 else 'y'
        h = shape['blocks']
        dvars = [variable(f'{label}_digit_{t}', d, 'digit')
                 for t, d in enumerate(shape['digit_domains'])]
        digits.append(dvars)
        tight = [variable(f'{label}_range_{t}', 4, 'interval_state') for t in range(h+1)]
        range_order.extend(tight)
        add(label+'_range_initial', [tight[0]], [0, 0, 0, 1], 'initial')
        for t, digit in enumerate(dvars):
            size = variables[digit]['domain']
            table = [0]*(16*size)
            low, high = shape['lower_digits'][t], shape['upper_digits'][t]
            for state in range(4):
                lower_tight, upper_tight = state & 1, state >> 1
                for d in range(size):
                    if (lower_tight and d < low) or (upper_tight and d > high):
                        continue
                    nxt = int(bool(lower_tight and d == low))+2*int(bool(upper_tight and d == high))
                    table[(state*size+d)*4+nxt] = 1
            add(f'{label}_range_step_{t}', [tight[t], digit, tight[t+1]], table, 'interval')
        chains = []
        for j, modulus in enumerate(moduli):
            chain = [variable(f'{label}_residue_{j}_{t}', modulus, 'residue_state')
                     for t in range(h+1)]
            chains.append(chain)
            add(f'{label}_residue_{j}_initial', [chain[0]], [1]+[0]*(modulus-1), 'initial')
            for t, digit in enumerate(dvars):
                size = variables[digit]['domain']
                table = [0]*(modulus*size*modulus)
                for old in range(modulus):
                    for d in range(size):
                        nxt = ((1 << block_bits)*old+d) % modulus
                        table[(old*size+d)*modulus+nxt] = 1
                add(f'{label}_residue_{j}_step_{t}', [chain[t], digit, chain[t+1]], table, 'residue')
        residues.append(chains)
    target_residues = []
    for j, modulus in enumerate(moduli):
        target = N % modulus
        target_residues.append(target)
        table = [int(a*b % modulus == target) for a in range(modulus) for b in range(modulus)]
        add(f'product_{j}', [residues[0][j][-1], residues[1][j][-1]], table, 'product')
    order = range_order.copy()
    for j in range(len(moduli)):
        order.extend(residues[0][j][:-1])
        order.extend(residues[1][j][:-1])
        order.extend([residues[0][j][-1], residues[1][j][-1]])
    order.extend(digits[0]+digits[1])
    assert sorted(order) == list(range(len(variables)))
    assert len(variables) == plan['variables'] and len(factors) == plan['factors']
    assert sum(len(f['values']) for f in factors) == plan['local_table_entries']
    M = prod(moduli)
    xmin, xmax = x_interval; ymin, ymax = y_interval
    error_bound = max(abs(xmin*ymin-N), abs(xmax*ymax-N))
    return dict(common, status='complete', plan=plan,
                domains=[v['domain'] for v in variables], variables=variables,
                factors=factors, elimination_order=order,
                metadata=dict(operand_shapes=shapes, operand_digits=digits,
                              target_residues=target_residues, arithmetic_modulus=M,
                              maximum_product_error=error_bound,
                              congruence_implies_equality=M > error_bound,
                              assignment_multiplicity=1,
                              copies_are_shared_variable_ids=True),
                build_work=dict(dense_table_entries=plan['local_table_entries'],
                                nonzero_entries=sum(sum(f['values']) for f in factors),
                                target_modulus_reductions=len(moduli),
                                product_predicate_multiplications=sum(m*m for m in moduli)))


def pin_factors(network, x_pins=None, y_pins=None):
    """Restrict arbitrary integer bit positions without duplicating digits."""
    factors = []
    b = network['parameters']['block_bits']
    for operand, supplied_pins in enumerate((x_pins, y_pins)):
        pins = {} if supplied_pins is None else supplied_pins
        if not isinstance(pins, dict):
            raise ValueError('bit pins must be dictionaries')
        digits = network['metadata']['operand_digits'][operand]
        for bit, value in sorted(pins.items()):
            integer(bit, 'bit index')
            if type(value) is not int or value not in (0, 1):
                raise ValueError('bit values must be zero or one')
            block, shift = divmod(bit, b)
            if block >= len(digits):
                scope, table = [], [int(value == 0)]
            else:
                digit = digits[-1-block]
                scope = [digit]
                table = [int(((d >> shift) & 1) == value) for d in range(network['domains'][digit])]
            factors.append(dict(name=f'pin_{operand}_{bit}', scope=scope, values=table, kind='bit_pin'))
    return factors


def contract_network(network, *, count_modulus=2, extra_factors=None, order=None,
                     max_variables=512, max_factors=2048, max_input_entries=200000,
                     max_join_states=100000, max_output_entries=65536,
                     max_live_entries=300000, max_total_join_states=2000000,
                     max_coefficient_products=10000000, max_index_updates=50000000,
                     max_steps=1024):
    """Stream exact joins, sum one variable, and retain every scalar factor.

    max_join_states bounds computation, not an allocated join tensor.
    max_live_entries includes all retained immutable source tables, live
    intermediate tables, and the new output before old intermediates are
    released. It counts coefficient slots, not Python overhead or process RSS.
    All unfinished capped runs are inconclusive.
    """
    if count_modulus not in (2, 4) or type(count_modulus) is not int:
        raise ValueError('count_modulus must be 2 or 4')
    limits = dict(max_variables=max_variables, max_factors=max_factors,
                  max_input_entries=max_input_entries, max_join_states=max_join_states,
                  max_output_entries=max_output_entries, max_live_entries=max_live_entries,
                  max_total_join_states=max_total_join_states,
                  max_coefficient_products=max_coefficient_products,
                  max_index_updates=max_index_updates, max_steps=max_steps)
    for name, value in limits.items():
        integer(value, name)
    domains = network['domains']
    if not isinstance(domains, list):
        raise ValueError('domains must be an explicit list')
    for domain in domains:
        integer(domain, 'domain', 1)
    supplied = network['factors']+(extra_factors or [])
    common = dict(count_modulus=count_modulus, limits=limits)
    work = dict(eliminated_variables=0, join_states=0, coefficient_products=0,
                coefficient_additions=0, index_updates=0, scalar_products=0,
                peak_live_entries=0, peak_output_entries=0, peak_join_states=0)
    trace = []

    def resource(reason, pending=None):
        return dict(common, status='resource_limit', reason=reason, work=work,
                    trace=trace, pending=pending)

    if len(domains) > max_variables or len(supplied) > max_factors:
        return resource('network_size')
    active, scalar, live = {}, 1, 0
    input_entries = 0
    for index, f in enumerate(supplied):
        scope, values = f['scope'], f['values']
        if not isinstance(scope, list) or not isinstance(values, list) or len(set(scope)) != len(scope):
            raise ValueError('factor scopes must be explicit lists with distinct variables')
        if any(type(v) is not int or not 0 <= v < len(domains) for v in scope):
            raise ValueError('factor variable outside range')
        if len(values) != prod(domains[v] for v in scope):
            raise ValueError('factor table shape mismatch')
        if any(type(v) is not int or not 0 <= v <= 3 for v in values):
            raise ValueError('factor coefficients must be canonical modulo four')
        input_entries += len(values)
        if input_entries > max_input_entries:
            return resource('input_entries')
        # Source tables remain owned by the caller throughout contraction.
        # Read their canonical Z/4 entries directly; every multiplication is
        # reduced in the requested ring, so no normalized copy is necessary.
        table = values
        if not scope:
            scalar = scalar*table[0] % count_modulus
            work['scalar_products'] += 1
        else:
            active[index] = (scope, table)
    live = input_entries
    work['retained_source_entries'] = input_entries
    work['peak_live_entries'] = live
    if live > max_live_entries:
        return resource('live_entries')
    selected_order = network.get('elimination_order', list(range(len(domains)))) if order is None else order
    if not isinstance(selected_order, list) or sorted(selected_order) != list(range(len(domains))):
        raise ValueError('elimination order must list every variable exactly once')
    next_index = len(supplied)

    def complete(reason='all_variables_eliminated'):
        out = dict(common, status='complete', reason=reason, value=scalar,
                   work=work, trace=trace)
        out['value_mod2' if count_modulus == 2 else 'value_mod4'] = scalar
        return out

    if scalar == 0:
        return complete('zero_modular_scalar')
    for variable in selected_order:
        if work['eliminated_variables'] >= max_steps:
            return resource('steps')
        incident = [i for i, (scope, _) in active.items() if variable in scope]
        if not incident:
            scalar = scalar*(domains[variable] % count_modulus) % count_modulus
            work['scalar_products'] += 1
            work['eliminated_variables'] += 1
            trace.append(dict(variable=variable, kind='unused_variable', domain=domains[variable],
                              live_entries=live, scalar_after=scalar))
            if scalar == 0:
                return complete('zero_modular_scalar')
            continue
        output_scope = sorted(set().union(*(set(active[i][0]) for i in incident))-{variable})
        union = output_scope+[variable]
        out_size = prod(domains[v] for v in output_scope)
        joins = out_size*domains[variable]
        pending = dict(variable=variable, incident_factors=incident, output_scope=output_scope,
                       output_entries=out_size, join_states=joins,
                       live_entries_before=live, live_entries_with_output=live+out_size)
        if joins > max_join_states:
            return resource('join_states', pending)
        if out_size > max_output_entries:
            return resource('output_entries', pending)
        if live+out_size > max_live_entries:
            return resource('live_entries', pending)
        if work['join_states']+joins > max_total_join_states:
            return resource('total_join_states', pending)
        positions = {v: j for j, v in enumerate(union)}
        inputs = [(scope, values, [positions[v] for v in scope])
                  for i in incident for scope, values in [active[i]]]
        table = []
        before_products, before_adds = work['coefficient_products'], work['coefficient_additions']
        work['peak_live_entries'] = max(work['peak_live_entries'], live+out_size)
        work['peak_join_states'] = max(work['peak_join_states'], joins)
        work['peak_output_entries'] = max(work['peak_output_entries'], out_size)
        for outside in product(*(range(domains[v]) for v in output_scope)):
            value = 0
            for label in range(domains[variable]):
                assignment = outside+(label,)
                term = 1
                work['join_states'] += 1
                for scope, values, projection in inputs:
                    index = 0
                    for v, at in zip(scope, projection):
                        if work['index_updates'] >= max_index_updates:
                            return resource('index_updates', pending)
                        index = index*domains[v]+assignment[at]
                        work['index_updates'] += 1
                    if work['coefficient_products'] >= max_coefficient_products:
                        return resource('coefficient_products', pending)
                    term = term*values[index] % count_modulus
                    work['coefficient_products'] += 1
                    if term == 0:
                        break
                value = (value+term) % count_modulus
                work['coefficient_additions'] += 1
            table.append(value)
        removed = sum(len(active[i][1]) for i in incident if i >= len(supplied))
        # Drop temporary references before treating consumed intermediate
        # arrays as released. Immutable source arrays remain counted in live.
        del inputs, values, scope, projection
        for i in incident:
            del active[i]
        live -= removed
        if output_scope:
            active[next_index] = (output_scope, table)
            next_index += 1
            live += len(table)
        else:
            scalar = scalar*table[0] % count_modulus
            work['scalar_products'] += 1
        work['eliminated_variables'] += 1
        trace.append(dict(pending, kind='elimination', output_nonzero=sum(bool(v) for v in table),
                          output_sha256=digest(table), live_entries_after=live,
                          coefficient_products=work['coefficient_products']-before_products,
                          coefficient_additions=work['coefficient_additions']-before_adds,
                          scalar_after=scalar))
        if scalar == 0 or not any(table):
            scalar = 0
            return complete('zero_modular_factor')
        if not output_scope:
            del table
    assert not active
    return complete()


def count_with_pins(network, x_pins=None, y_pins=None, *, count_modulus=2, **limits):
    extra = pin_factors(network, x_pins, y_pins)
    return contract_network(network, count_modulus=count_modulus, extra_factors=extra, **limits)


def literal_count(N, x_interval, y_interval, moduli, x_pins=None, y_pins=None, max_pairs=10000):
    size = (x_interval[1]-x_interval[0]+1)*(y_interval[1]-y_interval[0]+1)
    if size > max_pairs:
        raise ValueError('literal candidate cap')
    good, exact = [], []
    for x in range(x_interval[0], x_interval[1]+1):
        for y in range(y_interval[0], y_interval[1]+1):
            if any((x >> bit) & 1 != value for bit, value in (x_pins or {}).items()):
                continue
            if any((y >> bit) & 1 != value for bit, value in (y_pins or {}).items()):
                continue
            if all((x*y-N) % modulus == 0 for modulus in moduli):
                good.append([x, y])
            if x*y == N:
                exact.append([x, y])
    return dict(candidate_pairs=size, shared_congruence_count=len(good),
                integer_product_count=len(exact), shared_witnesses=good, exact_witnesses=exact)


def verify_unique_paths(network):
    """Enumerate only factor digits, deriving every deterministic state path."""
    count = 0
    N = network['parameters']['N']; b = network['parameters']['block_bits']
    by_name = {f['name']: f for f in network['factors']}
    for operand, shape in enumerate(network['metadata']['operand_shapes']):
        name = 'x' if operand == 0 else 'y'
        interval = network['parameters'][name+'_interval']
        for digits in product(*(range(d) for d in shape['digit_domains'])):
            value = 0
            state = 3
            admitted = True
            for t, d in enumerate(digits):
                value = (1 << b)*value+d
                size = shape['digit_domains'][t]
                table = by_name[f'{name}_range_step_{t}']['values']
                choices = [nxt for nxt in range(4) if table[(state*size+d)*4+nxt]] if admitted else []
                assert len(choices) <= 1
                if choices:
                    state = choices[0]
                else:
                    admitted = False
            assert admitted == (interval[0] <= value <= interval[1])
            for j, modulus in enumerate(network['parameters']['moduli']):
                state = 0
                for t, d in enumerate(digits):
                    size = shape['digit_domains'][t]
                    table = by_name[f'{name}_residue_{j}_step_{t}']['values']
                    choices = [nxt for nxt in range(modulus) if table[(state*size+d)*modulus+nxt]]
                    assert choices == [((1 << b)*state+d) % modulus]
                    state = choices[0]
                assert state == value % modulus
            count += 1
    return count


def architecture_descriptor(n_bits, block_bits=2, max_prime=20000):
    """Polynomial-size construction descriptors; no tensor tables allocated."""
    integer(n_bits, 'n_bits', 1)
    integer(block_bits, 'block_bits', 1)
    integer(max_prime, 'max_prime', 2)
    if n_bits > 8192:
        return dict(status='resource_limit', reason='input_bits')
    if block_bits > 16:
        return dict(status='resource_limit', reason='block_bits')
    moduli, M = [], 1
    target = 1 << (2*n_bits)
    for candidate in range(2, max_prime+1):
        if all(candidate % d for d in range(2, isqrt(candidate)+1)):
            moduli.append(candidate)
            M *= candidate
            if M >= target:
                break
    else:
        return dict(status='resource_limit', reason='prime_cutoff')
    shape = operand_shape([0, (1 << n_bits)-1], block_bits)
    plan = construction_plan(shape, shape, moduli)
    D = 1 << n_bits
    max_m = max(moduli)
    trackwise_bound = max(16*D, max_m*max_m*D, max_m*D*D)
    return dict(status='complete', factor_bit_bound=n_bits, block_bits=block_bits,
                moduli=moduli, modulus_bits=M.bit_length(), arithmetic_modulus=str(M),
                required_product_error_power=2*n_bits, product_exceeds_all_candidate_errors=True,
                plan=plan, largest_arithmetic_modulus=max_m,
                naive_two_operand_residue_state_bits=(M*M).bit_length(),
                trackwise_join_state_bound_bits=trackwise_bound.bit_length(),
                tensor_tables_allocated=0, scope='Construction and cost descriptors only; no contraction.')


def checks():
    specifications = [
        dict(name='symmetric_15', N=15, x=[2, 14], y=[2, 14], moduli=[13, 17], b=1),
        dict(name='symmetric_35', N=35, x=[2, 8], y=[2, 8], moduli=[2, 3, 13], b=1),
        dict(name='symmetric_77', N=77, x=[2, 15], y=[2, 15], moduli=[2, 3, 5, 13], b=1),
        dict(name='base_four_35', N=35, x=[2, 8], y=[2, 8], moduli=[2, 3, 13], b=2),
        dict(name='congruence_only', N=77, x=[2, 15], y=[2, 15], moduli=[2, 3], b=1)]
    for N, prefixes, moduli in [(15, [2, 3], [13, 17]),
                                (35, [4, 5], [13, 17]),
                                (77, [6, 7, 8], [13, 17, 19])]:
        for upper in prefixes:
            specifications.append(dict(name=f'oriented_{N}_{upper}', N=N,
                                       x=[2, upper], y=[isqrt(N)+1, N-1], moduli=moduli, b=1))
    records, networks, path_checks = [], {}, 0
    for specification in specifications:
        p = specification
        net = build_shared_residue_network(p['N'], p['x'], p['y'], p['moduli'], block_bits=p['b'])
        assert net['status'] == 'complete'
        networks[p['name']] = net
        path_count = verify_unique_paths(net)
        path_checks += path_count
        literal = literal_count(p['N'], p['x'], p['y'], p['moduli'])
        if net['metadata']['congruence_implies_equality']:
            assert literal['shared_witnesses'] == literal['exact_witnesses']
        runs = []
        for modulus in (2, 4):
            start = perf_counter()
            run = contract_network(net, count_modulus=modulus)
            elapsed = perf_counter()-start
            assert run['status'] == 'complete', (p['name'], run.get('reason'))
            assert run['value'] == literal['shared_congruence_count'] % modulus
            runs.append(dict(seconds=elapsed, result=run))
        records.append(dict(specification=p, network_sha256=digest(net),
                            construction_plan=net['plan'], metadata=net['metadata'],
                            build_work=net['build_work'], digit_paths_checked=path_count,
                            literal=literal, contractions=runs))

    # Pin checks include bit positions inside a base-four digit and a leading
    # zero outside the represented digits.
    pin_controls = []
    net = networks['base_four_35']
    for xp, yp in [({0: 1}, {}), ({1: 1}, {}), ({2: 0}, {}), ({9: 1}, {}),
                   ({9: 0}, {1: 1}), ({0: 1, 1: 0}, {2: 1})]:
        literal = literal_count(35, [2, 8], [2, 8], [2, 3, 13], xp, yp)
        run = count_with_pins(net, xp, yp)
        assert run['status'] == 'complete' and run['value_mod2'] == literal['shared_congruence_count'] % 2
        pin_controls.append(dict(x_pins=xp, y_pins=yp, literal=literal, result=run))

    # No disconnected scalar is discarded, and an absent variable contributes
    # its entire domain cardinality.
    disconnected = dict(domains=[2, 2, 2, 2, 3], factors=[
        dict(scope=[0, 1], values=[0, 1, 1, 1]),
        dict(scope=[2, 3], values=[0, 1, 1, 1]),
        dict(scope=[], values=[3])], elimination_order=[0, 1, 2, 3, 4])
    disconnected_runs = [contract_network(disconnected, count_modulus=m) for m in (2, 4)]
    assert all(r['status'] == 'complete' and r['value'] == 81 % r['count_modulus']
               for r in disconnected_runs)

    # Reuse the reviewed generic parity protocol, whose callback sees only N
    # and a dictionary of first-factor bit pins.
    recovery_path = Path(__file__).with_name('parity_factor_recovery.py')
    spec = importlib.util.spec_from_file_location('_shared_network_recovery', recovery_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    queries = []
    net = networks['symmetric_15']

    def query(pins):
        run = count_with_pins(net, pins)
        queries.append(dict(pins=dict(pins), result=run))
        return run

    recovery = module.recover_with_parity(15, query)
    assert recovery['status'] == 'factor'
    assert len(queries) <= 2*(15).bit_length()-1
    assert all(len(q['pins']) <= 2 for q in queries)
    cap_queries = []

    def capped_query(pins):
        run = count_with_pins(net, pins, max_join_states=0)
        cap_queries.append(dict(pins=dict(pins), result=run))
        return run

    capped_recovery = module.recover_with_parity(15, capped_query)
    assert capped_recovery['status'] == 'oracle_inconclusive'

    caps = []
    for limits in (dict(max_join_states=0), dict(max_output_entries=0),
                   dict(max_live_entries=0), dict(max_total_join_states=0),
                   dict(max_coefficient_products=0), dict(max_index_updates=0), dict(max_steps=0)):
        run = contract_network(net, **limits)
        assert run['status'] == 'resource_limit' and 'value' not in run
        caps.append(dict(limits=limits, result=run))
    build_caps = [build_shared_residue_network(15, [2, 14], [2, 14], [13, 17], **kw)
                  for kw in (dict(max_table_entries=0), dict(max_domain=12),
                             dict(max_blocks_per_operand=0), dict(max_variables=0), dict(max_moduli=0))]
    assert all(r['status'] == 'resource_limit' for r in build_caps)
    descriptors = [architecture_descriptor(n) for n in (2048, 4096)]
    assert all(r['status'] == 'complete' and r['tensor_tables_allocated'] == 0 for r in descriptors)
    return dict(schema='shared-residue-network-v1', all_passed=True,
                records=records, pin_controls=pin_controls,
                disconnected_control=dict(network=disconnected, literal_count=81, runs=disconnected_runs),
                parity_recovery=dict(N=15, network_sha256=digest(net), result=recovery, queries=queries,
                                     recovery_source_sha256=sha256(recovery_path.read_bytes()).hexdigest(),
                                     capped_result=capped_recovery, capped_queries=cap_queries),
                contraction_resource_records=caps, construction_resource_records=build_caps,
                architecture_only=descriptors,
                summary=dict(networks=len(records), completed_counts=2*len(records),
                             deterministic_digit_paths=path_checks, bit_pin_controls=len(pin_controls),
                             recovery_queries=len(queries), factor_recovered=recovery['divisor'],
                             construction_caps=len(build_caps), contraction_caps=len(caps),
                             architecture_descriptors=len(descriptors)))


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
