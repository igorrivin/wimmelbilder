#!/usr/bin/env python3
"""Normalize a finite XOR family of inverse rectangles without evaluating it.

An odd-index interval [l,h) denotes physical words 2*j+1. Every record
has a separate output-incidence bit vector. The complete expression is
constant_outputs XOR the retained records, componentwise in those outputs.

Only endpoint/product arithmetic and exact mask rewrites are performed:
no inverse, root, chart, dyadic expansion, or factor routine is called.
There is one simultaneous product tightening per local modulus width;
continuation of local arithmetic requires a strict width decrease.

The bit-work/payload counters are explicit logical proxies, not CPU or
Python allocator measurements. Dictionary key work is charged; Python's
hashing is not claimed to have adversarial worst-case comparison bounds.
"""

from collections import deque


DEFAULT_CAPS = {
    'max_word_bits': 8192,
    'max_input_bits': 16384,
    'max_outputs': 4096,
    'max_input_records': 100000,
    'max_input_intervals': 500000,
    'max_nodes': 100000,
    'max_events': 100000,
    'max_stored_intervals': 500000,
    'max_payload_bits': 268435456,
    'max_bit_work': 2000000000,
}

FIELDS = ('bits', 'N', 'incoming_indices', 'target_indices', 'outputs')


class ResourceLimit(Exception):
    pass


def _integer(value, label):
    if type(value) is not int:
        raise ValueError(label + ' must be an integer')


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps) - set(self.caps):
                raise ValueError('unknown caps')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(
            bit_work=0, max_integer_bits=0, input_records=0,
            input_intervals=0, nodes=0, events=0, stored_intervals=0,
            candidate_tests=0, duplicate_merges=0, lift_fusions=0,
            half_shifts=0, product_exclusions=0, tightenings=0,
            modulus_drops=0, constant_reductions=0, retained_nodes=0,
            max_live_nodes=0, max_pending_nodes=0, payload_bits=0,
            peak_payload_bits=0, inverse_calls=0, root_calls=0,
            chart_calls=0, dyadic_expansions=0,
        )

    def charge(self, label, amount=1):
        assert type(amount) is int and amount >= 0
        self.work[label] = self.work.get(label, 0) + amount
        self.work['bit_work'] += amount
        if self.work['bit_work'] > self.caps['max_bit_work']:
            raise ResourceLimit('max_bit_work')

    def op(self, *values, quadratic=False, label='arithmetic_bit_work'):
        width = max(1, *(abs(x).bit_length() for x in values))
        self.work['max_integer_bits'] = max(self.work['max_integer_bits'], width)
        self.charge(label, width*width if quadratic else width)

    def ceil_div(self, a, b):
        self.op(a, b, quadratic=True)
        return -((-a)//b)

    def reserve(self, bits):
        if self.work['payload_bits'] + bits > self.caps['max_payload_bits']:
            raise ResourceLimit('max_payload_bits')
        self.charge('payload_acquisition_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'],
                                              self.work['payload_bits'])

    def release(self, bits):
        self.work['payload_bits'] -= bits
        assert self.work['payload_bits'] >= 0


def _logical_bits(value):
    """Integer/string/container payload proxy; callers supply bounded objects."""
    if type(value) is bool:
        return 1
    if type(value) is int:
        return max(1, abs(value).bit_length()) + 1
    if isinstance(value, str):
        return 8*len(value) + 8
    if value is None:
        return 1
    if isinstance(value, (tuple, list)):
        return 16 + sum(_logical_bits(x) for x in value)
    if isinstance(value, dict):
        return 16 + sum(_logical_bits(k)+_logical_bits(v) for k, v in value.items())
    raise TypeError('unsupported certificate value')


class Normalizer:
    def __init__(self, records, output_count, caps):
        self.meter = Meter(caps)
        self.inputs = records
        self.output_count = output_count
        self.nodes, self.events, self.keys, self.done = [], [], [], []
        self.active = set()
        self.index = {}
        self.pending = deque()
        self.constant = 0
        self.stage = 'preflight'
        self.current = None
        self.processed_inputs = 0

    def _key_charge(self, key, label='index_key_bit_work'):
        bits, N, incoming, target = key
        width = max(1, bits.bit_length()) + max(1, N.bit_length()) + 32
        for mask in (incoming, target):
            for lo, hi in mask:
                width += max(1, lo.bit_length()) + max(1, hi.bit_length()) + 2
        self.meter.charge(label, width)

    def _lookup(self, key):
        self._key_charge(key)
        self.meter.charge('index_lookup_operations')
        return self.index.get(key)

    def _spec(self, bits, N, incoming, target, outputs, normalized=False):
        return (bits, N, incoming, target, outputs, normalized)

    def _same_spec(self, node_id, outputs=None, normalized=None):
        node = self.nodes[node_id]
        return self._spec(node['bits'], node['N'], node['incoming_indices'],
                          node['target_indices'],
                          node['outputs'] if outputs is None else outputs,
                          self.done[node_id] if normalized is None else normalized)

    def _commit(self, kind, parents, specs=(), delta=0, details=None):
        """Atomic semantic ledger replacement after all work/cap reservations."""
        meter = self.meter
        details = {} if details is None else details
        self.current = dict(kind=kind, parents=list(parents), details=details,
                            phase='commit_preflight')
        if len(self.events) >= meter.caps['max_events']:
            raise ResourceLimit('max_events')
        if len(self.nodes) + len(specs) > meter.caps['max_nodes']:
            raise ResourceLimit('max_nodes')
        intervals = sum(len(spec[2])+len(spec[3]) for spec in specs)
        if meter.work['stored_intervals'] + intervals > meter.caps['max_stored_intervals']:
            raise ResourceLimit('max_stored_intervals')
        child_ids = tuple(range(len(self.nodes), len(self.nodes)+len(specs)))
        payload = _logical_bits(details) + 512 + 8*len(kind)
        index_width = max(1, (len(self.nodes)+len(specs)).bit_length())
        payload += (len(parents)+len(specs)+1)*(index_width+32)
        for bits, N, incoming, target, outputs, normalized in specs:
            assert bits >= 1 and N % 2 and outputs > 0
            # Conservative full endpoint copies, plus node/key/queue metadata.
            payload += (2*(len(incoming)+len(target))*(bits+1)
                        + bits + self.output_count + 24*index_width + 768)
            meter.charge('node_preparation_bit_work', bits+self.output_count+32)
        for parent in parents:
            assert parent in self.active
            self._key_charge(self.keys[parent])
        meter.charge('certificate_scan_bit_work', _logical_bits(details)+64)
        meter.charge('output_vector_bit_work', max(1, self.output_count))
        meter.reserve(payload)
        # No metered operations occur between this point and a complete event.
        for parent in parents:
            self.active.remove(parent)
            key = self.keys[parent]
            if self.index.get(key) == parent:
                del self.index[key]
        for node_id, spec in zip(child_ids, specs):
            bits, N, incoming, target, outputs, normalized = spec
            node = dict(id=node_id, bits=bits, N=N, incoming_indices=incoming,
                        target_indices=target, outputs=outputs)
            self.nodes.append(node)
            self.keys.append((bits, N, incoming, target))
            self.done.append(normalized)
            self.active.add(node_id)
        self.constant ^= delta
        event = dict(id=len(self.events), kind=kind, parents=list(parents),
                     children=list(child_ids), constant_outputs_delta=delta,
                     children_normalized=[spec[5] for spec in specs], details=details)
        self.events.append(event)
        meter.work['nodes'] += len(specs)
        meter.work['events'] += 1
        meter.work['stored_intervals'] += intervals
        meter.work['max_live_nodes'] = max(meter.work['max_live_nodes'], len(self.active))
        self.current = None
        return child_ids

    def _enqueue(self, ids):
        self.current = dict(kind='queue_enqueue', children=list(ids),
                            pending_before=len(self.pending))
        self.meter.charge('queue_index_bit_work',
                          len(ids)*(max(1, len(self.nodes).bit_length())+1))
        self.pending.extend(ids)
        self.meter.work['max_pending_nodes'] = max(
            self.meter.work['max_pending_nodes'], len(self.pending))

    def _read_int(self, value, label):
        _integer(value, label)
        bits = max(1, abs(value).bit_length())
        if bits > self.meter.caps['max_input_bits']:
            raise ResourceLimit('max_input_bits')
        self.meter.op(value, label='input_integer_bit_work')

    def _input_mask(self, raw, bits):
        size = 1 << (bits-1)
        output = []
        previous = -1
        for interval in raw:
            if not isinstance(interval, (list, tuple)) or len(interval) != 2:
                raise ValueError('mask intervals must be endpoint pairs')
            lo, hi = interval
            self._read_int(lo, 'mask endpoint')
            self._read_int(hi, 'mask endpoint')
            self.meter.charge('input_mask_validation_bit_work', 4*(bits+1))
            if not 0 <= lo < hi <= size or lo <= previous:
                raise ValueError('masks must be sorted disjoint nonadjacent odd-index intervals')
            output.append((lo, hi))
            previous = hi
        return tuple(output)

    def _acquire_inputs(self):
        _integer(self.output_count, 'output_count')
        if self.output_count < 0:
            raise ValueError('output_count must be nonnegative')
        if self.output_count > self.meter.caps['max_outputs']:
            raise ResourceLimit('max_outputs')
        if not isinstance(self.inputs, (tuple, list)):
            raise ValueError('records must be a finite list')
        if len(self.inputs) > self.meter.caps['max_input_records']:
            raise ResourceLimit('max_input_records')
        total = 0
        for record in self.inputs:
            self.meter.charge('input_preflight_work')
            if not isinstance(record, dict) or len(record) != len(FIELDS) or set(record) != set(FIELDS):
                raise ValueError('record fields must be exactly '+','.join(FIELDS))
            for field in ('incoming_indices', 'target_indices'):
                if not isinstance(record[field], (list, tuple)):
                    raise ValueError('mask must be an interval list')
                total += len(record[field])
                if total > self.meter.caps['max_input_intervals']:
                    raise ResourceLimit('max_input_intervals')
        self.stage = 'input_acquisition'
        for input_index, record in enumerate(self.inputs):
            self.current = dict(kind='input', input_index=input_index)
            bits, N, outputs = record['bits'], record['N'], record['outputs']
            self._read_int(bits, 'bits')
            if bits < 1:
                raise ValueError('bits must be positive')
            if bits > self.meter.caps['max_word_bits']:
                raise ResourceLimit('max_word_bits')
            self._read_int(N, 'N')
            self._read_int(outputs, 'outputs')
            if N % 2 != 1:
                raise ValueError('N must be odd')
            if outputs <= 0 or outputs.bit_length() > self.output_count:
                raise ValueError('outputs must be a positive mask within output_count')
            pieces = len(record['incoming_indices'])+len(record['target_indices'])
            scratch = (pieces+1)*8*(bits+33)+self.output_count+128
            self.meter.reserve(scratch)
            try:
                self.meter.charge('input_width_bit_work', 2*(bits+1))
                incoming = self._input_mask(record['incoming_indices'], bits)
                target = self._input_mask(record['target_indices'], bits)
                self.meter.op(N, label='numerator_reduction_bit_work')
                N0 = N % (1 << bits)
                ids = self._commit('input', (),
                    (self._spec(bits, N0, incoming, target, outputs),),
                    details=dict(input_index=input_index, original_N=N))
                self._enqueue(ids)
                self.processed_inputs += 1
                self.meter.work['input_records'] += 1
                self.meter.work['input_intervals'] += pieces
            finally:
                self.meter.release(scratch)

    def _clip(self, mask, lower, upper, bits):
        result = []
        for lo, hi in mask:
            self.meter.charge('mask_clip_bit_work', 6*(bits+1))
            a, b = max(lo, lower), min(hi, upper)
            if a < b:
                result.append((a, b))
        return tuple(result)

    def _pushforward(self, mask, period, bits):
        """Exact parity of every fiber modulo an odd-index period."""
        meter = self.meter
        scratch = 64*(len(mask)+1)*(bits+33)
        meter.reserve(scratch)
        try:
            endpoints = []
            for lo, hi in mask:
                meter.op(lo, hi, period, quadratic=True, label='fiber_arithmetic_bit_work')
                copies, remainder = divmod(hi-lo, period)
                start = lo % period
                if copies % 2:
                    meter.charge('fiber_endpoint_bit_work', 2*(bits+1))
                    endpoints.extend((0, period))
                if remainder:
                    meter.charge('fiber_endpoint_bit_work', 4*(bits+1))
                    end = start+remainder
                    if end <= period:
                        endpoints.extend((start, end))
                    else:
                        endpoints.extend((start, period, 0, end-period))
            count = len(endpoints)
            meter.charge('endpoint_sort_bit_work', count*(count.bit_length()+1)*(bits+1))
            endpoints.sort()
            result = []
            active = False
            start = None
            i = 0
            while i < count:
                endpoint, parity = endpoints[i], 0
                while i < count and endpoints[i] == endpoint:
                    meter.charge('endpoint_sweep_bit_work', bits+1)
                    parity ^= 1
                    i += 1
                if parity:
                    if active:
                        result.append((start, endpoint))
                    else:
                        start = endpoint
                    active = not active
            assert not active
            return tuple(result)
        finally:
            meter.release(scratch)

    def _extrema(self, incoming, target, bits):
        self.meter.charge('endpoint_conversion_bit_work', 12*(bits+1))
        amin, amax = 2*incoming[0][0]+1, 2*incoming[-1][1]-1
        bmin, bmax = 2*target[0][0]+1, 2*target[-1][1]-1
        self.meter.op(amin, bmin, amax, bmax, quadratic=True)
        return amin, amax, bmin, bmax, amin*bmin, amax*bmax

    def _constant(self, node_id, kind, value, details=None):
        outputs = self.nodes[node_id]['outputs']
        self._commit(kind, (node_id,), delta=outputs if value else 0,
                     details=dict(details or {}, parity=value))
        self.meter.work['constant_reductions'] += 1
        return None

    def _normalize(self, node_id):
        meter = self.meter
        while True:
            node = self.nodes[node_id]
            if self.done[node_id]:
                return node_id
            bits, N = node['bits'], node['N']
            incoming, target = node['incoming_indices'], node['target_indices']
            outputs = node['outputs']
            self.stage = 'local_normalization'
            self.current = dict(kind='local_pass', parents=[node_id], bits=bits)
            scratch = 128*(2*bits+self.output_count+65) + 32*(len(incoming)+len(target)+1)*(bits+33)
            meter.reserve(scratch)
            try:
                meter.charge('width_acquisition_bit_work', 2*(bits+1))
                size, modulus = 1 << (bits-1), 1 << bits
                if not incoming or not target:
                    return self._constant(node_id, 'empty', 0)
                if incoming == ((0, size),) or target == ((0, size),):
                    other = target if incoming == ((0, size),) else incoming
                    cardinality = 0
                    for lo, hi in other:
                        meter.charge('mask_cardinality_bit_work', 2*(bits+1))
                        cardinality += hi-lo
                    return self._constant(node_id, 'full_image', cardinality % 2,
                                          dict(other_cardinality=cardinality))
                if bits >= 2:
                    half_index, half = size//2, modulus//2
                    shift_a = incoming[0][0] >= half_index
                    shift_b = target[0][0] >= half_index
                    meter.charge('half_position_bit_work', 4*(bits+1))
                    if shift_a or shift_b:
                        meter.charge('mask_shift_bit_work', 2*(len(incoming)+len(target))*(bits+1))
                        shifted_a = tuple((lo-half_index, hi-half_index) for lo, hi in incoming) if shift_a else incoming
                        shifted_b = tuple((lo-half_index, hi-half_index) for lo, hi in target) if shift_b else target
                        new_N = (N-half*(int(shift_a)+int(shift_b))) % modulus
                        node_id, = self._commit('half_shift', (node_id,),
                            (self._spec(bits, new_N, shifted_a, shifted_b, outputs),),
                            details=dict(incoming_shift=half if shift_a else 0,
                                         target_shift=half if shift_b else 0))
                        meter.work['half_shifts'] += 1
                        N, incoming, target = new_N, shifted_a, shifted_b
                self.current = dict(kind='product_acquisition', parents=[node_id],
                                    phase='range_extrema', bits=bits)
                amin, amax, bmin, bmax, minimum, maximum = self._extrema(incoming, target, bits)
                meter.op(minimum, maximum, N, modulus, quadratic=True)
                first = N + modulus*meter.ceil_div(minimum-N, modulus)
                evidence = dict(product_range=[minimum, maximum], first_target=first,
                                physical_extrema=[amin, amax, bmin, bmax])
                self.current = dict(kind='product_acquisition', parents=[node_id], details=evidence)
                if first > maximum:
                    meter.work['product_exclusions'] += 1
                    return self._constant(node_id, 'product_empty', 0, evidence)
                if minimum == maximum:
                    return self._constant(node_id, 'singleton', int(minimum % modulus == N), evidence)
                if first+modulus <= maximum:
                    retained, = self._commit('retain', (node_id,),
                        (self._spec(bits, N, incoming, target, outputs, True),),
                        details=dict(evidence, reason='multiple_possible_products'))
                    return retained

                # Exactly ONE simultaneous tightening at this width. Never
                # iterate it to an endpoint fixed point (which may be trial division).
                meter.op(first, amin, bmin, quadratic=True)
                lower_a = meter.ceil_div(first, bmax)
                upper_a = first//bmin + 1
                lower_b = meter.ceil_div(first, amax)
                upper_b = first//amin + 1
                cut_a, cut_b = (lower_a//2, upper_a//2), (lower_b//2, upper_b//2)
                clipped_a = self._clip(incoming, *cut_a, bits)
                clipped_b = self._clip(target, *cut_b, bits)
                node_id, = self._commit('tighten_once', (node_id,),
                    (self._spec(bits, N, clipped_a, clipped_b, outputs),),
                    details=dict(evidence, unique_target=first,
                                 incoming_physical_cut=[lower_a, upper_a],
                                 target_physical_cut=[lower_b, upper_b],
                                 incoming_index_cut=cut_a, target_index_cut=cut_b))
                meter.work['tightenings'] += 1
                incoming, target = clipped_a, clipped_b
                self.current = dict(kind='post_tightening_span', parents=[node_id],
                                    unique_target=first, bits=bits)
                if not incoming or not target:
                    return self._constant(node_id, 'empty', 0,
                                          dict(reason='after_unique_target_tightening', unique_target=first))
                amin, amax, bmin, bmax, minimum, maximum = self._extrema(incoming, target, bits)
                after = dict(unique_target=first, product_range=[minimum, maximum],
                             physical_extrema=[amin, amax, bmin, bmax])
                if not minimum <= first <= maximum:
                    meter.work['product_exclusions'] += 1
                    return self._constant(node_id, 'product_empty', 0, after)
                span = maximum-minimum
                meter.op(minimum, maximum, span)
                if span == 0:
                    return self._constant(node_id, 'singleton', int(minimum == first), after)
                new_bits = max(1, span.bit_length())
                if new_bits < bits:
                    meter.charge('width_acquisition_bit_work', 2*(new_bits+1))
                    period = 1 << (new_bits-1)
                    image_a = self._pushforward(incoming, period, bits)
                    image_b = self._pushforward(target, period, bits)
                    meter.op(first, label='numerator_reduction_bit_work')
                    new_N = first % (1 << new_bits)
                    node_id, = self._commit('modulus_drop', (node_id,),
                        (self._spec(new_bits, new_N, image_a, image_b, outputs),),
                        details=dict(after, span=span, new_bits=new_bits,
                                     incoming_diameter=amax-amin, target_diameter=bmax-bmin))
                    meter.work['modulus_drops'] += 1
                    continue
                retained, = self._commit('retain', (node_id,),
                    (self._spec(bits, N, incoming, target, outputs, True),),
                    details=dict(after, span=span, proposed_bits=new_bits,
                                 reason='no_strict_modulus_drop'))
                return retained
            finally:
                meter.release(scratch)

    def _install(self, node_id):
        """Deduplicate, then fuse only shared output incidences."""
        meter = self.meter
        self.stage = 'index_and_fusion'
        self.current = dict(kind='index_candidate', parents=[node_id])
        key = self.keys[node_id]
        old = self._lookup(key)
        if old is not None:
            meter.charge('output_vector_bit_work', max(1, self.output_count))
            combined = self.nodes[old]['outputs'] ^ self.nodes[node_id]['outputs']
            specs = (self._same_spec(node_id, combined, True),) if combined else ()
            children = self._commit('duplicate_merge', (old, node_id), specs,
                                    details=dict(output_xor=combined))
            meter.work['duplicate_merges'] += 1
            if not children:
                return
            node_id = children[0]
            key = self.keys[node_id]
            self.current = dict(kind='index_candidate', parents=[node_id],
                                phase='after_duplicate_merge')
        bits, N, incoming, target = key
        if bits >= 2:
            meter.charge('numerator_pair_bit_work', bits+1)
            complementary = (bits, N ^ (1 << (bits-1)), incoming, target)
            meter.work['candidate_tests'] += 1
            other = self._lookup(complementary)
            if other is not None:
                left_outputs = self.nodes[node_id]['outputs']
                right_outputs = self.nodes[other]['outputs']
                meter.charge('output_vector_bit_work', 3*max(1, self.output_count))
                common = left_outputs & right_outputs
                if common:
                    self.current = dict(kind='lift_fusion', parents=[node_id, other],
                                        common_outputs=common, phase='fiber_acquisition')
                    scratch = 128*(len(incoming)+len(target)+1)*(bits+33)+4*self.output_count+512
                    meter.reserve(scratch)
                    try:
                        period = 1 << (bits-2)
                        image_a = self._pushforward(incoming, period, bits)
                        image_b = self._pushforward(target, period, bits)
                        remainder_a, remainder_b = left_outputs ^ common, right_outputs ^ common
                        specs = []
                        if remainder_a:
                            specs.append(self._same_spec(node_id, remainder_a, True))
                        if remainder_b:
                            specs.append(self._same_spec(other, remainder_b, True))
                        specs.append(self._spec(bits-1, N % (1 << (bits-1)),
                                                image_a, image_b, common))
                        children = self._commit('lift_fusion', (node_id, other), tuple(specs),
                            details=dict(common_outputs=common,
                                         left_remaining_outputs=remainder_a,
                                         right_remaining_outputs=remainder_b,
                                         lower_child_position=len(specs)-1, index_period=period))
                        meter.work['lift_fusions'] += 1
                        self._enqueue(children)
                        return
                    finally:
                        meter.release(scratch)
        self._key_charge(key, 'index_insertion_bit_work')
        meter.charge('index_insertion_operations')
        self.index[key] = node_id

    def run(self):
        try:
            self._acquire_inputs()
            while self.pending:
                self.meter.charge('queue_index_bit_work', max(1, len(self.nodes).bit_length()))
                node_id = self.pending.popleft()
                if node_id not in self.active:
                    # Queue entries are normally consumed once; this remains
                    # an explicitly charged harmless stale-reference check.
                    self.meter.charge('stale_queue_checks')
                    continue
                normalized = self._normalize(node_id)
                if normalized is not None:
                    self._install(normalized)
            self.stage = 'output'
            count = len(self.active)
            self.current = dict(kind='output_materialization', active_count=count)
            index_width = max(1, len(self.nodes).bit_length())
            self.meter.charge('output_sort_bit_work', count*(count.bit_length()+1)*index_width)
            self.meter.reserve(count*(index_width+256)+self.output_count+128)
            ids = sorted(self.active)
            records = [{key:self.nodes[node_id][key] for key in FIELDS} for node_id in ids]
            self.meter.work['retained_nodes'] = count
            self.current = None
            return dict(status='complete', constant_outputs=self.constant, records=records,
                        record_node_ids=ids, certificate=dict(nodes=self.nodes, events=self.events),
                        output_count=self.output_count, caps=dict(self.meter.caps),
                        work=dict(self.meter.work),
                        scope='Exact parity-expression normalization; retained inverse queries are unevaluated.')
        except ResourceLimit as error:
            return dict(status='resource_limit', reason=str(error), stage=self.stage,
                        active_event=self.current, processed_input_records=self.processed_inputs,
                        pending_count=len(self.pending), active_node_count=len(self.active),
                        certificate=dict(nodes=self.nodes, events=self.events),
                        output_count=self.output_count, caps=dict(self.meter.caps),
                        work=dict(self.meter.work),
                        scope='Partial acquisition certificate only; no normalized expression answer.')


def normalize_residuals(records, output_count, caps=None):
    """Return a complete exact output-vector expression, or a resource exit.

    Each record has exactly bits,N,incoming_indices,target_indices,outputs.
    N is odd; masks are canonical sorted disjoint nonadjacent odd-index
    interval unions in [0,2**(bits-1)); outputs is a nonzero bit vector.
    Empty masks and an empty family are allowed. Invalid inputs raise
    ValueError. Caller-owned root terms and original lift metadata are not
    evaluated or modified. Every returned certificate event is an exact
    replacement of its active parents by its children plus its constant
    output-vector delta. No producer calls are made at module import.
    """
    return Normalizer(records, output_count, caps).run()
