#!/usr/bin/env python3
"""Separately declared exact output audit of one saved completed GF result.

Never calls a producer. The old capped full-transcript replay remains capped;
this checks final values using the independent analytic references only.
"""

import argparse
from collections import Counter
import gzip
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import check_compact_mask_evaluator as reference
import check_cell_union_alignment_v2 as packaging


ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'code/results'
DECLARATION=RESULTS/'compact-mask-output-audit-declaration.json'
PROGRESS=RESULTS/'compact-mask-output-audit-progress.json'
SUMMARY=RESULTS/'compact-mask-output-audit-2048.json'
FAILURE=RESULTS/'compact-mask-output-audit-failure.json'
INHERITED=dict(
    declaration=dict(path='code/results/compact-mask-evaluator-declaration.json',
        sha256='b64bd3bcebd7f9cd9daf8cb23cc6dd373c28d236f955958a0474b9fca93d3e18',bytes=1124579),
    failure=dict(path='code/results/compact-mask-evaluator-large-artifacts/failure-0000.json',
        sha256='5f4eeb8ac775e6729b51d6e3e62c6deb1a740bebc7f8c8bc05feb1bb4df17b2e',bytes=29078),
    artifact=dict(path='code/results/compact-mask-evaluator-large-artifacts/failure-0000.json.gz',
        sha256='1e9dd93f8a1c483a55696e2c450652c957d8f5e567e0912771b6161544873264',bytes=56087,
        decoded_bytes=317712,decoded_sha256='aadb99536f85c16edcd9f01fa0a6029204401cbe0cad78d1f7cd6924b2feb67e'))
SOURCES=('check_compact_mask_outputs.py','check_compact_mask_evaluator.py',
    'check_cell_union_alignment_v2.py','compact_mask_evaluator.py')
EXPECTED_HELPERS={'check_compact_mask_evaluator.py':'72820bcaeaf77041340a022655056c806143a86042fa892670737f1871a8daf4',
    'check_cell_union_alignment_v2.py':'12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458',
    'compact_mask_evaluator.py':'4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'}
SPECIFICATIONS=('compact-mask-output-audit-plan.md','compact-mask-checker-plan.md',
    'compact-mask-evaluator-plan.md','compact-mask-evaluator-implementation.md',
    'explicit-binary-field-polynomials.md','modular-mask-generating-functions.md')
REFERENCE_CAPS=dict(reference.AUDIT_CAPS,max_field_degree=4096,max_literal_iterations=0)
IO_CAPS=dict(max_compressed_input_bytes=1048576,max_decoded_input_bytes=2097152,
    max_input_integer_bits=8192,max_output_bytes=4194304,max_failure_bytes=4194304,
    max_bind_file_bytes=2097152,chunk_bytes=65536)
JSON_CAPS=dict(reference.AUDIT_CAPS,max_metadata_bytes=IO_CAPS['max_output_bytes'])
POLICY=dict(producer_calls=0,retries=0,
    method='Exact final analytic values and shared field construction; no full rational/jet-array replay.',
    old_audit_status='resource_limit/max_reference_operations',
    unattempted_producer_batch='large-k4096',
    failure='Stop; preserve completed value-comparison prefix and all work; no automatic continuation.')


def bound(path,audit=None,*,max_bytes=None,io=None):
    path=Path(path);size=path.stat().st_size
    limit=IO_CAPS['max_bind_file_bytes'] if max_bytes is None else max_bytes
    if size>limit:raise reference.AuditLimit('max_bind_file_bytes')
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        while block:=stream.read(IO_CAPS['chunk_bytes']):
            if audit is not None:audit.charge('input_hash_bytes',count=len(block),bit_cost=8)
            if io is not None:io['locator_hash_bytes']+=len(block)
            digest.update(block)
    return dict(path=str(path.relative_to(ROOT)),bytes=size,sha256=digest.hexdigest())


def verify_bound(item,audit=None):
    assert bound(ROOT/item['path'],audit)=={key:item[key] for key in ('path','bytes','sha256')}


def read_plain_metadata(item):
    """Declaration preparation only: fixed hash-bound bounded metadata."""
    verify_bound(item)
    if item['bytes']>IO_CAPS['max_decoded_input_bytes']:
        raise reference.AuditLimit('max_decoded_input_bytes')
    return json.loads((ROOT/item['path']).read_text())


def decode(raw,audit):
    audit.charge('input_json_scan_bytes',count=len(raw),bit_cost=64)
    def integer(token):
        # A loose digit guard is checked before decimal conversion; the exact
        # bit guard follows. Both positive and signed tokens are supported.
        if len(token)>IO_CAPS['max_input_integer_bits']//3+3:
            raise reference.AuditLimit('max_input_integer_digits')
        audit.charge('input_integer_conversion',bit_cost=64*len(token)**2+256)
        value=int(token)
        if value.bit_length()>IO_CAPS['max_input_integer_bits']:
            raise reference.AuditLimit('max_input_integer_bits')
        return value
    def finite_float(token):
        if len(token)>128:raise reference.AuditLimit('max_input_float_token')
        audit.charge('input_float_conversion',bit_cost=2*64*64+256)
        value=float(token)
        if not math.isfinite(value):raise ValueError('nonfinite metadata float')
        return value
    def no_constant(token):
        raise ValueError('nonfinite metadata constant: '+token[:64])
    return json.loads(raw,parse_int=integer,parse_float=finite_float,parse_constant=no_constant)


def read_charged(item,audit,*,compressed=False):
    verify_bound(item,audit)
    size=item['decoded_bytes'] if compressed else item['bytes']
    if size>IO_CAPS['max_decoded_input_bytes']:
        raise reference.AuditLimit('max_decoded_input_bytes')
    if compressed and item['bytes']>IO_CAPS['max_compressed_input_bytes']:
        raise reference.AuditLimit('max_compressed_input_bytes')
    # Includes chunks plus joined text, parsed scalar/container allowance,
    # input buffers and fixed hash/decompressor scratch; not Python RSS.
    audit.reserve(64*size+8*item['bytes']+16*1048576)
    digest=hashlib.sha256();chunks=[];total=0
    opener=gzip.open if compressed else open
    with opener(ROOT/item['path'],'rb') as stream:
        while block:=stream.read(min(IO_CAPS['chunk_bytes'],size-total+1)):
            total+=len(block)
            audit.charge('input_decode_bytes',count=len(block),bit_cost=64 if compressed else 8)
            if total>size:raise reference.AuditLimit('bound_decoded_bytes')
            digest.update(block);chunks.append(block)
    assert total==size
    if compressed:assert digest.hexdigest()==item['decoded_sha256']
    return decode(b''.join(chunks),audit)


def write_metadata(path,value,ledger,*,replace=False,failure=False):
    path=Path(path)
    limit=IO_CAPS['max_failure_bytes'] if failure else IO_CAPS['max_output_bytes']
    encoder,size=packaging.measure_json(value,JSON_CAPS,ledger,limit-1)
    pending=path.with_suffix(path.suffix+'.pending') if replace else path
    with pending.open('xb') as stream:
        for token in encoder.iterencode(value):
            block=token.encode('ascii')
            ledger['metadata_emission_attempt_bytes']+=len(block)
            stream.write(block)
            ledger['metadata_emitted_bytes']+=len(block)
        ledger['metadata_emission_attempt_bytes']+=1
        stream.write(b'\n');ledger['metadata_emitted_bytes']+=1
    if replace:pending.replace(path)
    ledger['metadata_completed_bytes']+=size+1


def design():
    for name,digest in EXPECTED_HELPERS.items():assert bound(ROOT/'code'/name)['sha256']==digest
    for item in INHERITED.values():verify_bound(item)
    original=read_plain_metadata(INHERITED['declaration'])
    assert original['sources']['check_compact_mask_evaluator.py']['sha256']==EXPECTED_HELPERS['check_compact_mask_evaluator.py']
    case=original['large_batches'][0]
    assert case['label']=='large-k2048' and case['modular_precision']==2048
    assert case['required_degree']==2176 and len(case['requests'])==12
    assert case['oracle']=='analytic' and len(case['recipes'])==12
    return dict(schema='compact-mask-output-audit-declaration-v1',
        sources={name:bound(ROOT/'code'/name) for name in SOURCES},
        specifications={name:bound(ROOT/'notes'/name) for name in SPECIFICATIONS},
        inherited=INHERITED,case=case,reference_caps=REFERENCE_CAPS,io_caps=IO_CAPS,
        json_caps=JSON_CAPS,policy=POLICY)


def run():
    if any(path.exists() for path in (PROGRESS,SUMMARY,FAILURE,PROGRESS.with_suffix('.json.pending'))):
        raise FileExistsError('new output-audit destinations required')
    audit=reference.Audit(REFERENCE_CAPS);io=Counter()
    started=time.perf_counter();stage='input_bindings';pending=None
    result=dict(schema='compact-mask-output-audit-v1',status='running',producer_calls=0,
        declaration=None,inherited=INHERITED,policy=POLICY,
        comparisons=[],audit={},packaging={},all_values_verified=False)
    try:
        result['declaration']=bound(DECLARATION,audit)
        declaration=read_charged(result['declaration'],audit)
        assert declaration['schema']=='compact-mask-output-audit-declaration-v1'
        assert declaration['reference_caps']==REFERENCE_CAPS and declaration['io_caps']==IO_CAPS
        assert declaration['json_caps']==JSON_CAPS and declaration['inherited']==INHERITED
        assert declaration['policy']==POLICY
        assert set(declaration['sources'])==set(SOURCES)
        assert set(declaration['specifications'])==set(SPECIFICATIONS)
        for name,item in declaration['sources'].items():
            assert item['path']=='code/'+name
            if name in EXPECTED_HELPERS:assert item['sha256']==EXPECTED_HELPERS[name]
        for name,item in declaration['specifications'].items():assert item['path']=='notes/'+name
        result.update(sources=declaration['sources'],specifications=declaration['specifications'])
        for group in ('sources','specifications'):
            for item in declaration[group].values():verify_bound(item,audit)
        original=read_charged(INHERITED['declaration'],audit)
        old_failure=read_charged(INHERITED['failure'],audit)
        saved=read_charged(INHERITED['artifact'],audit,compressed=True)
        case=declaration['case'];producer=saved['result']
        assert saved['case']==case==original['large_batches'][0]
        assert case['label']=='large-k2048' and case['modular_precision']==2048
        assert case['required_degree']==2176 and case['oracle']=='analytic'
        assert len(case['requests'])==len(case['recipes'])==12
        assert old_failure['attempted_calls']==1 and old_failure['unattempted']==['large-k4096']
        assert old_failure['driver_stage']=='independent_replay'
        assert old_failure['error']=="AuditLimit('max_reference_operations')"
        assert producer['work']==old_failure['work']
        assert producer['schema']=='compact-mask-evaluator-v1' and producer['status']=='complete'
        assert producer['caps']==case['caps'] and producer['work']['completed_requests']==12
        assert [r['input'] for r in producer['certificate']['requests']]==case['requests']
        assert all(r['state']=='complete' for r in producer['certificate']['requests'])
        assert producer['values']==[r['value'] for r in producer['certificate']['requests']]
        assert len(producer['values'])==12
        result['retained_producer']=dict(status=producer['status'],work=producer['work'],
            old_audit=old_failure['audit'],old_attempt_seconds=old_failure['elapsed_seconds'])
        stage='field_construction'
        degree,polynomials=reference.q_polynomials(case['required_degree'],audit)
        field=producer['field']
        assert degree==4096 and field['degree']==degree and field['required_degree']==case['required_degree']
        assert field['modulus']==polynomials[-1]
        assert field['polynomials']==[dict(degree=2 << i,polynomial=p) for i,p in enumerate(polynomials)]
        result['field']=field
        independent=reference.ReferenceField(degree,polynomials[-1],audit,coefficient_lists=False)
        for index,(request,recipe,value) in enumerate(zip(case['requests'],case['recipes'],producer['values'])):
            stage='analytic_value';pending=dict(index=index,recipe=recipe,saved_value=value)
            before=dict(audit);stamp=time.perf_counter()
            expected=reference.analytic_value(request,recipe,independent)
            pending['expected_value']=expected
            assert expected==value,'independent final value differs'
            row=dict(pending,seconds=time.perf_counter()-stamp,
                audit_delta={key:amount-before.get(key,0) for key,amount in audit.items()})
            result['comparisons'].append(row);pending=None
            stage='progress_checkpoint'
            result.update(audit=dict(audit),packaging=dict(io),seconds=time.perf_counter()-started)
            write_metadata(PROGRESS,result,io,replace=True)
            print(json.dumps(dict(index=index,recipe=recipe,verified=True)),flush=True)
        stage='final_output'
        result.update(status='complete',all_values_verified=True,seconds=time.perf_counter()-started,
            audit=dict(audit),packaging=dict(io),unverified=[])
        write_metadata(SUMMARY,result,io)
        return result
    except Exception as error:
        failure=dict(schema='compact-mask-output-audit-failure-v1',status='incomplete',
            declaration=result['declaration'],inherited=INHERITED,producer_calls=0,
            stage=stage,error=repr(error)[:4096],pending=pending,
            comparisons=result['comparisons'],unverified=list(range(len(result['comparisons']),12)),
            audit=dict(audit),packaging=dict(io),seconds=time.perf_counter()-started,
            policy=POLICY,existing_metadata=[])
        for path in (PROGRESS,PROGRESS.with_suffix('.json.pending'),SUMMARY):
            if path.exists():
                try:
                    failure['existing_metadata'].append(bound(path,max_bytes=IO_CAPS['max_output_bytes'],io=io))
                except Exception as locator_error:
                    failure['existing_metadata'].append(dict(path=str(path.relative_to(ROOT)),error=repr(locator_error)[:1024]))
        failure['packaging']=dict(io)
        write_metadata(FAILURE,failure,Counter(),failure=True)
        raise


def cli():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('declare','verify'))
    parser.add_argument('--execute',action='store_true')
    args=parser.parse_args()
    if args.phase=='declare':
        write_metadata(DECLARATION,design(),Counter())
        print(json.dumps(bound(DECLARATION)),flush=True);return
    if not args.execute:raise SystemExit('Reviewed frozen declaration and --execute required')
    run()


def main():
    previous=sys.get_int_max_str_digits() if hasattr(sys,'get_int_max_str_digits') else None
    try:
        if previous is not None:sys.set_int_max_str_digits(20000)
        cli()
    finally:
        if previous is not None:sys.set_int_max_str_digits(previous)


if __name__=='__main__':main()
