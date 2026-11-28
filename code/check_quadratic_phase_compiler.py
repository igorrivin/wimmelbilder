#!/usr/bin/env python3
"""Independent literal audit of the quadratic phase compiler.

The reference evaluator below does not normalize, substitute, multiply
phases, or eliminate variables algebraically.  Producer API adapters and
the final bounded driver are added only after that API is frozen.
"""

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class LiteralTerm:
    weight: Fraction
    rows: tuple
    phase: frozenset


def affine_value(row, assignment):
    """Bit zero is the constant; bit i+1 is the coefficient of x_i."""
    return (row & 1) ^ ((row >> 1) & assignment).bit_count() % 2


def polynomial_value(monomials, assignment):
    """Mask zero is the constant monomial, and monomials are squarefree."""
    value = 0
    for mask in monomials:
        value ^= int(assignment & mask == mask)
    return value


def literal_value(term, assignment):
    for row in term.rows:
        if affine_value(row, assignment):
            return Fraction(0)
    return -term.weight if polynomial_value(term.phase, assignment) else term.weight


def assignments(variables, omitted=None):
    """Original coordinate indices are retained when one variable is omitted."""
    if not 0 <= variables <= 8:
        raise ValueError('literal assignment audit is limited to eight variables')
    if omitted is not None and not 0 <= omitted < variables:
        raise ValueError('omitted coordinate is out of range')
    return [word for word in range(1 << variables)
            if omitted is None or not word >> omitted & 1]


def quadratic_columns(variables):
    return [mask for mask in range(1 << variables) if mask.bit_count() <= 2]


def raw_terms(variables, weights=(Fraction(-3, 2), Fraction(0), Fraction(1))):
    """All phases and subsets of at most two affine rows; V is at most two."""
    if not 0 <= variables <= 2:
        raise ValueError('the exhaustive term grid is limited to two variables')
    columns = quadratic_columns(variables)
    row_sets = [()]
    for size in (1, 2):
        row_sets.extend(combinations(range(1 << (variables + 1)), size))
    for rows in row_sets:
        for code in range(1 << len(columns)):
            phase = frozenset(mask for i, mask in enumerate(columns) if code >> i & 1)
            for weight in weights:
                yield LiteralTerm(weight, tuple(rows), phase)


def assert_well_formed(term, variables, eliminated=()):
    assert isinstance(term.weight, Fraction)
    assert all(type(row) is int and 0 <= row < 1 << (variables + 1)
               for row in term.rows)
    assert all(type(mask) is int and 0 <= mask < 1 << variables
               and mask.bit_count() <= 2 for mask in term.phase)
    for coordinate in eliminated:
        assert all(not row >> (coordinate + 1) & 1 for row in term.rows)
        assert all(not mask >> coordinate & 1 for mask in term.phase)


def audit_term_subject(normalize, multiply, eliminate):
    """Callbacks return LiteralTerm objects decoded from the tested subject.

    The returned term may use any canonical representation.  Expected
    functions always come from the unchanged raw inputs above.
    """
    controls = dict(raw_terms=0, normalization_assignments=0,
                    elimination_terms=0, elimination_boundary_assignments=0,
                    product_terms=0, product_boundary_assignments=0)
    for variables in range(3):
        for raw in raw_terms(variables):
            normalized = normalize(variables, raw)
            assert_well_formed(normalized, variables)
            controls['raw_terms'] += 1
            for word in assignments(variables):
                assert literal_value(normalized, word) == literal_value(raw, word)
                controls['normalization_assignments'] += 1
            for coordinate in range(variables):
                reduced = eliminate(variables, raw, coordinate)
                assert_well_formed(reduced, variables, (coordinate,))
                controls['elimination_terms'] += 1
                for word in assignments(variables, coordinate):
                    expected = (literal_value(raw, word)
                                + literal_value(raw, word | (1 << coordinate)))
                    assert literal_value(reduced, word) == expected
                    controls['elimination_boundary_assignments'] += 1
    left_terms = list(raw_terms(1, (Fraction(-3, 2),)))
    right_terms = list(raw_terms(1, (Fraction(2, 3),)))
    assert len(left_terms) == len(right_terms) == 44
    for left in left_terms:
        for right in right_terms:
            combined = multiply(1, left, right)
            assert_well_formed(combined, 1)
            controls['product_terms'] += 1
            for word in assignments(1):
                assert literal_value(combined, word) == (literal_value(left, word)
                                                        * literal_value(right, word))
                controls['product_boundary_assignments'] += 1
    assert controls['raw_terms'] == 1932
    assert controls['normalization_assignments'] == 7392
    assert controls['elimination_terms'] == 3684
    assert controls['elimination_boundary_assignments'] == 7236
    assert controls['product_terms'] == 1936
    return controls


def load_subject():
    path = HERE / 'quadratic_phase_compiler.py'
    spec = importlib.util.spec_from_file_location('tested_quadratic_phase_compiler', path)
    module = importlib.util.module_from_spec(spec)
    # Dataclass annotation processing may consult the module registry.
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class Subject:
    """API adapter only: no expected answer is obtained from these calls."""

    def __init__(self, module):
        self.module = module
        self.calls = Counter()
        self.work = Counter()

    def collect(self, name, meter):
        self.calls[name] += 1
        for key, value in meter.work.items():
            if key.startswith('max_'):
                self.work[key] = max(self.work[key], value)
            else:
                self.work[key] += value

    def check_canonical(self, term, variables):
        if term is None:
            return
        assert isinstance(term.weight, Fraction) and term.weight
        assert tuple(sorted(set(term.poly))) == term.poly and 0 not in term.poly
        pivots = [row.bit_length() - 1 for row in term.rows]
        assert pivots == sorted(set(pivots), reverse=True)
        assert all(pivot > 0 for pivot in pivots)
        for index, pivot in enumerate(pivots):
            assert all(not row >> pivot & 1 for j, row in enumerate(term.rows) if j != index)
            assert all(not monomial >> (pivot - 1) & 1 for monomial in term.poly)
        assert_well_formed(self.decode(term), variables)

    @staticmethod
    def decode(term):
        if term is None:
            return LiteralTerm(Fraction(0), (), frozenset())
        return LiteralTerm(term.weight, tuple(term.rows), frozenset(term.poly))

    def raw_normalize(self, variables, raw):
        meter = self.module.Meter()
        term = self.module.normalize(raw.weight, raw.rows, tuple(sorted(raw.phase)), meter)
        self.collect('normalize', meter)
        self.check_canonical(term, variables)
        return term

    def normalize(self, variables, raw):
        term = self.raw_normalize(variables, raw)
        # Canonical normalization must be invariant under reordered rows,
        # reordered polynomial terms, and an added cancelling pair.
        meter = self.module.Meter()
        polynomial = tuple(reversed(sorted(raw.phase))) + (0, 0)
        permuted = self.module.normalize(raw.weight, tuple(reversed(raw.rows)), polynomial, meter)
        self.collect('normalize_permuted_cancelled', meter)
        assert permuted == term
        if term is not None:
            meter = self.module.Meter()
            again = self.module.normalize(term.weight, term.rows, term.poly, meter)
            self.collect('normalize_idempotence', meter)
            assert again == term
        return self.decode(term)

    def multiply(self, variables, left, right):
        first = self.raw_normalize(variables, left)
        second = self.raw_normalize(variables, right)
        if first is None or second is None:
            self.calls['zero_product_shortcuts'] += 1
            return self.decode(None)
        meter = self.module.Meter()
        result = self.module.multiply(first, second, meter)
        self.collect('multiply', meter)
        self.check_canonical(result, variables)
        return self.decode(result)

    def eliminate(self, variables, raw, coordinate):
        term = self.raw_normalize(variables, raw)
        if term is None:
            self.calls['zero_elimination_shortcuts'] += 1
            return self.decode(None)
        meter = self.module.Meter()
        result = self.module.eliminate(term, coordinate, meter)
        self.collect('eliminate', meter)
        self.check_canonical(result, variables)
        return self.decode(result)


def extra_operations(subject):
    # Fixed cross-term controls, not a search for a favorable example.
    raw_three = [
        LiteralTerm(Fraction(3, 2), (), frozenset((0, 3, 5, 6))),
        LiteralTerm(Fraction(-2, 3), (14,), frozenset((0, 1, 3, 6))),
        LiteralTerm(Fraction(1), (15,), frozenset((3, 5, 6))),
        LiteralTerm(Fraction(5, 7), (6, 12), frozenset((0, 3, 6))),
        LiteralTerm(Fraction(1), (3, 4), frozenset((3, 5, 6))),
        LiteralTerm(Fraction(1), (6, 7), frozenset((0, 3))),
    ]
    checks = Counter()
    for raw in raw_three:
        normalized = subject.normalize(3, raw)
        for word in assignments(3):
            assert literal_value(normalized, word) == literal_value(raw, word)
            checks['normalization_assignments'] += 1
        for variable in range(3):
            reduced = subject.eliminate(3, raw, variable)
            assert_well_formed(reduced, 3, (variable,))
            for word in assignments(3, variable):
                expected = literal_value(raw, word) + literal_value(raw, word | (1 << variable))
                assert literal_value(reduced, word) == expected
                checks['elimination_boundary_assignments'] += 1
    for left in raw_three:
        for right in raw_three:
            combined = subject.multiply(3, left, right)
            for word in assignments(3):
                assert literal_value(combined, word) == literal_value(left, word) * literal_value(right, word)
                checks['product_boundary_assignments'] += 1
    two_terms = list(raw_terms(2, (Fraction(1),)))
    assert len(two_terms) == 592
    for index in range(64):
        left = two_terms[(17 * index + 3) % 592]
        right = two_terms[(29 * index + 11) % 592]
        combined = subject.multiply(2, left, right)
        for word in assignments(2):
            assert literal_value(combined, word) == literal_value(left, word) * literal_value(right, word)
            checks['two_variable_product_boundary_assignments'] += 1
    # Lists include exact cancellation and different supports that agree
    # on some, but not all, assignments. No positivity is assumed.
    merge_lists = [
        [],
        [raw_three[0], LiteralTerm(-raw_three[0].weight, raw_three[0].rows, raw_three[0].phase)],
        raw_three,
        raw_three + raw_three,
    ]
    for raw_list in merge_lists:
        inputs = [subject.raw_normalize(3, raw) for raw in raw_list]
        meter = subject.module.Meter()
        merged = subject.module.merge(inputs, meter)
        subject.collect('merge', meter)
        assert len({term.key for term in merged}) == len(merged)
        for term in merged:
            subject.check_canonical(term, 3)
        for word in assignments(3):
            assert sum((literal_value(subject.decode(term), word) for term in merged), Fraction(0)) == sum(
                (literal_value(raw, word) for raw in raw_list), Fraction(0))
            checks['merge_boundary_assignments'] += 1
    return dict(checks)


def generic_systems(subject):
    records = []
    literal_visits = 0
    for variables in range(3):
        monomials = quadratic_columns(variables)
        polynomials = [tuple(mask for index, mask in enumerate(monomials) if code >> index & 1)
                       for code in range(1 << len(monomials))]
        for number in range(3):
            for equation_indices in combinations(range(len(polynomials)), number):
                equations = [polynomials[index] for index in equation_indices]
                expected = 0
                for word in assignments(variables):
                    expected += all(polynomial_value(poly, word) == 0 for poly in equations)
                    literal_visits += 1
                for order in ('ascending', 'descending'):
                    result = subject.module.count(variables, equations, order=order)
                    assert result['status'] == 'complete'
                    assert result['count'] == expected and result['value_mod2'] == expected % 2
                    records.append(dict(variables=variables, equation_indices=list(equation_indices),
                                        order=order, expected_count=expected,
                                        actual_count=result['count'], work=result['work']))
    assert len(records) == 304
    return dict(systems=152, complete_order_runs=len(records),
                literal_assignment_visits=literal_visits, records=records)


def cap_controls(module):
    controls = [
        ('variables', 1, [], dict(max_variables=0)),
        ('equations', 1, [(1,)], dict(max_equations=0)),
        ('steps_before_input', 1, [(1,)], dict(max_steps=0)),
        ('new_key_before_insert', 2, [(3,)], dict(max_terms=0)),
        ('coefficient', 1, [], dict(max_coefficient_bits=0)),
        ('first_join_product', 3, [(3,), (5,)], dict(max_term_products=0)),
        ('paid_steps', 3, [(3,), (5,), (6,)], dict(max_steps=64)),
    ]
    records = []
    for label, variables, equations, caps in controls:
        result = module.count(variables, equations, caps=caps)
        assert result['status'] == 'resource_limit'
        assert 'count' not in result and 'value_mod2' not in result
        if label == 'new_key_before_insert':
            assert result['work']['max_list_terms'] == 0
            assert result['work']['rejected_list_size'] == 1
        if label == 'paid_steps':
            assert result['work']['steps'] > 64 and result['work']['normalizations'] > 0
        records.append(dict(label=label, variables=variables, equations=equations,
                            cap_override=caps, result=result))
    rejected = 0
    for invoke in (
            lambda: module.count(-1, []),
            lambda: module.count(2, [(7,)]),
            lambda: module.count(2, [(4,)]),
            lambda: module.count(1, [(True,)]),
            lambda: module.count(1, [], order='unknown'),
            lambda: module.count(1, [], caps={'unknown': 1}),
            lambda: module.count(1, [], caps={'max_terms': -1})):
        try:
            invoke()
        except ValueError:
            rejected += 1
        else:
            raise AssertionError('malformed input was accepted')
    return dict(resource_controls=records, malformed_inputs_rejected=rejected)


def load_builder():
    spec = importlib.util.spec_from_file_location('frozen_phase_audit_adder', HERE / 'adder_presentations.py')
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    return builder


def independent_pin_family(alpha):
    # Generate the ternary maps by Cartesian product, independently of
    # the producer's subset-then-value enumeration.
    records = []
    for values in product((-1, 0, 1), repeat=max(0, alpha - 2)):
        pins = tuple((index + 1, value) for index, value in enumerate(values) if value >= 0)
        if len(pins) <= 2:
            records.append(pins)
    return set(records)


def parity_list(monomials):
    counts = Counter(monomials)
    return tuple(sorted(mask for mask, count in counts.items() if count % 2))


def independent_gate_assignment(circuit, x, y):
    bits = {}
    for integer, variables in ((x, circuit['x_variables']), (y, circuit['y_variables'])):
        for bit, variable in enumerate(variables):
            bits[variable] = integer >> bit & 1
    for gate in circuit['gates']:
        output = gate['output']
        assert output not in bits
        if gate['kind'] in ('xor3', 'majority'):
            values = [bits[index] for index in gate['inputs']]
            value = (sum(values) % 2 if gate['kind'] == 'xor3' else int(sum(values) >= 2))
        else:
            assert gate['kind'] in ('and', 'xor')
            a, b = bits[gate['a']], bits[gate['b']]
            value = int(a == b == 1) if gate['kind'] == 'and' else int(a != b)
        bits[output] = value
    assert set(bits) == set(range(circuit['variables']))
    return sum(value << variable for variable, value in bits.items())


def verify_gate_equations(circuit):
    expected = []
    for gate in circuit['gates']:
        terms = [1 << gate['output']]
        if gate['kind'] in ('and', 'xor'):
            if gate['kind'] == 'and':
                terms.append((1 << gate['a']) | (1 << gate['b']))
            else:
                terms.extend((1 << gate['a'], 1 << gate['b']))
        elif gate['kind'] == 'xor3':
            terms.extend(1 << index for index in gate['inputs'])
        else:
            assert gate['kind'] == 'majority'
            terms.extend((1 << a) | (1 << b) for a, b in combinations(gate['inputs'], 2))
        expected.append(parity_list(terms))
    for pin in circuit['pins']:
        expected.append(parity_list([1 << pin['variable']] + ([0] if pin['value'] else [])))
    assert Counter(expected) == Counter(tuple(poly) for poly in circuit['equations'])


def literal_operands(circuit):
    N, alpha, beta = circuit['N'], circuit['alpha'], circuit['beta']
    pins = dict(circuit['x_pins'])
    solutions = []
    tested = gate_evaluations = equation_evaluations = 0
    for x in range(1 << (alpha - 1), 1 << alpha):
        for y in range(1 << (beta - 1), 1 << beta):
            expected = (x * y == N and x % 2 == y % 2 == 1
                        and all((x >> bit & 1) == value for bit, value in pins.items()))
            assignment = independent_gate_assignment(circuit, x, y)
            evaluations = [polynomial_value(poly, assignment) for poly in circuit['equations']]
            actual = all(value == 0 for value in evaluations)
            assert actual == expected
            if expected:
                assert 1 < x < N and 1 < y < N
                solutions.append([x, y])
            tested += 1
            gate_evaluations += len(circuit['gates'])
            equation_evaluations += len(circuit['equations'])
    return dict(pairs=solutions, count=len(solutions), operand_pairs_tested=tested,
                deterministic_gate_evaluations=gate_evaluations,
                original_equation_evaluations=equation_evaluations)


def file_binding(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)), bytes=len(data), sha256=sha256(data).hexdigest())


def audit_saved_runs(subject):
    declaration_path = HERE / 'results/quadratic-phase-compiler-declaration.json'
    result_path = HERE / 'results/quadratic-phase-compiler-runs.json'
    declaration = json.loads(declaration_path.read_text())
    saved = json.loads(result_path.read_text())
    assert saved['declaration'] == declaration
    assert declaration['caps'] == subject.module.DEFAULT_CAPS
    assert declaration['presentation'] == 'direct' and declaration['plan_seed'] is None
    models = ((35, 3, 3), (65, 3, 4), (77, 3, 4), (143, 4, 4), (31, 2, 3), (49, 3, 3))
    assert [(model['N'], model['alpha'], model['beta']) for model in declaration['models']] == list(models)
    assert declaration['orders'] == ['ascending', 'descending']
    assert declaration['stress'] == dict(N=2491, alpha=6, beta=6, pins=[[]])
    for name, digest in declaration['sources'].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest
    builder = load_builder()
    expected_keys = set()
    for model in declaration['models']:
        allowed = independent_pin_family(model['alpha'])
        assert {tuple(map(tuple, row)) for row in model['pins']} == allowed
        for order in declaration['orders']:
            for pins in allowed:
                expected_keys.add((model['N'], model['alpha'], model['beta'], order, pins, False))
    for order in declaration['orders']:
        expected_keys.add((2491, 6, 6, order, (), True))
    actual_keys = [(row['N'], row['alpha'], row['beta'], row['order'],
                    tuple(map(tuple, row['pins'])), row['stress']) for row in saved['runs']]
    assert len(actual_keys) == len(set(actual_keys)) == 46 and set(actual_keys) == expected_keys
    plan_cache = {}
    literal_cache = {}
    records = []
    repeated_work = Counter()
    for row in saved['runs']:
        N, alpha, beta = row['N'], row['alpha'], row['beta']
        if (alpha, beta) not in plan_cache:
            plan_cache[alpha, beta] = builder.compression_plan(alpha, beta, None)
        plan = plan_cache[alpha, beta]
        assert plan['status'] == 'complete'
        circuit = builder.build_presentation(N, alpha, beta, 'direct', plan, x_pins=dict(row['pins']))
        assert circuit['status'] == 'built'
        verify_gate_equations(circuit)
        assert circuit['circuit_digest'] == row['circuit_digest']
        assert circuit['variables'] == row['variables'] and len(circuit['equations']) == row['equations']
        assert circuit['build_work'] == row['source_work']
        literal_key = N, alpha, beta, tuple(map(tuple, row['pins']))
        if literal_key not in literal_cache:
            literal_cache[literal_key] = literal_operands(circuit)
        literal = literal_cache[literal_key]
        replay = subject.module.count(circuit['variables'], circuit['equations'], order=row['order'],
                                      caps=declaration['caps'])
        assert json.loads(json.dumps(replay)) == row['result']
        for key, value in replay['work'].items():
            if key.startswith('max_'):
                repeated_work[key] = max(repeated_work[key], value)
            else:
                repeated_work[key] += value
        if replay['status'] == 'complete':
            assert replay['count'] == literal['count']
            assert replay['value_mod2'] == literal['count'] % 2
        else:
            assert replay['status'] == 'resource_limit'
            assert 'count' not in replay and 'value_mod2' not in replay
        records.append(dict(N=N, alpha=alpha, beta=beta, order=row['order'], pins=row['pins'],
                            stress=row['stress'], status=replay['status'], reason=replay.get('reason'),
                            literal_count=literal['count'], literal_pairs=literal['pairs'],
                            saved_full_trace_and_work_reproduced=True))
    assert len(saved['groups']) == 14
    checked_factors = 0
    for group in saved['groups']:
        assert group['plan_work'] == plan_cache[group['alpha'], group['beta']]['work']
        readout = group['readout']
        if group['stress']:
            assert readout == dict(status='not_attempted_unpinned_stress')
            continue
        group_rows = [row for row in records if row['N'] == group['N'] and row['order'] == group['order']]
        unpinned = next(row for row in group_rows if not row['pins'])
        if unpinned['literal_count'] == 0:
            assert readout['status'] == 'empty'
        else:
            assert readout['status'] == 'factor'
            assert [readout['divisor'], readout['partner']] in unpinned['literal_pairs']
            assert 1 < readout['divisor'] < group['N']
            assert readout['divisor'] * readout['partner'] == group['N']
            checked_factors += 1
    summary = dict(runs=46, completed=sum(row['status'] == 'complete' for row in records),
                   resource_exits=sum(row['status'] == 'resource_limit' for row in records),
                   factor_readouts=checked_factors,
                   term_products=sum(row['result']['work']['term_products'] for row in saved['runs']),
                   peak_terms=max(row['result']['work']['max_list_terms'] for row in saved['runs']),
                   steps=sum(row['result']['work']['steps'] for row in saved['runs']))
    assert saved['summary'] == summary
    literal_work = Counter()
    for literal in literal_cache.values():
        for key in ('operand_pairs_tested', 'deterministic_gate_evaluations', 'original_equation_evaluations'):
            literal_work[key] += literal[key]
    return dict(declaration_binding=file_binding(declaration_path), producer_result_binding=file_binding(result_path),
                source_bindings={name: file_binding(HERE / name) for name in declaration['sources']},
                summary=summary, records=records, distinct_integer_reference_cases=len(literal_cache),
                literal_reference_work=dict(literal_work), repeated_compiler_audit_work=dict(repeated_work))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=HERE / 'results/quadratic-phase-compiler-audit.json')
    args = parser.parse_args()
    source = HERE / 'quadratic_phase_compiler.py'
    before = sha256(source.read_bytes()).hexdigest()
    subject = Subject(load_subject())
    exhaustive = audit_term_subject(subject.normalize, subject.multiply, subject.eliminate)
    extra = extra_operations(subject)
    generic = generic_systems(subject)
    caps = cap_controls(subject.module)
    arithmetic = audit_saved_runs(subject)
    assert sha256(source.read_bytes()).hexdigest() == before, 'subject changed during the audit'
    result = dict(schema='quadratic-phase-compiler-audit-v1',
                  scope='Literal operation/system checks and independent integer counts for the declared complete-circuit suite.',
                  auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  subject_source_sha256=before, exhaustive_terms=exhaustive,
                  extra_operations=extra, subject_calls=dict(subject.calls),
                  subject_reported_audit_work=dict(subject.work), generic_systems=generic,
                  cap_controls=caps, declared_arithmetic=arithmetic, all_passed=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(all_passed=True, exhaustive=exhaustive, extra=extra,
                         generic_complete_runs=generic['complete_order_runs'],
                         arithmetic=arithmetic['summary']), sort_keys=True))


if __name__ == '__main__':
    main()
