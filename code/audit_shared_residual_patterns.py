#!/usr/bin/env python3
"""Read-only diagnosis of frozen residual descriptors; no inverse evaluation."""
import argparse
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]


def seal(path):
    path = path.resolve()
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest())


def overlap(a, b):
    i = j = 0
    while i < len(a) and j < len(b):
        if max(a[i][0], b[j][0]) < min(a[i][1], b[j][1]):
            return True
        if a[i][1] <= b[j][1]:
            i += 1
        else:
            j += 1
    return False


def outputs(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def inspect(entry, max_pairs):
    result, N = entry['result'], entry['N']
    assert result['status'] == 'complete'
    counts, examples = Counter(), {}
    groups = defaultdict(lambda: defaultdict(list))
    keys = defaultdict(list)
    nodes = result['certificate']['nodes']
    input_phases = Counter()
    for event in result['certificate']['events']:
        if event['kind'] != 'input':
            continue
        node = nodes[event['children'][0]]
        m = node['bits']
        if m == 1:
            phase = 0
        else:
            half_index = 1 << (m-2)
            A, B = node['incoming_indices'], node['target_indices']
            phase = ((bool(A) and A[0][0] >= half_index)
                     ^ (bool(B) and B[0][0] >= half_index))
        input_phases[str(int(phase))] += 1
    for node_id, item in zip(result['record_node_ids'], result['records']):
        m = item['bits']
        phase = item['N'] ^ (N % (1 << m))
        assert phase in (0, 1 << (m-1)), (entry['label'], node_id, phase)
        phase = int(phase != 0)
        for output in outputs(item['outputs']):
            groups[(output, m)][phase].append((node_id, item))
        mask_key = (m, tuple(map(tuple, item['incoming_indices'])),
                    tuple(map(tuple, item['target_indices'])))
        keys[mask_key].append((phase, node_id, item['outputs']))
    pair_count = 0
    for (output, m), phases in sorted(groups.items()):
        counts['output_width_groups'] += 1
        if 0 in phases and 1 in phases:
            counts['both_numerator_phases'] += 1
        else:
            counts['phase_' + str(next(iter(phases))) + '_only_groups'] += 1
        for left_id, left in phases.get(0, ()):
            for right_id, right in phases.get(1, ()):
                pair_count += 1
                if pair_count > max_pairs:
                    return dict(status='diagnostic_pair_cap', counts=dict(counts),
                                pair_tests=pair_count, examples=examples)
                counts['opposite_phase_pairs_same_output'] += 1
                same_a = left['incoming_indices'] == right['incoming_indices']
                same_b = left['target_indices'] == right['target_indices']
                hit_a = overlap(left['incoming_indices'], right['incoming_indices'])
                hit_b = overlap(left['target_indices'], right['target_indices'])
                counts['opposite_equal_source'] += same_a
                counts['opposite_equal_target'] += same_b
                label = 'opposite_overlap_both' if hit_a and hit_b else (
                    'opposite_disjoint_source' if not hit_a else 'opposite_disjoint_target')
                counts[label] += 1
                examples.setdefault(label, dict(output=output, bits=m,
                                                node_ids=[left_id, right_id],
                                                equal_source=same_a, equal_target=same_b))
        for phase, items in phases.items():
            for i, (left_id, left) in enumerate(items):
                for right_id, right in items[i+1:]:
                    pair_count += 1
                    if pair_count > max_pairs:
                        return dict(status='diagnostic_pair_cap', counts=dict(counts),
                                    pair_tests=pair_count, examples=examples)
                    counts['same_phase_pairs_same_output'] += 1
                    same_a = left['incoming_indices'] == right['incoming_indices']
                    same_b = left['target_indices'] == right['target_indices']
                    counts['same_phase_equal_source'] += same_a
                    counts['same_phase_equal_target'] += same_b
                    if same_a or same_b:
                        examples.setdefault('same_phase_equal_side',
                            dict(output=output, bits=m, phase=phase,
                                 node_ids=[left_id, right_id], equal_source=same_a,
                                 equal_target=same_b))
    for items in keys.values():
        for i, (phase, left_id, left_outputs) in enumerate(items):
            for other_phase, right_id, right_outputs in items[i+1:]:
                if phase != other_phase:
                    counts['opposite_exact_masks_any_outputs'] += 1
                    counts['opposite_exact_masks_common_output'] += bool(left_outputs & right_outputs)
    return dict(status='complete', counts=dict(counts), pair_tests=pair_count,
                input_whole_half_phase_counts=dict(input_phases), examples=examples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary', type=Path, default=ROOT/'code/results/shared-inverse-residuals-large-summary.json')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--max-pairs', type=int, default=1000000)
    args = parser.parse_args()
    if args.max_pairs < 0:
        raise ValueError('nonnegative diagnostic pair cap required')
    started = perf_counter()
    summary = json.loads(args.summary.read_text())
    cases = []
    for run in summary['runs']:
        path = ROOT/run['full_record']['path']
        assert seal(path) == {k:run['full_record'][k] for k in ('path', 'bytes', 'sha256')}
        packed = path.read_bytes()
        raw = gzip.decompress(packed)
        assert len(raw) == run['full_record']['uncompressed_bytes']
        assert hashlib.sha256(raw).hexdigest() == run['full_record']['uncompressed_sha256']
        entry = json.loads(raw)
        cases.append(dict(label=run['label'], full_record=run['full_record'],
                          diagnosis=inspect(entry, args.max_pairs)))
    result = dict(schema='shared-residual-pattern-audit-v1',
                  source=seal(Path(__file__)), summary=seal(args.summary),
                  max_pairs_per_case=args.max_pairs, cases=cases,
                  seconds=perf_counter()-started,
                  scope='Read-only exact descriptor/mask diagnosis; zero producer, inverse, root or residual-evaluation calls.')
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    for case in cases:
        print(json.dumps(dict(label=case['label'], **case['diagnosis'])), flush=True)


if __name__ == '__main__':
    main()
