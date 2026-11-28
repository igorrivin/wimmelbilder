"""Source-only declared controls for sparse copy intersections.

No producer, helper, reference or driver call occurs on import.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import time

import sparse_copy_intersection as subject
import check_root_lift_packets as packaging

ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'code/results'
PREP=RESULTS/'sparse-copy-intersection-preparation.json'
DECL=RESULTS/'sparse-copy-intersection-declaration.json'
COUNTS=dict(small=189,small_regular=160,small_invalid=11,small_caps=18,large=12)
CAPS=dict(max_reference_operations=10**8,max_audit_bit_work=10**18,
    max_payload_bits=512000000,max_integer_bits=16384,max_decode_bytes=8388608,
    max_phase_seconds=1800,max_summed_producer_bit_work=10**19,
    recipe_acquisition_bit_work=10**8,max_recipe_payload_bits=64000000,max_literal_bits=6)
SOURCES=('sparse_copy_intersection.py','check_sparse_copy_intersection.py',
    'check_root_lift_packets.py','root_lift_packets.py','inverse_involution_parity.py')
SPECS=('sparse-copy-intersection-implementation.md','sparse-copy-intersection-controls-plan.md')
FROZEN={'sparse_copy_intersection.py':'47b1a891bc59e43743334a14efd7b3dd4db27ad4d37e2d7863347752f144e5ec',
    'check_root_lift_packets.py':'3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py':'4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py':'16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
POLICY=dict(retries=0,cap_increases=0,small_calls=189,large_calls=12,
    expectation='all regular cases complete; named invalid/API/caps exact',
    stopping='unexpected status, audit, wall or packaging failure stops phase suffix',
    large_gate='bound successful small summary and no small failure capsule',
    time_guard='between producer/reference/archive boundaries, not hard interruption',
    scope='pair-copy intersections and sparse certificates; no joint kernel or target gain')


class Audit(Counter):
    def __init__(self): super().__init__(); self.active=None
    def charge(self,key,amount=1,unit=1):
        self[key]+=amount; self['operations']+=amount; self['bit_work']+=amount*unit
        if self['operations']>CAPS['max_reference_operations']: raise packaging.Limit('audit_operations')
        if self['bit_work']>CAPS['max_audit_bit_work']: raise packaging.Limit('audit_bit_work')
    def reserve(self,bits):
        if self['live_bits']+bits>CAPS['max_payload_bits']: raise packaging.Limit('audit_payload_bits')
        self.charge('reference_storage',unit=bits+128)
        self['live_bits']+=bits; self['peak_bits']=max(self['peak_bits'],self['live_bits'])


def case(label,h,atoms,a,b,kind='regular',override=None,status='complete'):
    return dict(label=label,bits=h,atoms=atoms,left_scale=a,right_scale=b,kind=kind,
        caps=dict(subject.DEFAULT_CAPS,**(override or {})),status=status)


def families(P):
    """All interval families: skip a point, or start an interval of any length."""
    def visit(start,prefix):
        if start==P:
            yield [list(x) for x in prefix]; return
        yield from visit(start+1,prefix)
        for stop in range(start+1,P+1):
            yield from visit(stop,prefix+[(start,stop)])
    return list(visit(0,[]))


def recipes(phase):
    out=[]
    if phase=='small':
        for h,expected in ((1,2),(2,5),(3,34)):
            fs=families(1<<(h-1)); assert len(fs)==expected
            for i,atoms in enumerate(fs):
                for a in range(1,1<<h,2): out.append(case(f'exhaustive-{h}-{i}-{a}',h,atoms,a,1))
        assert len(out)==148
        for h in (4,5,6):
            P=1<<(h-1); K=2*P
            fixtures=(('common',[[0,P//4],[P//2,3*P//4]],5,5),
                ('signed',[[0,1],[2,P//2],[P-2,P]],-3,K+5),
                ('alternating',[[j,j+1] for j in range(0,P,2)],3,7),
                ('full',[[0,P//4],[P//4,P//2],[P//2,P]],K//2+1,-1))
            for name,atoms,a,b in fixtures: out.append(case(f'named-{h}-{name}',h,atoms,a,b))
        base=(3,[[0,1],[1,2]],1,1)
        for key in subject.DEFAULT_CAPS:
            out.append(case('cap-zero-'+key,*base,kind='cap',override={key:0},status='resource_limit'))
        for name,key,limit in (('one-event','max_comparisons',1),
                ('one-output','max_output_components',1),('four-terms','max_total_terms',4)):
            out.append(case('cap-'+name,*base,kind='cap',override={key:limit},status='resource_limit'))
        invalids=(('zero-bits',0,[[0,1]],1,1),('boolean-bits',True,[[0,1]],1,1),
            ('atoms-string',3,'atoms',1,1),('huge-bits',1<<65,[[0,1]],1,1),
            ('empty-atom',3,[[1,1]],1,1),('overlap',3,[[0,2],[1,3]],1,1),
            ('even-left',3,[[0,1]],2,1),('string-right',3,[[0,1]],1,'1'))
        for name,h,atoms,a,b in invalids:
            out.append(case('invalid-'+name,h,atoms,a,b,kind='invalid',status='invalid_input'))
        for name,caps in (('unknown',{'unknown':1}),('negative',{'max_atoms':-1}),
                ('oversized',{'max_atoms':1<<65})):
            item=case('api-'+name,*base,kind='api',status='raised'); item['caps']=caps; out.append(item)
    else:
        for h in (2048,4096):
            K=1<<h; P=K//2; r=h//128; step=P//r
            grid=[[j*step,(j+1)*step] for j in range(r)]
            gaps=[[0,P//8],[P//4,3*P//8],[5*P//8,3*P//4],[7*P//8,P]]
            nonuniform=[[0,P//16],[P//16,P//4],[P//4,P//2],
                [P//2,5*P//8],[5*P//8,7*P//8],[7*P//8,P]]
            fixtures=(('equal-gaps',gaps,5,5),('reflection-gaps',gaps,-1,1),
                ('halfturn-grid',grid,P+1,1),('triple-grid',grid,3,1),
                ('triple-nonuniform',nonuniform,3,1),
                ('signed-common',grid,-3*(K+5),-(K+5)))
            for name,atoms,a,b in fixtures: out.append(case(f'wide-{h}-{name}',h,atoms,a,b))
    assert len(out)==COUNTS[phase]
    return out


def floor_sum(n,m,a,b,audit,h):
    """Independent Euclidean reciprocity, with arbitrary nonnegative inputs."""
    answer=0
    while True:
        audit.charge('floor_reciprocity',unit=64*(h+1)**2)
        q,a=divmod(a,m); answer+=q*n*(n-1)//2
        q,b=divmod(b,m); answer+=q*n
        y=a*n+b
        if y<m: return answer
        n,b=divmod(y,m); m,a=a,m


def overlap(atom,target,beta,offset,P,audit,h):
    lo,hi=atom; L,U=target; n=hi-lo
    audit.charge('count_setup',unit=32*(h+1)**2)
    b=beta*lo+offset
    count=floor_sum(n,P,beta,b+P-L,audit,h)-floor_sum(n,P,beta,b+P-U,audit,h)
    assert 0<=count<=min(hi-lo,U-L)
    return count


def graph_components(atoms,a,b,h,audit,literal):
    K=1<<h; P=K//2; r=len(atoms)
    audit.charge('reference_inverse',unit=128*(h+1)**3)
    beta=(a*pow(b,-1,K))%K; offset=(beta-1)//2
    adjacency=[set() for _ in range(2*r)]; forced=set(); matrix=[]
    for i,A in enumerate(atoms):
        row=[]
        for j,B in enumerate(atoms):
            if literal:
                audit.charge('literal_overlap',A[1]-A[0],unit=32*(h+1)**2)
                count=sum(B[0]<=((beta*x+offset)%P)<B[1] for x in range(*A))
                # The floor-count path is also checked throughout the tiny family.
                assert count==overlap(A,B,beta,offset,P,audit,h)
            else: count=overlap(A,B,beta,offset,P,audit,h)
            row.append(count)
            if count: adjacency[i].add(r+j); adjacency[r+j].add(i)
        matrix.append(row)
        if sum(row)<A[1]-A[0]: forced.add(i)
    for j,B in enumerate(atoms):
        if sum(matrix[i][j] for i in range(r))<B[1]-B[0]: forced.add(r+j)
    unseen=set(range(2*r)); good=[]; bad=set()
    while unseen:
        todo=[min(unseen)]; component=set(); unseen.remove(todo[0])
        while todo:
            v=todo.pop(); component.add(v)
            audit.charge('dense_graph_visit',len(adjacency[v])+1,unit=256)
            for w in adjacency[v]:
                if w in unseen: unseen.remove(w); todo.append(w)
        if component&forced: bad.update(component)
        else: good.append(component)
    return dict(beta=beta,offset=offset,good=good,bad=bad,matrix=matrix)


def boundary_groups(members,atoms,beta,offset,P,audit,h):
    """Construct separate sparse D_B and transformed D_A, then differences."""
    r=len(atoms); A=Counter(); B=Counter()
    audit.charge('boundary_reference',len(members),unit=64*(h+1)**2)
    for v in members:
        lo,hi=atoms[v%r]
        if v<r:
            A[(offset+beta*lo)%P]+=1; A[(offset+beta*hi)%P]-=1
        else: B[lo%P]+=1; B[hi%P]-=1
    F=Counter()
    for x,c in B.items(): F[x]+=c; F[(x+beta)%P]-=c
    for x,c in A.items(): F[x]-=c; F[(x+1)%P]+=c
    # Raw group sizes independently reconstruct the source's early stop counts.
    raw=Counter()
    for v in members:
        lo,hi=atoms[v%r]
        exponents=((offset+beta*lo)%P,(offset+beta*hi)%P,
                   (offset+beta*lo+1)%P,(offset+beta*hi+1)%P) if v<r else (
                   lo%P,hi%P,(lo+beta)%P,(hi+beta)%P)
        raw.update(exponents)
    audit.charge('boundary_sort_reference',len(raw)*(len(raw).bit_length()+1),unit=8*(h+1))
    ordered=sorted(raw); nonzero=next((x for x in ordered if F[x]),None)
    return F,raw,ordered,nonzero


def verify(c,result,audit,large=False):
    assert result['status']==c['status']
    if result['status']=='raised':
        assert c['kind']=='api' and result['exception']=='ValueError'; return dict(status='raised')
    assert result['schema']==subject.SCHEMA and result['caps']==c['caps']
    work=result['work']; cert=result['certificate']; status=result['status']
    assert work['charged_bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work') and k not in ('charged_bit_work','diagnostic_prepaid_bit_work'))
    assert work['diagnostic_prepaid_bit_work']==subject.DIAGNOSTIC_BIT_WORK
    assert work['diagnostic_reserved_bits']==subject.DIAGNOSTIC_BITS
    assert 0<=work['live_payload_bits']<=work['peak_payload_bits']<=c['caps']['max_payload_bits']
    assert work['certificate_bits']<=c['caps']['max_certificate_bits']
    assert work['helper_completed_calls']<=work['helper_calls']<=2
    if status!='complete': assert 'intersection_dimension' not in result and 'all_vertices_classified' not in result
    if status=='resource_limit':
        rejection=result['rejected']; assert result['reason']==rejection['cap']
        assert rejection['limit']==c['caps'][rejection['cap']] and rejection['requested']>rejection['limit']
        changed=[k for k in subject.DEFAULT_CAPS if c['caps'][k]!=subject.DEFAULT_CAPS[k]]
        assert len(changed)==1 and rejection['cap']==changed[0]
    else: assert result['rejected'] is None
    for key,cap in (('comparisons_entered','max_comparisons'),('committed_events','max_history'),
            ('selected_atom_visits','max_member_visits'),('raw_terms','max_total_terms'),
            ('heap_pops','max_heap_pops'),('membership_queries_entered','max_membership_queries')):
        assert work[key]<=c['caps'][cap]
    assert len(cert['components'])<=c['caps']['max_output_components']
    if work['charged_bit_work']>c['caps']['max_bit_work']:
        assert status=='resource_limit' and result['reason']=='max_bit_work'
    if status=='invalid_input':
        assert not cert['history'] and not cert['components'] and result['pending'] is None
        assert work['helper_calls']==work['helper_completed_calls']==0 and not result['helper_work']
        admitted=1 if c['label']=='invalid-overlap' else 0
        assert work['validated_atoms']==admitted
        expected_prefix=[tuple(x) for x in c['atoms'][:admitted]] if admitted else []
        assert cert['input']['atoms']==expected_prefix
        if cert['normalization']:
            h=c['bits']; audit.charge('invalid_prefix_reference',unit=128*(h+1)**2)
            K=1<<h
            assert cert['normalization']==dict(modulus=K,index_domain=K//2,
                left_scale=c['left_scale']%K,right_scale=c['right_scale']%K)
        return dict(status=status,validated_atoms=admitted)
    h=c['bits']; atoms=[tuple(x) for x in c['atoms']]; r=len(atoms); K=1<<h; P=K//2
    supplied=cert['input']; normalized=cert['normalization']
    assert supplied['atoms']==atoms[:work['validated_atoms']]
    if 'bits' in supplied:
        assert all(supplied[k]==c[v] for k,v in (('bits','bits'),('left_scale','left_scale'),('right_scale','right_scale')))
        assert supplied['expected_atoms']==r
    audit.charge('normalization_reference',unit=128*(h+1)**3)
    a,b=c['left_scale']%K,c['right_scale']%K; beta=a*pow(b,-1,K)%K; offset=(beta-1)//2
    expected=dict(modulus=K,index_domain=P,left_scale=a,right_scale=b,
        right_inverse=pow(b,-1,K),beta=beta,offset=offset,relative_inverse=pow(beta,-1,K))
    assert all(expected[k]==v for k,v in normalized.items())
    assert work['helper_completed_calls']==sum(k in normalized for k in ('right_inverse','relative_inverse'))
    hw=Counter()
    for name,value in (('right_inverse',b),('relative_inverse',beta)):
        if name not in normalized: continue
        hw['inverse_calls']+=1; hw['max_integer_bits']=max(hw['max_integer_bits'],h)
        precision=1
        while precision<h:
            audit.charge('helper_counter_reference',unit=32*(h+1)**2)
            precision=min(h,2*precision)
            hw['inverse_newton_steps']+=1
            hw['inverse_bit_work_proxy']+=8*precision*precision+4*value.bit_length()
        hw['inverse_verification_bit_work_proxy']+=value.bit_length()*h
    assert dict(hw)==result['helper_work']
    assert sum(v for key,v in hw.items() if key.endswith('_bit_work_proxy'))<=work.get('inverse_prepaid_bit_work',0)
    if work['validated_atoms']<r or 'relative_inverse' not in normalized:
        assert not cert['history'] and not cert['components'] and result['pending'] is None
        return dict(status=status,validated_atoms=work['validated_atoms'],committed_events=0)
    graph=graph_components(atoms,a,b,h,audit,not large)
    groups={i:[i] for i in range(2*r)}; root_of=list(range(2*r)); sealed=set(); forced=set(); OUT=2*r
    sealed_output=[]; committed_selected=0; committed_grouped=0; committed_probes=0
    def probe(index,root):
        audit.charge('point_probe_reference',unit=64*(h+1)**2+256*(r+1))
        left_index=((expected['relative_inverse']*(2*index+1))%K-1)//2
        li=next((i for i,(lo,hi) in enumerate(atoms) if lo<=left_index<hi),None)
        ri=next((i for i,(lo,hi) in enumerate(atoms) if lo<=index<hi),None)
        lr=OUT if li is None else root_of[li]; rr=OUT if ri is None else root_of[r+ri]
        return dict(index=index,left_index=left_index,left_atom=li,right_atom=ri,
            left_root=lr,right_root=rr,difference=int(rr==root)-int(lr==root))
    def check_event(event,committed):
        nonlocal committed_selected,committed_grouped,committed_probes
        active=[v for v in groups if v not in sealed]
        audit.charge('minimum_active_scan',len(active)+1,unit=256*(r+1))
        root=min(active,key=lambda v:(len(groups[v]),min(groups[v])))
        members=groups[root]; count=len(members)
        assert event['root']==root and event['size']==count and event['minimum']==min(members)
        F,raw,ordered,nonzero=boundary_groups(members,atoms,beta,offset,P,audit,h)
        stop=len(ordered) if nonzero is None else ordered.index(nonzero)+1
        expected_grouped=sum(raw[x] for x in ordered[:stop])
        assert 0<=event['boundary_atoms_completed']<=count
        if event['boundary_sorted']: assert event['boundary_atoms_completed']==count
        assert 0<=event['groups_checked']<=stop and 0<=event['grouped_terms']<=expected_grouped
        finished=event['boundary_zero'] or event['boundary_nonzero'] is not None
        if committed: assert finished
        if finished:
            assert event['boundary_atoms_completed']==count and event['boundary_sorted']
            assert event['groups_checked']==stop and event['grouped_terms']==expected_grouped
            assert event['boundary_zero']==(nonzero is None)
            assert event['boundary_nonzero']==(None if nonzero is None else dict(index=nonzero,coefficient=F[nonzero]))
        probes=event['probes']; expected_probes=[]; witness=None
        if finished:
            indices=[0] if nonzero is None else [(nonzero-s)%P for s in (0,1,beta,1+beta)]
            for index in indices:
                p=probe(index,root); expected_probes.append(p)
                if p['difference']: witness=p; break
            assert probes==expected_probes[:len(probes)]
        else: assert not probes
        decision=event['decision']; complete_decision=finished and len(probes)==len(expected_probes)
        if decision is not None:
            assert complete_decision
            if witness is None:
                expected_decision=dict(kind='seal',component=len(sealed_output))
                assert decision==expected_decision
                assert set(members) in graph['good']
                component=dict(id=len(sealed_output),root=root,minimum=min(members),size=count,
                    left_atoms=[v for v in members if v<r],right_atoms=[v-r for v in members if v>=r])
                if committed:
                    assert cert['components'][len(sealed_output)]==component
                    sealed_output.append(component); sealed.add(root)
                elif event['prepared_component'] is not None: assert event['prepared_component']==component
            else:
                other=witness['left_root'] if witness['right_root']==root else witness['right_root']
                expected_decision=dict(kind='force' if other==OUT else 'merge',other=other,
                    point=b*(2*witness['index']+1)%K)
                assert other!=root and other not in sealed
                if other!=OUT:
                    assert len(groups[other])>=count
                    keep,drop=other,root
                    if len(groups[other])==count and min(members)<min(groups[other]): keep,drop=root,other
                    if committed: expected_decision.update(keep=keep,drop=drop)
                assert decision==expected_decision
                if committed:
                    if other==OUT:
                        assert set(members)<=graph['bad']
                        for v in members: root_of[v]=OUT; forced.add(v)
                        del groups[root]
                    else:
                        groups[keep]+=groups[drop]
                        for v in groups[drop]: root_of[v]=keep
                        del groups[drop]
        else: assert not committed and event['prepared_component'] is None
        if committed:
            assert event['prepared_component'] is None
            committed_selected+=count; committed_grouped+=expected_grouped; committed_probes+=len(probes)
        return complete_decision
    for i,event in enumerate(cert['history']):
        assert event['event']==i; check_event(event,True)
    pending=result['pending']; pending_complete=False
    if pending is not None:
        assert pending['event']==len(cert['history']); pending_complete=check_event(pending,False)
    elif type(result['active_operation']) is dict and result['active_operation'].get('kind')=='selected':
        active=[v for v in groups if v not in sealed]
        audit.charge('pending_selection_reference',len(active)+1,unit=256*(r+1))
        selected=min(active,key=lambda v:(len(groups[v]),min(groups[v])))
        assert result['active_operation']==dict(kind='selected',root=selected,size=len(groups[selected]))
    assert cert['components']==sealed_output
    assert work['committed_events']==len(cert['history'])<=2*r
    assert work['sealed_vertices']==sum(x['size'] for x in sealed_output) and work['forced_vertices']==len(forced)
    assert work['output_atom_visits']==work['sealed_vertices']+(pending['prepared_component']['size']
        if pending and pending['prepared_component'] is not None else 0)
    assert work['comparisons_entered']==len(cert['history'])+int(pending is not None)
    assert work['comparisons_completed']==len(cert['history'])+int(pending_complete)
    assert work['selected_atom_visits']==committed_selected+(pending['boundary_atoms_completed'] if pending else 0)
    assert work['raw_terms']==4*work['selected_atom_visits']
    assert work['grouped_terms']==committed_grouped+(pending['grouped_terms'] if pending else 0)
    assert work['membership_queries_completed']==committed_probes+(len(pending['probes']) if pending else 0)
    assert work['membership_queries_completed']<=work['membership_queries_entered']<=work['membership_queries_completed']+1
    assert work['active_components']==len(groups)-len(sealed)
    if status=='complete':
        assert not pending and work['active_components']==0 and len(forced)==len(graph['bad'])
        assert result['all_vertices_classified'] and result['intersection_dimension']==len(graph['good'])==len(sealed_output)
        assert len(cert['history'])<=2*r
        assert work['selected_atom_visits']<=2*r*((max(1,2*r)).bit_length()+1)
    return dict(status=status,atoms=r,committed_events=len(cert['history']),sealed_components=len(sealed_output),
        reference_dimension=len(graph['good']),dimension=result.get('intersection_dimension'),
        graph_kind='floor-count' if large else 'literal-and-floor',point_domain_enumerated=not large,
        pending_comparison=pending is not None,selected_atom_visits=work['selected_atom_visits'])

def source_bindings(io):
    found={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items(): assert found[name]['sha256']==digest
    return found


def design(io):
    sources=source_bindings(io)
    # A fixed prepaid recipe arena covers BOTH complete case lists and their
    # temporary construction. It is separate from decoded JSON and run replay.
    io['recipe_reserved_bits']=CAPS['max_recipe_payload_bits']
    io['recipe_acquisition_bit_work']+=CAPS['recipe_acquisition_bit_work']
    io['bit_work']+=CAPS['recipe_acquisition_bit_work']
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']: raise packaging.Limit('recipe_acquisition')
    return dict(schema='sparse-copy-intersection-declaration-v1',sources=sources,
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),calls={phase:recipes(phase) for phase in ('small','large')},counts=COUNTS,
        producer_caps=subject.DEFAULT_CAPS,checker_caps=CAPS,packaging_caps=packaging.CAPS,policy=POLICY)


def archive_prefix(archive):
    if archive is None: return None
    return dict(committed=archive.chunks,raw_bytes=archive.total,lines=archive.lines,
        active_path=str(archive.path.relative_to(ROOT)) if hasattr(archive,'path') else None)


def prepare():
    directory=RESULTS/'sparse-copy-intersection-preparation-artifacts'
    failure=RESULTS/'sparse-copy-intersection-preparation-failure.json'
    if any(p.exists() for p in (PREP,directory,failure)): raise FileExistsError('fresh preparation required')
    io=Counter(); checks=[]; archive=None
    try:
        archive=packaging.Archive(directory,io)
        archive.emit(dict(finite_seconds=0.25,tensor=1<<4095,
            prefix=dict(status='resource_limit',stage='acquisition',committed_events=7)))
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
        output=dict(schema='sparse-copy-intersection-preparation-v1',checks=checks,archive=manifest,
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
    failure=RESULTS/'sparse-copy-intersection-declaration-failure.json'
    if DECL.exists() or failure.exists(): raise FileExistsError('fresh declaration required')
    io=Counter(); loading=Audit()
    try:
        if (RESULTS/'sparse-copy-intersection-preparation-failure.json').exists():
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
        work=result.get('work'),rejected=result.get('rejected'),
        prefix_counts={k:len(v) for k,v in cert.items() if type(v) in (list,dict)})


def run(phase,path):
    STEM=RESULTS/('sparse-copy-intersection-'+phase)
    suffixes=('.json','-progress.json','-progress.json.pending','-failure.json','-failed-summary.json','-artifacts')
    if any(Path(str(STEM)+s).exists() for s in suffixes): raise FileExistsError('fresh run paths required')
    audit=Audit(); loading=Audit(); io=Counter(); archive=None; current=None; result=None
    cases=None; index=-1; entered=False; archived=False; stage='declaration'; live_at_start=0
    started=time.perf_counter()
    summary=dict(schema='sparse-copy-intersection-controls-v1',phase=phase,calls=0,statuses=Counter(),
        producer_work=Counter(),helper_work=Counter(),outcomes=[],all_passed=False)
    def clock_check():
        if time.perf_counter()-started>CAPS['max_phase_seconds']: raise packaging.Limit('max_phase_seconds')
    try:
        if (RESULTS/'sparse-copy-intersection-declaration-failure.json').exists():
            raise ValueError('declaration failure exists')
        spec=packaging.load(path,loading,CAPS['max_decode_bytes']); assert spec==design(io)
        summary['declaration']=packaging.binding(path,io); cases=spec['calls'][phase]
        if phase=='large':
            small=RESULTS/'sparse-copy-intersection-small.json'
            if (RESULTS/'sparse-copy-intersection-small-failure.json').exists():
                raise ValueError('small failure exists')
            prior=packaging.load(small,loading,CAPS['max_decode_bytes'])
            assert prior['all_passed'] and prior['calls']==COUNTS['small']
            assert prior['phase']=='small' and prior['declaration']==summary['declaration']
            summary['accepted_small']=packaging.binding(small,io)
            for chunk in prior['archive']['chunks']:
                actual=packaging.binding(ROOT/chunk['path'],io)
                assert all(actual[k]==chunk[k] for k in ('path','bytes','sha256'))
        archive=packaging.Archive(Path(str(STEM)+'-artifacts'),io)
        for index,current in enumerate(cases):
            entered=archived=False; result=None; stage='before_call'; clock_check()
            stage='producer'; entered=True; summary['calls']+=1; tick=time.perf_counter()
            try: result=subject.acquire_copy_intersection(current['bits'],current['atoms'],
                current['left_scale'],current['right_scale'],caps=current['caps'])
            except ValueError as error:
                if current['status']!='raised': raise
                result=dict(status='raised',exception='ValueError',reason=str(error),work={})
            producer_seconds=time.perf_counter()-tick
            for key,number in result['work'].items():
                if key in ('live_payload_bits','peak_payload_bits','certificate_bits','maximum_input_bits'):
                    summary['producer_work'][key]=max(summary['producer_work'][key],number)
                else: summary['producer_work'][key]+=number
            for key,number in result.get('helper_work',{}).items():
                if key=='max_integer_bits': summary['helper_work'][key]=max(summary['helper_work'][key],number)
                else: summary['helper_work'][key]+=number
            if (summary['producer_work']['charged_bit_work']+summary['producer_work']['diagnostic_prepaid_bit_work']
                    >CAPS['max_summed_producer_bit_work']):
                raise packaging.Limit('max_summed_producer_bit_work')
            clock_check(); stage='audit'; live_at_start=audit['live_bits']
            h=current['bits'] if type(current['bits']) is int and 1<=current['bits']<=8192 else 64
            r=len(current['atoms']) if type(current['atoms']) in (list,tuple) else 0
            audit.reserve(8000000+16*(r+1)**2*(h+128))  # Full count graph and replay scratch.
            audit.active=dict(stage='verify',label=current['label']); checked=verify(current,result,audit,phase=='large')
            clock_check(); stage='archive'
            archive.emit(dict(index=index,case=current,result=result,checked=checked,
                producer_seconds=producer_seconds,audit_work=dict(audit)))
            archived=True
            summary['statuses'][result['status']]+=1
            summary['outcomes'].append(dict(label=current['label'],status=result['status'],reason=result.get('reason'),
                producer_seconds=producer_seconds,checked=checked))
            audit['live_bits']=live_at_start
            if index%16==15 or phase=='large':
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
    parser.add_argument('phase',choices=('prepare','declare','small','large'))
    parser.add_argument('--execute',action='store_true')
    parser.add_argument('--declaration',type=Path,default=DECL)
    args=parser.parse_args()
    if args.phase=='prepare': prepare()
    elif args.phase=='declare': declare()
    else:
        if not args.execute: parser.error('reviewed declaration and --execute required')
        run(args.phase,args.declaration)


if __name__=='__main__': main()
