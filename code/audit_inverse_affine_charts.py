#!/usr/bin/env python3
"""Independent chart partition, tightening, affine-leaf and cap audit."""
import argparse
from collections import Counter
import json
from pathlib import Path
import random
from time import perf_counter

import inverse_affine_charts as subject
from check_carry_interval_counts import reference_residue_count,binding

HERE=Path(__file__).resolve().parent
MAPS={}


def inverse_map(N,m):
    key=N%(1<<m),m
    if key not in MAPS:
        M=1<<m
        MAPS[key]={a:N*pow(a,-1,M)%M for a in range(1,M,2)}
    return MAPS[key]


def ap_range(interval,residue,step,size):
    lo=max(0,-((residue-interval[0])//step))
    hi=min(size,-((residue-interval[1])//step))
    return lo,max(lo,hi)


def lift_steps(s,m):
    steps=0
    while s<m:s=min(2*s,m);steps+=1
    return steps


def inspect(N,m,incoming,target,result):
    counts=Counter();M=1<<m; reduced=N%M
    small=m<=16
    images=inverse_map(N,m) if small else None
    pending=[(1,1,1,tuple(incoming),tuple(target))]
    completed_total=0;newton=0;incomplete_newton=0;max_pending=0
    splits=prunes=tightenings=affine=0
    if not result['trace'] and result.get('stage')=='preflight':
        assert result['status']=='resource_limit' and result['pending_nodes']==0
        assert result['active_node'] is None and 'count' not in result and 'parity' not in result
        return Counter(preflight_caps=1)
    for index,node in enumerate(result['trace']):
        max_pending=max(max_pending,len(pending))
        assert pending
        s,r,inv,left,right=pending.pop();q=1<<s;size=1<<(m-s)
        assert node['id']==index and (node['s'],node['residue'],node['inverse'])==(s,r,inv)
        assert node['incoming']==list(left) and node['target']==list(right)
        assert 0<r<q and r&1 and inv==pow(r,-1,q)
        br=(reduced*inv)%q
        if 'target_residue' in node:
            assert node['target_residue']==br and node['size']==size
        ar0,br0=ap_range(left,r,q,size),ap_range(right,br,q,size)
        ar,bi=ar0,br0
        original_pairs=[]
        if small:
            original_pairs=[(r+q*j,images[r+q*j]) for j in range(*ar0)
                            if right[0]<=images[r+q*j]<right[1]]
            counts['literal_chart_candidates']+=ar0[1]-ar0[0]
        na,nb=ar[1]-ar[0],bi[1]-bi[0]
        expected_count=None;helper_steps=0;newleft,newright=left,right
        geometry={}
        if not na or not nb:decision='empty';expected_count=0
        elif na==size or nb==size:
            decision='full_image';expected_count=nb if na==size else na
        else:
            amin,amax=r+q*ar[0],r+q*(ar[1]-1)
            bmin,bmax=br+q*bi[0],br+q*(bi[1]-1)
            minimum,maximum=amin*bmin,amax*bmax
            first=reduced+M*(-((reduced-minimum)//M))
            geometry=dict(product_range=[minimum,maximum],first_possible_product=first)
            if first>maximum:decision='product_empty';expected_count=0
            else:
                empty=False
                if first+M>maximum:
                    newleft=(max(left[0],-(-first//bmax)),min(left[1],first//bmin+1))
                    newright=(max(right[0],-(-first//amax)),min(right[1],first//amin+1))
                    geometry.update(unique_product=first,tightened_incoming=list(newleft),tightened_target=list(newright))
                    empty=newleft[0]>=newleft[1] or newright[0]>=newright[1]
                    if not empty:
                        ar,bi=ap_range(newleft,r,q,size),ap_range(newright,br,q,size)
                        na,nb=ar[1]-ar[0],bi[1]-bi[0]
                        empty=not na or not nb
                    if small:
                        assert all(newleft[0]<=a<newleft[1] and newright[0]<=b<newright[1] for a,b in original_pairs)
                if empty:decision='tightening_empty';expected_count=0
                elif na==1:
                    decision='a_singleton';a=r+q*ar[0];b=reduced*pow(a,-1,M)%M
                    expected_count=int(newright[0]<=b<newright[1]);helper_steps=lift_steps(s,m)
                    if node['decision']!='incomplete':assert (node['a'],node['b'])==(a,b)
                elif nb==1:
                    decision='b_singleton';b=br+q*bi[0];a=reduced*pow(b,-1,M)%M
                    expected_count=int(newleft[0]<=a<newleft[1]);helper_steps=lift_steps(1,m)
                    if node['decision']!='incomplete':assert (node['a'],node['b'])==(a,b)
                elif 2*s>=m:
                    decision='affine';full_inverse=pow(r,-1,M)
                    b0=reduced*full_inverse%M
                    slope=(-reduced*full_inverse*full_inverse)%size;offset=b0//q
                    geometry.update(affine_modulus=size,affine_slope=slope,affine_offset=offset)
                    expected_count=reference_residue_count(size,slope,offset,ar[0],1,na,bi)
                    helper_steps=lift_steps(s,m)
                    if small:
                        for j in range(size):
                            assert images[r+q*j]==br+q*((slope*j+offset)%size)
                            counts['literal_affine_chart_values']+=1
                else:decision='split'
        for key,value in geometry.items():
            if key in node:assert node[key]==value
        for key in ('product_range','first_possible_product','unique_product',
                    'tightened_incoming','tightened_target','affine_modulus','affine_slope','affine_offset'):
            assert key not in node or key in geometry
        if 'a_indices' in node:
            pair=(tuple(node['a_indices']),tuple(node['b_indices']))
            assert pair in ((ar0,br0),(ar,bi))
            if node['decision'] not in ('incomplete','tightening_empty'):
                assert pair==(ar,bi)
        if 'unique_product' in node:tightenings+=1
        if node['decision']=='incomplete':
            assert index==len(result['trace'])-1 and result['status']=='resource_limit'
            assert 'count' not in node
            incomplete_newton=helper_steps
            counts['incomplete_chart_records']+=1
            break
        assert node['decision']==decision
        if decision=='split':
            assert node['children_residues']==[r,r+q] and 'count' not in node
            pending.append((s+1,r+q,pow(r+q,-1,2*q),newleft,newright))
            pending.append((s+1,r,pow(r,-1,2*q),newleft,newright))
            splits+=1
        else:
            assert node['count']==expected_count
            if small:assert expected_count==len(original_pairs)
            completed_total+=expected_count
            prunes+=decision=='product_empty';affine+=decision=='affine';newton+=helper_steps
        counts['verified_'+decision]+=1
    work=result['work']
    assert work['nodes']==len(result['trace']) and work['splits']==splits
    assert work['product_prunes']==prunes and work['product_tightenings']==tightenings
    assert work['affine_leaves']==affine
    assert newton<=work['newton_steps']<=newton+incomplete_newton
    if result['status']=='complete':
        assert not pending and result['count']==completed_total and result['parity']==completed_total%2
        assert work['newton_steps']==newton and work['bit_work']<=result['caps']['max_bit_work']
        assert result['floor_work'].get('floor_sum_calls',0)==2*affine
        if small:
            truth=sum(target[0]<=images[a]<target[1] for a in range(incoming[0]|1,incoming[1],2))
            assert completed_total==truth
            counts['literal_complete_answers']+=1
    else:
        assert 'count' not in result and 'parity' not in result
        assert result['pending_nodes']==len(pending)
        assert result['active_node']==(result['trace'][-1] if result['trace'] else None)
        if result['reason']=='max_bit_work':assert work['bit_work']>result['caps']['max_bit_work']
        if result['reason'] in ('max_nodes','max_trace_records'):
            max_pending=max(max_pending,len(pending))
            assert work['nodes']==result['caps'][result['reason']]
        assert 2*affine<=result['floor_work'].get('floor_sum_calls',0)<=2*affine+2
        counts['resource_exits']+=1
    assert work['max_pending_nodes']==max_pending
    counts['trace_records']+=len(result['trace'])
    return counts


def run():
    before={name:binding(HERE/name) for name in ('inverse_affine_charts.py','carry_interval_counts.py','check_carry_interval_counts.py')}
    assert before['inverse_affine_charts.py']['sha256']=='7a494bead4aaf2ad0fc2ac701214563343eb1c565d096feccdfa8ff3e6e8b7be'
    counts=Counter();decisions=Counter();caps=[]
    def check(N,m,left,right,cap=None):
        out=subject.count_inverse_intervals(N,m,left,right,caps=cap)
        counts.update(inspect(N,m,left,right,out));counts['producer_calls']+=1
        decisions.update(node['decision'] for node in out['trace'])
        return out
    for m in range(1,4):
        M=1<<m;intervals=[(lo,hi) for lo in range(M+1) for hi in range(lo,M+1)]
        for N in range(1,M,2):
            for left in intervals:
                for right in intervals:check(N,m,left,right)
    endpoints=(0,1,4,8,15,16)
    intervals=[(lo,hi) for lo in endpoints for hi in endpoints if lo<=hi]
    for N in range(1,16,2):
        for left in intervals:
            for right in intervals:check(N,4,left,right)
    rng=random.Random(577215664)
    for m in range(5,11):
        M=1<<m
        for _ in range(96):
            N=2*rng.randrange(-M,M)+1
            left=tuple(sorted([rng.randrange(M+1),rng.randrange(M+1)]))
            right=tuple(sorted([rng.randrange(M+1),rng.randrange(M+1)]))
            check(N,m,left,right)
    worst=[]
    for m in range(4,17):
        out=check(1,m,(0,1<<(m-1)),(0,1<<(m-1)))
        leaves=1<<((m+1)//2-1)
        assert out['work']['affine_leaves']==leaves and out['work']['nodes']==2*leaves-1
        worst.append(dict(m=m,count=out['count'],nodes=out['work']['nodes'],affine_leaves=leaves))
    base=check(3,8,(0,128),(0,128))
    budgets=sorted(set(range(65))|set(range(0,base['work']['bit_work']+101,101)))
    for budget in budgets:
        out=check(3,8,(0,128),(0,128),dict(max_bit_work=budget))
        caps.append(dict(cap='max_bit_work',budget=budget,status=out['status'],reason=out.get('reason')))
    for name in ('max_nodes','max_trace_records'):
        for budget in range(21):
            out=check(3,8,(0,128),(0,128),{name:budget})
            caps.append(dict(cap=name,budget=budget,status=out['status'],reason=out.get('reason')))
    large=[]
    for m in (2048,4096):
        M=1<<m;half=(M//4,3*M//4)
        for left,right in (((0,M),half),(half,(0,M))):
            out=check(M-159,m,left,right)
            assert out['status']=='complete' and out['count']==M//4 and out['work']['nodes']==1
            large.append(dict(m=m,incoming=left,target=right,result=out))
    out=check(1,2048,(0,1<<2047),(0,1<<2047),dict(max_nodes=31))
    assert out['status']=='resource_limit' and out['work']['nodes']==31
    large.append(dict(m=2048,scope='31-node bounded hard control',result=out))
    for cap in ({'max_word_bits':3},{'max_input_bits':3}):
        out=check(17,4,(0,16),(0,16),cap)
        assert out['status']=='resource_limit'
    assert before=={name:binding(HERE/name) for name in before}
    old=json.loads((HERE/'results/inverse-affine-chart-checks.json').read_text())
    assert old['all_passed'] and old['source_sha256']['inverse_affine_charts.py']==before['inverse_affine_charts.py']['sha256']
    return dict(schema='inverse-affine-chart-audit-v1',all_passed=True,auditor_binding=binding(Path(__file__)),
        source_bindings=before,producer_record_binding=binding(HERE/'results/inverse-affine-chart-checks.json'),
        counts=dict(counts),decision_histogram=dict(decisions),worst_case=worst,cap_controls=caps,large_controls=large,
        scope='Additional independent chart/answer controls; no public factor call or old random-tree replay.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'results/inverse-affine-chart-audit.json')
    args=parser.parse_args();started=perf_counter();result=run();result['seconds']=perf_counter()-started
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,counts=result['counts'],seconds=result['seconds'])))


if __name__=='__main__':main()
