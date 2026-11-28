#!/usr/bin/env python3
"""Exact two-phase endpoint-grid fusion of a supplied inverse-query family.

No inverse query, root, chart, or new dyadic decomposition is evaluated.
Only width-one queries are direct constants. Input masks use odd indices:
[l,h) denotes physical words 2*j+1. All output coordinates remain separate.

Logical work/payload counters include acquisition and certificates. They are
not CPU timings, serialized byte counts, or Python resident-memory claims.
"""


DEFAULT_CAPS = {
    'max_word_bits': 8192,
    'max_input_bits': 16384,
    'max_outputs': 4096,
    'max_input_records': 100000,
    'max_input_intervals': 500000,
    'max_cut_candidates': 1000000,
    'max_stored_cuts': 2000000,
    'max_level_cells': 262144,
    'max_total_cells': 2000000,
    'max_transfers': 200000,
    'max_terminal_records': 200000,
    'max_payload_bits': 268435456,
    'max_bit_work': 2000000000,
}

FIELDS = {'bits', 'N', 'incoming_indices', 'target_indices', 'outputs'}


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or set(caps) - set(self.caps):
                raise ValueError('unknown caps')
            self.caps.update(caps)
        if any(type(x) is not int or x < 0 for x in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
                         input_records=0, input_intervals=0, stored_cuts=0,
                         total_cells=0, peak_level_cells=0, completed_levels=0,
                         rectangle_updates=0, transfers=0, empty_transfers=0,
                         terminal_records=0, fusion_cells=0,
                         inverse_calls=0, root_calls=0, chart_calls=0,
                         dyadic_expansions=0)

    def charge(self, label, amount=1):
        assert type(amount) is int and amount >= 0
        self.work[label] = self.work.get(label, 0) + amount
        self.work['bit_work'] += amount
        if self.work['bit_work'] > self.caps['max_bit_work']:
            raise ResourceLimit('max_bit_work')

    def op(self, *values, label='integer_bit_work', quadratic=False):
        width = max(1, *(abs(x).bit_length() for x in values))
        self.charge(label, width*width if quadratic else width)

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

    def read_int(self, value, label):
        if type(value) is not int:
            raise ValueError(label + ' must be an integer')
        if max(1, abs(value).bit_length()) > self.caps['max_input_bits']:
            raise ResourceLimit('max_input_bits')
        self.op(value, label='input_integer_bit_work')


def _find(cuts, value, meter):
    """Exact deterministic binary search, including all comparison charges."""
    lo, hi = 0, len(cuts)
    while lo < hi:
        meter.op(lo, hi, label='index_bit_work')
        mid = (lo+hi)//2
        meter.op(cuts[mid], value, label='endpoint_lookup_bit_work')
        if cuts[mid] < value:
            lo = mid+1
        else:
            hi = mid
    if lo == len(cuts):
        raise AssertionError('missing grid endpoint')
    meter.op(cuts[lo], value, label='endpoint_lookup_bit_work')
    assert cuts[lo] == value
    return lo


def parity_project_interval(lo, hi, period, meter):
    """Parity image of one interval in [0,2*period), at most two pieces."""
    meter.op(lo, hi, period, label='projection_bit_work')
    assert 0 <= lo < hi <= 2*period and period > 0
    endpoints = []
    if lo < period:
        endpoints.extend((lo, min(hi, period)))
    if hi > period:
        endpoints.extend((max(lo, period)-period, hi-period))
    meter.charge('projection_sort_bit_work', 16*max(1, period.bit_length()))
    endpoints.sort()
    result, parity, previous = [], 0, 0
    for endpoint in endpoints:
        meter.op(previous, endpoint, label='projection_bit_work')
        if parity and previous < endpoint:
            if result and result[-1][1] == previous:
                result[-1] = (result[-1][0], endpoint)
            else:
                result.append((previous, endpoint))
        parity ^= 1
        previous = endpoint
    assert not parity and len(result) <= 2
    return tuple(result)


class EndpointGrid:
    def __init__(self, N, records, output_count, caps):
        self.meter = Meter(caps)
        self.N, self.raw, self.output_count = N, records, output_count
        self.inputs, self.groups, self.levels, self.records = [], {}, [], []
        self.constant = 0
        self.stage, self.current = 'preflight', None
        self.processed_inputs = 0

    def _mask(self, raw, bits, label):
        if not isinstance(raw, (list, tuple)):
            raise ValueError(label + ' must be an interval sequence')
        if self.meter.work['input_intervals'] + len(raw) > self.meter.caps['max_input_intervals']:
            raise ResourceLimit('max_input_intervals')
        self.meter.reserve(64 + len(raw)*(2*(bits+1)+64))
        domain = 1 << (bits-1)
        result, previous = [], -1
        for pair in raw:
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                raise ValueError('interval must have two endpoints')
            lo, hi = pair
            self.meter.read_int(lo, label)
            self.meter.read_int(hi, label)
            self.meter.op(lo, hi, previous, domain, label='input_mask_bit_work')
            if not (0 <= lo < hi <= domain and previous < lo):
                raise ValueError('mask must be canonical, disjoint and nonadjacent')
            result.append((lo, hi))
            previous = hi
            self.meter.work['input_intervals'] += 1
        return tuple(result)

    def acquire(self):
        meter = self.meter
        meter.read_int(self.N, 'N')
        if self.N % 2 != 1:
            raise ValueError('fixed N must be odd')
        meter.read_int(self.output_count, 'output_count')
        if self.output_count < 0:
            raise ValueError('output_count must be nonnegative')
        if self.output_count > meter.caps['max_outputs']:
            raise ResourceLimit('max_outputs')
        if not isinstance(self.raw, (list, tuple)):
            raise ValueError('records must be a finite sequence')
        if len(self.raw) > meter.caps['max_input_records']:
            raise ResourceLimit('max_input_records')
        self.stage = 'input_acquisition'
        for index, raw in enumerate(self.raw):
            self.current = dict(kind='input', input_index=index)
            meter.charge('input_preflight_work', 1)
            if not isinstance(raw, dict) or len(raw) != len(FIELDS) or set(raw) != FIELDS:
                raise ValueError('record fields must match the five-field schema')
            bits, numerator, outputs = raw['bits'], raw['N'], raw['outputs']
            for value, label in ((bits, 'bits'), (numerator, 'record N'), (outputs, 'outputs')):
                meter.read_int(value, label)
            if bits < 1:
                raise ValueError('positive modulus width required')
            if bits > meter.caps['max_word_bits']:
                raise ResourceLimit('max_word_bits')
            if numerator % 2 != 1 or outputs <= 0 or outputs.bit_length() > self.output_count:
                raise ValueError('odd numerator and nonempty valid output vector required')
            meter.charge('width_acquisition_bit_work', 4*bits+self.output_count+32)
            integer_width=max(1,abs(numerator).bit_length(),abs(self.N).bit_length())
            input_scratch=8*(bits+integer_width)+2*self.output_count+1024
            meter.reserve(input_scratch)
            modulus = 1 << bits
            meter.op(numerator, self.N, modulus, quadratic=True, label='numerator_bit_work')
            numerator, base = numerator % modulus, self.N % modulus
            if numerator == base:
                phase = 0
            elif bits >= 2 and numerator == (base ^ (modulus//2)):
                phase = 1
            else:
                raise ValueError('numerator is outside the coherent two-phase family')
            incoming = self._mask(raw['incoming_indices'], bits, 'incoming_indices')
            target = self._mask(raw['target_indices'], bits, 'target_indices')
            meter.reserve(bits+self.output_count+512)
            meter.op(bits, index, label='input_group_index_bit_work')
            self.inputs.append(dict(bits=bits, phase=phase, incoming_indices=incoming,
                                    target_indices=target, outputs=outputs))
            self.groups.setdefault(bits, []).append(index)
            meter.work['input_records'] += 1
            self.processed_inputs += 1
            del modulus, base, numerator
            meter.release(input_scratch)
        self.current = None

    def cuts(self, previous, input_indices, name, bits):
        meter = self.meter
        domain = 1 << (bits-1)
        meter.charge('cut_count_bit_work', (len(input_indices)+1)*max(1,
                     (2*meter.caps['max_input_intervals']+len(previous)+3).bit_length()))
        count = 2+len(previous)+sum(2*len(self.inputs[i][name]) for i in input_indices)
        if count > meter.caps['max_cut_candidates']:
            raise ResourceLimit('max_cut_candidates')
        scratch = 2*count*(bits+65)+128
        meter.reserve(scratch)
        values = [0, domain]
        for endpoint in previous:
            meter.op(endpoint, domain, label='cut_truncation_bit_work')
            values.append(endpoint % domain)
        for index in input_indices:
            for lo, hi in self.inputs[index][name]:
                meter.charge('cut_input_scan_bit_work', 2*(bits+1))
                values.extend((lo, hi))
        meter.charge('cut_sort_bit_work', count*max(1, count.bit_length())*(bits+1))
        values.sort()
        result = []
        for value in values:
            meter.charge('cut_dedup_bit_work', bits+1)
            if not result or result[-1] != value:
                result.append(value)
        if meter.work['stored_cuts'] + len(result) > meter.caps['max_stored_cuts']:
            raise ResourceLimit('max_stored_cuts')
        meter.reserve(64+len(result)*(bits+65))
        meter.work['stored_cuts'] += len(result)
        meter.release(scratch)
        return result

    def overlay(self, source_cuts, target_cuts, tables, item, phase, label):
        meter, q = self.meter, max(1, self.output_count)
        stride = len(target_cuts)
        for a, b in item['incoming_indices']:
            ai, bi = _find(source_cuts, a, meter), _find(source_cuts, b, meter)
            for c, d in item['target_indices']:
                self.current.update(operation='rectangle_update', update_source=label,
                                    endpoints=[a,b,c,d], completed_updates=meter.work['rectangle_updates'])
                ci, di = _find(target_cuts, c, meter), _find(target_cuts, d, meter)
                meter.charge('coefficient_update_bit_work', 4*q)
                meter.charge('index_bit_work', 8*max(1, (len(source_cuts)*stride).bit_length()))
                coefficient = item['outputs']
                table = tables[phase]
                for i, j in ((ai,ci), (ai,di), (bi,ci), (bi,di)):
                    table[i*stride+j] ^= coefficient
                meter.work['rectangle_updates'] += 1

    def terminal(self, level, i, j, phase, coefficient, base):
        meter, bits = self.meter, level['bits']
        if meter.work['terminal_records'] >= meter.caps['max_terminal_records']:
            raise ResourceLimit('max_terminal_records')
        meter.reserve(5*bits+self.output_count+1024)
        meter.charge('terminal_descriptor_bit_work', 5*bits+self.output_count+64)
        A, B = level['source_cuts'], level['target_cuts']
        record = dict(bits=bits, N=base ^ (phase << (bits-1)),
                      incoming_indices=((A[i],A[i+1]),),
                      target_indices=((B[j],B[j+1]),), outputs=coefficient)
        level['terminals'].append(dict(cell=[i,j], phase=phase, record=record))
        meter.work['terminal_records'] += 1

    def transfer(self, level, i, j, coefficient):
        meter, bits = self.meter, level['bits']
        if meter.work['transfers'] >= meter.caps['max_transfers']:
            raise ResourceLimit('max_transfers')
        # Reserve both output masks and their bounded four-endpoint scratch.
        meter.reserve(12*bits+self.output_count+1024)
        period = 1 << (bits-2)
        A, B = level['source_cuts'], level['target_cuts']
        incoming = parity_project_interval(A[i], A[i+1], period, meter)
        target = parity_project_interval(B[j], B[j+1], period, meter)
        record = dict(cell=[i,j], to_bits=bits-1, phase=0, outputs=coefficient,
                      incoming_indices=incoming, target_indices=target)
        level['transfers'].append(record)
        meter.work['transfers'] += 1
        meter.work['fusion_cells'] += 1
        if not incoming or not target:
            meter.work['empty_transfers'] += 1

    def level(self, bits, previous):
        meter, q = self.meter, max(1, self.output_count)
        level_id = len(self.levels)
        self.stage = 'level_acquisition'
        self.current = dict(kind='level', id=level_id, bits=bits, operation='input_lookup')
        meter.op(bits, label='level_index_bit_work')
        indices = self.groups.get(bits, [])
        meter.reserve(4096+len(indices)*128)
        self.current['operation'] = 'source_cuts'
        A = self.cuts([] if previous is None else previous['source_cuts'], indices,
                      'incoming_indices', bits)
        self.current['operation'] = 'target_cuts'
        B = self.cuts([] if previous is None else previous['target_cuts'], indices,
                      'target_indices', bits)
        meter.op(len(A),len(B),quadratic=True,label='grid_size_bit_work')
        rows, columns = len(A)-1, len(B)-1
        cells = rows*columns
        self.current.update(source_cells=rows, target_cells=columns, cells=cells,
                            operation='grid_preflight')
        if cells > meter.caps['max_level_cells']:
            raise ResourceLimit('max_level_cells')
        if meter.work['total_cells'] + cells > meter.caps['max_total_cells']:
            raise ResourceLimit('max_total_cells')
        corners = len(A)*len(B)
        scratch = 2*corners*(q+64)+256
        meter.reserve(scratch)
        meter.reserve(2*cells*(q+64)+256)
        meter.charge('table_initialization_bit_work', (2*corners+2*cells)*q)
        meter.work['total_cells'] += cells
        meter.work['peak_level_cells'] = max(meter.work['peak_level_cells'],cells)
        corner_tables = [[0]*corners for _ in range(2)]
        level = dict(id=level_id,bits=bits,input_indices=list(indices),
                     incoming_transfer_refs=[],source_cuts=A,target_cuts=B,
                     phase_tables=[[],[]],transfers=[],terminals=[],
                     constant_outputs_delta=0)
        for index in indices:
            item=self.inputs[index]
            self.overlay(A,B,corner_tables,item,item['phase'],['input',index])
        if previous is not None:
            for index, item in enumerate(previous['transfers']):
                self.current.update(operation='transfer_scan', transfer_index=index)
                meter.charge('transfer_scan_bit_work', bits+q+64)
                assert item['to_bits']==bits and item['phase']==0
                if not item['incoming_indices'] or not item['target_indices']:
                    continue
                meter.reserve(128)
                level['incoming_transfer_refs'].append([previous['id'],index])
                self.overlay(A,B,corner_tables,item,0,['transfer',previous['id'],index])
        self.current['operation']='prefix_scan'
        stride=len(B)
        for phase, table in enumerate(corner_tables):
            output=level['phase_tables'][phase]
            for i in range(rows):
                for j in range(columns):
                    self.current.update(phase=phase,cell=[i,j])
                    meter.charge('prefix_coefficient_bit_work', 4*q)
                    meter.charge('index_bit_work', 8*max(1,corners.bit_length()))
                    index=i*stride+j
                    value=table[index]
                    if i: value ^= table[index-stride]
                    if j: value ^= table[index-1]
                    if i and j: value ^= table[index-stride-1]
                    table[index]=value
                    output.append(value)
        del corner_tables, table
        meter.release(scratch)
        self.current['operation']='cell_fusion'
        meter.charge('width_acquisition_bit_work',bits)
        modulus=1<<bits
        meter.op(self.N,modulus,quadratic=True,label='numerator_bit_work')
        base=self.N%modulus
        for i in range(rows):
            for j in range(columns):
                self.current.update(cell=[i,j],completed_transfers=len(level['transfers']),
                                    completed_terminals=len(level['terminals']))
                meter.charge('index_bit_work',4*max(1,cells.bit_length()))
                index=i*columns+j
                alpha,beta=level['phase_tables'][0][index],level['phase_tables'][1][index]
                meter.charge('fusion_coefficient_bit_work',4*q)
                if bits==1:
                    assert rows==columns==1 and beta==0
                    level['constant_outputs_delta'] ^= alpha
                    continue
                common=alpha & beta
                if common:
                    self.transfer(level,i,j,common)
                if alpha ^ common:
                    self.terminal(level,i,j,0,alpha ^ common,base)
                if beta ^ common:
                    self.terminal(level,i,j,1,beta ^ common,base)
        self.current['operation']='level_commit'
        meter.charge('certificate_commit_bit_work',
                     256+q+64*(len(level['transfers'])+len(level['terminals'])))
        # Atomic publication: no further charged operation until all fields agree.
        self.levels.append(level)
        self.records.extend(item['record'] for item in level['terminals'])
        self.constant ^= level['constant_outputs_delta']
        meter.work['completed_levels'] += 1
        self.current=None
        return level

    def run(self):
        try:
            self.acquire()
            self.stage='plan_preflight'
            self.current=dict(kind='grid_plan', input_width_groups=len(self.groups))
            self.meter.charge('plan_index_bit_work',
                              (len(self.groups)+1)*max(1,self.meter.caps['max_word_bits'].bit_length()))
            highest=max(self.groups,default=0)
            # Bounded diagnostics and width-sized arithmetic scratch, including
            # reduction of a fixed N wider than the current query modulus.
            self.meter.reserve(12*max(highest,abs(self.N).bit_length())
                               +2*self.output_count+4096)
            previous=None
            for bits in range(highest,0,-1):
                previous=self.level(bits,previous)
            self.stage='output_materialization'
            self.current=dict(kind='output_materialization',
                              terminal_records=len(self.records),completed_levels=len(self.levels))
            self.meter.charge('output_reference_bit_work',64*len(self.records)+self.output_count+128)
            self.stage='complete'
            self.current=None
            return dict(status='complete',constant_outputs=self.constant,
                        records=self.records,output_count=self.output_count,
                        certificate=dict(levels=self.levels),caps=self.meter.caps,
                        work=self.meter.work,
                        scope='Exact vector expression; terminal inverse queries unevaluated.')
        except ResourceLimit as error:
            return dict(status='resource_limit',reason=str(error),stage=self.stage,
                        active_level=self.current,processed_input_records=self.processed_inputs,
                        output_count=self.output_count,certificate=dict(levels=self.levels),
                        caps=self.meter.caps,work=self.meter.work,
                        scope='Completed certificate prefix only; no expression answer.')


def fuse_endpoint_grid(N, records, output_count, caps=None):
    """Normalize the supplied coherent two-phase family, with no evaluator calls.

    Completed certificate levels retain terminal records even on a later cap.
    Phase tables are BEFORE fusion, flattened source-major: i*target_cells+j.
    Only nonempty transfers appear in the next level's incoming references;
    empty projected masks remain explicit zero-transfer certificates.
    """
    return EndpointGrid(N,records,output_count,caps).run()
