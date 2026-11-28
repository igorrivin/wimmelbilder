"""Declared small global-transport controls with a physical-pair oracle.

Import does not call the producer, an arithmetic reference, or a driver.
The oracle never uses the producer's alternating-coordinate reduction.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import time

import global_transport_prefix as subject
import check_root_lift_packets as packaging

ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'code/results'
STEM=RESULTS/'global-transport-prefix-small'
PREP=RESULTS/'global-transport-prefix-preparation.json'
DECL=RESULTS/'global-transport-prefix-declaration.json'
INPUTS=(15,21,33,35,39,51,55,57,65,69,77,85,87,91,93,95,111,115,119,123)
COUNTS=dict(regular=20,invalid=8,resource=11,total=39)
CAPS=dict(max_reference_operations=10**9,max_audit_bit_work=10**18,
    max_payload_bits=512000000,max_integer_bits=16384,max_decode_bytes=8388608,
    max_phase_seconds=1800,max_summed_producer_bit_work=10**16,
    recipe_acquisition_bit_work=10**8,max_literal_bits=7)
SOURCES=('global_transport_prefix.py','check_global_transport_prefix.py',
    'check_root_lift_packets.py','root_lift_packets.py','inverse_involution_parity.py')
SPECS=('global-transport-prefix-implementation.md','global-transport-prefix-controls-plan.md')
FROZEN={'global_transport_prefix.py':'5cc67870fe76bbdf373d660fa267e6ed05e622c22a2f8a81e6108cb356a2b644',
    'check_root_lift_packets.py':'3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py':'4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py':'16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
POLICY=dict(retries=0,cap_increases=0,producer_calls=39,wide_calls=0,
    expectation='all20 regular complete; named invalid/API/cap outcomes exact',
    stopping='unexpected status, reference, wall or packaging failure stops the suffix',
    time_guard='between producer/reference/archive boundaries, not hard interruption',
    scope='exact initial-prefix menu gain at small literal widths; no expected-work law')


class Audit(Counter):
    def __init__(self):
        super().__init__(); self.active=None

    def charge(self,key,amount=1,unit=1):
        self[key]+=amount; self['operations']+=amount; self['bit_work']+=amount*unit
        if self['operations']>CAPS['max_reference_operations']: raise packaging.Limit('audit_operations')
        if self['bit_work']>CAPS['max_audit_bit_work']: raise packaging.Limit('audit_bit_work')

    def reserve(self,bits):
        if self['live_bits']+bits>CAPS['max_payload_bits']: raise packaging.Limit('audit_payload_bits')
        self.charge('reference_storage',unit=bits+128)
        self['live_bits']+=bits; self['peak_bits']=max(self['peak_bits'],self['live_bits'])


class Rows:
    """Lowest-pivot membership; combined targets are reduced independently."""
    def __init__(self,audit,width):
        self.audit=audit; self.width=width; self.pivots={}

    def reduce(self,v,b=0):
        while v:
            self.audit.charge('reference_row_lookup',unit=128*(self.width+128))
            p=(v&-v).bit_length()-1
            if p not in self.pivots: break
            w,c=self.pivots[p]
            self.audit.charge('reference_row_xor',unit=128*(self.width+128))
            v^=w; b^=c
        return v,b

    def add(self,v,b=0):
        v,b=self.reduce(v,b)
        if not v:
            assert b==0
            return False
        self.audit.reserve(8*(self.width+256))
        self.pivots[(v&-v).bit_length()-1]=(v,b)
        return True


def case(label,N,kind='regular',override=None,status='complete'):
    return dict(label=label,N=N,kind=kind,caps=dict(subject.DEFAULT_CAPS,**(override or {})),status=status)


def recipes():
    out=[case('N'+str(N),N) for N in INPUTS]
    for label,N in (('below',13),('even',16),('boolean',True),('string','35')):
        out.append(case('invalid-'+label,N,'invalid',status='invalid'))
    bad=case('invalid-cap-key',35,'invalid',status='raised'); bad['caps']={'unknown':1}; out.append(bad)
    out.append(case('invalid-negative-cap',35,'invalid',{'max_rows':-1},'raised'))
    out.append(case('invalid-wide-cap',35,'invalid',{'max_rows':1<<65},'raised'))
    out.append(case('invalid-literal-width',35,'invalid',{'max_input_bits':9},'raised'))
    for key in subject.DEFAULT_CAPS:
        out.append(case('cap-zero-'+key,35,'cap',{key:0},'resource_limit'))
    out.append(case('cap-promise-only',35,'cap',{'max_rows':1},'resource_limit'))
    out.append(case('cap-one-transport',35,'cap',{'max_rows':7},'resource_limit'))
    assert len(out)==39
    return out


def runs(items,key):
    answer=[]; prior=None
    for x in items:
        tag=key(x)
        if answer and prior==tag: answer[-1][1]=x
        else: answer.append([x,x]); prior=tag
    return answer


def literal_geometry(N,audit):
    h=N.bit_length(); assert h<=CAPS['max_literal_bits']; K=1<<h
    S=0
    for j in range(K//2+1):
        audit.charge('literal_square_root',unit=128*(h+128)**2)
        if j*j<=N: S=j
    cut=(S+2)//2+1
    source=[tuple(pair) for pair in runs(range(2,S+1),lambda x:(x.bit_length(),x>=cut))]
    windows=[]
    for l,r in source:
        audit.charge('reference_window',unit=128*(h+128)**2)
        q,rem=divmod(N,r); windows.append((q+bool(rem),N//l))
    q,rem=divmod(N,S); blo=q+bool(rem); bhi=N//2
    cuts={blo,bhi+1}
    for lo,hi in windows: cuts.update((lo,hi+1))
    audit.charge('reference_target_partition',(bhi-blo+1)*(len(cuts)+1),unit=h+128)
    target=[tuple(pair) for pair in runs(range(blo,bhi+1),lambda y:tuple(y>=c for c in sorted(cuts)))]
    def endpoints(cells):
        result=set()
        for lo,hi in cells:
            odd=[x for x in range(lo,hi+1) if x%2]
            audit.charge('literal_endpoint',hi-lo+1,unit=h+128)
            if odd: result.update((odd[0],odd[-1]))
        return result
    se,te=endpoints(source),endpoints(target); scales={1}
    for a in range(1,K,2):
        hit=False
        for x in se:
            audit.charge('literal_endpoint_image',unit=128*(h+128)**2)
            if a*x%K in te: hit=True
        if hit: scales.add(a)
    for a in tuple(scales):
        for b in range(1,K,2):
            audit.charge('literal_inverse',unit=128*(h+128)**2)
            if a*b%K==1: scales.add(b)
    return dict(h=h,K=K,S=S,cut=cut,source=source,target=target,windows=windows,
        scales=[1]+sorted(scales-{1}),upper_coefficients=sum(1<<i for i,(l,r) in enumerate(source) if l>=cut))


def image_mask(interval,a,K,audit):
    answer=0
    for x in range(interval[0],interval[1]+1):
        audit.charge('literal_image',unit=128*(K.bit_length()+128)**2)
        if x%2: answer|=1<<((a*x%K-1)//2)
    return answer


def outer(left,right,points,audit):
    answer=0
    for i in range(points):
        audit.charge('physical_tensor_row',unit=128*(points*points+128))
        if (left>>i)&1: answer^=right<<(points*i)
    return answer


def transpose(v,points,audit):
    out=0
    for i in range(points):
        for j in range(points):
            audit.charge('physical_transpose',unit=points*points+128)
            if (v>>(i*points+j))&1: out|=1<<(j*points+i)
    return out


def xor_selected(values,coefficients,audit,width):
    assert coefficients>=0 and coefficients.bit_length()<=len(values)
    answer=0
    for i,v in enumerate(values):
        audit.charge('coefficient_xor_scan',unit=128*(width+128))
        if (coefficients>>i)&1: answer^=v
    return answer


def truth_kernel(N,K,audit):
    points=K//2; kernel=0; roots=0
    for i,x in enumerate(range(1,K,2)):
        for j,y in enumerate(range(1,K,2)):
            audit.charge('literal_inverse_pair',unit=128*(K.bit_length()+128)**2)
            if x*y%K==N%K:
                kernel|=1<<(i*points+j)
                if i==j: roots|=1<<i
    return kernel,roots


def value(v,kernel,audit,width):
    audit.charge('literal_kernel_value',unit=128*(width+128))
    return (v&kernel).bit_count()%2


def expected_rows(g,audit):
    K=g['K']; ns=len(g['source']); nt=len(g['target']); cells=g['source']+g['target']
    ids={(a,j):i*len(cells)+j for i,a in enumerate(g['scales']) for j in range(len(cells))}
    diagonal=[]
    for i,(lo,hi) in enumerate(g['windows']):
        diagonal.append([(ids[1,i],ids[1,ns+j]) for j,(l,r) in enumerate(g['target']) if lo<=l and r<=hi])
    rows=[dict(label=dict(kind='promise'),terms=[p for ts in diagonal for p in ts],value=1)]
    for i,A in enumerate(g['source']):
        av=[x for x in range(A[0],A[1]+1) if x%2]
        for j,B in enumerate(g['target']):
            bv=[y for y in range(B[0],B[1]+1) if y%2]; hits=False
            if av and bv:
                low=min(av)*min(bv); high=max(av)*max(bv)
                for k in range(-1,K):
                    audit.charge('literal_lift_interval',unit=128*(g['h']+128)**2)
                    if low<=g['_N']+k*K<=high: hits=True
            if not hits: rows.append(dict(label=dict(kind='range_zero',source=i,target=j),
                terms=[(ids[1,i],ids[1,ns+j])],value=0))
    original=len(rows)
    for a in g['scales'][1:]:
        inverse=None
        for b in range(1,K,2):
            audit.charge('literal_inverse',unit=128*(g['h']+128)**2)
            if a*b%K==1: inverse=b
        for i in range(ns):
            for j in range(nt):
                rows.append(dict(label=dict(kind='transport_difference',scale=a,source=i,target=j),
                    terms=[(ids[1,i],ids[1,ns+j]),(ids[a,i],ids[inverse,ns+j])],value=0))
    return diagonal,rows,original


def physical_terms(terms,masks,points,audit):
    answer=0
    for i,j in terms: answer^=outer(masks[i],masks[j],points,audit)
    return answer


def verify(c,result,audit):
    audit.active=dict(stage='outcome',label=c['label'])
    assert result['status']==c['status']
    if result['status']=='raised': return dict(status='raised')
    assert result['schema']=='global-transport-prefix-v1' and result['caps']==c['caps']
    cert=result['certificate']; work=result['work']
    assert len(cert['features'])<=c['caps']['max_features']
    assert len(cert['basis_masks'])<=c['caps']['max_basis']
    assert len(cert['known_rows'])<=c['caps']['max_rows']
    assert 0<=work['operations']<=c['caps']['max_operations']
    assert 0<=work['bit_work']<=c['caps']['max_bit_work']
    assert 0<=work['payload_bits']<=work['peak_payload_bits']<=c['caps']['max_payload_bits']
    assert work['operations']==sum(v for k,v in work.items() if k not in ('operations','bit_work','payload_bits','peak_payload_bits'))
    if result['status']=='resource_limit':
        rejection=result['rejected_reservation']; key=rejection['cap']
        assert result['reason']==key and rejection['limit']==c['caps'][key]
        assert rejection['requested']>rejection['limit']
        if c['label'].startswith('cap-zero-'): assert key==c['label'][len('cap-zero-'):]
        else: assert key=='max_rows'
        assert 'menus' not in result
    if cert['geometry'] is None:
        assert not cert['features'] and not cert['basis_masks'] and not cert['known_rows'] and not cert['menus']
        return dict(status=result['status'],geometry=False)
    audit.active=dict(stage='geometry',label=c['label']); g=literal_geometry(c['N'],audit)
    assert cert['geometry']==g
    K=g['K']; points=K//2; width=points*points; ns=len(g['source']); cells=g['source']+g['target']
    g['_N']=c['N']; diagonal,expected,original=expected_rows(g,audit)
    kernel,roots=truth_kernel(c['N'],K,audit)
    # The promise is checked only here, independently of the producer's acquisition.
    divisors=[]
    for x in range(2,g['S']+1):
        audit.charge('literal_divisor',unit=128*(g['h']+128)**2)
        if c['N']%x==0: divisors.append(x)
    assert len(divisors)==1 and divisors[0]**2!=c['N']
    # For these fixed cases, trial division also certifies both distinct factors prime.
    for p in (divisors[0],c['N']//divisors[0]):
        for a in range(2,p):
            audit.charge('literal_prime',unit=128*(g['h']+128)**2)
            assert p%a!=0
    masks=[]; functions=Rows(audit,points); base_functions=None
    for index,feature in enumerate(cert['features']):
        audit.active=dict(stage='feature',index=index)
        a,j=g['scales'][index//len(cells)],index%len(cells)
        assert feature['scale']==a and feature['cell']==j
        mask=image_mask(cells[j],a,K,audit); masks.append(mask)
        assert feature['mask']==mask
        assert mask==xor_selected(cert['basis_masks'],feature['coordinates'],audit,points)
        functions.add(mask)
        if index+1==len(cells): base_functions=list(v for v,b in functions.pivots.values())
    independent_basis=Rows(audit,points)
    for mask in cert['basis_masks']: assert independent_basis.add(mask)
    assert len(independent_basis.pivots)==len(functions.pivots)
    assert all(mask in masks for mask in cert['basis_masks'])
    if cert['base_dimension'] is not None:
        assert base_functions is not None and cert['base_dimension']==len(base_functions)
    if 'root_mask' in cert:
        assert cert['root_mask']==roots
        assert cert['basis_root_values']==[(b&roots).bit_count()%2 for b in cert['basis_masks']]
    if cert['diagonal_terms']:
        assert cert['diagonal_terms']==diagonal
    assert cert['known_rows']==expected[:len(cert['known_rows'])]
    if 'original_row_count' in cert: assert cert['original_row_count']==original
    if c['label']=='cap-promise-only': assert len(cert['known_rows'])==1
    if c['label']=='cap-one-transport': assert original==6 and len(cert['known_rows'])==7
    physical=[]
    for i,row in enumerate(cert['known_rows']):
        audit.active=dict(stage='known_row',index=i)
        tensor=physical_terms(row['terms'],masks,points,audit)
        assert value(tensor,kernel,audit,width)==row['value']; physical.append(tensor)
    if not cert['menus']:
        assert result['status']=='resource_limit'
        return dict(status=result['status'],features=len(masks),known_rows=len(physical),geometry=True)
    tensors=[physical_terms(ts,masks,points,audit) for ts in diagonal]
    zero_rows=Rows(audit,width)
    for i,row in enumerate(cert['known_rows'][:original]):
        if row['label']['kind']=='range_zero': zero_rows.add(physical[i])
    lo=g['cut']; hi=g['S']; q,rem=divmod(c['N'],hi)
    left=image_mask([lo,hi],1,K,audit); right=image_mask([q+bool(rem),c['N']//lo],1,K,audit)
    single=outer(left,right,points,audit)
    target_tensor=xor_selected(tensors,g['upper_coefficients'],audit,width)
    assert zero_rows.reduce(single^target_tensor)[0]==0
    actual_target=value(single,kernel,audit,width)
    assert actual_target==sum(x>=lo for x in divisors)%2
    full_functions=list(v for v,b in functions.pivots.values()); oracle_tables={}; checks={}
    for name,menu in cert['menus'].items():
        audit.active=dict(stage='menu',name=name)
        assert name in ('A','B','C')
        dimension=len(base_functions) if name=='A' else len(full_functions)
        count=original if name in ('A','B') else len(expected)
        assert menu['dimension']==dimension and menu['row_count']==count
        assert 0<=menu['inserted_rows']<=count
        basis=base_functions if name=='A' else full_functions
        oracle=Rows(audit,width)
        for i,f in enumerate(basis):
            row=outer(f,f,points,audit); oracle.add(row,value(row,kernel,audit,width))
            for g2 in basis[:i]: oracle.add(outer(f,g2,points,audit)^outer(g2,f,points,audit),0)
        symmetric_rank=len(oracle.pivots)
        for i in range(menu['inserted_rows']): oracle.add(physical[i],cert['known_rows'][i]['value'])
        assert menu['known_rank']==len(oracle.pivots)-symmetric_rank
        relations=Rows(audit,ns)
        for relation in menu['relation_basis']:
            coefficients=relation['coefficients']; proof=relation['known_coefficients']
            assert 0<coefficients<(1<<ns) and proof.bit_length()<=menu['inserted_rows']
            assert relations.add(coefficients,relation['value'])
            tensor=xor_selected(tensors,coefficients,audit,width)
            correction=tensor^xor_selected(physical[:menu['inserted_rows']],proof,audit,width)
            assert correction==transpose(correction,points,audit)
            rhs=value(correction,kernel,audit,width)
            rhs^=xor_selected([r['value'] for r in cert['known_rows'][:menu['inserted_rows']]],proof,audit,1)
            assert rhs==relation['value']
            v,b=oracle.reduce(tensor); assert v==0 and b==relation['value']
        if menu.get('state')!='complete':
            checks[name]=dict(complete=False,checked_relations=len(relations.pivots)); continue
        assert menu['inserted_rows']==count and menu['relation_dimension']==len(relations.pivots)
        table=[]
        for coefficients in range(1<<ns):
            tensor=xor_selected(tensors,coefficients,audit,width)
            v,b=oracle.reduce(tensor); rr,rb=relations.reduce(coefficients)
            assert (v==0)==(rr==0)
            if not v:
                assert b==rb==value(tensor,kernel,audit,width)
                table.append([coefficients,b])
        oracle_tables[name]=table
        target=menu['target']; v,b=oracle.reduce(target_tensor)
        assert target['readable']==(v==0)
        if v:
            assert target['value'] is None and target['known_coefficients'] is None and target['residual']!=0
        else:
            assert target['value']==b==actual_target and target['residual']==0
            proof=target['known_coefficients']
            correction=target_tensor^xor_selected(physical[:count],proof,audit,width)
            assert correction==transpose(correction,points,audit)
            rhs=value(correction,kernel,audit,width)
            rhs^=xor_selected([r['value'] for r in cert['known_rows'][:count]],proof,audit,1)
            assert rhs==actual_target
        checks[name]=dict(complete=True,relation_dimension=len(relations.pivots),
            target_readable=not v,target_value=b if not v else None,relations=table)
    if 'A' in oracle_tables and 'B' in oracle_tables: assert oracle_tables['A']==oracle_tables['B']
    if result['status']=='complete':
        assert result['menus']==cert['menus'] and set(oracle_tables)=={'A','B','C'}
        assert len(cert['features'])==len(g['scales'])*len(cells) and len(physical)==len(expected)
        assert set(map(tuple,oracle_tables['A']))<=set(map(tuple,oracle_tables['C']))
        if len(g['scales'])*cert['base_dimension']==len(functions.pivots):
            assert oracle_tables['A']==oracle_tables['C']
    return dict(status=result['status'],source_cells=ns,target_atoms=len(g['target']),
        scales=len(g['scales']),features=len(masks),feature_rank=len(functions.pivots),
        base_feature_rank=cert['base_dimension'],
        nonempty_copy_labels=len(g['scales'])*cert['base_dimension'],
        copy_dependency_rank=len(g['scales'])*cert['base_dimension']-len(functions.pivots),
        known_rows=len(physical),actual_upper_value=actual_target,single_rectangle_zero_relation=True,
        menus=checks,transport_relation_gain=(checks['C']['relation_dimension']-checks['A']['relation_dimension'])
            if set(oracle_tables)=={'A','B','C'} else None,
        newly_readable=checks['C']['target_readable'] and not checks['A']['target_readable']
            if set(oracle_tables)=={'A','B','C'} else None)


def source_bindings(io):
    found={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items(): assert found[name]['sha256']==digest
    return found


def design(io):
    sources=source_bindings(io)
    io['recipe_acquisition_bit_work']+=CAPS['recipe_acquisition_bit_work']
    io['bit_work']+=CAPS['recipe_acquisition_bit_work']
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']: raise packaging.Limit('recipe_acquisition')
    return dict(schema='global-transport-prefix-declaration-v1',sources=sources,
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),calls=recipes(),counts=COUNTS,
        producer_caps=subject.DEFAULT_CAPS,checker_caps=CAPS,packaging_caps=packaging.CAPS,policy=POLICY)


def archive_prefix(archive):
    if archive is None: return None
    return dict(committed=archive.chunks,raw_bytes=archive.total,lines=archive.lines,
        active_path=str(archive.path.relative_to(ROOT)) if hasattr(archive,'path') else None)


def prepare():
    directory=RESULTS/'global-transport-prefix-preparation-artifacts'
    failure=RESULTS/'global-transport-prefix-preparation-failure.json'
    if any(p.exists() for p in (PREP,directory,failure)): raise FileExistsError('fresh preparation required')
    io=Counter(); checks=[]; archive=None
    try:
        archive=packaging.Archive(directory,io)
        archive.emit(dict(finite_seconds=0.25,tensor=1<<4095,
            prefix=dict(status='resource_limit',stage='transport_rows',known_rows=7)))
        manifest=archive.finish(); checks.append('finite-tensor-prefix-archive')
        for number in (float('inf'),float('-inf'),float('nan')):
            try: packaging.encode(dict(value=number),io,1024)
            except ValueError: checks.append('nonfinite-rejected')
            else: raise AssertionError('nonfinite accepted')
        try: packaging.encode(dict(value=1<<16384),io,1024)
        except packaging.Limit: checks.append('integer-cap-rejected')
        else: raise AssertionError('integer cap missed')
        try: packaging.encode(dict(value='x'*128),io,16)
        except packaging.Limit: checks.append('byte-cap-rejected')
        else: raise AssertionError('byte cap missed')
        output=dict(schema='global-transport-prefix-preparation-v1',checks=checks,archive=manifest,
            sources=source_bindings(io),producer_calls=0,reference_calls=0,packaging_work=dict(io))
        bound=packaging.write_json(PREP,output,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io))))
    except Exception as error:
        close_error=None
        if archive is not None:
            try: archive.finish()
            except Exception as extra: close_error=repr(extra)[:2048]
        fio=Counter()
        packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
            producer_calls=0,reference_calls=0,packaging_work=dict(io),archive_error=close_error,
            archive_prefix=archive_prefix(archive),partial_preparation=PREP.exists(),no_retry=True),fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def declare():
    failure=RESULTS/'global-transport-prefix-declaration-failure.json'
    if DECL.exists() or failure.exists(): raise FileExistsError('fresh declaration required')
    io=Counter(); loading=Audit()
    try:
        if (RESULTS/'global-transport-prefix-preparation-failure.json').exists():
            raise ValueError('preparation failure exists')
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
            loading_work=dict(loading),partial_declaration=DECL.exists(),producer_calls=0,
            reference_calls=0,no_retry=True),fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def acquired_prefix(result):
    if result is None: return None
    cert=result.get('certificate',{})
    return dict(status=result['status'],reason=result.get('reason'),stage=result.get('stage'),
        work=result.get('work'),rejected=result.get('rejected_reservation'),
        prefix_counts={k:len(v) for k,v in cert.items() if type(v) in (list,dict)})


def run(path):
    suffixes=('.json','-progress.json','-progress.json.pending','-failure.json','-failed-summary.json','-artifacts')
    if any(Path(str(STEM)+s).exists() for s in suffixes): raise FileExistsError('fresh run paths required')
    audit=Audit(); loading=Audit(); io=Counter(); archive=None; current=None; result=None
    cases=None; index=-1; entered=False; archived=False; stage='declaration'; live_at_start=0
    started=time.perf_counter()
    summary=dict(schema='global-transport-prefix-controls-v1',calls=0,statuses=Counter(),
        producer_work=Counter(),outcomes=[],all_passed=False)
    def clock_check():
        if time.perf_counter()-started>CAPS['max_phase_seconds']: raise packaging.Limit('max_phase_seconds')
    try:
        if (RESULTS/'global-transport-prefix-declaration-failure.json').exists():
            raise ValueError('declaration failure exists')
        spec=packaging.load(path,loading,CAPS['max_decode_bytes']); assert spec==design(io)
        summary['declaration']=packaging.binding(path,io); cases=spec['calls']
        archive=packaging.Archive(Path(str(STEM)+'-artifacts'),io)
        for index,current in enumerate(cases):
            entered=archived=False; result=None; stage='before_call'; clock_check()
            stage='producer'; entered=True; summary['calls']+=1; tick=time.perf_counter()
            try: result=subject.acquire(current['N'],caps=current['caps'])
            except ValueError as error:
                if current['status']!='raised': raise
                result=dict(status='raised',exception='ValueError',reason=str(error),work={})
            producer_seconds=time.perf_counter()-tick
            for key,number in result['work'].items():
                if key in ('payload_bits','peak_payload_bits'):
                    summary['producer_work'][key]=max(summary['producer_work'][key],number)
                else: summary['producer_work'][key]+=number
            if summary['producer_work']['bit_work']>CAPS['max_summed_producer_bit_work']:
                raise packaging.Limit('max_summed_producer_bit_work')
            clock_check(); stage='audit'; live_at_start=audit['live_bits']
            audit.reserve(32000000)  # Literal expected rows, physical tensors and result scratch.
            audit.active=dict(stage='verify',label=current['label']); checked=verify(current,result,audit)
            clock_check(); stage='archive'
            archive.emit(dict(index=index,case=current,result=result,checked=checked,
                producer_seconds=producer_seconds,audit_work=dict(audit)))
            archived=True
            summary['statuses'][result['status']]+=1
            summary['outcomes'].append(dict(label=current['label'],status=result['status'],reason=result.get('reason'),
                producer_seconds=producer_seconds,checked=checked))
            audit['live_bits']=live_at_start
            if index%4==3:
                summary.update(audit_work=dict(audit),loading_work=dict(loading),packaging_work=dict(io))
                packaging.write_json(Path(str(STEM)+'-progress.json'),summary,io,replace=True)
                print(json.dumps(dict(calls=summary['calls'],label=current['label'])),flush=True)
            clock_check()
        stage='finalization'
        summary.update(all_passed=True,archive=archive.finish(),audit_work=dict(audit),loading_work=dict(loading),
            packaging_work=dict(io),seconds=time.perf_counter()-started)
        bound=packaging.write_json(Path(str(STEM)+'.json'),summary,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),closing_loading=dict(loading))))
    except Exception as error:
        summary['all_passed']=False; archival_error=None
        if archive is not None and result is not None and not archived and stage!='archive':
            try:
                archive.emit(dict(index=index,case=current,result=result,audit_failure=repr(error)[:2048],
                    audit_work=dict(audit),audit_active=audit.active)); archived=True
            except Exception as extra: archival_error=repr(extra)[:2048]
        retained=archive_prefix(archive)
        if archive is not None:
            try: retained=archive.finish()
            except Exception as extra: archival_error=repr(extra)[:2048]; retained=archive_prefix(archive)
        capsule=dict(stage=stage,error=repr(error)[:4096],current_case=current,current_call_entered=entered,
            full_acquired_result_archived=archived,acquired_prefix=acquired_prefix(result),
            audit_work=dict(audit),audit_active=audit.active,loading_work=dict(loading),
            archive_prefix=retained,archive_error=archival_error,summary=summary,no_retry=True,
            unattempted=[c['label'] for c in cases[max(0,index+int(entered)):]] if cases is not None else None,
            packaging_work=dict(io),seconds=time.perf_counter()-started)
        finalpath=Path(str(STEM)+'.json')
        if finalpath.exists():
            failed=Path(str(STEM)+'-failed-summary.json')
            try: finalpath.rename(failed); capsule['failed_partial_summary_path']=str(failed.relative_to(ROOT))
            except OSError as rename_error:
                capsule['failed_summary_rename_error']=repr(rename_error)[:1024]
                capsule['invalid_summary_path']=str(finalpath.relative_to(ROOT))
        fio=Counter()
        packaging.write_json(Path(str(STEM)+'-failure.json'),capsule,fio,failure=True)
        print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('prepare','declare','small'))
    parser.add_argument('--execute',action='store_true')
    parser.add_argument('--declaration',type=Path,default=DECL)
    args=parser.parse_args()
    if args.phase=='prepare': prepare()
    elif args.phase=='declare': declare()
    else:
        if not args.execute: parser.error('reviewed declaration and --execute required')
        run(args.declaration)


if __name__=='__main__': main()
