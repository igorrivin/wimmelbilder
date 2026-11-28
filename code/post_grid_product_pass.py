#!/usr/bin/env python3
"""One fixed batchwise product pass, followed by two exact XOR-mask passes.

Every supplied record belongs to exactly one consecutive 128-record batch.
The frozen normalizer is called once per batch, including batches following
a helper resource exit. A fatal OUTER cap may stop further attempts. No full
answer is returned if any batch or outer stage is incomplete.

Certificates are streamed as one JSONL byte stream through bounded gzip
chunks. Chunk boundaries may split a JSONL record. Recompression is exactly
one horizontal and one vertical grouping pass, never a normalization loop.
"""

import gzip
import hashlib
import json
from pathlib import Path
import sys

import shared_inverse_residuals as frozen


BATCH_SIZE = 128
RAW_CHUNK_BYTES = 32 * 1024 * 1024
JSON_DIGIT_LIMIT = 20000
FROZEN_NORMALIZER_SHA256 = '80723771a9d62943f2fec80c8da838f7e50b4b4da81803a46e4916ed2189c85a'
ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'bits', 'N', 'incoming_indices', 'target_indices', 'outputs'}
DEFAULT_OUTER_CAPS = {
    'max_word_bits': 8192,
    'max_input_bits': 8192,
    'max_outputs': 4096,
    'max_input_records': 500000,
    'max_input_intervals': 2000000,
    'max_retained_records': 500000,
    'max_recompression_endpoints': 8000000,
    'max_payload_bits': 268435456,
    'max_bit_work': 2000000000,
    'max_archive_bytes': 8000000000,
    'max_archive_chunks': 1024,
    'max_json_integer_digits': JSON_DIGIT_LIMIT,
}
DEFAULT_NORMALIZER_CAPS = dict(frozen.DEFAULT_CAPS,
                               max_input_records=BATCH_SIZE,
                               max_bit_work=100000000000)
DEFAULT_CAPS = {'outer': DEFAULT_OUTER_CAPS, 'normalizer': DEFAULT_NORMALIZER_CAPS}


class ResourceLimit(Exception):
    pass


def _caps(defaults, changes):
    result = dict(defaults)
    if changes is not None:
        if not isinstance(changes, dict) or set(changes) - set(result):
            raise ValueError('unknown cap keys')
        result.update(changes)
    if any(type(v) is not int or v < 0 for v in result.values()):
        raise ValueError('caps must be nonnegative integers')
    return result


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
                         input_records=0, input_intervals=0,
                         attempted_batches=0, complete_batches=0, capped_batches=0,
                         retained_from_complete_batches=0,
                         recompression_groups=0, recompression_endpoints=0,
                         recompression_zero_groups=0,
                         archive_raw_bytes=0, archive_compressed_bytes=0,
                         archive_lines=0, archive_chunks=0,
                         inverse_calls=0, root_calls=0, grid_calls=0)

    def charge(self, label, amount=1):
        assert type(amount) is int and amount >= 0
        self.work[label] = self.work.get(label, 0) + amount
        self.work['bit_work'] += amount
        if self.work['bit_work'] > self.caps['max_bit_work']:
            raise ResourceLimit('max_bit_work')

    def reserve(self, bits):
        if self.work['payload_bits'] + bits > self.caps['max_payload_bits']:
            raise ResourceLimit('max_payload_bits')
        self.charge('payload_acquisition_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])

    def release(self, bits):
        self.work['payload_bits'] -= bits
        assert self.work['payload_bits'] >= 0

    def integer(self, value, label):
        if type(value) is not int:
            raise ValueError(label + ' must be an integer')
        width = max(1, abs(value).bit_length())
        if width > self.caps['max_input_bits']:
            raise ResourceLimit('max_input_bits')
        self.charge('input_integer_bit_work', width)


def _encoder():
    return json.JSONEncoder(sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest_value(value, meter, encoding_passes=1):
    # Iterator stack has bounded structural depth; it never copies a large
    # container. Charge conservative decimal conversion before it occurs.
    stack=[iter((value,))]
    while stack:
        try:
            item=next(stack[-1])
        except StopIteration:
            stack.pop()
            continue
        if type(item) is int:
            width=max(1,abs(item).bit_length())
            if width*30103//100000+1 > meter.caps['max_json_integer_digits']:
                raise ResourceLimit('max_json_integer_digits')
            meter.charge('json_integer_conversion_bit_work',encoding_passes*width*width)
        elif isinstance(item,str):
            meter.charge('json_string_conversion_bit_work',encoding_passes*(48*len(item)+16))
        elif isinstance(item,dict):
            meter.charge('json_container_bit_work',32)
            stack.append(iter(item.items()))
        elif isinstance(item,(tuple,list)):
            meter.charge('json_container_bit_work',32)
            stack.append(iter(item))
        elif item is None or type(item) is bool:
            meter.charge('json_scalar_bit_work',16*encoding_passes)
        else:
            raise TypeError('unsupported archive value')
    digest, size = hashlib.sha256(), 0
    for text in _encoder().iterencode(value):
        block = text.encode('ascii')
        meter.charge('json_hash_bit_work', 16*len(block)+16)
        digest.update(block)
        size += len(block)
    return digest.hexdigest(), size


class HashSink:
    """Compression sink; costs are prepaid before emitting each complete line."""
    def __init__(self, stream, meter):
        self.stream, self.meter = stream, meter
        self.digest, self.size = hashlib.sha256(), 0

    def write(self, data):
        count = self.stream.write(data)
        assert count == len(data)
        self.digest.update(data)
        self.size += count
        self.meter.work['archive_compressed_bytes'] += count
        return count

    def flush(self):
        self.stream.flush()

    def tell(self):
        return self.size


class Archive:
    def __init__(self, directory, meter):
        self.directory, self.meter = directory, meter
        self.chunks, self.raw_size, self.lines = [], 0, 0
        self.digest = hashlib.sha256()
        self.stream = self.sink = self.zip = None
        self.chunk_size = 0
        self.chunk_digest = None
        self.chunk_start = 0
        directory.mkdir()

    def _open(self):
        index = len(self.chunks)
        self.filename = 'part-%06d.jsonl.gz' % index
        self.stream = (self.directory/self.filename).open('xb')
        self.sink = HashSink(self.stream, self.meter)
        self.zip = gzip.GzipFile(filename='', fileobj=self.sink, mode='wb', compresslevel=6, mtime=0)
        self.chunk_start, self.chunk_size = self.raw_size, 0
        self.chunk_digest = hashlib.sha256()
        self.meter.work['archive_chunks'] += 1

    def _close(self):
        if self.zip is None:
            return
        self.zip.close()
        self.stream.close()
        self.chunks.append(dict(file=self.filename, raw_offset=self.chunk_start,
                                raw_bytes=self.chunk_size, raw_sha256=self.chunk_digest.hexdigest(),
                                compressed_bytes=self.sink.size, sha256=self.sink.digest.hexdigest()))
        self.stream = self.sink = self.zip = None

    def _write(self, block):
        while block:
            if self.zip is None:
                self._open()
            take = min(len(block), RAW_CHUNK_BYTES-self.chunk_size)
            part, block = block[:take], block[take:]
            self.zip.write(part)
            self.chunk_digest.update(part)
            self.digest.update(part)
            self.chunk_size += take
            self.raw_size += take
            self.meter.work['archive_raw_bytes'] += take
            if self.chunk_size == RAW_CHUNK_BYTES:
                self._close()

    def emit(self, value):
        """Preflight the whole JSONL line before any of its bytes are written."""
        digest, encoded_size = digest_value(value, self.meter, encoding_passes=2)
        size = encoded_size+1
        if self.raw_size+size > self.meter.caps['max_archive_bytes']:
            raise ResourceLimit('max_archive_bytes')
        required_chunks = (self.raw_size+size+RAW_CHUNK_BYTES-1)//RAW_CHUNK_BYTES
        current_chunks = len(self.chunks)+(self.zip is not None)
        new_chunks = required_chunks-current_chunks
        if required_chunks > self.meter.caps['max_archive_chunks']:
            raise ResourceLimit('max_archive_chunks')
        # Manifest entries and fixed compression/encoding scratch are explicit.
        self.meter.reserve(4096*max(0,new_chunks))
        self.meter.charge('archive_write_bit_work', 64*(size+128*(new_chunks+1)))
        start, checked = self.raw_size, hashlib.sha256()
        for text in _encoder().iterencode(value):
            block = text.encode('ascii')
            checked.update(block)
            self._write(block)
        assert checked.hexdigest() == digest
        self._write(b'\n')
        self.lines += 1
        self.meter.work['archive_lines'] += 1
        return dict(line=self.lines-1, raw_offset=start, raw_bytes=size,
                    value_sha256=digest)

    def finish(self):
        self._close()
        try:
            directory = str(self.directory.relative_to(ROOT))
        except ValueError:
            directory = str(self.directory)
        return dict(directory=directory, raw_chunk_bytes=RAW_CHUNK_BYTES,
                    chunks=self.chunks, raw_bytes=self.raw_size, lines=self.lines,
                    raw_sha256=self.digest.hexdigest(),
                    concatenation='Decompress chunks in manifest order, concatenate bytes, then parse JSONL.')


def _record_bits(record, output_count):
    pieces = len(record['incoming_indices'])+len(record['target_indices'])
    return (2*pieces+1)*(record['bits']+1)+output_count+1024


class ProductPass:
    def __init__(self, records, output_count, archive_dir, caps):
        if caps is None:
            caps = {}
        if not isinstance(caps, dict) or set(caps)-{'outer','normalizer'}:
            raise ValueError('caps must contain only outer/normalizer overrides')
        self.outer = _caps(DEFAULT_OUTER_CAPS,caps.get('outer'))
        self.normalizer = _caps(DEFAULT_NORMALIZER_CAPS,caps.get('normalizer'))
        if self.outer['max_json_integer_digits'] > JSON_DIGIT_LIMIT:
            raise ValueError('JSON integer digit cap exceeds supported bounded policy')
        if self.outer['max_word_bits'] > 8192 or self.outer['max_input_bits'] > 8192:
            raise ValueError('this archive prototype supports word/input caps up to 8192 bits')
        self.meter = Meter(self.outer)
        self.inputs, self.q = records, output_count
        self.directory = Path(archive_dir).resolve()
        self.archive = None
        self.batches, self.stages = [], {}
        self.normalizer_sum, self.normalizer_peaks = {}, {}
        self.post, self.post_payload = [], 0
        self.constant, self.all_batches_complete = 0, True
        self.pending_batch = None
        self.stage, self.current = 'preflight', None
        self.processed_inputs = 0
        self.input_digest = None
        self.total_batches = 0

    def validate(self):
        if self.directory.exists():
            raise FileExistsError(self.directory)
        meter=self.meter
        if not isinstance(self.inputs,(tuple,list)):
            raise ValueError('finite record sequence required')
        self.total_batches=(len(self.inputs)+BATCH_SIZE-1)//BATCH_SIZE
        meter.integer(self.q,'output_count')
        if self.q<0:
            raise ValueError('nonnegative output_count required')
        if self.q>self.outer['max_outputs']:
            raise ResourceLimit('max_outputs')
        if len(self.inputs)>self.outer['max_input_records']:
            raise ResourceLimit('max_input_records')
        # Fixed encoding/compression scratch, not a copy of the caller's inputs.
        meter.reserve(8388608)
        self.stage='input_validation'
        for i,record in enumerate(self.inputs):
            self.current=dict(kind='input',input_index=i)
            meter.charge('input_record_work')
            if not isinstance(record,dict) or len(record)!=5 or set(record)!=FIELDS:
                raise ValueError('exact five-field records required')
            bits,N,outputs=record['bits'],record['N'],record['outputs']
            for value,label in ((bits,'bits'),(N,'N'),(outputs,'outputs')):
                meter.integer(value,label)
            if bits<1 or N%2!=1 or outputs<=0 or outputs.bit_length()>self.q:
                raise ValueError('invalid record width, numerator or output vector')
            if bits>self.outer['max_word_bits']:
                raise ResourceLimit('max_word_bits')
            for name in ('incoming_indices','target_indices'):
                mask=record[name]
                if not isinstance(mask,(tuple,list)):
                    raise ValueError('interval sequence required')
                if meter.work['input_intervals']+len(mask)>self.outer['max_input_intervals']:
                    raise ResourceLimit('max_input_intervals')
                previous=-1
                for pair in mask:
                    if not isinstance(pair,(tuple,list)) or len(pair)!=2:
                        raise ValueError('two endpoints required')
                    lo,hi=pair
                    meter.integer(lo,'endpoint');meter.integer(hi,'endpoint')
                    meter.charge('input_mask_bit_work',4*(bits+1))
                    # bit_length avoids allocating an uncharged modulus word.
                    within=(hi>0 and (hi-1).bit_length()<=bits-1)
                    if not(0<=lo<hi and within and previous<lo):
                        raise ValueError('canonical odd-index mask required')
                    previous=hi
                    meter.work['input_intervals']+=1
            meter.work['input_records']+=1
            self.processed_inputs+=1
        self.current=dict(kind='input_digest')
        self.input_digest,self.input_json_bytes=digest_value(self.inputs,meter)
        self.current=dict(kind='source_binding')
        source_path=Path(frozen.__file__).resolve()
        source_size=source_path.stat().st_size
        meter.charge('source_binding_bit_work',16*source_size)
        source_hash=hashlib.sha256()
        with source_path.open('rb') as stream:
            for block in iter(lambda:stream.read(65536),b''):
                source_hash.update(block)
        source_digest=source_hash.hexdigest()
        if source_digest!=FROZEN_NORMALIZER_SHA256:
            raise ValueError('frozen normalizer source binding changed')
        self.archive=Archive(self.directory,meter)
        self.archive.emit(dict(kind='header',schema='post-grid-product-pass-v1',
            input_records=len(self.inputs),output_count=self.q,input_sha256=self.input_digest,
            batch_size=BATCH_SIZE,total_batches=self.total_batches,
            normalizer_sha256=source_digest,outer_caps=self.outer,normalizer_caps=self.normalizer,
            external_scope='Caller retains original grid/source constants and root obligations.'))

    def batch_work(self,work):
        # Record all paid helper counters BEFORE an outer charge can stop us.
        for key,value in work.items():
            self.normalizer_sum[key]=self.normalizer_sum.get(key,0)+value
            if key.startswith(('max_','peak_')) or key=='payload_bits':
                self.normalizer_peaks[key]=max(self.normalizer_peaks.get(key,0),value)
        self.meter.charge('batch_ledger_bit_work',
                          sum(max(1,x.bit_length()) for x in work.values())+64*len(work))

    def retain(self,records):
        if len(self.post)+len(records)>self.outer['max_retained_records']:
            raise ResourceLimit('max_retained_records')
        for record in records:
            payload=_record_bits(record,self.q)
            self.meter.reserve(payload)
            self.post_payload+=payload
            self.post.append(record)

    def batches_once(self):
        self.stage='batch_normalization'
        for batch_id,start in enumerate(range(0,len(self.inputs),BATCH_SIZE)):
            end=min(start+BATCH_SIZE,len(self.inputs))
            self.current=dict(kind='batch',batch=batch_id,start=start,end=end,operation='input_slice')
            scratch=64*(end-start)+256
            self.meter.reserve(scratch)
            batch=self.inputs[start:end]
            input_digest,_=digest_value(batch,self.meter)
            self.current['operation']='normalizer_call'
            self.meter.charge('batch_call_work',1)
            self.meter.work['attempted_batches']+=1
            result=frozen.normalize_residuals(batch,self.q,caps=self.normalizer)
            self.pending_batch=dict(kind='batch',batch=batch_id,start=start,end=end,
                                    input_sha256=input_digest,result=result)
            complete=result['status']=='complete'
            assert complete or result['status']=='resource_limit'
            if complete:
                self.meter.work['complete_batches']+=1
                self.meter.work['retained_from_complete_batches']+=len(result['records'])
            else:
                self.meter.work['capped_batches']+=1
                self.all_batches_complete=False
                self.post.clear()
                self.meter.release(self.post_payload)
                self.post_payload=0
            self.batch_work(result['work'])
            self.current['operation']='archive_batch'
            self.meter.reserve(1024)
            locator=self.archive.emit(self.pending_batch)
            self.batches.append(dict(batch=batch_id,start=start,end=end,status=result['status'],
                                     archive=locator,bit_work=result['work']['bit_work'],
                                     reason=result.get('reason')))
            self.pending_batch=None
            if complete and self.all_batches_complete:
                self.current['operation']='retain_batch_records'
                self.retain(result['records'])
                self.constant^=result['constant_outputs']
            del result,batch
            self.meter.release(scratch)

    def stage_digest(self,name,records):
        self.current=dict(kind='stage_digest',name=name,records=len(records))
        digest,size=digest_value(records,self.meter)
        info=dict(records=len(records),sha256=digest,json_bytes=size)
        self.archive.emit(dict(kind='stage_end',stage=name,**info))
        self.stages[name]=info

    def recompress(self,source,pass_id):
        fixed='incoming_indices' if pass_id==1 else 'target_indices'
        varied='target_indices' if pass_id==1 else 'incoming_indices'
        self.stage='recompression_%d'%pass_id
        self.current=dict(kind='recompression',pass_id=pass_id,operation='keys')
        keyed,key_payload,max_key_bits=[],0,1
        for index,record in enumerate(source):
            key_bits=(2*len(record[fixed])+1)*(record['bits']+1)+self.q+128
            self.meter.reserve(key_bits+128)
            key_payload+=key_bits+128
            self.meter.charge('recompression_key_bit_work',key_bits)
            key=(record['bits'],record['N'],record['outputs'],tuple(map(tuple,record[fixed])))
            keyed.append((key,index))
            max_key_bits=max(max_key_bits,key_bits)
        n=len(keyed)
        self.current['operation']='sort_keys'
        sorting_payload=64*n+128
        self.meter.reserve(sorting_payload)
        self.meter.charge('recompression_sort_bit_work',
                          n*max(1,n.bit_length())*(max_key_bits+max(1,n.bit_length())))
        keyed.sort()
        self.meter.release(sorting_payload)
        output,output_payload,start,group_id=[],0,0,0
        while start<n:
            key=keyed[start][0]
            end=start+1
            while end<n:
                self.meter.charge('recompression_group_key_work',max_key_bits)
                if keyed[end][0]!=key:
                    break
                end+=1
            self.current=dict(kind='recompression',pass_id=pass_id,group=group_id,
                              start=start,end=end,operation='endpoints')
            bits,N,coefficient,fixed_mask=key
            self.meter.charge('recompression_group_scan_work',(end-start)*(bits+self.q+64))
            endpoint_count=sum(2*len(source[keyed[j][1]][varied]) for j in range(start,end))
            if self.meter.work['recompression_endpoints']+endpoint_count>self.outer['max_recompression_endpoints']:
                raise ResourceLimit('max_recompression_endpoints')
            scratch=2*endpoint_count*(bits+65)+(end-start)*128+512
            self.meter.reserve(scratch)
            ids=[keyed[j][1] for j in range(start,end)]
            endpoints=[x for index in ids for pair in source[index][varied] for x in pair]
            self.meter.work['recompression_endpoints']+=endpoint_count
            self.meter.charge('recompression_endpoint_sort_work',
                              endpoint_count*max(1,endpoint_count.bit_length())*(bits+1))
            endpoints.sort()
            mask,active,left=[],False,None
            j=0
            while j<endpoint_count:
                x=endpoints[j]; parity=0
                while j<endpoint_count and endpoints[j]==x:
                    self.meter.charge('recompression_endpoint_sweep_work',bits+1)
                    parity^=1;j+=1
                if parity:
                    if active: mask.append((left,x))
                    else: left=x
                    active=not active
            assert not active
            result=None;output_id=None
            if mask:
                if len(output)>=self.outer['max_retained_records']:
                    raise ResourceLimit('max_retained_records')
                result=dict(bits=bits,N=N,outputs=coefficient)
                result[fixed]=fixed_mask;result[varied]=tuple(mask)
                payload=_record_bits(result,self.q)
                self.meter.reserve(payload);output_payload+=payload
                output_id=len(output);output.append(result)
            else:
                self.meter.work['recompression_zero_groups']+=1
            self.current['operation']='archive_group'
            self.archive.emit(dict(kind='recompression_group',pass_id=pass_id,group=group_id,
                                   fixed_axis=fixed,input_ids=ids,output_id=output_id,record=result))
            self.meter.work['recompression_groups']+=1
            del endpoints,ids,mask,result
            self.meter.release(scratch)
            start=end;group_id+=1
        del keyed
        self.meter.release(key_payload)
        return output,output_payload

    def result(self,status,reason=None,archive=None):
        value=dict(status=status,reason=reason,stage=self.stage,active_event=self.current,
            batch_size=BATCH_SIZE,total_batches=self.total_batches,
            attempted_batches=self.meter.work['attempted_batches'],
            unattempted_batch_range=[self.meter.work['attempted_batches'],self.total_batches],
            batches=self.batches,stages=self.stages,archive=archive,
            processed_input_records=self.processed_inputs,input_sha256=self.input_digest,
            outer_caps=self.outer,normalizer_caps=self.normalizer,
            outer_work=self.meter.work,normalizer_summed_counters=self.normalizer_sum,
            normalizer_peak_counters=self.normalizer_peaks,
            total_charged_bit_work=self.meter.work['bit_work']+self.normalizer_sum.get('bit_work',0),
            counter_scope='Helper counters sum all attempted calls; maxima are additionally reported separately. Outer and per-batch budgets are distinct.',
            scope='One batchwise normalization plus two fixed exact mask passes; no terminal inverse/root evaluation.')
        if status=='complete':
            value.update(records=self.post,constant_outputs=self.constant)
        elif self.pending_batch is not None:
            value['pending_batch']=self.pending_batch
        return value

    def run(self):
        try:
            self.validate()
            self.batches_once()
            if not self.all_batches_complete:
                self.stage='batches_complete'
                self.current=None
                self.archive.emit(dict(kind='footer',status='resource_limit',reason='batch_resource_limit',
                    attempted_batches=self.meter.work['attempted_batches'],stages=self.stages))
                return self.result('resource_limit','batch_resource_limit',self.archive.finish())
            self.stage_digest('post',self.post)
            for pass_id,name in ((1,'horizontal'),(2,'recompressed')):
                output,payload=self.recompress(self.post,pass_id)
                old_payload=self.post_payload
                self.post=output;self.post_payload=payload
                self.meter.release(old_payload)
                self.stage_digest(name,self.post)
            self.stage='output_materialization'
            self.current=dict(kind='output_materialization',records=len(self.post))
            self.meter.charge('output_reference_bit_work',64*len(self.post)+self.q+256)
            self.archive.emit(dict(kind='footer',status='complete',constant_outputs=self.constant,
                                   attempted_batches=self.meter.work['attempted_batches'],stages=self.stages))
            self.stage='complete';self.current=None
            return self.result('complete',archive=self.archive.finish())
        except ResourceLimit as error:
            archive=self.archive.finish() if self.archive is not None else None
            return self.result('resource_limit',str(error),archive)


def post_grid_product_pass(records,output_count,archive_dir,caps=None):
    """Run the fixed pass once; archive_dir must not already exist.

    A helper cap does not prevent later batch calls, but suppresses the whole
    answer and both recompression passes. A fatal outer cap can leave later
    batches unattempted; the returned range and any pending batch are explicit.
    Caller-owned source/grid constants and root obligations are not accepted
    or altered. Every complete returned expression uses the original outputs.
    """
    processor=ProductPass(records,output_count,archive_dir,caps)
    # Python3.11+ otherwise rejects legal8192-bit-word product certificates.
    # Keep a bounded policy and restore the caller's process setting. Archive
    # readers must use the same bounded limit when decoding helper products.
    previous=sys.get_int_max_str_digits() if hasattr(sys,'get_int_max_str_digits') else None
    changed=previous is not None and previous!=0 and previous<JSON_DIGIT_LIMIT
    if changed:
        sys.set_int_max_str_digits(JSON_DIGIT_LIMIT)
    try:
        return processor.run()
    finally:
        if changed:
            sys.set_int_max_str_digits(previous)
