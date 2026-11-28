"""Source-only independent gate-prefix controls; no calls on import.

The CLI remains declaration-gated. Source review and explicit authorization
must precede preparation/declaration, then the separate numerical phases.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import time

import check_root_lift_packets as packaging
import gate_prefix as subject


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
PREP = RESULTS/'gate-prefix-preparation.json'
DECL = RESULTS/'gate-prefix-declaration.json'
SOURCES = ('gate_prefix.py','check_gate_prefix.py','compact_mask_evaluator.py',
    'inverse_involution_parity.py','check_root_lift_packets.py','root_lift_packets.py')
SPECS = ('gate-prefix-implementation.md','gate-prefix-controls-plan.md')
FROZEN = dict(
    gate_prefix='8cc14daf1634ff52cbf4610590bb9ce0ee3e58495716e9fa4bb4636b956b12bf',
    compact_mask_evaluator='4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694',
    inverse_involution_parity='16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
    check_root_lift_packets='3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    root_lift_packets='4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869')
COUNTS = dict(small_regular=1406, invalid=13, active_caps=12, small=1431, large=508)
CAPS = dict(max_audit_operations=100000000,max_audit_bit_work=10**18,
    max_audit_payload_bits=1000000000,max_summed_producer_bit_work=10**18,
    max_record_bytes=64*1024*1024,max_declaration_bytes=8*1024*1024)
POLICY = dict(retries=0, cap_increases=0, large_gf_calls=0,
    exhaustive_widths=[3,4], exhaustive_gram_widths=[3],
    large_prerequisite='all 1431 small cases passed; all archive bindings verified',
    scope='Descriptor-layer mask and Gram identities; no factorization claim')


class Audit(Counter):
    def __init__(self):
        super().__init__()
        self.active = None
        self.prefix = []
        self.root_cache = {}
        self.power_cache = {}
        self.cache_bits = 0

    def charge(self, key, amount=1, unit=1):
        self[key] += amount
        self['operations'] += amount
        self['bit_work'] += amount*unit
        if self['operations'] > CAPS['max_audit_operations']:
            raise packaging.Limit('max_audit_operations')
        if self['bit_work'] > CAPS['max_audit_bit_work']:
            raise packaging.Limit('max_audit_bit_work')

    def reserve(self, bits):
        self['peak_payload_bits'] = max(self['peak_payload_bits'],bits)
        if bits > CAPS['max_audit_payload_bits']:
            raise packaging.Limit('max_audit_payload_bits')

    def power(self, base, exponent, modulus):
        width = max(1,modulus.bit_length(),base.bit_length())
        key=(base,exponent,modulus)
        self.charge('power_cache_lookup',unit=128*(width+exponent.bit_length()+128)*(len(self.power_cache)+1))
        if key in self.power_cache: return self.power_cache[key]
        self.cache_bits += 8*(2*width+exponent.bit_length()+128)
        self.reserve(self.cache_bits+1048576)
        self.charge('modular_powers',unit=128*(width+128)**2*(exponent.bit_length()+2))
        answer=pow(base,exponent,modulus)
        self.power_cache[key]=answer
        return answer


class Archive(packaging.Archive):
    def emit(self, value):
        raw = packaging.encode(value,self.ledger,CAPS['max_record_bytes'])
        if self.total+len(raw) > packaging.CAPS['max_archive_bytes']:
            raise packaging.Limit('max_archive_bytes')
        cursor = 0
        while cursor < len(raw):
            if self.stream is None:
                self.start()
            amount = min(len(raw)-cursor,packaging.CAPS['raw_chunk_bytes']-self.used)
            block = raw[cursor:cursor+amount]
            self.ledger['bit_work'] += 128*amount
            if self.ledger['bit_work'] > packaging.CAPS['max_packaging_bit_work']:
                raise packaging.Limit('max_packaging_bit_work')
            self.ledger['emission_attempt_bytes'] += amount
            self.stream.write(block)
            self.ledger['emitted_bytes'] += amount
            self.ledger['compression_input_bytes'] += amount
            self.part.update(block); self.whole.update(block)
            self.total += amount; self.used += amount; cursor += amount
            if self.used == packaging.CAPS['raw_chunk_bytes']:
                self.close_part()
        self.lines += 1


def feature(h,a,r):
    return dict(h=h,translation=a,length=r)


def case(label,operation,arguments,*,category='regular',override=None,**extra):
    return dict(label=label,operation=operation,arguments=arguments,
        category=category,caps=dict(subject.DEFAULT_CAPS,**(override or {})),**extra)


def recipes():
    small,large = [],[]
    for h in (3,4):
        K = 1 << h
        fs = [feature(h,a,r) for a in range(1,K,2) for r in range(K//2)]
        for number,f in enumerate(fs):
            small.append(case(f'h{h}-f{number}-descriptor','gate_prefix',list(f.values())))
            small.append(case(f'h{h}-f{number}-compile','compile_masks',[f]))
            for x in range(K):
                small.append(case(f'h{h}-f{number}-x{x}','membership',[f,x]))
        for z in range(16):
            for start in range(0,len(fs),16):
                small.append(case(f'h{h}-gf-z{z}-s{start}','evaluate_prefixes',
                                  [4,z,fs[start:start+16]]))
        gs = fs if h == 3 else [feature(4,a,r) for a in (1,3) for r in (0,1,4,7)]
        for N in range(1,K,2):
            small.append(case(f'h{h}-gram-N{N}','gram_matrix',[N,gs]))
    small.extend([case('empty-gram','gram_matrix',[1,[]]),
                  case('empty-field','evaluate_prefixes',[4,2,[]])])
    invalid = [
        ('low-width','gate_prefix',[2,1,0]),
        ('boolean-width','gate_prefix',[True,1,0]),
        ('negative-length','gate_prefix',[3,1,-1]),
        ('even-translation','gate_prefix',[3,2,1]),
        ('zero-translation','gate_prefix',[3,0,1]),
        ('float-length','gate_prefix',[3,1,1.5]),
        ('extra-feature','compile_masks',[dict(feature(3,1,1),extra=0)]),
        ('point-string','membership',[feature(3,1,1),'1']),
        ('field-point','evaluate_prefixes',[4,16,[feature(3,1,1)]]),
        ('degree-negative','evaluate_prefixes',[-1,0,[]]),
        ('even-N','gram_matrix',[2,[feature(3,1,1)]]),
        ('mixed-widths','gram_matrix',[1,[feature(3,1,1),feature(4,1,1)]])]
    for label,operation,args in invalid:
        small.append(case('invalid-'+label,operation,args,category='invalid',expected='invalid'))
    bad = case('invalid-cap-key','gate_prefix',[3,1,1],category='invalid',expected='raised')
    bad['caps'] = dict(unknown_cap=1)
    small.append(bad)
    f = feature(3,1,1)
    cap_rows = [
        ('width','gate_prefix',[3,1,1],dict(max_word_bits=2)),
        ('integer','gate_prefix',[3,1,1],dict(max_integer_bits=0)),
        ('payload','gate_prefix',[3,1,1],dict(max_payload_bits=0)),
        ('work','gate_prefix',[3,1,1],dict(max_bit_work=0)),
        ('features','gate_prefix',[3,1,1],dict(max_features=0)),
        ('root-zero','gate_prefix',[3,1,1],dict(max_root_helper_calls=0)),
        ('root-one','gate_prefix',[3,1,1],dict(max_root_helper_calls=1)),
        ('pairs','gram_matrix',[1,[f]],dict(max_pairs=0)),
        ('gf-zero','evaluate_prefixes',[4,2,[f]],dict(max_gf_calls=0)),
        ('gf-one','evaluate_prefixes',[4,2,[f]],dict(max_gf_calls=1)),
        ('requests','evaluate_prefixes',[4,2,[f]],dict(max_gf_requests=3)),
        ('side-payload','evaluate_prefixes',[4,2,[f]],dict(max_side_payload_bits=0))]
    for label,operation,args,override in cap_rows:
        small.append(case('cap-'+label,operation,args,category='cap',override=override,
                          expected='resource_limit'))
    for h in (2048,4096):
        K,M = 1 << h,1 << (h-2)
        fs = [feature(h,a,r) for a in (1,3,-1)
              for r in (0,1,M,2*M-1,2*M+1,(1 << (2*h-1))+1)]
        seeds = [0,1,2,3,5,K//3-2,K//3,K//3+2,
                 2*K//3-2,2*K//3,2*K//3+2,K-1]
        for number,f in enumerate(fs):
            large.append(case(f'width{h}-f{number}-descriptor','gate_prefix',list(f.values()),category='wide'))
            large.append(case(f'width{h}-f{number}-compile','compile_masks',[f],category='wide'))
            for j,x in enumerate(seeds):
                large.append(case(f'width{h}-f{number}-point{j}','membership',
                    [f,f['translation']*x % K],category='wide'))
        for j,N in enumerate((K//2+3,K-3)):
            large.append(case(f'width{h}-odd-N{j}-gram','gram_matrix',[N,fs],category='wide'))
    assert len(small)==COUNTS['small'] and len(large)==COUNTS['large']
    return dict(small=small,large=large)


def seed(x,K):
    return int(x % 8 in (1,3) and K <= 3*x < 2*K)


def literal_mask(f,audit):
    h,a,r = (f[k] for k in ('h','translation','length'))
    assert h <= 4
    K = 1 << h
    inva,inverse_three = audit.power(a,-1,K),audit.power(3,-1,K)
    values=[]
    for x in range(K):
        y,bit = inva*x % K,0
        for _ in range(r):
            audit.charge('literal_orbit_steps',unit=32*(h+4)**2)
            bit ^= seed(y,K)
            y = y*inverse_three % K
        values.append(bit)
    return values


def wide_type(f,audit):
    h,a,r=(f[k] for k in ('h','translation','length'))
    audit.charge('wide_type',unit=32*(h+r.bit_length()+4)**2)
    K,M=1 << h,1 << (h-2)
    r %= 2*M; a %= K
    if r == 0: return ('zero',a)
    if r == M: return ('coset',a)
    if r == 1: return ('seed',a)
    assert r == 2*M-1
    return ('seed',a*audit.power(3,-1,K) % K)


def wide_member(f,x,audit):
    kind,a=wide_type(f,audit); K=1 << f['h']
    audit.charge('wide_membership',unit=32*(f['h']+4)**2)
    if kind=='zero': return 0
    y=x*audit.power(a,-1,K) % K
    return int(y % 8 in (1,3)) if kind=='coset' else seed(y,K)


def independent_roots(target,h,audit):
    key=(h,target)
    audit.charge('root_cache_lookup',unit=32*(h+4)*(len(audit.root_cache)+1))
    if key in audit.root_cache: return audit.root_cache[key]
    roots=[1]
    audit.active=dict(kind='binary_root_lift',h=h,target=target,precision=1,roots=roots)
    for precision in range(1,h):
        step=1 << precision; modulus=2*step; nxt=[]
        for root in roots:
            for candidate in (root,root+step):
                audit.charge('root_trials',unit=32*(precision+4)**2)
                if (candidate*candidate-target) % modulus == 0:
                    nxt.append(candidate)
        roots=nxt
        audit.active.update(precision=precision+1,roots=roots)
        if not roots: break
    roots=tuple(sorted(roots))
    audit.cache_bits+=32*(h+128)
    audit.reserve(audit.cache_bits+1048576)
    audit.root_cache[key]=roots
    return roots


def wide_gram(N,left,right,audit):
    ka,a=wide_type(left,audit); kb,b=wide_type(right,audit)
    h=left['h']; K=1 << h
    if 'zero' in (ka,kb) or ka==kb=='coset': return 0
    c=a*b % K
    if ka=='coset' or kb=='coset':
        return int((N*audit.power(c,-1,K) % K) % 8 in (1,3))
    target=N*audit.power(c,-1,K) % K
    return sum(seed(x,K) for x in independent_roots(target,h,audit)) % 2


def field_mul(a,b,audit):
    audit.charge('reference_GF16_multiplications',unit=4096)
    value=0
    for i in range(4):
        if b & (1 << i): value ^= a << i
    for i in range(6,3,-1):
        if value & (1 << i): value ^= 31 << (i-4)
    return value


def field_value(bits,point,audit):
    power,total=1,0
    for bit in bits:
        audit.charge('reference_GF16_additions',unit=256)
        if bit: total ^= power
        power=field_mul(power,point,audit)
    return total


def prefix_formula(h,length,x,audit):
    K=1 << h
    b=audit.power(3,1-length,2*K)
    audit.charge('prefix_membership',unit=32*(h+4)**2)
    return int(x % 8 in (1,3)) & (((3*x//K) ^ (b*x//K)) & 1)


def replay(result,audit):
    cert=result['certificate']; work=result['work']
    audit.charge('certificate_preflight',unit=128*(len(cert['features'])+len(cert['gram_pairs'])+1))
    assert work['domain_points_enumerated']==0
    assert work['root_helper_calls']==len(cert['root_helpers'])
    assert work['completed_root_helpers']==sum(x['state']=='complete' for x in cert['root_helpers'])
    assert work['compiled_features']==sum(x['state']=='complete' for x in cert['features'])
    assert work['completed_pairs']==sum(x['state']=='complete' for x in cert['gram_pairs'])
    assert work['bit_work']==sum(v for k,v in work.items()
        if k.endswith('_bit_work') and k!='gf_selected_bit_work')
    for row in cert['root_helpers']:
        assert row['state']=='complete'
        h,value=row['bits'],row['input']; K=1 << h
        audit.charge('root_helper_replay',unit=32*(h+4)**2)
        proxy=sum(v for k,v in row['work'].items() if k.endswith('_bit_proxy') or k.endswith('_bit_work_proxy'))
        assert proxy==row['observed_proxy']<=row['allowance']
        if row['kind']=='inverse':
            assert value*row['answer'] % K==1 and 0<=row['answer']<K
        else:
            assert tuple(row['answer'])==independent_roots(value,h,audit)
    for row in cert['features']:
        h,a,r=(row['input'][k] for k in ('h','translation','length'))
        K=1 << h; period=K//2; a %= 2*K; r %= period
        assert row['feature']==feature(h,a,r) and row['action_scale']==a%K
        if row['state']!='complete': continue
        d=audit.power(a,-1,2*K)
        half=audit.power(3,1-r//2,2*K); full=audit.power(3,1-r,2*K)
        assert (row['half_prefix_lift'],row['prefix_lift'])==(half,full)
        assert row['inverse_translation']==d and row['inverse_three']==audit.power(3,-1,2*K)
        lifts=[3*d%(2*K),full*d%(2*K)]
        assert row['carry_lifts']==lifts and row['canonical_carries']==[v%K for v in lifts]
        residues=[1,3] if a%8 in (1,3) else [5,7]
        assert row['coset_residues']==residues and row['guard_phase']==(lifts[0]//K)^(lifts[1]//K)
        expected=[]; M=K//4
        for c in [v%K for v in lifts]:
            for t in residues:
                expected.append(dict(prefactor_exponent=(t-1)//2,residue=t,carry=c,
                    request=dict(kind='mask',L0=0,U0=M//2,modulus=M,slope=c%M,
                                 offset=(c*t//8)%M,L1=M//2,U1=M)))
        assert row['terms']==expected and row['guard_length']==M//2
    for pair in cert['gram_pairs']:
        left,right=(cert['features'][pair[k]] for k in ('i','j'))
        h=left['feature']['h']; K=1 << h
        a,b=left['action_scale'],right['action_scale']
        r,s=left['feature']['length'],right['feature']['length']
        assert pair['scales']==[a*b%K,3*a*b%K] and pair['unreduced_sum']==r+s
        assert pair['inverses']==[audit.power(c,-1,K) for c in pair['scales']]
        assert pair['prefix_lifts']==[audit.power(3,1-d//2,2*K) for d in (r,s,r+s)]
        for rootrow in pair['roots']:
            target=cert['gram_input']['canonical_N']*audit.power(rootrow['scale'],-1,K)%K
            assert target==rootrow['target'] and tuple(rootrow['roots'])==independent_roots(target,h,audit)
        for index,prefix in enumerate(pair['prefixes']):
            endpoint=(r,s,r+s)[index]
            assert prefix['endpoint']==endpoint and prefix['length']==endpoint//2
            if 'lift' in prefix:
                assert prefix['lift']==audit.power(3,1-endpoint//2,2*K)
            value=0
            expectedroots=pair['roots'][endpoint&1]['roots']
            for j,item in enumerate(prefix['memberships']):
                assert item['root']==expectedroots[j]
                bit=prefix_formula(h,endpoint//2,item['root'],audit)
                assert item['value']==bit; value ^= bit
            assert prefix['value_prefix']==value
            if prefix['state']=='complete':
                assert len(prefix['memberships'])==len(expectedroots) and prefix['value']==value
        if pair['state']=='complete':
            assert len(pair['prefixes'])==3 and pair['value']==sum(p['value'] for p in pair['prefixes'])%2
    observed=sum(row['result']['work']['bit_work'] for row in cert['gf_stages'] if 'result' in row)
    if cert['side_field'] is not None: observed+=cert['side_field']['work']['bit_work']
    assert observed==work['gf_selected_bit_work']
    for row in cert['gf_stages']:
        if 'result' not in row: continue
        helper=row['result']
        if helper['field'] is not None and helper['field'].get('modulus') is not None:
            assert helper['field']['degree']==4 and helper['field']['modulus']==31
        for requestrow in helper['certificate']['requests']:
            if requestrow['state']!='complete': continue
            req=requestrow['input']; p=req['modulus']
            assert req['kind']=='mask' and req['L0']==0 and 0<=req['U0']<=2
            assert p in (2,4) and 0<=req['point']<16
            audit.reserve(1048576+128*(req['U0']+1))
            audit.charge('literal_raw_mask_entries',req['U0'],4096)
            bits=[int(req['L0']<=x<req['U0'] and req['L1']<=(req['slope']*x+req['offset'])%p<req['U1'])
                  for x in range(req['U0'])]
            assert requestrow['value']==field_value(bits,req['point'],audit)


def verify(case_data,result,audit,wide=False):
    audit.active=dict(kind='case',label=case_data['label'])
    audit.prefix=[]; audit.root_cache={}; audit.power_cache={}; audit.cache_bits=0
    if result['status']=='raised':
        assert case_data.get('expected')=='raised' and result['exception']=='ValueError'
        return dict(api_rejection=True)
    assert result['caps']==case_data['caps'] and result['schema']==subject.SCHEMA
    op,args=case_data['operation'],case_data['arguments']
    inputs=([feature(*args)] if op=='gate_prefix' else
            [args[0]] if op in ('compile_masks','membership') else
            args[2] if op=='evaluate_prefixes' else args[1])
    assert len(result['certificate']['features'])<=len(inputs)
    for index,row in enumerate(result['certificate']['features']):
        assert row['input']==inputs[index]
    if op=='evaluate_prefixes' and result['certificate']['side_field'] is not None:
        assert result['certificate']['side_field']['point']==args[1]
    expected=case_data.get('expected','complete')
    assert result['status']==expected or (wide and result['status']=='resource_limit')
    replay(result,audit)
    if result['status']!='complete':
        assert not any(k in result for k in ('feature','descriptor','terms','value','values','matrix'))
        return dict(prefix_only=True)
    if op in ('gate_prefix','compile_masks','membership'):
        f=feature(*args) if op=='gate_prefix' else args[0]
        row=result['certificate']['features'][0]
        if op=='gate_prefix': assert result['feature']==row['feature'] and result['descriptor']==row
        if op=='compile_masks':
            assert result['terms']==row['terms'] and result['guard_phase']==row['guard_phase']
        if op=='membership':
            expected=wide_member(f,args[1],audit) if wide else literal_mask(f,audit)[args[1]%(1<<f['h'])]
            assert result['value']==expected
        if not wide:
            values=literal_mask(f,audit); K=1<<f['h']
            for x in range(K):
                audit.charge('compiled_mask_points',unit=4096)
                bit=0
                for term in row['terms']:
                    if x%8 != term['residue']: continue
                    req=term['request']; v=(x-term['residue'])//8
                    bit ^= int(req['L0']<=v<req['U0'] and req['L1']<=(req['slope']*v+req['offset'])%req['modulus']<req['U1'])
                bit ^= row['guard_phase']*int(x%8 in row['coset_residues'])
                assert bit==values[x]
    elif op=='evaluate_prefixes':
        assert not wide
        _,point,fs=args
        assert result['values']==[field_value(literal_mask(f,audit)[1::2],point,audit) for f in fs]
    else:
        assert op=='gram_matrix'
        N,fs=args
        truth=None if wide else [literal_mask(f,audit) for f in fs]
        for i,left in enumerate(fs):
            for j,right in enumerate(fs):
                audit.active=dict(kind='final_gram',i=i,j=j)
                if wide:
                    value=wide_gram(N,left,right,audit)
                else:
                    K=1<<left['h']; value=0
                    for x in range(1,K,2):
                        audit.charge('literal_inverse_entries',unit=4096)
                        y=N*audit.power(x,-1,K)%K
                        value ^= truth[i][x]*truth[j][y]
                assert result['matrix'][i][j]==value
        assert len(result['matrix'])==len(fs) and all(len(row)==len(fs) for row in result['matrix'])
    return dict(exact_complete_answer=True,scope='selected masks and Gram, no factor readout')


def design(io):
    sources={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items(): assert sources[name+'.py']['sha256']==digest
    io['bit_work'] += 10**8
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']: raise packaging.Limit('recipe_acquisition')
    return dict(schema='gate-prefix-declaration-v1',sources=sources,
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),calls=recipes(),counts=COUNTS,
        producer_caps=subject.DEFAULT_CAPS,audit_caps=CAPS,packaging_caps=packaging.CAPS,policy=POLICY)


def prepare():
    path=RESULTS/'gate-prefix-preparation-artifacts'
    failure=RESULTS/'gate-prefix-preparation-failure.json'
    if any(p.exists() for p in (PREP,path,failure)): raise FileExistsError('fresh preparation required')
    io,checks=Counter(),[]
    archive=None
    try:
        archive=Archive(path,io)
        archive.emit(dict(finite_float=0.25,integer=1<<8191,partial=dict(status='resource_limit',work=7)))
        manifest=archive.finish(); checks.append('finite-wide-prefix-archive')
        for value in (float('inf'),float('-inf'),float('nan')):
            try: packaging.encode(dict(value=value),io,1024)
            except ValueError: checks.append('nonfinite-rejected')
            else: raise AssertionError('nonfinite accepted')
        try: packaging.encode(dict(value=1<<16384),io,1024)
        except packaging.Limit: checks.append('oversized-integer-rejected')
        else: raise AssertionError('oversized integer accepted')
        try: packaging.encode(dict(value='x'*128),io,16)
        except packaging.Limit: checks.append('byte-cap-rejected')
        else: raise AssertionError('byte cap missed')
        out=dict(schema='gate-prefix-preparation-v1',checks=checks,archive=manifest,
            producer_calls=0,reference_calls=0,
            sources={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES},
            packaging_work=dict(io))
        bound=packaging.write_json(PREP,out,io)
        print(json.dumps(dict(binding=bound,closing_work=dict(io))))
    except Exception as error:
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
            packaging_work=dict(io),producer_calls=0,reference_calls=0,
            archive_chunks=[] if archive is None else archive.chunks),fio,failure=True)
        raise


def declare():
    failure=RESULTS/'gate-prefix-declaration-failure.json'
    if DECL.exists() or failure.exists(): raise FileExistsError('fresh declaration required')
    io=Counter(); loading=Audit()
    try:
        spec=design(io)
        prep=packaging.load(PREP,loading,packaging.CAPS['max_verified_summary_bytes'])
        assert len(prep['checks'])==6 and prep['producer_calls']==prep['reference_calls']==0
        assert prep['sources']==spec['sources']
        print(json.dumps(dict(binding=packaging.write_json(DECL,spec,io),work=dict(io),loading_work=dict(loading))))
    except Exception as error:
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],packaging_work=dict(io),
            loading_work=dict(loading),producer_calls=0,reference_calls=0,
            partial_declaration=DECL.exists(),no_retry=True),fio,failure=True)
        raise


def run(phase,path):
    stem=RESULTS/('gate-prefix-'+phase)
    if any(Path(str(stem)+s).exists() for s in ('.json','-progress.json','-progress.json.pending',
                                               '-failure.json','-failed-summary.json','-artifacts')):
        raise FileExistsError('fresh phase paths required')
    audit,io=Audit(),Counter(); cases=None; archive=None; result=None; current=None
    index=-1; entered=False; archived=False; stage='declaration'; started=time.perf_counter()
    summary=dict(schema='gate-prefix-controls-v1',phase=phase,calls=0,statuses=Counter(),
                 producer_work=Counter(),outcomes=[],all_passed=False)
    try:
        spec=packaging.load(path,audit,CAPS['max_declaration_bytes'])
        assert spec==design(io)
        summary['declaration']=packaging.binding(path,io)
        if phase=='large':
            stage='prior_small'
            priorpath=RESULTS/'gate-prefix-small.json'
            if (RESULTS/'gate-prefix-small-failure.json').exists():
                raise ValueError('small phase has a failure capsule')
            prior=packaging.load(priorpath,audit,packaging.CAPS['max_verified_summary_bytes'])
            assert prior['all_passed'] and prior['calls']==COUNTS['small']
            assert prior['declaration']==summary['declaration']
            for chunk in prior['archive']['chunks']:
                actual=packaging.binding(ROOT/chunk['path'],io)
                assert all(actual[k]==chunk[k] for k in ('path','bytes','sha256'))
            summary['accepted_small']=packaging.binding(priorpath,io)
        cases=spec['calls'][phase]
        archive=Archive(Path(str(stem)+'-artifacts'),io)
        for index,current in enumerate(cases):
            entered=archived=False; result=None; stage='producer'
            summary['calls']+=1; entered=True; tick=time.perf_counter()
            try:
                result=getattr(subject,current['operation'])(*current['arguments'],caps=current['caps'])
            except ValueError as error:
                if current.get('expected')!='raised': raise
                result=dict(status='raised',exception='ValueError',reason=str(error),work={})
            elapsed=time.perf_counter()-tick
            for key,value in result['work'].items():
                if key in ('payload_bits','peak_payload_bits'):
                    summary['producer_work'][key]=max(summary['producer_work'][key],value)
                else: summary['producer_work'][key]+=value
            if summary['producer_work']['bit_work']>CAPS['max_summed_producer_bit_work']:
                raise packaging.Limit('max_summed_producer_bit_work')
            stage='audit'; checked=verify(current,result,audit,phase=='large')
            stage='archive'; archive.emit(dict(index=index,case=current,result=result,
                checked=checked,producer_seconds=elapsed)); archived=True
            summary['statuses'][result['status']]+=1
            summary['outcomes'].append(dict(label=current['label'],status=result['status'],
                reason=result.get('reason'),producer_seconds=elapsed))
            if index%32==31:
                summary.update(audit_work=dict(audit),packaging_work=dict(io))
                packaging.write_json(Path(str(stem)+'-progress.json'),summary,io,replace=True)
                print(json.dumps(dict(calls=summary['calls'],label=current['label'])),flush=True)
        stage='finalization'
        summary.update(all_passed=True,archive=archive.finish(),audit_work=dict(audit),
                       packaging_work=dict(io),seconds=time.perf_counter()-started)
        bound=packaging.write_json(Path(str(stem)+'.json'),summary,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io))))
    except Exception as error:
        summary['all_passed']=False
        archival_error=None
        if archive is not None and result is not None and not archived and stage!='archive':
            try:
                archive.emit(dict(index=index,case=current,result=result,audit_failure=repr(error)[:2048]))
                archived=True
            except Exception as extra: archival_error=repr(extra)[:2048]
        chunks=[]
        if archive is not None:
            try: chunks=archive.finish()
            except Exception as extra:
                archival_error=repr(extra)[:2048]
                chunks=dict(committed=archive.chunks,active_path=str(archive.path.relative_to(ROOT))
                            if hasattr(archive,'path') else None)
        capsule=dict(stage=stage,error=repr(error)[:4096],current_case=current,
            current_call_entered=entered,full_acquired_result_archived=archived,
            current_status=None if result is None else result['status'],
            current_work=None if result is None else result['work'],
            current_prefix_counts=None if result is None else
                {k:len(v) for k,v in result.get('certificate',{}).items() if isinstance(v,list)},
            audit_work=dict(audit),audit_active=audit.active,audit_prefix=audit.prefix,
            archive_prefix=chunks,archive_error=archival_error,summary=summary,no_retry=True,
            unattempted=[c['label'] for c in cases[max(0,index+int(entered)):]] if cases is not None else None,
            packaging_work=dict(io),seconds=time.perf_counter()-started)
        if Path(str(stem)+'.json').exists():
            failed_summary=Path(str(stem)+'-failed-summary.json')
            try:
                Path(str(stem)+'.json').rename(failed_summary)
                capsule['failed_partial_summary_path']=str(failed_summary.relative_to(ROOT))
            except OSError as rename_error:
                capsule['failed_summary_rename_error']=repr(rename_error)[:1024]
                capsule['invalid_summary_path']=str(Path(str(stem)+'.json').relative_to(ROOT))
        fio=Counter()
        packaging.write_json(Path(str(stem)+'-failure.json'),capsule,fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio))))
        raise


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('prepare','declare','small','large'))
    parser.add_argument('--execute',action='store_true')
    parser.add_argument('--declaration',type=Path,default=DECL)
    args=parser.parse_args()
    if args.phase=='prepare': prepare()
    elif args.phase=='declare': declare()
    else:
        if not args.execute: parser.error('numerical phases require --execute and reviewed declaration')
        run(args.phase,args.declaration)


if __name__=='__main__':
    main()
