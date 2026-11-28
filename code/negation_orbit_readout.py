#!/usr/bin/env python3
"""Exact sparse readout of the baseline menu augmented by negation.

Immutable baseline validation, metering, overlays, product tests and output
handling are inherited explicitly. New grids close under reflection;
paired signed root towers and reflected pair-orbits supply the extension.
A complete result can still contain actual unevaluated inverse queries.
No numerical work occurs at import. Caller roots/constants remain separate.
"""

from lift_orbit_readout import (LiftOrbitReadout, ResourceLimit,
                                DEFAULT_CAPS as BASELINE_DEFAULT_CAPS)

BASELINE_SHA256 = '47fa9473e8e11a176f4a126e44de9f77bb5325d7493f7f81b415b9f0fa1830b6'
DEFAULT_CAPS = dict(BASELINE_DEFAULT_CAPS)
SCHEMA = 'negation-orbit-readout-v1'


class NegationOrbitReadout(LiftOrbitReadout):
    def __init__(self, N, records, output_count, caps):
        super().__init__(N, records, output_count, caps)
        self.meter.work.update(signed_root_levels=0, reflection_pair_merges=0,
                               reflected_root_pairs=0, opposite_exclusion_cases=0)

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
            candidates = count * (4 if bits >= 2 else 1)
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
                raw.extend([(-x) & index_mask for x in raw])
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
                assert all(cuts[r-i] == half-cuts[i] for i in range(r+1))
            else:
                assert cuts == [0, 1]
            payload = len(cuts) * (bits + 64) + 1024
            meter.reserve(payload, certificate=True)
            self.widths[bits - 1] = dict(bits=bits, cuts=cuts, input_ids=self.by_width[bits],
                lower_ranges=None, roots_base=None, roots_other=None,
                roots_negative_base=None, roots_negative_other=None)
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

    def acquire_roots(self):
        self.stage = 'root_acquisition'
        meter = self.meter
        previous = [[1], [1]]
        for bits in range(1, self.max_width + 1):
            self.current = dict(kind='roots', bits=bits, operation='width_preflight')
            scratch = 64 * (bits + self.N_width + 64)
            meter.reserve(scratch)
            meter.charge('root_modulus_bit_work', 16 * (bits + self.N_width + 1))
            modulus, half = 1 << bits, 1 << (bits - 1)
            mask = modulus - 1
            positive = self.N & mask
            negative = (-positive) & mask
            towers = []
            for sign_index, base in enumerate((positive, negative)):
                self.current = dict(kind='roots', bits=bits, sign=1 if sign_index == 0 else -1,
                                    operation='tower_preflight')
                other = base ^ half
                if bits == 1:
                    roots_base, roots_other = [1], []
                else:
                    roots_base, roots_other = [], []
                    meter.bounded('root_candidate_trials', 2 * len(previous[sign_index]), 'max_root_trials')
                    for root_index, root in enumerate(previous[sign_index]):
                        self.current = dict(kind='roots', bits=bits, sign=1 if sign_index == 0 else -1,
                                            root_index=root_index)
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
                towers.append((roots_base, roots_other))
                meter.work['signed_root_levels'] += 1
            self.current = dict(kind='roots', bits=bits, operation='commit_preflight')
            payload = sum(len(roots) for tower in towers for roots in tower) * (bits + 64) + 512
            meter.reserve(payload, certificate=True)
            width = self.widths[bits - 1]
            # One semantic commit for both signed towers at this width.
            width['roots_base'], width['roots_other'] = towers[0]
            width['roots_negative_base'], width['roots_negative_other'] = towers[1]
            meter.work['root_levels'] += 1
            previous = [towers[0][0], towers[1][0]]
            del modulus, half, mask, positive, negative, towers
            meter.release(scratch)

    def root_parities(self, width, i, reflected=False):
        bits, cuts = width['bits'], width['cuts']
        self.meter.charge('diagonal_root_bit_work', 32 * (bits + 1) + 2 * (self.q + 1))
        lo, hi = 2 * cuts[i] + 1, 2 * cuts[i + 1] - 1
        if reflected:
            # κ=H−1: phase N has root target H−N, phase N+H has −N.
            roots0, roots1 = width['roots_negative_other'], width['roots_negative_base']
        else:
            roots0, roots1 = width['roots_base'], width['roots_other']
        return [sum(lo <= root <= hi for root in roots0) % 2,
                sum(lo <= root <= hi for root in roots1) % 2]

    def process_level(self, bits):
        meter = self.meter
        width = self.widths[bits - 1]
        cuts = width['cuts']
        size, stride = len(cuts) - 1, len(cuts)
        self.stage = 'level_overlay'
        self.current = dict(kind='level', bits=bits, operation='table_preflight')
        meter.reserve(2 * stride * stride * (self.q + 64) + 2048, certificate=True)
        scratch = 64 * (bits + self.N_width + self.q + self.index_width + 64)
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
                    self.current = dict(kind='reflection_pair', bits=bits, i=i, j=j)
                    meter.charge('reflection_partner_bit_work', 8 * (self.index_width + 1))
                    partner = (r - 1 - j, r - 1 - i)
                    if i < j and partner < (i, j):
                        continue
                    members = [(i, j)] if i == j or partner == (i, j) else [(i, j), partner]
                    meter.bounded('classified_orbits', 1, 'max_orbits')
                    meter.reserve(16 * (self.q + 1) +
                                  32 * (bits.bit_length() + self.index_width + 1) + 2048,
                                  certificate=True)
                    coefficients, exclusions = [], []
                    alpha = beta = 0
                    for a, b in members:
                        ca, cb = self.pair_coefficients(tables, stride, r, a, b)
                        coefficients.append([ca, cb])
                        meter.charge('reflection_vector_bit_work', 2 * (self.q + 1))
                        alpha ^= ca
                        beta ^= cb
                        meter.work['coefficient_xors'] += 2
                        za, zb = self.product_exclusions(bits, cuts, a, b, base, other, mask)
                        exclusions.append([za, zb])
                    if len(members) == 2:
                        meter.work['reflection_pair_merges'] += 1
                    zero_a = any(flags[0] for flags in exclusions)
                    zero_b = any(flags[1] for flags in exclusions)
                    transfer = gamma = delta = 0
                    free_id, roots, compatibility, lower_zero = None, None, None, None
                    if i == j:
                        roots = self.root_parities(width, i)
                        if i == r-1-i:
                            compatibility = self.root_parities(width, i, reflected=True)
                            assert compatibility == roots
                        assert not zero_a or roots[0] == 0
                        assert not zero_b or roots[1] == 0
                        delta = (alpha if roots[0] else 0) ^ (beta if roots[1] else 0)
                        local_constant ^= delta
                        kind = 'diagonal'
                        meter.work['coefficient_xors'] += 2
                    elif partner == (i, j):
                        roots = self.root_parities(width, i, reflected=True)
                        assert not zero_a or roots[0] == 0
                        assert not zero_b or roots[1] == 0
                        delta = (alpha if roots[0] else 0) ^ (beta if roots[1] else 0)
                        local_constant ^= delta
                        kind = 'reflected_roots'
                        meter.work['reflected_root_pairs'] += 1
                        meter.work['coefficient_xors'] += 2
                    elif zero_a and zero_b:
                        kind = 'both_zero'
                        same_member = next((index for index, flags in enumerate(exclusions) if all(flags)), None)
                        if same_member is not None:
                            lower_zero = dict(kind='member_double_exclusion', member=same_member)
                        else:
                            meter.charge('opposite_exclusion_bit_work', 16 * (bits + 1))
                            diameter_sum = 2 * (cuts[i+1] - cuts[i] + cuts[j+1] - cuts[j] - 2)
                            assert 0 <= diameter_sum <= 2
                            lower_zero = dict(kind='opposite_exclusions', diameter_sum=diameter_sum)
                            meter.work['opposite_exclusion_cases'] += 1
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
                    orbits.append(dict(i=i, j=j, members=members,
                        coefficients_by_member=coefficients, alpha=alpha, beta=beta,
                        excluded_by_member=exclusions, excluded=[zero_a, zero_b],
                        kind=kind, root_parities=roots, diagonal_reflection_parities=compatibility,
                        lower_zero_certificate=lower_zero, constant_delta=delta, lower_outputs=transfer,
                        free_id=free_id, free_outputs=gamma))
                    meter.work['classified_orbits'] += 1
        level = dict(bits=bits, cell_count=size, stride=stride, coefficient_tables=tables,
                     incoming_transfer_count=incoming_count, orbits=orbits,
                     parameter_start=self.next_free_id, parameter_end=local_next,
                     constant_delta=local_constant, emitted_free_queries=local_free,
                     lower_transfer_count=len(outgoing))
        self.current = dict(kind='level', bits=bits, operation='commit')
        meter.charge('level_commit_bit_work', (len(local_free) + 1) * (self.index_width + 64) + self.q + 1)
        self.constant ^= local_constant
        self.next_free_id = local_next
        self.free_queries.extend(local_free)
        self.pending_transfers, self.pending_payload = outgoing, outgoing_payload
        self.levels.append(level)
        meter.work['completed_levels'] += 1
        meter.work['coefficient_xors'] += 1
        meter.release(scratch)

    def result(self, status, reason=None):
        result = super().result(status, reason)
        result.update(schema=SCHEMA, baseline_sha256=BASELINE_SHA256,
            scope='Baseline plus simultaneous negation and reflected-mask roots only; '
                  'compact free queries remain actual unevaluated inverse counts. '
                  'Caller-owned roots/constants are separate.')
        return result


def readout_negation_orbits(N, records, output_count, caps=None):
    """Acquire the exact augmented-menu readout, or a committed capped prefix.

    Each free query references its canonical lower-half cell pair in the
    shared width record. It is an actual base-phase query, with one formal
    parameter per unexcluded two-member reflection orbit. Unresolved output
    witnesses describe formal menu solutions, not alternative inverse maps.
    """
    return NegationOrbitReadout(N, records, output_count, caps).run()

