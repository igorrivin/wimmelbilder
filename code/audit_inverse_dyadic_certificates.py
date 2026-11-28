#!/usr/bin/env python3
"""Read-only endpoint audit of saved large decomposition certificates.

No decomposition producer, root solver or residual counter is imported.
"""
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

HERE=Path(__file__).resolve().parent


def binding(path):
    data=path.read_bytes()
    return dict(path=str(path.relative_to(HERE.parent)),bytes=len(data),sha256=sha256(data).hexdigest())


def cells_xor(*families):
    intervals=[tuple(pair) for family in families for pair in family if pair[0]<pair[1]]
    endpoints=sorted({x for pair in intervals for x in pair})
    result=[]
    for l,u in zip(endpoints,endpoints[1:]):
        if sum(a<=l and u<=b for a,b in intervals)%2:
            if result and result[-1][1]==l:result[-1][1]=u
            else:result.append([l,u])
    return result


def intersection(interval,lo,hi):
    a,b=max(interval[0],lo),min(interval[1],hi)
    return [a-lo,b-lo] if a<b else [0,0]


def mapped(interval,size,kind):
    a,b=interval
    if 'negative' in kind:a,b=size-b,size-a
    if 'half_turn' not in kind:return [[a,b]]
    h=size//2
    pieces=[]
    if a<min(b,h):pieces.append([a+h,min(b,h)+h])
    if max(a,h)<b:pieces.append([max(a,h)-h,b-h])
    return sorted(pieces)


def audit(record):
    m=record['bits'];N=record['N'];plan=record['plan']
    incoming=[x//2 for x in record['incoming']];target=[x//2 for x in record['target']]
    pending=[(m,0)];roots=set();residuals=set();constant=0;stats=Counter()
    splitdepth=Counter()
    for event in plan['trace']:
        width,offset=pending.pop();size=1<<(width-1)
        assert event['id']==stats['nodes']
        assert event['bits']==width and event['depth']==m-width
        assert event['global_index_block']==[offset,offset+size]
        left=intersection(incoming,offset,offset+size)
        right=intersection(target,offset,offset+size)
        assert event['incoming_indices']==left and event['target_indices']==right
        decision=event['decision'];stats['nodes']+=1;stats[decision]+=1
        def root(index,scale,mask):
            assert index not in roots;roots.add(index)
            assert plan['root_terms'][index]==dict(bits=width,scale=scale,source_indices=mask,origin=event['id'])
        if decision=='empty':
            assert left[0]==left[1] or right[0]==right[1]
        elif decision=='full_image':
            assert left==[0,size] or right==[0,size]
            other=right if left==[0,size] else left
            value=(other[1]-other[0])%2
            assert event['contribution']==value;constant^=value
        elif decision=='matched':
            kind=event['kind'];assert mapped(left,size,kind)==[right]
            scale={'identity':1,'negative':2*size-1,'half_turn':1+size,'negative_half_turn':size-1}[kind]
            root(event['root_index'],scale,[left])
        else:
            assert decision=='split' and width>=2
            h=size//2
            a0,a1=intersection(left,0,h),intersection(left,h,size)
            b0,b1=intersection(right,0,h),intersection(right,h,size)
            A=cells_xor([a0],[a1]);B=cells_xor([b0],[b1]);D=cells_xor(A,B)
            assert event['A']==A and event['B']==B and event['difference']==D
            splitdepth[m-width]+=1
            if A:root(event['root_index'],1+size,A)
            else:assert event['root_index'] is None
            expected=[dict(bits=width,incoming=[2*a,2*b],target=[size+2*c,size+2*d],origin=event['id'])
                      for a,b in A for c,d in D]
            assert len(expected)==len(event['residual_indices'])
            for index,term in zip(event['residual_indices'],expected):
                assert index not in residuals;residuals.add(index)
                assert plan['residual_rectangles'][index]==term
            for a,b,off in ((a1,b1,offset+h),(a0,b0,offset)):
                if a[0]<a[1] and b[0]<b[1]:pending.append((width-1,off))
    assert not pending
    assert roots==set(range(len(plan['root_terms'])))
    assert residuals==set(range(len(plan['residual_rectangles'])))
    assert constant==plan['constant_parity']
    assert max(splitdepth.values(),default=0)<=2 and stats['nodes']<=4*m+1
    assert plan['work']['nodes']==stats['nodes'] and plan['work']['splits']==stats['split']
    assert plan['work']['root_terms']==len(roots) and plan['work']['residual_rectangles']==len(residuals)
    assert plan['work']['root_calls']==record['actual_root_calls']==record['actual_residual_calls']==0
    assert plan['work']['acquisition_bit_upper_model']==max(1,N.bit_length())+1024*(m+1)*(stats['nodes']+1)
    stats['root_obligations']=len(roots);stats['residual_rectangles']=len(residuals)
    return dict(stats)


def main():
    started=perf_counter();path=HERE/'results/inverse-dyadic-cancellation-checks.json.gz'
    summary=json.loads((HERE/'results/inverse-dyadic-cancellation-summary.json').read_text())
    packed=path.read_bytes();raw=gzip.decompress(packed)
    assert sha256(raw).hexdigest()==summary['full_record']['uncompressed_sha256']
    assert sha256(packed).hexdigest()==summary['full_record']['sha256']
    data=json.loads(raw);records=[];totals=Counter()
    for record in data['large']:
        stats=audit(record);totals.update(stats)
        records.append(dict(input_bits=record['input_bits'],shape=record['shape'],counts=stats))
    result=dict(schema='inverse-dyadic-certificate-audit-v1',all_passed=True,
                auditor=binding(Path(__file__)),record_binding=binding(path),counts=dict(totals),
                large=records,producer_calls=0,root_calls=0,residual_calls=0,
                seconds=perf_counter()-started,
                scope='Independent endpoint-cell reconstruction of all eight saved large decomposition certificates; no full parity or factor answer.')
    out=HERE/'results/inverse-dyadic-certificate-audit.json'
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(all_passed=True,counts=dict(totals),seconds=result['seconds'])))


if __name__=='__main__':main()
