"""Conditional local support ranks from exact clipped gate fingerprints.

Source-only implementation: no arithmetic is executed on import. The public
seeded entry and the internal fixed-point control share every arithmetic and
resource path. Neither entry acquires Gram entries or resolves target values.
"""
import math
import random

import clipped_gate_prefix as clipped


SCHEMA = 'local-gate-support-filter-v1'
DEFAULT_CAPS = dict(clipped.DEFAULT_CAPS, max_seed_bits=256,
    max_error_bits=4096, max_linear_columns=1024, max_linear_steps=1000000)


class Operation(clipped.Evaluator):
    def __init__(self,caps):
        super().__init__(meter=clipped.Meter(caps,defaults=DEFAULT_CAPS))
        self.meter.work.update(linear_columns=0,completed_linear_columns=0,
            linear_steps=0,completed_eliminations=0,completed_localizations=0)
        self.local=dict(geometry=None,probe=None,columns=None,
            eliminations=[],localizations=[],full_only_losses=[])
        self.cert['local_filter']=self.local

    def result(self,status,reason=None,answer=None):
        result=super().result(status,reason,answer)
        result.update(schema=SCHEMA,
            scope='Exact sampled binary algebra; support interpretation requires joint faithfulness. '
                  'No Gram, tensor intersection, promise or target answer is acquired.')
        return result

    def geometry(self,N):
        m=self.meter; width=m.integer(N,'N')
        if N<5 or N%2!=1: raise ValueError('N must be odd and at least five')
        m.guard('max_word_bits',width)
        m.reserve(32*(width+128)**2,certificate=True)
        m.arithmetic('query_geometry',width+2,8)
        K=1<<width; S=math.isqrt(N)
        A=[2,S+1]; B=[clipped.ceil_div(N,S),N//2+1]
        if B[0]>=B[1]: B=[]
        def outside(interval):
            if not interval: return [[0,K]]
            L,U=interval
            return ([ [0,L] ] if L>0 else [])+([ [U,K] ] if U<K else [])
        geometry=dict(N=N,h=width,K=K,S=S,source_support=A,
            target_support=B,annuli=[],first_upper_child=None,
            scope='Literal original annuli and first child; no semiprime promise or query value.')
        self.local['geometry']=geometry
        j=1
        while (1<<j)<=S:
            m.arithmetic('original_annulus',width+2,5)
            l=1<<j; r=min((1<<(j+1))-1,S)
            geometry['annuli'].append(dict(source=[l,r+1],
                target=[clipped.ceil_div(N,r),N//l+1]))
            j+=1
        if S>2:
            m.arithmetic('first_upper_child',width+2,5)
            l=(2+S)//2+1
            geometry['first_upper_child']=dict(source=[l,S+1],
                target=[clipped.ceil_div(N,S),N//l+1])
        return width,[[[0,K]],outside(A),outside(B)]

    def step(self,label,width,coefficient_width):
        m=self.meter; m.active=label
        m.guard('max_linear_steps',m.work['linear_steps']+1)
        m.work['linear_steps']+=1
        m.charge('linear_bit_work',16*(width+coefficient_width+128))

    def image(self,columns,coefficients,width,label):
        """One charged full scan; the source list is never expanded by its domain."""
        value=0; R=len(columns)
        for i,column in enumerate(columns):
            self.step(dict(kind=label,index=i),width,R)
            if (coefficients>>i)&1: value^=column
        return value

    def eliminate(self,name,columns,width,origins,R):
        """Insertion-order highest pivots, with exact input and original provenance."""
        m=self.meter; count=len(columns)
        m.reserve(4096+32*count,certificate=True)
        record=dict(name=name,width=width,input_count=count,state='entered',
            columns=[],basis=[],kernel=[],rank=None)
        self.local['eliminations'].append(record)
        pivots={}
        for i,column in enumerate(columns):
            m.active=dict(kind='linear_column',elimination=name,index=i)
            m.guard('max_linear_columns',m.work['linear_columns']+1)
            m.reserve(8*(width+count+R+256),certificate=True)
            self.step(dict(kind='linear_column_initialize',elimination=name,index=i),width,count+R)
            row=dict(index=i,input_value=column,input_original=origins[i],
                value=column,input_coefficients=1<<i,original_coefficients=origins[i],
                reductions=0,state='reducing',pivot=None)
            record['columns'].append(row); m.work['linear_columns']+=1
            while True:
                self.step(dict(kind='linear_pivot_test',elimination=name,index=i),width,count+R)
                if row['value']==0:
                    row['state']='kernel'; record['kernel'].append(row)
                    break
                pivot=row['value'].bit_length()-1
                if pivot not in pivots:
                    row.update(state='basis',pivot=pivot)
                    pivots[pivot]=row; record['basis'].append(row)
                    break
                previous=pivots[pivot]
                self.step(dict(kind='linear_xor',elimination=name,index=i,pivot=pivot),width,count+R)
                row['value']^=previous['value']
                row['input_coefficients']^=previous['input_coefficients']
                row['original_coefficients']^=previous['original_coefficients']
                row['reductions']+=1
            m.work['completed_linear_columns']+=1
        record.update(state='complete',rank=len(record['basis']),nullity=len(record['kernel']))
        m.work['completed_eliminations']+=1
        return record

    def linear_filter(self,values):
        m=self.meter; R=len(values); D=self.D
        m.active='stacked_column_acquisition'
        m.reserve(32*(R+1)*(3*D+R+256),certificate=True)
        full=[]; outA=[]; outB=[]; stack=[]; origins=[]
        columns=dict(full=full,outside_A=outA,outside_B=outB,stacked=stack)
        self.local['columns']=columns
        for i,(f,a,b) in enumerate(values):
            self.step(dict(kind='stack_column',index=i),3*D,R)
            full.append(f); outA.append(a); outB.append(b)
            stack.append(f|(a<<D)|(b<<(2*D))); origins.append(1<<i)
        Q=self.eliminate('stacked',stack,3*D,origins,R)
        F=self.eliminate('full_only',full,D,origins,R)
        O={name:self.eliminate('outside_'+name,cols,D,origins,R)
           for name,cols in (('A',outA),('B',outB))}
        for row in F['kernel']:
            m.active=dict(kind='full_only_kernel_diagnostic',index=row['index'])
            m.reserve(4*(3*D+R+256),certificate=True)
            image=self.image(stack,row['original_coefficients'],3*D,'full_only_kernel_image')
            self.local['full_only_losses'].append(dict(
                coefficients=row['original_coefficients'],stacked_image=image,
                lost_by_full_only=image!=0))
        answers={}
        for name,outside in (('A',outA),('B',outB)):
            m.active=dict(kind='localization_start',support=name)
            basis=O[name]['kernel']
            m.reserve(8*(len(basis)+1)*(3*D+R+256),certificate=True)
            local=dict(support=name,state='images',outside_kernel_dimension=len(basis),
                stacked_kernel_dimension=Q['nullity'],images=[],basis_candidates=[])
            self.local['localizations'].append(local)
            images=[]; coefficients=[]
            for row in basis:
                vector=row['original_coefficients']
                image=self.image(stack,vector,3*D,'localized_kernel_image')
                local['images'].append(dict(coefficients=vector,stacked_image=image))
                images.append(image); coefficients.append(vector)
            reduced=self.eliminate('localized_'+name,images,3*D,coefficients,R)
            local.update(state='basis_verification',elimination='localized_'+name)
            for row in reduced['basis']:
                vector=row['original_coefficients']
                value=self.image(outside,vector,D,'outside_zero_verification')
                assert value==0
                stacked=self.image(stack,vector,3*D,'localized_basis_verification')
                assert stacked==row['value'] and stacked!=0
                local['basis_candidates'].append(dict(coefficients=vector,
                    stacked_image=stacked,outside_image=value))
            self.step(dict(kind='local_rank_identity',support=name),3*D,R)
            assert reduced['rank']==len(basis)-Q['nullity']
            local.update(state='complete',sampled_localized_rank=reduced['rank'])
            answers[name]=dict(outside_rank=O[name]['rank'],
                outside_kernel_dimension=len(basis),
                sampled_localized_rank=reduced['rank'],basis_candidates=local['basis_candidates'])
            m.work['completed_localizations']+=1
        return dict(catalogue_size=R,sampled_full_rank=Q['rank'],
            full_probe_rank=F['rank'],stacked_kernel_dimension=Q['nullity'],
            full_probe_kernel_dimension=F['nullity'],localizations=answers,
            full_only_loss_detected=any(x['lost_by_full_only'] for x in self.local['full_only_losses']),
            skip_gram_if_jointly_faithful=any(v['sampled_localized_rank']==0 for v in answers.values()),
            interpretation='Localized ranks and skip condition require joint faithfulness; '
                           'nonzero sampled image independence is unconditional. No target readout.')

    def body(self,N,features,probe_seed,error_bits,fixed_point=None):
        m=self.meter
        h,regions=self.geometry(N)
        m.integer(error_bits,'error_bits')
        if error_bits<1: raise ValueError('error_bits must be positive')
        m.guard('max_error_bits',error_bits)
        if fixed_point is None:
            seed_width=m.integer(probe_seed,'probe_seed')
            m.guard('max_seed_bits',seed_width)
        else:
            m.integer(fixed_point,'fixed_point')
            if fixed_point<0: raise ValueError('fixed point must be nonnegative')
        if type(features) not in (list,tuple): raise ValueError('features must be a finite sequence')
        m.guard('max_features',len(features))
        R=len(features)
        m.arithmetic('joint_probe_degree',h.bit_length()+error_bits.bit_length()+R.bit_length()+2)
        required=h+3*R+error_bits
        # External point/degree errors are rejected before gate helper calls.
        D=(self.preflight_probe(required) if fixed_point is None
           else self.preflight_probe(required,fixed_point))
        # The catalogue and every clip are fixed before the single probe draw.
        self.prepare(h,features,regions)
        m.reserve(32*(D+R+256),certificate=True)
        m.charge('probe_generation_bit_work',32*(D+256))
        if fixed_point is None:
            point=random.Random(probe_seed).getrandbits(D)
        else:
            point=fixed_point
        self.local['probe']=dict(mode='seeded' if fixed_point is None else 'test_supplied',
            seed=probe_seed if fixed_point is None else None,point=point,
            error_bits=error_bits,required_degree=required,degree=D,
            functional_column_bound=3*R,polynomial_degree_bound_bits=h-1,
            ideal_uniform_error_exponent=3*R+h-D if fixed_point is None else None,
            probability_scope='Conditional on ideal uniform sampling and a probe-independent catalogue.'
                if fixed_point is None else 'No probability guarantee for the test-supplied point.')
        values=self.evaluate(required,point)
        answer=self.linear_filter(values)
        answer.update(N=N,h=h,field=self.field_descriptor,point=point,
            probe=self.local['probe'],geometry=self.local['geometry'])
        return answer


def local_gate_support_filter(N,features,probe_seed,error_bits=128,caps=None):
    """One reproducible probe, explicit catalogue, conditional support ranks only."""
    op=Operation(caps)
    return op.run(lambda:op.body(N,features,probe_seed,error_bits))


def _local_filter_at_point(N,features,point,error_bits=128,caps=None):
    """Internal false-fingerprint controls; never the seeded probability contract."""
    op=Operation(caps)
    return op.run(lambda:op.body(N,features,None,error_bits,fixed_point=point))
