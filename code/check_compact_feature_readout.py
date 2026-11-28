#!/usr/bin/env python3
"""Independent compact-feature oracle and certificate replay, source-only.

Importing this file performs no arithmetic. There is deliberately no numerical
driver or declaration command yet. Expected functional rows come from literal
physical-unit predicates, not the producer's coordinate elimination. Frozen
compact-mask checker arithmetic is reused only for independent GF evaluation.
When a case supplies caps, they are the complete expanded cap dictionary bound
by its declaration, never just the overrides accepted by the producer API.
"""

from collections import Counter
from contextlib import contextmanager
import random

import check_compact_mask_evaluator as mask_check


PRODUCER_SHA = 'dbdd3287546dd2fa9972e047eefc4798f6689e2f1598f703ea47837a08bd4dc7'
MASK_PRODUCER_SHA = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
MASK_CHECKER_SHA = '72820bcaeaf77041340a022655056c806143a86042fa892670737f1871a8daf4'
DEFAULT_AUDIT_CAPS = dict(max_bits=8, max_features=128, max_catalogue=2048,
    max_outputs=32, max_equations=40000, max_certificate_items=2000000,
    max_certificate_depth=64, max_integer_bits=65536,
    max_literal_visits=20000000, max_bit_work=10**18,
    max_payload_bits=8000000000)


class AuditLimit(Exception):
    pass


class Audit(Counter):
    def __init__(self, caps=None):
        super().__init__()
        self.caps = dict(DEFAULT_AUDIT_CAPS if caps is None else caps)

    def tick(self, name, bits=1, count=1):
        assert bits >= 0 and count >= 0
        self[name] += count
        self['selected_bit_work'] += max(1, bits)*count
        if self['selected_bit_work'] > self.caps['max_bit_work']:
            raise AuditLimit('max_bit_work')
        if self['literal_visits'] > self.caps['max_literal_visits']:
            raise AuditLimit('max_literal_visits')

    def reserve(self, bits):
        assert bits >= 0
        if self['live_bits']+bits > self.caps['max_payload_bits']:
            self['rejected_reservation_bits'] = bits
            raise AuditLimit('max_payload_bits')
        self['live_bits'] += bits
        self['peak_bits'] = max(self['peak_bits'], self['live_bits'])
        self['reserved_bits'] += bits

    @contextmanager
    def temporary(self, bits):
        self.reserve(bits)
        try:
            yield
        finally:
            self['live_bits'] -= bits

    def supplied(self, value):
        """Bound/charge the retained caller-owned transcript before copying it."""
        total, items = 0, 0
        with self.temporary(32768):
            stack = [iter((value,))]
            while stack:
                try:
                    obj = next(stack[-1])
                except StopIteration:
                    stack.pop(); continue
                items += 1
                if items > self.caps['max_certificate_items']:
                    raise AuditLimit('max_certificate_items')
                if type(obj) is int:
                    width = max(1, obj.bit_length())
                    if width > self.caps['max_integer_bits']:
                        raise AuditLimit('max_integer_bits')
                    total += width+128
                elif isinstance(obj, str):
                    total += 32*len(obj)+128
                elif isinstance(obj, dict):
                    total += 512*len(obj)+256
                    stack.append(iter(obj.items()))
                elif isinstance(obj, (list, tuple)):
                    total += 128*len(obj)+256
                    stack.append(iter(obj))
                elif obj is None or type(obj) is bool:
                    total += 128
                else:
                    raise TypeError(type(obj))
                if len(stack) > self.caps['max_certificate_depth']:
                    raise AuditLimit('max_certificate_depth')
                self.tick('transcript_items', bits=256)
                if total > self.caps['max_payload_bits']:
                    raise AuditLimit('max_payload_bits_transcript')
        self.reserve(total)


def bits(value):
    while value:
        bit = value & -value
        yield bit.bit_length()-1
        value ^= bit


def xor_selected(rows, selector, audit):
    assert selector >= 0 and selector.bit_length() <= len(rows)
    answer = 0
    for index in bits(selector):
        audit.tick('selected_row_xors', bits=max(1, rows[index].bit_length()))
        answer ^= rows[index]
    return answer


class BinarySpace:
    """Independent lowest-pivot echelon; no producer elimination imported."""
    def __init__(self, audit, width):
        self.audit, self.width, self.rows = audit, width, {}

    def reduce(self, value):
        assert value >= 0 and value.bit_length() <= self.width
        for pivot in sorted(self.rows):
            self.audit.tick('oracle_basis_tests', bits=self.width+128)
            if (value >> pivot)&1:
                value ^= self.rows[pivot]
        return value

    def add(self, value):
        value = self.reduce(value)
        if value:
            self.audit.reserve(self.width+256)
            self.rows[(value & -value).bit_length()-1] = value
        return value

    def contains(self, value):
        return self.reduce(value) == 0

    def rank(self):
        return len(self.rows)


def tensor(left, right, dimension, audit):
    assert left >= 0 and right >= 0
    assert max(left.bit_length(), right.bit_length()) <= dimension
    answer = 0
    for i in bits(left):
        audit.tick('tensor_visits', bits=dimension*dimension+128)
        answer ^= right << (i*dimension)
    return answer


def predicate_tuple(raw):
    return tuple(raw[key] for key in ('modulus','slope','offset','lo','hi'))


def canonical(feature):
    p,a,b,lo,hi = feature
    return ((1,0,0,0,0) if lo == hi else
            (1,0,0,0,1) if (lo,hi) == (0,p) else feature)


def descriptor(feature, index):
    return dict(id=index, **dict(zip(('modulus','slope','offset','lo','hi'), feature)))


def expected_layout(case, audit):
    """Declared catalogue order, independently using dictionary interning."""
    k, raw = case['bits'], case['features']
    if not 1 <= k <= audit.caps['max_bits']:
        raise AuditLimit('max_bits')
    if len(raw) > audit.caps['max_features']:
        raise AuditLimit('max_features')
    M,P = 1 << k,1 << (k-1)
    catalogue, ids, images = [], {}, []
    def intern(value):
        value = canonical(value)
        audit.tick('catalogue_intern', bits=8*(k+128))
        if value not in ids:
            if len(catalogue) >= audit.caps['max_catalogue']:
                raise AuditLimit('max_catalogue')
            audit.reserve(8*(k+128)+1024)
            ids[value] = len(catalogue); catalogue.append(value)
        return ids[value]
    one = intern((1,0,0,0,1))
    inputs = [intern(predicate_tuple(f)) for f in raw]
    scale_box, seen = [], set()
    for i in (-1,0,1):
        for j in (-1,0,1):
            for h in (-1,0,1):
                audit.tick('scale_arithmetic', bits=128*(k+128)**3)
                s = pow(3,i,M)*pow(5,j,M)*pow(7,h,M) % M
                if s not in seen:
                    seen.add(s); scale_box.append(dict(scale=s,exponents=[i,j,h]))
    def image(source, scale):
        inv = pow(scale,-1,M)
        p,a,b,lo,hi = catalogue[source]
        result = intern((p,a*inv % p,(a*((inv-1)//2)+b) % p,lo,hi))
        audit.tick('image_arithmetic', bits=128*(k+128)**3)
        images.append(dict(source=source,scale=scale,inverse=inv,result=result))
        return result
    baseline = list(dict.fromkeys([one]+[inputs[i] for i in case['pivots']]))
    enriched = [one]
    for item in scale_box:
        for pivot in case['pivots']:
            value = image(inputs[pivot], item['scale'])
            if value not in enriched:
                enriched.append(value)
    scales = []
    for scale in dict.fromkeys(x%M for x in (1,3,5,7)):
        scales.append(dict(scale=scale,inverse=pow(scale,-1,M),
            generator_images=[image(g,scale) for g in enriched]))
    return dict(M=M,P=P,one=one,catalogue=catalogue,input_ids=inputs,images=images,
        scale_box=scale_box,root_scales=scales,generators=dict(baseline=baseline,enriched=enriched))


def literal_functions(layout, audit):
    P,M = layout['P'],layout['M']
    audit.reserve((len(layout['catalogue'])+1)*(P+256))
    truth=[]
    for p,a,b,lo,hi in layout['catalogue']:
        word=0
        for j in range(P):
            audit.tick('literal_visits', bits=64*(M.bit_length()+128)**2)
            if lo <= (a*j+b)%p < hi:
                word |= 1 << j
        truth.append(word)
    for image in layout['images']:
        transported=0
        for j in range(P):
            index=(image['inverse']*(2*j+1)%M-1)//2
            audit.tick('literal_visits', bits=64*(M.bit_length()+128)**2)
            if (truth[image['source']] >> index)&1:
                transported |= 1 << j
        assert transported == truth[image['result']]
    return truth


def expected_source_rows(case, layout, truth, audit):
    """Original functional diagonal/polar/marginal menu, no sampled basis."""
    P,M = layout['P'],layout['M']
    rows=[]; baseline=set(layout['generators']['baseline'])
    def append(kind,terms,value,details,base):
        if len(rows) >= audit.caps['max_equations']:
            raise AuditLimit('max_equations')
        audit.reserve(P*P+1024+512*len(terms))
        functional=0
        for left,right in terms:
            functional ^= tensor(truth[left],truth[right],P,audit)
        rows.append(dict(kind=kind,terms=terms,value=value,details=details,
            menus=['baseline','enriched'] if base else ['enriched'],functional=functional))
    for feature,f in enumerate(truth):
        for axis in (0,1):
            left,right=(feature,layout['one']) if axis==0 else (layout['one'],feature)
            append('marginal',[(left,right)],f.bit_count()&1,dict(feature=feature,axis=axis),True)
    for i,known in enumerate(case.get('known_rows',())):
        append('known',[(layout['input_ids'][a],layout['input_ids'][b]) for a,b in known['terms']],
            known['value'],dict(known_row=i),True)
    gen=layout['generators']['enriched']
    for scale_id,scale in enumerate(layout['root_scales']):
        target=case['N']*scale['inverse']%M
        roots=[]
        for x in range(1,M,2):
            audit.tick('literal_visits', bits=64*(M.bit_length()+128)**2)
            if x*x%M == target:roots.append((x-1)//2)
        for i,left in enumerate(gen):
            value=sum((truth[left] >> x)&1 for x in roots)&1
            append('root_diagonal',[(left,scale['generator_images'][i])],value,
                dict(scale=scale_id,left=left,right=left),left in baseline)
            for j in range(i+1,len(gen)):
                right=gen[j]
                append('root_polar',[(left,scale['generator_images'][j]),
                    (right,scale['generator_images'][i])],0,
                    dict(scale=scale_id,left=left,right=right),left in baseline and right in baseline)
    return rows


def prefix(actual, expected):
    assert len(actual)<=len(expected) and actual==expected[:len(actual)]


def replay_inputs_and_layout(case,result,layout,audit):
    cert=result['certificate']; inputs=cert['inputs']
    for key,casekey in (('features','features'),('target_terms','target_terms'),('known_rows','known_rows'),('pivots','pivots')):
        expected=case.get(casekey,[])
        if key=='known_rows':
            expected=[dict(x,terms=[list(t) for t in x['terms']]) for x in expected]
        prefix(inputs[key],list(expected))
    prefix(cert['catalogue'],[descriptor(f,i) for i,f in enumerate(layout['catalogue'])])
    for key in ('images','scale_box','root_scales'):
        prefix(cert[key],layout[key])
    if 'input_catalogue_ids' in cert:
        assert cert['input_catalogue_ids']==layout['input_ids']
    if cert['generators']:
        assert cert['generators']==layout['generators']
    if 'planned_equations' in cert:
        g=len(layout['generators']['enriched'])
        assert cert['planned_equations']==2*len(layout['catalogue'])+len(case.get('known_rows',()))+len(layout['root_scales'])*g*(g+1)//2
    if result['status'] in ('complete','inconsistent_sample'):
        assert len(cert['catalogue'])==len(layout['catalogue'])
    assert result['gf_source_sha256']==MASK_PRODUCER_SHA
    work=result['work']
    assert work['validated_features']==len(inputs['features'])
    assert work['validated_targets']==len(inputs['target_terms'])
    assert work['validated_known_rows']==len(inputs['known_rows'])
    assert work['catalogue_features']==len(cert['catalogue']) and work['image_acquisitions']==len(cert['images'])
    audit.tick('layout_prefix_replay',bits=1024*(len(cert['catalogue'])+len(cert['images'])+1))


def replay_helpers(case,result,layout,audit):
    cert,probe,outer=result['certificate'],result['probe'],result['caps']
    records=cert['gf_batches']
    if probe is None:
        assert not records
        assert result['field_modulus'] is None
        assert all(result['work'][key]==0 for key in
            ('gf_calls','gf_completed_calls','gf_adopted_calls','gf_selected_work',
             'gf_field_operations','gf_frames','gf_series_products','sampled_features'))
        return None
    K=len(layout['catalogue']);k=case['bits']
    required=max(2,K+k+128,k+3*(k+1).bit_length()+128)
    D=1 << (required-1).bit_length()
    assert probe['required_degree']==required and probe['field_degree']==D and probe['catalogue_count']==K
    if 'probe' in case:
        assert probe['source']=='test_supplied' and probe['point']==case['probe'] and probe['seed']==0
        assert probe['ideal_uniform_false_dependency_exponent'] is None
    else:
        assert probe['source']=='seeded_random' and probe['seed']==case['probe_seed']
        audit.tick('seeded_probe_replay',bits=1048576+128*(D+256))
        assert probe['point']==random.Random(case['probe_seed']).getrandbits(D)
        assert probe['ideal_uniform_false_dependency_exponent']==K+k-D
    selected=operations=frames=series=adopted=0
    complete_calls=0; start=0; values=[]; moduli=set()
    for number,record in enumerate(records):
        assert record['id']==number and record['start']==start
        stop=min(K,start+min(128,outer['max_gf_batch_size']))
        assert stop>start and record['stop']==stop
        hc=record['helper_caps']
        assert hc['max_field_dimension']==outer['max_field_dimension']
        assert hc['max_requests']==min(128,outer['max_gf_batch_size'])
        assert hc['max_field_operations']==max(0,outer['max_gf_field_operations']-operations)
        assert hc['max_frames']==max(0,outer['max_gf_frames']-frames)
        assert hc['max_series_products']==max(0,outer['max_gf_series_products']-series)
        assert hc['max_bit_work']<=min(10**18,max(0,outer['max_gf_bit_work']-selected),outer['max_bit_work'])
        assert hc['max_payload_bits']==min(4000000000,outer['max_gf_helper_payload_bits'])
        if 'result' not in record:
            assert record['state']=='entered' and result['status']=='resource_limit' and number==len(records)-1
            break
        child=record['result']
        requests=[mask_check.mask(0,layout['P'],p,a,b,lo,hi,probe['point'])
                  for p,a,b,lo,hi in layout['catalogue'][start:stop]]
        ac=dict(mask_check.AUDIT_CAPS)
        ac['max_payload_bits']=min(ac['max_payload_bits'],audit.caps['max_payload_bits']-audit['live_bits'])
        ac['max_audit_bit_work']=min(ac['max_audit_bit_work'],audit.caps['max_bit_work']-audit['selected_bit_work'])
        with audit.temporary(ac['max_payload_bits']):
            ga=mask_check.Audit(ac)
            audit['gf_reference_calls']+=1
            audit['gf_reference_active_batch']=number
            try:
                mask_check.replay(dict(required_degree=required,requests=requests,caps=hc,oracle='literal'),child,ga)
            except Exception:
                audit['gf_reference_failed_batch']=number
                raise
            finally:
                # Preserve every nested counter even when its own limit fires.
                # These sums are diagnostics; current/peak outer reservations
                # remain governed by the enclosing temporary claim.
                for key,value in ga.items():audit['nested_gf_'+key]+=value
                audit['gf_reference_peak_bits']=max(audit['gf_reference_peak_bits'],ga['peak_bits'])
                audit.tick('gf_reference_accounting',bits=ga['selected_bit_work'])
            audit['gf_reference_active_batch']=-1
        selected+=child['work']['bit_work']; operations+=child['work']['field_operations_entered']
        frames+=child['work']['frames']; series+=child['work']['series_products_entered']
        if child['status']=='complete':
            complete_calls+=1;moduli.add(child['field']['modulus'])
        if record['state']=='adopted':
            assert child['status']=='complete'; adopted+=1;values.extend(child['values'])
        else:
            assert record['state']=='returned' and result['status']=='resource_limit' and number==len(records)-1
        start=stop
    work=result['work']
    assert work['gf_calls']==len(records) and work['gf_completed_calls']==complete_calls
    assert work['gf_adopted_calls']==adopted and work['sampled_features']==len(values)
    assert (work['gf_selected_work'],work['gf_field_operations'],work['gf_frames'],work['gf_series_products'])==(selected,operations,frames,series)
    assert work.get('gf_helper_bit_work',0)==selected
    if result['field_modulus'] is not None:
        assert moduli=={result['field_modulus']}
    if adopted:assert result['field_modulus'] is not None
    if 'sampled_values' in cert:
        assert len(values)==K and cert['sampled_values']==values
        return values
    assert result['status']=='resource_limit'
    return None


def replay_feature_coordinates(result,values,truth,audit):
    cert=result['certificate']; entries=cert['feature_basis'];selected=[];pivots=[]
    for i,entry in enumerate(entries):
        assert entry['index']==i and 0<=entry['feature']<len(values)
        assert not selected or entry['feature']>entries[i-1]['feature']
        selected.append(values[entry['feature']])
        assert entry['remainder']>0 and entry['pivot']==entry['remainder'].bit_length()-1
        assert entry['pivot'] not in pivots
        assert all(not((entry['remainder']>>p)&1) for p in pivots)
        assert xor_selected(selected,entry['coordinate'],audit)==entry['remainder']
        pivots.append(entry['pivot'])
    coords=cert['coordinates']
    if not coords and 'tensor_dimension' not in cert:
        assert result['status']=='resource_limit';return None
    assert len(coords)==len(values)
    for coordinate,value in zip(coords,values):
        assert xor_selected(selected,coordinate,audit)==value
    d=len(selected)
    assert cert['tensor_dimension']==d*d and result['work']['feature_basis_dimension']==d
    fs=BinarySpace(audit,len(truth) and max(1,max(truth).bit_length()) or 1)
    for f in truth:fs.add(f)
    faithful=fs.rank()==d
    if faithful:
        true_selected=[truth[e['feature']] for e in entries]
        for coordinate,value in zip(coords,truth):
            assert xor_selected(true_selected,coordinate,audit)==value
    return dict(coords=coords,dimension=d,faithful=faithful,functional_rank=fs.rank())


def replay_roots(case,result,layout,truth,audit):
    records=result['certificate']['roots'];M=layout['M'];gen=layout['generators']['enriched']
    completed=levels=trials=0
    pending_trials=0
    for i,record in enumerate(records):
        scale=layout['root_scales'][i]
        target=case['N']*scale['inverse']%M
        assert record['id']==i and record['scale']==scale['scale'] and record['target']==target
        previous=[0]
        for width,level in enumerate(record['levels'],1):
            trials+=2*len(previous)
            modulus=1 << width
            expected=[]
            for x in range(modulus):
                audit.tick('literal_visits',bits=64*(width+128)**2)
                if x*x%modulus==target%modulus:expected.append(x)
            assert level==dict(bits=width,roots=expected);levels+=1;previous=expected
        if 'roots' in record:
            assert len(record['levels'])==case['bits'] and record['roots']==record['levels'][-1]['roots']
        for j,item in enumerate(record['generator_membership']):
            hits=[r for r,x in enumerate(record['roots']) if (truth[gen[j]]>>((x-1)//2))&1]
            assert item==dict(generator=gen[j],hits=hits,parity=len(hits)&1)
        if record['state']=='complete':
            assert len(record['generator_membership'])==len(gen);completed+=1
        else:
            assert record['state']=='lifting' and i==len(records)-1 and result['status']=='resource_limit'
            if len(record['levels'])<case['bits']:pending_trials=2*len(previous)
    assert result['work']['committed_root_levels']==levels
    assert result['work']['completed_root_targets']==completed
    assert trials<=result['work']['root_trials']<=trials+pending_trials


def replay_equations(result,source,coordinate,audit):
    cert=result['certificate'];records=cert['equations'];d=coordinate['dimension'];coords=coordinate['coords']
    dim=d*d; augmented=[];bases={'baseline':[],'enriched':[]}
    for i,record in enumerate(records):
        expected=source[i];row=0
        for left,right in expected['terms']:row^=tensor(coords[left],coords[right],d,audit)
        assert record['id']==i and record['kind']==expected['kind'] and record['details']==expected['details']
        assert record['row']==row and record['value']==expected['value'] and record['menus']==expected['menus']
        augmented.append(row | (expected['value'] << dim))
        completed_menus=[]
        for menu,reduction in record['reductions'].items():
            assert menu in expected['menus']
            proof=reduction['proof']
            assert proof.bit_length()<=i+1 and (proof>>i)&1
            assert xor_selected(augmented,proof,audit)==reduction['row']|(reduction['value']<<dim)
            assert all(not((reduction['row']>>b['pivot'])&1) for b in bases[menu])
            for j in bits(proof):assert menu in source[j]['menus']
            kind=reduction.get('kind')
            if kind=='basis':
                assert reduction['row'] and reduction['pivot']==reduction['row'].bit_length()-1
                bases[menu].append(dict(row=reduction['row'],value=reduction['value'],proof=proof,
                    pivot=reduction['pivot'],equation=i))
                bases[menu].sort(key=lambda x:-x['pivot'])
            elif kind=='dependent':
                assert reduction['row']==reduction['value']==0
            else:
                assert i==len(records)-1 and result['status']!='complete'
            completed_menus.append(menu)
        assert completed_menus==expected['menus'][:len(completed_menus)]
        if len(completed_menus)<len(expected['menus']):
            assert i==len(records)-1 and result['status']!='complete'
    if result['contradiction'] is not None:
        c=result['contradiction']
        assert result['status']=='inconsistent_sample' and c['equation']==len(records)-1
        assert xor_selected(augmented,c['proof'],audit)==1 << dim
        assert all(c['menu'] in source[j]['menus'] for j in bits(c['proof']))
    if result['status']=='complete':assert len(records)==len(source)
    assert result['work']['equations']==len(records)
    assert result['work']['equation_reductions']==sum(len(row['reductions']) for row in records)
    return bases,augmented


def replay_targets(case,result,layout,truth,source,coordinate,bases,audit):
    cert=result['certificate'];d=coordinate['dimension'];dim=d*d;P=layout['P'];q=case['output_count']
    if q>audit.caps['max_outputs']:raise AuditLimit('max_outputs')
    targets=[0]*q;functional=[0]*q;coords=coordinate['coords']
    for term in case['target_terms']:
        left,right=layout['input_ids'][term['left']],layout['input_ids'][term['right']]
        sampled=tensor(coords[left],coords[right],d,audit)
        original=tensor(truth[left],truth[right],P,audit)
        for output in bits(term['outputs']):targets[output]^=sampled;functional[output]^=original
    if 'target_rows' in cert:assert cert['target_rows']==targets
    menu_checks={}
    literal_assignment=0
    for i in range(P):
        audit.tick('literal_visits',bits=128*(case['bits']+128)**3)
        j=(case['N']*pow(2*i+1,-1,layout['M'])%layout['M']-1)//2
        literal_assignment|=1 << (i*P+j)
    valid_premises=all(((row['functional']&literal_assignment).bit_count()&1)==row['value']
        for row in source if row['kind']=='known')
    for row in source:
        if row['kind']!='known':
            audit.tick('literal_source_contractions',bits=P*P+128)
            assert ((row['functional']&literal_assignment).bit_count()&1)==row['value']
    literal_values=[(t&literal_assignment).bit_count()&1 for t in functional]
    for menu,record in cert['menus'].items():
        assert menu in bases and record['basis']==bases[menu] and record['source_rank']==len(bases[menu])
        sample_space=BinarySpace(audit,dim+1);functional_space=BinarySpace(audit,P*P+1)
        sample_coeff=BinarySpace(audit,max(1,dim));true_coeff=BinarySpace(audit,P*P)
        augrows=[]
        for original,raw in zip(source,cert['equations']):
            augrows.append(raw['row']|(raw['value']<<dim))
            if menu in original['menus']:
                sample_space.add(augrows[-1]);sample_coeff.add(raw['row'])
                functional_space.add(original['functional']|(original['value']<<(P*P)))
                true_coeff.add(original['functional'])
        assert not sample_space.contains(1 << dim)
        assert sample_coeff.rank()==record['source_rank']
        for output,item in enumerate(record['outputs']):
            assert item['output']==output
            relation=targets[output]^item['remainder']^(item['value']<<dim)
            assert xor_selected(augrows,item['source_combination'],audit)==relation
            assert all(menu in source[j]['menus'] for j in bits(item['source_combination']))
            assert all(not((item['remainder']>>b['pivot'])&1) for b in bases[menu])
            assert sample_coeff.contains(targets[output])==(item['remainder']==0)
            if 'homogeneous_witness' in item:
                witness=item['homogeneous_witness']
                assert witness.bit_length()<=dim and (targets[output]&witness).bit_count()&1
                assert all(not((b['row']&witness).bit_count()&1) for b in bases[menu])
                assert not true_coeff.contains(functional[output])
        if record['state']!='complete':
            assert result['status']=='resource_limit';continue
        assert len(record['outputs'])==q
        expected_delta_before=sample_coeff.rank();true_before=true_coeff.rank()
        for t in targets:sample_coeff.add(t)
        for t in functional:true_coeff.add(t)
        delta=sample_coeff.rank()-expected_delta_before
        true_delta=true_coeff.rank()-true_before
        assert record['delta']==delta
        quotient_pivots=[]
        for item in record['quotient_basis']:
            assert item['row'] and item['pivot']==item['row'].bit_length()-1
            assert item['outputs']>0 and item['outputs'].bit_length()<=q
            assert xor_selected([x['remainder'] for x in record['outputs']],item['outputs'],audit)==item['row']
            assert xor_selected([x['value'] for x in record['outputs']],item['outputs'],audit)==item['value']
            quotient_pivots.append(item['pivot'])
        assert quotient_pivots==sorted(set(quotient_pivots),reverse=True) and len(quotient_pivots)==delta
        relations=BinarySpace(audit,q)
        for rel in record['relations']:
            assert rel['outputs']>0 and rel['outputs'].bit_length()<=q
            row=xor_selected(targets,rel['outputs'],audit)|(rel['value']<<dim)
            assert sample_space.contains(row)
            assert relations.add(rel['outputs'])
            if coordinate['faithful'] and valid_premises:
                assert xor_selected(literal_values,rel['outputs'],audit)==rel['value']
        assert relations.rank()==q-delta
        determined=sum((item['remainder']==0)<<i for i,item in enumerate(record['outputs']))
        values=sum((item['value'] if item['remainder']==0 else 0)<<i for i,item in enumerate(record['outputs']))
        assert record['determined_mask']==determined and record['values_on_determined']==values
        if coordinate['faithful']:
            assert delta==true_delta and record['source_rank']==true_before
            for rel in record['relations']:
                assert functional_space.contains(xor_selected(functional,rel['outputs'],audit)|(rel['value']<<(P*P)))
        menu_checks[menu]=dict(sampled_delta=delta,functional_delta=true_delta,determined_mask=determined,
            literal_values=literal_values,premises_valid=valid_premises)
        if result['status']=='complete':
            assert result['menus'][menu]=={key:record[key] for key in
                ('source_rank','delta','determined_mask','values_on_determined','relations')}
    assert result['work']['completed_menus']==sum(m['state']=='complete' for m in cert['menus'].values())
    return menu_checks


def check_small(case,result,caps=None,*,audit=None):
    """Bounded exact oracle; case['caps'], when present, must be fully expanded.

    Callers must first freeze all cases/budgets and obtain execution clearance.
    The separate caps argument controls this independent audit, not production.
    A caller may retain an Audit instance through failure by passing audit=.
    """
    if audit is None:audit=Audit(caps)
    else:
        assert isinstance(audit,Audit)
        if caps is not None:assert audit.caps==caps
    audit.supplied((case,result))
    assert result['schema']=='compact-feature-readout-v1'
    assert result['status'] in ('complete','resource_limit','inconsistent_sample')
    assert (result['N'],result['bits'],result['output_count'])==(case['N'],case['bits'],case['output_count'])
    if 'caps' in case:assert result['caps']==case['caps']
    work=result['work']
    assert work['bit_work']==sum(v for k,v in work.items() if k.endswith('_bit_work'))
    assert 0<=work['certificate_bits']<=work['payload_bits']<=work['peak_payload_bits']<=result['caps']['max_payload_bits']
    assert work['certificate_bits']<=result['caps']['max_certificate_bits'] and work['literal_domain_points']==0
    if result['status']!='complete':assert 'menus' not in result
    else:assert result['stage']=='complete' and result['active_operation'] is None
    assert (result['contradiction'] is not None)==(result['status']=='inconsistent_sample')
    if result['status']=='resource_limit':
        reason=result['reason']
        if reason.startswith('gf:'):
            child=result['certificate']['gf_batches'][-1]['result']
            assert child['status']=='resource_limit' and reason=='gf:'+child['reason']
        else:
            rejected=result['rejected_reservation']
            assert rejected['cap']==reason and rejected['limit']==result['caps'][reason]
            assert rejected['requested']>rejected['limit']
    else:
        assert result['rejected_reservation'] is None
    layout=expected_layout(case,audit)
    replay_inputs_and_layout(case,result,layout,audit)
    values=replay_helpers(case,result,layout,audit)
    report=dict(status=result['status'],faithful=None,menus={})
    if values is not None:
        truth=literal_functions(layout,audit)
        prefix(result['certificate']['marginals'],
            [dict(feature=i,parity=f.bit_count()&1) for i,f in enumerate(truth)])
        coordinate=replay_feature_coordinates(result,values,truth,audit)
        replay_roots(case,result,layout,truth,audit)
        if coordinate is not None:
            report['faithful']=coordinate['faithful']
            source=expected_source_rows(case,layout,truth,audit)
            bases,_=replay_equations(result,source,coordinate,audit)
            report['menus']=replay_targets(case,result,layout,truth,source,coordinate,bases,audit)
    if result['status']=='complete':assert set(report['menus'])=={'baseline','enriched'}
    return dict(report,audit=dict(audit))


def feature(modulus,slope,offset,lo,hi):
    return dict(modulus=modulus,slope=slope,offset=offset,lo=lo,hi=hi)


def target(left,right,outputs):
    return dict(left=left,right=right,outputs=outputs)


def proposed_small_cases(full_caps):
    """Fixed source-only recipes; calling this creates descriptors, no results.

    These are not a frozen declaration. Every eventual call, including the
    supplied-probe cases, must be individually bound and charged by its driver.
    """
    cases=[]
    for k in range(1,7):
        M,P=1 << k,1 << (k-1)
        half=(P+1)//2;period=max(1,P//2)
        features=[feature(P,int(P>1),0,0,half),
            feature(P,P-1,1%P,P//3,P),
            feature(period,period-1,0,0,max(1,period//2)),
            feature(P,int(P>1),0,0,P),feature(P,int(P>1),0,0,0),
            feature(P,P-1,(half-1)%P,0,half)]
        targets=[target(0,1,1),target(0,1,2),target(2,0,4),target(3,1,8),
            target(4,0,15),target(1,2,4),target(1,2,4)]
        for N in dict.fromkeys((1,M-1)):
            for seed in (0,7):
                cases.append(dict(label=f'generic-k{k}-N{N}-seed{seed}',N=N,bits=k,
                    features=features,target_terms=targets,output_count=4,pivots=[0,1],
                    probe_seed=seed,known_rows=[],caps=dict(full_caps),
                    expected_statuses=['complete','inconsistent_sample']))
    cases.append(dict(label='constant-only',N=1,bits=1,features=[],target_terms=[],
        output_count=2,pivots=[],probe_seed=11,known_rows=[],caps=dict(full_caps),
        expected_statuses=['complete','inconsistent_sample']))
    cases.append(dict(label='certified-small-semiprime-promise',N=15,bits=6,
        features=[feature(32,1,0,1,2),feature(32,1,0,1,7),feature(32,1,0,1,1)],
        target_terms=[target(0,1,1),target(2,1,2)],output_count=2,pivots=[0,1],
        probe_seed=13,known_rows=[dict(terms=[[0,1]],value=1,label='factor_initial',
            premise='The declared small fixture is 15=3*5 with distinct odd prime factors; literal proper-divisor oracle checks this row.')],
        caps=dict(full_caps),expected_statuses=['complete','inconsistent_sample']))
    fg=[feature(8,1,0,1,3),feature(8,1,0,2,4)]
    cases.append(dict(label='false-probe-consistent',N=15,bits=4,features=fg,
        target_terms=[target(0,1,1)],output_count=1,pivots=[],probe=0,
        known_rows=[],caps=dict(full_caps),expected_statuses=['complete'],
        expected_faithful=False,expected_literal_values=[1],
        expected_menus=dict(baseline=dict(delta=0,determined_mask=1,values_on_determined=0),
                            enriched=dict(delta=0,determined_mask=1,values_on_determined=0))))
    cases.append(dict(label='false-probe-inconsistent',N=15,bits=4,
        features=[feature(8,1,0,1,2)],target_terms=[target(0,0,1)],output_count=1,
        pivots=[],probe=0,known_rows=[],caps=dict(full_caps),
        expected_statuses=['inconsistent_sample'],expected_faithful=False))
    cases.append(dict(label='faithful-output-xor-only',N=15,bits=4,features=fg,
        target_terms=[target(0,1,3)],output_count=2,pivots=[],probe=2,
        known_rows=[],caps=dict(full_caps),expected_statuses=['complete'],
        expected_faithful=True,expected_literal_values=[1,1],
        expected_menus=dict(baseline=dict(delta=1,determined_mask=0,values_on_determined=0),
                            enriched=dict(delta=1,determined_mask=0,values_on_determined=0))))
    cases.append(dict(label='invalid-supplied-premise',N=7,bits=3,features=[],
        target_terms=[],output_count=1,pivots=[],probe_seed=17,
        known_rows=[dict(terms=[],value=1,label='invalid-control',
                        premise='Explicitly false supplied premise, retained as an inconsistent-input control.')],
        caps=dict(full_caps),expected_statuses=['inconsistent_sample']))
    assert len(cases)==28
    return cases


def check_case_expectations(case,result,verified):
    """Check only predeclared expectations; never select a replacement case."""
    assert result['status'] in case['expected_statuses']
    if 'expected_faithful' in case:
        assert verified['faithful']==case['expected_faithful']
    if 'expected_literal_values' in case:
        assert all(menu['literal_values']==case['expected_literal_values']
                   for menu in verified['menus'].values())
    for name,fields in case.get('expected_menus',{}).items():
        assert result['status']=='complete'
        for key,value in fields.items():assert result['menus'][name][key]==value


if __name__=='__main__':
    raise SystemExit('Source-only independent oracle; no declared numerical driver yet.')
