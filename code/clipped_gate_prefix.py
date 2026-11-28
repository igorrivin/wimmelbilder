"""Exact interval restrictions of frozen base-three gate-prefix descriptors.

New source-only module. No arithmetic experiment is run on import. Clipping
provides generating values only, not an inverse-kernel readout for each clip.
"""
import compact_mask_evaluator as gf
import gate_prefix as gate


SCHEMA = 'clipped-gate-prefix-v1'
_UNSET = object()
GATE_SHA256 = '8cc14daf1634ff52cbf4610590bb9ce0ee3e58495716e9fa4bb4636b956b12bf'
GF_SHA256 = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
DEFAULT_CAPS = dict(
    max_word_bits=8192, max_integer_bits=16384, max_features=64,
    max_regions=3, max_intervals_per_region=2, max_pieces=2048,
    max_gate_calls=64, max_gate_child_payload_bits=32000000,
    max_field_dimension=8192, max_gf_calls=32, max_gf_batch_size=128,
    max_total_gf_requests=1280, max_gf_bit_work=10**18,
    max_gf_field_operations=1000000, max_gf_frames=100000,
    max_gf_series_products=1000000, max_gf_helper_payload_bits=4000000000,
    max_side_payload_bits=16000000, max_certificate_bits=8000000000,
    max_payload_bits=16000000000, max_bit_work=10**18)


class Limit(Exception):
    pass


class Meter:
    def __init__(self,caps=None,*,defaults=None):
        self.caps=dict(DEFAULT_CAPS if defaults is None else defaults)
        if caps is not None:
            if type(caps) is not dict or len(caps)>len(self.caps) or set(caps)-set(self.caps):
                raise ValueError('unknown resource cap')
            self.caps.update(caps)
        if any(type(v) is not int or v<0 or v.bit_length()>64 for v in self.caps.values()):
            raise ValueError('caps must be nonnegative at-most-64-bit integers')
        self.work=dict(bit_work=0,payload_bits=0,peak_payload_bits=0,certificate_bits=0,
            validated_features=0,gate_calls=0,completed_gate_calls=0,
            gate_selected_bit_work=0,modular_inverse_calls=0,
            compiled_pieces=0,nonempty_raw_requests=0,completed_restrictions=0,
            gf_calls=0,completed_gf_calls=0,gf_selected_bit_work=0,
            gf_field_operations=0,gf_frames=0,gf_series_products=0,
            gram_calls=0,square_root_calls=0,domain_points_enumerated=0)
        self.active='validation'; self.rejected=None

    def guard(self,key,value):
        if value>self.caps[key]:
            self.rejected=dict(cap=key,requested=value,limit=self.caps[key])
            raise Limit(key)

    def charge(self,key,amount):
        assert type(amount) is int and amount>=0
        self.work[key]=self.work.get(key,0)+amount
        self.work['bit_work']+=amount
        self.guard('max_bit_work',self.work['bit_work'])

    def reserve(self,bits,*,certificate=False,claim=False):
        self.guard('max_payload_bits',self.work['payload_bits']+bits)
        if certificate: self.guard('max_certificate_bits',self.work['certificate_bits']+bits)
        if not claim: self.charge('storage_bit_work',bits)
        self.work['payload_bits']+=bits
        self.work['peak_payload_bits']=max(self.work['peak_payload_bits'],self.work['payload_bits'])
        if certificate: self.work['certificate_bits']+=bits

    def release(self,bits,*,certificate=False):
        self.work['payload_bits']-=bits
        if certificate: self.work['certificate_bits']-=bits
        assert self.work['payload_bits']>=self.work['certificate_bits']>=0

    def integer(self,value,label):
        if type(value) is not int: raise ValueError(label+' must be an integer')
        width=max(1,value.bit_length())
        self.guard('max_integer_bits',width)
        self.charge('input_bit_work',width+128)
        return width

    def arithmetic(self,label,width,steps=1):
        self.active=label
        self.charge('integer_arithmetic_bit_work',64*(width+128)**2*steps)

    def child_claim(self,maximum):
        room=min(self.caps['max_payload_bits']-self.work['payload_bits'],
                 self.caps['max_certificate_bits']-self.work['certificate_bits'])
        self.guard('max_payload_bits',self.work['payload_bits']+65536)
        self.guard('max_certificate_bits',self.work['certificate_bits']+65536)
        allowance=min(maximum,max(0,room-65536))
        self.charge('child_metadata_bit_work',65536)
        self.reserve(allowance+65536,certificate=True,claim=True)
        return allowance


def ceil_div(value,denominator):
    return -((-value)//denominator)


class Evaluator:
    def __init__(self,caps=None,*,meter=None):
        self.meter=Meter(caps) if meter is None else meter
        self.cert=dict(h=None,features=[],regions=[],gate_calls=[],pieces=[],
            raw_requests=[],gf_stages=[],side_field=None,assemblies=[],probe_preflight=None)
        self.side=None
        self.adopted=dict(bit_work=0,field_operations_entered=0,frames=0,
                          series_products_entered=0)
        self.h=None; self.D=None; self.point=None; self.field_descriptor=None

    def prepare(self,h,features,regions):
        m=self.meter; m.integer(h,'h')
        if h<3: raise ValueError('h must be at least three')
        m.guard('max_word_bits',h)
        if type(features) not in (list,tuple): raise ValueError('features must be a finite sequence')
        if type(regions) not in (list,tuple): raise ValueError('regions must be a finite sequence')
        m.guard('max_features',len(features)); m.guard('max_regions',len(regions))
        m.reserve(128*(h+128)+1024*(len(features)+len(regions)+1),certificate=True)
        m.arithmetic('domain_and_region_validation',h+2)
        self.h=h; K=1<<h; self.cert['h']=h
        for i,raw in enumerate(features):
            m.active=dict(kind='validate_feature',index=i)
            if type(raw) is not dict or len(raw)!=3 or set(raw)!=set(gate.FEATURE_FIELDS):
                raise ValueError('invalid feature fields')
            width=max(m.integer(raw[key],key) for key in gate.FEATURE_FIELDS)
            if raw['h']!=h or raw['translation']%2!=1 or raw['length']<0:
                raise ValueError('feature width, unit translation or length is invalid')
            m.reserve(8*(width+h+128),certificate=True)
            self.cert['features'].append(dict(raw))
            m.work['validated_features']+=1
        for j,region in enumerate(regions):
            m.active=dict(kind='validate_region',index=j)
            if type(region) not in (list,tuple): raise ValueError('region must be interval sequence')
            m.guard('max_intervals_per_region',len(region))
            out=[]; previous=None
            for interval in region:
                if type(interval) not in (list,tuple) or len(interval)!=2:
                    raise ValueError('interval must have two endpoints')
                L,U=interval; m.integer(L,'lower'); m.integer(U,'upper')
                m.arithmetic('interval_order',h+2)
                if not 0<=L<U<=K or (previous is not None and previous>=L):
                    raise ValueError('regions require sorted nonempty separated intervals')
                m.reserve(4*(h+128),certificate=True)
                out.append([L,U]); previous=U
            self.cert['regions'].append(out)
        for i,raw in enumerate(self.cert['features']):
            m.active=dict(kind='gate_compile',feature=i)
            m.guard('max_gate_calls',m.work['gate_calls']+1)
            allowance=m.child_claim(m.caps['max_gate_child_payload_bits'])
            child_caps=dict(gate.DEFAULT_CAPS)
            child_caps.update(max_word_bits=m.caps['max_word_bits'],
                max_integer_bits=m.caps['max_integer_bits'],max_features=1,
                max_root_helper_calls=2,max_payload_bits=allowance,
                max_bit_work=max(0,m.caps['max_bit_work']-m.work['bit_work']))
            record=dict(feature=i,state='entered',caps=child_caps)
            self.cert['gate_calls'].append(record); m.work['gate_calls']+=1
            result=gate.compile_masks(raw,caps=child_caps)
            record.update(state='returned',result=result)
            m.work['completed_gate_calls']+=int(result['status']=='complete')
            retained=result['work']['payload_bits']+65536
            assert retained<=allowance+65536
            m.release(allowance+65536-retained,certificate=True)
            m.work['gate_selected_bit_work']+=result['work']['bit_work']
            m.work['modular_inverse_calls']+=result['work']['completed_root_helpers']
            m.charge('gate_child_bit_work',result['work']['bit_work'])
            if result['status']!='complete':
                if result['status']=='invalid': raise ValueError('validated gate child rejected its input')
                raise Limit('gate:'+str(result['reason']))
            assert all(x['kind']=='inverse' for x in result['certificate']['root_helpers'])
            record['state']='adopted'
            self.compile_feature(i,result)

    def compile_feature(self,index,compiled):
        m=self.meter; h=self.h
        for region_id,intervals in enumerate(self.cert['regions']):
            group=dict(feature=index,region=region_id,pieces=[],state='compiling',value_prefix=0)
            m.reserve(1024,certificate=True)
            self.cert['assemblies'].append(group)
            for interval_id,(L,U) in enumerate(intervals):
                for term_id,term in enumerate(compiled['terms']):
                    m.active=dict(kind='clip_raw_piece',feature=index,region=region_id,
                                  interval=interval_id,term=term_id)
                    m.guard('max_pieces',len(self.cert['pieces'])+1)
                    m.reserve(32*(h+128)+1024,certificate=True)
                    m.arithmetic('clip_source_interval',h+4,4)
                    t=term['residue']; req=term['request']
                    lower=max(req['L0'],ceil_div(L-t,8))
                    upper=min(req['U0'],ceil_div(U-t,8))
                    piece=dict(id=len(self.cert['pieces']),kind='mask',feature=index,
                        region=region_id,interval=interval_id,term=term_id,residue=t,
                        lower=lower,upper=upper,empty=lower>=upper,
                        prefactor_exponent=term['prefactor_exponent'],request_id=None)
                    self.cert['pieces'].append(piece); group['pieces'].append(piece['id'])
                    m.work['compiled_pieces']+=1
                    if lower<upper:
                        m.guard('max_total_gf_requests',len(self.cert['raw_requests'])+1)
                        piece['request_id']=len(self.cert['raw_requests'])
                        self.cert['raw_requests'].append(dict(req,L0=lower,U0=upper))
                        m.work['nonempty_raw_requests']+=1
                if compiled['guard_phase']:
                    for rho in compiled['guard_exponents']:
                        m.active=dict(kind='clip_guard_piece',feature=index,region=region_id,
                                      interval=interval_id,residue=2*rho+1)
                        m.guard('max_pieces',len(self.cert['pieces'])+1)
                        m.reserve(16*(h+128)+1024,certificate=True)
                        m.arithmetic('clip_guard_interval',h+4,4)
                        t=2*rho+1
                        lower=max(0,ceil_div(L-t,8)); upper=min(compiled['guard_length'],ceil_div(U-t,8))
                        piece=dict(id=len(self.cert['pieces']),kind='guard',feature=index,
                            region=region_id,interval=interval_id,residue=t,lower=lower,
                            upper=upper,empty=lower>=upper,prefactor_exponent=rho)
                        self.cert['pieces'].append(piece); group['pieces'].append(piece['id'])
                        m.work['compiled_pieces']+=1
            group['state']='compiled'

    def gf_caps(self,count):
        m=self.meter; out=dict(gf.DEFAULT_CAPS)
        out.update(max_field_dimension=m.caps['max_field_dimension'],max_requests=count,
            max_integer_bits=m.caps['max_integer_bits'],
            max_bit_work=max(0,min(m.caps['max_bit_work']-m.work['bit_work'],
                                  m.caps['max_gf_bit_work']-m.work['gf_selected_bit_work'])),
            max_field_operations=max(0,m.caps['max_gf_field_operations']-m.work['gf_field_operations']),
            max_frames=max(0,m.caps['max_gf_frames']-m.work['gf_frames']),
            max_series_products=max(0,m.caps['max_gf_series_products']-m.work['gf_series_products']))
        return out

    def adopt_work(self,work):
        m=self.meter
        for source,dest in (('bit_work','gf_selected_bit_work'),
                ('field_operations_entered','gf_field_operations'),('frames','gf_frames'),
                ('series_products_entered','gf_series_products')):
            m.work[dest]+=work[source]
        m.charge('gf_and_side_bit_work',work['bit_work'])
        m.guard('max_gf_bit_work',m.work['gf_selected_bit_work'])

    def gf_call(self,required,requests,label):
        m=self.meter; m.active=dict(kind='gf_batch',label=label)
        m.guard('max_gf_calls',m.work['gf_calls']+1)
        allowance=m.child_claim(min(gf.DEFAULT_CAPS['max_payload_bits'],m.caps['max_gf_helper_payload_bits']))
        caps=self.gf_caps(len(requests))
        caps['max_payload_bits']=allowance
        caps['max_certificate_bits']=min(caps['max_certificate_bits'],allowance)
        record=dict(label=label,state='entered',caps=caps)
        self.cert['gf_stages'].append(record); m.work['gf_calls']+=1
        result=gf.evaluate_batch(required,requests,caps=caps)
        record.update(state='returned',result=result)
        m.work['completed_gf_calls']+=int(result['status']=='complete')
        retained=result['work']['payload_bits']+65536
        assert retained<=allowance+65536
        m.release(allowance+65536-retained,certificate=True)
        self.adopt_work(result['work'])
        if result['status']!='complete': raise Limit('gf:'+str(result['reason']))
        record['state']='adopted'
        return result

    def sync_side(self):
        if self.side is None: return
        self.cert['side_field'].update(active_operation=self.side.active_operation,
                                      rejected_reservation=self.side.rejected_reservation)
        delta={key:self.side.work[key]-old for key,old in self.adopted.items()}
        self.adopted={key:self.side.work[key] for key in self.adopted}
        self.adopt_work(delta)

    def side_budget(self):
        remaining=self.gf_caps(0)
        for cap,key in (('max_bit_work','bit_work'),('max_field_operations','field_operations_entered'),
                        ('max_frames','frames'),('max_series_products','series_products_entered')):
            self.side.caps[cap]=self.side.work[key]+remaining[cap]
        self.cert['side_field']['budgets'].append(dict(self.side.caps))

    @staticmethod
    def geometric(field,z,n):
        field.meter.charge('geometric_control_bit_work',(n.bit_length()+128)**2)
        power,total=1,0
        for j in range(n.bit_length()-1,-1,-1):
            total=field.add(total,field.mul(power,total)); power=field.mul(power,power)
            if (n>>j)&1:
                total=field.add(total,power); power=field.mul(power,z)
        return total

    def preflight_probe(self,required,point=_UNSET):
        m=self.meter
        previous=self.cert['probe_preflight']
        if previous is None:
            m.integer(required,'required_degree')
            if required<0: raise ValueError('degree must be nonnegative')
            m.guard('max_field_dimension',max(2,required))
            m.reserve(32*(max(2,required)+128),certificate=True)
            m.arithmetic('field_degree_rounding',required.bit_length()+2)
            D=1 << (max(2,required)-1).bit_length()
            m.guard('max_field_dimension',D)
            previous=dict(required_degree=required,degree=D,point=None)
            self.cert['probe_preflight']=previous
        else:
            assert previous['required_degree']==required
            D=previous['degree']
        if point is not _UNSET:
            m.integer(point,'point')
            if point<0 or point.bit_length()>D:
                raise ValueError('point is negative or exceeds field degree')
            assert previous['point'] is None or previous['point']==point
            previous['point']=point
        return D

    def evaluate(self,required,point):
        m=self.meter
        D=self.preflight_probe(required,point)
        self.D,self.point=D,point
        first=self.gf_call(required,[],'field_acquisition')
        modulus=first['field']['modulus']; assert first['field']['degree']==D
        self.field_descriptor=dict(required_degree=required,degree=D,modulus=modulus)
        sidecaps=self.gf_caps(0); sidecaps.update(max_payload_bits=m.caps['max_side_payload_bits'],
                                                max_certificate_bits=0)
        m.reserve(sidecaps['max_payload_bits'],claim=True)
        m.reserve(65536,certificate=True)
        self.side=gf.Meter(sidecaps)
        self.cert['side_field']=dict(work=self.side.work,budgets=[dict(sidecaps)],
            degree=D,modulus=modulus,point=point,state='entered')
        arena=64*(D+self.h+256); self.side.reserve(arena)
        field=gf.BinaryField(D,modulus,self.side)
        squared=field.mul(point,point); transformed=field.mul(squared,squared)
        prefactors=[field.power(point,rho) for rho in range(4)]
        self.cert['side_field'].update(transformed_point=transformed,prefactors=prefactors,
                                       state='point_prepared')
        self.sync_side()
        batch_size=min(128,m.caps['max_gf_batch_size'])
        if self.cert['raw_requests']: m.guard('max_gf_batch_size',1)
        m.reserve((len(self.cert['raw_requests'])+len(self.cert['pieces'])+1)*(D+256),certificate=True)
        values=[]; self.cert['raw_value_prefix']=values
        for start in range(0,len(self.cert['raw_requests']),max(1,batch_size)):
            stop=min(len(self.cert['raw_requests']),start+batch_size)
            m.active=dict(kind='request_batch_construction',start=start,stop=stop)
            scratch=(stop-start)*16*(self.h+D+128)
            m.reserve(scratch)
            try:
                m.charge('request_assembly_bit_work',scratch)
                requests=[dict(req,point=transformed) for req in self.cert['raw_requests'][start:stop]]
                result=self.gf_call(required,requests,dict(start=start,stop=stop))
                m.arithmetic('field_identity',D+1)
                assert result['field']['degree']==D and result['field']['modulus']==modulus
                values.extend(result['values'])
            finally:
                m.release(scratch)
        self.side_budget()
        matrix=[[0]*len(self.cert['regions']) for _ in self.cert['features']]
        for group in self.cert['assemblies']:
            m.active=dict(kind='restriction_assembly',feature=group['feature'],region=group['region'])
            group['state']='assembling'; group['completed_pieces']=0
            for piece_id in group['pieces']:
                piece=self.cert['pieces'][piece_id]
                if piece['empty']:
                    contribution=0
                elif piece['kind']=='mask':
                    contribution=field.mul(prefactors[piece['prefactor_exponent']],values[piece['request_id']])
                else:
                    lower,upper=piece['lower'],piece['upper']
                    contribution=field.mul(prefactors[piece['prefactor_exponent']],
                        field.mul(field.power(transformed,lower),self.geometric(field,transformed,upper-lower)))
                group['value_prefix']=field.add(group['value_prefix'],contribution)
                piece['value']=contribution
                group['completed_pieces']+=1
            group.update(state='complete',value=group['value_prefix'])
            matrix[group['feature']][group['region']]=group['value']
            m.work['completed_restrictions']+=1
        self.side.release(arena); self.cert['side_field']['state']='complete'
        self.sync_side()
        m.active='restriction_output'
        m.charge('output_bit_work',(len(matrix)*len(self.cert['regions'])+1)*(D+128))
        return matrix

    def result(self,status,reason=None,answer=None):
        out=dict(schema=SCHEMA,status=status,reason=reason,caps=self.meter.caps,
            work=self.meter.work,active_operation=self.meter.active,
            rejected_reservation=self.meter.rejected,certificate=self.cert,
            source_bindings=dict(gate_prefix=GATE_SHA256,compact_mask_evaluator=GF_SHA256),
            scope='Exact supplied-point clipped generating values; no clipped-mask Gram rule.',
            resource_scope='Selected work/logical payload; loading, serialization, audit and RSS separate.')
        if status=='complete': out.update(answer)
        return out

    def run(self,body):
        try:
            answer=body(); self.meter.active='final_output'
            self.meter.charge('output_bit_work',2048); self.meter.active=None
            return self.result('complete',answer=answer)
        except (Limit,gf.ResourceLimit) as error:
            try: self.sync_side()
            except Limit: pass
            return self.result('resource_limit',str(error))
        except ValueError as error:
            return self.result('invalid',str(error))


def evaluate_gate_restrictions(h,required_degree,point,features,regions,caps=None):
    """regions: at most three unions of at most two separated physical intervals.

    Explicit h fixes the ambient domain even for an empty catalogue. All
    regions use half-open integer endpoints; touching intervals must be
    merged by the caller. No pointwise restriction is granted kernel values.
    """
    op=Evaluator(caps)
    def body():
        op.preflight_probe(required_degree,point)
        op.prepare(h,features,regions)
        values=op.evaluate(required_degree,point)
        return dict(h=h,field=op.field_descriptor,point=point,values=values)
    return op.run(body)
