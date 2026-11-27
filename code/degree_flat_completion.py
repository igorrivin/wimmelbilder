#!/usr/bin/env python3
"""Bounded degree-D Boolean closure, flat repair, and spectral point readout.

All operations receive explicit polynomials; this module acquires no
arithmetic presentation. Degree and variable guards are diagnostic caps.
Logical storage and selected bit work are not physical memory/time.
"""

from itertools import combinations
from math import comb
import random


CAPS = dict(max_variables=9, max_degree=4, max_columns=1024,
            max_generated_rows=1000000, max_term_visits=10000000,
            max_xors=10000000, max_bit_work=10000000000,
            max_logical_bits=100000000)


class Limit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(CAPS)
        if caps:
            if set(caps)-set(self.caps):
                raise ValueError('unknown cap')
            self.caps.update(caps)
        if any(type(x) is not int or x < 0 for x in self.caps.values()):
            raise ValueError('nonnegative integer caps required')
        self.work = dict(generated_rows=0, term_visits=0, xors=0,
                         bit_work=0, pivot_tests=0, matrix_applications=0,
                         peak_logical_bits=0)

    def bump(self, key, amount=1):
        limit = self.caps.get('max_'+key)
        if limit is not None and self.work[key]+amount > limit:
            raise Limit(key)
        self.work[key] += amount

    def bits(self, n):
        self.bump('bit_work', n)

    def xor(self, a, b):
        # Both reservations precede the operation.
        width = max(1, a.bit_length(), b.bit_length())
        if self.work['xors']+1 > self.caps['max_xors']:
            raise Limit('xors')
        if self.work['bit_work']+width > self.caps['max_bit_work']:
            raise Limit('bit_work')
        self.work['xors'] += 1
        self.work['bit_work'] += width
        return a ^ b

    def storage(self, bits):
        if bits > self.caps['max_logical_bits']:
            raise Limit('logical_bits')
        self.work['peak_logical_bits'] = max(self.work['peak_logical_bits'], bits)


def column_count(v, degree):
    return sum(comb(v, k) for k in range(min(v, degree)+1))


def columns(v, degree):
    return sorted((sum(1 << i for i in subset)
                   for k in range(min(v, degree)+1)
                   for subset in combinations(range(v), k)),
                  key=lambda term: (term.bit_count(), term))


def plan(v, degree, equations, meter, *, high=False):
    if type(v) is not int or type(degree) is not int or v < 0 or degree < 1:
        raise ValueError('nonnegative variables and positive degree required')
    if v > meter.caps['max_variables'] or degree > meter.caps['max_degree']:
        raise Limit('dimensions')
    if not isinstance(equations, (list, tuple)):
        raise ValueError('explicit equation list required')
    width = column_count(v, degree+int(high))
    if width > meter.caps['max_columns']:
        raise Limit('columns')
    terms = sum(len(g) for g in equations)
    if terms > meter.caps['max_term_visits']:
        raise Limit('input_terms')
    if len(equations) > meter.caps['max_generated_rows']:
        raise Limit('input_rows')
    # Full finite coefficient/proof tables and normalized input copies.
    storage = (8*width*width + 4*len(equations)*width + 4*terms*max(1,v) +
               width*(v+64) + 128*len(equations) + 8192)
    meter.storage(storage)
    return width, storage


def encode(poly, index, v, degree, meter):
    row = 0
    for term in poly:
        if type(term) is not int or term < 0 or term.bit_length() > v or term.bit_count() > degree:
            raise ValueError('monomial outside declared Boolean degree')
        meter.bump('term_visits')
        at = index[term]
        meter.bits(at+1+max(1,v))
        row = meter.xor(row, 1 << at)
    return row


def decoded(row, cols):
    return tuple(term for j, term in enumerate(cols) if row >> j & 1)


def basis_of(rows, meter):
    basis = {}
    for value in rows:
        meter.bump('generated_rows')
        while value:
            meter.bump('pivot_tests')
            pivot = value.bit_length()-1
            meter.bits(max(1,value.bit_length())+max(1,pivot.bit_length()))
            if pivot not in basis:
                basis[pivot] = value
                break
            value = meter.xor(value, basis[pivot])
    return basis


def reduce_row(value, basis, meter):
    for pivot in sorted(basis, reverse=True):
        meter.bump('pivot_tests')
        meter.bits(max(1,value.bit_length())+max(1,pivot.bit_length()))
        if value >> pivot & 1:
            value = meter.xor(value, basis[pivot])
    return value


def apply_matrix(matrix, vector, meter):
    value = 0
    meter.bump('matrix_applications')
    while vector:
        meter.bump('term_visits')
        bit = vector & -vector
        meter.bits(max(1, vector.bit_length()))
        value = meter.xor(value, matrix[bit.bit_length()-1])
        vector ^= bit
    return value


def saturated_space(v, degree, equations, *, caps=None):
    """Persistent F_(D+1) table; only low F_D rows may be multiplied."""
    meter, rows, records, queue, basis = Meter(caps), [], [], [], {}
    cols, normalized, cursor, unfinished = [], [], 0, None
    try:
        _, storage = plan(v, degree, equations, meter, high=True)
        cols = columns(v, degree+1)
        index = {m:j for j,m in enumerate(cols)}
        low_count = column_count(v, degree)
        initial = [encode(g,index,v,degree,meter) for g in equations]
        normalized = [decoded(row,cols) for row in initial]

        def insert(value, origin):
            nonlocal unfinished
            meter.bump('generated_rows')
            unfinished = origin
            mask = 0
            while value:
                meter.bump('pivot_tests')
                pivot = value.bit_length()-1
                meter.bits(max(1,value.bit_length())+max(1,pivot.bit_length()))
                if pivot not in basis:
                    rid = len(rows)
                    assert mask.bit_length() <= rid
                    basis[pivot] = rid
                    rows.append(value)
                    records.append(dict(id=rid,pivot=pivot,row=value,
                                        origin=origin,earlier_rows=mask))
                    if pivot < low_count:
                        queue.append(rid)
                    unfinished = None
                    return
                rid = basis[pivot]
                value = meter.xor(value,rows[rid])
                mask = meter.xor(mask,1 << rid)
            unfinished = None

        for i,row in enumerate(initial):
            insert(row,dict(generator=i))
        while cursor < len(queue):
            parent = queue[cursor]
            for i in range(v):
                product_row, value = 0, rows[parent]
                unfinished = dict(parent=parent,variable=i,stage='product')
                while value:
                    meter.bump('term_visits')
                    bit = value & -value
                    term = cols[bit.bit_length()-1] | (1 << i)
                    meter.bits(max(1,value.bit_length())+v)
                    product_row = meter.xor(product_row,1 << index[term])
                    value ^= bit
                insert(product_row,dict(parent=parent,variable=i))
            cursor += 1
        status,reason = 'complete','queue_exhausted'
    except Limit as exc:
        status,reason = 'resource_limit',exc.reason
    return dict(status=status,reason=reason,variables=v,degree=degree,
                caps=meter.caps,work=meter.work,columns=cols,
                normalized_generators=[list(g) for g in normalized],
                records=records,low_ids=queue,queue_position=cursor,
                unfinished_origin=unfinished,
                polynomials=[list(decoded(rows[i],cols)) for i in queue])


def complete(v, degree, equations, *, section_seed=None, caps=None):
    """Exact least L_D closure once F_D/R is represented by F_(D-1)."""
    meter = Meter(caps)
    try:
        width,storage = plan(v,degree,equations,meter)
        cols = columns(v,degree)
        index = {m:j for j,m in enumerate(cols)}
        original = [encode(g,index,v,degree,meter) for g in equations]
        basis = basis_of(original,meter)
        lower_count = column_count(v,degree-1)
        lower_rows = [basis[p] for p in sorted(basis,reverse=True) if p < lower_count]
        free = [j for j in range(width) if j not in basis]
        d = len(free)
        defect = d-(lower_count-len(lower_rows))
        assert defect >= 0
        if defect:
            return dict(status='not_flat',variables=v,degree=degree,
                        quotient_dimension=d,lower_quotient_dimension=lower_count-len(lower_rows),
                        flatness_defect=defect,caps=meter.caps,work=meter.work)
        assert all(j < lower_count for j in free)
        # Quotient matrices, all defect columns, sections, and output/certificates.
        meter.storage(storage+8*width*width+8*(v*v+3*v+4)*max(1,d*d))
        position = {j:k for k,j in enumerate(free)}

        def compressed(value):
            answer = 0
            while value:
                meter.bump('term_visits')
                bit = value & -value
                answer = meter.xor(answer,1 << position[bit.bit_length()-1])
                value ^= bit
            return answer

        normal_table = [compressed(reduce_row(1 << j,basis,meter)) for j in range(width)]
        sections = [1 << j for j in free]
        if section_seed is not None:
            rng = random.Random(section_seed)
            for j in range(d):
                for row in lower_rows:
                    if rng.getrandbits(1):
                        sections[j] = meter.xor(sections[j],row)
        assert all(apply_matrix(normal_table,row,meter)==1 << j for j,row in enumerate(sections))

        def product_normal(i,value):
            answer = 0
            while value:
                meter.bump('term_visits')
                bit = value & -value
                term = cols[bit.bit_length()-1] | (1 << i)
                meter.bits(max(1,value.bit_length())+v)
                answer = meter.xor(answer,normal_table[index[term]])
                value ^= bit
            return answer

        operators = [[product_normal(i,row) for row in sections] for i in range(v)]
        defects = []
        for i in range(v):
            for j,row in enumerate(lower_rows):
                defects.append(dict(origin=dict(kind='alias',variable=i,lower_row=j),
                                    row=product_normal(i,row)))
            for j in range(d):
                defects.append(dict(origin=dict(kind='idempotent',variable=i,column=j),
                                    row=meter.xor(apply_matrix(operators[i],operators[i][j],meter),operators[i][j])))
        for i,j in combinations(range(v),2):
            for k in range(d):
                defects.append(dict(origin=dict(kind='commutator',first=i,second=j,column=k),
                    row=meter.xor(apply_matrix(operators[i],operators[j][k],meter),
                                  apply_matrix(operators[j],operators[i][k],meter))))
        w_basis,w_rows,certificates = {},[],[]

        def insert_w(value,origin):
            meter.bump('generated_rows')
            source,mask = value,0
            while value:
                meter.bump('pivot_tests')
                pivot=value.bit_length()-1
                meter.bits(max(1,value.bit_length())+max(1,pivot.bit_length()))
                if pivot not in w_basis:
                    rid=len(w_rows);w_basis[pivot]=rid;w_rows.append(value)
                    certificates.append(dict(row=value,original=source,origin=origin,earlier_rows=mask))
                    assert len(w_rows)<=d and mask.bit_length()<=rid
                    return
                rid=w_basis[pivot]
                value=meter.xor(value,w_rows[rid]);mask=meter.xor(mask,1 << rid)

        for j,item in enumerate(defects):
            insert_w(item['row'],dict(defect=j))
        cursor=0
        while cursor<len(w_rows):
            for i in range(v):
                insert_w(apply_matrix(operators[i],w_rows[cursor],meter),dict(parent=cursor,variable=i))
            cursor+=1
        added=[apply_matrix(sections,row,meter) for row in w_rows]
        final=basis_of([basis[p] for p in sorted(basis,reverse=True)]+added,meter)
        return dict(status='complete',variables=v,degree=degree,flatness_defect=0,
                    caps=meter.caps,work=meter.work,columns=cols,
                    original_basis=[basis[p] for p in sorted(basis,reverse=True)],
                    lower_basis=lower_rows,free_columns=free,normal_table=normal_table,
                    section=sections,operators=operators,defects=defects,
                    quotient_dimension=d,invariant_certificates=certificates,
                    invariant_rank=len(w_rows),invariant_queue_processed=cursor,
                    final_quotient_dimension=d-len(w_rows),added_low_rows=added,
                    polynomials=[list(decoded(final[p],cols)) for p in sorted(final,reverse=True)])
    except Limit as exc:
        return dict(status='resource_limit',reason=exc.reason,variables=v,degree=degree,
                    caps=meter.caps,work=meter.work)


def points(completion, *, max_candidates=64, caps=None):
    """Split the commuting quotient operators, without enumerating assignments."""
    if completion['status'] != 'complete':
        raise ValueError('completed flat quotient required')
    if type(max_candidates) is not int or max_candidates < 0:
        raise ValueError('nonnegative candidate cap required')
    meter=Meter(caps)
    v,d=completion['variables'],completion['quotient_dimension']
    try:
        if v > meter.caps['max_variables'] or completion['degree'] > meter.caps['max_degree']:
            raise Limit('dimensions')
        if completion['final_quotient_dimension'] > max_candidates:
            raise Limit('candidates')
        meter.storage(16*(v+6)*max(1,d*d)+8192)
        wb=basis_of([r['row'] for r in completion['invariant_certificates']],meter)
        free=[j for j in range(d) if j not in wb]
        pos={j:k for k,j in enumerate(free)}

        def project(value):
            value=reduce_row(value,wb,meter)
            answer=0
            while value:
                meter.bump('term_visits')
                bit=value & -value
                answer=meter.xor(answer,1 << pos[bit.bit_length()-1])
                value ^= bit
            return answer

        operators=[[project(op[j]) for j in free] for op in completion['operators']]
        q=len(free)
        assert q==completion['final_quotient_dimension']
        for op in operators:
            assert all(apply_matrix(op,column,meter)==column for column in op)
        for left,right in combinations(operators,2):
            assert all(apply_matrix(left,right[j],meter)==apply_matrix(right,left[j],meter)
                       for j in range(q))

        def kernel_of_columns(images):
            echelon,kernel={},[]
            for j,value in enumerate(images):
                meter.bump('generated_rows')
                relation=1 << j
                while value:
                    meter.bump('pivot_tests')
                    pivot=value.bit_length()-1
                    meter.bits(max(1,value.bit_length())+max(1,pivot.bit_length()))
                    if pivot not in echelon:
                        echelon[pivot]=(value,relation)
                        break
                    old,prior=echelon[pivot]
                    value=meter.xor(value,old)
                    relation=meter.xor(relation,prior)
                if not value:
                    kernel.append(relation)
            assert len(kernel)+len(echelon)==len(images)
            return kernel

        components=[(0,[1 << j for j in range(q)])] if q else []
        dimensions=[dict(variable=-1,component_dimensions=[q] if q else [])]
        for i,op in enumerate(operators):
            children=[]
            for point,space in components:
                split_dimension=0
                for value in (0,1):
                    images=[meter.xor(apply_matrix(op,x,meter),x if value else 0) for x in space]
                    kernel=kernel_of_columns(images)
                    vectors=[apply_matrix(space,k,meter) for k in kernel]
                    split_dimension+=len(vectors)
                    if vectors:
                        children.append((point | (value << i),vectors))
                assert split_dimension==len(space)
            components=children
            assert sum(len(space) for _,space in components)==q
            dimensions.append(dict(variable=i,component_dimensions=[len(space) for _,space in components]))
        assert all(len(space)==1 for _,space in components)
        result=sorted(point for point,_ in components)
        assert len(result)==len(set(result))==q
        for point in result:
            for poly in completion['polynomials']:
                value=0
                for term in poly:
                    meter.bump('term_visits');meter.bits(max(1,v))
                    value ^= int(term & point == term)
                assert value==0
        return dict(status='complete',points=result,quotient_dimension=q,
                    quotient_free_columns=free,operators=operators,
                    split_dimensions=dimensions,caps=meter.caps,work=meter.work,
                    no_assignment_enumeration=True)
    except Limit as exc:
        return dict(status='resource_limit',reason=exc.reason,caps=meter.caps,work=meter.work)
