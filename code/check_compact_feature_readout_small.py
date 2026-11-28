#!/usr/bin/env python3
"""Fixed small compact-feature driver; no calls occur on import.

The declaration is metadata only. Arithmetic execution requires a reviewed
declaration, matching source bindings, fresh paths and explicit --execute.
There is no wide-input extraction or numerical retry in this driver.
"""

import argparse
from collections import Counter
import copy
import gc
import gzip
import json
from pathlib import Path
import sys
import time

import check_cell_union_alignment_v2 as packaging
import check_compact_feature_readout as oracle


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECLARATION = RESULTS / 'compact-feature-small-declaration.json'
PRODUCER_SHA = 'dbdd3287546dd2fa9972e047eefc4798f6689e2f1598f703ea47837a08bd4dc7'
ORACLE_SHA = 'a6a5eb5d7cb2749ee98e71781cbac1753d46cf54d4728e68d17f6c847684d533'
PACKAGING_SHA = '12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458'
SOURCES = ('compact_feature_readout.py', 'check_compact_feature_readout.py',
    'check_compact_feature_readout_small.py', 'compact_mask_evaluator.py',
    'check_compact_mask_evaluator.py', 'check_cell_union_alignment_v2.py')
SPECIFICATIONS = ('compact-feature-readout-design.md', 'compact-feature-checker-plan.md',
    'compact-feature-small-controls-plan.md')
IO_CAPS = dict(max_artifact_bytes=536870912, max_phase_artifact_bytes=2147483648,
    max_metadata_bytes=16777216, max_failure_bytes=4194304,
    max_json_integer_bits=65536, max_json_objects=20000000,
    max_json_depth=128, max_json_string_chars=16384,
    max_packaging_bit_work=10**18, max_phase_packaging_bit_work=10**20,
    max_phase_audit_bit_work=10**20, max_phase_wall_seconds=3600,
    max_preparation_bytes=16777216)
PATHS = dict(summary='code/results/compact-feature-small.json',
    progress='code/results/compact-feature-small-progress.json',
    artifacts='code/results/compact-feature-small-artifacts')
PREPARATION = RESULTS / 'compact-feature-small-preparation'


def binding(path, ledger):
    path = Path(path)
    size = path.stat().st_size
    if ledger['preparation_bytes']+size > IO_CAPS['max_preparation_bytes']:
        raise packaging.AuditLimit('max_preparation_bytes')
    ledger['preparation_bytes'] += size
    return packaging.binding(path, ledger)


def write_metadata(path, value, ledger, *, replace=False, failure=False, remaining_phase_work=None):
    limit = IO_CAPS['max_failure_bytes'] if failure else IO_CAPS['max_metadata_bytes']
    encoder, size = packaging.measure_json(value, IO_CAPS, ledger, limit-1)
    if remaining_phase_work is not None and packaging_work(ledger)>remaining_phase_work:
        raise packaging.AuditLimit('max_phase_packaging_bit_work')
    path = Path(path)
    pending = path.with_suffix(path.suffix+'.pending') if replace else path
    with pending.open('xb') as stream:
        for part in encoder.iterencode(value):
            block = part.encode('ascii')
            ledger['metadata_emission_attempt_bytes'] += len(block)
            stream.write(block)
            ledger['metadata_emitted_bytes'] += len(block)
        ledger['metadata_emission_attempt_bytes'] += 1
        stream.write(b'\n'); ledger['metadata_emitted_bytes'] += 1
    if replace:
        pending.replace(path)
    return size+1


def point_zero_helper_work(required, requests):
    """Closed-form meter accounting only: no field/predicate evaluation.

    These requests all use point zero, with nonempty source/target intervals.
    Every field-construction loop length and arithmetic charge is independent
    of its polynomial coefficient values on this path.
    """
    D = 1 << (max(2,required)-1).bit_length()
    total = 32768 + max(1,required.bit_length())+128 + 256
    total += 64*(D+65536+256)
    for request in requests:
        assert request['point']==0 and request['L0']<request['U0'] and request['L1']<request['U1']
        widths = [max(1,request[key].bit_length()) for key in
            ('L0','U0','modulus','slope','offset','L1','U1','point')]
        total += sum(widths)+8*128 + sum(widths)+2048
    degree=2
    total += degree+512
    while degree<D:
        total += (degree+1)*16*(2*degree+128)
        degree *= 2; total += degree+512
    total += len(requests)*(D+128)+1024
    for request in requests:
        width=max(1,*(request[key].bit_length() for key in
            ('L0','U0','modulus','slope','offset','L1','U1')))
        total += 32*(3*width+68)**2 + 8*(width+128)+2048 + D+512
    return total+len(requests)*(D+128)+1024


def constant_only_thresholds(caps):
    """Exact static charge sums for k=N=q=1, no inputs/pivots, probe0."""
    D,K,q=256,1,1
    assert caps['max_field_dimension']==8192 and caps['max_equations']==20000
    integer=32*129**2
    before=65536+4*129+128*(1+1+caps['max_field_dimension']+256)+integer
    before += 5*129+2048 + 101*integer + 129+26*258 +1025
    before += 645+1540+1410+3072
    before += D+32768 + 1048576+8*(D+128) +129
    before += 8*(1+D+128)+2048
    request=dict(kind='mask',L0=0,U0=1,modulus=1,slope=0,offset=0,L1=0,U1=1,point=0)
    helper=point_zero_helper_work(135,[request])
    paid_helper=before+helper
    after_coordinates=paid_helper+D+128+D+4*K+2048
    after_roots=after_coordinates+13*integer+2306+3080+128*129+2048
    dimension=1; row_size=dimension+caps['max_equations']+1024
    reduction=dimension+2*caps['max_equations']+256
    equation=6*row_size+8192
    through_first=after_roots+16*row_size+2*integer+2048+260+equation
    after_equations=through_first+2*(260+equation)+4*reduction+512
    before_targets=after_equations+(8*q+32)*row_size
    return dict(paid_helper=paid_helper, first_equation=through_first,
        baseline_menu=before_targets+reduction,
        output_materialization=before_targets+2*reduction,
        helper_bit_work=helper)


def cap_cases(full):
    f=oracle.feature; t=oracle.target
    base=dict(N=15,bits=4,features=[f(8,1,0,1,3),f(8,1,0,2,4)],
        target_terms=[t(0,1,3)],output_count=2,pivots=[0,1],probe=2,
        known_rows=[dict(terms=[[0,1]],value=1,label='literal-known',
            premise='Declared small literal kernel count is one.')])
    cases=[]
    inner={'max_gf_bit_work':'gf:max_bit_work','max_gf_field_operations':'gf:max_field_operations',
        'max_gf_frames':'gf:max_frames','max_gf_helper_payload_bits':'gf:max_payload_bits'}
    for key in full:
        case=copy.deepcopy(base)
        case.update(label='zero-'+key,caps=dict(full,**{key:0}),
            expected_statuses=['complete'] if key=='max_gf_series_products' else ['resource_limit'])
        if key=='max_seed_bits':
            case.pop('probe'); case['probe_seed']=7
        if key!='max_gf_series_products':case['expected_reason']=inner.get(key,key)
        cases.append(case)
    for limit,levels in ((1,0),(2,1)):
        case=copy.deepcopy(base)
        case.update(label=f'root-prefix-{limit}',caps=dict(full,max_root_trials=limit),
            expected_statuses=['resource_limit'],expected_stage='roots',expected_reason='max_root_trials',
            expected_work=dict(root_trials=limit,committed_root_levels=levels))
        cases.append(case)
    constant=dict(N=1,bits=1,features=[],target_terms=[],output_count=1,pivots=[],probe=0,known_rows=[])
    thresholds=constant_only_thresholds(full)
    late=(('paid_helper','fingerprint',dict(gf_calls=1,gf_completed_calls=1,gf_adopted_calls=0)),
          ('first_equation','equations',dict(equations=1,equation_reductions=2)),
          ('baseline_menu','target_readout',dict(completed_menus=1)),
          ('output_materialization','output_materialization',dict(completed_menus=2)))
    for key,stage,work in late:
        case=copy.deepcopy(constant)
        case.update(label='late-'+key,caps=dict(full,max_bit_work=thresholds[key]),
            expected_statuses=['resource_limit'],expected_stage=stage,expected_reason='max_bit_work',
            expected_work=work,accounting_formula=key,accounting_values=thresholds)
        cases.append(case)
    # 129 distinct catalogue functions: constant1 followed by all128 singleton
    # masks. The fixed default batch boundary is128, with no pivot expansion.
    features=[f(128,1,0,j,j+1) for j in range(128)]
    batch=dict(N=255,bits=8,features=features,target_terms=[t(127,0,1)],
        output_count=1,pivots=[],probe=0,known_rows=[])
    case=copy.deepcopy(batch)
    case.update(label='cumulative-128-plus-1-complete',caps=dict(full),
        expected_statuses=['inconsistent_sample'],expected_faithful=False,
        expected_work=dict(gf_calls=2,gf_completed_calls=2,gf_adopted_calls=2,sampled_features=129))
    cases.append(case)
    requests=[dict(kind='mask',L0=0,U0=128,modulus=1,slope=0,offset=0,L1=0,U1=1,point=0)]
    requests += [dict(kind='mask',L0=0,U0=128,modulus=128,slope=1,offset=0,L1=j,U1=j+1,point=0)
        for j in range(127)]
    allowance=point_zero_helper_work(265,requests)
    case=copy.deepcopy(batch)
    case.update(label='cumulative-128-plus-1-second-cap',caps=dict(full,max_gf_bit_work=allowance),
        expected_statuses=['resource_limit'],expected_stage='fingerprint',expected_reason='gf:max_bit_work',
        expected_work=dict(gf_calls=2,gf_completed_calls=1,gf_adopted_calls=1,sampled_features=128),
        accounting_formula='point_zero_helper_work(265, first128requests)',first_helper_bit_work=allowance)
    cases.append(case)
    for key in ('max_pivots','max_gf_frames'):
        case=copy.deepcopy(constant)
        case.update(label='unused-zero-'+key,caps=dict(full,**{key:0}),expected_statuses=['complete'])
        cases.append(case)
    assert len(cases)==len(full)+10
    return cases


def declaration_design(ledger):
    from compact_feature_readout import DEFAULT_CAPS
    sources={name:binding(ROOT/'code'/name,ledger) for name in SOURCES}
    assert sources['compact_feature_readout.py']['sha256']==PRODUCER_SHA
    assert sources['check_compact_feature_readout.py']['sha256']==ORACLE_SHA
    assert sources['check_cell_union_alignment_v2.py']['sha256']==PACKAGING_SHA
    assert sources['compact_mask_evaluator.py']['sha256']==oracle.MASK_PRODUCER_SHA
    assert sources['check_compact_mask_evaluator.py']['sha256']==oracle.MASK_CHECKER_SHA
    regular=oracle.proposed_small_cases(dict(DEFAULT_CAPS))
    caps=cap_cases(dict(DEFAULT_CAPS))
    assert len(regular)==28 and len(DEFAULT_CAPS)==26 and len(caps)==36
    return dict(schema='compact-feature-small-declaration-v1',sources=sources,
        specifications={name:binding(ROOT/'notes'/name,ledger) for name in SPECIFICATIONS},
        producer_default_caps=dict(DEFAULT_CAPS),audit_caps=dict(oracle.DEFAULT_AUDIT_CAPS),
        io_caps=IO_CAPS,paths=PATHS,cases=regular+caps,
        regular_count=28,cap_and_resource_control_count=36,total_calls=64,
        policy=dict(retries=0,cap_rescue=False,call_order='28 fixed oracle recipes, then cap recipes in declared list order',
            source_scope='No wide inputs, archive extraction, factor lookup, original-prefix lifting or old producer rerun.',
            probes='Public seeded calls remain one-draw calls; injected probes are explicitly test-only and carry no uniform error law.',
            false_probe='The complete false-probe value is a conditional sampled calculation, not a certified inverse value.',
            failures='Expected producer outcomes continue; unexpected producer, audit or artifact failure stops all remaining calls.',
            artifact_cap='Never bypass an artifact cap with a second unlimited dump; retain a separately bounded failure capsule.',
            audit='Full literal functions and independent functional/sampled menus only on the declared small domains.',
            budgets='Producer caps reset once per declared attempt; GF allowances inside each attempt are cumulative. All failed work is retained.'))


def call_producer(case):
    import compact_feature_readout as producer
    args=(case['N'],case['bits'],case['features'],case['target_terms'],case['output_count'],case['pivots'])
    kwargs=dict(known_rows=case['known_rows'],caps=case['caps'])
    if 'probe' in case:
        return producer._readout_at_probe(*args,probe=case['probe'],**kwargs)
    return producer.readout_compact_features(*args,probe_seed=case['probe_seed'],**kwargs)


def verify_expectations(case,result,verified):
    oracle.check_case_expectations(case,result,verified)
    for key in ('stage','reason'):
        if 'expected_'+key in case:assert result[key]==case['expected_'+key]
    for key,value in case.get('expected_work',{}).items():assert result['work'][key]==value
    if 'first_helper_bit_work' in case:
        assert result['certificate']['gf_batches'][0]['result']['work']['bit_work']==case['first_helper_bit_work']
    if result['status']=='complete':
        assert result['menus']['enriched']['delta']<=result['menus']['baseline']['delta']


def outcome(result):
    if result is None:return None
    keys=('status','reason','stage','active_operation','rejected_reservation','contradiction')
    item={key:result[key] for key in keys}
    item['retained_counts']={key:len(result['certificate'][key]) for key in
        ('catalogue','gf_batches','feature_basis','roots','equations','menus')}
    item['probe_source']=None if result['probe'] is None else result['probe']['source']
    item['work']=result['work']
    return item


def packaging_work(ledger):
    return sum(value for key,value in ledger.items() if key.endswith('_bit_work'))


def phase_packaging_work(summary):
    return packaging_work(summary['packaging_sum'])+packaging_work(summary['metadata_packaging'])


def run(declaration,preparation):
    paths={key:ROOT/value for key,value in declaration['paths'].items()}
    if any(path.exists() for path in paths.values()):
        raise FileExistsError('Every declared output path must be fresh before any producer call')
    paths['artifacts'].mkdir(parents=True)
    ledger=Counter(); decl_binding=binding(DECLARATION,ledger)
    summary=dict(schema='compact-feature-small-results-v1',declaration=decl_binding,
        sources=declaration['sources'],specifications=declaration['specifications'],policy=declaration['policy'],
        preparation=dict(Counter(preparation)+ledger),calls=0,results=[],all_passed=False,
        producer_work_sum={},peak_producer_payload_bits=0,audit_bit_work=0,
        artifact_decoded_bytes=0,packaging_sum={},metadata_packaging={})
    cases=declaration['cases']; phase_start=time.perf_counter()
    for number,case in enumerate(cases):
        result=verified=None; io=Counter(); metadata=Counter()
        audit=oracle.Audit(declaration['audit_caps']);audit_work={}
        stage='before_call';entered=False;started=time.perf_counter();producer_seconds=None
        archive=None
        try:
            if started-phase_start>IO_CAPS['max_phase_wall_seconds']:
                raise oracle.AuditLimit('max_phase_wall_seconds_between_calls')
            stage='producer';summary['calls']+=1;entered=True
            result=call_producer(case); producer_seconds=time.perf_counter()-started
            stage='independent_replay'
            verified=oracle.check_small(case,result,audit=audit)
            audit_work=verified['audit'];verify_expectations(case,result,verified)
            summary['audit_bit_work']+=audit_work['selected_bit_work']
            if summary['audit_bit_work']>IO_CAPS['max_phase_audit_bit_work']:
                raise oracle.AuditLimit('max_phase_audit_bit_work')
            stage='artifact'
            archive=packaging.write_artifact(paths['artifacts']/f'case-{number:03d}.json.gz',
                dict(case=case,result=result,verified=verified),IO_CAPS,io,
                remaining_bytes=IO_CAPS['max_phase_artifact_bytes']-summary['artifact_decoded_bytes'])
            summary['artifact_decoded_bytes']+=archive['decoded_bytes']
            row=dict(index=number,label=case['label'],status=result['status'],reason=result['reason'],stage=result['stage'],
                probe_source=outcome(result)['probe_source'],faithful=verified['faithful'],
                menus=verified['menus'],work=result['work'],audit=audit_work,
                artifact=archive,packaging=dict(io),producer_seconds=producer_seconds,
                case_seconds=time.perf_counter()-started)
            summary['results'].append(row)
            for key,value in result['work'].items():
                if key not in ('payload_bits','peak_payload_bits','certificate_bits'):
                    summary['producer_work_sum'][key]=summary['producer_work_sum'].get(key,0)+value
            summary['peak_producer_payload_bits']=max(summary['peak_producer_payload_bits'],result['work']['peak_payload_bits'])
            summary['packaging_sum']=dict(Counter(summary['packaging_sum'])+io)
            if phase_packaging_work(summary)>IO_CAPS['max_phase_packaging_bit_work']:
                raise packaging.AuditLimit('max_phase_packaging_bit_work')
            stage='progress_checkpoint'
            write_metadata(paths['progress'],summary,metadata,replace=True,
                remaining_phase_work=IO_CAPS['max_phase_packaging_bit_work']-phase_packaging_work(summary))
            summary['metadata_packaging']=dict(Counter(summary['metadata_packaging'])+metadata)
            print(json.dumps(dict(case=number,label=case['label'],status=result['status'],
                faithful=verified['faithful'],gf_calls=result['work']['gf_calls'],
                deltas={key:value['sampled_delta'] for key,value in verified['menus'].items()})),flush=True)
            result=verified=None;gc.collect()
        except Exception as error:
            audit_work=dict(audit)
            failure=dict(schema='compact-feature-small-failure-v1',case_index=number,case=case,
                driver_stage=stage,error=repr(error)[:4096],calls=summary['calls'],entered=entered,
                archived_results=len(summary['results']),producer_outcome=outcome(result),
                producer_work_unavailable=entered and result is None,
                audit=audit_work,producer_seconds=producer_seconds,seconds=time.perf_counter()-started,
                unattempted=[x['label'] for x in cases[number+int(entered):]],
                scope='No completed whole-attempt answer is certified by this failure capsule; no retry or cap rescue.')
            if archive is not None:failure['artifact']=archive
            if result is not None and stage not in ('artifact','progress_checkpoint') and archive is None:
                try:
                    failure['diagnostic_archive']=packaging.write_artifact(
                        paths['artifacts']/f'failed-outcome-{number:03d}.json.gz',
                        dict(case=case,result=result,error=repr(error)[:4096]),IO_CAPS,io,
                        remaining_bytes=IO_CAPS['max_phase_artifact_bytes']-summary['artifact_decoded_bytes'])
                except Exception as archive_error:
                    failure['diagnostic_archive_error']=repr(archive_error)[:1024]
            failure['existing_paths']=[]
            for candidate in (paths['artifacts']/f'case-{number:03d}.json.gz',
                    paths['artifacts']/f'failed-outcome-{number:03d}.json.gz',paths['progress'],
                    paths['progress'].with_suffix(paths['progress'].suffix+'.pending')):
                if candidate.exists():
                    try:failure['existing_paths'].append(packaging.binding(candidate,io))
                    except OSError as binding_error:
                        failure['existing_paths'].append(dict(path=str(candidate.relative_to(ROOT)),error=str(binding_error)[:1024]))
            failure.update(packaging=dict(io),metadata_packaging=dict(metadata))
            write_metadata(paths['artifacts']/f'failure-{number:03d}.json',failure,Counter(),failure=True)
            raise
    final_io=Counter()
    try:
        summary.update(all_passed=True,seconds=time.perf_counter()-phase_start,
            status_counts=dict(Counter(row['status'] for row in summary['results'])),
            regular_count=declaration['regular_count'],control_count=declaration['cap_and_resource_control_count'])
        write_metadata(paths['summary'],summary,final_io,
            remaining_phase_work=IO_CAPS['max_phase_packaging_bit_work']-phase_packaging_work(summary))
        print(json.dumps(dict(status='all_passed',calls=summary['calls'],counts=summary['status_counts'])),flush=True)
    except Exception as error:
        failure=dict(schema='compact-feature-small-finalization-failure-v1',error=repr(error)[:4096],
            calls=summary['calls'],archived_results=len(summary['results']),unattempted=[],
            progress=packaging.binding(paths['progress'],final_io),packaging=dict(final_io),
            scope='All completed case artifacts remain; no retries or unbounded fallback serialization.')
        if paths['summary'].exists():failure['partial_summary']=packaging.binding(paths['summary'],final_io)
        failure['packaging']=dict(final_io)
        write_metadata(paths['artifacts']/'finalization-failure.json',failure,Counter(),failure=True)
        raise
    return summary


def preparation_smoke():
    """One bounded metadata-only smoke, independent of all arithmetic APIs."""
    if PREPARATION.exists():raise FileExistsError('preparation directory must be fresh')
    PREPARATION.mkdir()
    caps=dict(IO_CAPS,max_artifact_bytes=65536,max_json_objects=10000,
        max_packaging_bit_work=10**11)
    preparation=Counter();sources={name:binding(ROOT/'code'/name,preparation) for name in
        ('check_compact_feature_readout_small.py','check_cell_union_alignment_v2.py')}
    assert sources['check_cell_union_alignment_v2.py']['sha256']==PACKAGING_SHA
    rows=[];total=Counter();started=time.perf_counter()
    # The fixed wide integer is a serialization payload, not a field element.
    cases=[('finite-wide',dict(preparation_only=True,seconds=0.125,integer=(1 << 65535)+3)),
        ('partial-failure',dict(preparation_only=True,status='resource_limit',seconds=2.5,
            active_operation=dict(kind='metadata-only-placeholder',index=1),
            work=dict(bit_work=123),unattempted=['next-placeholder'],answer=None))]
    preparation['fixed_payload_construction_bit_work']=2*65536+65536
    for label,value in cases:
        io=Counter();path=PREPARATION/(label+'.json.gz')
        archive=packaging.write_artifact(path,value,caps,io,remaining_bytes=65536)
        # Charge a conservative bounded decimal parse, then decode only this
        # already measured <=64KiB artifact; no producer/reference is called.
        io['smoke_decode_bit_work']+=2*65536**2+64*65536
        with gzip.open(path,'rb') as stream:raw=stream.read(65537)
        io['decoded_read_bytes']+=len(raw)
        assert len(raw)==archive['decoded_bytes']<=65536 and json.loads(raw)==value
        rows.append(dict(label=label,outcome='roundtrip',artifact=archive,ledger=dict(io)))
        total.update(io)
    for label,value,remaining,error_type in (
        ('nan',dict(seconds=float('nan')),65536,ValueError),
        ('positive-infinity',dict(seconds=float('inf')),65536,ValueError),
        ('negative-infinity',dict(seconds=-float('inf')),65536,ValueError),
        ('oversized-bytes',dict(text='x'*128),16,packaging.AuditLimit)):
        io=Counter();path=PREPARATION/(label+'.json.gz')
        try:
            packaging.write_artifact(path,value,caps,io,remaining_bytes=remaining)
        except error_type as error:
            assert not path.exists()
            rows.append(dict(label=label,outcome='rejected_before_file',error=str(error),ledger=dict(io)))
            total.update(io)
        else:
            raise AssertionError('declared metadata rejection did not occur')
    assert len(rows)==6 and packaging_work(total)+packaging_work(preparation)<=10**12
    result=dict(schema='compact-feature-small-preparation-v1',sources=sources,
        producer_calls=0,arithmetic_reference_calls=0,all_passed=True,checks=rows,
        preparation=dict(preparation),ledger=dict(total),seconds=time.perf_counter()-started,
        limits=dict(raw_artifact_bytes=65536,json_objects=10000,per_artifact_selected_work=10**11,
            total_measured_selected_work=10**12,integer_bits=65536,decimal_digits=20000),
        closing_record_budget=dict(bytes=IO_CAPS['max_metadata_bytes'],selected_work=IO_CAPS['max_packaging_bit_work']),
        scope='Metadata-only preparation. The closing record is separately bounded and is not recursively included in its own ledger.')
    closing=Counter();write_metadata(PREPARATION/'result.json',result,closing)
    print(json.dumps(dict(result=packaging.binding(PREPARATION/'result.json',closing),
        closing_metadata_ledger=dict(closing),producer_calls=0,arithmetic_reference_calls=0)),flush=True)
    return result


def cli():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('prepare','declare','small'))
    parser.add_argument('--execute',action='store_true')
    args=parser.parse_args();preparation=Counter()
    if args.phase=='prepare':
        preparation_smoke();return
    if args.phase=='declare':
        declaration=declaration_design(preparation)
        write_metadata(DECLARATION,declaration,preparation)
        print(json.dumps(packaging.binding(DECLARATION,preparation)),flush=True)
        return
    if not args.execute:raise SystemExit('A reviewed frozen declaration and --execute are required')
    if DECLARATION.stat().st_size>IO_CAPS['max_metadata_bytes']:
        raise packaging.AuditLimit('max_metadata_bytes_declaration')
    raw=DECLARATION.read_bytes();preparation['declaration_read_bytes']+=len(raw)
    declaration=json.loads(raw)
    assert declaration==declaration_design(preparation)
    run(declaration,preparation)


def main():
    previous=sys.get_int_max_str_digits() if hasattr(sys,'get_int_max_str_digits') else None
    try:
        if previous is not None:sys.set_int_max_str_digits(20000)
        cli()
    finally:
        if previous is not None:sys.set_int_max_str_digits(previous)


if __name__=='__main__':main()
