#!/usr/bin/env python3
"""Exact modulo-four contraction with an affine Boolean parity skeleton.

The evaluator uses rollback Gaussian elimination shared across all single
insertions.  Its input is explicit bounded-arity local tables, not an oracle
for a multiplication circuit.  The large controls are connected tensor-count
examples with independently known values; they are not factoring runs.
"""

import argparse
from hashlib import sha256
import importlib.util
from itertools import product
import json
from pathlib import Path
import random
from time import perf_counter


def integer(x, name, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return x


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def factor(variables, values):
    return dict(variables=list(variables), values=list(values))


def prepare_factor(n, f):
    """Derive exact affine equations; variables within one factor are distinct.

    An augmented row uses bit j for variable j and bit n for its right side.
    Table indices place variables[0] in the most significant local bit.
    """
    variables = f['variables']
    h = len(variables)
    values = [v % 4 for v in f['values']]
    support = [i for i, value in enumerate(values) if value & 1]
    correction = [i for i, value in enumerate(values) if value >= 2]
    if not support:
        return dict(rows=[1 << n], correction=correction, values=values,
                    variables=variables, arity=h, affine_dimension=None,
                    empty_support=True)
    origin = support[0]
    basis = {}
    for index in support:
        row = index ^ origin
        while row:
            pivot = (row & -row).bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    if len(support) != 1 << len(basis):
        return None
    equations = []
    for free in range(h):
        if free in basis:
            continue
        normal = 1 << free
        for pivot in sorted(basis, reverse=True):
            if (basis[pivot] & normal).bit_count() & 1:
                normal ^= 1 << pivot
        row = ((normal & origin).bit_count() & 1) << n
        for bit in range(h):
            if (normal >> bit) & 1:
                row ^= 1 << variables[h-1-bit]
        equations.append(row)
    return dict(rows=equations, correction=correction, values=values,
                variables=variables, arity=h, affine_dimension=len(basis),
                empty_support=False)


class BudgetExceeded(Exception):
    def __init__(self, reason):
        self.reason = reason


class RollbackBasis:
    """Triangular F2 row basis; rollback never changes a retained pivot row."""

    def __init__(self, n, limits):
        self.n = n
        self.rows = {}
        self.trail = []
        self.inconsistent = 0
        self.limits = limits
        self.work = dict(base_row_insertions=0, outside_row_insertions=0,
                         pin_row_insertions=0, total_row_insertions=0,
                         pivot_tests=0, bitset_xors=0, xor_bit_work=0,
                         rollback_changes=0, max_basis_rows=0,
                         max_rollback_entries=0)

    def mark(self):
        return len(self.trail)

    def rollback(self, mark):
        while len(self.trail) > mark:
            change = self.trail.pop()
            if change is None:
                self.inconsistent -= 1
            else:
                del self.rows[change]
            self.work['rollback_changes'] += 1

    def add(self, row, phase):
        if self.work['total_row_insertions'] >= self.limits['max_row_insertions']:
            raise BudgetExceeded('row_insertions')
        self.work['total_row_insertions'] += 1
        self.work[phase+'_row_insertions'] += 1
        while row:
            self.work['pivot_tests'] += 1
            pivot = (row & -row).bit_length()-1
            if pivot == self.n:
                self.inconsistent += 1
                self.trail.append(None)
                break
            if pivot not in self.rows:
                self.rows[pivot] = row
                self.trail.append(pivot)
                break
            old = self.rows[pivot]
            bits = max(row.bit_length(), old.bit_length())
            if self.work['bitset_xors'] >= self.limits['max_bitset_xors']:
                raise BudgetExceeded('bitset_xors')
            if self.work['xor_bit_work']+bits > self.limits['max_xor_bit_work']:
                raise BudgetExceeded('xor_bit_work')
            self.work['bitset_xors'] += 1
            self.work['xor_bit_work'] += bits
            row ^= old
        self.work['max_basis_rows'] = max(self.work['max_basis_rows'], len(self.rows))
        self.work['max_rollback_entries'] = max(self.work['max_rollback_entries'], len(self.trail))


def contract_mod4(n_variables, factors, *, max_variables=8192,
                  max_factors=16384, max_arity=8, max_table_entries=1048576,
                  max_input_coefficient_bits=16777216,
                  max_row_insertions=2000000, max_bitset_xors=16777216,
                  max_xor_bit_work=137438953472,
                  max_logical_state_bits=2147483648,
                  save_insertions=True):
    """Return the exact contraction, unsupported_parity, or resource_limit.

    All declared variables are counted, including variables absent from every
    factor.  Duplicate variable indices in a factor are rejected explicitly.
    Logical state bounds exclude Python object overhead; actual XOR counts
    and the lengths of their bitsets are charged separately.
    """
    integer(n_variables, 'n_variables')
    limits = dict(max_variables=max_variables, max_factors=max_factors,
                  max_arity=max_arity, max_table_entries=max_table_entries,
                  max_input_coefficient_bits=max_input_coefficient_bits,
                  max_row_insertions=max_row_insertions, max_bitset_xors=max_bitset_xors,
                  max_xor_bit_work=max_xor_bit_work, max_logical_state_bits=max_logical_state_bits)
    for name, value in limits.items():
        integer(value, name)
    if type(save_insertions) is not bool:
        raise ValueError('save_insertions must be Boolean')
    if not isinstance(factors, list):
        raise ValueError('factors must be a list')
    early = dict(n_variables=n_variables, factor_count=len(factors), limits=limits)
    if n_variables > max_variables:
        return dict(early, status='resource_limit', reason='variables')
    if len(factors) > max_factors:
        return dict(early, status='resource_limit', reason='factors')
    arities, entries, coefficient_bits = [], 0, 0
    for i, f in enumerate(factors):
        if not isinstance(f, dict) or not isinstance(f.get('variables'), list) or not isinstance(f.get('values'), list):
            raise ValueError('each factor needs variables and values lists')
        variables = f['variables']
        h = len(variables)
        if h > max_arity:
            return dict(early, status='resource_limit', reason='arity', factor=i)
        if len(f['values']) != 1 << h:
            raise ValueError('local table length must equal 2^arity')
        for variable in variables:
            integer(variable, 'variable')
            if variable >= n_variables:
                raise ValueError('local variable outside declared range')
        if len(set(variables)) != h:
            raise ValueError('duplicate local variables: canonicalize the table first')
        if any(type(value) is not int for value in f['values']):
            raise ValueError('local coefficients must be integers')
        coefficient_bits += sum(max(1, value.bit_length()) for value in f['values'])
        if coefficient_bits > max_input_coefficient_bits:
            return dict(early, status='resource_limit', reason='input_coefficient_bits')
        entries += len(f['values'])
        if entries > max_table_entries:
            return dict(early, status='resource_limit', reason='table_entries')
        arities.append(h)
    V, n = len(factors), n_variables
    depth = (max(1, V)-1).bit_length()
    row_bound = sum(max(1, h) for h in arities)
    pin_bound = sum((1 << h)*h for h in arities)
    insertion_bound = row_bound*(1+depth)+pin_bound
    # Sparse local descriptors, all cached augmented rows, basis/trail,
    # recursion descriptors, and optional per-insertion scalar records.
    # This is a conservative bit count of mathematical state, not RSS.
    index_bits = (n+V+entries+2).bit_length()
    state_bound = (8*(row_bound+n+1)*(n+1)
                   +64*(V+sum(arities)+n+1)*index_bits
                   +8*entries+coefficient_bits)
    plan = dict(table_entries=entries, maximum_arity=max(arities, default=0),
                input_coefficient_bits=coefficient_bits,
                recursion_depth=depth, equation_upper_bound=row_bound,
                outside_row_upper_bound=row_bound*depth,
                pin_row_upper_bound=pin_bound,
                total_row_upper_bound=insertion_bound,
                logical_state_bit_upper_bound=state_bound,
                descriptor_index_bits=index_bits,
                bitset_width=n+1)
    if state_bound > max_logical_state_bits:
        return dict(early, plan=plan, status='resource_limit', reason='logical_state_bits')
    if insertion_bound > max_row_insertions:
        return dict(early, plan=plan, status='resource_limit', reason='row_insertion_preflight')
    prepared = []
    for i, f in enumerate(factors):
        p = prepare_factor(n, f)
        if p is None:
            return dict(early, plan=plan, status='unsupported_parity', factor=i)
        prepared.append(p)
    rows, offsets = [], [0]
    for p in prepared:
        rows.extend(p['rows'])
        offsets.append(len(rows))
    exact_pin_bound = sum(p['arity']*len(p['correction']) for p in prepared)
    plan.update(equations=len(rows), outside_row_bound=len(rows)*depth,
                pin_row_bound=exact_pin_bound,
                total_row_bound=len(rows)*(1+depth)+exact_pin_bound,
                preparation_local_bit_operation_bound=16*sum((1 << h)*(h+1)**2+(h+1)**4
                                                            for h in arities),
                preparation_row_encoding_bit_bound=4*sum((h+1)**2 for h in arities)*(n+1))
    basis = RollbackBasis(n, limits)
    insertion_records = [None]*V if save_insertions else None
    insertion_summary = dict(nonzero_corrections=0, inconsistent_outside=0,
                             excessive_nullity=0, zero_correction=0,
                             local_assignments_tested=0, uniquely_pinned_assignments=0,
                             parity_sum=0)
    base = None

    def leaf(i):
        p = prepared[i]
        nullity = n-len(basis.rows)
        record = dict(factor=i, outside_rank=len(basis.rows),
                      outside_consistent=not basis.inconsistent,
                      outside_nullity=nullity, local_arity=p['arity'],
                      correction_entries=len(p['correction']),
                      assignments_tested=0, unique_assignments=0, parity=0)
        if not p['correction']:
            record['skip'] = 'zero_correction'
            insertion_summary['zero_correction'] += 1
        elif basis.inconsistent:
            record['skip'] = 'inconsistent_outside'
            insertion_summary['inconsistent_outside'] += 1
        elif nullity > p['arity']:
            record['skip'] = 'nullity_exceeds_local_arity'
            insertion_summary['excessive_nullity'] += 1
        else:
            for assignment in p['correction']:
                mark = basis.mark()
                record['assignments_tested'] += 1
                for leg, variable in enumerate(p['variables']):
                    value = (assignment >> (p['arity']-1-leg)) & 1
                    basis.add((1 << variable) | (value << n), 'pin')
                if not basis.inconsistent and len(basis.rows) == n:
                    record['unique_assignments'] += 1
                    record['parity'] ^= 1
                basis.rollback(mark)
        insertion_summary['local_assignments_tested'] += record['assignments_tested']
        insertion_summary['uniquely_pinned_assignments'] += record['unique_assignments']
        insertion_summary['nonzero_corrections'] += record['parity']
        insertion_summary['parity_sum'] ^= record['parity']
        if save_insertions:
            insertion_records[i] = record

    def recurse(lo, hi):
        if hi-lo == 1:
            leaf(lo)
            return
        middle = (lo+hi)//2
        mark = basis.mark()
        for j in range(offsets[middle], offsets[hi]):
            basis.add(rows[j], 'outside')
        recurse(lo, middle)
        basis.rollback(mark)
        for j in range(offsets[lo], offsets[middle]):
            basis.add(rows[j], 'outside')
        recurse(middle, hi)
        basis.rollback(mark)

    try:
        for row in rows:
            basis.add(row, 'base')
        consistent = not basis.inconsistent
        nullity = n-len(basis.rows)
        base = dict(consistent=consistent, rank=len(basis.rows), nullity=nullity,
                    value_mod4=(1 << nullity) if consistent and nullity < 2 else 0)
        basis.rollback(0)
        if V:
            recurse(0, V)
        assert not basis.rows and not basis.trail and basis.inconsistent == 0
    except BudgetExceeded as exc:
        return dict(early, plan=plan, work=basis.work, status='resource_limit',
                    reason=exc.reason, base=base)
    assert basis.work['outside_row_insertions'] <= plan['outside_row_bound']
    assert basis.work['pin_row_insertions'] <= plan['pin_row_bound']
    assert basis.work['total_row_insertions'] <= plan['total_row_bound']
    result = dict(early, status='complete', plan=plan, work=basis.work,
                  base=base, corrections=insertion_summary,
                  value_mod4=(base['value_mod4']+2*insertion_summary['parity_sum']) % 4)
    if save_insertions:
        result['insertions'] = insertion_records
    return result


def literal_contraction(n, factors, max_variables=12):
    if n > max_variables:
        raise ValueError('literal enumeration cap')
    answer = 0
    for assignment in range(1 << n):
        term = 1
        for f in factors:
            index = 0
            for variable in f['variables']:
                index = 2*index+((assignment >> variable) & 1)
            term = (term*f['values'][index]) % 4
        answer = (answer+term) % 4
    return answer


def load_gauge_module():
    path = Path(__file__).with_name('affine_gauge_search.py')
    spec = importlib.util.spec_from_file_location('_affine_gauge_dependency', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def contract_library_network(net, *, max_nodes=10000, max_edges=20000, **limits):
    """Compile the existing gate library, canonicalizing self-loop incidences."""
    gauge = load_gauge_module().library_gauges(net, max_nodes=max_nodes, max_edges=max_edges)
    if gauge['status'] != 'satisfiable':
        return dict(status=gauge['status'], stage='gauge', gauge=gauge)
    port_edges = {}
    for edge, ends in enumerate(net['edges']):
        for node, leg in ends:
            port_edges[node, leg] = edge
    factors = []
    canonicalized = 0
    for node, entry in enumerate(gauge['transformed']):
        values = entry['tensor_mod4']
        arity = len(values).bit_length()-1
        occurrences = [port_edges[node, leg] for leg in range(arity)]
        variables = list(dict.fromkeys(occurrences))
        canonicalized += len(occurrences)-len(variables)
        positions = {variable: leg for leg, variable in enumerate(variables)}
        table = []
        for assignment in range(1 << len(variables)):
            old_index = 0
            for variable in occurrences:
                bit = (assignment >> (len(variables)-1-positions[variable])) & 1
                old_index = 2*old_index+bit
            table.append(values[old_index])
        factors.append(factor(variables, table))
    result = contract_mod4(len(net['edges']), factors, **limits)
    return dict(status=result['status'], stage='contraction', gauge=gauge,
                canonicalized_duplicate_legs=canonicalized, factors=factors,
                contraction=result)


def known_chain(n, repaired=False):
    """Connected families with exact values 1+2(n-1), or 2, respectively."""
    integer(n, 'n', 1)
    result = [factor([0], [1, 0])]
    table = [1, 0, 0, 1] if repaired else [1, 2, 0, 1]
    result.extend(factor([i, i+1], table) for i in range(n-1))
    if repaired:
        result.append(factor([n-1], [2, 1]))
    return result


def chain_transfer(n, factors):
    """Independent two-state transfer for the two declared large families."""
    state = factors[0]['values'].copy()
    for f in factors[1:]:
        if len(f['variables']) == 1:
            state = [(a*b) % 4 for a, b in zip(state, f['values'])]
        else:
            t = f['values']
            state = [(state[0]*t[0]+state[1]*t[2]) % 4,
                     (state[0]*t[1]+state[1]*t[3]) % 4]
    return sum(state) % 4


def checks():
    records = []

    def check(name, n, factors, expected=None):
        result = contract_mod4(n, factors)
        literal = literal_contraction(n, factors)
        if result['status'] == 'complete':
            assert result['value_mod4'] == literal
            if expected is not None:
                assert literal == expected
        else:
            assert result['status'] == 'unsupported_parity'
            # Independent closure test for the rejected factor support.
            support = {i for i, v in enumerate(factors[result['factor']]['values']) if v % 2}
            assert support and any(x ^ y ^ min(support) not in support for x in support for y in support)
        records.append(dict(name=name, n_variables=n, factors=factors,
                            literal_mod4=literal, result=result))

    for n in range(4):
        check('empty_network_'+str(n), n, [])
    for value in range(4):
        for n in range(3):
            check('scalar', n, [factor([], [value])])
    for table in product(range(4), repeat=2):
        check('unary', 1, [factor([0], table)])
    for table in product(range(4), repeat=4):
        check('binary', 2, [factor([1, 0], table)])
    for left, right in product(product(range(4), repeat=2), repeat=2):
        check('two_unaries', 1, [factor([0], left), factor([0], right)])
    check('inconsistent_base_repaired', 1, [factor([0], [2, 1]), factor([0], [1, 0])], 2)
    check('empty_support_repaired', 0, [factor([], [2])], 2)
    check('two_even_factors', 1, [factor([0], [2, 2]), factor([0], [2, 2])], 0)
    check('declared_free_variable', 2, [factor([0], [1, 2])], 2)
    check('two_declared_free_variables', 3, [factor([0], [1, 2])], 0)
    check('integer_coefficient_normalization', 1, [factor([0], [-3, 6])], 3)
    rng = random.Random(20261127)
    for i in range(96):
        n = rng.randrange(7)
        factors = []
        for _ in range(rng.randrange(10)):
            h = rng.randrange(min(n, 3)+1)
            variables = rng.sample(range(n), h)
            equations = [(rng.randrange(1 << h), rng.randrange(2)) for _ in range(rng.randrange(4))]
            table = [int(all((mask & x).bit_count() % 2 == bit for mask, bit in equations))+
                     2*rng.randrange(2) for x in range(1 << h)]
            factors.append(factor(variables, table))
        check('seeded_affine_'+str(i), n, factors)
    for n in range(1, 9):
        for repaired in (False, True):
            factors = known_chain(n, repaired)
            expected = 2 if repaired else (1+2*(n-1)) % 4
            assert chain_transfer(n, factors) == expected
            check('known_chain_'+str(repaired), n, factors, expected)

    gauge_path = Path(__file__).with_name('results')/'affine-gauge-search-checks.json'
    saved_gauges = json.loads(gauge_path.read_text())
    integrations = []
    for record in saved_gauges['networks']:
        if record['result']['status'] != 'satisfiable':
            continue
        result = contract_library_network(record['network'])
        assert result['status'] == 'complete'
        expected = record['contraction_mod4'][0]
        assert result['contraction']['value_mod4'] == expected
        assert literal_contraction(len(record['network']['edges']), result['factors']) == expected
        integrations.append(dict(name=record['name'], network=record['network'],
                                 expected_mod4=expected, result=result))
    # Explicit self-loop: x = x*a has three satisfying Boolean assignments.
    gate = load_gauge_module()
    loop = gate.network([('and', gate.AND), ('free', (1, 1))],
                        [[(0, 0), (0, 2)], [(0, 1), (1, 0)]])
    result = contract_library_network(loop)
    assert result['status'] == 'complete' and result['contraction']['value_mod4'] == 3
    assert result['canonicalized_duplicate_legs'] == 1
    integrations.append(dict(name='self_loop', network=loop, expected_mod4=3, result=result))

    caps = []
    test = known_chain(4)
    for limits in (dict(max_variables=0), dict(max_factors=0), dict(max_arity=0),
                   dict(max_table_entries=0), dict(max_input_coefficient_bits=0),
                   dict(max_logical_state_bits=0),
                   dict(max_row_insertions=0), dict(max_bitset_xors=0),
                   dict(max_xor_bit_work=0)):
        result = contract_mod4(4, test, **limits)
        assert result['status'] == 'resource_limit' and 'value_mod4' not in result
        caps.append(dict(n_variables=4, factors=test, limits=limits, result=result))
    malformed = []
    for n, factors in [(1, [factor([0, 0], [1, 0, 0, 1])]),
                       (1, [factor([1], [1, 0])]),
                       (1, [factor([0], [1])]),
                       (1, [factor([0], [True, 0])])]:
        try:
            contract_mod4(n, factors)
        except ValueError as exc:
            malformed.append(dict(n_variables=n, factors=factors, error=str(exc)))
        else:
            raise AssertionError('malformed input accepted')
    complete = [r for r in records if r['result']['status'] == 'complete']
    return dict(schema='affine-mod4-contraction-v1', all_passed=True,
                gauge_dependency_sha256=sha256(Path(__file__).with_name('affine_gauge_search.py').read_bytes()).hexdigest(),
                gauge_checks_sha256=sha256(gauge_path.read_bytes()).hexdigest(),
                records=records, gauge_integrations=integrations, resource_records=caps,
                malformed_records=malformed,
                summary=dict(literal_cases=len(records), completed=len(complete),
                             unsupported=len(records)-len(complete),
                             gauge_integrations=len(integrations), caps=len(caps),
                             malformed=len(malformed),
                             inconsistent_base_nonzero=sum(not r['result']['base']['consistent'] and
                                                           r['result']['value_mod4'] != 0 for r in complete),
                             observed_residues=sorted({r['result']['value_mod4'] for r in complete})))


def large_checks():
    records = []
    for n in (2048, 4096):
        for repaired in (False, True):
            factors = known_chain(n, repaired)
            expected = 2 if repaired else (1+2*(n-1)) % 4
            start = perf_counter()
            result = contract_mod4(n, factors, save_insertions=False)
            seconds = perf_counter()-start
            assert result['status'] == 'complete'
            assert result['value_mod4'] == expected == chain_transfer(n, factors)
            records.append(dict(family='inconsistent_base_repair' if repaired else 'upper_triangular_chain',
                                n_variables=n, factor_count=len(factors),
                                input_recipe=dict(pin=[1, 0], edge=[1, 0, 0, 1] if repaired else [1, 2, 0, 1],
                                                  endpoint=[2, 1] if repaired else None),
                                input_sha256=digest(factors), expected_mod4=expected,
                                independent_transfer_mod4=chain_transfer(n, factors),
                                seconds=seconds, result=result))
    return dict(schema='affine-mod4-large-v1', all_passed=True,
                scope='Connected known-value contraction controls; no modulus, factors, or factor-count oracle.',
                records=records,
                summary=dict(controls=len(records), variable_sizes=[2048, 4096],
                             observed_residues=sorted({r['result']['value_mod4'] for r in records})))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('checks', 'large'))
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks() if args.mode == 'checks' else large_checks()
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(dict(all_passed=result['all_passed'], **result['summary']), sort_keys=True))


if __name__ == '__main__':
    main()
