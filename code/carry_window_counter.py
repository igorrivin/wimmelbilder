#!/usr/bin/env python3
"""Exact capped Boolean restriction DAG for carry-free residue windows.

This is an exact counter when it completes, not a polynomial state bound.
Memoization keys are complete canonical polynomial tuples, never fingerprints.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

import carry_column_system as carries


MODELS = [(15, 2, 3), (21, 2, 3), (35, 3, 3), (77, 3, 4),
          (143, 4, 4), (2491, 6, 6), (10403, 7, 7)]
ORDERS = ('low_interleaved', 'high_interleaved', 'first_factor_first')
PIN_CONTROLS = [(2491, 6, 6, {1: 1}), (2491, 6, 6, {1: 1, 3: 1}),
                (10403, 7, 7, {1: 1}), (10403, 7, 7, {1: 1, 3: 1})]
DEFAULT_CAPS = dict(max_states=4096, max_branches=8192,
                    max_term_visits=2000000, max_stored_terms=250000,
                    max_stored_bits=8000000, max_depth=32)


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def normalize(terms, modulus):
    out = {}
    for mask, coefficient in terms:
        value = (out.get(mask, 0)+coefficient) % modulus
        if value:
            out[mask] = value
        else:
            out.pop(mask, None)
    return tuple(sorted(out.items()))


def build_windows(N, alpha, beta, *, x_pins=None, max_input_bits=16,
                  max_window_terms=4096):
    """Public descriptions only: no factors or solution samples are inputs."""
    integer(max_input_bits, 'max_input_bits')
    integer(max_window_terms, 'max_window_terms')
    if x_pins is None:
        x_pins = {}
    if not isinstance(x_pins, dict) or len(x_pins) > 2:
        raise ValueError('at most two first-factor bit pins are supported')
    for bit, value in x_pins.items():
        if type(bit) is not int or not 0 <= bit < alpha or type(value) is not int or value not in (0, 1):
            raise ValueError('invalid first-factor bit pin')
    plan = carries.make_plan(N, alpha, beta, max_input_bits=max_input_bits,
                            max_terms=64000000)
    common = dict(N=N, alpha=alpha, beta=beta,
                  x_pins=[[i, x_pins[i]] for i in sorted(x_pins)],
                  construction_caps=dict(max_input_bits=max_input_bits,
                                         max_window_terms=max_window_terms))
    if plan['status'] != 'ready':
        return dict(common, status='resource_limit', reason=plan['reason'])
    L, b, M, C = plan['columns'], plan['carry_bits'], plan['coefficient_modulus'], plan['carry_max']
    # An exact occurrence preflight: a column term appears in each window
    # starting from max(0, column-b) through column.
    occurrences = sum(min(i+j, b)+1 for i in range(alpha) for j in range(beta))
    constants = sum(bool((N >> k) & ((1 << (b+1))-1)) for k in range(L))
    planned_terms = occurrences+constants
    common.update(columns=L, carry_bits=b, carry_max=C, coefficient_modulus=M,
                  planned_window_terms=planned_terms,
                  construction_work=dict(preflight_partial_product_visits=alpha*beta,
                                         preflight_columns=L,
                                         generated_partial_occurrences=0,
                                         generated_constant_terms=0,
                                         generated_terms=0))
    if planned_terms > max_window_terms:
        return dict(common, status='resource_limit', reason='window_terms')
    windows = []
    for k in range(L):
        terms = []
        constant = (N >> k) & (M-1)
        if constant:
            terms.append((0, constant))
            common['construction_work']['generated_constant_terms'] += 1
        for j in range(b+1):
            column = k+j
            for i in range(max(0, column-beta+1), min(alpha-1, column)+1):
                y = column-i
                terms.append(((1 << i) | (1 << (alpha+y)), (-(1 << j)) % M))
                common['construction_work']['generated_partial_occurrences'] += 1
        poly = normalize(terms, M)
        assert len(poly) == len(terms)
        windows.append(dict(column=k, upper=0 if k == 0 else C, terms=poly))
    common['construction_work']['generated_terms'] = sum(len(w['terms']) for w in windows)
    assert common['construction_work']['generated_terms'] == planned_terms
    pins = dict(plan['pins'])
    contradiction = any(i in pins and pins[i] != value for i, value in x_pins.items())
    pins.update(x_pins)
    return dict(common, status='ready', variables=L, windows=windows,
                pins=[[i, pins[i]] for i in sorted(pins)],
                pin_contradiction=contradiction,
                source_scope='Boolean operand bits; quadratic residues with interval tests')


def variable_order(description, name):
    if name not in ORDERS:
        raise ValueError('unknown public variable order')
    a, b = description['alpha'], description['beta']
    if name == 'first_factor_first':
        order = list(range(a+b))
    else:
        places = range(max(a, b))
        if name == 'high_interleaved':
            places = reversed(range(max(a, b)))
        order = [v for j in places for v in ([j] if j < a else [])+([a+j] if j < b else [])]
    pinned = dict(description['pins'])
    return [v for v in order if v not in pinned]


class Limit(Exception):
    pass


def count_windows(description, *, order='low_interleaved', **overrides):
    unknown = set(overrides)-set(DEFAULT_CAPS)
    if unknown:
        raise ValueError(f'unknown counting caps: {sorted(unknown)}')
    caps = dict(DEFAULT_CAPS, **overrides)
    for name, value in caps.items():
        integer(value, name)
    work = dict(term_visits=0, modular_coefficient_additions=0,
                canonical_sort_comparison_bound=0, predicate_dedup_inputs=0,
                restriction_calls=0, distinct_states=0, branches=0,
                stored_terms=0, peak_stored_bits=0, exact_key_lookups=0,
                trie_nodes=1, trie_bit_steps=0, trie_bit_work_bound=0,
                key_encoding_field_appends=0, key_encoding_bit_work_bound=0,
                peak_trie_index_bits_bound=0, maximum_encoded_key_bits=0,
                cache_hits=0, nonterminal_cache_hits=0,
                positive_nonterminal_cache_hits=0, positive_cache_hits=0,
                rejected_states=0, accepted_states=0, free_variable_steps=0,
                branch_states=0, count_additions=0, count_doublings=0,
                maximum_depth=0, metadata_hashed_terms=0)
    common = dict(order_name=order, caps=caps, work=work, states=[])
    if description.get('status') != 'ready':
        return dict(common, status='resource_limit', reason='description_unavailable')
    ordering = variable_order(description, order)
    common.update(order=ordering, source_sha256=digest(description))
    if len(ordering) > caps['max_depth']:
        return dict(common, status='resource_limit', reason='depth')
    if description['pin_contradiction']:
        return dict(common, status='complete', count=0, parity=0,
                    reason='inconsistent_public_pins', root=None)
    M, L = description['coefficient_modulus'], description['variables']
    # Fixed-alphabet binary trie: deterministic exact keys, with no assumed
    # average hash-table lookup cost. Each node has two children and a value.
    trie, records = [[None, None, None]], common['states']
    position_bits = max(1, L.bit_length())
    predicate_count_bits = max(1, (len(description['windows'])+1).bit_length())
    term_count_bits = max(1, (description['planned_window_terms']+1).bit_length())
    coefficient_bits = M.bit_length()

    def encode_key(position, state):
        code, length = 0, 0

        def append(value, width):
            nonlocal code, length
            assert 0 <= value < 1 << width
            code = (code << width) | value
            length += width
            work['key_encoding_field_appends'] += 1
            work['key_encoding_bit_work_bound'] += 2*length

        append(position, position_bits)
        append(0 if state is None else 1, 1)
        if state is not None:
            append(len(state), predicate_count_bits)
            for upper, poly in state:
                append(upper, coefficient_bits)
                append(len(poly), term_count_bits)
                for mask, coefficient in poly:
                    append(mask, L)
                    append(coefficient, coefficient_bits)
        work['maximum_encoded_key_bits'] = max(work['maximum_encoded_key_bits'], length)
        return code, length

    def lookup(code, length):
        node = 0
        for bit in range(length-1, -1, -1):
            work['trie_bit_steps'] += 1
            work['trie_bit_work_bound'] += length+1
            branch = (code >> bit) & 1
            child = trie[node][branch]
            if child is None:
                return None, (node, bit)
            node = child
        return trie[node][2], (node, -1)

    def insert(code, length, missing, index):
        node, start = missing
        for bit in range(start, -1, -1):
            work['trie_bit_steps'] += 1
            work['trie_bit_work_bound'] += length+1
            branch = (code >> bit) & 1
            assert trie[node][branch] is None
            trie[node][branch] = len(trie)
            trie.append([None, None, None])
            node = len(trie)-1
        assert trie[node][2] is None
        trie[node][2] = index
        work['trie_nodes'] = len(trie)
        # Every new trie node uses a bit from one retained key. Count fields
        # consume additional cap space, so this follows from the same cap.
        assert len(trie) <= work['peak_stored_bits']+1
        work['peak_trie_index_bits_bound'] = 3*len(trie)*(len(trie)+len(records)+1).bit_length()

    def visit():
        if work['term_visits'] >= caps['max_term_visits']:
            raise Limit('term_visits')
        work['term_visits'] += 1

    def canonical(predicates, assignments):
        result = set()
        for upper, poly in predicates:
            new = {}
            for mask, coefficient in poly:
                visit()
                alive = True
                for variable, value in assignments:
                    if (mask >> variable) & 1:
                        if value == 0:
                            alive = False
                            break
                        mask ^= 1 << variable
                if alive:
                    value = (new.get(mask, 0)+coefficient) % M
                    work['modular_coefficient_additions'] += 1
                    if value:
                        new[mask] = value
                    else:
                        new.pop(mask, None)
            if not any(new):
                if new.get(0, 0) > upper:
                    return None
                continue
            size = len(new)
            work['canonical_sort_comparison_bound'] += 4*size*(size+1).bit_length()
            result.add((upper, tuple(sorted(new.items()))))
            work['predicate_dedup_inputs'] += 1
        work['canonical_sort_comparison_bound'] += 4*len(result)*(len(result)+1).bit_length()
        return tuple(sorted(result))

    def restrict(state, variable, value):
        work['restriction_calls'] += 1
        return canonical(state, [(variable, value)])

    def solve(position, state):
        work['exact_key_lookups'] += 1
        code, key_bits = encode_key(position, state)
        found, missing = lookup(code, key_bits)
        if found is not None:
            index = found
            old = records[index]
            assert 'count' in old
            work['cache_hits'] += 1
            nonterminal = bool(state)
            work['nonterminal_cache_hits'] += int(nonterminal)
            work['positive_cache_hits'] += int(old['count'] > 0)
            work['positive_nonterminal_cache_hits'] += int(nonterminal and old['count'] > 0)
            return old['count'], index
        terms = 0 if state is None else sum(len(poly) for _, poly in state)
        # Complete injective key encoding plus the bounded assignment count.
        bits = key_bits+L+1
        if len(records) >= caps['max_states']:
            raise Limit('states')
        if work['stored_terms']+terms > caps['max_stored_terms']:
            raise Limit('stored_terms')
        if work['peak_stored_bits']+bits > caps['max_stored_bits']:
            raise Limit('stored_bits')
        index = len(records)
        record = dict(position=position, remaining=len(ordering)-position,
                      predicates=0 if state is None else len(state), terms=terms,
                      canonical_state_sha256=digest(state), logical_key_count_bits=bits)
        records.append(record)
        work['metadata_hashed_terms'] += terms
        work['stored_terms'] += terms
        work['peak_stored_bits'] += bits
        work['distinct_states'] += 1
        insert(code, key_bits, missing, index)
        work['maximum_depth'] = max(work['maximum_depth'], position)
        if state is None:
            count = 0
            record['kind'] = 'reject'
            work['rejected_states'] += 1
        elif not state:
            count = 1 << (len(ordering)-position)
            record['kind'] = 'free_cube'
            work['accepted_states'] += 1
        else:
            assert position < len(ordering), 'nonconstant predicate after all variables assigned'
            variable = ordering[position]
            occurs = False
            for _, poly in state:
                for mask, _ in poly:
                    visit()
                    occurs |= bool((mask >> variable) & 1)
            record['variable'] = variable
            if not occurs:
                if work['branches'] >= caps['max_branches']:
                    raise Limit('branches')
                work['branches'] += 1
                subtotal, child = solve(position+1, state)
                count = 2*subtotal
                record.update(kind='unused_variable', child=child)
                work['free_variable_steps'] += 1
                work['count_doublings'] += 1
            else:
                children, counts = [], []
                for value in (0, 1):
                    if work['branches'] >= caps['max_branches']:
                        raise Limit('branches')
                    work['branches'] += 1
                    child_count, child = solve(position+1, restrict(state, variable, value))
                    children.append(child)
                    counts.append(child_count)
                count = sum(counts)
                record.update(kind='branch', children=children)
                work['branch_states'] += 1
                work['count_additions'] += 1
        record['count'] = count
        return count, index

    try:
        initial = tuple((w['upper'], tuple(map(tuple, w['terms']))) for w in description['windows'])
        root_state = canonical(initial, description['pins'])
        count, root = solve(0, root_state)
        return dict(common, status='complete', count=count, parity=count % 2,
                    root=root, reason='exact_restriction_dag')
    except Limit as exc:
        return dict(common, status='resource_limit', reason=str(exc), root=None)


def literal_window_values(description, x, y):
    word = x | (y << description['alpha'])
    return [sum(coefficient for mask, coefficient in w['terms'] if mask & word == mask)
            % description['coefficient_modulus'] for w in description['windows']]


def literal_pairs(N, alpha, beta, pins):
    pairs, tests = [], 0
    for x in range((1 << (alpha-1))+1, 1 << alpha, 2):
        if any(((x >> bit) & 1) != value for bit, value in pins.items()):
            continue
        for y in range((1 << (beta-1))+1, 1 << beta, 2):
            tests += 1
            if x*y == N:
                pairs.append([x, y])
    return dict(pairs=pairs, count=len(pairs), operand_pair_tests=tests)


def divisor_baseline(N, alpha, beta, pins):
    pairs, divisions = [], 0
    for x in range((1 << (alpha-1))+1, 1 << alpha, 2):
        if any(((x >> bit) & 1) != value for bit, value in pins.items()):
            continue
        divisions += 1
        y, remainder = divmod(N, x)
        if remainder == 0 and y.bit_length() == beta and y % 2 and 1 < x < N and 1 < y < N:
            pairs.append([x, y])
    return dict(pairs=pairs, count=len(pairs), candidate_divisions=divisions,
                scope='Multiplication-specific first-factor enumeration; independent of window sharing.')


def all_small_pins(alpha):
    yield {}
    for size in (1, 2):
        for indices in combinations(range(alpha), size):
            for values in product((0, 1), repeat=size):
                yield dict(zip(indices, values))


def checks():
    model_records, full_pool_records, pin_records = [], [], []
    summary = dict(main_models=len(MODELS), main_runs=0, main_complete=0,
                   main_resource_limits=0, full_operand_assignments=0,
                   small_pin_maps=0, small_pin_counter_runs=0,
                   selected_pin_runs=0, literal_pair_tests=0,
                   positive_nonterminal_cache_hits=0, nonterminal_cache_hits=0,
                   main_distinct_states=0, main_branches=0)
    for N, alpha, beta in MODELS:
        desc = build_windows(N, alpha, beta)
        assert desc['status'] == 'ready'
        literal = literal_pairs(N, alpha, beta, {})
        baseline = divisor_baseline(N, alpha, beta, {})
        assert baseline['pairs'] == literal['pairs']
        summary['literal_pair_tests'] += literal['operand_pair_tests']
        runs = []
        for name in ORDERS:
            result = count_windows(desc, order=name)
            if result['status'] == 'complete':
                assert result['count'] == literal['count']
                summary['main_complete'] += 1
            else:
                assert 'count' not in result
                summary['main_resource_limits'] += 1
            summary['main_runs'] += 1
            for key in ('positive_nonterminal_cache_hits', 'nonterminal_cache_hits'):
                summary[key] += result['work'][key]
            summary['main_distinct_states'] += result['work']['distinct_states']
            summary['main_branches'] += result['work']['branches']
            runs.append(result)
        model_records.append(dict(description=desc, literal=literal, projected_baseline=baseline, runs=runs))
    for N, alpha, beta in MODELS[:5]:
        desc = build_windows(N, alpha, beta)
        pairs = []
        for x in range(1 << alpha):
            for y in range(1 << beta):
                values = literal_window_values(desc, x, y)
                windows_ok = values[0] == 0 and all(v <= desc['carry_max'] for v in values[1:])
                assert windows_ok == (x*y == N)
                summary['full_operand_assignments'] += 1
                if windows_ok:
                    pairs.append([x, y])
        full_pool_records.append(dict(N=N, alpha=alpha, beta=beta, count=len(pairs), pairs=pairs,
                                      assignments=1 << (alpha+beta),
                                      scope='All full operand strings, before oddness/top-bit pins.'))
        for pins in all_small_pins(alpha):
            summary['small_pin_maps'] += 1
            expected = literal_pairs(N, alpha, beta, pins)
            summary['literal_pair_tests'] += expected['operand_pair_tests']
            if not pins:
                continue  # Already acquired in the public main grid.
            built = build_windows(N, alpha, beta, x_pins=pins)
            result = count_windows(built)
            assert result['status'] == 'complete' and result['count'] == expected['count']
            summary['small_pin_counter_runs'] += 1
            pin_records.append(dict(description=built, literal=expected, result=result))
    selected = []
    for N, alpha, beta, pins in PIN_CONTROLS:
        desc = build_windows(N, alpha, beta, x_pins=pins)
        expected = literal_pairs(N, alpha, beta, pins)
        baseline = divisor_baseline(N, alpha, beta, pins)
        assert expected['pairs'] == baseline['pairs']
        summary['literal_pair_tests'] += expected['operand_pair_tests']
        runs = [count_windows(desc, order=name) for name in ORDERS]
        for result in runs:
            assert result['status'] != 'complete' or result['count'] == expected['count']
            assert result['status'] == 'complete' or 'count' not in result
        summary['selected_pin_runs'] += len(runs)
        selected.append(dict(description=desc, literal=expected, projected_baseline=baseline, runs=runs))
    resource_records = []
    for overrides in ({'max_input_bits': 0}, {'max_window_terms': 0}):
        result = build_windows(2491, 6, 6, **overrides)
        assert result['status'] == 'resource_limit'
        resource_records.append(dict(kind='construction', overrides=overrides, result=result))
    desc = build_windows(2491, 6, 6)
    for key in DEFAULT_CAPS:
        result = count_windows(desc, **{key: 0})
        assert result['status'] == 'resource_limit' and 'count' not in result
        resource_records.append(dict(kind='counting', overrides={key: 0}, result=result))
    malformed = []
    for kwargs in ({'x_pins': {0: 1, 1: 1, 2: 1}}, {'x_pins': {6: 0}}, {'x_pins': {1: 2}}):
        try:
            build_windows(2491, 6, 6, **kwargs)
        except ValueError as exc:
            malformed.append(str(exc))
        else:
            raise AssertionError('malformed pins admitted')
    summary.update(resource_caps=len(resource_records), malformed_controls=len(malformed))
    return dict(schema='carry-window-counter-v1', all_passed=True,
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                dependency_sha256=sha256(Path(carries.__file__).read_bytes()).hexdigest(),
                declared_models=MODELS, declared_orders=ORDERS,
                declared_pin_controls=[dict(N=N, alpha=a, beta=b, x_pins=[[i,v] for i,v in sorted(p.items())])
                                       for N,a,b,p in PIN_CONTROLS],
                counting_caps=DEFAULT_CAPS, selection_scope='Fixed grid and caps declared before runs; no cap rescue.',
                models=model_records, full_operand_checks=full_pool_records,
                all_small_pin_checks=pin_records, selected_pin_checks=selected,
                resource_records=resource_records, malformed_controls=malformed, summary=summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results')/'carry-window-checks.json')
    args = parser.parse_args()
    result = checks()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
