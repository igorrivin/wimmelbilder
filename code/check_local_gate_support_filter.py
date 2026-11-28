"""Independent declaration-gated controls; no calls on import.

The source and finite manifest require review before preparation/declaration,
then separate authorization before either numerical phase.
"""
from collections import Counter
import argparse
import json
import math
from pathlib import Path
import random
import time

import clipped_gate_prefix as clipped
import local_gate_support_filter as filtered
import check_compact_mask_evaluator as reference
import check_gate_prefix as gate_reference


COUNTS=dict(small_regular=115,invalid=12,resource=24,small=151,wide=12)
AUDIT_CAPS=dict(reference.AUDIT_CAPS,max_reference_operations=100000000,
    max_literal_iterations=20000000,max_audit_bit_work=10**18,
    max_payload_bits=1000000000,max_literal_length=256)


class Audit(reference.Audit):
    def __init__(self,caps=None):
        super().__init__(AUDIT_CAPS if caps is None else caps)
        self.active=None; self.prefix=[]; self.nested=[]

    def charge(self,kind,count=1,bit_cost=1,*,unit=None):
        super().charge(kind,count,bit_cost if unit is None else unit)

    def reserve(self,bits):
        super().reserve(bits)
        self['combined_reference_peak_bits']=max(self['combined_reference_peak_bits'],self['live_bits'])

    def adopt_gate(self,child):
        self['nested_gate_operations']+=child['operations']
        self['nested_gate_bit_work']+=child['bit_work']
        self['reference_operations']+=child['operations']
        self['selected_bit_work']+=child['bit_work']
        if self['reference_operations']>self.caps['max_reference_operations']:
            raise reference.AuditLimit('max_reference_operations')
        if self['selected_bit_work']>self.caps['max_audit_bit_work']:
            raise reference.AuditLimit('max_audit_bit_work')


class GateAudit(gate_reference.Audit):
    """Frozen reference arithmetic with an additional remaining-parent guard."""
    def __init__(self,parent):
        super().__init__(); self.parent=parent

    def charge(self,key,amount=1,unit=1):
        super().charge(key,amount,unit)
        if self.parent['reference_operations']+self['operations']>self.parent.caps['max_reference_operations']:
            raise reference.AuditLimit('nested_max_reference_operations')
        if self.parent['selected_bit_work']+self['bit_work']>self.parent.caps['max_audit_bit_work']:
            raise reference.AuditLimit('nested_max_audit_bit_work')

    def reserve(self,bits):
        super().reserve(bits)
        if self.parent['live_bits']+bits>self.parent.caps['max_payload_bits']:
            raise reference.AuditLimit('nested_max_payload_bits')
        self.parent['combined_reference_peak_bits']=max(
            self.parent['combined_reference_peak_bits'],self.parent['live_bits']+bits)


def feature(h,a,r):
    return dict(h=h,translation=a,length=r)


def case(label,operation,args,*,category='regular',override=None,**extra):
    defaults=clipped.DEFAULT_CAPS if operation=='clip' else filtered.DEFAULT_CAPS
    return dict(label=label,operation=operation,arguments=args,category=category,
                caps=dict(defaults,**(override or {})),**extra)


def proposed_cases():
    """Recipe acquisition only; call only in the later declared metadata stage."""
    small=[]; wide=[]
    for h in (3,4):
        K=1<<h
        fs=[feature(h,a,r) for a in range(1,K,2) for r in range(K//2)]
        regions=[[[0,K]],[[0,K//2]],[[0,3],[K-3,K]]]
        for z in range(4):
            for start in range(0,len(fs),8):
                small.append(case(f'clip-h{h}-z{z}-batch{start}','clip',
                    [h,4,z,fs[start:start+8],regions]))
            small.append(case(f'clip-boundaries-h{h}-z{z}','clip',
                [h,4,z,[feature(h,1,1),feature(h,-1,K//4)],
                 [[[2,3]],[[3,4]],[]]]))
    for N in range(9,32,2):
        h=N.bit_length(); M=1<<(h-2)
        fs=[feature(h,a,r) for a in (1,-1) for r in (0,1,2,M,2*M-1)]
        for seed in (0,1):
            small.append(case(f'filter-N{N}-seed{seed}','filter',[N,fs,seed,8]))
        for point in (0,1,2):
            small.append(case(f'filter-N{N}-point{point}','fixed',[N,fs,point,8]))
    small.extend([
        case('empty-clip-catalogue','clip',[3,4,2,[],[[[0,8]],[]]]),
        case('empty-clip-regions','clip',[3,4,2,[feature(3,1,1)],[]]),
        case('empty-filter','filter',[9,[],0,8]),
        case('duplicate-zero-filter','filter',[9,[feature(4,1,1),feature(4,1,1),
            feature(4,-1,0),feature(4,1,8)],0,8]),
        case('full-only-collision','fixed',[9,[feature(4,1,4)],1,8],
             semantic='full_only_loss'),
        case('false-localization','fixed',[9,[feature(4,1,4),feature(4,1,1)],1,8],
             semantic='false_positive'),
        case('lost-localization','fixed',[9,[feature(4,1,3),feature(4,1,4)],0,8],
             semantic='false_negative')])
    f=feature(4,1,1); clipargs=[4,4,2,[f],[[[0,16]]]]
    bad=[('negative-degree','clip',[4,-1,0,[f],[]]),
         ('negative-point','clip',[4,4,-1,[f],[]]),
         ('overlarge-point','clip',[4,4,16,[f],[]]),
         ('none-point','clip',[4,4,None,[f],[]]),
         ('touching','clip',[4,4,2,[f],[[[0,3],[3,7]]]]),
         ('reversed','clip',[4,4,2,[f],[[[7,3]]]]),
         ('mixed-width','clip',[4,4,2,[feature(3,1,1)],[]]),
         ('even-N','filter',[10,[f],0,8]),
         ('error-zero','filter',[9,[f],0,0]),
         ('seed-string','filter',[9,[f],'seed',8]),
         ('fixed-overlarge','fixed',[9,[f],1<<64,1])]
    for label,op,args in bad:
        small.append(case('invalid-'+label,op,args,category='invalid',expected='invalid',
                          zero_gate_calls=True))
    unknown=case('invalid-cap','clip',clipargs,category='invalid',expected='raised')
    unknown['caps']={'unknown_cap':1}; small.append(unknown)
    lower_caps=[('integer',dict(max_integer_bits=0)),('width',dict(max_word_bits=3)),
        ('features',dict(max_features=0)),('regions',dict(max_regions=0)),
        ('intervals',dict(max_intervals_per_region=0)),('pieces',dict(max_pieces=0)),
        ('gate-calls',dict(max_gate_calls=0)),('gate-payload',dict(max_gate_child_payload_bits=0)),
        ('gf-calls-zero',dict(max_gf_calls=0)),('gf-calls-one',dict(max_gf_calls=1)),
        ('requests',dict(max_total_gf_requests=0)),('side-payload',dict(max_side_payload_bits=0)),
        ('gf-operations',dict(max_gf_field_operations=0)),('certificate',dict(max_certificate_bits=0)),
        ('payload',dict(max_payload_bits=0)),('work',dict(max_bit_work=0)),
        ('batch-zero',dict(max_gf_batch_size=0))]
    for label,override in lower_caps:
        small.append(case('cap-'+label,'clip',clipargs,category='cap',override=override,
                          expected='resource_limit'))
    for label,op,args,override in [
        ('seed','filter',[9,[f],1,1],dict(max_seed_bits=0)),
        ('error','filter',[9,[f],0,1],dict(max_error_bits=0)),
        ('field','fixed',[9,[f],0,1],dict(max_field_dimension=7)),
        ('columns-zero','fixed',[9,[f],0,1],dict(max_linear_columns=0)),
        ('steps-zero','fixed',[9,[f],0,1],dict(max_linear_steps=0)),
        ('columns-four','fixed',[9,[f],0,1],dict(max_linear_columns=4)),
        ('columns-five','fixed',[9,[f],0,1],dict(max_linear_columns=5))]:
        small.append(case('cap-'+label,op,args,category='cap',override=override,
                          expected='resource_limit'))
    for h in (2048,4096):
        K=1<<h; M=K//4
        fs=[feature(h,a,r) for a in (1,-1) for r in (0,1,M,2*M-1)]
        for N in (K//2+3,K-3):
            # Deliberate integer-only metadata recipe; no helper invocation.
            S=math.isqrt(N); L=(N+S-1)//S; U=N//2+1
            regions=[[[0,K]],[[0,2],[S+1,K]],[[0,L],[U,K]]]
            for z in (0,1,2):
                wide.append(case(f'wide-h{h}-N{N%8}-z{z}','clip',
                    [h,4,z,fs,regions],category='wide',numerator=N))
    assert len(small)==COUNTS['small'] and len(wide)==COUNTS['wide']
    assert sum(c['category']=='regular' for c in small)==COUNTS['small_regular']
    return dict(small=small,wide=wide)


def invoke(c):
    """Not called by import or recipes; reserved for the future declared driver."""
    method={'clip':clipped.evaluate_gate_restrictions,'filter':filtered.local_gate_support_filter,
            'fixed':filtered._local_filter_at_point}[c['operation']]
    return method(*c['arguments'],caps=c['caps'])


def literal_mask(f,audit):
    h,a,r=(f[k] for k in ('h','translation','length'))
    assert h<=5
    K=1<<h; r%=K//2
    audit.charge('literal_inverse',bit_cost=128*(h+128)**3)
    inverse=pow(a,-1,K); inv3=pow(3,-1,K)
    out=[]
    for x in range(1,K,2):
        y=inverse*x%K; value=0
        for _ in range(r):
            audit.charge('literal_iterations',bit_cost=32*(h+128)**2)
            value^=int(y%8 in (1,3) and K<=3*y<2*K)
            y=(inv3*y)%K
        out.append(value)
    return out


def member(x,regions):
    return any(L<=x<U for L,U in regions)


def polynomial(bits,point,field):
    value=0
    for bit in reversed(bits):
        field.audit.charge('literal_polynomial_steps')
        value=field.add(field.mul(value,point),bit)
    return value


def geometric(point,n,field):
    """Independent suffix recursion by binary concatenation, including zero/one."""
    field.audit.charge('geometric_integer_control',bit_cost=32*(n.bit_length()+128)**2)
    power,total=point,1; answer=0; factor=1
    while n:
        if n&1:
            answer=field.add(answer,field.mul(factor,total)); factor=field.mul(factor,power)
        n//=2
        if n:
            total=field.add(total,field.mul(power,total)); power=field.mul(power,power)
    return answer


def interval_value(L,U,point,field):
    if L>=U: return 0
    return field.mul(field.power(point,L),geometric(point,U-L,field))


def wide_bands(f,audit):
    h,a,r=(f[k] for k in ('h','translation','length')); K=1<<h; M=K//4
    audit.charge('wide_band_acquisition',bit_cost=128*(h+r.bit_length()+128)**2)
    a%=K; r%=2*M
    assert a in (1,K-1) and r in (0,1,M,2*M-1)
    if r==0: bands=[]
    elif r==M: bands=[(0,K)]
    elif r==1: bands=[((K+2)//3,(2*K+2)//3)]
    else: bands=[(((3*q+1)*K+8)//9,((3*q+2)*K+8)//9) for q in range(3)]
    residues=(1,3)
    if a==K-1:
        bands=[(K-U+1,K-L+1) for L,U in reversed(bands)]
        residues=(5,7)
    return bands,residues


def wide_value(f,region,point,field):
    bands,residues=wide_bands(f,field.audit); h=f['h']; total=0
    z4=field.power(point,4)
    for L,U in bands:
        for A,B in region:
            for t in residues:
                field.audit.charge('wide_clip_reference',bit_cost=128*(h+128)**2)
                low=max(0,-(-(max(L,A)-t)//8))
                high=-(-(min(U,B)-t)//8)
                if low<high:
                    term=field.mul(field.power(point,(t-1)//2),interval_value(low,high,z4,field))
                    total=field.add(total,term)
    return total


def raw_value(req,field,wide):
    if not wide: return reference.literal_value(req,field)
    n=req['modulus']; a=req['slope']%n; b=req['offset']; L,U=req['L0'],req['U0']
    if a>n//2: a-=n
    field.audit.charge('bounded_raw_band_acquisition',bit_cost=128*(n.bit_length()+128)**2)
    assert abs(a)<=9 and a!=0
    if L>=U: return 0
    v0,v1=a*L+b,a*(U-1)+b
    q0,q1=min(v0,v1)//n,max(v0,v1)//n
    assert q1-q0+1<=32
    total=0
    for q in range(q0,q1+1):
        field.audit.charge('bounded_raw_band',bit_cost=128*(n.bit_length()+128)**2)
        lo=q*n+req['L1']; hi=q*n+req['U1']
        if a>0:
            lower=max(L,-(-(lo-b)//a)); upper=min(U,-(-(hi-b)//a))
        else:
            lower=max(L,(b-hi)//(-a)+1); upper=min(U,(b-lo)//(-a)+1)
        total=field.add(total,interval_value(lower,upper,req['point'],field))
    return total


def combine(columns,coefficients,audit):
    value=0
    for i,column in enumerate(columns):
        audit.charge('coefficient_image',bit_cost=max(1,column.bit_length())+len(columns)+128)
        if (coefficients>>i)&1: value^=column
    return value


def rank(columns,audit):
    """Independent lowest pivots; no producer elimination helper."""
    basis={}
    for column in columns:
        while column:
            audit.charge('reference_binary_reduction',bit_cost=column.bit_length()+128)
            pivot=(column&-column).bit_length()-1
            if pivot not in basis: basis[pivot]=column; break
            column^=basis[pivot]
    return len(basis)


def local_rank(full,outside,audit):
    assert len(full)<=10
    images=[]
    for c in range(1<<len(full)):
        audit.charge('literal_iterations')
        if combine(outside,c,audit)==0: images.append(combine(full,c,audit))
    return rank(images,audit)


def replay_elimination(record,columns,origins,audit):
    rows=record['columns']; assert len(rows)<=len(columns)
    assert record['input_count']==len(columns)
    completed=[]; pivots={}
    for i,row in enumerate(rows):
        assert row['index']==i and row['input_value']==columns[i] and row['input_original']==origins[i]
        assert row['input_coefficients']>> (i+1)==0
        assert (row['input_coefficients']>>i)&1
        assert row['value']==combine(columns,row['input_coefficients'],audit)
        assert row['original_coefficients']==combine(origins,row['input_coefficients'],audit)
        if row['state']=='reducing':
            assert i==len(rows)-1 and record['state']!='complete'
            continue
        completed.append(row)
        if row['state']=='basis':
            assert row['value'] and row['pivot']==row['value'].bit_length()-1
            assert row['pivot'] not in pivots; pivots[row['pivot']]=row
        else: assert row['state']=='kernel' and row['value']==0
    assert record['basis']==[r for r in completed if r['state']=='basis']
    assert record['kernel']==[r for r in completed if r['state']=='kernel']
    if record['state']=='complete':
        assert len(completed)==len(columns)
        assert record['rank']==rank(columns,audit)==len(record['basis'])
        assert record['nullity']==len(columns)-record['rank']==len(record['kernel'])


def replay(result,audit,wide=False):
    cert=result['certificate']; work=result['work']
    audit.reserve(4096+128*(len(cert['pieces'])+len(cert['features'])+1))
    assert work['gram_calls']==work['square_root_calls']==work['domain_points_enumerated']==0
    assert work['bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work')
        and k not in ('gate_selected_bit_work','gf_selected_bit_work'))
    assert work['gate_calls']==len(cert['gate_calls'])
    assert work['gf_calls']==len(cert['gf_stages'])
    returned_gate=[x for x in cert['gate_calls'] if 'result' in x]
    assert work['gate_selected_bit_work']==sum(x['result']['work']['bit_work'] for x in returned_gate)
    for row in returned_gate:
        audit.active=dict(stage='gate_replay',feature=row['feature'])
        audit.reserve(65536)
        nested=GateAudit(audit); entry=dict(state='entered',work=nested)
        audit.nested.append(entry)
        try: gate_reference.replay(row['result'],nested)
        finally:
            entry.update(state='returned_or_interrupted',work=dict(nested),
                retained_power_entries=len(nested.power_cache),retained_root_entries=len(nested.root_cache))
            audit.adopt_gate(nested)
    for piece in cert['pieces']:
        audit.charge('clip_piece_replay',bit_cost=128*(cert['h']+128)**2)
        compiled=cert['gate_calls'][piece['feature']]['result']
        L,U=cert['regions'][piece['region']][piece['interval']]; t=piece['residue']
        if piece['kind']=='mask':
            term=compiled['terms'][piece['term']]; req=term['request']
            lo=max(req['L0'],-(-(L-t)//8)); hi=min(req['U0'],-(-(U-t)//8))
            assert t==term['residue'] and piece['prefactor_exponent']==term['prefactor_exponent']
            if piece['request_id'] is not None:
                assert lo<hi and cert['raw_requests'][piece['request_id']]==dict(req,L0=lo,U0=hi)
        else:
            assert piece['kind']=='guard' and compiled['guard_phase']
            assert piece['prefactor_exponent'] in compiled['guard_exponents']
            lo=max(0,-(-(L-t)//8)); hi=min(compiled['guard_length'],-(-(U-t)//8))
        assert (piece['lower'],piece['upper'],piece['empty'])==(lo,hi,lo>=hi)
    observed=sum(r['result']['work']['bit_work'] for r in cert['gf_stages'] if 'result' in r)
    if cert['side_field'] is not None: observed+=cert['side_field']['work']['bit_work']
    assert observed==work['gf_selected_bit_work']
    fields={}; raw=[]
    for row in cert['gf_stages']:
        if 'result' not in row: continue
        audit.active=dict(stage='GF_replay',label=row['label'])
        helper=row['result']; descriptor=helper['field']; hc=helper['certificate']
        assert helper['caps']==row['caps']
        assert helper['work']['bit_work']==sum(v for k,v in helper['work'].items() if k.endswith('_bit_work'))
        assert helper['work']['completed_field_levels']==len(descriptor['polynomials'])
        if not descriptor['polynomials']: continue
        D,polys=reference.q_polynomials(descriptor['polynomials'][-1]['degree'],audit)
        assert descriptor['polynomials']==[dict(degree=2<<i,polynomial=p) for i,p in enumerate(polys)]
        if descriptor['modulus'] is None: continue
        assert descriptor['modulus']==polys[-1] and descriptor['degree']==D
        field=reference.ReferenceField(D,polys[-1],audit)
        fields[D]=field
        # Recurrence/jet prefixes are checked independently; request truth is
        # obtained below from literal or bounded-progression masks.
        reference.replay_evaluations(hc,field)
        requests=hc['requests']
        for j,rr in enumerate(requests):
            req=rr['input']; label=row['label']
            assert label!='field_acquisition'
            expected=dict(cert['raw_requests'][label['start']+j],point=cert['side_field']['transformed_point'])
            assert req==expected
            if rr['state']=='complete':
                assert rr['value']==raw_value(req,field,wide)
        if helper['status']=='complete':
            assert helper['values']==[x['value'] for x in requests]
            if row['state']=='adopted' and row['label']!='field_acquisition': raw.extend(helper['values'])
    assert cert.get('raw_value_prefix',[])==raw[:len(cert.get('raw_value_prefix',[]))]
    if cert['side_field'] is None or 'transformed_point' not in cert['side_field']: return
    side=cert['side_field']; field=fields[side['degree']]; point=side['point']
    assert side['transformed_point']==field.power(point,4)
    assert side['prefactors']==[field.power(point,r) for r in range(4)]
    for group in cert['assemblies']:
        if group['state'] not in ('assembling','complete'): continue
        value=0
        for ident in group['pieces'][:group['completed_pieces']]:
            piece=cert['pieces'][ident]
            if piece['empty']: term=0
            elif piece['kind']=='mask': term=field.mul(side['prefactors'][piece['prefactor_exponent']],raw[piece['request_id']])
            else: term=field.mul(side['prefactors'][piece['prefactor_exponent']],
                interval_value(piece['lower'],piece['upper'],side['transformed_point'],field))
            assert piece['value']==term; value=field.add(value,term)
        assert group['value_prefix']==value
        if group['state']=='complete':
            assert group['completed_pieces']==len(group['pieces']) and group['value']==value
    replay_local_prefix(cert,audit)


def replay_local_prefix(cert,audit):
    local=cert.get('local_filter')
    if local is None or local['columns'] is None: return
    R=len(cert['features']); D=cert['side_field']['degree']
    assert all(g['state']=='complete' for g in cert['assemblies'])
    values=[[cert['assemblies'][3*i+j]['value'] for j in range(3)] for i in range(R)]
    expected=dict(full=[v[0] for v in values],outside_A=[v[1] for v in values],
        outside_B=[v[2] for v in values],stacked=[f|(a<<D)|(b<<(2*D)) for f,a,b in values])
    columns=local['columns']; length=len(columns['full'])
    assert all(columns[k]==v[:length] for k,v in expected.items())
    if local['eliminations']: assert length==R
    origins=[1<<i for i in range(R)]; reduced={}
    base=dict(stacked=expected['stacked'],full_only=expected['full'],
              outside_A=expected['outside_A'],outside_B=expected['outside_B'])
    for record in local['eliminations']:
        name=record['name']
        if name in base: input_columns,labels=base[name],origins
        else:
            suffix=name[-1]; kernel=reduced['outside_'+suffix]['kernel']
            labels=[r['original_coefficients'] for r in kernel]
            input_columns=[combine(expected['stacked'],coef,audit) for coef in labels]
        replay_elimination(record,input_columns,labels,audit); reduced[name]=record
    for loss in local['full_only_losses']:
        assert combine(expected['full'],loss['coefficients'],audit)==0
        assert combine(expected['stacked'],loss['coefficients'],audit)==loss['stacked_image']
        assert loss['lost_by_full_only']==(loss['stacked_image']!=0)
    for loc in local['localizations']:
        name=loc['support']; outside=expected['outside_'+name]
        for image in loc['images']:
            assert combine(outside,image['coefficients'],audit)==0
            assert combine(expected['stacked'],image['coefficients'],audit)==image['stacked_image']
        for candidate in loc['basis_candidates']:
            assert combine(outside,candidate['coefficients'],audit)==candidate['outside_image']==0
            assert combine(expected['stacked'],candidate['coefficients'],audit)==candidate['stacked_image']!=0
        if loc['state']=='complete':
            assert loc['sampled_localized_rank']==reduced['localized_'+name]['rank']
            assert loc['sampled_localized_rank']==loc['outside_kernel_dimension']-loc['stacked_kernel_dimension']


def check_case(c,result,audit):
    """Verify a retained outcome; caller owns audit on failure and all archives."""
    audit.active=dict(stage='case',label=c['label'])
    expected=c.get('expected','complete')
    if c['category']=='wide': assert result['status'] in ('complete','resource_limit')
    else: assert result['status']==expected
    if expected=='raised': return dict(status='raised')
    assert result['caps']==c['caps']
    if c['category']!='invalid':
        args=c['arguments']; cert=result['certificate']
        if c['operation']=='clip': h,required,point,features,regions=args
        else:
            N,features,_,error=args; h=N.bit_length(); S=math.isqrt(N); K=1<<h
            B=[(N+S-1)//S,N//2+1]
            regions=[[[0,K]],[[0,2],[S+1,K]],
                     [[0,K]] if B[0]>=B[1] else [[0,B[0]],[B[1],K]]]
        assert cert['h'] in (None,h)
        assert cert['features']==features[:len(cert['features'])]
        assert cert['regions']==regions[:len(cert['regions'])]
    replay(result,audit,c['category']=='wide')
    if c.get('zero_gate_calls'): assert result['work']['gate_calls']==0
    if result['status']!='complete':
        assert 'values' not in result and 'sampled_full_rank' not in result
        if c['label']=='cap-columns-four':
            assert result['work']['linear_columns']==4 and result['work']['completed_localizations']==0
        if c['label']=='cap-columns-five':
            assert result['work']['linear_columns']==5 and result['work']['completed_localizations']==1
        return dict(status=result['status'],prefix_checked=True)
    cert=result['certificate']; h=cert['h']; K=1<<h
    D,polys=reference.q_polynomials(result['field']['required_degree'],audit)
    assert result['field']['degree']==D and result['field']['modulus']==polys[-1]
    field=reference.ReferenceField(D,polys[-1],audit)
    if c['operation']=='clip':
        assert result['field']['required_degree']==c['arguments'][1] and result['point']==c['arguments'][2]
    else:
        N,_,probe,error=c['arguments']
        required=N.bit_length()+3*len(cert['features'])+error
        assert result['field']['required_degree']==required
        audit.charge('probe_reproduction',bit_cost=32*(D+256))
        expected_point=random.Random(probe).getrandbits(D) if c['operation']=='filter' else probe
        assert result['point']==expected_point
    features=cert['features']; regions=cert['regions']; truth=[]; values=[]
    for f in features:
        if c['category']=='wide':
            values.append([wide_value(f,region,result['point'],field) for region in regions])
        else:
            bits=literal_mask(f,audit)
            masks=[[bit*member(2*i+1,region) for i,bit in enumerate(bits)] for region in regions]
            truth.append([sum(bit<<i for i,bit in enumerate(mask)) for mask in masks])
            values.append([polynomial(mask,result['point'],field) for mask in masks])
    assert [g['value'] for g in cert['assemblies']]==[v for row in values for v in row]
    if c['operation']=='clip':
        assert result['values']==values
        return dict(status='complete',values_verified=sum(len(row) for row in values),
                    oracle='bounded_AP' if c['category']=='wide' else 'literal_orbit')
    local=cert['local_filter']; R=len(features)
    F=[v[0] for v in values]; OA=[v[1] for v in values]; OB=[v[2] for v in values]
    Q=[f|(a<<D)|(b<<(2*D)) for f,a,b in values]
    assert local['columns']==dict(full=F,outside_A=OA,outside_B=OB,stacked=Q)
    origins=[1<<i for i in range(R)]
    base={'stacked':Q,'full_only':F,'outside_A':OA,'outside_B':OB}
    reduced={}
    for record in local['eliminations']:
        name=record['name']
        if name in base: columns,labels=base[name],origins
        else:
            suffix=name[-1]; kernel=reduced['outside_'+suffix]['kernel']
            labels=[r['original_coefficients'] for r in kernel]
            columns=[combine(Q,coef,audit) for coef in labels]
        replay_elimination(record,columns,labels,audit); reduced[name]=record
    assert result['sampled_full_rank']==rank(Q,audit)
    assert result['full_probe_rank']==rank(F,audit)
    actual={}; sampled={}
    for j,name,outside in ((1,'A',OA),(2,'B',OB)):
        actual[name]=local_rank([v[0] for v in truth],[v[j] for v in truth],audit)
        sampled[name]=local_rank(Q,outside,audit)
        reported=result['localizations'][name]
        assert reported['sampled_localized_rank']==sampled[name]
        for row in reported['basis_candidates']:
            assert row['stacked_image']==combine(Q,row['coefficients'],audit)!=0
            assert row['outside_image']==combine(outside,row['coefficients'],audit)==0
    assert result['skip_gram_if_jointly_faithful']==(sampled['A']==0 or sampled['B']==0)
    semantic=c.get('semantic')
    if semantic=='full_only_loss': assert result['full_only_loss_detected'] and rank(F,audit)==0 and rank(Q,audit)==1
    if semantic=='false_positive': assert sampled['A']==1 and actual['A']==0
    if semantic=='false_negative': assert sampled['A']==0 and actual['A']==1
    return dict(status='complete',actual_localized_ranks=actual,sampled_localized_ranks=sampled,
        actual_full_rank=rank([v[0] for v in truth],audit),sampled_full_rank=rank(Q,audit),
        full_probe_rank=rank(F,audit),false_probe_semantic=semantic)


ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'code/results'
PREP=RESULTS/'local-gate-support-filter-preparation.json'
DECL=RESULTS/'local-gate-support-filter-declaration.json'
packaging=gate_reference.packaging
SOURCES=('clipped_gate_prefix.py','local_gate_support_filter.py',
    'check_local_gate_support_filter.py','gate_prefix.py','compact_mask_evaluator.py',
    'inverse_involution_parity.py','check_gate_prefix.py','check_compact_mask_evaluator.py',
    'check_root_lift_packets.py','root_lift_packets.py','check_cell_union_alignment_v2.py')
SPECS=('local-gate-support-filter-plan.md','local-gate-support-filter-controls-plan.md')
FROZEN={
    'clipped_gate_prefix.py':'940dc36a7559661185e605920c9b30b67dde3d9ece9b6cafb3cda7333745a788',
    'local_gate_support_filter.py':'f9926c311fd7647640db3c8a7a16bc92d53a3c71e4d12a56f6bc1e430bfab548',
    'gate_prefix.py':'8cc14daf1634ff52cbf4610590bb9ce0ee3e58495716e9fa4bb4636b956b12bf',
    'compact_mask_evaluator.py':'4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694',
    'inverse_involution_parity.py':'16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
    'check_gate_prefix.py':'94922b1c838c5f0c7a93df606cec683ce174d14cbe1cd5b992cac6e31770fc04',
    'check_compact_mask_evaluator.py':'72820bcaeaf77041340a022655056c806143a86042fa892670737f1871a8daf4',
    'check_root_lift_packets.py':'3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py':'4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'check_cell_union_alignment_v2.py':'12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458'}
DRIVER_CAPS=dict(max_phase_seconds=3600,max_summed_producer_bit_work=10**21,
    max_declaration_bytes=8*1024*1024,max_summary_bytes=8*1024*1024,
    max_record_bytes=64*1024*1024,recipe_acquisition_bit_work=10**9)
POLICY=dict(retries=0,cap_increases=0,
    wide_producer_statuses=['complete','resource_limit'],
    audit_or_packaging_failure='fatal; retain bounded capsule and unattempted labels',
    wide_prerequisite='all 151 small outcomes passed and compressed archive bindings match',
    wide_field_degree=4,wide_filter_calls=0,gram_calls=0,
    phase_time_check='between call/audit/archive boundaries; active calls retain their own work caps',
    scope='Implementation validation, not a target-gain or factoring claim')


def design(io):
    bindings={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items(): assert bindings[name]['sha256']==digest
    io['recipe_acquisition_bit_work']+=DRIVER_CAPS['recipe_acquisition_bit_work']
    io['bit_work']+=DRIVER_CAPS['recipe_acquisition_bit_work']
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('recipe_acquisition')
    return dict(schema='local-gate-support-filter-declaration-v1',sources=bindings,
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),calls=proposed_cases(),counts=COUNTS,
        clipped_caps=clipped.DEFAULT_CAPS,filter_caps=filtered.DEFAULT_CAPS,
        audit_caps=AUDIT_CAPS,nested_gate_caps=gate_reference.CAPS,
        packaging_caps=packaging.CAPS,archive_caps=gate_reference.CAPS,
        driver_caps=DRIVER_CAPS,policy=POLICY)


def prepare():
    path=RESULTS/'local-gate-support-filter-preparation-artifacts'
    failure=RESULTS/'local-gate-support-filter-preparation-failure.json'
    if any(p.exists() for p in (PREP,path,failure)): raise FileExistsError('fresh preparation required')
    io=Counter(); checks=[]; archive=None
    try:
        archive=gate_reference.Archive(path,io)
        archive.emit(dict(finite_float=0.25,integer=1<<8191,
            prefix=dict(status='resource_limit',state='reducing',work=7)))
        manifest=archive.finish(); checks.append('finite-wide-prefix-archive')
        for value in (float('inf'),float('-inf'),float('nan')):
            try: packaging.encode(dict(value=value),io,1024)
            except ValueError: checks.append('nonfinite-rejected')
            else: raise AssertionError('nonfinite accepted')
        try: packaging.encode(dict(value=1<<16384),io,1024)
        except packaging.Limit: checks.append('integer-cap-rejected')
        else: raise AssertionError('integer cap missed')
        try: packaging.encode(dict(value='x'*128),io,16)
        except packaging.Limit: checks.append('byte-cap-rejected')
        else: raise AssertionError('byte cap missed')
        sources={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
        for name,digest in FROZEN.items(): assert sources[name]['sha256']==digest
        out=dict(schema='local-gate-support-filter-preparation-v1',checks=checks,
            archive=manifest,sources=sources,producer_calls=0,reference_calls=0,packaging_work=dict(io))
        bound=packaging.write_json(PREP,out,io)
        print(json.dumps(dict(binding=bound,closing_work=dict(io))))
    except Exception as error:
        extra=None
        if archive is not None:
            try: archive.finish()
            except Exception as close: extra=repr(close)[:2048]
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
            packaging_work=dict(io),producer_calls=0,reference_calls=0,archive_error=extra,
            archive_chunks=[] if archive is None else archive.chunks),fio,failure=True)
        raise


def declare():
    failure=RESULTS/'local-gate-support-filter-declaration-failure.json'
    if DECL.exists() or failure.exists(): raise FileExistsError('fresh declaration required')
    io=Counter(); loading=Audit()
    try:
        spec=design(io)
        prep=packaging.load(PREP,loading,DRIVER_CAPS['max_summary_bytes'])
        assert len(prep['checks'])==6 and prep['producer_calls']==prep['reference_calls']==0
        assert prep['sources']==spec['sources']
        print(json.dumps(dict(binding=packaging.write_json(DECL,spec,io),
                             work=dict(io),loading_work=dict(loading))))
    except Exception as error:
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],packaging_work=dict(io),
            loading_work=dict(loading),partial_declaration=DECL.exists(),
            producer_calls=0,reference_calls=0,no_retry=True),fio,failure=True)
        raise


def prefix_descriptor(result):
    if result is None: return None
    cert=result.get('certificate',{})
    return dict(status=result['status'],reason=result.get('reason'),work=result.get('work'),
        active=result.get('active_operation'),rejected=result.get('rejected_reservation'),
        prefix_counts={k:len(v) for k,v in cert.items() if type(v) is list},
        local_prefix_counts={k:len(v) for k,v in cert.get('local_filter',{}).items() if type(v) is list})


def run_phase(phase,path):
    stem=RESULTS/('local-gate-support-filter-'+phase)
    endings=('.json','-progress.json','-progress.json.pending','-failure.json','-failed-summary.json','-artifacts')
    if any(Path(str(stem)+s).exists() for s in endings): raise FileExistsError('fresh phase paths required')
    audit=Audit(); loading=Audit(); io=Counter(); archive=None; current=None; result=None
    cases=None; index=-1; entered=False; archived=False; stage='declaration'
    started=time.perf_counter()
    summary=dict(schema='local-gate-support-filter-controls-v1',phase=phase,calls=0,
        statuses=Counter(),producer_work=Counter(),outcomes=[],all_passed=False)
    def clock_check():
        if time.perf_counter()-started>DRIVER_CAPS['max_phase_seconds']:
            raise packaging.Limit('max_phase_seconds')
    try:
        spec=packaging.load(path,loading,DRIVER_CAPS['max_declaration_bytes'])
        assert spec==design(io)
        summary['declaration']=packaging.binding(path,io)
        if phase=='wide':
            stage='prior_small'; priorpath=RESULTS/'local-gate-support-filter-small.json'
            if (RESULTS/'local-gate-support-filter-small-failure.json').exists():
                raise ValueError('small failure capsule exists')
            prior=packaging.load(priorpath,loading,DRIVER_CAPS['max_summary_bytes'])
            assert prior['all_passed'] and prior['calls']==COUNTS['small']
            assert prior['declaration']==summary['declaration']
            for chunk in prior['archive']['chunks']:
                actual=packaging.binding(ROOT/chunk['path'],io)
                assert all(actual[k]==chunk[k] for k in ('path','bytes','sha256'))
            summary['accepted_small']=packaging.binding(priorpath,io)
        cases=spec['calls'][phase]
        archive=gate_reference.Archive(Path(str(stem)+'-artifacts'),io)
        for index,current in enumerate(cases):
            entered=archived=False; result=None; audit.nested=[]; audit.prefix=[]
            stage='before_call'; clock_check()
            stage='producer'; entered=True; summary['calls']+=1; tick=time.perf_counter()
            try: result=invoke(current)
            except ValueError as error:
                if current.get('expected')!='raised': raise
                result=dict(status='raised',exception='ValueError',reason=str(error),work={})
            elapsed=time.perf_counter()-tick
            for key,value in result['work'].items():
                if key in ('payload_bits','peak_payload_bits','certificate_bits'):
                    summary['producer_work'][key]=max(summary['producer_work'][key],value)
                else: summary['producer_work'][key]+=value
            if summary['producer_work']['bit_work']>DRIVER_CAPS['max_summed_producer_bit_work']:
                raise packaging.Limit('max_summed_producer_bit_work')
            clock_check(); stage='audit'; checked=check_case(current,result,audit); clock_check()
            stage='archive'
            archive.emit(dict(index=index,case=current,result=result,checked=checked,
                producer_seconds=elapsed,audit_work=dict(audit),nested_audit=audit.nested))
            archived=True
            summary['statuses'][result['status']]+=1
            summary['outcomes'].append(dict(label=current['label'],status=result['status'],
                reason=result.get('reason'),producer_seconds=elapsed,checked=checked))
            if index%16==15:
                summary.update(audit_work=dict(audit),loading_work=dict(loading),packaging_work=dict(io))
                packaging.write_json(Path(str(stem)+'-progress.json'),summary,io,replace=True)
                print(json.dumps(dict(calls=summary['calls'],label=current['label'])),flush=True)
            clock_check()
        stage='finalization'
        summary.update(all_passed=True,archive=archive.finish(),audit_work=dict(audit),
            loading_work=dict(loading),packaging_work=dict(io),seconds=time.perf_counter()-started)
        bound=packaging.write_json(Path(str(stem)+'.json'),summary,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),closing_loading=dict(loading))))
    except Exception as error:
        summary['all_passed']=False; archival_error=None
        if archive is not None and result is not None and not archived and stage!='archive':
            try:
                archive.emit(dict(index=index,case=current,result=result,
                    audit_failure=repr(error)[:2048],audit_work=dict(audit),nested_audit=audit.nested))
                archived=True
            except Exception as extra: archival_error=repr(extra)[:2048]
        archive_prefix=None
        if archive is not None:
            try: archive_prefix=archive.finish()
            except Exception as extra:
                archival_error=repr(extra)[:2048]
                archive_prefix=dict(committed=archive.chunks,raw_bytes=archive.total,lines=archive.lines,
                    active_path=str(archive.path.relative_to(ROOT)) if hasattr(archive,'path') else None)
        capsule=dict(stage=stage,error=repr(error)[:4096],current_case=current,
            current_call_entered=entered,full_acquired_result_archived=archived,
            acquired_prefix=prefix_descriptor(result),audit_work=dict(audit),audit_active=audit.active,
            nested_audit_tail=audit.nested[-8:],loading_work=dict(loading),archive_prefix=archive_prefix,
            archive_error=archival_error,summary=summary,no_retry=True,
            unattempted=[c['label'] for c in cases[max(0,index+int(entered)):]] if cases is not None else None,
            packaging_work=dict(io),seconds=time.perf_counter()-started)
        finalpath=Path(str(stem)+'.json')
        if finalpath.exists():
            failed=Path(str(stem)+'-failed-summary.json')
            try:
                finalpath.rename(failed); capsule['failed_partial_summary_path']=str(failed.relative_to(ROOT))
            except OSError as rename_error:
                capsule['failed_summary_rename_error']=repr(rename_error)[:1024]
                capsule['invalid_summary_path']=str(finalpath.relative_to(ROOT))
        fio=Counter()
        packaging.write_json(Path(str(stem)+'-failure.json'),capsule,fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('prepare','declare','small','wide'))
    parser.add_argument('--execute',action='store_true')
    parser.add_argument('--declaration',type=Path,default=DECL)
    args=parser.parse_args()
    if args.phase=='prepare': prepare()
    elif args.phase=='declare': declare()
    else:
        if not args.execute: parser.error('reviewed declaration and --execute required')
        run_phase(args.phase,args.declaration)


if __name__=='__main__': main()
