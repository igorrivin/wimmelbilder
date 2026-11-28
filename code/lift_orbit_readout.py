#!/usr/bin/env python3
"""Exact sparse readout of the BASELINE structural inverse-grid menu.

The API acquires common active half-turn grids, root values, product-span
zeros and a downward output-vector rewrite.  A complete result is an exact
constant plus compact actual base-phase queries; only outputs marked by
determined_mask have known parity.  A resource exit supplies a committed
certificate prefix, never a final expression or parity answer.

No negation extension, new origin, dyadic decomposition, inverse enumeration,
factor test or numerical call is made at import.  Logical payload/work caps
are explicit proxies, not measured Python memory or elapsed time.  Input
objects remain caller-owned; all newly acquired tables and certificates are
charged.  The caller must retain its older root/constant obligations.
"""

from bisect import bisect_left


SCHEMA = 'lift-orbit-readout-v1'
FIELDS = {'bits', 'N', 'incoming_indices', 'target_indices', 'outputs'}
DEFAULT_CAPS = {
    'max_word_bits': 8192,
    'max_input_bits': 16384,
    'max_outputs': 4096,
    'max_input_records': 100000,
    'max_input_intervals': 500000,
    'max_cut_candidates': 2000000,
    'max_cells_per_level': 65536,
    'max_total_cells': 1000000,
    'max_rectangle_updates': 2000000,
    'max_orbits': 300000,
    'max_free_queries': 300000,
    'max_root_trials': 100000,
    'max_certificate_bits': 268435456,
    'max_payload_bits': 536870912,
    'max_bit_work': 1000000000000,
}


class ResourceLimit(Exception):
    pass


def _caps(changes):
    result = dict(DEFAULT_CAPS)
    if changes is not None:
        if (not isinstance(changes, dict) or len(changes) > len(result)
                or set(changes) - set(result)):
            raise ValueError('unknown cap keys')
        result.update(changes)
    if any(type(v) is not int or v < 0 for v in result.values()):
        raise ValueError('caps must be nonnegative integers')
    return result


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(
            bit_work=0, payload_bits=0, peak_payload_bits=0,
            certificate_bits=0, input_records=0, input_intervals=0,
            cut_candidates=0, grid_levels=0, grid_cells=0,
            root_levels=0, root_candidate_trials=0, root_square_products=0,
            compiled_inputs=0, rectangle_updates=0, coefficient_xors=0,
            classified_orbits=0, product_tests=0, classified_free_parameters=0,
            emitted_free_queries=0, generated_transfers=0, completed_levels=0,
            inverse_calls=0, factor_calls=0, dyadic_calls=0,
        )

    def charge(self, label, amount=1):
        assert type(amount) is int and amount >= 0
        self.work[label] = self.work.get(label, 0) + amount
        self.work['bit_work'] += amount
        if self.work['bit_work'] > self.caps['max_bit_work']:
            raise ResourceLimit('max_bit_work')

    def bounded(self, counter, amount, cap):
        assert type(amount) is int and amount >= 0
        if self.work[counter] + amount > self.caps[cap]:
            raise ResourceLimit(cap)

    def reserve(self, bits, certificate=False):
        assert type(bits) is int and bits >= 0
        if self.work['payload_bits'] + bits > self.caps['max_payload_bits']:
            raise ResourceLimit('max_payload_bits')
        if certificate and self.work['certificate_bits'] + bits > self.caps['max_certificate_bits']:
            raise ResourceLimit('max_certificate_bits')
        self.charge('payload_acquisition_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])
        if certificate:
            self.work['certificate_bits'] += bits

    def release(self, bits):
        self.work['payload_bits'] -= bits
        assert self.work['payload_bits'] >= 0

    def integer(self, value, label):
        if type(value) is not int:
            raise ValueError(label + ' must be an integer')
        width = max(1, value.bit_length())
        if width > self.caps['max_input_bits']:
            raise ResourceLimit('max_input_bits')
        self.charge('input_integer_bit_work', width)
        return width


class LiftOrbitReadout:
    def __init__(self, N, records, output_count, caps):
        self.caps = _caps(caps)
        self.meter = Meter(self.caps)
        self.N, self.inputs, self.q = N, records, output_count
        self.N_width, self.max_width = 1, 0
        self.stage, self.current = 'preflight', None
        self.parsed, self.parsed_payload = [], 0
        self.by_width, self.widths, self.descriptors = [], [], []
        self.levels, self.free_queries = [], []
        self.pending_transfers, self.pending_payload = [], 0
        self.constant, self.next_free_id = 0, 0
        self.index_width = max(1, *(self.caps[key].bit_length() for key in (
            'max_input_records', 'max_cut_candidates', 'max_total_cells',
            'max_orbits', 'max_free_queries')))

    def validate(self):
        meter = self.meter
        configuration_bits = sum(max(1, value.bit_length()) for value in self.caps.values())
        meter.reserve(32768 + configuration_bits, certificate=True)
        self.N_width = meter.integer(self.N, 'N')
        meter.integer(self.q, 'output_count')
        if self.N % 2 != 1 or self.q < 0:
            raise ValueError('odd N and nonnegative output_count required')
        if self.q > self.caps['max_outputs']:
            raise ResourceLimit('max_outputs')
        meter.reserve(self.N_width + max(1, self.q.bit_length()) + 512, certificate=True)
        if not isinstance(self.inputs, (list, tuple)):
            raise ValueError('a finite record sequence is required')
        if len(self.inputs) > self.caps['max_input_records']:
            raise ResourceLimit('max_input_records')
        self.stage = 'input_validation'
        for index, record in enumerate(self.inputs):
            self.current = dict(kind='input', input_id=index)
            meter.charge('input_record_work', 64)
            if not isinstance(record, dict) or len(record) != 5 or set(record) != FIELDS:
                raise ValueError('exact five-field records required')
            bits, value, outputs = record['bits'], record['N'], record['outputs']
            meter.integer(bits, 'bits')
            value_width = meter.integer(value, 'record N')
            meter.integer(outputs, 'outputs')
            if bits < 1 or value % 2 != 1 or outputs <= 0 or outputs.bit_length() > self.q:
                raise ValueError('invalid record width, numerator or output vector')
            if bits > self.caps['max_word_bits']:
                raise ResourceLimit('max_word_bits')
            scratch = 16 * (bits + self.N_width + value_width + self.q + 64)
            meter.reserve(scratch)
            meter.charge('phase_binding_bit_work', 12 * (bits + self.N_width + value_width + 1))
            mask = (1 << bits) - 1
            base, reduced = self.N & mask, value & mask
            if reduced == base:
                phase = 0
            elif bits >= 2 and reduced == (base ^ (1 << (bits - 1))):
                phase = 1
            else:
                raise ValueError('record numerator is not a coherent two-phase lift of N')
            del mask, base, reduced
            meter.release(scratch)
            for name in ('incoming_indices', 'target_indices'):
                intervals = record[name]
                if not isinstance(intervals, (list, tuple)):
                    raise ValueError('finite interval sequence required')
                if meter.work['input_intervals'] + len(intervals) > self.caps['max_input_intervals']:
                    raise ResourceLimit('max_input_intervals')
                previous = -1
                for pair in intervals:
                    if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                        raise ValueError('two interval endpoints required')
                    lo, hi = pair
                    meter.integer(lo, 'endpoint'); meter.integer(hi, 'endpoint')
                    meter.charge('input_mask_bit_work', 4 * (bits + 1))
                    if not (0 <= lo < hi and (hi - 1).bit_length() <= bits - 1 and previous < lo):
                        raise ValueError('canonical sorted disjoint nonadjacent odd-index masks required')
                    previous = hi
                    meter.work['input_intervals'] += 1
            payload = self.q + 8 * self.index_width + 512
            meter.reserve(payload)
            self.parsed_payload += payload
            # These two masks are borrowed immutable references, not endpoint copies.
            self.parsed.append(dict(id=index, bits=bits, phase=phase, outputs=outputs,
                                    incoming=record['incoming_indices'], target=record['target_indices']))
            self.max_width = max(self.max_width, bits)
            meter.work['input_records'] += 1
        amount = (self.max_width + 1) * 256 + len(self.parsed) * (self.index_width + 64)
        meter.reserve(amount, certificate=True)
        self.widths = [None] * self.max_width
        self.by_width = [[] for _ in range(self.max_width + 1)]
        meter.charge('input_width_index_bit_work', len(self.parsed) * (self.index_width + 64))
        for record in self.parsed:
            self.by_width[record['bits']].append(record['id'])

    def acquire_grids(self):
        meter = self.meter
        self.stage = 'grid_acquisition'
        previous = ()
        for bits in range(self.max_width, 0, -1):
            self.current = dict(kind='grid', bits=bits, operation='candidate_preflight')
            meter.charge('grid_plan_bit_work', (len(self.by_width[bits]) + 1) * (self.index_width + 64))
            count = 2 + len(previous) + sum(
                2 * (len(self.parsed[i]['incoming']) + len(self.parsed[i]['target']))
                for i in self.by_width[bits])
            candidates = count * (2 if bits >= 2 else 1)
            meter.bounded('cut_candidates', candidates, 'max_cut_candidates')
            scratch = 6 * candidates * (bits + 64) + 1024
            meter.reserve(scratch)
            meter.charge('cut_projection_bit_work', 8 * candidates * (bits + 1))
            period = 1 << (bits - 1)
            index_mask = period - 1
            raw = [0, period]
            raw.extend(x & index_mask for x in previous)
            for input_id in self.by_width[bits]:
                record = self.parsed[input_id]
                for name in ('incoming', 'target'):
                    for lo, hi in record[name]:
                        raw.extend((lo, hi))
            if bits >= 2:
                half = period // 2
                raw.extend([(x + half) & index_mask for x in raw])
            assert len(raw) == candidates
            meter.work['cut_candidates'] += candidates
            meter.charge('cut_sort_bit_work', candidates * max(1, candidates.bit_length()) * (bits + 1))
            raw.sort()
            cuts = []
            for endpoint in raw:
                if not cuts or cuts[-1] != endpoint:
                    cuts.append(endpoint)
            size = len(cuts) - 1
            meter.charge('grid_size_bit_work', 4 * (self.index_width + 1)**2)
            cells = size * size
            if cells > self.caps['max_cells_per_level']:
                raise ResourceLimit('max_cells_per_level')
            if meter.work['grid_cells'] + cells > self.caps['max_total_cells']:
                raise ResourceLimit('max_total_cells')
            assert cuts[0] == 0 and cuts[-1] == period
            if bits >= 2:
                assert size % 2 == 0
                r = size // 2
                assert all(cuts[i + r] == cuts[i] + half for i in range(r + 1))
            else:
                assert cuts == [0, 1]
            payload = len(cuts) * (bits + 64) + 1024
            meter.reserve(payload, certificate=True)
            self.widths[bits - 1] = dict(bits=bits, cuts=cuts, input_ids=self.by_width[bits],
                lower_ranges=None, roots_base=None, roots_other=None)
            meter.work['grid_cells'] += cells
            meter.work['grid_levels'] += 1
            previous = cuts
            del raw
            meter.release(scratch)
        for bits in range(2, self.max_width + 1):
            self.current = dict(kind='grid_links', bits=bits)
            width, lower = self.widths[bits - 1], self.widths[bits - 2]
            r = (len(width['cuts']) - 1) // 2
            meter.reserve(r * (2 * self.index_width + 64) + 256, certificate=True)
            ranges = []
            for i in range(r):
                ranges.append((self.locate(lower['cuts'], width['cuts'][i], bits),
                               self.locate(lower['cuts'], width['cuts'][i + 1], bits)))
            width['lower_ranges'] = ranges

    def locate(self, cuts, endpoint, bits):
        self.meter.charge('cut_lookup_bit_work', (bits + self.index_width + 1) *
                          (len(cuts).bit_length() + 1))
        index = bisect_left(cuts, endpoint)
        assert index < len(cuts) and cuts[index] == endpoint
        return index

    def acquire_roots(self):
        self.stage = 'root_acquisition'
        meter = self.meter
        previous = [1]
        for bits in range(1, self.max_width + 1):
            self.current = dict(kind='roots', bits=bits)
            scratch = 32 * (bits + self.N_width + 64)
            meter.reserve(scratch)
            meter.charge('root_modulus_bit_work', 8 * (bits + self.N_width + 1))
            modulus, half = 1 << bits, 1 << (bits - 1)
            mask = modulus - 1
            base = self.N & mask
            other = base ^ half
            if bits == 1:
                roots_base, roots_other = [1], []
            else:
                roots_base, roots_other = [], []
                meter.bounded('root_candidate_trials', 2 * len(previous), 'max_root_trials')
                for root_index, root in enumerate(previous):
                    self.current = dict(kind='roots', bits=bits, root_index=root_index)
                    # Both lifts have the same square modulo 2^bits, for bits>=2.
                    meter.charge('root_square_bit_work', (bits + 1)**2 + 8 * (bits + 1))
                    square = (root * root) & mask
                    meter.work['root_square_products'] += 1
                    assert square == base or square == other
                    chosen = roots_base if square == base else roots_other
                    chosen.extend((root, root + half))
                    meter.work['root_candidate_trials'] += 2
                meter.charge('root_sort_bit_work', 32 * (bits + 1))
                roots_base.sort(); roots_other.sort()
            assert len(roots_base) <= 4 and len(roots_other) <= 4
            self.current = dict(kind='roots', bits=bits, operation='commit_preflight')
            payload = (len(roots_base) + len(roots_other)) * (bits + 64) + 256
            meter.reserve(payload, certificate=True)
            self.widths[bits - 1]['roots_base'] = roots_base
            self.widths[bits - 1]['roots_other'] = roots_other
            meter.work['root_levels'] += 1
            previous = roots_base
            del modulus, half, mask, base, other
            meter.release(scratch)

    def compile_inputs(self):
        self.stage = 'input_compilation'
        meter = self.meter
        for record in self.parsed:
            self.current = dict(kind='compile_input', input_id=record['id'])
            pieces = len(record['incoming']) + len(record['target'])
            payload = pieces * (2 * self.index_width + 64) + self.q + 1024
            meter.reserve(payload, certificate=True)
            cuts = self.widths[record['bits'] - 1]['cuts']
            ranges = {}
            for name in ('incoming', 'target'):
                ranges[name] = [(self.locate(cuts, lo, record['bits']),
                                 self.locate(cuts, hi, record['bits']))
                                for lo, hi in record[name]]
            self.descriptors.append(dict(id=record['id'], bits=record['bits'],
                phase=record['phase'], outputs=record['outputs'],
                source_ranges=ranges['incoming'], target_ranges=ranges['target']))
            meter.work['compiled_inputs'] += 1
        self.parsed.clear()
        meter.release(self.parsed_payload)
        self.parsed_payload = 0

    def update_rectangle(self, table, stride, source, target, outputs):
        meter = self.meter
        meter.bounded('rectangle_updates', 1, 'max_rectangle_updates')
        meter.charge('rectangle_update_bit_work', 4 * (self.q + 1) + 16 * (self.index_width + 1))
        a, b = source
        c, d = target
        assert 0 <= a < b < stride and 0 <= c < d < stride
        table[a * stride + c] ^= outputs
        table[b * stride + c] ^= outputs
        table[a * stride + d] ^= outputs
        table[b * stride + d] ^= outputs
        meter.work['rectangle_updates'] += 1
        meter.work['coefficient_xors'] += 4

    def prefix_tables(self, tables, stride):
        meter = self.meter
        xors = 2 * (stride * stride + (stride - 1) * stride)
        meter.charge('coefficient_prefix_bit_work', xors * (self.q + 1) +
                     8 * stride * stride * (self.index_width + 1))
        for table in tables:
            for i in range(stride):
                running = 0
                for j in range(stride):
                    index = i * stride + j
                    running ^= table[index]
                    table[index] = running ^ table[index - stride] if i else running
            assert all(table[(stride - 1) * stride + j] == 0 for j in range(stride))
            assert all(table[i * stride + stride - 1] == 0 for i in range(stride))
        meter.work['coefficient_xors'] += xors

    def pair_coefficients(self, tables, stride, r, i, j):
        count = 8 if i == j else 16
        self.meter.charge('pair_coefficient_bit_work', count * (self.q + 1) +
                          8 * count * (self.index_width + 1))
        alpha = beta = 0
        pairs = ((i, j),) if i == j else ((i, j), (j, i))
        for first, second in pairs:
            for sa in (0, 1):
                for sb in (0, 1):
                    index = (first + sa * r) * stride + second + sb * r
                    for phase in (0, 1):
                        if phase ^ sa ^ sb:
                            beta ^= tables[phase][index]
                        else:
                            alpha ^= tables[phase][index]
        self.meter.work['coefficient_xors'] += count
        return alpha, beta

    def product_exclusions(self, bits, cuts, i, j, base, other, mask):
        self.meter.charge('product_span_bit_work', 2 * (bits + 1)**2 + 32 * (bits + 1))
        amin, amax = 2 * cuts[i] + 1, 2 * cuts[i + 1] - 1
        bmin, bmax = 2 * cuts[j] + 1, 2 * cuts[j + 1] - 1
        minimum, maximum = amin * bmin, amax * bmax
        # First target in the inclusive product span, using a power-of-two mask.
        zero_a = minimum + ((base - minimum) & mask) > maximum
        zero_b = minimum + ((other - minimum) & mask) > maximum
        self.meter.work['product_tests'] += 2
        return zero_a, zero_b

    def process_level(self, bits):
        meter = self.meter
        width = self.widths[bits - 1]
        cuts = width['cuts']
        size, stride = len(cuts) - 1, len(cuts)
        self.stage = 'level_overlay'
        self.current = dict(kind='level', bits=bits, operation='table_preflight')
        meter.reserve(2 * stride * stride * (self.q + 64) + 2048, certificate=True)
        scratch = 32 * (bits + self.N_width + self.q + self.index_width + 64)
        meter.reserve(scratch)
        tables = [[0] * (stride * stride), [0] * (stride * stride)]
        for input_id in width['input_ids']:
            descriptor = self.descriptors[input_id]
            for a, source in enumerate(descriptor['source_ranges']):
                for b, target in enumerate(descriptor['target_ranges']):
                    self.current = dict(kind='input_update', bits=bits, input_id=input_id,
                                        source_piece=a, target_piece=b)
                    self.update_rectangle(tables[descriptor['phase']], stride, source, target,
                                          descriptor['outputs'])
        incoming_count = len(self.pending_transfers)
        for index, (upper_bits, i, j, coefficient) in enumerate(self.pending_transfers):
            self.current = dict(kind='lower_update', bits=bits, transfer_index=index,
                                upper_bits=upper_bits, i=i, j=j)
            assert upper_bits == bits + 1
            lower_ranges = self.widths[upper_bits - 1]['lower_ranges']
            self.update_rectangle(tables[0], stride, lower_ranges[i], lower_ranges[j], coefficient)
        self.pending_transfers.clear()
        meter.release(self.pending_payload)
        self.pending_payload = 0
        self.current = dict(kind='level', bits=bits, operation='prefix_scan')
        self.prefix_tables(tables, stride)
        self.stage = 'orbit_classification'
        orbits, local_free, outgoing = [], [], []
        local_constant, local_next, outgoing_payload = 0, self.next_free_id, 0
        if bits == 1:
            assert cuts == [0, 1] and not any(tables[1])
            local_constant = tables[0][0]
        else:
            meter.charge('level_modulus_bit_work', 8 * (bits + self.N_width + 1))
            modulus = 1 << bits
            mask, half = modulus - 1, modulus // 2
            base = self.N & mask
            other = base ^ half
            r = size // 2
            for i in range(r):
                for j in range(i, r):
                    self.current = dict(kind='orbit', bits=bits, i=i, j=j)
                    meter.bounded('classified_orbits', 1, 'max_orbits')
                    meter.reserve(8 * (self.q + 1) +
                                  16 * (bits.bit_length() + self.index_width + 1) + 1024,
                                  certificate=True)
                    alpha, beta = self.pair_coefficients(tables, stride, r, i, j)
                    zero_a, zero_b = self.product_exclusions(bits, cuts, i, j, base, other, mask)
                    transfer = gamma = delta = 0
                    free_id, root_parities = None, None
                    if i == j:
                        meter.charge('diagonal_root_bit_work', 32 * (bits + 1) + 2 * (self.q + 1))
                        lo, hi = 2 * cuts[i] + 1, 2 * cuts[i + 1] - 1
                        p0 = sum(lo <= root <= hi for root in width['roots_base']) % 2
                        p1 = sum(lo <= root <= hi for root in width['roots_other']) % 2
                        assert not zero_a or p0 == 0
                        assert not zero_b or p1 == 0
                        delta = (alpha if p0 else 0) ^ (beta if p1 else 0)
                        local_constant ^= delta
                        root_parities = [p0, p1]
                        kind = 'diagonal'
                        meter.work['coefficient_xors'] += 2
                    elif zero_a and zero_b:
                        kind = 'both_zero'
                    elif zero_a:
                        kind, transfer = 'a_zero', beta
                    elif zero_b:
                        kind, transfer = 'b_zero', alpha
                    else:
                        kind, transfer, free_id = 'free', beta, local_next
                        local_next += 1
                        meter.work['classified_free_parameters'] += 1
                        meter.charge('free_coefficient_bit_work', self.q + 1)
                        gamma = alpha ^ beta
                        meter.work['coefficient_xors'] += 1
                        if gamma:
                            if len(self.free_queries) + len(local_free) >= self.caps['max_free_queries']:
                                raise ResourceLimit('max_free_queries')
                            meter.reserve(self.q + 8 * self.index_width + 512, certificate=True)
                            local_free.append(dict(bits=bits, i=i, j=j, outputs=gamma, free_id=free_id))
                            meter.work['emitted_free_queries'] += 1
                    if transfer:
                        payload = self.q + 8 * self.index_width + 256
                        meter.reserve(payload)
                        outgoing_payload += payload
                        outgoing.append((bits, i, j, transfer))
                        meter.work['generated_transfers'] += 1
                    orbits.append(dict(i=i, j=j, alpha=alpha, beta=beta,
                        excluded=[zero_a, zero_b], kind=kind, root_parities=root_parities,
                        constant_delta=delta, lower_outputs=transfer,
                        free_id=free_id, free_outputs=gamma))
                    meter.work['classified_orbits'] += 1
        level = dict(bits=bits, cell_count=size, stride=stride, coefficient_tables=tables,
                     incoming_transfer_count=incoming_count, orbits=orbits,
                     parameter_start=self.next_free_id, parameter_end=local_next,
                     constant_delta=local_constant, emitted_free_queries=local_free,
                     lower_transfer_count=len(outgoing))
        self.current = dict(kind='level', bits=bits, operation='commit')
        meter.charge('level_commit_bit_work', (len(local_free) + 1) * (self.index_width + 64) + self.q + 1)
        # Atomic semantic commit: no metered operation until all fields agree.
        self.constant ^= local_constant
        self.next_free_id = local_next
        self.free_queries.extend(local_free)
        self.pending_transfers, self.pending_payload = outgoing, outgoing_payload
        self.levels.append(level)
        meter.work['completed_levels'] += 1
        meter.work['coefficient_xors'] += 1
        meter.release(scratch)

    def finish(self):
        self.stage = 'output_readout'
        self.current = dict(kind='output', operation='witness_preflight')
        meter = self.meter
        meter.reserve(self.q * (self.index_width + 64) + 2048, certificate=True)
        witnesses = [None] * self.q
        unresolved = 0
        for query_id, query in enumerate(self.free_queries):
            self.current = dict(kind='output', operation='free_coefficient', query_id=query_id)
            coefficient = query['outputs']
            meter.charge('output_mask_bit_work', 3 * (self.q + 1))
            fresh = coefficient & ~unresolved
            unresolved |= coefficient
            while fresh:
                meter.charge('output_witness_bit_work', 4 * (self.q + self.index_width + 1))
                bit = fresh & -fresh
                witnesses[bit.bit_length() - 1] = query['free_id']
                fresh ^= bit
        meter.charge('output_materialization_bit_work', 8 * (self.q + 1) + 4096)
        full_mask = (1 << self.q) - 1
        determined = full_mask ^ unresolved
        values = self.constant & determined
        assert not self.pending_transfers
        self.stage, self.current = 'complete', None
        result = self.result('complete')
        result.update(free_queries=self.free_queries, constant_outputs=self.constant,
                      committed_free_parameters=self.next_free_id, determined_mask=determined,
                      values_on_determined_outputs=values, unresolved_mask=unresolved,
                      unresolved_witnesses=witnesses, all_outputs_determined=(unresolved == 0))
        return result

    def result(self, status, reason=None):
        return dict(schema=SCHEMA, status=status, reason=reason, N=self.N,
            output_count=self.q, max_width=self.max_width, caps=self.caps, work=self.meter.work,
            stage=self.stage, active_event=self.current,
            certificate=dict(widths=self.widths, inputs=self.descriptors, levels=self.levels),
            scope='Baseline structural menu only; compact free queries remain actual unevaluated inverse counts. Caller-owned roots/constants are separate.',
            payload_scope='Logical conservative reservations include newly acquired certificates and scratch, exclude caller-owned inputs and physical Python overhead; successful reservations for abandoned uncommitted work remain charged, while rejected reservations do not increase payload counters.',
            resource_scope='Only committed level certificates are returned on a resource exit; no final expression, determined mask or parity value is supplied.')

    def run(self):
        try:
            self.validate()
            self.acquire_grids()
            self.acquire_roots()
            self.compile_inputs()
            for bits in range(self.max_width, 0, -1):
                self.process_level(bits)
            return self.finish()
        except ResourceLimit as error:
            return self.result('resource_limit', str(error))


def readout_lift_orbits(N, records, output_count, caps=None):
    """Acquire the exact baseline-menu readout, or a capped certificate prefix.

    Compact free queries reference certificate.widths[bits-1].cuts and the
    single global N: entry(i,j,c) means c*K_(2**bits)(N;cell_i,cell_j), with
    lower-half i<j.  An emitted entry always has c!=0; structural free pairs
    with c==0 still have IDs in the per-level orbit certificate.  Flip the
    indicated unresolved_witnesses parameter and reconstruct upward to get
    a formal homogeneous witness, not a second actual inverse permutation.

    No expanded old-five-field record materialization is performed.  It
    requires a separately charged adapter if a later evaluator needs it.
    """
    return LiftOrbitReadout(N, records, output_count, caps).run()
