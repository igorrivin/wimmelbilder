"""Fixed auxiliary-prefix controls, source-only until reviewed CLI enablement.

Import defines APIs only. No producer, helper or reference runs on import.
The bounded saved-artifact protocol uses immutable framing helpers and a new
independent class/auxiliary geometry plus complete-menu reference.
"""
from collections import Counter
import argparse
import gzip
import json
import math
from pathlib import Path
import time

import auxiliary_prefix_alignment_readout as subject
import check_retained_prefix_alignment as prior
import check_prefix_alignment_readout_v2 as framing
import check_sparse_copy_intersection as sparse_reference
import check_root_lift_packets as packaging

READY = True  # Explicit gated CLI; root alone runs the sealed stages.
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
PREFIX = 'auxiliary-prefix-alignment-'
PREP = RESULTS / (PREFIX + 'preparation.json')
DECL = RESULTS / (PREFIX + 'declaration.json')
CAPS = dict(max_reference_operations=2000000000, max_audit_bit_work=10**20,
    max_payload_bits=4000000000, max_literal_bits=10, max_literal_cells=32,
    max_target_labels=8)
COMMON = dict(max_source_cells=8, max_cells=32, max_variables=1024,
    max_retained_cuts=16, max_auxiliary_endpoints=32, max_raw_candidates=4096,
    max_scales=4096, max_sparse_calls=4096)
PROTOCOL = dict(small_calls=30, large_calls=6, retries=0,
    policy_arena_bits=64000000, summary_arena_bits=64000000,
    case_arena_bits=64000000, per_entry_allowance=1048576,
    max_decode_bytes=8388608, phase_seconds=7200,
    max_total_archive_bytes=2147483648, max_total_packaging_bit_work=10**18,
    max_total_json_objects=500000000, max_total_producer_bit_work=10**20,
    archive_schema='prefix-alignment-shard-v2', prime_certificates_replayed=False)
SOURCES = ('check_auxiliary_prefix_alignment.py','auxiliary_prefix_alignment_readout.py',
    'check_retained_prefix_alignment.py','retained_prefix_alignment_readout.py',
    'prefix_alignment_readout.py','check_prefix_alignment_readout_v2.py',
    'sparse_copy_intersection.py','check_sparse_copy_intersection.py',
    'inverse_involution_parity.py','check_root_lift_packets.py','root_lift_packets.py')
SPECS = ('auxiliary-prefix-alignment-readout-plan.md','auxiliary-prefix-controls-plan.md')
FROZEN = dict(prior.FROZEN)
FROZEN.update({
    'auxiliary_prefix_alignment_readout.py':'58a0cb552743f32c0b72c9c8e97c10df694debd0fc295dbdc4cfb92e238b8ee6',
    'check_retained_prefix_alignment.py':'d864734806fb40f91eb53631c93aee65800eb18d9d8facbb67808e5650f33b49'})
FIXTURES = framing.FIXTURES
Rows, ForestOracle = prior.Rows, prior.ForestOracle
parity, xor_selected = prior.parity, prior.xor_selected
cell_union, rectangle, no_product_lift = prior.cell_union, prior.rectangle, prior.no_product_lift
evaluate, literal_kernel, literal_components = prior.evaluate, prior.literal_kernel, prior.literal_components
relation_table, one_hot_postprocess = prior.relation_table, prior.one_hot_postprocess
projected, lift_dual = prior.projected, prior.lift_dual
expected_source_row, replay_separators = prior.expected_source_row, prior.replay_separators
replay_retained_semantics = prior.replay_retained_semantics


class Audit(Counter):
    def __init__(self):
        super().__init__(); self.active=None
    def charge(self,key,amount=1,unit=1):
        assert amount>=0 and unit>=0
        self[key]+=amount;self['operations']+=amount;self['bit_work']+=amount*unit
        if self['operations']>CAPS['max_reference_operations']:raise packaging.Limit('audit_operations')
        if self['bit_work']>CAPS['max_audit_bit_work']:raise packaging.Limit('audit_bit_work')
    def reserve(self,bits):
        assert bits>=0
        if self['live_bits']+bits>CAPS['max_payload_bits']:raise packaging.Limit('audit_payload_bits')
        self.charge('reference_storage',unit=bits+128)
        self['live_bits']+=bits;self['peak_bits']=max(self['peak_bits'],self['live_bits'])
    def release(self,bits):
        assert 0<=bits<=self['live_bits'];self['live_bits']-=bits


def packet(interval, n, audit):
    """Exact inverse-three interval recipe, with signed ceilings and provenance."""
    audit.charge('packet_setup',unit=128*(n+1)**2)
    P=1<<(n-1);a,b=interval[0]//2,(interval[1]+1)//2
    pieces=[];endpoints=[]
    for j in range(3):
        audit.charge('packet_piece',unit=128*(n+1)**2)
        lo=max(0,-(-(a+j*P-1)//3));hi=min(P,-(-(b+j*P-1)//3))
        if lo<hi:
            assert a+j*P<=3*lo+1 and 3*(hi-1)+1<b+j*P
            assert lo==0 or 3*(lo-1)+1<a+j*P
            assert hi==P or 3*hi+1>=b+j*P
            pieces.append([lo,hi]);endpoints.extend((2*lo,2*hi))
    assert all(A[1]<=B[0] for A,B in zip(pieces,pieces[1:]))
    assert sum(hi-lo for lo,hi in pieces)==b-a
    if n<=CAPS['max_literal_bits']:
        for u in range(P):
            audit.charge('packet_literal',unit=128*(n+1)**2)
            assert any(lo<=u<hi for lo,hi in pieces)==(a<=(3*u+1)%P<b)
    return dict(interval=list(interval),index_interval=[a,b],pieces=pieces,
                endpoints=endpoints,multiplier=3)


def geometry(case,audit):
    N=case['N'];n=N.bit_length();cuts=case['retained_cuts'];target_cut=case['target_cut']
    auxiliary=case['auxiliary_endpoints'];h=case['class_h']
    source_bound=(n if h is None else 1)+len(cuts)+2
    audit.reserve(128*(source_bound+len(auxiliary)+16)*(n+1024))
    audit.charge('geometry_setup',unit=256*(n+1)**2)
    K,P,S=1<<n,1<<(n-1),math.isqrt(N)
    assert S*S<=N<(S+1)*(S+1)
    assert all(type(c) is int and 2<=c<=S+1 for c in cuts+[target_cut])
    if h is None:lo,hi=2,S;annuli=[1<<e for e in range(1,S.bit_length())]
    else:
        assert type(h) is int and 1<=h<n and (1<<h)<=S
        lo,hi=1<<h,min((1<<(h+1))-1,S);annuli=[]
    normalized=sorted(set(cuts+[target_cut]))
    boundaries=sorted(set([lo,hi+1]+annuli+[c for c in normalized if lo<c<=hi]))
    source=[[a,b-1] for a,b in zip(boundaries,boundaries[1:]) if lo<=a<b<=hi+1]
    windows=[]
    for a,b in source:
        audit.charge('cofactor_geometry',unit=128*(n+1)**2)
        windows.append([(N-1)//b+1,N//a])
    blo,bhi=(N-1)//hi+1,N//lo;endpoints=[blo,bhi+1]
    for a,b in windows:endpoints.extend((a,b+1))
    audit.charge('endpoint_sort',unit=128*(len(endpoints)+1)**2*(n+1))
    endpoints=sorted(set(endpoints))
    target=[[a,b-1] for a,b in zip(endpoints,endpoints[1:]) if blo<=a<b<=bhi+1]
    base=[0,1,P]+[e//2 for e in endpoints]
    for a,b in source:base.extend((a//2,(b+1)//2))
    audit.charge('auxiliary_partition_sort',unit=128*(len(base)+len(auxiliary)+1)**2*(n+1))
    base=sorted(set(base));aux=sorted(set(auxiliary));indices=sorted(set(e//2 for e in aux))
    full=sorted(set(base+indices));atoms=list(zip(full,full[1:]));E=len(atoms)
    assert E<=32 and len(source)<=8
    return dict(N=N,h=n,K=K,P=P,S=S,cut=target_cut,source=source,windows=windows,
        target=target,target_cuts=endpoints,target_span=[blo,bhi],cuts=full,atoms=atoms,
        E=E,width=E*E,point_cells=[i for i,(a,b) in enumerate(atoms) if b-a==1],
        normalized_cuts=normalized,base_cuts=base,auxiliary=aux,aux_indices=indices,
        source_domain=[lo,hi],mode='global' if h is None else 'conditional_class',class_h=h)


def label(g,index,audit):
    audit.charge('point_cell_lookup',g['E'],64*(g['h']+1))
    found=[i for i,(lo,hi) in enumerate(g['atoms']) if lo<=index<hi]
    assert len(found)==1
    return found[0]


class Arithmetic:
    """Independent binary roots and Euclidean inverses, exact-key cached per case."""
    def __init__(self,g,audit):self.g,self.audit,self.inverses,self.roots=g,audit,{},{}
    def inverse(self,x,bits=None):
        h=self.g['h'] if bits is None else bits;key=(x,h);a=self.audit
        a.charge('inverse_cache_lookup',len(self.inverses)+1,128*(h+1))
        if key not in self.inverses:
            a.reserve(16*(h+128));a.charge('independent_inverse',unit=256*(h+1)**3)
            K=1<<h;value=pow(x,-1,K);assert value*x%K==1;self.inverses[key]=value
        return self.inverses[key]
    def square_roots(self,x,bits=None):
        h=self.g['h'] if bits is None else bits;key=(x,h);a=self.audit
        a.charge('root_cache_lookup',len(self.roots)+1,128*(h+1))
        if key not in self.roots:
            a.reserve(64*(h+128));a.charge('root_scratch',unit=1024*(h+1))
            roots=[1];modulus=2
            for step in range(1,h):
                a.charge('binary_root_level',unit=64*(step+1))
                extended=[];newmod=2*modulus
                for root in roots:
                    for candidate in (root,root+modulus):
                        a.charge('binary_root_candidate',unit=128*(step+2)**2)
                        if candidate*candidate%newmod==x%newmod:extended.append(candidate)
                roots=extended;modulus=newmod
                assert len(roots)<=4
                if not roots:break
            a.charge('root_final_sort',unit=1024*(h+1)**2)
            roots=sorted(roots)
            assert all(0<r<(1<<h) and r*r%(1<<h)==x for r in roots)
            self.roots[key]=roots
        return self.roots[key]
    def scaled(self,c):
        g=self.g;self.audit.charge('scaled_root_target',unit=128*(g['h']+1)**2)
        return self.square_roots(g['N']*self.inverse(c)%g['K'])


def endpoint_catalogue(g,arith,audit):
    """Independent closed congruences; no producer's lazy graph subset used."""
    P=g['P'];events=[];raw=[];n=g['h']
    audit.reserve(64*(g['E']+1)**2*(n+512))
    for i,b in enumerate(g['cuts'][:-1]):
        for j,p in enumerate(g['cuts'][:-1]):
            audit.charge('endpoint_congruences',unit=256*(n+1)**2)
            z=(b-p-1)%P
            two=[] if z%2 else [z//2,z//2+P//2]
            inverse=arith.inverse(2*p+1,n-1)
            zero=(b-p)*inverse%P;one=(b-p-1)*inverse%P
            event=dict(b=i,p=j,slope_two=two,odd_zero=zero,odd_one=one)
            if n<=CAPS['max_literal_bits']:
                exhaustive=[u for u in range(P) if (2*u-(b-p-1))%P==0]
                audit.charge('endpoint_literal',P,128*(n+1)**2)
                assert exhaustive==two
                assert sum(((2*p+1)*u-(b-p))%P==0 for u in range(P))==1
                assert ((2*p+1)*zero-(b-p))%P==0 and ((2*p+1)*one-(b-p-1))%P==0
            events.append(event);raw.extend(two+[zero,one])
    audit.charge('catalogue_sort',unit=128*(len(raw)+1)**2*(n+1))
    scales=sorted({2*u+1 for u in raw})
    return events,scales,len(raw)


def wide_components(g,scale,audit):
    """BFS discovers only unvisited opposite vertices using exact floor counts."""
    E=g['E'];unseen=set(range(2*E));groups=[];n=g['h'];P=g['P']
    audit.charge('wide_graph_setup',unit=4096*(E+1)**2)
    while unseen:
        initial=min(unseen);unseen.remove(initial);queue=[initial];cursor=0
        while cursor<len(queue):
            v=queue[cursor];cursor+=1
            opposite=[w for w in sorted(unseen) if (v<E)!=(w<E)]
            for w in opposite:
                i,j=(v,w-E) if v<E else (w,v-E)
                count=sparse_reference.overlap(g['atoms'][i],g['atoms'][j],scale,
                    (scale-1)//2,P,audit,n)
                if count:unseen.remove(w);queue.append(w)
        groups.append(sorted(queue))
    components=[dict(left=[v for v in group if v<E],right=[v-E for v in group if v>=E]) for group in groups]
    left,right=[None]*E,[None]*E
    for k,component in enumerate(components):
        assert component['left'] and component['right']
        for i in component['left']:left[i]=k
        for j in component['right']:right[j]=k
    return dict(scale=scale,components=components,left=left,right=right,root_values=None)


def baseline_rows(g,truth,audit,literal):
    """Valued baseline; wide truth stores ONLY diagonals and point-star values."""
    E=g['E'];rows=[];zeros=set()
    audit.reserve(4096*(E+1)**2+16*(g['width']+256)*(4*E*E+8*E+32))
    for i,(lo,hi) in enumerate(g['atoms']):
        diagonal=1<<(i*E+i);rows.append((diagonal,evaluate(g,diagonal,truth,audit),'diagonal'))
        for j in range(i+1,E):rows.append(((1<<(i*E+j))|(1<<(j*E+i)),0,'symmetry'))
        rows.extend(((rectangle(g,[i],range(E),audit),(hi-lo)%2,'margin'),
                     (rectangle(g,range(E),[i],audit),(hi-lo)%2,'margin')))
        for j,(a,b) in enumerate(g['atoms']):
            if no_product_lift(g,[2*lo+1,2*hi-1],[2*a+1,2*b-1],audit):
                rows.append((1<<(i*E+j),0,'range_zero'));zeros.add((min(i,j),max(i,j)))
    obligations=[rectangle(g,cell_union(g,A,audit),cell_union(g,B,audit),audit)
                 for A,B in zip(g['source'],g['windows'])]
    promise=xor_selected(obligations,(1<<len(obligations))-1,audit,g['width'])
    rows.append((promise,1,'annular_promise'))
    for A in g['source']:
        for B in g['target']:
            if no_product_lift(g,A,B,audit):
                rows.append((rectangle(g,cell_union(g,A,audit),cell_union(g,B,audit),audit),0,'original_zero'))
    upper_mask=sum(1<<i for i,(lo,_) in enumerate(g['source']) if lo>=g['cut'])
    upper=xor_selected(obligations,upper_mask,audit,g['width'])
    if literal:
        for row,rhs,_ in rows:assert evaluate(g,row,truth,audit)==rhs
    return rows,obligations,upper,upper_mask,promise,zeros


def oracle(case,factors,audit):
    g=geometry(case,audit);n=g['h'];literal=n<=CAPS['max_literal_bits'];E=g['E']
    arith=Arithmetic(g,audit)
    audit.charge('fixture_promise',unit=256*(n+1)**2)
    p,q=sorted(factors);assert 1<p<q and p*q==g['N'] and p%2==q%2==1
    if literal:
        for prime in (p,q):
            for d in range(2,math.isqrt(prime)+1):
                audit.charge('small_fixture_division',unit=128*(n+1)**2)
                assert prime%d
    lo,hi=g['source_domain'];promised=lo<=p<=hi
    assert promised or case['label']=='false-class'
    if literal:truth,labels=literal_kernel(g,audit)
    else:
        labels=None;truth=0
        for root in arith.scaled(1):
            i=label(g,root//2,audit);truth^=1<<(i*E+i)
        for i in g['point_cells']:
            x=2*g['atoms'][i][0]+1;y=g['N']*arith.inverse(x)%g['K'];j=label(g,y//2,audit)
            truth|=(1<<(i*E+j))|(1<<(j*E+i))
    events,catalogue,raw=endpoint_catalogue(g,arith,audit)
    if not promised:
        obligations=[rectangle(g,cell_union(g,A,audit),cell_union(g,B,audit),audit)
            for A,B in zip(g['source'],g['windows'])]
        upper_mask=sum(1<<i for i,(lo,_) in enumerate(g['source']) if lo>=g['cut'])
        return dict(geometry=g,truth=truth,labels=labels,graphs=[],arithmetic=arith,
            catalogue_events=events,catalogue=catalogue,raw_candidates=raw,
            obligations=obligations,upper=xor_selected(obligations,upper_mask,audit,g['width']),
            upper_coefficients=upper_mask,menus={},tables={},one_hot={},upper_results={},
            actual_promise=False,literal=True)
    base,obligations,upper,upper_mask,promise,zeros=baseline_rows(g,truth,audit,literal)
    menus={name:Rows(audit,g['width']) for name in ('A','B','C')}
    for rows in menus.values():
        for row,rhs,_ in base:rows.add(row,rhs)
    for i in range(E):
        for j in range(E):
            if i in g['point_cells'] or j in g['point_cells']:
                row=1<<(i*E+j);value=evaluate(g,row,truth,audit)
                menus['B'].add(row,value);menus['C'].add(row,value)
    forests={name:ForestOracle(g,truth,promise,zeros,name=='B',audit) for name in ('A','B')}
    graphs=[];scales=range(1,g['K'],2) if literal else catalogue
    audit.reserve((len(scales)+1)*(1024*(E+1)+16*(n+128)))
    for scale in scales:
        audit.active=dict(case=case['label'],stage='complete_menu',scale=scale)
        graph=literal_components(g,scale,labels,audit) if literal else wide_components(g,scale,audit)
        graphs.append(graph)
        for index,comp in enumerate(graph['components']):
            row=rectangle(g,comp['left'],comp['right'],audit)
            residual,inferred=menus['C'].reduce(row)
            if literal:
                value=graph['root_values'][index];assert evaluate(g,row,truth,audit)==value
            elif not residual:value=inferred
            else:
                roots=arith.scaled(scale)
                value=sum(label(g,r//2,audit) in comp['left'] for r in roots)%2
            menus['C'].add(row,value)
            for other in graph['components'][index+1:]:
                polar=rectangle(g,comp['left'],other['right'],audit)^rectangle(g,other['left'],comp['right'],audit)
                if literal:assert evaluate(g,polar,truth,audit)==0
                menus['C'].add(polar,0)
    # All scales outside the endpoint catalogue have only the whole-domain
    # aligned direction. Its constant is independently fixed by the margins.
    assert menus['C'].reduce(rectangle(g,range(E),range(E),audit))==(0,g['P']%2)
    tables={name:relation_table(g,rows,obligations,audit) for name,rows in menus.items()}
    hot={name:one_hot_postprocess(table,len(obligations),upper_mask,audit) for name,table in tables.items()}
    true_index=next(i for i,(a,b) in enumerate(g['source']) if a<=p<=b)
    upper_results={}
    for name,rows in menus.items():
        for mask,value in enumerate(tables[name]['values']):
            if value is not None:assert value==((mask>>true_index)&1)
            if name in forests:
                test=forests[name].test(xor_selected(obligations,mask,audit,g['width']))
                assert test['determined']==(value is not None) and test['value']==value
        residual,value=rows.reduce(upper);value=None if residual else value
        assert value==tables[name]['values'][upper_mask]
        upper_results[name]=dict(determined=not residual,value=value)
        hot[name]['candidate_odd_point_mass']=sum((g['source'][i][1]+1)//2-g['source'][i][0]//2 for i in hot[name]['candidates'])
        assert true_index in hot[name]['candidates']
        if hot[name]['upper_value'] is not None:assert hot[name]['upper_value']==(p>=g['cut'])
    return dict(geometry=g,truth=truth,labels=labels,graphs=graphs,arithmetic=arith,
        catalogue_events=events,catalogue=catalogue,raw_candidates=raw,
        baseline_rows=base,obligations=obligations,upper=upper,upper_coefficients=upper_mask,
        menus=menus,tables=tables,upper_results=upper_results,forests=forests,one_hot=hot,
        actual_promise=True,literal=literal)


def check_geometry_prefix(g,supplied,audit):
    if supplied is None:return
    state=supplied['state'];assert state in ('source','windows','partition','partition_complete','incidences','complete')
    audit.charge('geometry_prefix',unit=128*(g['h']+g['E']+128)**2)
    for key,value in (('bits',g['h']),('modulus',g['K']),('index_domain',g['P']),('S',g['S']),
        ('cut',g['cut']),('cells',g['E']),('full_variables',g['width']),('mode',g['mode']),
        ('class_h',g['class_h']),('source_domain',g['source_domain'])):
        if key in supplied:assert supplied[key]==value
    full=state in ('partition','partition_complete','incidences','complete')
    for key in ('source','windows'):
        prefix=[list(x) for x in supplied[key]];assert prefix==g[key][:len(prefix)]
        if full or (key=='source' and state=='windows'):assert prefix==g[key]
    for key,expected in (('target',g['target']),('target_span',g['target_span']),
        ('target_cuts',g['target_cuts']),('base_partition_cuts',g['base_cuts']),
        ('partition_cuts',g['cuts']),('auxiliary_index_cuts',g['aux_indices'])):
        if supplied.get(key) is not None:
            actual=[list(x) for x in supplied[key]] if key=='target' else supplied[key]
            assert actual==expected
    if supplied['source_labels_before_auxiliary'] is not None:assert supplied['source_labels_before_auxiliary']==len(g['source'])
    assert 0<=supplied['auxiliary_processed']<=len(g['aux_indices'])
    if state in ('partition_complete','incidences','complete'):
        assert supplied['auxiliary_processed']==len(g['aux_indices'])
        assert supplied['source_labels_after_auxiliary']==len(g['source'])
        for key in ('source','windows','target','target_cuts','base_partition_cuts','partition_cuts','cells','full_variables'):
            assert supplied.get(key) is not None
    for key,expected in (('source_cells',[cell_union(g,A,audit) for A in g['source']]),
                         ('target_cells',[cell_union(g,B,audit) for B in g['target']])):
        if key in supplied:
            assert supplied[key]==expected[:len(supplied[key])]
            if state=='complete':assert supplied[key]==expected
    if state in ('incidences','complete'):
        assert supplied['point_cells']==g['point_cells']
        assert supplied['kept_cells']==[i for i in range(g['E']) if i not in g['point_cells']]
        assert supplied['upper_coefficients']==sum(1<<i for i,(lo,_) in enumerate(g['source']) if lo>=g['cut'])


def check_request_prefix(case,result,audit):
    record=result['certificate']['cut_input']
    if record is None:return
    n=case['N'].bit_length();S=math.isqrt(case['N']);K=1<<n
    audit.charge('request_prefix',unit=128*(n+len(case['retained_cuts'])+32)**2)
    assert record['state'] in ('validating_class','validating_cuts','validating_auxiliary','validated','complete')
    mode='global' if case['class_h'] is None else 'conditional_class'
    if record['mode'] is not None:
        assert record['mode']==mode and record['class_h']==case['class_h']
        expected=[2,S] if mode=='global' else [1<<case['class_h'],min((1<<(case['class_h']+1))-1,S)]
        assert record['source_domain']==expected
    assert record['retained_cuts']==case['retained_cuts'][:len(record['retained_cuts'])]
    assert all(type(c) is int and 2<=c<=S+1 for c in record['retained_cuts'])
    for key in ('target_cut','excluded_labels'):
        if record[key] is not None:assert record[key]==case[key]
    raw=case['auxiliary_endpoints']
    assert type(raw) in (list,tuple)
    assert record['auxiliary_endpoints']==list(raw[:len(record['auxiliary_endpoints'])])
    assert all(type(x) is int and 0<=x<=K for x in record['auxiliary_endpoints'])
    if record['normalized_cuts'] is not None:
        assert record['retained_cuts']==case['retained_cuts'] and record['auxiliary_endpoints']==list(raw)
        assert record['normalized_cuts']==sorted(set(case['retained_cuts']+[case['target_cut']]))
    if record['normalized_auxiliary_endpoints'] is not None:
        assert record['normalized_auxiliary_endpoints']==sorted(set(raw))
        assert record['auxiliary_index_cuts']==sorted({x//2 for x in raw})
    if record['state']=='complete':assert record['source_label_count']==len(result['certificate']['geometry']['source'])
    premise=result['class_premise']
    assert premise['mode']==record['mode'] and premise['class_h']==record['class_h']
    assert premise['source_domain']==record['source_domain'] and premise['truth_checked'] is False


def check_catalogue(g,cert,audit,reference):
    events=reference['catalogue_events'];raw=0
    for event,expected in zip(cert['catalogue'],events):
        assert event==expected;raw+=len(event['slope_two'])+2
    assert len(cert['catalogue'])<=len(events)
    if cert['scales']:
        assert len(cert['catalogue'])==len(events)
        assert cert['scales']==reference['catalogue'][:len(cert['scales'])]
    return raw


def verify_sparse_prefix(c,result,audit,reference):
    assert result['status']==c['status']
    if result['status']=='raised':
        assert c['kind']=='api' and result['exception']=='ValueError'; return dict(status='raised')
    assert result['schema']==sparse_reference.subject.SCHEMA and result['caps']==c['caps']
    work=result['work']; cert=result['certificate']; status=result['status']
    assert work['charged_bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work') and k not in ('charged_bit_work','diagnostic_prepaid_bit_work'))
    assert work['diagnostic_prepaid_bit_work']==sparse_reference.subject.DIAGNOSTIC_BIT_WORK
    assert work['diagnostic_reserved_bits']==sparse_reference.subject.DIAGNOSTIC_BITS
    assert 0<=work['live_payload_bits']<=work['peak_payload_bits']<=c['caps']['max_payload_bits']
    assert work['certificate_bits']<=c['caps']['max_certificate_bits']
    assert work['helper_completed_calls']<=work['helper_calls']<=2
    if status!='complete': assert 'intersection_dimension' not in result and 'all_vertices_classified' not in result
    if status=='resource_limit':
        rejection=result['rejected']; assert result['reason']==rejection['cap']
        assert rejection['limit']==c['caps'][rejection['cap']] and rejection['requested']>rejection['limit']
        # Nested budgets intentionally override several parent-derived limits.
        # The actual rejected field/value remains checked above; the old
        # one-overridden-cap fixture restriction is inapplicable here.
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
    graph=dict(good=[set(comp['left'])|{r+j for j in comp['right']} for comp in reference['components']],bad=set())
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
        F,raw,ordered,nonzero=sparse_reference.boundary_groups(members,atoms,beta,offset,P,audit,h)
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
        graph_kind='independent-complete-components',point_domain_enumerated=False,
        pending_comparison=pending is not None,selected_atom_visits=work['selected_atom_visits'])


def check_graphs(g, cert, oracle, audit):
    reference = {graph['scale']: graph for graph in oracle['graphs']}
    checked = {}
    for graph_index, record in enumerate(cert['graphs']):
        scale_id = record['scale_id']
        assert scale_id not in checked and record['scale'] == cert['scales'][scale_id]
        scale, child = record['scale'], record['child']
        if child is not None:
            assert child['status'] in ('complete', 'resource_limit')
            arena = 8000000 + 16 * (g['E'] + 1)**2 * (g['h'] + 128)
            audit.reserve(arena)
            try:
                verify_sparse_prefix(dict(label='prefix-child', kind='regular', status=child['status'],
                    bits=g['h'], atoms=g['atoms'], left_scale=scale, right_scale=1,
                    caps=record['child_caps']), child, audit, reference[scale])
            finally:
                audit.release(arena)
        if record['state'] != 'complete':
            assert graph_index == len(cert['graphs']) - 1
            continue
        components = record['components'] if child is None else child['certificate']['components']
        actual = {(tuple(sorted(c['left_atoms'])), tuple(sorted(c['right_atoms']))) for c in components}
        expected = {(tuple(c['left']), tuple(c['right'])) for c in reference[scale]['components']}
        assert actual == expected and record['component_count'] == len(components)
        left, right = [None] * g['E'], [None] * g['E']
        for i, component in enumerate(components):
            for cell in component['left_atoms']:
                assert left[cell] is None
                left[cell] = i
            for cell in component['right_atoms']:
                assert right[cell] is None
                right[cell] = i
        assert record['source_labels'] == left and record['target_labels'] == right
        assert record['moved_nonsingleton_cells'] == [i for i in range(g['E'])
            if i not in g['point_cells'] and left[i] != right[i]]
        if record['root_data'] is not None:
            roots=oracle['arithmetic'].scaled(scale)
            parities=[0]*len(components)
            for root in roots:
                parities[left[label(g,root//2,audit)]]^=1
            data = record['root_data']
            assert data['roots'] == roots and data['parities'] == parities
            assert data['inverse'] * scale % g['K'] == 1
            assert data['target'] == g['N'] * data['inverse'] % g['K']
        checked[scale_id] = dict(record=record, components=components, left=left, right=right)
    return checked


def replay_producer(case, result, oracle, audit):
    status = result['status']
    assert status in case.get('allowed_statuses', [case.get('status')])
    if status == 'raised':
        assert result['exception'] == 'ValueError'
        return dict(status=status)
    assert result['schema'] == 'auxiliary-prefix-alignment-readout-v1' and result['caps'] == case['caps']
    cert, work = result['certificate'], result['work']
    assert work['charged_bit_work'] == sum(value for key, value in work.items()
        if key.endswith('_bit_work') and key not in ('charged_bit_work', 'diagnostic_prepaid_bit_work'))
    assert work['diagnostic_reserved_bits'] == 32768 and work['diagnostic_prepaid_bit_work'] == 131072
    if work['charged_bit_work'] > case['caps']['max_bit_work']:
        assert status == 'resource_limit' and result['reason'] == 'max_bit_work'
    assert 0 <= work['live_payload_bits'] <= work['peak_payload_bits'] <= case['caps']['max_payload_bits']
    assert work['certificate_bits'] <= case['caps']['max_certificate_bits']
    for key, cap in (('rows', 'max_rows'), ('proof_nodes', 'max_proof_nodes'),
            ('elimination_steps', 'max_elimination_steps'), ('primitive_calls', 'max_primitive_calls'),
            ('sparse_calls', 'max_sparse_calls'), ('raw_candidates', 'max_raw_candidates'),
            ('scales', 'max_scales'), ('bin_updates', 'max_bin_updates')):
        assert work.get(key, 0) <= case['caps'][cap]
    if status != 'complete':
        assert not any(key in result for key in ('menus', 'point_relation_gain', 'alignment_relation_gain', 'retained_semantics'))
    if status == 'resource_limit':
        rejected = result['rejected']
        if rejected is None:
            assert result['reason'] == 'sparse_child_resource_limit'
            assert cert['graphs'] and cert['graphs'][-1]['child']['status'] == 'resource_limit'
        else:
            assert result['reason'] == rejected['cap']
            assert rejected['limit'] == case['caps'][rejected['cap']] and rejected['requested'] > rejected['limit']
        if case.get('expected_cap') is not None:
            assert result['reason'] == case['expected_cap']
    else:
        assert result['rejected'] is None
    if cert['input'] is not None:
        assert cert['input'] == dict(N=case['N'], bits=case['N'].bit_length())
    check_request_prefix(case, result, audit)
    if status == 'invalid_input':
        assert not cert['rows'] and not cert['graphs'] and not cert['primitive_records']
        return dict(status=status, cut_input_state=None if cert['cut_input'] is None else cert['cut_input']['state'])
    g = oracle['geometry'] if oracle is not None else geometry(case,audit)
    check_geometry_prefix(g, cert['geometry'], audit)
    if cert['geometry'] is None or cert['geometry']['state'] != 'complete':
        assert status == 'resource_limit' and not cert['rows'] and not cert['graphs']
        return dict(status=status, geometry_state=None if cert['geometry'] is None else cert['geometry']['state'])
    truth = oracle['truth']
    if 'unit_root_parities' in cert:
        assert cert['unit_root_parities'] == [truth >> (i * g['E'] + i) & 1 for i in range(g['E'])]
    for primitive in cert['primitive_records']:
        if primitive['state'] == 'complete':
            bits, value = primitive['bits'], primitive['value']
            audit.charge('primitive_reference', unit=128 * (bits + 1)**3)
            if primitive['kind'] == 'inverse':
                assert primitive['result'] == oracle['arithmetic'].inverse(value,bits)
            else:
                assert primitive['kind'] == 'roots'
                roots = oracle['arithmetic'].square_roots(value,bits)
                assert primitive['result'] == roots
        else:
            assert primitive is cert['primitive_records'][-1]
    assert work['primitive_calls'] == len(cert['primitive_records'])
    assert work['primitive_completed_calls'] == sum(x['state'] == 'complete' for x in cert['primitive_records'])
    proxy = sum(v for k, v in result['primitive_work'].items() if k.endswith('_bit_work_proxy') or k.endswith('_bit_proxy'))
    assert proxy <= work.get('primitive_prepaid_bit_work', 0)
    point_data = cert['point_data']
    if point_data is not None:
        expected_mask = 0
        for i, point in enumerate(point_data['points']):
            cell = g['point_cells'][i]
            p = 2 * g['atoms'][cell][0] + 1
            assert point['cell'] == cell and point['point'] == p
            assert p * point['inverse'] % g['K'] == 1
            partner = g['N'] * point['inverse'] % g['K']
            other = label(g,partner//2,audit)
            assert point['partner'] == partner and point['partner_cell'] == other
            expected_mask |= (1 << (cell * g['E'] + other)) | (1 << (other * g['E'] + cell))
        assert point_data['removed_graph_mask'] == expected_mask
    assert work['raw_candidates'] == check_catalogue(g, cert, audit,oracle)
    assert work['catalogue_events'] == len(cert['catalogue']) and work['scales'] == len(cert['scales'])
    graphs = check_graphs(g, cert, oracle, audit)
    assert work['completed_scales'] == len(graphs)
    assert work['sparse_calls'] == sum('child_caps' in graph for graph in cert['graphs'])
    assert work['sparse_returned_calls'] == work['sparse_adopted_calls'] == sum(graph['child'] is not None for graph in cert['graphs'])
    assert work['sparse_complete_calls'] == sum(graph['child'] is not None and graph['child']['status'] == 'complete' for graph in cert['graphs'])
    assert work.get('sparse_operational_bit_work', 0) == sum(graph['child']['work']['charged_bit_work'] for graph in cert['graphs'] if graph['child'] is not None)
    projected_rows = []
    for index, row in enumerate(cert['rows']):
        assert row['id'] == index
        vector, value = expected_source_row(row, g, oracle, graphs, audit)
        assert (row['full_coeff'], row['rhs']) == (vector, value)
        reduced, correction = projected(g, vector, truth, audit)
        projected_rows.append((reduced, value ^ correction))
        if row['projection'] is not None:
            assert row['projection'] == dict(coeff=reduced, correction=correction, rhs=value ^ correction)
    assert work['rows'] == len(cert['rows'])
    assert work['completed_rows'] == sum(row['projected_reduction'] is not None for row in cert['rows'])
    audit.reserve((len(cert['proof_nodes']) + 1) * (4 * g['width'] + 2048))
    proofs = []
    def proof_value(pointer, is_projected):
        if pointer is None:
            return 0, 0
        assert type(pointer) is int and 0 <= pointer < len(proofs)
        row = proofs[pointer]
        return (row[2], row[3]) if is_projected else (row[0], row[1])
    for index, node in enumerate(cert['proof_nodes']):
        audit.charge('proof_node_reference', unit=32 * (g['width'] + 128))
        if node['kind'] == 'source':
            row = cert['rows'][node['row']]
            reduced, value = projected_rows[node['row']]
            proofs.append((row['full_coeff'], row['rhs'], reduced, value))
        else:
            assert node['kind'] == 'xor' and 0 <= node['left'] < index and 0 <= node['right'] < index
            a, b = proofs[node['left']], proofs[node['right']]
            proofs.append(tuple(x ^ y for x, y in zip(a, b)))
    assert work['proof_nodes'] == len(proofs)
    for row in cert['rows']:
        if row['source_proof'] is not None:
            assert cert['proof_nodes'][row['source_proof']] == dict(kind='source', row=row['id'])
        for field, proj in (('full_reduction', False), ('projected_reduction', True)):
            if row[field] is not None:
                entry = row[field]
                assert proof_value(entry['proof'], proj) == (entry['coeff'], entry['rhs'])
                assert entry['pivot'] == (entry['coeff'].bit_length() - 1 if entry['coeff'] else None)
    for i, obligation in enumerate(cert['obligations']):
        assert obligation['index'] == i and obligation['full_coeff'] == oracle['obligations'][i]
        assert obligation['source_cells'] == cell_union(g, g['source'][i], audit)
        assert obligation['target_cells'] == cell_union(g, g['windows'][i], audit)
    expected_maps = []
    zero_ids = {row['full_coeff']: row['id'] for row in cert['rows'] if row['kind'] == 'full_cell_range_zero'}
    for i, A in enumerate(g['source']):
        for j, B in enumerate(g['target']):
            if no_product_lift(g, A, B, audit):
                expected_maps.append((i, j))
    for entry, (i, j) in zip(cert['original_zero_maps'], expected_maps):
        assert entry['source'] == i and entry['target'] == j
        expected_refs = [zero_ids[1 << (x * g['E'] + y)]
                        for x in cell_union(g, g['source'][i], audit)
                        for y in cell_union(g, g['target'][j], audit)]
        assert entry['rows'] == expected_refs
    assert len(cert['original_zero_maps']) <= len(expected_maps)
    if cert['baseline_row_end'] is not None:
        assert len(cert['original_zero_maps']) == len(expected_maps)
    if cert['upper'] is not None:
        upper = cert['upper']
        assert upper['kind'] == 'weighted_safe_obligations'
        assert upper['obligation_coefficients'] == oracle['upper_coefficients']
        assert 0 <= upper['cursor'] <= len(oracle['obligations'])
        partial = oracle['upper_coefficients'] & ((1 << upper['cursor']) - 1)
        assert upper['full_coeff'] == xor_selected(oracle['obligations'], partial, audit, g['width'])
        assert upper['difference'] == 0 and upper['zero_rows'] == []
        if cert['rows']:
            assert upper['cursor'] == len(oracle['obligations']) and upper['full_coeff'] == oracle['upper']
    for name, menu in cert['menu_progress'].items():
        is_projected = name != 'A'
        for i, reduction in enumerate(menu['obligation_reductions']):
            original = oracle['obligations'][i]
            vector, correction = projected(g, original, truth, audit) if is_projected else (original, 0)
            known, value = proof_value(reduction['proof'], is_projected)
            assert reduction['index'] == i and reduction['initial_correction'] == correction
            assert reduction['coeff'] == vector ^ known and reduction['constant'] == correction ^ value
        relation_rows = Rows(audit, len(oracle['obligations']))
        for relation in menu['relations']:
            original = xor_selected(oracle['obligations'], relation['coefficients'], audit, g['width'])
            vector, correction = projected(g, original, truth, audit) if is_projected else (original, 0)
            known, value = proof_value(relation['proof'], is_projected)
            assert vector == known and relation['value'] == correction ^ value
            assert relation_rows.add(relation['coefficients'], relation['value'])
        if menu['upper_reduction'] is not None:
            upper = menu['upper_reduction']
            vector, correction = projected(g, oracle['upper'], truth, audit) if is_projected else (oracle['upper'], 0)
            known, value = proof_value(upper['proof'], is_projected)
            assert upper['coeff'] == vector ^ known and upper['constant'] == correction ^ value
            assert upper['initial_correction'] == correction
            if upper['witness'] is not None:
                full_dual = lift_dual(g, upper['witness'], is_projected, audit)
                assert parity(full_dual & oracle['upper'], audit, g['width']) == 1
                for row in cert['rows'][:menu['source_row_end']]:
                    assert parity(full_dual & row['full_coeff'], audit, g['width']) == 0
        if menu['state'] == 'complete':
            expected = oracle['tables'][name]
            assert menu['relation_dimension'] == expected['relation_dimension'] and menu['defect'] == expected['defect']
            for mask, rhs in enumerate(expected['values']):
                residual, value = relation_rows.reduce(mask)
                assert (residual == 0) == (rhs is not None)
                if not residual:
                    assert value == rhs
            bank = Rows(audit, menu['variables'])
            for row in cert['rows'][:menu['source_row_end']]:
                vector, value = projected_rows[row['id']] if is_projected else (row['full_coeff'], row['rhs'])
                bank.add(vector, value)
            assert menu['known_rank'] == len(bank.pivots)
            bank.close()
            if menu.get('one_hot', {}).get('state') == 'complete':
                hot = menu['one_hot']; expected_hot = oracle['one_hot'][name]
                assert hot['candidate_indices'] == expected_hot['candidates']
                assert hot['target_determined'] == expected_hot['upper_determined']
                assert hot['target_value'] == expected_hot['upper_value']
                assert hot['readable_dimension'] == expected_hot['semantic_dimension']
        relation_rows.close()
    separators = replay_separators(g, cert, oracle, graphs, projected_rows, audit)
    assert work.get('bin_updates', 0) >= separators['completed_bin_updates']
    if status == 'complete':
        assert work.get('bin_updates', 0) == separators['completed_bin_updates']
    for name, menu in cert['menu_progress'].items():
        hot = menu.get('one_hot')
        if hot is None:
            continue
        examined = list(hot['candidate_indices']) + [x['index'] for x in hot['exclusions']]
        assert sorted(examined) == list(range(len(examined)))
        assert len(set(examined)) == len(examined)
        for i in hot['candidate_indices']:
            assert all((row['coefficients'] >> i & 1) == row['value'] for row in menu['relations'])
        for exclusion in hot['exclusions']:
            i, j = exclusion['index'], exclusion['relation']
            first = next(k for k, row in enumerate(menu['relations'])
                         if (row['coefficients'] >> i & 1) != row['value'])
            assert j == first
        if hot['state'] == 'complete':
            assert len(examined) == len(oracle['obligations'])
    if status == 'complete':
        assert set(result['menus']) == {'A', 'B', 'C'}
        for name, menu in result['menus'].items():
            record = cert['menu_progress'][name]
            assert menu['materialized_known_rank'] == record['known_rank']
            assert menu['variables'] == record['variables']
            assert menu['value_proof'] == record['upper_reduction']['proof']
            assert menu['homogeneous_witness'] == record['upper_reduction']['witness']
            expected, hot = oracle['tables'][name], oracle['one_hot'][name]
            assert menu['relation_dimension'] == expected['relation_dimension'] and menu['defect'] == expected['defect']
            assert menu['target_determined'] == oracle['upper_results'][name]['determined']
            assert menu['target_value'] == oracle['upper_results'][name]['value']
            assert menu['candidate_indices'] == hot['candidates']
            assert menu['semantic_target_determined'] == hot['upper_determined']
            assert menu['semantic_target_value'] == hot['upper_value']
            assert menu['semantic_readable_dimension'] == hot['semantic_dimension']
        assert result['point_relation_gain'] == oracle['tables']['B']['relation_dimension'] - oracle['tables']['A']['relation_dimension']
        assert result['alignment_relation_gain'] == oracle['tables']['C']['relation_dimension'] - oracle['tables']['B']['relation_dimension']
    if status=='inconsistent_selected_rows':
        assert not oracle['actual_promise'] and cert['inconsistency'] is not None
        bad=cert['inconsistency']
        assert bad['coordinate_space'] in ('full','projected')
        assert proof_value(bad['proof'],bad['coordinate_space']=='projected')==(0,1)
    retained = replay_retained_semantics(case, result, oracle, audit)
    return dict(status=status, bits=g['h'], cells=g['E'], source_labels=len(g['source']),
        complete_reference_scales=len(oracle['graphs']), complete_oracle=oracle['actual_promise'],
        literal_unit_domain=oracle['literal'], separators=separators,
        linear_tables=oracle['tables'] if status == 'complete' else None,
        one_hot=oracle['one_hot'] if status == 'complete' else None,
        retained_semantics=retained)


def request(name,N,cuts,target,aux=None,h=None,status='complete',changes=None,cap=None,kind='regular'):
    return dict(label=name,N=N,retained_cuts=list(cuts),target_cut=target,
        auxiliary_endpoints=[] if aux is None else aux,excluded_labels=0,class_h=h,
        status=status,allowed_statuses=[status],kind=kind,expected_cap=cap,
        caps=dict(subject.DEFAULT_CAPS,**dict(COMMON,**(changes or {}))),packets=[])


def recipe_packet(interval,n,audit):
    """Paid public endpoint construction only; reference equality is checked later."""
    audit.charge('recipe_packet',unit=4096*(n+1)**2)
    P=1<<(n-1);a,b=interval[0]//2,(interval[1]+1)//2;pieces=[];endpoints=[]
    for j in range(3):
        lo=max(0,-(-(a+j*P-1)//3));hi=min(P,-(-(b+j*P-1)//3))
        if lo<hi:pieces.append([lo,hi]);endpoints.extend((2*lo,2*hi))
    return dict(interval=list(interval),index_interval=[a,b],pieces=pieces,endpoints=endpoints,multiplier=3)


def recipes(models,audit):
    small=[]
    for name,aux in (('global-base',[]),('global-target-point',[14]),
        ('global-source-point',[10]),('global-duplicates',[0,256,14,14])):
        small.append(request(name,143,[9],9,aux))
    rec=recipe_packet([9,11],8,audit)
    c=request('global-packet',143,[9],9,rec['endpoints']);c['packets']=[rec];small.append(c)
    for name,intervals in (('class-base',[]),('class-source-packet',[[24,29]]),
                           ('class-both-packets',[[24,29],[31,37]])):
        parts=[recipe_packet(x,10,audit) for x in intervals]
        c=request(name,899,[],24,[e for part in parts for e in part['endpoints']],4)
        c['packets']=parts;small.append(c)
    small.extend((request('class-all',899,[2,8,16,30],2,h=4),
        request('class-empty-query',899,[2,8,16,30],30,h=4),
        request('class-auxiliary-source',899,[],24,[18],4),
        request('false-class',143,[],2,h=1,status='inconsistent_selected_rows',kind='negative_premise')))
    for name,aux in (('container',{}),('boolean',[True]),('negative',[-1]),('above',[257])):
        small.append(request('invalid-aux-'+name,143,[9],9,aux,status='invalid_input',kind='invalid'))
    for name,h in (('zero',0),('boolean',True),('above',5),('negative',-1)):
        small.append(request('invalid-class-'+name,899,[],24,h=h,status='invalid_input',kind='invalid'))
    for name,value in (('negative',-1),('wide',1<<65)):
        c=request('constructor-'+name,143,[9],9,status='raised',kind='api')
        c['caps']={'max_auxiliary_endpoints':value};small.append(c)
    for name,key,value,aux in (('aux-zero','max_auxiliary_endpoints',0,[14]),
        ('aux-raw','max_auxiliary_endpoints',1,[14,14]),('cells','max_cells',0,[]),
        ('variables','max_variables',0,[]),('rows','max_rows',1,[]),
        ('primitive','max_primitive_calls',0,[]),('sparse','max_sparse_calls',0,[]),
        ('work','max_bit_work',0,[])):
        small.append(request('cap-'+name,143,[9],9,aux,status='resource_limit',
                             changes={key:value},cap=key,kind='cap'))
    large=[]
    for model in models:
        N,n=model['N'],model['bits'];h=n//2-1
        audit.charge('wide_recipe_geometry',unit=8192*(n+1)**2)
        S=math.isqrt(N);lo=1<<h;hi=min(2*lo-1,S)
        M=(hi+1)//2-lo//2;j=(M+1)//2;cut=2*(lo//2+j)
        assert M>=7 and lo<cut<=hi
        upper=[cut,hi];window=[(N-1)//hi+1,N//cut]
        for tier,intervals in (('base',[]),('source',[upper]),('both',[upper,window])):
            parts=[recipe_packet(x,n,audit) for x in intervals]
            c=request('wide-%d-%s'%(n,tier),N,[],cut,[e for part in parts for e in part['endpoints']],h,kind='wide')
            c['packets']=parts;c['allowed_statuses']=['complete','resource_limit']
            c['public_class_geometry']=dict(bits=n,h=h,interval=[lo,hi],mass=M,rank=j,upper=upper,window=window)
            large.append(c)
    assert len(small)==30 and len(large)==6
    return dict(small=small,large=large)


def check_recipe(case,g,audit):
    for recorded in case['packets']:
        assert recorded==packet(recorded['interval'],g['h'],audit)
    if case['packets']:
        assert case['auxiliary_endpoints']==[e for part in case['packets'] for e in part['endpoints']]
        upper_indices=[i for i,(lo,_) in enumerate(g['source']) if lo>=g['cut']]
        assert len(upper_indices)==1
        i=upper_indices[0];assert case['packets'][0]['interval']==g['source'][i]
        if len(case['packets'])==2:assert case['packets'][1]['interval']==g['windows'][i]
    if case['kind']=='wide':
        rec=case['public_class_geometry'];lo,hi=g['source_domain']
        M=(hi+1)//2-lo//2;j=(M+1)//2
        assert rec==dict(bits=g['h'],h=g['h']//2-1,interval=[lo,hi],mass=M,rank=j,
            upper=[g['cut'],hi],window=[(g['N']-1)//hi+1,g['N']//g['cut']])
        assert g['cut']==2*(lo//2+j) and len(g['source'])==2 and g['E']<=24


def check_claims(case,checked,oracle,audit):
    if checked['status']!='complete':return
    name=case['label'];g=oracle['geometry'];tables=oracle['tables'];hot=oracle['one_hot']
    if name=='global-base':assert tables['B']['values'][oracle['upper_coefficients']] is None
    if name in ('global-target-point','global-source-point','global-duplicates'):
        assert tables['B']['values'][oracle['upper_coefficients']]==1
    if name=='class-all':assert all(x['value']==1 for x in oracle['upper_results'].values())
    if name=='class-empty-query':assert all(x['value']==0 for x in oracle['upper_results'].values())
    if name=='class-base' or name.startswith('wide-') and name.endswith('-base'):
        M=sum((hi+1)//2-lo//2 for lo,hi in g['source'])
        assert all((hi+1)//2-lo//2>=3 for lo,hi in g['source'])
        for menu in ('A','B'):
            assert not hot[menu]['upper_determined'] and hot[menu]['candidate_odd_point_mass']==M
    checked['geometry_signature']=dict(source=g['source'],windows=g['windows'],cuts=g['cuts'],upper_coefficients=oracle['upper_coefficients'])
    checked['point_relation_gain']=tables['B']['relation_dimension']-tables['A']['relation_dimension']
    checked['alignment_relation_gain']=tables['C']['relation_dimension']-tables['B']['relation_dimension']


def check_cross_cases(outcomes,audit):
    byname={x['label']:x['checked'] for x in outcomes}
    if 'global-base' in byname:
        base=byname['global-base'];ref=byname['global-target-point']
        assert ref['linear_tables']['B']['relation_dimension']>base['linear_tables']['B']['relation_dimension']
        duplicate=byname['global-duplicates']
        assert duplicate['geometry_signature']==ref['geometry_signature'] and duplicate['linear_tables']==ref['linear_tables']
        groups=[['global-base','global-target-point','global-source-point','global-duplicates','global-packet'],
                ['class-base','class-source-packet','class-both-packets','class-auxiliary-source']]
    else:groups=[['wide-%d-%s'%(n,tier) for tier in ('base','source','both')] for n in (2048,4096)]
    for group in groups:
        completed=[byname[k] for k in group if byname[k]['status']=='complete']
        for old,new in zip(completed,completed[1:]):
            audit.charge('cross_case_geometry',unit=100000)
            for key in ('source','windows','upper_coefficients'):assert old['geometry_signature'][key]==new['geometry_signature'][key]
        # Only declared nested packet tiers have coordinate inclusions. A
        # capped tier supplies no relation table or monotonicity assertion.
        packet_group=[byname[k] for k in group if ('packet' in k or k.startswith('wide-') or k=='class-base') and byname[k]['status']=='complete']
        for old,new in zip(packet_group,packet_group[1:]):
            assert set(old['geometry_signature']['cuts'])<=set(new['geometry_signature']['cuts'])
            for menu in ('A','B','C'):
                for a,b in zip(old['linear_tables'][menu]['values'],new['linear_tables'][menu]['values']):
                    assert a is None or a==b


def source_bindings(io):
    found={name:packaging.binding(ROOT/'code'/name,io) for name in SOURCES}
    for name,digest in FROZEN.items():assert found[name]['sha256']==digest
    return found


def require_ready():
    if not READY:raise RuntimeError('source-only draft: protocol not yet enabled')


def prepare():
    require_ready()
    directory=RESULTS/(PREFIX+'preparation-artifacts')
    failure=RESULTS/(PREFIX+'preparation-failure.json')
    if any(p.exists() for p in (PREP,directory,failure)):
        raise FileExistsError('fresh preparation destinations required')
    io,audit,archive,checks=Counter(),Audit(),None,[]
    try:
        audit.reserve(PROTOCOL['policy_arena_bits'])
        sample=dict(finite_seconds=0.125,integer=1<<8191,
            records=[dict(index=i,payload='q'*100) for i in range(1024)],
            proofs=[dict(left=i,right=i+1) for i in range(2000)],
            factors=[[11,13],[29,31]])
        archive=packaging.Archive(directory,io);progress={}
        framing.archive_result(archive,0,sample,audit,progress)
        manifest=archive.finish();records=[]
        assert len(manifest['chunks'])==1
        for chunk in manifest['chunks']:
            path=ROOT/chunk['path']
            assert packaging.binding(path,io)['sha256']==chunk['sha256']
            audit.reserve(64*chunk['raw_bytes']+1048576)
            with gzip.open(path,'rb') as stream:raw=stream.read(chunk['raw_bytes']+1)
            assert len(raw)==chunk['raw_bytes']
            for line in raw.splitlines():
                row=framing.decode_record(line,audit)
                if row['schema']=='prefix-alignment-shard-v2':records.append(row)
        assert any(r['kind']=='slice' for r in records)
        assert framing.restore_shards(records,audit)==sample
        checks.append('structural-shards-roundtrip')
        for value in (float('nan'),float('inf'),-float('inf')):
            try:packaging.encode(dict(value=value),io,1024)
            except ValueError:checks.append('nonfinite-rejected')
            else:raise AssertionError('nonfinite accepted')
        for value,limit,label in ((1<<16384,1024,'integer-cap-rejected'),('x'*128,16,'byte-cap-rejected')):
            try:packaging.encode(dict(value=value),io,limit)
            except packaging.Limit:checks.append(label)
            else:raise AssertionError('metadata cap missed')
        output=dict(schema='auxiliary-prefix-preparation-v1',checks=checks,
            producer_calls=0,arithmetic_reference_calls=0,sources=source_bindings(io),
            archive=manifest,metadata_audit=dict(audit),packaging_work=dict(io))
        bound=packaging.write_json(PREP,output,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),metadata_audit=dict(audit))))
    except Exception as error:
        retained=framing.archive_prefix(archive);close_error=None
        if archive is not None:
            try:retained=archive.finish()
            except Exception as extra:close_error=repr(extra)[:2048]
        fio=Counter()
        try:
            packaging.write_json(failure,dict(error=repr(error)[:4096],checks=checks,
                producer_calls=0,arithmetic_reference_calls=0,archive=retained,
                close_error=close_error,audit=dict(audit),packaging_work=dict(io),no_retry=True),fio,failure=True)
        finally:print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


def declare():
    require_ready()
    failure=RESULTS/(PREFIX+'declaration-failure.json')
    if DECL.exists() or failure.exists():raise FileExistsError('fresh declaration required')
    io,loading=Counter(),Audit()
    try:
        if (RESULTS/(PREFIX+'preparation-failure.json')).exists():raise ValueError('preparation failure exists')
        spec=design(io,loading)
        prep=packaging.load(PREP,loading,PROTOCOL['max_decode_bytes'])
        assert prep['sources']==spec['sources'] and len(prep['checks'])==6
        assert prep['producer_calls']==prep['arithmetic_reference_calls']==0
        for chunk in prep['archive']['chunks']:
            found=packaging.binding(ROOT/chunk['path'],io)
            assert all(found[k]==chunk[k] for k in ('path','bytes','sha256'))
        encoded=packaging.encode(spec,io,packaging.CAPS['max_metadata_bytes'])
        assert framing.decode_record(encoded,loading)==spec
        bound=packaging.write_json(DECL,spec,io)
        print(json.dumps(dict(binding=bound,closing_packaging=dict(io),loading_work=dict(loading))))
    except Exception as error:
        fio=Counter()
        try:
            packaging.write_json(failure,dict(error=repr(error)[:4096],packaging_work=dict(io),
                loading_work=dict(loading),producer_calls=0,arithmetic_reference_calls=0,
                partial_declaration=DECL.exists(),no_retry=True),fio,failure=True)
        finally:print(json.dumps(dict(failure_packaging=dict(fio),attempt_packaging=dict(io))))
        raise


class PhaseArchive(packaging.Archive):
    """Per-case frozen writer, with a prepaid whole-phase byte guard."""
    def __init__(self, directory, ledger, driver):
        self.driver=driver
        super().__init__(directory,ledger)

    def emit(self,value):
        # The additional complete preflight is charged. It checks the global
        # byte ceiling BEFORE the frozen writer emits this record.
        raw=packaging.encode(value,self.ledger,packaging.CAPS['max_record_bytes'])
        if self.driver.closed_archive_bytes+self.total+len(raw)>PROTOCOL['max_total_archive_bytes']:
            raise packaging.Limit('whole_phase_archive_bytes')
        self.driver.check_packaging()
        super().emit(value)
        self.driver.check_packaging()


class Driver:
    def __init__(self,phase):
        self.phase=phase;self.stem=RESULTS/(PREFIX+phase)
        suffixes=('.json','-progress.json','-progress.json.pending','-failure.json',
                  '-failed-summary.json','-artifacts','-failure-artifacts')
        if any(Path(str(self.stem)+s).exists() for s in suffixes):
            raise FileExistsError('all phase destinations must be fresh')
        self.io,self.loading=Counter(),Audit()
        self.audit,self.policy,self.shards=Audit(),Audit(),Audit()
        self.case_io=Counter();self.closed_case_io=Counter();self.closed_archive_bytes=0
        self.archive=None;self.current_result=None;self.current_case=None
        self.current_index=-1;self.entered=False;self.acquired=False;self.shard_progress={}
        self.stage='declaration';self.pending=None;self.started=time.perf_counter()
        self.summary=dict(schema='auxiliary-prefix-controls-v1',phase=phase,calls=0,
            completed_checks=0,statuses=Counter(),producer_work=Counter(),primitive_work=Counter(),
            parent_entry_work=Counter(),outcomes=[],all_passed=False)

    def clock(self):
        if time.perf_counter()-self.started>PROTOCOL['phase_seconds']:
            raise packaging.Limit('phase_seconds')

    def check_packaging(self):
        if sum(c['bit_work'] for c in (self.io,self.closed_case_io,self.case_io))>PROTOCOL['max_total_packaging_bit_work']:
            raise packaging.Limit('whole_phase_packaging_bit_work')
        if sum(c['json_objects'] for c in (self.io,self.closed_case_io,self.case_io))>PROTOCOL['max_total_json_objects']:
            raise packaging.Limit('whole_phase_json_objects')

    def start(self):
        if (RESULTS/(PREFIX+'declaration-failure.json')).exists():raise ValueError('declaration failure exists')
        spec=packaging.load(DECL,self.loading,PROTOCOL['max_decode_bytes'])
        assert spec==design(self.io,self.loading)
        self.spec=spec
        self.summary['declaration']=packaging.binding(DECL,self.io)
        if self.phase=='large':
            if (RESULTS/(PREFIX+'small-failure.json')).exists():raise ValueError('controls failure exists')
            path=RESULTS/(PREFIX+'small.json')
            prior=packaging.load(path,self.loading,PROTOCOL['max_decode_bytes'])
            assert prior['all_passed'] and prior['calls']==PROTOCOL['small_calls']
            assert prior['declaration']==self.summary['declaration']
            for outcome in prior['outcomes']:
                for chunk in outcome['archive']['chunks']:
                    found=packaging.binding(ROOT/chunk['path'],self.io)
                    assert all(found[k]==chunk[k] for k in ('path','bytes','sha256'))
            self.summary['accepted_small']=packaging.binding(path,self.io)
        self.policy.reserve(PROTOCOL['policy_arena_bits'])
        self.audit.reserve(PROTOCOL['summary_arena_bits'])
        self.audit_floor=self.audit['live_bits']
        self.directory=Path(str(self.stem)+'-artifacts');self.directory.mkdir()
        return spec

    def call(self,case):
        maximum=PROTOCOL['small_calls'] if self.phase=='small' else PROTOCOL['large_calls']
        assert self.summary['calls']<maximum
        self.current_case=case;self.current_result=None;self.entered=False;self.acquired=False
        self.current_index=self.summary['calls'];self.shard_progress={};self.case_io=Counter()
        self.stage='case_header';self.clock()
        self.archive=PhaseArchive(self.directory/('case-%04d'%self.current_index),self.case_io,self)
        self.archive.emit(dict(schema='auxiliary-prefix-case-v1',index=self.current_index,
            case=case))
        self.policy.charge('invocation_entry_prepaid',unit=PROTOCOL['per_entry_allowance'])
        self.summary['parent_entry_work']['entered_allowances']+=1
        self.summary['parent_entry_work']['selected_bit_work']+=PROTOCOL['per_entry_allowance']
        self.stage='producer';self.entered=True;self.summary['calls']+=1
        tick=time.perf_counter()
        try:
            result=subject.readout_auxiliary_prefix(case['N'],case['retained_cuts'],case['target_cut'],
                auxiliary_endpoints=case['auxiliary_endpoints'],class_h=case['class_h'],
                excluded_labels=case['excluded_labels'],caps=case['caps'])
        except ValueError as error:
            if case['status']!='raised':raise
            result=dict(status='raised',exception='ValueError',reason=str(error),work={})
        seconds=time.perf_counter()-tick;self.current_result=result
        for key,value in result['work'].items():
            if key in ('live_payload_bits','peak_payload_bits','certificate_bits'):
                self.summary['producer_work'][key]=max(self.summary['producer_work'][key],value)
            else:self.summary['producer_work'][key]+=value
        for key,value in result.get('primitive_work',{}).items():
            if key=='max_integer_bits':self.summary['primitive_work'][key]=max(self.summary['primitive_work'][key],value)
            else:self.summary['primitive_work'][key]+=value
        self.stage='archive_acquired';before_shards=self.shards['bit_work']
        locator=framing.archive_result(self.archive,self.current_index,result,self.shards,self.shard_progress)
        self.acquired=True;self.clock()
        if (self.summary['producer_work']['charged_bit_work']+
                self.summary['producer_work']['diagnostic_prepaid_bit_work']>PROTOCOL['max_total_producer_bit_work']):
            raise packaging.Limit('whole_phase_producer_bit_work')
        assert result['status'] in case['allowed_statuses'],'unexpected producer outcome'
        self.stage='independent_reference';self.audit.active=dict(case=case['label'],stage=self.stage)
        before_audit=self.audit['bit_work']
        cert=result.get('certificate',{});g=cert.get('geometry');reference=None
        self.audit.reserve(PROTOCOL['case_arena_bits'])
        if g is not None and g['state']=='complete':
            self.audit.charge('factor_record_lookup',len(self.spec['factor_records']),128*(case['N'].bit_length()+1))
            factors=next(x['factors'] for x in self.spec['factor_records'] if x['N']==case['N'])
            reference=oracle(case,factors,self.audit)
            check_recipe(case,reference['geometry'],self.audit)
        checked=replay_producer(case,result,reference,self.audit)
        check_claims(case,checked,reference,self.audit)
        self.clock()
        outcome=dict(label=case['label'],status=result['status'],reason=result.get('reason'),
            producer_seconds=seconds,checked=checked,acquired=locator,
            reference_bit_work=self.audit['bit_work']-before_audit,
            shard_bit_work=self.shards['bit_work']-before_shards,
            producer_selected_bit_work=result['work'].get('charged_bit_work',0)+result['work'].get('diagnostic_prepaid_bit_work',0),
            request_mode='global' if case['class_h'] is None else 'conditional_class')
        self.stage='archive_checked'
        self.archive.emit(dict(schema='auxiliary-prefix-checked-v1',index=self.current_index,
            outcome=outcome,audit_work=dict(self.audit),policy_work=dict(self.policy),shard_work=dict(self.shards)))
        manifest=self.archive.finish();self.check_packaging()
        self.closed_archive_bytes+=manifest['raw_bytes'];outcome['archive']=manifest
        outcome['case_packaging']=dict(self.case_io)
        self.closed_case_io.update(self.case_io);self.case_io=Counter()
        self.summary['statuses'][result['status']]+=1;self.summary['completed_checks']+=1
        self.summary['outcomes'].append(outcome)
        reference=None
        self.audit['live_bits']=self.audit_floor
        self.archive=None;self.current_result=None;self.acquired=False
        self.stage='case_complete';self.clock()
        if self.summary['completed_checks']%4==0:
            self.progress()
        return outcome

    def progress(self):
        self.snapshot()
        packaging.write_json(Path(str(self.stem)+'-progress.json'),self.summary,self.io,replace=True)
        self.check_packaging()
        print(json.dumps(dict(calls=self.summary['calls'],completed=self.summary['completed_checks'],stage=self.stage)),flush=True)

    def snapshot(self):
        self.summary.update(audit_work=dict(self.audit),policy_work=dict(self.policy),
            shard_work=dict(self.shards),loading_work=dict(self.loading),
            metadata_packaging=dict(self.io),case_packaging=dict(self.closed_case_io),
            raw_archive_bytes=self.closed_archive_bytes,pending=self.pending)
        self.summary['policy_active']=self.policy.active

    def finish(self):
        assert self.summary['calls']==self.summary['completed_checks']
        self.stage='finalization';self.pending=None;self.policy.active=None;self.clock();self.snapshot()
        self.summary.update(all_passed=True,seconds=time.perf_counter()-self.started)
        bound=packaging.write_json(Path(str(self.stem)+'.json'),self.summary,self.io)
        self.check_packaging()
        print(json.dumps(dict(binding=bound,closing_metadata_packaging=dict(self.io),
            closing_case_packaging=dict(self.closed_case_io),closing_loading=dict(self.loading),
            closing_policy=dict(self.policy),closing_shards=dict(self.shards))))

    def fail(self,error):
        self.summary['all_passed']=False
        retained=framing.archive_prefix(self.archive);close_error=None
        if self.archive is not None:
            try:retained=self.archive.finish()
            except Exception as extra:close_error=repr(extra)[:2048];retained=framing.archive_prefix(self.archive)
        emergency=None;emergency_manifest=None;emergency_error=None;emergency_io=Counter();emergency_audit=Audit()
        if self.current_result is not None and (not self.acquired or close_error is not None):
            try:
                emergency=packaging.Archive(Path(str(self.stem)+'-failure-artifacts'),emergency_io)
                prefix={}
                for row in framing.shard_records(self.current_result,self.current_index,emergency_audit,prefix):
                    emergency.emit(row)
                    if emergency_io['bit_work']>packaging.CAPS['max_failure_packaging_bit_work']:
                        raise packaging.Limit('emergency_archive_work')
                emergency.emit(dict(schema='prefix-alignment-acquired-footer-v2',case_index=self.current_index,
                    node_records=prefix['nodes'],acquired_complete=True))
                emergency_manifest=emergency.finish()
                if emergency_io['bit_work']>packaging.CAPS['max_failure_packaging_bit_work']:
                    raise packaging.Limit('emergency_archive_work')
            except Exception as extra:
                emergency_error=repr(extra)[:2048]
                if emergency is not None:
                    try:emergency_manifest=emergency.finish()
                    except Exception as extra:emergency_error+='; close: '+repr(extra)[:1024];emergency_manifest=framing.archive_prefix(emergency)
        self.snapshot()
        capsule=dict(stage=self.stage,error=repr(error)[:4096],case=self.current_case,
            case_index=self.current_index,call_entered=self.entered,acquired_footer_emitted=self.acquired,
            retained_archive=retained,archive_close_error=close_error,
            emergency_archive=emergency_manifest,emergency_error=emergency_error,
            emergency_packaging=dict(emergency_io),emergency_shards=dict(emergency_audit),
            active_case_packaging=dict(self.case_io),shard_prefix=self.shard_progress,
            audit_active=self.audit.active,summary=self.summary,no_retry=True)
        final=Path(str(self.stem)+'.json')
        if final.exists():
            failed=Path(str(self.stem)+'-failed-summary.json')
            try:final.rename(failed);capsule['failed_summary_path']=str(failed.relative_to(ROOT))
            except OSError as extra:capsule['invalid_summary_path']=str(final.relative_to(ROOT));capsule['rename_error']=repr(extra)[:1024]
        fio=Counter()
        try:packaging.write_json(Path(str(self.stem)+'-failure.json'),capsule,fio,failure=True)
        except Exception as extra:print(json.dumps(dict(failure_capsule_error=repr(extra)[:2048],retained_archive=retained,emergency_archive=emergency_manifest)))
        finally:print(json.dumps(dict(failure_capsule_packaging=dict(fio),emergency_packaging=dict(emergency_io),
            active_case_packaging=dict(self.case_io),closed_case_packaging=dict(self.closed_case_io),metadata_packaging=dict(self.io))))


def design(io,loading):
    """Bound public recipe construction; no producer/primitive/reference calls."""
    io['recipe_reserved_bits']=PROTOCOL['policy_arena_bits']
    io['recipe_acquisition_bit_work']+=10**12;io['bit_work']+=10**12
    if io['bit_work']>packaging.CAPS['max_packaging_bit_work']:raise packaging.Limit('recipe_acquisition')
    fixtures={name:packaging.binding(ROOT/name,io) for name in FIXTURES}
    for name,digest in FIXTURES.items():assert fixtures[name]['sha256']==digest
    inputs=packaging.load(ROOT/'code/fixtures/orders-inputs.json',loading,PROTOCOL['max_decode_bytes'])
    saved=packaging.load(ROOT/'code/results/prefix-parity-reduction-checks.json',loading,PROTOCOL['max_decode_bytes'])
    assert inputs['schema']=='orders-inputs-v1' and saved['all_passed']
    assert saved['fixture']['sha256']==FIXTURES['code/fixtures/orders-inputs.json']
    cert=saved['fixture']['supplied_prime_certificates']
    assert cert['certificates']==8 and cert['modular_power_checks']==12 and all(x['certificate_checked'] for x in cert['records'])
    assert [m['bits'] for m in inputs['models']]==[2048,4096]
    old={m['bits']:m['N'] for m in saved['large_oracle_simulations']}
    factors=[dict(N=143,factors=[11,13]),dict(N=899,factors=[29,31])]
    for model in inputs['models']:
        assert model['N'].bit_length()==model['bits'] and old[model['bits']]==model['N']
        pair=model['diagnostic_factors'];assert len(pair)==2
        assert [p.bit_length() for p in pair]==[model['bits']//2]*2
        factors.append(dict(N=model['N'],factors=pair))
    recipe_work=Audit();recipe_work.reserve(PROTOCOL['policy_arena_bits'])
    calls=recipes(inputs['models'],recipe_work)
    # The explicit construction ledger is inside the prepaid recipe allowance,
    # not added a second time to packaging bit work.
    assert recipe_work['bit_work']<=10**12
    return dict(schema='auxiliary-prefix-declaration-v1',sources=source_bindings(io),
        specifications={name:packaging.binding(ROOT/'notes'/name,io) for name in SPECS},
        preparation=packaging.binding(PREP,io),fixtures=fixtures,factor_records=factors,
        saved_certification=dict(certificates=8,modular_power_checks=12,replayed_now=False),
        calls=calls,recipe_work=dict(recipe_work),producer_defaults=subject.DEFAULT_CAPS,
        common_overrides=COMMON,audit_caps=CAPS,packaging_caps=packaging.CAPS,
        framing_caps=framing.CAPS,protocol=PROTOCOL)


def run(phase):
    require_ready();driver=Driver(phase)
    try:
        spec=driver.start();cases=spec['calls'][phase]
        for index,case in enumerate(cases):
            driver.pending=dict(pending_including_active=[x['label'] for x in cases[index:]],index=index)
            driver.call(case)
        check_cross_cases(driver.summary['outcomes'],driver.audit)
        driver.finish()
    except BaseException as error:
        driver.fail(error);raise


def main():
    parser=argparse.ArgumentParser();parser.add_argument('mode',choices=('prepare','declare','small','large'))
    mode=parser.parse_args().mode
    if mode=='prepare':prepare()
    elif mode=='declare':declare()
    else:run(mode)


if __name__=='__main__':main()
