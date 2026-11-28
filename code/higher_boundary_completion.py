#!/usr/bin/env python3
"""Fixed cubic boundary preimage from four previously capped cubic spaces.

No factor is supplied to a continuation.  Prior acquisitions stay charged;
source row certificates are reconstructed before projection.  Absent cubic
coordinates are appended exactly, never truncated or treated as relations.
"""
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import argparse
import gzip
import json
import sys

HERE = Path(__file__).resolve().parent
CASES = [(11, 32881, 0, 1), (13, 67591, 0, 0),
         (14, 130813, None, 2), (15, 130813, 0, 1)]
CAPS = dict(max_variables=128, max_columns=200000, max_basis_rows=60000,
            max_source_insertions=200000, max_term_visits=20000000,
            max_xors=50000000, max_bit_work=2000000000000,
            max_logical_bits=4000000000, max_gzip_bytes=64*1024*1024,
            max_decoded_bytes=256*1024*1024, max_family_decoded_bytes=128*1024*1024,
            max_observed_bits=9, max_boundary_degree=3,
            max_affine_candidates=16, max_flat_candidates=64)
BOUNDARY_CAPS = dict(max_generated_rows=1000000, max_term_visits=10000000,
                     max_xors=10000000, max_bit_work=10000000000,
                     max_logical_bits=100000000, max_variables=9,
                     max_degree=4, max_columns=1024)


class Limit(Exception):
    def __init__(self, reason):
        self.reason = reason


class Meter:
    """Selected bit work; logical payload is distinct from Python overhead."""
    def __init__(self, caps=None, resident_bits=0):
        self.caps = dict(CAPS)
        if caps:
            if set(caps)-set(self.caps):
                raise ValueError('unknown cap')
            self.caps.update(caps)
        if any(type(x) is not int or x < 0 for x in self.caps.values()):
            raise ValueError('nonnegative integer caps required')
        self.resident_bits = resident_bits
        self.work = dict(source_insertions=0, term_visits=0, coefficient_xors=0,
                         witness_xors=0, pivot_tests=0, bit_work=0, hash_bytes=0,
                         gzip_bytes=0, decoded_bytes=0, peak_logical_bits=0,
                         appended_coordinates=0, proof_edges=0,
                         source_rows_reconstructed=0, pending_inputs=0,
                         boundary_columns=0)
        self.storage(0)

    def bits(self, amount):
        if self.work['bit_work']+amount > self.caps['max_bit_work']:
            raise Limit('selected_bit_work')
        self.work['bit_work'] += amount

    def term(self):
        if self.work['term_visits'] >= self.caps['max_term_visits']:
            raise Limit('term_visits')
        self.work['term_visits'] += 1

    def xor(self, a, b, kind='coefficient'):
        if self.work['coefficient_xors']+self.work['witness_xors'] >= self.caps['max_xors']:
            raise Limit('xors')
        self.bits(max(1, a.bit_length(), b.bit_length()))
        self.work[kind+'_xors'] += 1
        return a ^ b

    def storage(self, payload):
        bound = self.resident_bits+payload
        if bound > self.caps['max_logical_bits']:
            raise Limit('logical_payload')
        self.work['peak_logical_bits'] = max(self.work['peak_logical_bits'], bound)
        return bound

    def source(self):
        if self.work['source_insertions'] >= self.caps['max_source_insertions']:
            raise Limit('source_insertions')
        self.work['source_insertions'] += 1


def monomials(v, degree):
    result = []
    for d in range(min(v, degree)+1):
        result.extend(sorted(sum(1 << i for i in indices) for indices in combinations(range(v), d)))
    return result


def read_gzip_json(path, meter, *, decoded_cap=None):
    """Bound decoded input incrementally; no unbounded gzip.read()."""
    path = Path(path)
    size = path.stat().st_size
    if size > meter.caps['max_gzip_bytes']:
        raise Limit('compressed_input_bytes')
    cap = meter.caps['max_decoded_bytes'] if decoded_cap is None else decoded_cap
    chunks, total = [], 0
    with gzip.open(path, 'rb') as stream:
        while True:
            pending = min(65536, cap-total+1)
            if pending <= 0:
                raise Limit('decoded_input_bytes')
            # Chunks, joined bytes, decoded/parsed scalar payload: conservative
            # three-copy logical allowance, excluding Python object headers.
            meter.storage(24*(total+pending)+8192)
            part = stream.read(pending)
            if not part:
                break
            total += len(part)
            if total > cap:
                raise Limit('decoded_input_bytes')
            meter.bits(8*len(part))
            chunks.append(part)
    raw = b''.join(chunks)
    meter.bits(8*(size+total))
    meter.work['gzip_bytes'] += size
    meter.work['decoded_bytes'] += total
    data = json.loads(raw)
    meter.storage(24*total+8*65536+8192)
    compressed_digest = sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(65536), b''):
            compressed_digest.update(block)
    descriptor = dict(filename=path.name, compressed_bytes=size, decoded_bytes=total,
                      compressed_sha256=compressed_digest.hexdigest(),
                      decoded_sha256=sha256(raw).hexdigest(),
                      retained_scalar_payload_bound=8*total)
    return data, descriptor


def row_hash(row, meter):
    size = max(1, (row.bit_length()+7)//8)
    meter.bits(8*size)
    meter.work['hash_bytes'] += size
    return sha256(row.to_bytes(size, 'little')).hexdigest()


def polynomial_product(left, right, meter, v):
    value = set()
    for a in left:
        for b in right:
            meter.term(); meter.bits(max(1, v))
            t = a | b
            if t in value:
                value.remove(t)
            else:
                value.add(t)
    return tuple(sorted(value))


class SourceSpace:
    def __init__(self, variables, columns, meter):
        if type(variables) is not int or variables < 0:
            raise ValueError('nonnegative source variable count required')
        if variables > meter.caps['max_variables'] or len(columns) > meter.caps['max_columns']:
            raise Limit('source_dimensions')
        self.variables, self.meter = variables, meter
        c = len(columns)
        meter.storage(2*c*(variables+max(1,c.bit_length()))+4*(c+variables+1)+8192)
        self.columns = list(columns)
        self.index = {term: i for i, term in enumerate(columns)}
        assert len(self.index) == len(columns)
        assert all(type(x) is int and x >= 0 and x.bit_length() <= variables and x.bit_count() <= 3 for x in columns)
        self.rows, self.pivots = [], {}
        self.row_bits = 0
        self.pending_records, self.appended = [], []
        self.saved_bits = 0
        self.guard()

    def guard(self, *, extra=0, new_row_bits=0, new_columns=0):
        c, r = len(self.columns)+new_columns, len(self.rows)+(new_row_bits != 0)
        # Coordinates, lookup keys/indices, immutable basis plus row-ID map,
        # explicit new proof records and pending construction buffers.
        payload = (self.row_bits+new_row_bits+2*c*(self.variables+max(1,c.bit_length()))
                   +r*(3*max(1,r.bit_length())+128)+self.saved_bits
                   +4*(c+r+self.variables+1)+extra+8192)
        return self.meter.storage(payload)

    def encode(self, polynomial, *, append=False):
        row = 0
        for term in polynomial:
            self.meter.term(); self.meter.bits(max(1,self.variables))
            if term not in self.index:
                if not append:
                    raise AssertionError('missing source coordinate')
                assert term.bit_count() <= 3
                if len(self.columns) >= self.meter.caps['max_columns']:
                    raise Limit('extended_columns')
                self.guard(new_columns=1, extra=4*max(1,len(self.columns)))
                self.index[term] = len(self.columns)
                self.columns.append(term)
                self.appended.append(term)
                self.meter.work['appended_coordinates'] += 1
            at = self.index[term]
            self.meter.bits(at+1)
            row = self.meter.xor(row,1 << at)
        return row

    def decode_product(self, parent, variable):
        bits = self.rows[parent]
        while bits:
            self.meter.bits(max(1,bits.bit_length())+self.variables)
            bit = bits & -bits
            yield self.columns[bit.bit_length()-1] | (1 << variable)
            bits ^= bit

    def store(self, row):
        if len(self.rows) >= self.meter.caps['max_basis_rows']:
            raise Limit('source_basis_rows')
        assert row and row.bit_length()-1 not in self.pivots
        self.guard(new_row_bits=row.bit_length(),extra=4*(len(self.columns)+len(self.rows)+1))
        self.pivots[row.bit_length()-1] = len(self.rows)
        self.rows.append(row)
        self.row_bits += row.bit_length()
        return len(self.rows)-1

    def normal(self, row):
        witness, remainder = 0, 0
        # A missing high coordinate is moved to the normal form, not used as
        # a stopping condition. All lower present pivots are still reduced.
        while row:
            pivot = row.bit_length()-1
            self.meter.work['pivot_tests'] += 1
            self.meter.bits(max(1,row.bit_length()))
            if pivot in self.pivots:
                rid = self.pivots[pivot]
                row = self.meter.xor(row,self.rows[rid])
                witness = self.meter.xor(witness,1 << rid,'witness')
            else:
                bit = 1 << pivot
                remainder = self.meter.xor(remainder,bit)
                row = self.meter.xor(row,bit)
        return remainder,witness

    def pending(self, polynomial, index):
        self.meter.source()
        self.meter.work['pending_inputs'] += 1
        self.guard(extra=8*(len(self.columns)+len(self.rows)+1)
                   +len(self.rows)*max(1,len(self.rows).bit_length()))
        row = self.encode(polynomial)
        remainder,witness = self.normal(row)
        payload = 8*max(1,(witness.bit_length()+3)//4)+1024
        self.guard(new_row_bits=remainder.bit_length(),
                   extra=payload+8*(len(self.columns)+len(self.rows)+1))
        record = dict(generator_index=index,reduction_mask_hex=format(witness,'x'),
                      new_basis_id=None)
        if remainder:
            record.update(new_basis_id=self.store(remainder),pivot=remainder.bit_length()-1,
                          row_sha256=row_hash(remainder,self.meter))
        self.guard(extra=payload)
        self.saved_bits += payload
        self.pending_records.append(record)


def reconstruct_source(phase_result, trace, meter):
    """Replay only sound retained rows; a prior unfinished attempt is not a row."""
    variables = phase_result['variables']
    if type(variables) is not int or variables < 0:
        raise ValueError('nonnegative source variable count required')
    if variables > meter.caps['max_variables']:
        raise Limit('source_dimensions')
    columns = trace['final_columns']
    c2 = sum(comb(variables,d) for d in range(min(2,variables)+1))
    meter.storage(4*c2*max(1,variables)+8192)
    assert columns[:c2] == monomials(variables,2)
    space = SourceSpace(variables,columns,meter)
    generators = phase_result['normalized_generators']
    assert len(trace['basis_records']) == phase_result['basis_rank']
    for entry in trace['basis_records']:
        meter.source()
        rid = len(space.rows)
        space.guard(extra=8*(len(space.columns)+rid+1))
        assert entry['id'] == rid
        origin = entry['origin']
        if 'generator' in origin:
            terms = generators[origin['generator']]
        else:
            parent,variable = origin['parent'],origin['variable']
            assert 0 <= parent < rid and 0 <= variable < variables
            assert space.rows[parent].bit_length() <= c2
            terms = space.decode_product(parent,variable)
        row = space.encode(terms)
        mask = int(entry['reduction_mask_hex'],16)
        assert mask.bit_length() <= rid
        while mask:
            meter.bits(max(1,mask.bit_length()))
            bit = mask & -mask
            row = meter.xor(row,space.rows[bit.bit_length()-1])
            meter.work['proof_edges'] += 1
            mask ^= bit
        assert row and row.bit_length()-1 == entry['pivot']
        assert columns[entry['pivot']].bit_count() == entry['degree']
        assert row_hash(row,meter) == entry['row_sha256']
        assert space.store(row) == rid
        meter.work['source_rows_reconstructed'] += 1
    assert len(space.rows) == phase_result['basis_rank']
    processed = phase_result['initial_generators_processed']
    assert 0 <= processed <= len(generators)
    for index in range(processed,len(generators)):
        space.pending(generators[index],index)
    return space


def cubic_boundary_preimage(space, observed):
    """Exact kernel of substitution followed by the quotient modulo full S."""
    meter, v = space.meter, space.variables
    if len(observed) > meter.caps['max_observed_bits']:
        raise Limit('observed_bits')
    if meter.caps['max_boundary_degree'] < 3:
        raise Limit('boundary_degree')
    assert all(type(f) is int and 0 <= f < (1 << (v+1)) for f in observed)
    count=sum(comb(len(observed),d) for d in range(min(3,len(observed))+1))
    space.guard(extra=4*len(observed)*(v+1)+4*count*max(1,len(observed))+8192)
    forms = [tuple(([0] if f & 1 else [])+[1 << i for i in range(v) if f >> (i+1) & 1]) for f in observed]
    boundary = monomials(len(observed),3)
    images, kernel, pivots = [], [], {}
    output_bits, pivot_bits = 0, 0
    polynomial_buffer = 4*sum(comb(v,d) for d in range(min(3,v)+1))*max(1,v)+8192
    for j, monomial in enumerate(boundary):
        working = (polynomial_buffer+8*(len(space.columns)+len(space.rows)+len(boundary))
                   +len(space.rows)*max(1,len(space.rows).bit_length()))
        space.guard(extra=2*output_bits+pivot_bits+working)
        polynomial = (0,)
        for variable, form in enumerate(forms):
            if monomial >> variable & 1:
                polynomial = polynomial_product(polynomial,form,meter,v)
        space.guard(extra=2*output_bits+pivot_bits+working)
        translated = space.encode(polynomial,append=True)
        residual,witness = space.normal(translated)
        payload = 8*sum(max(1,(x.bit_length()+3)//4) for x in (translated,residual,witness))+1024
        space.guard(extra=2*(output_bits+payload)+pivot_bits+working)
        image = dict(monomial=monomial,translated_hex=format(translated,'x'),
                     residual_hex=format(residual,'x'),source_mask_hex=format(witness,'x'))
        assert payload == 8*sum(len(image[k]) for k in ('translated_hex','residual_hex','source_mask_hex'))+1024
        output_bits += payload
        images.append(image)
        relation,certificate,value = 1 << j,witness,residual
        while value:
            pivot = value.bit_length()-1
            if pivot not in pivots:
                added = value.bit_length()+relation.bit_length()+certificate.bit_length()+256
                space.guard(extra=2*output_bits+pivot_bits+added+working)
                pivots[pivot]=(value,relation,certificate)
                pivot_bits += added
                break
            old,rel,cert=pivots[pivot]
            value=meter.xor(value,old)
            relation=meter.xor(relation,rel,'witness')
            certificate=meter.xor(certificate,cert,'witness')
        if not value:
            added=8*max(1,(certificate.bit_length()+3)//4)+len(boundary)+1024
            space.guard(extra=2*(output_bits+added)+pivot_bits+working)
            row=dict(boundary_row=relation,source_mask_hex=format(certificate,'x'))
            assert added == 8*len(row['source_mask_hex'])+len(boundary)+1024
            output_bits += added
            kernel.append(row)
        meter.work['boundary_columns'] += 1
    assert len(kernel)+len(pivots)==len(boundary)
    polynomial_output_bits=len(kernel)*len(boundary)*max(1,len(observed))+8192
    space.guard(extra=2*output_bits+pivot_bits+working+polynomial_output_bits)
    relations=[]
    for row in kernel:
        meter.bits(len(boundary)*max(1,row['boundary_row'].bit_length()))
        polynomial=[]
        for i,term in enumerate(boundary):
            if row['boundary_row']>>i&1:
                meter.term()
                polynomial.append(term)
        relations.append(polynomial)
    return dict(observed_forms=observed,boundary_variables=len(observed),boundary_degree=3,
                boundary_monomials=boundary,images=images,kernel_certificates=kernel,
                kernel_rank=len(kernel),image_rank=len(pivots),
                boundary_relations=relations,
                appended_ambient_monomials=space.appended,extended_ambient_columns=len(space.columns),
                pending_source_insertions=space.pending_records,source_basis_rank=len(space.rows),
                output_payload_bound=output_bits+polynomial_output_bits,pivot_workspace_payload=pivot_bits,
                exact_map='substitute final-phase source chart, then full descending-pivot normal form modulo S plus pending inputs')


def tiny_source(variables, generators, sources, *, processed=None):
    """Explicit bounded certificate fixtures, not an arithmetic acquisition."""
    cols = monomials(variables,2)
    if any('parent' in source for source in sources):
        cols = monomials(variables,3)
    index = {m:i for i,m in enumerate(cols)}
    rows, records, pivots = [], [], {}
    for origin in sources:
        if 'generator' in origin:
            terms = generators[origin['generator']]
        else:
            terms = [cols[i] | (1 << origin['variable'])
                     for i in range(rows[origin['parent']].bit_length())
                     if rows[origin['parent']] >> i & 1]
        row = 0
        for term in terms:
            row ^= 1 << index[term]
        reduction = 0
        while row and row.bit_length()-1 in pivots:
            rid = pivots[row.bit_length()-1]
            row ^= rows[rid]; reduction ^= 1 << rid
        if row:
            rid = len(rows); pivot=row.bit_length()-1
            records.append(dict(id=rid,pivot=pivot,degree=cols[pivot].bit_count(),origin=origin,
                reduction_mask_hex=format(reduction,'x'),
                row_sha256=sha256(row.to_bytes((row.bit_length()+7)//8,'little')).hexdigest()))
            rows.append(row);pivots[pivot]=rid
    phase = dict(variables=variables,normalized_generators=[list(g) for g in generators],
                 basis_rank=len(rows),initial_generators_processed=len(generators) if processed is None else processed)
    return phase,dict(final_columns=cols,basis_records=records)


def literal_projection_check(space, projection):
    """Independent exhaustive kernel check only for <=8 boundary columns."""
    assert len(projection['boundary_monomials']) <= 8
    def linear_sum(columns, mask):
        result=0
        for i,column in enumerate(columns):
            if mask>>i&1:
                result ^= column
        return result
    pivot_rows=sorted(space.rows,key=int.bit_length,reverse=True)
    def remainder(row):
        for old in pivot_rows:
            if row>>(old.bit_length()-1)&1:
                row ^= old
        return row
    translated=[int(i['translated_hex'],16) for i in projection['images']]
    for image in projection['images']:
        row,residual,witness=(int(image[k],16) for k in ('translated_hex','residual_hex','source_mask_hex'))
        assert row == residual ^ linear_sum(space.rows,witness)
        assert remainder(row)==residual
    expected={mask for mask in range(1 << len(translated)) if remainder(linear_sum(translated,mask))==0}
    kernel=[r['boundary_row'] for r in projection['kernel_certificates']]
    actual={linear_sum(kernel,mask) for mask in range(1 << len(kernel))}
    assert actual==expected and len(actual)==1 << len(kernel)
    for record in projection['kernel_certificates']:
        assert linear_sum(translated,record['boundary_row'])==linear_sum(space.rows,int(record['source_mask_hex'],16))
    return dict(exhaustive_boundary_vectors=1 << len(translated),kernel_cardinality=len(expected),
                exact_kernel=True,all_image_and_kernel_witnesses=True)


def small_projection_controls():
    declarations=[
        dict(name='absent_cubic_with_lower_reducible_component',v=3,gens=[(3,)],
             sources=[dict(generator=0)],observed=[3,5,9]),
        dict(name='pending_quadratic_inserted_before_projection',v=3,gens=[(3,)],
             sources=[],processed=0,observed=[2,4,8]),
        dict(name='retained_cubic_is_not_discarded',v=3,gens=[(3,)],
             sources=[dict(generator=0),dict(parent=0,variable=2)],observed=[2,4,8]),
        dict(name='AND_affine_substitution',v=3,gens=[(3,4)],
             sources=[dict(generator=0)],observed=[3,4,8]),
        dict(name='constant_observations',v=0,gens=[],sources=[],observed=[1,0])]
    records=[]
    for model in declarations:
        phase,trace=tiny_source(model['v'],model['gens'],model['sources'],processed=model.get('processed'))
        meter=Meter()
        space=reconstruct_source(phase,trace,meter)
        projection=cubic_boundary_preimage(space,model['observed'])
        comparison=literal_projection_check(space,projection)
        if model['name'].startswith('absent'):
            last=projection['images'][-1]
            assert projection['appended_ambient_monomials']==[7]
            assert int(last['translated_hex'],16) ^ int(last['residual_hex'],16) == 1 << space.index[3]
        if model['name'].startswith('pending'):
            assert meter.work['pending_inputs']==1 and projection['source_basis_rank']==1
        if model['name'].startswith('retained'):
            assert projection['kernel_rank']==2
        records.append(dict(declaration=model,source_phase=phase,source_trace=trace,
                            projection=projection,work=meter.work,comparison=comparison))
    resources=[]
    phase,trace=tiny_source(3,[(3,)],[dict(generator=0)])
    for cap,value in [('max_variables',2),('max_columns',6),('max_basis_rows',0),
                      ('max_source_insertions',0),('max_term_visits',0),('max_xors',0),
                      ('max_bit_work',0),('max_logical_bits',0),('max_observed_bits',2),
                      ('max_boundary_degree',2)]:
        meter=None
        try:
            meter=Meter({cap:value})
            space=reconstruct_source(phase,trace,meter)
            cubic_boundary_preimage(space,[2,4,8])
            raise AssertionError('expected cap exit')
        except Limit as exc:
            resources.append(dict(override={cap:value},status='resource_limit',reason=exc.reason,
                                  work=None if meter is None else meter.work))
    return dict(projection_controls=records,resource_controls=resources,all_passed=True)


def affine_candidates(variables, equations, *, cap, helper):
    meter=helper.Meter(BOUNDARY_CAPS)
    try:
        width=variables+1
        meter.storage(8*width*width+cap*width+8192)
        rows=[]
        for poly in equations:
            meter.bits(len(poly)*max(1,variables))
            if all(term.bit_count()<=1 for term in poly):
                row=0
                for term in poly:
                    meter.bump('term_visits')
                    column=0 if term==0 else term.bit_length()
                    row=meter.xor(row,1 << column)
                rows.append(row)
        basis=helper.basis_of(rows,meter)
        if 0 in basis:
            return dict(status='complete',points=[],dimension=None,reason='contradiction',work=meter.work)
        free=[i for i in range(variables) if i+1 not in basis]
        chart=[helper.reduce_row(1 << (i+1),basis,meter) for i in range(variables)]
        count=1 << len(free)
        if count>cap:
            return dict(status='resource_limit',reason='affine_candidate_cap',dimension=len(free),
                        candidate_count=count,chart=chart,work=meter.work)
        points=[]
        for mask in range(count):
            ambient=sum(((mask>>j)&1) << (i+1) for j,i in enumerate(free))
            meter.bits(variables*max(1,variables))
            point=sum((((row&1)^((row&ambient).bit_count()&1))) << i for i,row in enumerate(chart))
            points.append(point)
        return dict(status='complete',reason='small_affine_cover',points=points,
                    dimension=len(free),chart=chart,work=meter.work)
    except helper.Limit as exc:
        return dict(status='resource_limit',reason=exc.reason,work=meter.work)


def verify_candidates(public, circuit, candidates, method, helper):
    """At most the declared affine/flat bound; integer/circuit checks retained."""
    meter=helper.Meter(BOUNDARY_CAPS)
    N,alpha,beta=public['N'],public['alpha'],public['beta']
    limit=CAPS['max_affine_candidates'] if method=='affine_cover' else min(
        CAPS['max_flat_candidates'],sum(comb(alpha,j) for j in range(min(2,alpha)+1)))
    if len(candidates)>limit:
        return dict(status='resource_limit',reason='candidate_count',factor_pairs=[],caps=BOUNDARY_CAPS,work=meter.work)
    records,factors=[],[]
    variables=circuit['variables']
    meter.storage(16*(variables+len(candidates)*(N.bit_length()+16))+8192)
    try:
        for x in sorted(candidates):
            record=dict(candidate=x,accepted=False)
            meter.bits(4*N.bit_length()**2+8*max(1,variables))
            if not 1<x<N or x.bit_length()!=alpha:
                record['reason']='range_or_length'
                records.append(record)
                continue
            q,remainder=divmod(N,x)
            record.update(quotient=q,remainder=remainder)
            if remainder or q.bit_length()!=beta:
                record['reason']='division_or_cofactor_length'
                records.append(record)
                continue
            assignment=0
            for value,indices in ((x,circuit['x_variables']),(q,circuit['y_variables'])):
                for i,index in enumerate(indices):
                    meter.bits(4*max(1,variables))
                    assignment |= ((value>>i)&1) << index
            for gate in circuit['gates']:
                meter.bits(8*max(1,variables))
                if gate['kind'] in ('xor3','majority'):
                    total=sum((assignment>>i)&1 for i in gate['inputs'])
                    value=total%2 if gate['kind']=='xor3' else total//2
                else:
                    a,b=(assignment>>gate['a'])&1,(assignment>>gate['b'])&1
                    value=a&b if gate['kind']=='and' else a^b
                assignment |= value << gate['output']
            valid=True
            for poly in circuit['equations']:
                value=0
                for term in poly:
                    meter.bump('term_visits');meter.bits(4*max(1,variables))
                    value ^= int(assignment&term==term)
                valid &= value==0
            record.update(original_wire_assignment=assignment,original_equations_valid=valid)
            if valid:
                record.update(accepted=True,reason='checked_integer_factor_and_original_circuit')
                factors.append([x,q])
            else:
                record['reason']='original_equation_failure'
            records.append(record)
        return dict(status='factor_found' if factors else 'complete_no_factor',method=method,
                    candidate_limit=limit,more_than_old_sixteen=len(candidates)>16,
                    records=records,factor_pairs=factors,caps=BOUNDARY_CAPS,work=meter.work)
    except helper.Limit as exc:
        return dict(status='factor_found' if factors else 'resource_limit',reason=exc.reason,
                    method=method,records=records,factor_pairs=factors,caps=BOUNDARY_CAPS,work=meter.work)


def public_continuation(public, circuit, source_chart, phase_result, trace, meter, helper):
    """Only public N/circuit/chart/certificates enter this function."""
    result=dict(public_parameters=public,source_variables=phase_result['variables'],
                inherited_phase_status=phase_result['status'],inherited_phase_reason=phase_result['reason'],
                fixed_boundary_degree=3,source_caps=meter.caps,boundary_caps=BOUNDARY_CAPS,
                no_factors_supplied=True)
    try:
        source=reconstruct_source(phase_result,trace,meter)
        result['reconstruction_work']=dict(meter.work)
        result['source_summary']=dict(original_basis_rank=phase_result['basis_rank'],
            extended_basis_rank=len(source.rows),original_columns=len(trace['final_columns']),
            coefficient_payload_bits=source.row_bits,
            processed_initial_generators=phase_result['initial_generators_processed'],
            pending_initial_generators=len(phase_result['normalized_generators'])-phase_result['initial_generators_processed'])
        observed=[source_chart[i] for i in circuit['x_variables']]
        boundary=cubic_boundary_preimage(source,observed)
        result['boundary']=boundary
        result['source_and_projection_work']=dict(meter.work)
        # The large reconstructed coefficient table is no longer needed.
        del source
        meter.storage(2*boundary['output_payload_bound']+4*BOUNDARY_CAPS['max_logical_bits'])
        result['source_and_projection_work']=dict(meter.work)
        equations=boundary['boundary_relations']
        alpha=public['alpha']
        closure=helper.saturated_space(alpha,3,equations,caps=BOUNDARY_CAPS)
        result['closure']=closure
        if closure['status']!='complete':
            return dict(result,status='inconclusive',reason='boundary_closure_cap',factor_pairs=[])
        completion=helper.complete(alpha,3,closure['polynomials'],caps=BOUNDARY_CAPS)
        result['flat_completion']=completion
        cover=affine_candidates(alpha,closure['polynomials'],cap=CAPS['max_affine_candidates'],helper=helper)
        result['affine_readout']=cover
        if cover['status']=='complete':
            candidates,method=cover['points'],'affine_cover'
        elif completion['status']=='complete':
            limit=min(CAPS['max_flat_candidates'],sum(comb(alpha,j) for j in range(min(2,alpha)+1)))
            spectral=helper.points(completion,max_candidates=limit,caps=BOUNDARY_CAPS)
            result['spectral_readout']=spectral
            if spectral['status']!='complete':
                return dict(result,status='inconclusive',reason='spectral_readout_cap',factor_pairs=[])
            candidates,method=spectral['points'],'flat_operators'
        else:
            return dict(result,status='inconclusive',reason='nonflat_or_completion_cap',factor_pairs=[])
        checked=verify_candidates(public,circuit,candidates,method,helper)
        result['candidate_verification']=checked
        return dict(result,status='factor_found' if checked['factor_pairs'] else 'inconclusive',
                    reason=checked.get('reason',checked['status']),method=method,
                    factor_pairs=checked['factor_pairs'])
    except Limit as exc:
        return dict(result,status='inconclusive',reason='source_projection_'+exc.reason,
                    source_and_projection_work=dict(meter.work),factor_pairs=[])


def small_degree_controls(helper, projection_controls):
    controls=[]
    models=[(r['projection']['boundary_variables'],r['projection']['boundary_relations'],r['declaration']['name'])
            for r in projection_controls['projection_controls']]
    models.append((4,[[7]],'four_variable_cubic_nonflat'))
    for variables,equations,label in models:
        closure=helper.saturated_space(variables,3,equations,caps=BOUNDARY_CAPS)
        assert closure['status']=='complete'
        complete=helper.complete(variables,3,closure['polynomials'],caps=BOUNDARY_CAPS)
        def solutions(polys):
            return [x for x in range(1 << variables) if all(
                sum(int(t&x==t) for t in poly)%2==0 for poly in polys)]
        before,after=solutions(equations),solutions(closure['polynomials'])
        assert before==after
        points=None
        if complete['status']=='complete':
            points=helper.points(complete,max_candidates=64,caps=BOUNDARY_CAPS)
            assert points['status']=='complete' and points['points']==before
        else:
            assert complete['status']=='not_flat'
        controls.append(dict(name=label,variables=variables,equations=equations,
                            closure=closure,completion=complete,spectral=points,literal_points=before))
    assert controls[-1]['completion']['status']=='not_flat'
    return controls


def read_plain_json(path, meter, *, maximum=16*1024*1024):
    path=Path(path)
    size=path.stat().st_size
    if size>maximum:
        raise Limit('plain_metadata_bytes')
    meter.storage(24*size+8192)
    raw=path.read_bytes()
    meter.bits(16*size)
    data=json.loads(raw)
    descriptor=dict(filename=path.name,bytes=size,sha256=sha256(raw).hexdigest(),
                    retained_scalar_payload_bound=8*size)
    return data,descriptor


def input_controls():
    import tempfile
    records=[]
    with tempfile.TemporaryDirectory(prefix='higher-boundary-input-') as directory:
        path=Path(directory)/'small.json.gz'
        path.write_bytes(gzip.compress(json.dumps({'values':[0,1,2]}).encode(),mtime=0))
        meter=Meter()
        value,descriptor=read_gzip_json(path,meter)
        assert value=={'values':[0,1,2]}
        records.append(dict(status='complete',descriptor=descriptor,work=meter.work))
        for cap,value in [('max_gzip_bytes',0),('max_decoded_bytes',1),('max_logical_bits',1)]:
            meter=Meter({cap:value})
            try:
                read_gzip_json(path,meter)
                raise AssertionError('expected input cap')
            except Limit as exc:
                records.append(dict(override={cap:value},status='resource_limit',reason=exc.reason,work=meter.work))
    return records


def post_result_diagnostics(answer, fixture_record):
    cert=fixture_record['certification']
    p,q=cert['p'],cert['q']
    assert p*q==answer['public_parameters']['N']
    report=dict(factor_pair=[p,q],boundary_evaluations=0,closure_evaluations=0,
                flat_evaluations=0,factors_used_only_after_public_return=True)
    for name,key,counter in [('boundary','boundary_relations','boundary_evaluations'),
                             ('closure','polynomials','closure_evaluations'),
                             ('flat_completion','polynomials','flat_evaluations')]:
        for poly in answer.get(name,{}).get(key,[]):
            for value in (p,q):
                assert sum(int(term&value==term) for term in poly)%2==0
                report[counter]+=1
    if answer.get('spectral_readout',{}).get('status')=='complete':
        assert p in answer['spectral_readout']['points'] and q in answer['spectral_readout']['points']
    for a,b in answer.get('factor_pairs',[]):
        assert a*b==p*q and {a,b}=={p,q}
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--small-only',action='store_true')
    args=parser.parse_args()
    import degree_flat_completion as helper
    projection_controls=small_projection_controls()
    degree_controls=small_degree_controls(helper,projection_controls)
    bounded=dict(projection=projection_controls,degree=degree_controls,inputs=input_controls())
    if args.small_only:
        print(json.dumps(dict(status='passed',projection=5,projection_caps=10,degree=6,input_controls=4)))
        return
    if args.output is None:
        parser.error('--output is required for the four declared continuations')
    common=Meter()
    manifest_path=HERE/'results/geometric-quadratic-family-manifest.json'
    audit_path=HERE/'results/geometric-quadratic-family-audit.json'
    manifest,manifest_binding=read_plain_json(manifest_path,common)
    common.resident_bits+=manifest_binding['retained_scalar_payload_bound']
    audit,audit_binding=read_plain_json(audit_path,common)
    common.resident_bits+=audit_binding['retained_scalar_payload_bound']
    assert audit['all_passed'] and audit['producer_result_sha256']==manifest['uncompressed_sha256']
    source_path=HERE/'results/geometric-quadratic-family-checks.json.gz'
    archived,archive_binding=read_gzip_json(source_path,common,decoded_cap=CAPS['max_family_decoded_bytes'])
    common.resident_bits+=archive_binding['retained_scalar_payload_bound']
    assert archive_binding['compressed_sha256']==manifest['compressed_sha256']
    assert archive_binding['decoded_sha256']==manifest['uncompressed_sha256']
    assert archived['source_sha256']==manifest['producer_source_sha256']==audit['producer_source_sha256']
    inherited_source=HERE/'geometric_quadratic_family.py'
    assert sha256(inherited_source.read_bytes()).hexdigest()==archived['source_sha256']
    fixture_path=HERE/archived['fixture']['path']
    fixture_bytes=fixture_path.read_bytes()
    assert sha256(fixture_bytes).hexdigest()==archived['fixture']['sha256']
    # This dictionary is used only by post_result_diagnostics, after each
    # complete public continuation. No factor-bearing field is passed below.
    fixture=json.loads(fixture_bytes)
    declarations=[]
    for index,N,tree,phase_index in CASES:
        trial=archived['trials'][index]
        assert trial['public_parameters']['N']==N and trial['public_parameters']['tree_seed']==tree
        assert trial['status']=='inconclusive'
        phase=trial['geometric']['phases'][-1]
        assert phase['index']==phase_index and phase['result']['status']=='resource_limit'
        declarations.append(dict(source_trial=index,N=N,tree_seed=tree,final_phase=phase_index,
            source_variables=phase['result']['variables'],source_basis_rank=phase['result']['basis_rank'],
            source_columns=phase['result']['active_columns'],prior_reason=trial['reason'],
            boundary_degree=3,observed_bits=trial['public_parameters']['alpha'],
            affine_candidate_cap=16,flat_candidate_bound=min(64,sum(comb(trial['public_parameters']['alpha'],j) for j in range(3)))))
    results=[]
    saved=dict(schema='higher-boundary-completion-v1',
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        dependencies={Path(helper.__file__).name:sha256(Path(helper.__file__).read_bytes()).hexdigest()},
        inherited_manifest=manifest_binding,inherited_independent_audit=audit_binding,
        inherited_archive=archive_binding,inherited_producer_source_sha256=archived['source_sha256'],
        common_input_work=common.work,common_retained_input_payload=common.resident_bits,
        inherited_driver_extra_work=archived['driver_validation_repair'],
        declared_cases=declarations,source_caps=CAPS,boundary_caps=BOUNDARY_CAPS,
        policies=dict(fixed_degree=3,pending_generators='insert every unprocessed initial generator',
            observed='final phase source_chart, never last readout affine reduction',
            absent_columns='append exact coordinates and preserve nonpivot residues',
            source_space='full certified cubic S plus pending inputs, not low quadratic R',
            affine_candidate_cap=16,flat_bound='min(64,1+alpha+binom(alpha,2))',
            no_assignment_enumeration_in_public_readout=True,no_cap_rescue=True),
        small_checks=bounded,trials=results,grid_status='declared_not_started',completed_trials=0)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')
    for declaration in declarations:
        index=declaration['source_trial']
        old=archived['trials'][index]
        final=old['geometric']['phases'][-1]
        descriptor=final['result']['proof_artifact']
        proof_path=HERE/'results'/descriptor['directory']/descriptor['filename']
        meter=Meter(resident_bits=common.resident_bits)
        print('Starting fixed cubic boundary',index,old['public_parameters'],flush=True)
        try:
            trace,binding=read_gzip_json(proof_path,meter)
            assert binding['compressed_sha256']==descriptor['sha256']
            meter.resident_bits+=binding['retained_scalar_payload_bound']
            answer=public_continuation(old['public_parameters'],old['circuit'],final['source_chart'],
                                       final['result'],trace,meter,helper)
            answer['source_proof_binding']=binding
        except Limit as exc:
            answer=dict(public_parameters=old['public_parameters'],status='inconclusive',
                        reason='source_input_'+exc.reason,factor_pairs=[],source_and_projection_work=meter.work)
        answer.update(source_trial_index=index,source_phase_index=final['index'],
            inherited_status=old['status'],inherited_reason=old['reason'],
            inherited_work=dict(construction=old['construction_work'],prefix=old['prefix']['work'],
                residual_rebuild=old.get('residual_rebuild',{}).get('work'),
                inference=old['geometric']['aggregate_work'],readout=old['readout_work']),
            no_prior_cap_reclassification=True)
        fixture_record=next(r for r in fixture['records'] if r['N']==old['public_parameters']['N'])
        answer['post_result_diagnostics']=post_result_diagnostics(answer,fixture_record)
        results.append(answer)
        saved['completed_trials']=len(results);saved['grid_status']='running'
        saved['summary']=[dict(N=t['public_parameters']['N'],tree_seed=t['public_parameters']['tree_seed'],
            prior_reason=t['inherited_reason'],status=t['status'],reason=t['reason'],
            kernel_rank=t.get('boundary',{}).get('kernel_rank'),
            closure_status=t.get('closure',{}).get('status'),
            flat_status=t.get('flat_completion',{}).get('status'),
            flatness_defect=t.get('flat_completion',{}).get('flatness_defect'),
            method=t.get('method'),factor_pairs=t.get('factor_pairs',[])) for t in results]
        args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')
        print('Completed',index,saved['summary'][-1],flush=True)
        if 'trace' in locals():
            del trace
    saved['grid_status']='complete';saved['all_declared_cases_retained']=len(results)==4
    args.output.write_text(json.dumps(saved,indent=2,sort_keys=True)+'\n')


if __name__=='__main__':
    main()
