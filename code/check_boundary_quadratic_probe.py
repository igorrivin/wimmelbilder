#!/usr/bin/env python3
"""Replay saved boundary kernels/closures and test the flat point readout.

The twelve arithmetic records are reconstructed without producer calls.
Only the separate small algebraic readout checks call the implementation;
their comparison is independent literal evaluation. No factor fixtures.
"""

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sys


def run_checks():
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root/'code'))
    for name in ('boundary-quadratic-probe-checks.json', 'early-quadratic-family-checks.json'):
        assert (root/'code/results'/name).stat().st_size <= 64*1024*1024
    r=json.loads((root/'code/results/boundary-quadratic-probe-checks.json').read_text())
    assert hashlib.sha256((root/'code/boundary_quadratic_probe.py').read_bytes()).hexdigest()==r['source_sha256']
    for name,h in r['dependencies'].items():assert hashlib.sha256((root/'code'/name).read_bytes()).hexdigest()==h
    source=root/'code/results/early-quadratic-family-checks.json';old=json.loads(source.read_text())
    assert hashlib.sha256(source.read_bytes()).hexdigest()==r['inherited_result_sha256']
    inherited_audit = root/'code/results/early-quadratic-family-audit.json'
    assert hashlib.sha256(inherited_audit.read_bytes()).hexdigest()==r['inherited_audit_sha256']
    audit = json.loads(inherited_audit.read_text())
    assert audit['all_passed'] and audit['producer_result_sha256'] == r['inherited_result_sha256']
    assert r['caps'] == dict(source_variables=128, observed_bits=9, residual_variables=7, input_bytes=64*1024*1024, candidates=16)
    def cols(v,d=2):return sorted([sum(1<<i for i in z) for k in range(min(v,d)+1) for z in itertools.combinations(range(v),k)],key=lambda x:(x.bit_count(),x))
    def basis(rows):
     b={}
     for x in rows:
      while x:
       i=(x&-x).bit_length()-1
       if i not in b:b[i]=x;break
       x^=b[i]
     return b
    def rem(x,b):
     a=0
     while x:
      bit=x&-x;i=bit.bit_length()-1
      if i in b:x^=b[i]
      else:a^=bit;x^=bit
     return a
    def apply(cs,x):
     y=0
     for i,c in enumerate(cs):
      if x>>i&1:y^=c
     return y
    def deps(cs):
     b={};ks=[]
     for i,x in enumerate(cs):
      k=1<<i
      while x:
       j=(x&-x).bit_length()-1
       if j not in b:b[j]=(x,k);break
       y,z=b[j];x^=y;k^=z
      if not x:ks.append(k)
     return ks,len(b)
    def poly_product(a,b):
     c=set()
     for x in a:
      for y in b:
       z=x|y
       if z in c:c.remove(z)
       else:c.add(z)
     return c
    def affine(e):return ({0} if e&1 else set())|{1<<i for i in range((e>>1).bit_length()) if e>>(i+1)&1}
    def substitute(p,chart):
     ans=set()
     for mon in p:
      cur={0}
      for i in range(mon.bit_length()):
       if mon>>i&1:cur=poly_product(cur,affine(chart[i]))
      ans^=cur
     return ans
    def enc(p,cs):
     index={m:i for i,m in enumerate(cs)};x=0
     for m in p:x^=1<<index[m]
     return x
    def dec(x,cs):return {m for i,m in enumerate(cs) if x>>i&1}
    def span_eq(a,b):
     ba,bb=basis(a),basis(b)
     return len(ba)==len(bb) and all(rem(x,bb)==0 for x in ba.values())
    def sat(v,polys):
     low=cols(v);high=cols(v,3);width=len(low)
     s=list(basis(enc(p,low) for p in polys).values())
     for _ in range(width+1):
      ps=[dec(x,low) for x in s]
      generated=ps+[poly_product(p,{1<<i}) for i in reversed(range(v)) for p in reversed(ps)]
      gs=[enc(p,high) for p in generated]
      ks,_=deps([g>>width for g in gs]);new=list(basis(apply(gs,k) for k in ks).values())
      assert all(x.bit_length()<=width for x in new)
      if span_eq(s,new):return new
      assert len(new)>len(s);s=new
     raise AssertionError('termination')
    def evaluate(p,x):return sum((m&x)==m for m in p)%2
    def reconstruct(chart,x):return sum((((e & (1|(x<<1))).bit_count())%2)<<i for i,e in enumerate(chart))
    counts={'trials':0,'kernel_relations':0,'boundary_assignments':0,'residual_assignments':0,'division_candidates':0,'flat_readout_controls':0,'shifted_units':0}
    for t in r['trials']:
     prior=old['trials'][t['source_trial_index']];w=prior['worklist'];v=w['variables'];alpha=prior['public_parameters']['alpha']
     assert 0 <= v <= 128 and 0 <= alpha <= 9
     cs=cols(v);cb=cols(alpha);base=basis(x['row'] for x in w['low_degree_rows'])
     observed=[prior['source_chart'][i] for i in prior['circuit']['x_variables']]
     images=[rem(enc(substitute({m},observed),cs),base) for m in cb]
     saved=[enc(p,cb) for p in t['boundary_relations']]
     assert len(base)==t['source_low_rank']
     assert all(apply(images,k)==0 for k in saved)
     rank=len(basis(images));assert rank==t['boundary_image_rank']
     assert len(basis(saved))==len(saved)==len(cb)-rank==t['boundary_kernel_rank']
     assert len(basis(images[:alpha+1]))==t['affine_image_dimension']
     chart=t['boundary_chart'];n=t['residual_variables']
     assert 0 <= n <= 7
     affine_rows=[p for p in t['boundary_relations'] if all(m.bit_count()<=1 for m in p)]
     allowed={x for x in range(1<<alpha) if all(evaluate(p,x)==0 for p in affine_rows)}
     mapped={reconstruct(chart,x) for x in range(1<<n)}
     assert len(mapped)==1<<n and mapped==allowed
     seed=[substitute(p,chart) for p in t['boundary_relations']]
     assert seed==list(map(set,t['residual_seed']))
     final=sat(n,seed);cc=cols(n)
     assert span_eq(final,[enc(p,cc) for p in t['closure']['polynomials']])
     points=[x for x in range(1<<n) if all(evaluate(p,x)==0 for p in seed)]
     assert points==t['diagnostic_boolean_points']
     finalpolys=t['closure']['polynomials'];ars=[p for p in finalpolys if all(m.bit_count()<=1 for m in p)]
     pars=[x for x in range(1<<n) if all(evaluate(p,x)==0 for p in ars)]
     assert len(pars)==1<<t['final_affine_rank']
     candidates=sorted(reconstruct(chart,x) for x in pars) if len(pars)<=16 else []
     assert candidates==t['candidates']
     N=t['public_parameters']['N'];beta=t['public_parameters']['beta']
     factors=[[d,N//d] for d in candidates if 1<d<N and d.bit_length()==alpha and N%d==0 and (N//d).bit_length()==beta]
     assert factors==t['factor_pairs'];assert t['status']==('factor_found' if factors else 'inconclusive')
     counts['trials']+=1;counts['kernel_relations']+=len(saved);counts['boundary_assignments']+=1<<alpha;counts['residual_assignments']+=1<<n;counts['division_candidates']+=len(candidates)
    # Exercise the implemented joint eigenspace readout on independent literal
    # small zero sets, including sections shifted by affine aliases.
    import flat_quotient_completion as flat
    import boundary_quadratic_probe as probe
    models=[(v,[(m,) for m in cols(v) if m.bit_count()==2]) for v in range(7)]
    models += [(3,[(1,),(2,),(3,4),(5,),(6,)]),(0,[(0,)]),(3,[(0,1),(2,3),(4,5),(6,)])]
    for v,ps in models:
     for seed in (None,0,1,2,3,7):
      completion=flat.flat_completion(v,ps,section_shift_seed=seed)
      actual=probe.flat_points(completion)
      expected=[x for x in range(1<<v) if all(evaluate(p,x)==0 for p in ps)]
      assert actual==expected
      counts['flat_readout_controls']+=1;counts['shifted_units']+=completion['shifted_unit']
    assert r['small_controls'] == dict(all_passed=True, full_affine_rank_flat_models=[dict(variables=v, affine_rank=v, points=[0]+[1<<i for i in range(v)]) for v in range(7)], empty_and_alias_cases=2, all_space_splits_are_linear_algebra=True)
    return dict(all_passed=True, counts=counts,
                producer_source_sha256=r['source_sha256'],
                producer_result_sha256=hashlib.sha256((root/'code/results/boundary-quadratic-probe-checks.json').read_bytes()).hexdigest(),
                inherited_result_sha256=r['inherited_result_sha256'],
                inherited_audit_sha256=r['inherited_audit_sha256'],
                dependencies=r['dependencies'],
                scope='Twelve saved arithmetic traces reconstructed without calling producer APIs. Sixty separate tiny flat-readout calls checked against independent literal zero sets; thirteen use shifted unit sections. No new arithmetic factoring run or complete bit-work measurement.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run_checks()
    result.update(schema='boundary-quadratic-probe-audit-v1',
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result['counts'], sort_keys=True))


if __name__ == '__main__':
    main()
