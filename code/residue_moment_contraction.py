#!/usr/bin/env python3
"""Exact capped residue-network contraction with packed first/mixed moments.

This reference backend shares elimination loops, not a polynomial width bound.
Every zero test inspects the entire coefficient in a finite F2 algebra.  The
published scalar backend is used only for independent comparison controls.
"""

import argparse
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path
from time import perf_counter

import shared_residue_network as shared
from parity_factor_recovery import recover_with_parity


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class MomentAlgebra:
    """D, or D_i[u]/(u^2), with coefficients packed little-endian into an int."""

    def __init__(self, width, anchor=None, *, max_width=128):
        integer(width, 'width'); integer(max_width, 'max_width')
        if width > max_width:
            raise ValueError('width exceeds the algebra constructor cap')
        if anchor is not None and (type(anchor) is not int or not 0 <= anchor < width):
            raise ValueError('anchor must be an observed bit index')
        self.width, self.anchor = width, anchor
        self.other_bits = [j for j in range(width) if j != anchor]
        self.block_bits = width+1 if anchor is None else width
        self.dimension = width+1 if anchor is None else 2*width
        self.mask = (1 << self.block_bits)-1

    @staticmethod
    def square_zero_product(a, b):
        return ((a & 1) & (b & 1)) ^ ((a ^ (a & 1)) if b & 1 else 0) ^ ((b ^ (b & 1)) if a & 1 else 0)

    def multiply(self, a, b):
        if self.anchor is None:
            return self.square_zero_product(a, b)
        lo_a, hi_a = a & self.mask, a >> self.block_bits
        lo_b, hi_b = b & self.mask, b >> self.block_bits
        low = self.square_zero_product(lo_a, lo_b)
        high = self.square_zero_product(lo_a, hi_b) ^ self.square_zero_product(hi_a, lo_b)
        return low ^ (high << self.block_bits)

    def generator(self, bit):
        if self.anchor is None:
            return 1 << (bit+1)
        if bit == self.anchor:
            return 1 << self.block_bits
        return 1 << (self.other_bits.index(bit)+1)

    def decode(self, packed):
        first = [0]*self.width
        if self.anchor is None:
            for j in range(self.width):
                first[j] = (packed >> (j+1)) & 1
            return dict(count_mod2=packed & 1, first_moments=first)
        low, high = packed & self.mask, packed >> self.block_bits
        row = [0]*self.width
        first[self.anchor] = row[self.anchor] = high & 1
        for at, j in enumerate(self.other_bits, 1):
            first[j] = (low >> at) & 1
            row[j] = (high >> at) & 1
        return dict(count_mod2=low & 1, first_moments=first,
                    anchor=self.anchor, second_moment_row=row)

    def description(self):
        return dict(kind='first' if self.anchor is None else 'selected_second',
                    width=self.width, anchor=self.anchor, coefficient_dimension=self.dimension,
                    block_bits=self.block_bits, other_bits=self.other_bits)


class BudgetExceeded(Exception):
    def __init__(self, reason):
        self.reason = reason


def contract_packed(network, algebra, *, extra_factors=None, order=None,
                    max_variables=512, max_factors=2048, max_domain=64,
                    max_input_entries=200000, max_join_states=100000,
                    max_output_entries=65536, max_live_coefficient_bits=5000000,
                    max_total_join_states=2000000, max_coefficient_products=10000000,
                    max_coefficient_bit_work=1000000000,
                    max_index_updates=50000000, max_steps=1024):
    """Stream variable elimination; source arrays and 32 temporary slots count.

    Bit work is a conservative coefficient-operation bound, not CPU timing:
    multiplication is charged 8D (first) or 24D (second), and XOR, validation
    and full-coefficient zero testing each D, for coefficient dimension D.
    Mixed-radix index operations are counted separately as integer operations.
    """
    limits = dict(max_variables=max_variables, max_factors=max_factors, max_domain=max_domain,
                  max_input_entries=max_input_entries, max_join_states=max_join_states,
                  max_output_entries=max_output_entries, max_live_coefficient_bits=max_live_coefficient_bits,
                  max_total_join_states=max_total_join_states,
                  max_coefficient_products=max_coefficient_products,
                  max_coefficient_bit_work=max_coefficient_bit_work,
                  max_index_updates=max_index_updates, max_steps=max_steps)
    for name, value in limits.items():
        integer(value, name)
    common = dict(algebra=algebra.description(), limits=limits)
    work = dict(eliminated_variables=0, join_states=0, coefficient_products=0,
                coefficient_additions=0, coefficient_zero_tests=0,
                input_coefficient_validations=0, coefficient_bit_work_bound=0,
                index_updates=0, scalar_products=0, peak_live_entries=0,
                peak_live_coefficient_bits=0, peak_output_entries=0, peak_join_states=0,
                scalar_zero_nonzero_outputs=0, temporary_coefficient_slots=32)
    trace, pending = [], None
    dimension = algebra.dimension

    def resource(reason):
        return dict(common, status='resource_limit', reason=reason, work=work, trace=trace, pending=pending)

    def charge(amount):
        if work['coefficient_bit_work_bound']+amount > max_coefficient_bit_work:
            raise BudgetExceeded('coefficient_bit_work')
        work['coefficient_bit_work_bound'] += amount

    def multiply(a, b, scalar=False):
        if work['coefficient_products'] >= max_coefficient_products:
            raise BudgetExceeded('coefficient_products')
        charge(dimension*(8 if algebra.anchor is None else 24))
        work['coefficient_products'] += 1
        work['scalar_products'] += int(scalar)
        return algebra.multiply(a, b)

    def add(a, b):
        charge(dimension)
        work['coefficient_additions'] += 1
        return a ^ b

    def zero(a):
        charge(dimension)
        work['coefficient_zero_tests'] += 1
        return a == 0

    def complete(reason='all_variables_eliminated'):
        return dict(common, status='complete', reason=reason, packed_value=scalar,
                    moments=algebra.decode(scalar), work=work, trace=trace)

    domains = network['domains']
    if not isinstance(domains, list):
        raise ValueError('domains must be an explicit list')
    supplied = network['factors']+(extra_factors or [])
    if len(domains) > max_variables or len(supplied) > max_factors:
        return resource('network_size')
    for domain in domains:
        integer(domain, 'domain', 1)
        if domain > max_domain:
            return resource('domain')
    selected_order = network.get('elimination_order', list(range(len(domains)))) if order is None else order
    if not isinstance(selected_order, list) or sorted(selected_order) != list(range(len(domains))):
        raise ValueError('elimination order must list each variable once')
    # Validate all shapes and preflight source storage before arithmetic.
    input_entries = 0
    for f in supplied:
        scope, values = f['scope'], f['values']
        if not isinstance(scope, list) or not isinstance(values, list) or len(set(scope)) != len(scope):
            raise ValueError('explicit scopes must have distinct variables')
        if any(type(v) is not int or not 0 <= v < len(domains) for v in scope):
            raise ValueError('factor variable outside range')
        if len(values) != prod(domains[v] for v in scope):
            raise ValueError('factor table shape mismatch')
        input_entries += len(values)
        if input_entries > max_input_entries:
            return resource('input_entries')
    live = input_entries
    work['retained_source_entries'] = live
    work['peak_live_entries'] = live
    work['peak_live_coefficient_bits'] = (live+32)*dimension
    if work['peak_live_coefficient_bits'] > max_live_coefficient_bits:
        return resource('live_coefficient_bits')
    active, scalar = {}, 1
    try:
        for index, f in enumerate(supplied):
            for value in f['values']:
                if type(value) is not int or value < 0 or value.bit_length() > dimension:
                    raise ValueError('coefficient outside packed algebra')
                charge(dimension)
                work['input_coefficient_validations'] += 1
            if f['scope']:
                active[index] = (f['scope'], f['values'])
            else:
                scalar = multiply(scalar, f['values'][0], True)
        next_index = len(supplied)
        if zero(scalar):
            return complete('zero_algebra_scalar')
        for variable in selected_order:
            if work['eliminated_variables'] >= max_steps:
                return resource('steps')
            incident = [i for i, (scope, _) in active.items() if variable in scope]
            if not incident:
                scalar = multiply(scalar, domains[variable] & 1, True)
                work['eliminated_variables'] += 1
                trace.append(dict(variable=variable, kind='unused_variable', domain=domains[variable],
                                  live_entries=live, scalar_after=scalar))
                if zero(scalar):
                    return complete('zero_algebra_scalar')
                continue
            output_scope = sorted(set().union(*(set(active[i][0]) for i in incident))-{variable})
            union = output_scope+[variable]
            out_size = prod(domains[v] for v in output_scope)
            joins = out_size*domains[variable]
            pending = dict(variable=variable, incident_factors=incident, output_scope=output_scope,
                           output_entries=out_size, join_states=joins,
                           live_entries_before=live, live_entries_with_output=live+out_size,
                           live_coefficient_bits_with_output=(live+out_size+32)*dimension)
            if joins > max_join_states:
                return resource('join_states')
            if out_size > max_output_entries:
                return resource('output_entries')
            if pending['live_coefficient_bits_with_output'] > max_live_coefficient_bits:
                return resource('live_coefficient_bits')
            if work['join_states']+joins > max_total_join_states:
                return resource('total_join_states')
            positions = {v: j for j, v in enumerate(union)}
            inputs = [(scope, values, [positions[v] for v in scope])
                      for i in incident for scope, values in [active[i]]]
            table = []
            before = {key: work[key] for key in ('coefficient_products', 'coefficient_additions',
                                                'coefficient_bit_work_bound', 'index_updates')}
            work['peak_live_entries'] = max(work['peak_live_entries'], live+out_size)
            work['peak_live_coefficient_bits'] = max(work['peak_live_coefficient_bits'], pending['live_coefficient_bits_with_output'])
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
                                raise BudgetExceeded('index_updates')
                            index = index*domains[v]+assignment[at]
                            work['index_updates'] += 1
                        term = multiply(term, values[index])
                        if zero(term):
                            break
                    value = add(value, term)
                table.append(value)
            removed = sum(len(active[i][1]) for i in incident if i >= len(supplied))
            del inputs, values, scope, projection
            for i in incident:
                del active[i]
            live -= removed
            if output_scope:
                active[next_index] = (output_scope, table)
                next_index += 1
                live += len(table)
            else:
                scalar = multiply(scalar, table[0], True)
            nonzero = sum(not zero(v) for v in table)
            hidden = sum(v != 0 and v & 1 == 0 for v in table)
            # The metadata pass also scans the complete coefficient; charge it.
            charge(dimension*len(table))
            work['scalar_zero_nonzero_outputs'] += hidden
            work['eliminated_variables'] += 1
            trace.append(dict(pending, kind='elimination', output_nonzero=nonzero,
                              output_scalar_zero_nonzero=hidden, output_sha256=digest(table),
                              live_entries_after=live, scalar_after=scalar,
                              **{key: work[key]-before[key] for key in before}))
            if zero(scalar) or nonzero == 0:
                scalar = 0
                return complete('zero_algebra_factor')
            if not output_scope:
                del table
        assert not active
        return complete()
    except BudgetExceeded as exc:
        return resource(exc.reason)


def moment_weights(network, algebra):
    """Unary weights refer to original shared digits; no duplicated assignments."""
    digits = network['metadata']['operand_digits'][0]
    block_bits = network['parameters']['block_bits']
    result = []
    for bit in range(algebra.width):
        block, shift = divmod(bit, block_bits)
        if block >= len(digits):
            scope, values = [], [1]
        else:
            variable = digits[-1-block]
            generator = algebra.generator(bit)
            scope = [variable]
            values = [1 ^ (generator if (value >> shift) & 1 else 0)
                      for value in range(network['domains'][variable])]
        result.append(dict(scope=scope, values=values, name=f'moment_weight_{bit}'))
    return result


def contract_moments(network, *, width=None, anchor=None, x_pins=None, y_pins=None,
                     max_width=128, **limits):
    if network.get('status') != 'complete':
        return dict(status='resource_limit', reason='network_unavailable')
    width = network['parameters']['N'].bit_length() if width is None else width
    integer(width, 'width'); integer(max_width, 'max_width')
    if width > max_width:
        return dict(status='resource_limit', reason='moment_width', width=width, max_width=max_width)
    for pins in (x_pins, y_pins):
        if pins is not None and not isinstance(pins, dict):
            raise ValueError('bit pins must be dictionaries')
    source_entries = sum(len(f['values']) for f in network['factors'])
    input_cap = integer(limits.get('max_input_entries', 200000), 'max_input_entries')
    factor_cap = integer(limits.get('max_factors', 2048), 'max_factors')
    if source_entries > input_cap:
        return dict(status='resource_limit', reason='input_entries', wrapper_indicator_checks=0)
    if len(network['factors'])+width+len(x_pins or {})+len(y_pins or {}) > factor_cap:
        return dict(status='resource_limit', reason='network_size', wrapper_indicator_checks=0)
    if any(type(value) is not int or value not in (0, 1)
           for factor in network['factors'] for value in factor['values']):
        raise ValueError('moment constraint tensors must be Boolean indicators')
    algebra = MomentAlgebra(width, anchor, max_width=max_width)
    extra = shared.pin_factors(network, x_pins, y_pins)+moment_weights(network, algebra)
    started = perf_counter()
    answer = contract_packed(network, algebra, extra_factors=extra, **limits)
    answer['elapsed_seconds'] = perf_counter()-started
    answer['timing_scope'] = 'packed_contraction_only; excludes wrapper checks, weights, and source hashing'
    answer['source_network_sha256'] = digest(network)
    answer['weight_entries'] = sum(len(f['values']) for f in extra)
    answer['wrapper_indicator_checks'] = source_entries
    return answer


def recover_moments(N, network, **limits):
    """Two actual contractions; correct factor is always checked on return.

    The recovery theorem assumes two ordered factors of a distinct semiprime.
    This procedure does not certify that promise or infer it from a cap exit.
    """
    integer(N, 'N', 2)
    if (network.get('status') != 'complete' or network['parameters']['N'] != N or
        network['parameters']['x_interval'] != [2, N-1] or
        network['parameters']['y_interval'] != [2, N-1] or
        not network['metadata']['congruence_implies_equality']):
        return dict(status='unsupported', reason='full_proper_factor_network_required')
    first = contract_moments(network, width=N.bit_length(), **limits)
    if first['status'] != 'complete':
        return dict(status='oracle_inconclusive', passes=[first])
    choices = [i for i, value in enumerate(first['moments']['first_moments']) if value]
    if not choices:
        return dict(status='no_isolating_moment', passes=[first])
    anchor = choices[0]
    second = contract_moments(network, width=N.bit_length(), anchor=anchor, **limits)
    if second['status'] != 'complete':
        return dict(status='oracle_inconclusive', anchor=anchor, passes=[first, second])
    assert first['moments']['count_mod2'] == second['moments']['count_mod2']
    assert first['moments']['first_moments'] == second['moments']['first_moments']
    candidate = sum(value << bit for bit, value in enumerate(second['moments']['second_moment_row']))
    common = dict(anchor=anchor, candidate=candidate, passes=[first, second])
    if 1 < candidate < N and N % candidate == 0:
        return dict(common, status='factor', divisor=candidate, partner=N//candidate)
    return dict(common, status='no_checked_factor')


def literal_moments(witnesses, width):
    first = [sum((x >> j) & 1 for x, _ in witnesses) & 1 for j in range(width)]
    second = [[sum(((x >> i) & 1)*((x >> j) & 1) for x, _ in witnesses) & 1
               for j in range(width)] for i in range(width)]
    return dict(count_mod2=len(witnesses) & 1, first_moments=first, second_moments=second)


def reference_product(a, b, algebra):
    """Independent explicit basis-monomial convolution, used only in checks."""
    if algebra.anchor is None:
        basis = [(0, ())]+[(0, (j,)) for j in range(algebra.width)]
    else:
        base = [(0, ())]+[(0, (j,)) for j in algebra.other_bits]
        basis = base+[(1, epsilon) for _, epsilon in base]
    lookup = {monomial: i for i, monomial in enumerate(basis)}
    out = 0
    for i, (u1, e1) in enumerate(basis):
        if not ((a >> i) & 1):
            continue
        for j, (u2, e2) in enumerate(basis):
            if (b >> j) & 1 and u1+u2 <= 1 and len(e1)+len(e2) <= 1:
                out ^= 1 << lookup[(u1+u2, e1+e2)]
    return out


def algebra_checks():
    records = []
    for width, anchor in [(0, None), (1, None), (2, None), (4, None), (1, 0), (2, 0), (3, 1)]:
        algebra = MomentAlgebra(width, anchor)
        count = 1 << algebra.dimension
        for a, b in product(range(count), repeat=2):
            assert algebra.multiply(a, b) == reference_product(a, b, algebra)
        records.append(dict(algebra=algebra.description(), ordered_product_checks=count*count))
    algebra = MomentAlgebra(2, 0)
    for a, b, c in product(range(16), repeat=3):
        assert algebra.multiply(algebra.multiply(a, b), c) == algebra.multiply(a, algebra.multiply(b, c))
        assert algebra.multiply(a, b ^ c) == algebra.multiply(a, b) ^ algebra.multiply(a, c)
    return dict(models=records, associativity_checks=4096, distributivity_checks=4096)


def run_checks():
    source = Path(__file__)
    dependencies = {name: sha256((source.parent/name).read_bytes()).hexdigest()
                    for name in ('shared_residue_network.py', 'parity_factor_recovery.py')}
    algebra = algebra_checks()
    network15 = shared.build_shared_residue_network(15, [2, 14], [2, 14], [13, 17])
    recovery = recover_moments(15, network15)
    assert recovery['status'] == 'factor' and recovery['divisor'] == 3 and recovery['anchor'] == 1
    assert [record['packed_value'] for record in recovery['passes']] == [12, 52]
    assert recovery['passes'][0]['moments']['count_mod2'] == 0
    models = []
    declarations = [
        ('symmetric15', 15, [2, 14], [2, 14], [13, 17], 1, {}, {}),
        ('base_four35', 35, [2, 8], [2, 8], [2, 3, 13], 2, {}, {}),
        ('symmetric77', 77, [2, 15], [2, 15], [2, 3, 5, 13], 1, {}, {}),
        ('congruence_only77', 77, [2, 15], [2, 15], [2, 3], 1, {}, {}),
        ('oriented_unsat15', 15, [2, 2], [4, 14], [13, 17], 1, {}, {}),
        ('oriented15', 15, [2, 3], [4, 14], [13, 17], 1, {}, {}),
        ('two_pins35', 35, [2, 8], [2, 8], [2, 3, 13], 2, {0: 1, 1: 0}, {}),
        ('high_pin15', 15, [2, 14], [2, 14], [13, 17], 1, {9: 1}, {})]
    for name, N, xi, yi, moduli, block, xp, yp in declarations:
        network = network15 if name == 'symmetric15' else shared.build_shared_residue_network(N, xi, yi, moduli, block_bits=block)
        assert network['status'] == 'complete'
        literal = shared.literal_count(N, xi, yi, moduli, xp, yp)
        expected = literal_moments(literal['shared_witnesses'], N.bit_length())
        first = recovery['passes'][0] if name == 'symmetric15' else contract_moments(network, x_pins=xp, y_pins=yp)
        assert first['status'] == 'complete'
        assert first['moments'] == {key: expected[key] for key in ('count_mod2', 'first_moments')}
        anchor = next((i for i, value in enumerate(expected['first_moments']) if value), 0)
        second = recovery['passes'][1] if name == 'symmetric15' else contract_moments(network, anchor=anchor, x_pins=xp, y_pins=yp)
        assert second['status'] == 'complete'
        assert second['moments'] == dict(count_mod2=expected['count_mod2'], first_moments=expected['first_moments'],
                                         anchor=anchor, second_moment_row=expected['second_moments'][anchor])
        models.append(dict(name=name, parameters=network['parameters'], x_pins=xp, y_pins=yp,
                           network_sha256=digest(network), source_plan=network['plan'], literal=literal,
                           expected_moments=expected, first=first, second=second))
    # Decode all four possible anchor positions on an actual network, not just algebra products.
    other_rows = []
    expected15 = models[0]['expected_moments']
    for anchor in (0, 2, 3):
        result = contract_moments(network15, anchor=anchor)
        assert result['status'] == 'complete'
        assert result['moments']['second_moment_row'] == expected15['second_moments'][anchor]
        other_rows.append(result)
    scalar_runs = []

    def query(pins):
        result = shared.count_with_pins(network15, x_pins=pins, count_modulus=2)
        scalar_runs.append(dict(pins=dict(pins), result=result))
        return dict(status=result['status'], value_mod2=result.get('value_mod2'), work=result['work'])

    scalar_recovery = recover_with_parity(15, query)
    assert scalar_recovery['status'] == 'factor' and scalar_recovery['divisor'] == recovery['divisor']
    assert len(scalar_runs) == 5 and all(len(record['pins']) <= 2 for record in scalar_runs)
    # Full-coefficient zero, disconnected scalar, and unused-variable controls.
    tiny_records = []
    cases = [(MomentAlgebra(2), [], [([], [2])], 2),
             (MomentAlgebra(2), [2], [([0], [1, 3])], 2),
             (MomentAlgebra(2), [3], [([], [2])], 2),
             (MomentAlgebra(2), [2], [([], [2])], 0),
             (MomentAlgebra(2), [], [([], [2]), ([], [4])], 0),
             (MomentAlgebra(2, 0), [], [([], [4]), ([], [2])], 8),
             (MomentAlgebra(0), [], [], 1)]
    for ring, domains, factors, expected in cases:
        net = dict(domains=domains, factors=[dict(scope=s, values=v) for s, v in factors],
                   elimination_order=list(range(len(domains))))
        result = contract_packed(net, ring)
        assert result['status'] == 'complete' and result['packed_value'] == expected
        tiny_records.append(dict(network=net, result=result, expected=expected))
    caps = []
    for kwargs, reason in [({'max_width': 3}, 'moment_width'), ({'max_live_coefficient_bits': 0}, 'live_coefficient_bits'),
                           ({'max_input_entries': 0}, 'input_entries'), ({'max_join_states': 0}, 'join_states'),
                           ({'max_output_entries': 0}, 'output_entries'), ({'max_total_join_states': 0}, 'total_join_states'),
                           ({'max_coefficient_products': 0}, 'coefficient_products'), ({'max_coefficient_bit_work': 0}, 'coefficient_bit_work'),
                           ({'max_index_updates': 0}, 'index_updates'), ({'max_steps': 0}, 'steps')]:
        result = contract_moments(network15, **kwargs)
        assert result['status'] == 'resource_limit' and result['reason'] == reason and 'packed_value' not in result
        caps.append(dict(overrides=kwargs, result=result))
    capped_recovery = recover_moments(15, network15, max_steps=0)
    assert capped_recovery['status'] == 'oracle_inconclusive'
    second_capped_recovery = recover_moments(15, network15,
        max_coefficient_bit_work=recovery['passes'][0]['work']['coefficient_bit_work_bound'])
    assert second_capped_recovery['status'] == 'oracle_inconclusive'
    assert [p['status'] for p in second_capped_recovery['passes']] == ['complete', 'resource_limit']
    malformed = []
    for net in [dict(domains=[2], factors=[dict(scope=[0, 0], values=[1]*4)]),
                dict(domains=[2], factors=[dict(scope=[0], values=[1])]),
                dict(domains=[], factors=[dict(scope=[], values=[1 << 9])])]:
        try:
            contract_packed(net, MomentAlgebra(2))
        except ValueError as exc:
            malformed.append(str(exc))
        else:
            raise AssertionError('malformed tensor admitted')
    comparison = dict(moment_passes=2, scalar_queries=len(scalar_runs),
                      moment_join_states=sum(r['work']['join_states'] for r in recovery['passes']),
                      scalar_join_states=sum(r['result']['work']['join_states'] for r in scalar_runs),
                      moment_coefficient_products=sum(r['work']['coefficient_products'] for r in recovery['passes']),
                      scalar_coefficient_products=sum(r['result']['work']['coefficient_products'] for r in scalar_runs),
                      moment_coefficient_bit_work_bound=sum(r['work']['coefficient_bit_work_bound'] for r in recovery['passes']),
                      moment_peak_live_coefficient_bits=max(r['work']['peak_live_coefficient_bits'] for r in recovery['passes']),
                      same_fixed_variable_order=True, no_speedup_or_polynomial_width_claim=True)
    return dict(schema='residue-moment-v1', source_sha256=sha256(source.read_bytes()).hexdigest(),
                dependencies=dependencies, algebra_checks=algebra, network_models=models,
                additional_anchor_rows=other_rows, tiny_controls=tiny_records,
                actual_recovery=recovery, scalar_recovery=scalar_recovery, scalar_queries=scalar_runs,
                comparison=comparison, resource_records=caps, capped_recovery=capped_recovery,
                second_capped_recovery=second_capped_recovery,
                malformed_controls=malformed,
                summary=dict(algebra_product_checks=sum(r['ordered_product_checks'] for r in algebra['models']),
                             network_models=len(models), literal_candidate_pairs=sum(r['literal']['candidate_pairs'] for r in models),
                             literal_moment_coefficients_generated=sum(1+len(r['expected_moments']['first_moments'])+
                                                             len(r['expected_moments']['first_moments'])**2 for r in models),
                             contracted_coefficient_checks=sum(r['first']['algebra']['coefficient_dimension']+
                                                               r['second']['algebra']['coefficient_dimension'] for r in models)+
                                                               sum(r['algebra']['coefficient_dimension'] for r in other_rows),
                             completed_network_moment_controls=2*len(models)+len(other_rows),
                             resource_caps=len(caps), tiny_controls=len(tiny_records), malformed_controls=len(malformed),
                             factor=3, partner=5, largest_input_N=77, no_large_contractions=True))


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
