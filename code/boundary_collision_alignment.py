#!/usr/bin/env python3
"""Acquire every exact odd-unit alignment of two interval-union masks.

Indices j denote physical words 2*j+1 modulo 2**bits. Integer, not F2,
boundary coefficients are used. No mask points or unit group are enumerated.
One positive target boundary anchors O(r_A+r_B) candidate unit scales.
Access is in increasing numerical scale order, including the all-unit case.
Counters bound declared logical work/payload, not Python resident memory.
"""

DEFAULT_CAPS = {
    'max_word_bits': 8192,
    'max_input_bits': 16384,
    'max_input_intervals': 4096,
    'max_terms': 16384,
    'max_anchor_events': 16384,
    'max_candidates': 32768,
    'max_output_leaves': 32768,
    'max_payload_bits': 268435456,
    'max_bit_work': 10000000000000,
}
ORDER = 'increasing_scale'


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or len(caps) > len(self.caps) or set(caps) - set(self.caps):
                raise ValueError('unknown caps')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
                         input_intervals=0, terms=0, anchor_events=0, inversions=0,
                         raw_candidates=0, candidates=0, evaluations=0, accepted_leaves=0,
                         signed_term_evaluations=0, domain_points_enumerated=0)

    def guard(self, key, value):
        if value > self.caps[key]:
            raise ResourceLimit(key)

    def charge(self, label, amount):
        assert type(amount) is int and amount >= 0
        self.work[label] = self.work.get(label, 0) + amount
        self.work['bit_work'] += amount
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, amount):
        self.guard('max_payload_bits', self.work['payload_bits'] + amount)
        self.charge('payload_acquisition_bit_work', amount)
        self.work['payload_bits'] += amount
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])

    def release(self, amount):
        self.work['payload_bits'] -= amount
        assert self.work['payload_bits'] >= 0


def _integer(value, label, meter):
    if type(value) is not int:
        raise ValueError(label + ' must be an integer')
    width = max(1, value.bit_length())
    meter.guard('max_input_bits', width)
    meter.charge('input_integer_bit_work', width)


def _normalize_mask(raw, domain, bits, meter):
    if not isinstance(raw, (list, tuple)):
        raise ValueError('mask must be a list or tuple')
    meter.guard('max_input_intervals', meter.work['input_intervals'] + len(raw))
    scratch = (len(raw) + 1) * (2 * bits + 128)
    meter.reserve(scratch)
    pieces = []
    for item in raw:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError('an interval has two endpoints')
        lo, hi = item
        _integer(lo, 'lower endpoint', meter)
        _integer(hi, 'upper endpoint', meter)
        meter.charge('mask_validation_bit_work', 4 * bits)
        if not 0 <= lo <= hi <= domain:
            raise ValueError('interval outside the odd-index domain')
        meter.work['input_intervals'] += 1
        if lo < hi:
            pieces.append((lo, hi))
    meter.charge('mask_sort_bit_work', (len(pieces) + 1) * (len(pieces) + 1).bit_length() * 4 * bits)
    pieces.sort()
    result = []
    for lo, hi in pieces:
        meter.charge('mask_union_bit_work', 4 * bits)
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(hi, result[-1][1]))
        else:
            meter.reserve(2 * bits + 128)
            result.append((lo, hi))
    meter.release(scratch)
    return result


def _boundary(mask, domain, bits, meter):
    scratch = (2 * len(mask) + 1) * (bits + 128)
    meter.reserve(scratch)
    endpoints = []
    for lo, hi in mask:
        meter.charge('boundary_endpoint_bit_work', 4 * bits)
        endpoints.extend(((lo % domain, 1), (hi % domain, -1)))
    meter.charge('boundary_sort_bit_work', (len(endpoints) + 1) * (len(endpoints) + 1).bit_length() * 2 * bits)
    endpoints.sort()
    result = []
    i = 0
    while i < len(endpoints):
        x, weight = endpoints[i]
        i += 1
        while i < len(endpoints) and endpoints[i][0] == x:
            meter.charge('boundary_sum_bit_work', bits + (len(endpoints) + 1).bit_length())
            weight += endpoints[i][1]
            i += 1
        if weight:
            meter.reserve(bits + 128)
            result.append((x, weight))
    meter.release(scratch)
    return result


def _collision(alpha, beta, p, meter):
    """Signed inputs; return empty/all or a canonical nontrivial low-bit ball."""
    width = p + 1
    meter.charge('collision_arithmetic_bit_work', 16 * width * width)
    modulus = 1 << p
    alpha %= modulus
    beta %= modulus
    if not alpha:
        return dict(kind='all' if not beta else 'empty')
    d = (alpha & -alpha).bit_length() - 1
    if beta & ((1 << d) - 1):
        return dict(kind='empty')
    depth = p - d
    mod = 1 << depth
    inverse = pow(alpha >> d, -1, mod)
    meter.work['inversions'] += 1
    residue = ((beta >> d) * inverse) % mod
    return dict(kind='ball', depth=depth, residue=residue)


class Compiler:
    def __init__(self, caps=None):
        self.meter = Meter(caps)
        self.stage = 'input_validation'
        self.current = None
        self.certificate = dict(incoming_indices=None, target_indices=None,
                                cardinalities=None, boundaries=None, terms=[],
                                anchor=None, anchor_events=[], candidates=[], evaluations=[])

    def run(self, bits, incoming_indices, target_indices):
        m = self.meter
        m.reserve(4096)
        _integer(bits, 'bits', m)
        if bits < 1:
            raise ValueError('bits must be positive')
        m.guard('max_word_bits', bits)
        self.bits, self.p = bits, bits - 1
        # Reserve before width-sized modulus, products and inverse scratch.
        scratch = 64 * (bits + 1)
        m.reserve(scratch)
        domain = 1 << self.p
        A = _normalize_mask(incoming_indices, domain, bits, m)
        self.certificate['incoming_indices'] = A
        B = _normalize_mask(target_indices, domain, bits, m)
        self.certificate['target_indices'] = B
        m.charge('cardinality_bit_work', (len(A) + len(B) + 1) * 2 * bits)
        cardA, cardB = sum(hi - lo for lo, hi in A), sum(hi - lo for lo, hi in B)
        m.reserve(2 * bits + 128)
        self.certificate['cardinalities'] = [cardA, cardB]
        if cardA != cardB:
            m.release(scratch)
            return dict(scale_count=0, accepted_leaves=[], representative_scale=None,
                        rank_order=ORDER, bits=bits, reason_complete='unequal_cardinalities')
        if cardA == 0 or cardA == domain:
            m.guard('max_output_leaves', 1)
            m.reserve(3 * bits + 320)
            m.charge('output_bit_work', 4 * bits)
            leaf = dict(residue=0, depth=0, count=domain, start_rank=0)
            m.work['accepted_leaves'] = 1
            m.release(scratch)
            return dict(scale_count=domain, accepted_leaves=[leaf], representative_scale=1,
                        rank_order=ORDER, bits=bits, reason_complete='empty_or_full_masks')
        self.stage = 'signed_boundaries'
        DA, DB = _boundary(A, domain, bits, m), _boundary(B, domain, bits, m)
        self.certificate['boundaries'] = [DA, DB]
        terms = self.certificate['terms']
        for which, boundary in enumerate((DA, DB)):
            for point, weight in boundary:
                self.current = dict(boundary=which, point=point)
                m.guard('max_terms', len(terms) + 2)
                m.reserve(4 * bits + 384)
                m.charge('term_acquisition_bit_work', 8 * bits)
                if which == 0:
                    terms.extend(((-weight, (2 * point + 1) % domain, point),
                                  (weight, (2 * point + 1) % domain, (point + 1) % domain)))
                else:
                    terms.extend(((weight, 0, point), (-weight, 2 % domain, (point + 1) % domain)))
                m.work['terms'] += 2
        self.stage = 'anchor_acquisition'
        m.charge('anchor_selection_bit_work', (len(DB) + 1) * bits)
        anchor = next(point for point, weight in DB if weight == 1)
        self.certificate['anchor'] = anchor
        raw_candidates = []
        candidate_scratch = (len(terms) + 1) * (bits + 128)
        m.reserve(candidate_scratch)
        # Every zero coefficient group containing the anchored +1 term has a
        # negative summand. Constant negative DB terms cannot coincide with it.
        for i, (weight, slope, intercept) in enumerate(terms):
            m.charge('anchor_scan_bit_work', bits + 64)
            if weight >= 0:
                continue
            self.current = dict(term=i, anchor=anchor)
            m.guard('max_anchor_events', m.work['anchor_events'] + 1)
            m.reserve(4 * bits + 512)
            ball = _collision(slope, anchor - intercept, self.p, m)
            event = dict(term=i, **ball, residues=[])
            if ball['kind'] != 'empty':
                depth = ball.get('depth', 0)
                residue = ball.get('residue', 0)
                free = self.p - depth
                # Structurally slope is odd or 2; slope 0 is only the P=2
                # reduction of 2 and has at most two residues. No dense loop.
                if free > 1:
                    raise AssertionError('unexpected large anchored collision')
                number = 1 << free
                m.guard('max_candidates', m.work['raw_candidates'] + number)
                m.charge('candidate_emission_bit_work', number * 4 * bits)
                event['residues'] = [residue + (j << depth) for j in range(number)]
                raw_candidates.extend(event['residues'])
                m.work['raw_candidates'] += number
            self.certificate['anchor_events'].append(event)
            m.work['anchor_events'] += 1
        self.stage = 'candidate_deduplication'
        self.current = dict(raw_candidates=len(raw_candidates))
        m.charge('candidate_sort_bit_work', (len(raw_candidates) + 1) * (len(raw_candidates) + 1).bit_length() * 2 * bits)
        raw_candidates.sort()
        candidates = self.certificate['candidates']
        for value in raw_candidates:
            m.charge('candidate_compare_bit_work', bits)
            if not candidates or value != candidates[-1]:
                m.reserve(bits + 96)
                candidates.append(value)
                m.work['candidates'] += 1
        del raw_candidates
        m.release(candidate_scratch)
        self.stage = 'candidate_evaluation'
        term_scratch = (len(terms) + 1) * (2 * bits + 192)
        m.reserve(term_scratch)
        accepted = []
        for u in candidates:
            self.current = dict(parameter=u, evaluations_completed=m.work['evaluations'])
            m.charge('signed_evaluation_bit_work', len(terms) * 4 * bits * bits)
            values = [((a * u + b) % domain, weight) for weight, a, b in terms]
            m.work['signed_term_evaluations'] += len(terms)
            m.charge('signed_sort_bit_work', (len(terms) + 1) * (len(terms) + 1).bit_length() * 2 * bits)
            values.sort()
            nonzero, groups, cursor = 0, 0, 0
            while cursor < len(values):
                exponent, weight = values[cursor]
                cursor += 1
                while cursor < len(values) and values[cursor][0] == exponent:
                    m.charge('signed_group_bit_work', bits + (len(terms) + 1).bit_length())
                    weight += values[cursor][1]
                    cursor += 1
                groups += 1
                nonzero += bool(weight)
            del values
            m.reserve(bits + 384)
            self.certificate['evaluations'].append(dict(parameter=u, groups=groups,
                                                         nonzero_groups=nonzero, accepted=not nonzero))
            m.work['evaluations'] += 1
            if not nonzero:
                m.guard('max_output_leaves', len(accepted) + 1)
                m.reserve(3 * bits + 320)
                m.charge('accepted_count_bit_work', 4 * bits)
                accepted.append(dict(residue=u, depth=self.p, count=1, start_rank=len(accepted)))
                m.work['accepted_leaves'] += 1
        m.release(term_scratch)
        self.stage, self.current = 'output_materialization', dict(accepted_leaves=len(accepted))
        m.charge('output_bit_work', (len(accepted) + 1) * (bits + 64))
        representative = 2 * accepted[0]['residue'] + 1 if accepted else None
        m.release(scratch)
        return dict(scale_count=len(accepted), accepted_leaves=accepted, representative_scale=representative,
                    rank_order=ORDER, bits=bits, reason_complete='all_anchored_candidates_evaluated')


def align_masks(bits, incoming_indices, target_indices, caps=None):
    compiler = Compiler(caps)
    try:
        answer = compiler.run(bits, incoming_indices, target_indices)
        compiler.stage, compiler.current = 'complete', None
        return dict(status='complete', reason=None, stage='complete', active_event=None,
                    caps=compiler.meter.caps, work=compiler.meter.work,
                    certificate=compiler.certificate, **answer)
    except ResourceLimit as error:
        return dict(status='resource_limit', reason=str(error), stage=compiler.stage,
                    active_event=compiler.current, caps=compiler.meter.caps,
                    work=compiler.meter.work, certificate=compiler.certificate)


def _access(pool, value, unrank, caps=None):
    """Access a supplied completed producer result; no new alignment acquisition."""
    m = Meter(caps)
    stage = 'access_validation'
    try:
        if not isinstance(pool, dict) or pool.get('status') != 'complete' or pool.get('rank_order') != ORDER:
            raise ValueError('access requires a completed alignment pool')
        bits = pool['bits']
        _integer(bits, 'bits', m)
        if bits < 1:
            raise ValueError('bits must be positive')
        m.guard('max_word_bits', bits)
        m.reserve(16 * (bits + 1))
        _integer(value, 'rank' if unrank else 'scale', m)
        leaves, count = pool['accepted_leaves'], pool['scale_count']
        if not isinstance(leaves, (list, tuple)):
            raise ValueError('malformed pool leaves')
        _integer(count, 'scale count', m)
        if not 0 <= count <= 1 << (bits-1):
            raise ValueError('malformed pool count')
        m.guard('max_output_leaves', len(leaves))
        # Supplied result is immutable/shared; scan charges its validation/indexing.
        previous = 0
        last_residue = -1
        for leaf in leaves:
            m.charge('access_index_bit_work', 6 * bits + 128)
            if not isinstance(leaf, dict):
                raise ValueError('malformed pool leaf')
            for key in ('depth', 'residue', 'count', 'start_rank'):
                _integer(leaf.get(key), key, m)
            if not 0 <= leaf['depth'] <= bits-1:
                raise ValueError('malformed leaf depth')
            if leaf['start_rank'] != previous or leaf['count'] != 1 << (bits - 1 - leaf['depth']):
                raise ValueError('malformed completed pool index')
            if not 0 <= leaf['residue'] < (1 << leaf['depth']):
                raise ValueError('malformed low-bit leaf')
            if leaf['depth'] != bits-1 and not (len(leaves) == 1 and leaf['depth'] == 0):
                raise ValueError('expected full pool or singleton leaves')
            if leaf['residue'] <= last_residue:
                raise ValueError('singleton leaves must be strictly increasing')
            last_residue = leaf['residue']
            previous += leaf['count']
        if previous != count:
            raise ValueError('malformed pool count')
        stage = 'unrank' if unrank else 'rank'
        if unrank:
            if not 0 <= value < count:
                raise ValueError('rank outside the accepted pool')
            low, high = 0, len(leaves)
            while low < high:
                m.charge('access_search_bit_work', 3 * bits + 64)
                mid = (low + high) // 2
                if leaves[mid]['start_rank'] + leaves[mid]['count'] <= value:
                    low = mid + 1
                else:
                    high = mid
            leaf = leaves[low]
            m.charge('access_arithmetic_bit_work', 8 * bits)
            u = leaf['residue'] + ((value - leaf['start_rank']) << leaf['depth'])
            return dict(status='complete', scale=2 * u + 1, rank=value, work=m.work, caps=m.caps)
        if not 0 < value < (1 << bits) or value % 2 != 1:
            raise ValueError('scale must be a canonical odd unit')
        u = (value - 1) // 2
        for leaf in leaves:
            m.charge('access_membership_bit_work', 4 * bits)
            if u % (1 << leaf['depth']) == leaf['residue']:
                rank = leaf['start_rank'] + ((u - leaf['residue']) >> leaf['depth'])
                return dict(status='complete', member=True, rank=rank, scale=value, work=m.work, caps=m.caps)
        return dict(status='complete', member=False, rank=None, scale=value, work=m.work, caps=m.caps)
    except ResourceLimit as error:
        return dict(status='resource_limit', reason=str(error), stage=stage, work=m.work, caps=m.caps)


def rank_scale(pool, scale, caps=None):
    return _access(pool, scale, False, caps)


def unrank_scale(pool, rank, caps=None):
    return _access(pool, rank, True, caps)
