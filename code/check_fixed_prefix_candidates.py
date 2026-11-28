#!/usr/bin/env python3
"""Separately verify every saved large fixed-prefix unranking candidate."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
INPUT=HERE/'results/carry-fixed-prefix-mask-checks.json'


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();raw=INPUT.read_bytes();saved=json.loads(raw);records=[]
    # The public follow-up rule is all saved outputs, in record order. No
    # factor value or success result is used to select a model or a rank.
    for model_index,record in enumerate(saved['large_records']):
        N=int(record['model']['N'])
        for sample in record['readouts']:
            a=sample['a'];quotient,remainder=divmod(N,a)
            success=1<a<N and remainder==0
            records.append(dict(model_index=model_index,input_bits=N.bit_length(),rank=sample['rank'],
                a=a,quotient=quotient,remainder=remainder,proper_divisor=success,
                division_bit_work_proxy=N.bit_length()*a.bit_length()))
    result=dict(schema='fixed-prefix-candidate-checks-v1',input_path=str(INPUT.relative_to(HERE.parent)),
        input_sha256=sha256(raw).hexdigest(),source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        policy='One divmod for every saved large unrank output; no retries, other ranks or enumeration of larger fibers.',
        records=records,checks=len(records),proper_divisors=sum(r['proper_divisor'] for r in records),
        scope='Separate candidate completion checks on prefix relaxations; no claim that sampled ranks exhaust a large fiber.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(checks=result['checks'],proper_divisors=result['proper_divisors'])))


if __name__=='__main__':main()
