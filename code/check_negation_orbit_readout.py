#!/usr/bin/env python3
"""Declared independent controls for the negation-augmented inverse-grid menu.

The small oracle assembles original equations, never producer parameters.
Large controls replay certificates without literal inverse evaluation or a
dense matrix.  Importing this module performs no producer/helper calls.
"""

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import gc
import hashlib
import json
from pathlib import Path
import time

import check_lift_orbit_readout as baseline

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'negation-orbit-readout-declaration.json'
SOURCES = ('negation_orbit_readout.py', 'check_negation_orbit_readout.py',
           'lift_orbit_readout.py', 'check_lift_orbit_readout.py')
FROZEN_BASELINE = {
    'lift_orbit_readout.py': '47fa9473e8e11a176f4a126e44de9f77bb5325d7493f7f81b415b9f0fa1830b6',
    'check_lift_orbit_readout.py': '8e8af01ec4f79a27b327b109d983f3b6d9bb1fe6d62135ab45018c5e65f23767',
}
BASELINE_RESULTS = RESULTS / 'lift-orbit-readout-large-summary.json'
PROPOSED_SMALL = dict(single_widths=[1, 2, 3], mixed_seed=202611290121,
    mixed_cases=64, mixed_max_bits=6, matrix_max_columns=12000,
    max_wall_seconds=900, quarter_widths=[4, 5, 6, 7, 8],
    feedback_widths=[6, 7, 8], self_reflected_widths=[4, 5, 6])


def grid_at_width(inputs, bits, ledger):
    """Direct original-endpoint closure, independent of producer recurrence."""
    P = 1 << (bits - 1)
    cuts = {0, P}
    if bits > 1:
        cuts.add(P // 2)
    for item in inputs:
        if item['bits'] < bits:
            continue
        for name in ('incoming_indices', 'target_indices'):
            for pair in item[name]:
                for endpoint in pair:
                    x = endpoint % P
                    images = [x, (-x) % P]
                    if bits > 1:
                        images += [(x + P // 2) % P, (-x + P // 2) % P]
                    cuts.update(images)
                    ledger['independent_endpoint_images'] += len(images)
    return sorted(cuts)


def acquire_cuts(inputs, ledger):
    highest = max((item['bits'] for item in inputs), default=1)
    return {bits: grid_at_width(inputs, bits, ledger) for bits in range(1, highest + 1)}


class MatrixOracle(baseline.MatrixOracle):
    """Baseline original rows plus original negation/reflected-root rows.

Only generic linear algebra and the frozen original baseline-row assembler
are reused.  Reflection-closed grids and the new original rows are acquired
here without consulting the producer's orbit classifications.
"""

    def __init__(self, N, inputs, output_count, ledger, max_columns=12000):
        self.N, self.inputs, self.output_count, self.ledger = N, inputs, output_count, ledger
        self.grids = acquire_cuts(inputs, ledger)
        columns = sum((1 if bits == 1 else 2) * (len(cuts) - 1) ** 2
                      for bits, cuts in self.grids.items())
        if columns > max_columns:
            raise ValueError('independent small matrix column preflight')
        self.ids, self.variables = {}, []
        for bits, cuts in self.grids.items():
            for phase in range(1 if bits == 1 else 2):
                for i in range(len(cuts) - 1):
                    for j in range(len(cuts) - 1):
                        key = bits, phase, i, j
                        self.ids[key] = len(self.variables)
                        self.variables.append(key)
        self.rows, self.labels, self.basis = [], [], {}
        self._assemble()
        self.outputs = self._output_rows()
        self._eliminate()

    def _assemble(self):
        baseline.MatrixOracle._assemble(self)
        old_count = len(self.rows)
        for bits, cuts in self.grids.items():
            if bits == 1:
                continue
            cells = list(zip(cuts, cuts[1:]))
            P, M = 1 << (bits - 1), 1 << bits
            lookup = {cell: index for index, cell in enumerate(cells)}
            # Physical negation sends odd index j to P-1-j.
            negated = [lookup[(P-hi, P-lo)] for lo, hi in cells]
            for phase in range(2):
                for i in range(len(cells)):
                    for j in range(len(cells)):
                        self.add(self.bit(bits, phase, i, j) ^
                                 self.bit(bits, phase, negated[i], negated[j]),
                                 0, ('simultaneous_negation', bits, phase, i, j))
            # Supplied reflected-mask root rows for every lower-half cell,
            # including individually self-reflected cells and both phases.
            half_cut = P // 2
            for i, (lo, hi) in enumerate(cells):
                if hi > half_cut:
                    continue
                j = lookup[(half_cut-hi, half_cut-lo)]
                for phase in range(2):
                    numerator = (self.N + phase * P) % M
                    target = ((P - 1) * numerator) % M
                    roots = baseline.roots_by_lifting(target, bits, self.ledger)
                    rhs = sum(lo <= root // 2 < hi for root in roots) & 1
                    self.add(self.bit(bits, phase, i, j), rhs,
                             ('reflected_root', bits, phase, i, j))
        self.ledger['augmented_original_rows'] += len(self.rows) - old_count
        self.ledger['matrix_rows'] += len(self.rows) - old_count


def small_cases(spec):
    # This frozen generator supplies independently defined inputs, not any
    # old compiler outputs. Its old baseline-specific expectations are not
    # reused by this runner.
    yield from baseline.small_cases(spec)
    for bits in spec['quarter_widths']:
        P = 1 << (bits - 1)
        for N in (1, 3, 5, 7):
            yield ('quarter_root_family', bits, N), N, [
                baseline.record(bits, N, [[0, P//4]], [[P//4, P//2]], 1),
                baseline.record(bits, N+P, [[0, P//4]], [[P//4, P//2]], 2)], 2
    for bits in spec['feedback_widths']:
        H = 1 << (bits - 1)
        a, N = H//4 + 1, 7*H//4 + 1
        source, target = [[a//2, a//2+1]], [[0, 2]]
        yield ('opposite_exclusion_feedback', bits), N, [
            baseline.record(bits, N, source, target, 1),
            baseline.record(bits, N+H, source, target, 2),
            baseline.record(bits-1, N, source, target, 4)], 3
    for bits in spec['self_reflected_widths']:
        P = 1 << (bits - 1)
        lo, hi = P//4-1, P//4+1
        for N in (1, 3, 7, 9):
            yield ('self_reflected_cell', bits, N), N, [
                baseline.record(bits, N, [[lo, hi]], [[lo, hi]], 1),
                baseline.record(bits, N+P, [[lo, hi]], [[lo, hi]], 2)], 2


def check_opposite_lower_zero(bits, N, source, target, lower_cuts, ledger):
    """Verify the exceptional lower zero by original lower equations.

    At most two physical products are addressed; no domain is enumerated.
    The lower targets are transported with half-turns, then direct/reflected
    product exclusions certify every nonzero projection summand.
    """
    counts = [source[1]-source[0], target[1]-target[0]]
    assert min(counts) == 1 and max(counts) <= 2
    H = 1 << (bits-1)
    for i in range(source[0], source[1]):
        for j in range(target[0], target[1]):
            assert ((2*i+1)*(2*j+1)-N) % H != 0
            ledger['exceptional_endpoint_products'] += 1
    seen = set()
    for x in range(source[0], source[1]):
        for y in range(target[0], target[1]):
            i, j = bisect_right(lower_cuts, x)-1, bisect_right(lower_cuts, y)-1
            if (i, j) in seen:
                continue
            seen.add((i, j))
            A, B = list(lower_cuts[i:i+2]), list(lower_cuts[j:j+2])
            if bits-1 == 1:
                assert baseline.span_excluded(1, N, A, B, ledger)
                continue
            half_index = 1 << (bits-3)
            phase = 0
            for cell in (A, B):
                assert cell[1] <= half_index or cell[0] >= half_index
                if cell[0] >= half_index:
                    cell[0] -= half_index; cell[1] -= half_index
                    phase ^= 1
            numerator = N + phase*(H//2)
            mirroredA = [half_index-A[1], half_index-A[0]]
            mirroredB = [half_index-B[1], half_index-B[0]]
            direct = baseline.span_excluded(bits-1, numerator, A, B, ledger)
            reflected = baseline.span_excluded(bits-1, numerator, mirroredA, mirroredB, ledger)
            assert direct or reflected
            ledger['exceptional_lower_zeros'] += 1


def replay(N, inputs, output_count, result, ledger, *, small=False, matrix_max_columns=12000):
    """Replay the complete committed prefix, with independent small span tests."""
    assert result['schema'] == 'negation-orbit-readout-v1'
    assert result['baseline_sha256'] == FROZEN_BASELINE['lift_orbit_readout.py']
    assert result['N'] == N and result['output_count'] == output_count
    assert result['status'] in ('complete', 'resource_limit')
    for item in inputs:
        baseline.check_record(item, output_count, N)
    work, certificate = result['work'], result['certificate']
    widths, descriptors, levels = certificate['widths'], certificate['inputs'], certificate['levels']
    assert all(work[key] == 0 for key in ('inverse_calls', 'factor_calls', 'dyadic_calls'))
    assert work['completed_levels'] == len(levels)
    assert work['compiled_inputs'] == len(descriptors)
    highest = max((item['bits'] for item in inputs), default=0)
    assert result['max_width'] <= highest
    if widths:
        assert len(widths) == highest == result['max_width']
        assert work['input_records'] == len(inputs)
    committed = [width for width in widths if width is not None]
    assert work['grid_levels'] == len(committed)
    assert work['grid_cells'] == sum((len(width['cuts'])-1)**2 for width in committed)
    assert [width['bits'] for width in committed] == list(range(highest-len(committed)+1, highest+1))
    for width in committed:
        bits, cuts = width['bits'], grid_at_width(inputs, width['bits'], ledger)
        assert width['cuts'] == cuts
        assert width['input_ids'] == [i for i, item in enumerate(inputs) if item['bits'] == bits]
        if width['lower_ranges'] is not None:
            assert bits > 1 and widths[bits-2] is not None
            positions = {x: i for i, x in enumerate(widths[bits-2]['cuts'])}
            expected = [[positions[cuts[i]], positions[cuts[i+1]]]
                        for i in range((len(cuts)-1)//2)]
            assert [list(pair) for pair in width['lower_ranges']] == expected
        root_fields = [width[key] for key in ('roots_base', 'roots_other',
            'roots_negative_base', 'roots_negative_other')]
        assert all(row is None for row in root_fields) or all(row is not None for row in root_fields)
        ledger['replayed_grids'] += 1
    rooted = [width for width in committed if width['roots_base'] is not None]
    assert work['root_levels'] == len(rooted)
    assert 2*len(rooted) <= work['signed_root_levels'] <= 2*len(rooted)+2
    assert [width['bits'] for width in rooted] == list(range(1, len(rooted)+1))
    positive = baseline.independent_root_tower(N, len(rooted), ledger) if rooted else {}
    negative = baseline.independent_root_tower(-N, len(rooted), ledger) if rooted else {}
    for width in rooted:
        bits = width['bits']
        assert [width['roots_base'], width['roots_other']] == positive[bits]
        assert [width['roots_negative_base'], width['roots_negative_other']] == negative[bits]
        ledger['replayed_signed_root_levels'] += 1
    for i, descriptor in enumerate(descriptors):
        item, bits = inputs[i], inputs[i]['bits']
        positions = {x: j for j, x in enumerate(widths[bits-1]['cuts'])}
        actual = dict(descriptor)
        for name in ('source_ranges', 'target_ranges'):
            actual[name] = [list(pair) for pair in actual[name]]
        assert actual == dict(id=i, bits=bits,
            phase=int(item['N'] % (1 << bits) != N % (1 << bits)), outputs=item['outputs'],
            source_ranges=[[positions[x] for x in pair] for pair in item['incoming_indices']],
            target_ranges=[[positions[x] for x in pair] for pair in item['target_indices']])
        ledger['replayed_input_descriptors'] += 1
    assert [level['bits'] for level in levels] == list(range(highest, highest-len(levels), -1))
    pending, free_queries, constant, next_parameter = [], [], 0, 0
    for level in levels:
        bits = level['bits']
        width = widths[bits-1]
        cuts, size = width['cuts'], len(width['cuts'])-1
        assert level['cell_count'] == size and level['stride'] == size+1
        assert level['incoming_transfer_count'] == len(pending)
        source_records = [item for item in inputs if item['bits'] == bits] + pending
        tables = baseline.independently_overlay(source_records, bits, N, cuts, ledger)
        for phase in range(2):
            padded = [tables[phase][i*size+j] if i < size and j < size else 0
                      for i in range(size+1) for j in range(size+1)]
            assert level['coefficient_tables'][phase] == padded
        assert level['parameter_start'] == next_parameter
        expected_orbits, local_free, outgoing, local_constant = [], [], [], 0
        if bits == 1:
            assert cuts == [0, 1] and not any(tables[1])
            local_constant = tables[0][0]
        else:
            r, H = size//2, 1 << (bits-1)
            coefficients = defaultdict(lambda: [0, 0])
            # Gather original cells by half-turn/transpose first; reflection
            # is a second independent dictionary operation, not producer scan.
            for phase in range(2):
                for row in range(size):
                    for col in range(size):
                        key = tuple(sorted((row % r, col % r)))
                        kind = phase ^ (row//r) ^ (col//r)
                        coefficients[key][kind] ^= tables[phase][row*size+col]
                        ledger['replay_coefficient_classifications'] += 1
            for i in range(r):
                for j in range(i, r):
                    reflected = (r-1-j, r-1-i)
                    if i != j and reflected < (i, j):
                        continue
                    members = [(i, j)] if i == j or reflected == (i, j) else [(i, j), reflected]
                    by_member = [coefficients[pair] for pair in members]
                    alpha = beta = 0
                    for a, b in by_member:
                        alpha ^= a; beta ^= b
                    flags = [[baseline.span_excluded(bits, N+p*H, cuts[x:x+2], cuts[y:y+2], ledger)
                              for p in range(2)] for x, y in members]
                    excluded = [any(flag[p] for flag in flags) for p in range(2)]
                    source, target = cuts[i:i+2], cuts[j:j+2]
                    free_id, gamma, lower_outputs, delta, roots = None, 0, 0, 0, None
                    compatibility, lower_zero = None, None
                    if i == j or reflected == (i, j):
                        if i == j:
                            roots_for_phases, kind = positive[bits], 'diagonal'
                        else:
                            roots_for_phases, kind = [negative[bits][1], negative[bits][0]], 'reflected_roots'
                        roots = [sum(source[0] <= root//2 < source[1] for root in row) & 1
                                 for row in roots_for_phases]
                        if i == j and i == r-1-i:
                            compatibility = [sum(source[0] <= root//2 < source[1] for root in row) & 1
                                             for row in (negative[bits][1], negative[bits][0])]
                            assert compatibility == roots
                        assert all(not excluded[p] or roots[p] == 0 for p in range(2))
                        delta = (alpha if roots[0] else 0) ^ (beta if roots[1] else 0)
                        local_constant ^= delta
                    elif all(excluded):
                        kind = 'both_zero'
                        same_member = next((index for index, flag in enumerate(flags) if all(flag)), None)
                        if same_member is not None:
                            lower_zero = dict(kind='member_double_exclusion', member=same_member)
                        else:
                            diameter = 2*(source[1]-source[0]+target[1]-target[0]-2)
                            assert 0 <= diameter <= 2
                            lower_zero = dict(kind='opposite_exclusions', diameter_sum=diameter)
                            check_opposite_lower_zero(bits, N, source, target, widths[bits-2]['cuts'], ledger)
                    elif excluded[0]:
                        kind, lower_outputs = 'a_zero', beta
                    elif excluded[1]:
                        kind, lower_outputs = 'b_zero', alpha
                    else:
                        kind, lower_outputs, free_id, gamma = 'free', beta, next_parameter, alpha ^ beta
                        next_parameter += 1
                        if gamma:
                            local_free.append(dict(bits=bits, i=i, j=j, outputs=gamma, free_id=free_id))
                    if lower_outputs:
                        outgoing.append(baseline.record(bits-1, N, [list(source)], [list(target)], lower_outputs))
                    expected_orbits.append(dict(i=i, j=j, members=[list(pair) for pair in members],
                        coefficients_by_member=by_member, alpha=alpha, beta=beta,
                        excluded_by_member=flags, excluded=excluded, kind=kind, root_parities=roots,
                        diagonal_reflection_parities=compatibility, lower_zero_certificate=lower_zero,
                        constant_delta=delta, lower_outputs=lower_outputs, free_id=free_id, free_outputs=gamma))
        assert len(level['orbits']) == len(expected_orbits)
        for actual, expected in zip(level['orbits'], expected_orbits):
            normalized = dict(actual, members=[list(pair) for pair in actual['members']])
            assert normalized == expected
        assert level['parameter_end'] == next_parameter
        assert level['constant_delta'] == local_constant
        assert level['emitted_free_queries'] == local_free
        assert level['lower_transfer_count'] == len(outgoing)
        constant ^= local_constant
        free_queries.extend(local_free)
        pending = outgoing
        ledger['replayed_levels'] += 1
        ledger['replayed_orbits'] += len(expected_orbits)
    orbit_rows = [orbit for level in levels for orbit in level['orbits']]
    exact_completed_counters = dict(
        classified_orbits=len(orbit_rows),
        reflection_pair_merges=sum(len(orbit['members']) == 2 for orbit in orbit_rows),
        reflected_root_pairs=sum(orbit['kind'] == 'reflected_roots' for orbit in orbit_rows),
        opposite_exclusion_cases=sum(orbit['lower_zero_certificate'] is not None and
            orbit['lower_zero_certificate']['kind'] == 'opposite_exclusions' for orbit in orbit_rows),
        classified_free_parameters=next_parameter,
        emitted_free_queries=len(free_queries))
    for key, completed_count in exact_completed_counters.items():
        assert work[key] >= completed_count
    answer_fields = ('free_queries', 'constant_outputs', 'committed_free_parameters',
        'determined_mask', 'values_on_determined_outputs', 'unresolved_mask',
        'unresolved_witnesses', 'all_outputs_determined')
    if result['status'] != 'complete':
        assert not any(key in result for key in answer_fields)
        assert result['reason'] in result['caps'] and result['stage'] != 'complete'
        ledger['resource_prefixes_audited'] += 1
        return None
    assert result['stage'] == 'complete' and result['active_event'] is None
    assert work['signed_root_levels'] == 2*highest
    for key, completed_count in exact_completed_counters.items():
        assert work[key] == completed_count
    assert len(levels) == highest and not pending
    assert result['free_queries'] == free_queries and result['constant_outputs'] == constant
    assert result['committed_free_parameters'] == next_parameter
    unresolved, witnesses = 0, [None]*output_count
    for query in free_queries:
        for output in range(output_count):
            if (query['outputs'] >> output) & 1:
                if witnesses[output] is None:
                    witnesses[output] = query['free_id']
                unresolved |= 1 << output
    determined = ((1 << output_count)-1) ^ unresolved
    assert result['unresolved_mask'] == unresolved and result['determined_mask'] == determined
    assert result['values_on_determined_outputs'] == constant & determined
    assert result['unresolved_witnesses'] == witnesses
    assert result['all_outputs_determined'] == (unresolved == 0)
    if small:
        oracle = MatrixOracle(N, inputs, output_count, ledger, max_columns=matrix_max_columns)
        formal = oracle.answers()
        assert formal['dimension'] == next_parameter
        assert formal['determined_outputs'] == determined and formal['values'] == constant & determined
        coordinates = [oracle.bit(level['bits'], 0, orbit['i'], orbit['j'])
                       for level in levels for orbit in level['orbits'] if orbit['kind'] == 'free']
        quotient_basis = {}
        for coordinate in coordinates:
            remainder, _, _ = oracle.reduce(coordinate)
            while remainder:
                pivot = remainder.bit_length()-1
                if pivot not in quotient_basis:
                    quotient_basis[pivot] = remainder
                    break
                remainder ^= quotient_basis[pivot]
            assert remainder, 'free coordinates must be independent modulo original rows'
        assert len(quotient_basis) == formal['dimension']
        ledger['free_coordinate_bases_verified'] += 1
        actual = oracle.literal_assignment()
        literal_input = baseline.literal_expression(inputs, 0, ledger)
        assert sum(baseline.parity(query & actual) << i for i, query in enumerate(oracle.outputs)) == literal_input
        residual = [baseline.plain_free_query(N, query, widths) for query in free_queries]
        assert baseline.literal_expression(residual, constant, ledger) == literal_input
        for output, original in enumerate(oracle.outputs):
            expression = original
            for query in free_queries:
                if (query['outputs'] >> output) & 1:
                    expression ^= oracle.bit(query['bits'], 0, query['i'], query['j'])
            remainder, value, dual = oracle.reduce(expression)
            assert remainder == 0 and value == ((constant >> output) & 1)
            oracle.verify_dual(expression, value, dual)
            if witnesses[output] is not None:
                toggle = oracle.parameter_toggle(coordinates, witnesses[output])
                assert baseline.parity(original & toggle) == 1
        ledger['small_span_comparisons'] += 1
    ledger['complete_readouts_audited'] += 1
    return dict(determined_mask=determined, unresolved_mask=unresolved,
                committed_free_parameters=next_parameter, free_queries=len(free_queries))


def declaration_design():
    """Metadata only. No declaration is written and no numerical call occurs."""
    from negation_orbit_readout import DEFAULT_CAPS
    for name, expected in FROZEN_BASELINE.items():
        assert baseline.binding(ROOT/'code'/name)['sha256'] == expected
    old_declaration = json.loads((RESULTS/'lift-orbit-readout-declaration.json').read_text())
    old_summary = json.loads(BASELINE_RESULTS.read_text())
    assert old_summary['all_audited']
    pairs = []
    for old in old_declaration['large_pairs']:
        label = old['label']+'-pregrid'
        before, = [row for row in old_summary['runs'] if row['label'] == label]
        pairs.append(dict(label=old['label'], input_bits=old['input_bits'],
            pregrid_binding=old['pregrid_binding'], return_archive=old['return_archive'],
            output_names=old['output_names'], baseline=dict(
                status=before['status'], whole_prefix_determined_mask=before['whole_prefix_determined_mask'],
                whole_prefix_values_on_determined=before['whole_prefix_values_on_determined'],
                source_summary=baseline.binding(BASELINE_RESULTS))))
    assert [pair['label'] for pair in pairs] == ['saved-2048', 'saved-4096']
    controls = old_declaration['caps']['controls']
    large = dict(DEFAULT_CAPS, max_total_cells=80000000, max_cells_per_level=1048576,
        max_certificate_bits=48000000000, max_payload_bits=64000000000,
        max_bit_work=4*10**17, max_orbits=12000000, max_free_queries=12000000,
        max_cut_candidates=16000000, max_rectangle_updates=80000000,
        max_root_trials=200000)
    return dict(schema='negation-orbit-readout-declaration-v1',
        sources={name: baseline.binding(ROOT/'code'/name) for name in SOURCES},
        frozen_baseline_hashes=FROZEN_BASELINE,
        baseline_declaration=baseline.binding(RESULTS/'lift-orbit-readout-declaration.json'),
        baseline_summary=baseline.binding(BASELINE_RESULTS), large_pairs=pairs,
        small=PROPOSED_SMALL,
        caps=dict(small=dict(DEFAULT_CAPS), controls=controls, large=large,
            extraction=old_declaration['caps']['extraction'],
            caller_roots=old_declaration['caps']['caller_roots'],
            caller_source_raw_bytes=old_declaration['caps']['caller_source_raw_bytes'],
            artifact_raw_bytes=16000000000, failure_capsule_bytes=4194304),
        policy=dict(large_order=[pair['label']+'-pregrid' for pair in pairs], retries=0,
            source_calls=0, external_root_evaluation=True, matrix_or_literal_large=False,
            geometric_budget='A priori fourfold envelope for reflection closure relative to the old large grid/orbit/update/certificate/payload/bit-work limits; signed root trial limit doubled. This is a changed menu with a declared geometric budget, not a same-budget benchmark.',
            failure='Producer/root caps retain their prefixes and continue to the next fixed case. Fatal checker/source/artifact failures retain bounded failure data and stop all remaining cases. No retuning or retry.',
            roots='Each case independently pays source loading, caller-root acquisition, replay and inherited constants. No caller-root work is reused from the baseline or other case.',
            archives='Frozen32MiB raw-byte chunks; JSON records may cross chunks. Full producer and caller-root results retained unless fixed artifact preflight caps.',
            baseline_comparison='Compare only jointly determined whole-query coordinates against the bound baseline. Empty intersection is explicitly vacuous.'),
        scope='Exact negation-augmented finite-menu readout. Small original-row matrices and literal inverses are independent oracles; large controls replay certificates and separately acquire caller roots, with no large literal inverses or dense matrix. A completed acquisition may retain unresolved arithmetic queries.')


def load_declaration(path):
    declaration = json.loads(Path(path).read_text())
    assert declaration['schema'] == 'negation-orbit-readout-declaration-v1'
    for binding in declaration['sources'].values():
        baseline.verify_binding(binding)
    for key in ('baseline_declaration', 'baseline_summary'):
        baseline.verify_binding(declaration[key])
    assert declaration == declaration_design()
    return declaration


def run_small(declaration, declaration_path, destination):
    from negation_orbit_readout import readout_negation_orbits
    destination = Path(destination)
    summary_path = destination/'negation-orbit-readout-small.json'
    artifacts = destination/'negation-orbit-readout-small-artifacts'
    if summary_path.exists() or artifacts.exists():
        raise FileExistsError('fresh small destination required before any producer call')
    destination.mkdir(parents=True, exist_ok=True)
    artifacts.mkdir()
    ledger, outcomes, retained = Counter(), [], []
    started, calls = time.perf_counter(), 0
    regular_calls = cap_calls = complete = resources = 0

    def one(label, N, inputs, q, caps, is_cap=False):
        nonlocal calls, regular_calls, cap_calls, complete, resources
        result = None
        try:
            if time.perf_counter()-started > declaration['small']['max_wall_seconds']:
                raise TimeoutError('declared between-call small wall budget')
            calls += 1
            regular_calls += int(not is_cap)
            cap_calls += int(is_cap)
            for item in inputs:
                baseline.check_record(item, q, N)
            result = readout_negation_orbits(N, inputs, q, caps=caps)
            verified = replay(N, inputs, q, result, ledger, small=True,
                             matrix_max_columns=declaration['small']['matrix_max_columns'])
            if not is_cap:
                assert result['status'] == 'complete'
            if label[0] == 'quarter_root_family':
                assert result['determined_mask'] == 3 and result['committed_free_parameters'] == 0
                assert result['values_on_determined_outputs'] == (3 if N % 8 == 7 else 0)
            if label[0] == 'opposite_exclusion_feedback':
                assert result['determined_mask'] == 7 and result['values_on_determined_outputs'] == 0
            complete += int(result['status'] == 'complete')
            resources += int(result['status'] == 'resource_limit')
            outcome = dict(label=label, input_sha256=baseline.digest(inputs),
                result_sha256=baseline.digest(result), status=result['status'], reason=result['reason'],
                stage=result['stage'], bit_work=result['work']['bit_work'], verified=verified)
            if is_cap or label[0] not in ('single', 'mixed'):
                seal = baseline.write_new_gzip(artifacts/('case-%05d.json.gz' % calls),
                    dict(label=label, N=N, inputs=inputs, output_count=q, result=result))
                outcome['artifact'] = seal
                retained.append(seal)
            outcomes.append(outcome)
        except Exception as error:
            failure = dict(label=label, N=N, inputs=inputs, output_count=q, result=result,
                error=repr(error), calls=calls, ledger=dict(ledger), outcomes=outcomes,
                declaration_binding=baseline.binding(declaration_path))
            baseline.write_new_gzip(artifacts/('failure-%05d.json.gz' % calls), failure)
            raise

    for label, N, inputs, q in small_cases(declaration['small']):
        one(label, N, inputs, q, declaration['caps']['small'])
    cap_records = [baseline.record(8, 3, [[0, 16]], [[16, 32]], 3),
        baseline.record(8, 131, [[0, 16]], [[16, 32]], 5),
        baseline.record(7, 3, [[3, 11]], [[20, 29]], 1)]
    for control in declaration['caps']['controls']:
        key, value = control['key'], control['value']
        one(('cap', key, value), 3, cap_records, 3,
            dict(declaration['caps']['small'], **{key: value}), is_cap=True)
    summary = dict(schema='negation-orbit-readout-small-v1', all_passed=True,
        calls=calls, regular_calls=regular_calls, cap_calls=cap_calls,
        complete_calls=complete, resource_exits=resources, seconds=time.perf_counter()-started,
        ledger=dict(ledger), outcomes=outcomes, retained_artifacts=retained,
        sources=declaration['sources'], declaration_binding=baseline.binding(declaration_path),
        caller_root_calls=0, reused_caller_root_scope='Unchanged frozen helper and its previous independent controls; fresh caller-root acquisitions will be paid and independently replayed in each declared large case.',
        scope=declaration['scope'])
    baseline.write_new_json(summary_path, summary)
    return summary


def run_large(declaration, declaration_path, destination):
    from negation_orbit_readout import readout_negation_orbits
    destination = Path(destination)
    summary_path = destination/'negation-orbit-readout-large-summary.json'
    progress_path = destination/'negation-orbit-readout-large-progress.json'
    planned = [destination/('negation-orbit-readout-'+label)
               for label in declaration['policy']['large_order']]
    if any(path.exists() for path in [summary_path, progress_path, *planned]):
        raise FileExistsError('fresh large destination required before any producer call')
    destination.mkdir(parents=True, exist_ok=True)
    summary = dict(schema='negation-orbit-readout-large-v1', sources=declaration['sources'],
        declaration_binding=baseline.binding(declaration_path), runs=[], producer_calls=0,
        literal_inverse_calls=0, dense_matrix_calls=0, external_root_calls=0,
        scope=declaration['scope'], policy=declaration['policy'])
    started = time.perf_counter()

    def one(pair, N, inputs, q, external, inherited, source_info, acquisition):
        label = pair['label']+'-pregrid'
        result = root_result = root_source = None
        audit, root_ledger = Counter(), Counter()
        one_started = stage_started = time.perf_counter()
        stage, input_hash = 'input_digest', None
        call_seconds = audit_seconds = root_seconds = 0
        try:
            input_hash, input_bytes = baseline.stream_digest(inputs, acquisition)
            stage, stage_started = 'producer', time.perf_counter()
            summary['producer_calls'] += 1
            result = readout_negation_orbits(N, inputs, q, caps=declaration['caps']['large'])
            call_seconds = time.perf_counter()-stage_started
            stage, stage_started = 'certificate_replay', time.perf_counter()
            verified = replay(N, inputs, q, result, audit, small=False)
            audit_seconds = time.perf_counter()-stage_started
            stage, stage_started = 'caller_root_source', time.perf_counter()
            root_started = stage_started
            terms, root_source = baseline.load_caller_root_terms(N, external,
                declaration['caps']['caller_source_raw_bytes'], root_ledger)
            if terms is not None:
                stage, stage_started = 'caller_root_readout', time.perf_counter()
                summary['external_root_calls'] += 1
                root_result = baseline.read_caller_roots(N, terms, declaration['caps']['caller_roots'])
                stage, stage_started = 'caller_root_replay', time.perf_counter()
                baseline.verify_caller_roots(N, terms, root_result, root_ledger, small=False)
                del terms
            root_seconds = time.perf_counter()-root_started
            full_mask = full_values = 0
            entry = dict(label=label, N=N, output_count=q, input_records=len(inputs),
                input_sha256=input_hash, input_json_bytes=input_bytes, source_info=source_info,
                external_obligations=external, inherited_residual_constant_outputs=inherited,
                result=result, verified=verified, audit_ledger=dict(audit),
                extraction_ledger=dict(acquisition), producer_seconds=call_seconds,
                audit_seconds=audit_seconds, caller_root_source=root_source,
                caller_root_result=root_result, caller_root_ledger=dict(root_ledger),
                caller_root_seconds=root_seconds, scope=declaration['scope'])
            if result['status'] == 'complete':
                entry['combined_residual_constant_outputs'] = inherited ^ result['constant_outputs']
                if root_result is not None:
                    full_mask = result['determined_mask'] & root_result['completed_output_mask']
                    full_values = (inherited ^ result['constant_outputs'] ^
                        root_source['source_constant_outputs'] ^
                        root_result['values_on_completed_outputs']) & full_mask
            previous = pair['baseline']
            shared = previous['whole_prefix_determined_mask'] & full_mask
            comparison = dict(baseline_status=previous['status'],
                baseline_mask=previous['whole_prefix_determined_mask'], current_mask=full_mask,
                intersection_mask=shared, baseline_values=previous['whole_prefix_values_on_determined'] & shared,
                current_values=full_values & shared,
                reason='Jointly determined values compared' if shared else 'Empty intersection; no comparison of unresolved values',
                scope='Changed finite menu and a priori geometric budget; this is not a same-budget benchmark.')
            comparison['agree'] = comparison['baseline_values'] == comparison['current_values']
            assert comparison['agree'], 'bound baseline and augmented readout disagree'
            entry.update(whole_prefix_determined_mask=full_mask,
                whole_prefix_values_on_determined=full_values, baseline_comparison=comparison,
                whole_prefix_scope='Only coordinates determined by the residual stage with every caller root and source constant acquired are reported.')
            stage, stage_started = 'artifact', time.perf_counter()
            artifact = baseline.write_chunked_artifact(
                destination/('negation-orbit-readout-'+label), entry,
                declaration['caps']['artifact_raw_bytes'])
            short = dict(label=label, status=result['status'], reason=result['reason'], stage=result['stage'],
                input_records=len(inputs), result=verified, work=result['work'], artifact=artifact,
                audit_ledger=dict(audit), extraction_ledger=dict(acquisition),
                producer_seconds=call_seconds, audit_seconds=audit_seconds,
                caller_root_status=root_result['status'] if root_result is not None else root_source['status'],
                caller_root_reason=root_result['reason'] if root_result is not None else root_source.get('reason'),
                caller_root_stage=root_result['stage'] if root_result is not None else 'source_acquisition',
                caller_root_work=root_result['work'] if root_result is not None else {},
                caller_root_ledger=dict(root_ledger), caller_root_seconds=root_seconds,
                whole_prefix_determined_mask=full_mask, whole_prefix_values_on_determined=full_values,
                baseline_comparison=comparison)
        except Exception as error:
            failure = dict(schema='negation-orbit-checker-failure-v1', label=label,
                status='checker_artifact_resource_limit' if isinstance(error, baseline.ArtifactLimit) else 'checker_failure',
                driver_stage=stage, source_info=source_info, input_sha256=input_hash,
                external_obligations=external, error=repr(error),
                producer_status=result.get('status') if result is not None else None,
                producer_work=result.get('work') if result is not None else None,
                producer_ledger_scope='Returned attempted-work ledger' if result is not None else 'No returned producer ledger; call count and elapsed time retained without an invented bit tally.',
                producer_active_event=result.get('active_event') if result is not None else None,
                caller_root_status=root_result.get('status') if root_result is not None else None,
                caller_root_work=root_result.get('work') if root_result is not None else None,
                caller_root_active_event=root_result.get('active_event') if root_result is not None else None,
                caller_root_source=root_source, caller_root_ledger=dict(root_ledger),
                audit_ledger=dict(audit), extraction_ledger=dict(acquisition),
                elapsed_seconds=time.perf_counter()-one_started,
                failed_stage_seconds=time.perf_counter()-stage_started,
                completed_stage_seconds=dict(producer=call_seconds, audit=audit_seconds, caller_roots=root_seconds),
                summary_at_failure=summary, answer_status='Unavailable; no failed-case whole-prefix answer exposed',
                unattempted_cases=declaration['policy']['large_order'][summary['producer_calls']:])
            if isinstance(error, baseline.ArtifactLimit):
                failure.update(archive_resource_work=error.work,
                    full_result_preservation='Fixed archive preflight capped. No full-dump retry or cap bypass; source bindings, paid work and serialization prefix retained.')
            else:
                try:
                    failure['full_artifact'] = baseline.write_chunked_artifact(
                        destination/('negation-orbit-readout-'+label+'-failure'),
                        dict(label=label, source_info=source_info, result=result,
                             caller_root_result=root_result, caller_root_source=root_source,
                             error=repr(error), audit_ledger=dict(audit)),
                        declaration['caps']['artifact_raw_bytes'])
                except baseline.ArtifactLimit as artifact_error:
                    failure.update(archive_resource_work=artifact_error.work,
                        full_result_preservation='One bounded failure archive attempt capped; no retry.')
            baseline.write_failure_capsule(destination/('negation-orbit-readout-'+label+'-failure.json'),
                failure, declaration['caps']['failure_capsule_bytes'])
            raise
        summary['runs'].append(short)
        progress_path.write_text(json.dumps(summary, sort_keys=True, indent=2)+'\n')
        print(json.dumps({key: short[key] for key in ('label', 'status', 'reason', 'producer_seconds')}), flush=True)

    for pair in declaration['large_pairs']:
        acquisition = Counter()
        stage, case_started = 'return_metadata', time.perf_counter()
        try:
            events = list(baseline.extract_archive_events(pair['return_archive'], acquisition,
                **declaration['caps']['extraction']))
            assert len(events) == 1
            returned = events[0][0]
            assert returned['status'] == 'complete'
            external = returned['external_obligations']
            assert external['output_names'] == pair['output_names']
            stage = 'external_binding'
            baseline.verify_binding(external['locator']['artifact'])
            acquisition['external_root_source_binding_bytes'] += external['locator']['artifact']['bytes']
            stage = 'pregrid_extraction'
            old = baseline.load_pregrid(pair['pregrid_binding'], acquisition)
            assert old['label'] == pair['label'] and old['result']['status'] == 'complete'
            N, q, records = old['N'], len(old['output_names']), old['result']['records']
            assert q == 4 and N.bit_length() == pair['input_bits']
            assert old['source_metadata']['unchanged_root_terms'] == external['unchanged_root_obligation_counts']
            assert old['source_metadata']['unchanged_constants'] == external['unchanged_source_constant_parities']
            inherited = old['result']['constant_outputs']
            del old, returned, events
            gc.collect()
            stage = 'pregrid_case'
            one(pair, N, records, q, external, inherited,
                dict(kind='frozen_pregrid', artifact=pair['pregrid_binding']), acquisition)
            del records
            gc.collect()
        except Exception as error:
            baseline.write_failure_capsule(destination/('negation-orbit-readout-'+pair['label']+'-phase-failure.json'),
                dict(schema='negation-orbit-phase-failure-v1', status='checker_phase_failure',
                    label=pair['label'], stage=stage, error=repr(error), input_bindings=pair,
                    extraction_ledger=dict(acquisition), summary_at_failure=summary,
                    elapsed_case_seconds=time.perf_counter()-case_started,
                    answer_status='Unavailable for failed case; completed prior artifacts retain their own status',
                    unattempted_cases=declaration['policy']['large_order'][summary['producer_calls']:]),
                declaration['caps']['failure_capsule_bytes'])
            raise
    assert [row['label'] for row in summary['runs']] == declaration['policy']['large_order']
    summary.update(all_audited=True, seconds=time.perf_counter()-started,
        complete_calls=sum(row['status'] == 'complete' for row in summary['runs']),
        resource_exits=sum(row['status'] == 'resource_limit' for row in summary['runs']))
    baseline.write_new_json(summary_path, summary)
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=('declare', 'small', 'large'))
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--declaration', type=Path, default=DECL)
    parser.add_argument('--destination', type=Path, default=RESULTS)
    args = parser.parse_args()
    # Shared artifact binding deliberately requires repository-local paths.
    args.declaration = args.declaration.resolve()
    args.destination = args.destination.resolve()
    args.declaration.relative_to(ROOT)
    args.destination.relative_to(ROOT)
    with baseline.json_digit_guard():
        if args.phase == 'declare':
            baseline.write_new_json(args.declaration, declaration_design())
            print(json.dumps(baseline.binding(args.declaration)), flush=True)
            return
        if not args.execute:
            raise SystemExit('Execution requires reviewed frozen declaration and --execute')
        declaration = load_declaration(args.declaration)
        if args.phase == 'small':
            summary = run_small(declaration, args.declaration, args.destination)
        else:
            small = json.loads((args.destination/'negation-orbit-readout-small.json').read_text())
            assert small['all_passed'] and small['declaration_binding'] == baseline.binding(args.declaration)
            summary = run_large(declaration, args.declaration, args.destination)
        print(json.dumps({key: summary[key] for key in ('schema', 'seconds')}), flush=True)


if __name__ == '__main__':
    main()

