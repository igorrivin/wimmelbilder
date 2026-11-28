"""Independent finite boundary-catalogue controls, source/declaration gated.

No arithmetic calls on import. No GF, support filter, root or Gram calls.
"""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import time

import boundary_gate_catalogue as subject
import check_root_lift_packets as packaging


ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'code/results'
PREP=RESULTS/'boundary-gate-catalogue-preparation.json'
DECL=RESULTS/'boundary-gate-catalogue-declaration.json'
COUNTS=dict(regular=30,invalid=6,resource=10,small=46,wide=4)
CAPS=dict(max_reference_operations=10000000,max_literal_iterations=10000000,
    max_audit_bit_work=10**18,max_payload_bits=256000000,max_integer_bits=16384,
    max_phase_seconds=1800,max_summed_producer_bit_work=10**20,
    max_record_bytes=16*1024*1024,max_decode_bytes=8*1024*1024,
    recipe_acquisition_bit_work=10**9)
SOURCES=('boundary_gate_catalogue.py','check_boundary_gate_catalogue.py',
         'check_root_lift_packets.py','root_lift_packets.py','inverse_involution_parity.py')
SPECS=('boundary-gate-catalogue-implementation.md','boundary-gate-catalogue-controls-plan.md')
FROZEN={
    'boundary_gate_catalogue.py':'caa182ff7809d4ec201240d385a786d462e18c22c5127a822995663e58f4de22',
    'check_root_lift_packets.py':'3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py':'4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py':'16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
POLICY=dict(retries=0,cap_increases=0,field_calls=0,filter_calls=0,gram_calls=0,
    wide_statuses=['complete','resource_limit'],
    failure='unexpected status/audit/packaging failure is fatal with retained prefix',
    wide_prerequisite='all46 small outcomes passed and compressed archive bindings match',
    time_guard='between producer/audit/archive boundaries, not hard interruption',
    scope='Catalogue arithmetic and exact function maps; no localized rank or factor-prefix value')


class Audit(Counter):
    def __init__(self):
        super().__init__(); self.active=None; self.cache={}; self.masks={}; self.signatures={}
        self.cache_bits=0

    def charge(self,key,amount=1,unit=1):
        self[key]+=amount; self['operations']+=amount; self['bit_work']+=amount*unit
        if self['operations']>CAPS['max_reference_operations']: raise packaging.Limit('audit_operations')
        if self['bit_work']>CAPS['max_audit_bit_work']: raise packaging.Limit('audit_bit_work')
        if self['literal_iterations']>CAPS['max_literal_iterations']: raise packaging.Limit('literal_iterations')

    def reserve(self,bits):
        if self['live_bits']+bits>CAPS['max_payload_bits']: raise packaging.Limit('audit_payload_bits')
        self['live_bits']+=bits; self['peak_bits']=max(self['peak_bits'],self['live_bits'])

    def cache_reserve(self,bits):
        self.reserve(bits); self.cache_bits+=bits

    def clear_case(self):
        self.cache.clear(); self.masks.clear(); self.signatures.clear()
        self['live_bits']-=self.cache_bits; self.cache_bits=0

    def power(self,base,exponent,modulus):
        width=max(base.bit_length(),modulus.bit_length(),1); ew=max(1,exponent.bit_length())
        if max(width,ew)>CAPS['max_integer_bits']: raise packaging.Limit('reference_integer_bits')
        self.charge('power_lookup',unit=64*(width+ew+128)*(len(self.cache)+1))
        key=base,exponent,modulus
        if key in self.cache: return self.cache[key]
        self.cache_reserve(8*(2*width+ew+128))
        scratch=32*(width+ew+128); self.reserve(scratch)
        try:
            self.charge('direct_modular_power',unit=128*(width+128)**2*(ew+2))
            answer=pow(base,exponent,modulus)
        finally: self['live_bits']-=scratch
        self.cache[key]=answer
        return answer


def case(label,N,category='regular',override=None,expected=None):
    return dict(label=label,N=N,category=category,caps=dict(subject.DEFAULT_CAPS,**(override or {})),
                expected=expected or 'complete')


def recipes():
    small=[case('odd-'+str(N),N) for N in range(5,64,2)]
    for label,N in (('too-small',3),('even',6),('boolean',True),('string','35')):
        small.append(case('invalid-'+label,N,'invalid',expected='invalid'))
    unknown=case('invalid-cap-key',35,'invalid',expected='raised'); unknown['caps']={'unknown_cap':1}
    negative=case('invalid-negative-cap',35,'invalid',expected='raised'); negative['caps']['max_features']=-1
    small.extend([unknown,negative])
    for key in subject.DEFAULT_CAPS:
        small.append(case('cap-zero-'+key,35,'cap',override={key:0},expected='resource_limit'))
    small.extend([case('cap-one-log-digit',35,'cap',override={'max_log_steps':1},expected='resource_limit'),
                  case('cap-four-features',35,'cap',override={'max_features':4},expected='resource_limit')])
    wide=[]
    for h in (2048,4096):
        K=1<<h
        wide.extend([case(f'wide-h{h}-positive',K//2+3,'wide'),case(f'wide-h{h}-negative',K-3,'wide')])
    assert len(small)==46 and len(wide)==4
    return dict(small=small,wide=wide)


def literal_pool(K,a,S,audit):
    assert K<=64
    answer=[]
    for c in range(1,K,2):
        audit.charge('literal_iterations',unit=128*(K.bit_length()+128)**2)
        if c*(a-2)<K<=c*a and c*S<2*K: answer.append(c)
    return answer


def group_table(h,audit):
    assert h<=6
    audit.cache_reserve(128*(1<<(h-1))*(h+128))
    modulus=1<<(h+1); value=1; out={}
    for e in range(1<<(h-1)):
        audit.charge('literal_iterations',unit=32*(h+128)**2)
        assert value not in out; out[value]=e; value=3*value%modulus
    assert value==1
    return out


def literal_mask(f,audit):
    h,a,r=(f[k] for k in ('h','translation','length')); key=h,a,r
    assert h<=6
    audit.charge('mask_cache_lookup',unit=64*(h+128)*(len(audit.masks)+1))
    if key in audit.masks: return audit.masks[key]
    K=1<<h; inv=audit.power(a,-1,K); inv3=audit.power(3,-1,K); value=0
    audit.cache_reserve(8*(K+3*h+128))
    for i,x in enumerate(range(1,K,2)):
        y=inv*x%K; bit=0
        for _ in range(r):
            audit.charge('literal_iterations',unit=32*(h+128)**2)
            bit^=int(y%8 in (1,3) and K<=3*y<2*K)
            y=inv3*y%K
        value|=bit<<i
    audit.masks[key]=value
    return value


def carry_signature(guard,lift,h,audit):
    audit.charge('carry_signature',unit=128*(h+128)**2)
    K=1<<h; lift%=2*K
    assert lift%2==1
    out=set()
    if lift>=K: out.add((guard,0))
    c=min(lift%K,K-lift%K)
    if c!=1: out.add((guard,c))
    return out


def feature_signature(f,audit):
    h,a,r=(f[k] for k in ('h','translation','length')); key=h,a,r
    audit.charge('signature_lookup',unit=64*(h+128)*(len(audit.signatures)+1))
    if key in audit.signatures: return audit.signatures[key]
    audit.cache_reserve(32*(h+128))
    K=1<<h; d=audit.power(a,-1,2*K); b=audit.power(3,1-r,2*K)
    audit.charge('signature_products',unit=128*(h+128)**2)
    guard=0 if a%8 in (1,3) else 1
    value=carry_signature(guard,3*d,h,audit)^carry_signature(guard,b*d,h,audit)
    audit.signatures[key]=value
    return value


def signature_combination(features,vector,audit):
    assert 0<=vector and vector.bit_length()<=len(features)
    out=set()
    for i,f in enumerate(features):
        audit.charge('signature_coefficient',unit=128*(f['h']+len(features)+128))
        if (vector>>i)&1: out^=feature_signature(f,audit)
    return out


def literal_combination(features,vector,audit):
    out=0
    for i,f in enumerate(features):
        audit.charge('literal_coefficient',unit=128)
        if (vector>>i)&1: out^=literal_mask(f,audit)
    return out


def check_small_feature(f,audit):
    """Independently compare the original orbit sum with the claimed carry law."""
    h=f['h']; K=1<<h; signature=feature_signature(f,audit); bits=0
    for i,x in enumerate(range(1,K,2)):
        audit.charge('literal_iterations',unit=128*(h+128)*(len(signature)+1))
        bit=0
        for guard,c in signature:
            if x%8 in ((1,3) if guard==0 else (5,7)):
                bit^=1 if c==0 else (c*x//K)&1
        bits|=bit<<i
    assert literal_mask(f,audit)==bits


def check_log(record,h,audit,table):
    modulus=1<<(h+1); b=record['input']; j=record['steps_completed']; e=record['log9_prefix']
    audit.charge('log_prefix_validation',unit=128*(h+128)**2)
    assert record['modulus']==modulus and b%8 in (1,3) and 0<b<modulus
    parity=int(b%8==3); inv=audit.power(3,-1,modulus)
    target=b*inv%modulus if parity else b
    assert record['parity']==parity and record['inverse_three']==inv and record['target']==target
    assert 0<=j<=h-2 and 0<=e<1<<j
    assert record['power_prefix']==audit.power(9,e,modulus)
    assert record['next_power']==audit.power(9,1<<j,modulus)
    assert (record['power_prefix']-target)%(1<<(j+3))==0
    if table is not None: assert e==(table[b]//2)%(1<<j)
    if record['state']=='complete':
        assert j==h-2 and record['exponent']==parity+2*e and record['power_prefix']==target
        assert record['verified_power']==audit.power(3,record['exponent'],modulus)==b
        if table is not None: assert table[b]==record['exponent']
    else:
        assert record['state']=='lifting' and record['verified_power'] is None
        assert 'exponent' not in record


def verify(c,result,audit):
    audit.active=dict(stage='outcome',label=c['label'])
    if c['category']=='wide': assert result['status'] in ('complete','resource_limit')
    else: assert result['status']==c['expected']
    if result['status']=='raised': return dict(status='raised')
    assert result['schema']=='boundary-gate-catalogue-v1' and result['caps']==c['caps']
    cert=result['certificate']; work=result['work']
    if result['status']=='resource_limit':
        rejected=result['rejected_reservation']; key=rejected['cap']
        assert key in c['caps'] and result['reason']==key
        assert rejected['limit']==c['caps'][key] and rejected['requested']>rejected['limit']
        if c['label'].startswith('cap-zero-'):
            assert key==c['label'][len('cap-zero-'):]
        if c['label']=='cap-one-log-digit': assert key=='max_log_steps'
        if c['label']=='cap-four-features': assert key=='max_features'
    assert work['group_elements_enumerated']==work['field_calls']==work['gram_calls']==0
    assert work['bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work'))
    assert 0<=work['payload_bits']<=work['peak_payload_bits']<=c['caps']['max_payload_bits']
    assert work['raw_features']==len(cert['raw_features'])
    assert work['distinct_features']==len(cert['features'])
    assert work['completed_logs']==sum(r['state']=='complete' for r in cert['logarithms'])
    steps=sum(r['steps_completed'] for r in cert['logarithms'])
    assert work['log_steps_completed']==steps<=work['log_steps_entered']<=steps+1
    assert work['scales_completed']==sum(r['state']=='complete' for r in cert['candidates'])
    if result['status']!='complete':
        assert 'features' not in result and 'candidates' not in result
    geometry=cert['geometry']
    if geometry is None:
        assert not any(cert[k] for k in ('logarithms','raw_features','features','candidates','translated_indices'))
        assert cert['pool'] is None
        return dict(status=result['status'],geometry=False)
    N=c['N']; h=N.bit_length()
    if result['status']=='complete': assert result['N']==N and result['h']==h
    audit.charge('geometry_reference',unit=128*(h+128)**2)
    K=1<<h; S=math.isqrt(N); lower=(2+S)//2+1
    a=lower if lower%2 else lower+1; t=S if S%2 else S-1
    assert geometry==dict(N=N,h=h,K=K,S=S,parent=[2,S+1],child=[lower,S+1],
        first_child_odd=a,cofactor_window=[(N+S-1)//S,N//lower+1],
        extra_translation=t,odd_child_empty=a>S)
    if a>S:
        assert cert['pool'] is None and not cert['features'] and not cert['candidates']
        if result['status']=='complete': assert result['child_is_empty'] and result['features']==[]
        return dict(status=result['status'],empty_child=True)
    if cert['pool'] is None:
        assert result['status']=='resource_limit'; return dict(status='resource_limit',geometry=True)
    audit.charge('pool_reference',unit=256*(h+128)**2)
    pool=cert['pool']; lo=-((-K)//a); hi=min(K-1,(K-1)//(a-2),(2*K-1)//S)
    first=lo if lo%2 else lo+1; count=(hi-first)//2+1
    assert count>0 and pool['lower']==lo and pool['upper']==hi
    assert pool['first']==pool['canonical']==first and pool['count']==count
    assert first*(a-2)<K<=first*a and first*S<2*K
    assert first>=lo and first-2<lo and first+2*(count-1)<=hi<first+2*count
    if h<=6:
        assert literal_pool(K,a,S,audit)==[first+2*j for j in range(count)]
        table=group_table(h,audit)
    else: table=None
    for j,record in enumerate(cert['logarithms']):
        audit.active=dict(stage='log_prefix',index=j)
        check_log(record,h,audit,table)
    expected=[]
    for r in (1,K//4):
        for sign in (1,-1):
            expected.append((sign,r,dict(kind='baseline',translation=sign,length=r)))
    for j,row in enumerate(cert['candidates']):
        audit.active=dict(stage='pool_candidate',index=j)
        scale=first+2*j; sign=1 if scale%8 in (1,3) else -1; lift=sign*scale%(2*K)
        audit.charge('candidate_reference',unit=128*(h+128)**2)
        assert j<count and row['rank']==j and row['scale']==scale and row['sign']==sign
        assert 0<scale<K and scale%2==1 and scale*(a-2)<K<=scale*a and scale*S<2*K
        assert row['lifted_scale']==lift and row['log_index']==j
        if j<len(cert['logarithms']): assert cert['logarithms'][j]['input']==lift
        else: assert j==len(cert['logarithms']) and row['state']=='acquiring_log'
        if 'endpoint' in row:
            log=cert['logarithms'][j]; assert log['state']=='complete'
            assert row['exponent']==log['exponent'] and row['endpoint']==(1-log['exponent'])%(K//2)
            expected.extend([(s,row['endpoint'],dict(kind='pool',rank=j,translation=s)) for s in (1,-1)])
    base_expected=len(expected)
    if len(cert['candidates'])==count and all(r['state']=='complete' for r in cert['candidates']):
        expected.extend([(t*a0,r,dict(kind='large_translation',original_raw=i))
                         for i,(a0,r,_) in enumerate(tuple(expected))])
    assert len(cert['raw_features'])<=len(expected)
    features=[]; index={}; translated={}
    for n,raw in enumerate(cert['raw_features']):
        a0,r,label=expected[n]; key=(h,a0%(2*K),r%(K//2))
        audit.charge('stable_dedup_reference',unit=128*(h+128)*(len(index)+1))
        if key not in index:
            index[key]=len(features); features.append(dict(h=key[0],translation=key[1],length=key[2]))
        assert raw==dict(label=label,feature_index=index[key],translation=key[1],length=key[2])
        if label['kind']=='large_translation':
            original=cert['raw_features'][label['original_raw']]['feature_index']
            assert original not in translated or translated[original]==raw['feature_index']
            translated[original]=raw['feature_index']
    assert cert['features']==features
    if h<=6:
        for f in features: check_small_feature(f,audit)
    if translated:
        base_count=len({r['feature_index'] for r in cert['raw_features'][:base_expected]})
        assert cert['translated_indices']==[translated.get(i) for i in range(base_count)]
    else: assert cert['translated_indices']==[]
    verified_maps=0
    for j,row in enumerate(cert['candidates']):
        if row['state']!='complete': continue
        indices=[cert['raw_features'][4+2*j+s]['feature_index'] for s in (0,1)]
        assert row['feature_indices']==indices
        vectors=[]
        for side in (0,1):
            vector=(1<<indices[side])^(1<<cert['raw_features'][side]['feature_index'])
            if row['sign']==-1: vector^=1<<cert['raw_features'][2+side]['feature_index']
            vectors.append(vector)
            assert signature_combination(features,vector,audit)==carry_signature(side,row['scale'],h,audit)
            if h<=6:
                bits=0
                for i,x in enumerate(range(1,K,2)):
                    audit.charge('literal_iterations',unit=128*(h+128))
                    guard=x%8 in ((1,3) if side==0 else (5,7))
                    value=int(guard)&((row['scale']*x//K)&1); bits|=value<<i
                    if 2<=x<=S: assert (row['scale']*x//K)==int(x>=a)
                assert literal_combination(features,vector,audit)==bits
            verified_maps+=1
        assert row['guarded_coefficients']==vectors
        if 'translated_guarded_coefficients' in row:
            mapping=cert['translated_indices']; d=audit.power(t,-1,2*K); mapped=[]
            assert all(type(i) is int for i in mapping)
            for side,vector in enumerate(vectors):
                target=0
                for i,image in enumerate(mapping):
                    audit.charge('transport_coefficient',unit=len(mapping)+128)
                    if (vector>>i)&1: target^=1<<image
                mapped.append(target)
                guard=0 if ((t if side==0 else -t)%8) in (1,3) else 1
                expected_sig=carry_signature(guard,row['scale']*d,h,audit)^carry_signature(guard,d,h,audit)
                assert signature_combination(features,target,audit)==expected_sig
                if h<=6:
                    expected_mask=0; base=literal_combination(features,vector,audit)
                    for i,x in enumerate(range(1,K,2)):
                        audit.charge('literal_iterations',unit=128*(h+128))
                        y=d*x%K; expected_mask|=((base>>((y-1)//2))&1)<<i
                    assert literal_combination(features,target,audit)==expected_mask
                verified_maps+=1
            assert row['translated_guarded_coefficients']==mapped
    if result['status']=='complete':
        assert pool['state']=='complete' and len(cert['candidates'])==count
        assert len(cert['raw_features'])==8+4*count and len(expected)==len(cert['raw_features'])
        assert result['features']==features and result['candidates']==cert['candidates']
        assert result['raw_feature_count']==8+4*count and not result['child_is_empty']
        assert result['base_feature_count']==len(cert['translated_indices'])
        assert verified_maps==4*count
    if c['label']=='cap-one-log-digit':
        assert steps==1 and work['completed_logs']==0 and work['raw_features']==4
    if c['label']=='cap-four-features':
        assert work['distinct_features']==work['raw_features']==4 and work['completed_logs']==1
        assert cert['candidates'][0]['exponent']==5 and cert['candidates'][0]['endpoint']==28
    return dict(status=result['status'],pool_count=count,emitted_features=len(features),
        completed_logs=work['completed_logs'],global_maps_verified=verified_maps,
        literal_maps=h<=6,empty_child=False)


class Archive(packaging.Archive):
    """Same bounded immutable writer; only the declared record limit differs."""
    def emit(self,value):
        raw=packaging.encode(value,self.ledger,CAPS['max_record_bytes'])
        if self.total+len(raw)>packaging.CAPS['max_archive_bytes']:
            raise packaging.Limit('max_archive_bytes')
        cursor=0
        while cursor<len(raw):
            if self.stream is None: self.start()
            amount=min(len(raw)-cursor,packaging.CAPS['raw_chunk_bytes']-self.used)
            block=raw[cursor:cursor+amount]
            self.ledger['bit_work']+=128*amount
            if self.ledger['bit_work']>packaging.CAPS['max_packaging_bit_work']:
                raise packaging.Limit('max_packaging_bit_work')
            self.ledger['emission_attempt_bytes']+=amount
            self.stream.write(block)
            self.ledger['emitted_bytes']+=amount
            self.ledger['compression_input_bytes']+=amount
            self.part.update(block); self.whole.update(block)
            self.total+=amount; self.used+=amount; cursor+=amount
            if self.used==packaging.CAPS['raw_chunk_bytes']: self.close_part()
        self.lines+=1


def source_bindings(io):
    out={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items(): assert out[name]['sha256']==digest
    return out


def design(io):
    bindings=source_bindings(io)
    io['recipe_acquisition_bit_work']+=CAPS['recipe_acquisition_bit_work']
    io['bit_work']+=CAPS['recipe_acquisition_bit_work']
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('recipe_acquisition')
    return dict(schema='boundary-gate-catalogue-declaration-v1',sources=bindings,
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),calls=recipes(),counts=COUNTS,
        producer_caps=subject.DEFAULT_CAPS,checker_caps=CAPS,
        packaging_caps=packaging.CAPS,policy=POLICY)


def archive_prefix(archive):
    if archive is None: return None
    return dict(committed=archive.chunks,raw_bytes=archive.total,lines=archive.lines,
        active_path=str(archive.path.relative_to(ROOT)) if hasattr(archive,'path') else None)


def prepare():
    directory=RESULTS/'boundary-gate-catalogue-preparation-artifacts'
    failure=RESULTS/'boundary-gate-catalogue-preparation-failure.json'
    if any(p.exists() for p in (PREP,directory,failure)):
        raise FileExistsError('fresh preparation required')
    io=Counter(); checks=[]; archive=None
    try:
        archive=Archive(directory,io)
        archive.emit(dict(finite_float=0.25,integer=1<<8191,
            prefix=dict(status='resource_limit',state='acquiring_log',work=7)))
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
        out=dict(schema='boundary-gate-catalogue-preparation-v1',checks=checks,
            archive=manifest,sources=source_bindings(io),producer_calls=0,
            reference_calls=0,packaging_work=dict(io))
        bound=packaging.write_json(PREP,out,io)
        print(json.dumps(dict(binding=bound,closing_work=dict(io))))
    except Exception as error:
        close_error=None
        if archive is not None:
            try: archive.finish()
            except Exception as extra: close_error=repr(extra)[:2048]
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
            packaging_work=dict(io),producer_calls=0,reference_calls=0,
            archive_error=close_error,archive_prefix=archive_prefix(archive),
            partial_preparation=PREP.exists(),no_retry=True),fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def declare():
    failure=RESULTS/'boundary-gate-catalogue-declaration-failure.json'
    if DECL.exists() or failure.exists(): raise FileExistsError('fresh declaration required')
    io=Counter(); loading=Audit()
    try:
        if (RESULTS/'boundary-gate-catalogue-preparation-failure.json').exists():
            raise ValueError('preparation failure capsule exists')
        spec=design(io); prep=packaging.load(PREP,loading,CAPS['max_decode_bytes'])
        assert len(prep['checks'])==6 and prep['producer_calls']==prep['reference_calls']==0
        assert prep['sources']==spec['sources']
        for chunk in prep['archive']['chunks']:
            actual=packaging.binding(ROOT/chunk['path'],io)
            assert all(actual[k]==chunk[k] for k in ('path','bytes','sha256'))
        bound=packaging.write_json(DECL,spec,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),loading_work=dict(loading))))
    except Exception as error:
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],packaging_work=dict(io),
            loading_work=dict(loading),partial_declaration=DECL.exists(),
            producer_calls=0,reference_calls=0,no_retry=True),fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def prefix_descriptor(result):
    if result is None: return None
    cert=result.get('certificate',{})
    return dict(status=result['status'],reason=result.get('reason'),work=result.get('work'),
        active=result.get('active_operation'),rejected=result.get('rejected_reservation'),
        prefix_counts={k:len(v) for k,v in cert.items() if type(v) is list})


def run_phase(phase,path):
    stem=RESULTS/('boundary-gate-catalogue-'+phase)
    endings=('.json','-progress.json','-progress.json.pending','-failure.json','-failed-summary.json','-artifacts')
    if any(Path(str(stem)+s).exists() for s in endings): raise FileExistsError('fresh phase paths required')
    audit=Audit(); loading=Audit(); io=Counter(); archive=None; current=None; result=None
    cases=None; index=-1; entered=False; archived=False; stage='declaration'; case_arena=0
    started=time.perf_counter()
    summary=dict(schema='boundary-gate-catalogue-controls-v1',phase=phase,calls=0,
        statuses=Counter(),producer_work=Counter(),outcomes=[],all_passed=False)
    def clock_check():
        if time.perf_counter()-started>CAPS['max_phase_seconds']:
            raise packaging.Limit('max_phase_seconds')
    try:
        if (RESULTS/'boundary-gate-catalogue-declaration-failure.json').exists():
            raise ValueError('declaration failure capsule exists')
        spec=packaging.load(path,loading,CAPS['max_decode_bytes'])
        assert spec==design(io)
        summary['declaration']=packaging.binding(path,io)
        if phase=='wide':
            stage='prior_small'; priorpath=RESULTS/'boundary-gate-catalogue-small.json'
            if (RESULTS/'boundary-gate-catalogue-small-failure.json').exists():
                raise ValueError('small failure capsule exists')
            prior=packaging.load(priorpath,loading,CAPS['max_decode_bytes'])
            assert prior['all_passed'] and prior['calls']==COUNTS['small']
            assert prior['declaration']==summary['declaration']
            for chunk in prior['archive']['chunks']:
                actual=packaging.binding(ROOT/chunk['path'],io)
                assert all(actual[k]==chunk[k] for k in ('path','bytes','sha256'))
            summary['accepted_small']=packaging.binding(priorpath,io)
        cases=spec['calls'][phase]
        archive=Archive(Path(str(stem)+'-artifacts'),io)
        for index,current in enumerate(cases):
            entered=archived=False; result=None; case_arena=0
            audit.active=dict(stage='before_call',label=current['label'])
            stage='before_call'; clock_check()
            stage='producer'; entered=True; summary['calls']+=1; tick=time.perf_counter()
            try: result=subject.initial_boundary_catalogue(current['N'],caps=current['caps'])
            except ValueError as error:
                if current['expected']!='raised': raise
                result=dict(status='raised',exception='ValueError',reason=str(error),work={})
            elapsed=time.perf_counter()-tick
            for key,value in result['work'].items():
                if key in ('payload_bits','peak_payload_bits'):
                    summary['producer_work'][key]=max(summary['producer_work'][key],value)
                else: summary['producer_work'][key]+=value
            if summary['producer_work']['bit_work']>CAPS['max_summed_producer_bit_work']:
                raise packaging.Limit('max_summed_producer_bit_work')
            clock_check(); stage='audit'
            width=current['N'].bit_length() if type(current['N']) is int else 1
            arena=4096*(width+128)+1048576
            audit.reserve(arena); case_arena=arena
            audit.charge('case_scratch_acquisition',unit=arena)
            checked=verify(current,result,audit); clock_check()
            stage='archive'
            archive.emit(dict(index=index,case=current,result=result,checked=checked,
                producer_seconds=elapsed,audit_work=dict(audit)))
            archived=True
            summary['statuses'][result['status']]+=1
            summary['outcomes'].append(dict(label=current['label'],status=result['status'],
                reason=result.get('reason'),producer_seconds=elapsed,checked=checked))
            audit.clear_case(); audit['live_bits']-=case_arena; case_arena=0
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
                    audit_failure=repr(error)[:2048],audit_work=dict(audit),audit_active=audit.active))
                archived=True
            except Exception as extra: archival_error=repr(extra)[:2048]
        retained=archive_prefix(archive)
        if archive is not None:
            try: retained=archive.finish()
            except Exception as extra:
                archival_error=repr(extra)[:2048]; retained=archive_prefix(archive)
        capsule=dict(stage=stage,error=repr(error)[:4096],current_case=current,
            current_call_entered=entered,full_acquired_result_archived=archived,
            acquired_prefix=prefix_descriptor(result),audit_work=dict(audit),audit_active=audit.active,
            audit_cache_counts=dict(powers=len(audit.cache),masks=len(audit.masks),signatures=len(audit.signatures)),
            loading_work=dict(loading),archive_prefix=retained,archive_error=archival_error,
            summary=summary,no_retry=True,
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
