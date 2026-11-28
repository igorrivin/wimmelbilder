#!/usr/bin/env python3
"""Exact, bounded audits for one disjoint bilinear parity column.

The product formula, a local truth-table/two-state recurrence, and small
literal enumeration are implemented separately.  No factor or full
multiplication-network count is computed.
"""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SMALL_MAX_PAIRS = 4
LARGE_PAIRS = (1024, 2048)
MAX_PAIRS = 2048
PIN_VALUES = (-1, 0, 1)  # -1 means free.
# This lookup belongs only to the product-formula implementation.
LOCAL_COUNTS = {
    (-1, -1): (3, 1), (-1, 0): (2, 0), (-1, 1): (1, 1),
    (0, -1): (2, 0), (0, 0): (1, 0), (0, 1): (1, 0),
    (1, -1): (1, 1), (1, 0): (1, 0), (1, 1): (0, 1),
}


def width(value):
    """Charged signed-magnitude length, with one bit charged for zero."""
    return max(1, abs(value).bit_length())


class Arithmetic:
    """Conservative schoolbook bit-work proxies, not machine timings."""

    def __init__(self):
        self.work = Counter()

    def operation(self, kind, a, b=None):
        self.work[kind] += 1
        self.work['max_operand_bits'] = max(self.work['max_operand_bits'], width(a),
                                            0 if b is None else width(b))
        if kind == 'multiplications':
            result = a * b
            bound = width(a) * width(b)
        elif kind == 'additions':
            result = a + b
            bound = max(width(a), width(b)) + 1
        elif kind == 'subtractions':
            result = a - b
            bound = max(width(a), width(b)) + 1
        else:
            assert kind == 'exact_halvings' and a % 2 == 0
            result = a // 2
            bound = width(a)
        self.work['schoolbook_bit_work_proxy'] += bound
        self.work['max_result_bits'] = max(self.work['max_result_bits'], width(result))
        return result

    def add(self, a, b):
        return self.operation('additions', a, b)

    def sub(self, a, b):
        return self.operation('subtractions', a, b)

    def mul(self, a, b):
        return self.operation('multiplications', a, b)

    def half(self, a):
        return self.operation('exact_halvings', a)


def validate_pins(pins):
    if len(pins) % 2 or len(pins) > 2 * MAX_PAIRS:
        raise ValueError('expected an even pin-list length at most 4096')
    if any(type(value) is not int or value not in PIN_VALUES for value in pins):
        raise ValueError('every pin is -1 (free), 0, or 1')
    return len(pins) // 2


def product_formula(pins):
    """Return both c=0,1 counts using two shared signed integer products."""
    m = validate_pins(pins)
    arithmetic = Arithmetic()
    total = difference = 1
    histogram = Counter()
    for i in range(m):
        pair = (pins[2 * i], pins[2 * i + 1])
        e, o = LOCAL_COUNTS[pair]
        histogram[f'{pair[0]},{pair[1]}'] += 1
        total = arithmetic.mul(total, arithmetic.add(e, o))
        difference = arithmetic.mul(difference, arithmetic.sub(e, o))
    counts = [arithmetic.half(arithmetic.add(total, difference)),
              arithmetic.half(arithmetic.sub(total, difference))]
    assert min(counts) >= 0
    work = dict(arithmetic.work)
    work.update(pin_entries_validated=2 * m, local_table_lookups=m,
                local_histogram_updates=m)
    assert work.get('multiplications', 0) == 2 * m
    assert work['additions'] == work['subtractions'] == m + 1
    assert work['exact_halvings'] == 2
    return dict(counts=counts, total_assignments=total, signed_difference=difference,
                output_bit_lengths=[value.bit_length() for value in counts],
                local_pair_histogram=dict(sorted(histogram.items())), work=work)


def two_state_recurrence(pins):
    """Independent pair enumeration; do not use LOCAL_COUNTS or the products."""
    m = validate_pins(pins)
    arithmetic = Arithmetic()
    even, odd = 1, 0
    local_tests = local_pin_tests = local_assignments = 0
    for i in range(m):
        e = o = 0
        for a in (0, 1):
            for b in (0, 1):
                local_tests += 1
                permitted = True
                # Always inspect both pins; no short-circuit accounting ambiguity.
                for actual, pin in ((a, pins[2 * i]), (b, pins[2 * i + 1])):
                    local_pin_tests += 1
                    if pin != -1 and actual != pin:
                        permitted = False
                if permitted:
                    local_assignments += 1
                    if a == 1 and b == 1:
                        o = arithmetic.add(o, 1)
                    else:
                        e = arithmetic.add(e, 1)
        next_even = arithmetic.add(arithmetic.mul(even, e), arithmetic.mul(odd, o))
        next_odd = arithmetic.add(arithmetic.mul(even, o), arithmetic.mul(odd, e))
        even, odd = next_even, next_odd
    work = dict(arithmetic.work)
    work.update(pin_entries_validated=2 * m, local_pair_tests=local_tests,
                local_pin_tests=local_pin_tests, allowed_local_pairs=local_assignments,
                recurrence_steps=m)
    assert work.get('multiplications', 0) == 4 * m
    assert work.get('additions', 0) == 2 * m + local_assignments
    assert local_tests == 4 * m and local_pin_tests == 8 * m
    return dict(counts=[even, odd], work=work)


def literal_counts(pins):
    """Audit-only enumeration, hard-limited to at most eight input bits."""
    m = validate_pins(pins)
    if m > SMALL_MAX_PAIRS:
        raise ValueError('literal audit is limited to four pairs')
    choices = [(0, 1) if pin == -1 else (pin,) for pin in pins]
    counts = [0, 0]
    assignments = 0
    for word in product(*choices):
        parity = 0
        for i in range(m):
            parity ^= word[2 * i] & word[2 * i + 1]
        counts[parity] += 1
        assignments += 1
    assert assignments == 1 << pins.count(-1)
    return dict(counts=counts, work=dict(compatible_assignments=assignments,
                input_bit_positions_visited=2 * m * assignments,
                pair_products=m * assignments, parity_xors=m * assignments,
                count_increments=assignments,
                count_increment_bit_work_bound=(2 * m + 1) * assignments))


def accumulate(aggregate, work):
    for key, value in work.items():
        if key.startswith('max_'):
            aggregate[key] = max(aggregate[key], value)
        else:
            aggregate[key] += value


def small_checks():
    models = []
    for m in range(SMALL_MAX_PAIRS + 1):
        rows = []
        formula_work, recurrence_work, literal_work = Counter(), Counter(), Counter()
        max_output = 0
        for code, pins in enumerate(product(PIN_VALUES, repeat=2 * m)):
            formula = product_formula(pins)
            recurrence = two_state_recurrence(pins)
            literal = literal_counts(pins)
            assert formula['counts'] == recurrence['counts'] == literal['counts']
            assert sum(literal['counts']) == formula['total_assignments']
            assert literal['counts'][0] - literal['counts'][1] == formula['signed_difference']
            max_output = max(max_output, *formula['output_bit_lengths'])
            accumulate(formula_work, formula['work'])
            accumulate(recurrence_work, recurrence['work'])
            accumulate(literal_work, literal['work'])
            rows.append(dict(ternary_code=code, free_bits=pins.count(-1),
                             counts=formula['counts'], total=formula['total_assignments'],
                             signed_difference=formula['signed_difference']))
        assert len(rows) == 3 ** (2 * m)
        assert literal_work['compatible_assignments'] == 16 ** m
        models.append(dict(pairs=m, input_bits=2 * m, pin_patterns=len(rows),
                           parity_counts_checked=2 * len(rows), rows=rows,
                           max_output_bit_length=max_output,
                           formula_work=dict(formula_work),
                           recurrence_work=dict(recurrence_work),
                           literal_audit_work=dict(literal_work)))
    assert models[0]['rows'] == [dict(ternary_code=0, free_bits=0, counts=[1, 0],
                                     total=1, signed_difference=1)]
    return models


def large_pin_cases():
    cases = [('no_pins', [])]
    for value in (0, 1):
        cases.append((f'one_a0_{value}', [(0, value)]))
    for a, b in product((0, 1), repeat=2):
        cases.append((f'same_pair_a0_b0_{a}{b}', [(0, a), (1, b)]))
    for a, b in product((0, 1), repeat=2):
        cases.append((f'different_pairs_a0_a1_{a}{b}', [(0, a), (2, b)]))
    assert len(cases) == 11
    return cases


def large_checks():
    records = []
    for m in LARGE_PAIRS:
        for label, specified in large_pin_cases():
            pins = [-1] * (2 * m)
            for bit, value in specified:
                pins[bit] = value
            formula = product_formula(pins)
            recurrence = two_state_recurrence(pins)
            assert formula['counts'] == recurrence['counts']
            assert sum(recurrence['counts']) == 1 << (2 * m - len(specified))
            if not specified:
                assert formula['counts'] == [(1 << (2 * m - 1)) + (1 << (m - 1)),
                                             (1 << (2 * m - 1)) - (1 << (m - 1))]
            records.append(dict(pairs=m, input_bits=2 * m, case=label,
                                pins=[dict(bit=bit, value=value) for bit, value in specified],
                                formula=formula, independent_recurrence=recurrence,
                                full_domain_assignments_enumerated=0))
    return records


def validation_controls():
    cases = [([0], product_formula), ([2, 0], product_formula),
             ([True, 0], product_formula), ([-1] * (2 * MAX_PAIRS + 2), product_formula),
             ([-1] * (2 * SMALL_MAX_PAIRS + 2), literal_counts)]
    rejected = 0
    for pins, function in cases:
        try:
            function(pins)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError('expected a validation or literal-domain rejection')
    return dict(rejected_controls=rejected, large_literal_enumeration_guard=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/bilinear-column-counts-checks.json')
    args = parser.parse_args()
    source_hash = sha256(Path(__file__).read_bytes()).hexdigest()
    small = small_checks()
    large = large_checks()
    validation = validation_controls()
    summary = dict(small_models=len(small),
                   small_pin_patterns=sum(row['pin_patterns'] for row in small),
                   small_parity_counts=sum(row['parity_counts_checked'] for row in small),
                   small_literal_assignments=sum(row['literal_audit_work']['compatible_assignments'] for row in small),
                   small_literal_pair_products=sum(row['literal_audit_work']['pair_products'] for row in small),
                   large_pin_patterns=len(large), large_parity_counts=2 * len(large),
                   large_full_domain_assignments_enumerated=0,
                   maximum_input_bits=2 * max(LARGE_PAIRS),
                   maximum_output_bit_length=max(max(row['formula']['output_bit_lengths']) for row in large),
                   all_passed=True)
    assert summary['small_pin_patterns'] == 7381
    assert summary['small_literal_assignments'] == 69905
    result = dict(schema='bilinear-column-counts-v1', source_sha256=source_hash,
                  declaration=dict(small_pairs=list(range(SMALL_MAX_PAIRS + 1)),
                                   small_pin_alphabet=list(PIN_VALUES),
                                   small_all_patterns=True, large_pairs=list(LARGE_PAIRS),
                                   large_cases=[dict(case=label, pins=[[i, v] for i, v in pins])
                                                for label, pins in large_pin_cases()],
                                   bit_order='a0,b0,a1,b1,...',
                                   ternary_code='Base 3, first input bit most significant; digit 0=free, 1=pin0, 2=pin1.',
                                   output_parities=[0, 1],
                                   scope='One disjoint bilinear parity column; no full multiplication or factor count.'),
                  arithmetic_cost_model=dict(
                      multiplication='max(1,abs(a).bit_length()) * max(1,abs(b).bit_length())',
                      addition_or_subtraction='max operand length + 1',
                      exact_halving='max(1,abs(numerator).bit_length())',
                      scope='Conservative integer arithmetic proxies. Local truth tests, pin visits and literal audit are separate. JSON/metadata/interpreter overhead and validation assertions are not included.'),
                  small_models=small, large_controls=large,
                  validation_controls=validation, summary=summary)
    assert sha256(Path(__file__).read_bytes()).hexdigest() == source_hash
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(summary, sort_keys=True))


if __name__ == '__main__':
    main()
