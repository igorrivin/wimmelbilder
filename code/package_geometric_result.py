#!/usr/bin/env python3
"""Losslessly package the recorded geometric JSON; no numerical run occurs."""

import argparse
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--manifest', type=Path, required=True)
    args = parser.parse_args()
    if args.input.stat().st_size > 128*1024*1024:
        raise ValueError('packaging input exceeds 128 MiB')
    raw = args.input.read_bytes()
    data = json.loads(raw)
    assert data['schema'].startswith('geometric-quadratic-family')
    buffer = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=buffer, mtime=0) as stream:
        stream.write(raw)
    packed = buffer.getvalue()
    assert gzip.decompress(packed) == raw
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(packed)
    manifest = dict(schema='geometric-result-packaging-v1',
                    packaging_source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                    artifact=args.output.name, encoding='gzip of unchanged UTF-8 JSON',
                    compressed_bytes=len(packed), compressed_sha256=sha256(packed).hexdigest(),
                    uncompressed_bytes=len(raw), uncompressed_sha256=sha256(raw).hexdigest(),
                    producer_source_sha256=data['source_sha256'],
                    numerical_run=False)
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
    print(json.dumps(manifest, sort_keys=True))


if __name__ == '__main__':
    main()
