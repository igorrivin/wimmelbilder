#!/usr/bin/env python3
"""Acquire the exact alignment-equation span on one supplied cell partition.

No unit group or cell unions are enumerated. Catalogue scales, interval
incidences, component root/polar rows and deterministic binary elimination
are all charged. A capped acquisition returns no final span/answer.
Output rows remain separate. Unresolved witnesses are formal, not inverse
permutations. Imported arithmetic helpers are immutable declared dependencies.
"""

from bisect import bisect_right
from carry_interval_counts import count_modular_progression
from inverse_involution_parity import inverse_odd_mod_power_two, odd_square_roots_mod_power_two


DEFAULT_CAPS = dict(max_word_bits=8192, max_input_bits=16384,
    max_cells=64, max_variables=4096, max_outputs=256,
    max_raw_candidates=16384, max_scales=16384,
    max_edge_tests=1000000, max_primitive_steps=10000000,
    max_rows=1000000, max_proof_nodes=2000000,
    max_certificate_bits=1000000000, max_payload_bits=2000000000,
    max_bit_work=10000000000000000)
SCHEMA = 'cell-union-alignment-v1'


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if not isinstance(caps, dict) or len(caps) > len(self.caps) or set(caps)-set(self.caps):
                raise ValueError('unknown cap keys')
            self.caps.update(caps)
        if any(type(x) is not int or x < 0 for x in self.caps.values()):
            raise ValueError('nonnegative integer caps required')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0, certificate_bits=0,
            raw_candidates=0, catalogue_events=0, scales=0, edge_tests=0,
            primitive_steps=0, rows=0, completed_rows=0, proof_nodes=0, basis_rank=0,
            elimination_xors=0, output_reductions=0, completed_graphs=0,
            domain_points_enumerated=0, cell_unions_enumerated=0)

    def guard(self, cap, amount):
        if amount > self.caps[cap]:
            raise ResourceLimit(cap)

    def charge(self, key, amount):
        assert type(amount) is int and amount >= 0
        self.work[key] = self.work.get(key, 0) + amount
        self.work['bit_work'] += amount
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, amount, certificate=False):
        self.guard('max_payload_bits', self.work['payload_bits']+amount)
        if certificate:
            self.guard('max_certificate_bits', self.work['certificate_bits']+amount)
        self.charge('payload_acquisition_bit_work', amount)
        self.work['payload_bits'] += amount
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])
        if certificate:
            self.work['certificate_bits'] += amount

    def release(self, amount):
        self.work['payload_bits'] -= amount
        assert self.work['payload_bits'] >= 0

    def integer(self, x, name):
        if type(x) is not int:
            raise ValueError(name+' must be an integer')
        width = max(1, x.bit_length())
        self.guard('max_input_bits', width)
        self.charge('input_integer_bit_work', width)
        return width


class PrimitiveWork(dict):
    """Charge immutable helper ledgers through the caller's shared meter."""
    def __init__(self, meter):
        super().__init__()
        self.meter = meter

    def __setitem__(self, key, value):
        old = self.get(key, 0)
        super().__setitem__(key, value)
        delta = value-old
        if 'bit_work_proxy' in key or key == 'parameter_reduction_bit_proxy':
            self.meter.charge('primitive_'+key, delta)
        elif key != 'max_integer_bits' and delta > 0:
            self.meter.work['primitive_steps'] += delta
            self.meter.guard('max_primitive_steps', self.meter.work['primitive_steps'])
            self.meter.charge('primitive_counter_bit_work', 64*delta)


class Compiler:
    def __init__(self, N, bits, cuts, outputs, caps):
        self.N, self.bits, self.cuts, self.outputs = N, bits, cuts, outputs
        self.meter = Meter(caps)
        self.primitive = PrimitiveWork(self.meter)
        self.stage, self.current = 'input_validation', None
        self.certificate = dict(partition_cuts=None, output_rows=None,
                                catalogue=[], scales=[], graphs=[], rows=[], proof_nodes=[])
        self.basis = []

    def validate(self):
        m = self.meter
        m.reserve(16384, certificate=True)
        self.Nwidth = m.integer(self.N, 'N')
        m.integer(self.bits, 'bits')
        if self.bits < 1 or self.N % 2 != 1:
            raise ValueError('positive width and odd N required')
        m.guard('max_word_bits', self.bits)
        if not isinstance(self.cuts, (tuple, list)) or len(self.cuts) < 2:
            raise ValueError('full finite partition cuts required')
        self.E = len(self.cuts)-1
        m.guard('max_cells', self.E)
        self.V = self.E*self.E
        m.guard('max_variables', self.V)
        if not isinstance(self.outputs, (tuple, list)):
            raise ValueError('finite output coefficient rows required')
        self.q = len(self.outputs)
        m.guard('max_outputs', self.q)
        self.index_bits = max(1, *(x.bit_length() for x in m.caps.values()))
        self.global_scratch = 64*(self.bits+self.Nwidth+self.V+self.index_bits+64)
        m.reserve(self.global_scratch)
        m.charge('modulus_and_numerator_bit_work',16*(self.bits+self.Nwidth+1))
        self.P, self.M = 1 << (self.bits-1), 1 << self.bits
        self.n = self.N & (self.M-1)
        previous = -1
        for cut in self.cuts:
            m.integer(cut, 'cut')
            m.charge('cut_validation_bit_work', 4*self.bits)
            if not previous < cut <= self.P:
                raise ValueError('strict sorted partition cuts required')
            previous = cut
        if self.cuts[0] != 0 or self.cuts[-1] != self.P:
            raise ValueError('partition must include all gaps and endpoints')
        for row in self.outputs:
            m.integer(row, 'output row')
            if row < 0 or row.bit_length() > self.V:
                raise ValueError('output row outside E² cell coordinates')
        m.reserve((self.E+1)*(self.bits+64)+self.q*(self.V+64)+self.V*128+1024, certificate=True)
        self.cuts = list(self.cuts)
        self.outputs = list(self.outputs)
        self.certificate['partition_cuts'] = self.cuts
        self.certificate['output_rows'] = self.outputs
        self.basis = [None]*self.V

    def catalogue(self):
        self.stage = 'endpoint_catalogue'
        m = self.meter
        raw = []
        capacity = 1 if self.P == 1 else 4*self.E*self.E
        m.guard('max_raw_candidates', capacity)
        scratch = (capacity+self.E+1)*(self.bits+128)
        m.reserve(scratch)
        if self.P == 1:
            raw = [0]
            m.work['raw_candidates'] = 1
        else:
            endpoints = self.cuts[:-1]
            inverses = []
            for p in endpoints:
                self.current = dict(kind='endpoint_inverse', endpoint=p)
                inverses.append(inverse_odd_mod_power_two(2*p+1, self.bits-1, work=self.primitive))
            for b_index, b in enumerate(endpoints):
                for p_index, p in enumerate(endpoints):
                    self.current = dict(kind='endpoint_pair', b=b_index, p=p_index)
                    m.charge('catalogue_equation_bit_work', 8*self.bits*self.bits+32*self.bits)
                    slope2 = []
                    residue = (b-p-1) % self.P
                    if residue % 2 == 0:
                        slope2 = [residue//2, residue//2+self.P//2]
                    odd0 = ((b-p)*inverses[p_index]) % self.P
                    odd1 = ((b-p-1)*inverses[p_index]) % self.P
                    emitted = slope2+[odd0, odd1]
                    m.guard('max_raw_candidates', m.work['raw_candidates']+len(emitted))
                    m.reserve(4*self.bits+6*self.index_bits+512, certificate=True)
                    self.certificate['catalogue'].append(dict(b=b_index,p=p_index,
                        slope_two=slope2, odd_intercept_zero=odd0, odd_intercept_one=odd1))
                    raw.extend(emitted)
                    m.work['raw_candidates'] += len(emitted)
                    m.work['catalogue_events'] += 1
        m.charge('catalogue_sort_bit_work', (len(raw)+1)*(len(raw)+1).bit_length()*4*self.bits)
        raw.sort()
        scales = self.certificate['scales']
        for u in raw:
            m.charge('catalogue_dedup_bit_work', 2*self.bits)
            c = 2*u+1
            if not scales or scales[-1] != c:
                m.guard('max_scales', len(scales)+1)
                m.reserve(self.bits+128, certificate=True)
                scales.append(c)
                m.work['scales'] += 1
        del raw
        m.release(scratch)

    def node(self, kind, **data):
        m = self.meter
        m.guard('max_proof_nodes', m.work['proof_nodes']+1)
        m.reserve(4*self.index_bits+256, certificate=True)
        node_id = len(self.certificate['proof_nodes'])
        self.certificate['proof_nodes'].append(dict(kind=kind, **data))
        m.work['proof_nodes'] += 1
        return node_id

    def xor_node(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        return self.node('xor', left=left, right=right)

    def source_row(self, coeff, rhs, kind, **metadata):
        m = self.meter
        m.guard('max_rows', m.work['rows']+1)
        m.reserve(self.V+8*self.index_bits+512, certificate=True)
        row_id = len(self.certificate['rows'])
        row = dict(coeff=coeff,rhs=rhs,kind=kind,reduction=None,**metadata)
        self.certificate['rows'].append(row)
        m.work['rows'] += 1
        proof = self.node('source', row=row_id)
        original_proof = proof
        while coeff:
            pivot = coeff.bit_length()-1
            self.current = dict(kind='row_reduction',row_id=row_id,pivot=pivot)
            m.charge('basis_lookup_bit_work', self.V+self.index_bits+1)
            existing = self.basis[pivot]
            if existing is None:
                break
            proof = self.xor_node(proof, existing['proof'])
            m.charge('elimination_bit_work', 2*self.V+64)
            coeff ^= existing['coeff']
            rhs ^= existing['rhs']
            m.work['elimination_xors'] += 1
        if not coeff:
            assert rhs == 0, 'exact arithmetic source equations inconsistent'
            pivot = None
        else:
            m.reserve(self.V+4*self.index_bits+256, certificate=True)
            self.basis[pivot] = dict(pivot=pivot,coeff=coeff,rhs=rhs,proof=proof)
            m.work['basis_rank'] += 1
        row['source_proof'] = original_proof
        row['reduction'] = dict(pivot=pivot,coeff=coeff,rhs=rhs,proof=proof)
        m.work['completed_rows'] += 1

    def graph(self, scale_id, c):
        m, E = self.meter, self.E
        self.stage = 'component_graph'
        m.reserve(E*E*(self.index_bits+64)+2*E*(self.index_bits+64)+8*self.bits+2048, certificate=True)
        graph_scratch = 16*(E+1)*(self.index_bits+64)+8*(self.V+64)
        m.reserve(graph_scratch)
        m.charge('component_initialization_bit_work',8*E*(self.index_bits+1))
        edges, parent, sizes = [[] for _ in range(E)], list(range(2*E)), [1]*(2*E)

        def find(x):
            while parent[x] != x:
                m.charge('component_find_bit_work', 4*(self.index_bits+1))
                x = parent[x]
            return x

        for i in range(E):
            for j in range(E):
                self.current = dict(kind='incidence',scale_id=scale_id,i=i,j=j)
                m.guard('max_edge_tests', m.work['edge_tests']+1)
                lo,hi = self.cuts[i:i+2]
                count = count_modular_progression(self.P,c,(c-1)//2,lo,1,hi-lo,
                                                 self.cuts[j:j+2],work=self.primitive)
                m.work['edge_tests'] += 1
                if count:
                    m.charge('component_union_bit_work', 5*self.index_bits+128)
                    edges[i].append(j)
                    a,b = find(i),find(E+j)
                    if a != b:
                        m.charge('component_size_bit_work',8*(self.index_bits+1))
                        if sizes[a] < sizes[b] or (sizes[a] == sizes[b] and a > b):
                            a,b = b,a
                        parent[b] = a
                        sizes[a] += sizes[b]
        roots = [find(i) for i in range(2*E)]
        # Union-by-size bounds find depth logarithmically; normalize component
        # names separately by their least vertex for deterministic certificates.
        m.charge('component_canonicalization_bit_work',8*E*(self.index_bits+1))
        minima = [2*E]*(2*E)
        for vertex,root in enumerate(roots):
            minima[root] = min(minima[root],vertex)
        roots = [minima[root] for root in roots]
        m.charge('component_sort_bit_work', (2*E+1)*(2*E+1).bit_length()*(self.index_bits+1))
        distinct = []
        for root in sorted(roots):
            if not distinct or distinct[-1] != root:
                distinct.append(root)
        # At most 2E entries; deterministic scans avoid assumed hash lookup cost.
        labels = []
        for root in roots:
            m.charge('component_label_bit_work', (len(distinct)+1)*(self.index_bits+1))
            labels.append(distinct.index(root))
        source_labels,target_labels = labels[:E],labels[E:]
        m.charge('component_coverage_bit_work', (E*E+E+1)*(self.index_bits+64))
        target_seen = [False]*E
        for neighbors in edges:
            assert neighbors
            for j in neighbors:
                target_seen[j] = True
        assert all(target_seen)
        self.current = dict(kind='component_roots',scale_id=scale_id)
        inverse = inverse_odd_mod_power_two(c,self.bits,work=self.primitive)
        m.charge('root_target_bit_work', 2*self.bits*self.bits+8*self.bits)
        target = self.n*inverse % self.M
        square_roots = odd_square_roots_mod_power_two(target,self.bits,work=self.primitive)
        parities = [0]*len(distinct)
        for value in square_roots:
            m.charge('root_component_lookup_bit_work', (self.bits+self.index_bits+1)*(E.bit_length()+1))
            cell = bisect_right(self.cuts,value//2)-1
            parities[source_labels[cell]] ^= 1
        record = dict(scale_id=scale_id,edges=edges,source_labels=source_labels,
            target_labels=target_labels,component_count=len(distinct),root_target=target,
            roots=list(square_roots),root_parities=parities,row_start=len(self.certificate['rows']),row_end=None)
        self.certificate['graphs'].append(record)
        m.work['completed_graphs'] += 1
        self.stage = 'component_rows'
        # Allocate one triangular component table, then route each cell once.
        C = len(distinct)
        table_bits = C*C*(self.V+64)
        m.reserve(table_bits)
        row_table = [0]*(C*C)
        for i in range(E):
            for j in range(E):
                a,b = sorted((source_labels[i],target_labels[j]))
                m.charge('component_row_incidence_bit_work', self.V+8*self.index_bits+64)
                row_table[a*C+b] |= 1 << (i*E+j)
        for a in range(C):
            for b in range(a,C):
                self.current = dict(kind='component_row',scale_id=scale_id,components=[a,b])
                coeff = row_table[a*C+b]
                assert coeff
                self.source_row(coeff,parities[a] if a==b else 0,
                    'component_diagonal' if a==b else 'component_polar',scale_id=scale_id,components=[a,b])
        record['row_end'] = len(self.certificate['rows'])
        del row_table
        m.release(table_bits)
        m.release(graph_scratch)

    def output_readout(self):
        self.stage = 'output_span'
        m = self.meter
        m.reserve(self.q*(3*self.V+8*self.index_bits+512)+4096,certificate=True)
        outcomes, determined, values = [],0,0
        for output_id, original in enumerate(self.outputs):
            self.current = dict(kind='output',output_id=output_id)
            coeff,rhs,proof = original,0,None
            for pivot in range(self.V-1,-1,-1):
                existing = self.basis[pivot]
                m.charge('output_basis_bit_work', self.V+self.index_bits+1)
                if existing is None or not (coeff >> pivot) & 1:
                    continue
                proof = self.xor_node(proof,existing['proof'])
                m.charge('output_reduction_bit_work', 2*self.V+64)
                coeff ^= existing['coeff'];rhs ^= existing['rhs']
                m.work['output_reductions'] += 1
            if not coeff:
                determined |= 1 << output_id
                values |= rhs << output_id
                witness = None
            else:
                free = coeff.bit_length()-1
                assert self.basis[free] is None
                m.charge('witness_setup_bit_work',self.V+64)
                witness = 1 << free
                for entry in self.basis:
                    if entry is not None:
                        m.charge('witness_backsolve_bit_work', 2*self.V+64)
                        if (entry['coeff'] & witness).bit_count() & 1:
                            witness ^= 1 << entry['pivot']
                assert (original & witness).bit_count() & 1
            outcomes.append(dict(output_id=output_id,original_row=original,remainder=coeff,
                constant=rhs,dual_proof=proof,determined=not coeff,homogeneous_witness=witness))
        self.stage,self.current = 'complete',None
        result = self.result('complete')
        result.update(rank=m.work['basis_rank'],variables=self.V,full_cell_rank=m.work['basis_rank']==self.V,
            output_results=outcomes,determined_mask=determined,values_on_determined_outputs=values,
            unresolved_mask=((1 << self.q)-1)^determined)
        return result

    def result(self,status,reason=None):
        return dict(schema=SCHEMA,status=status,reason=reason,stage=self.stage,active_event=self.current,
            N=self.N,bits=self.bits,caps=self.meter.caps,work=self.meter.work,
            primitive_work=dict(self.primitive),certificate=self.certificate,
            basis=self.basis,
            scope='Whole-domain count plus all exact cell-union alignment root/polar identities only. '
                  'No extra row/column/lift/product equations; unresolved witnesses are formal.',
            resource_scope='No final output span or parity answer on a resource exit. Input objects are caller-owned; '
                           'logical payload accounting is not physical Python memory.')

    def run(self):
        try:
            self.validate()
            self.catalogue()
            self.stage,self.current = 'whole_domain_row',dict(kind='whole_domain')
            self.meter.charge('whole_row_bit_work',2*self.V+64)
            self.source_row((1 << self.V)-1,self.P&1,'whole_domain')
            for scale_id,c in enumerate(self.certificate['scales']):
                self.graph(scale_id,c)
            return self.output_readout()
        except ResourceLimit as error:
            return self.result('resource_limit',str(error))


def readout_cell_union_alignments(N,bits,cuts,output_rows,caps=None):
    """One-width exact alignment-menu span, with all q coefficient rows retained."""
    return Compiler(N,bits,cuts,output_rows,caps).run()
