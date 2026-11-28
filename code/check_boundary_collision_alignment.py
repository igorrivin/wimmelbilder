#!/usr/bin/env python3
"""Predeclared independent checks; importing this module executes no controls."""

import argparse
from collections import Counter
import gzip
import hashlib
import json
from math import gcd
from pathlib import Path
import random
import time

from boundary_collision_alignment import DEFAULT_CAPS, align_masks, rank_scale, unrank_scale
from carry_interval_counts import count_modular_progression

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'code/results'
DECL = RESULTS / 'boundary-collision-alignment-declaration.json'
SOURCES = ('code/boundary_collision_alignment.py', 'code/check_boundary_collision_alignment.py',
           'code/carry_interval_counts.py')
LARGE_RECIPES = ('three_odd', 'three_even_half', 'negative_three_odd', 'half_stabilizer',
                 'full', 'empty', 'complement_negative', 'complement_sign_stabilizer',
                 'unequal', 'touching_full')
CAP_CONTROLS = [(key, value) for key, values in (
    ('max_word_bits', (0, 1)), ('max_input_bits', (0, 1)),
    ('max_input_intervals', (0, 1)), ('max_terms', (0, 1, 4)),
    ('max_anchor_events', (0, 1)), ('max_candidates', (0, 1, 4)),
    ('max_output_leaves', (0, 1)), ('max_payload_bits', (0, 4096, 16384)),
    ('max_bit_work', (0, 1000, 10000, 100000))) for value in values]
ACCESS_CAPS = [('max_bit_work', 0), ('max_bit_work', 100),
               ('max_payload_bits', 0), ('max_output_leaves', 0)]
MALFORMED_ACCESS = ['negative_depth', 'huge_depth', 'unsorted_singletons', 'duplicate_singletons']


def digest(value, ledger=None):
    h, size = hashlib.sha256(), 0
    for fragment in json.JSONEncoder(sort_keys=True, separators=(',', ':')).iterencode(value):
        data = fragment.encode()
        h.update(data)
        size += len(data)
    if ledger is not None:
        ledger['hash_encoding_bytes'] += size
    return h.hexdigest()


def binding(path):
    path = Path(path)
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def declaration():
    return dict(schema='boundary-collision-alignment-declaration-v1',
        sources={name: binding(ROOT / name) for name in SOURCES}, caps=dict(DEFAULT_CAPS),
        small=dict(exhaustive_parameter_domains=[1, 2, 4, 8], all_unit_scales=True,
                   random_seed=20261129, random_cases=128, max_random_bits=8,
                   cap_controls=[list(x) for x in CAP_CONTROLS],
                   access_cap_controls=[list(x) for x in ACCESS_CAPS],
                   malformed_access_controls=MALFORMED_ACCESS),
        large=dict(word_bits=[2048, 4096], recipes=list(LARGE_RECIPES),
                   floor_bit_work_cap=10**16, literal_domain_enumeration=False),
        checker=dict(max_archive_raw_bytes=256000000, max_summary_bytes=128000000),
        access_order='increasing_scale', retries=0,
        policy='Run each declared case once. Preserve partial outcomes on any failure; no retry. '
               'Unexpected regular resource exits are failed controls, not zero answers. '
               'Small masks use literal maps; large proper candidates use independently metered floor sums. '
               'This is alignment acquisition, not a factor or inverse-rectangle evaluation.')


def load_declaration():
    value = json.loads(DECL.read_text())
    assert value == declaration(), 'declaration/source binding changed'
    return value


def normalize(raw):
    out = []
    for lo, hi in sorted(raw):
        if lo == hi:
            continue
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def boundary(mask, P):
    values = Counter()
    for lo, hi in mask:
        values[lo % P] += 1
        values[hi % P] -= 1
    return sorted((x, w) for x, w in values.items() if w)


def terms_reference(DA, DB, P):
    terms = []
    for point, w in DA:
        terms += [(-w, (2*point+1) % P, point), (w, (2*point+1) % P, (point+1) % P)]
    for point, w in DB:
        terms += [(w, 0, point), (-w, 2 % P, (point+1) % P)]
    return terms


def residues_reference(a, b, P):
    """Generic gcd congruence solve, independent of producer valuation branches."""
    d = gcd(a, P)
    if b % d:
        return []
    modulus = P // d
    if modulus == 1:
        base = 0
    else:
        base = (pow((a//d) % modulus, -1, modulus) * (b//d)) % modulus
    assert d <= 2, 'only anchored negative-term collisions are enumerated'
    return [base + j * modulus for j in range(d)]


def grouped(terms, u, P, ledger):
    sums = Counter()
    for w, a, b in terms:
        sums[(a*u+b) % P] += w
        ledger['independent_signed_term_evaluations'] += 1
    return len(sums), sum(v != 0 for v in sums.values())


def verify(bits, Araw, Braw, result, ledger):
    A, B, P = normalize(Araw), normalize(Braw), 1 << (bits-1)
    cert = result['certificate']
    for key, expected in [('incoming_indices', A), ('target_indices', B)]:
        if cert[key] is not None:
            assert [tuple(x) for x in cert[key]] == expected
    cards = [sum(hi-lo for lo, hi in X) for X in (A, B)]
    if cert['cardinalities'] is not None:
        assert cert['cardinalities'] == cards
    DA, DB = boundary(A, P), boundary(B, P)
    terms = terms_reference(DA, DB, P)
    if cert['boundaries'] is not None:
        assert [[tuple(x) for x in v] for v in cert['boundaries']] == [DA, DB]
    assert [tuple(x) for x in cert['terms']] == terms[:len(cert['terms'])]
    if cert['anchor'] is not None:
        assert cert['anchor'] == next(x for x, w in DB if w == 1)
    negative = [i for i, (w, a, b) in enumerate(terms) if w < 0]
    raw = []
    for index, event in enumerate(cert['anchor_events']):
        assert event['term'] == negative[index]
        w, slope, intercept = terms[event['term']]
        expected = residues_reference(slope, cert['anchor'] - intercept, P)
        assert event['residues'] == expected
        if not expected:
            assert event['kind'] == 'empty'
        elif len(expected) == P:
            assert event['kind'] == 'all'
        else:
            assert event['kind'] == 'ball'
            assert expected == [event['residue'] + (j << event['depth']) for j in range(len(expected))]
        raw += expected
        ledger['collision_events_replayed'] += 1
    unique = sorted(set(raw))
    assert cert['candidates'] == unique[:len(cert['candidates'])]
    decisions = []
    for pos, row in enumerate(cert['evaluations']):
        assert row['parameter'] == cert['candidates'][pos]
        groups, nonzero = grouped(terms, row['parameter'], P, ledger)
        assert (row['groups'], row['nonzero_groups'], row['accepted']) == (groups, nonzero, nonzero == 0)
        decisions.append(nonzero == 0)
    if result['status'] == 'resource_limit':
        for field in ('scale_count', 'accepted_leaves', 'representative_scale'):
            assert field not in result
        ledger['resource_prefixes_replayed'] += 1
        return
    assert result['status'] == 'complete'
    if cards[0] != cards[1]:
        assert result['scale_count'] == 0 and result['accepted_leaves'] == []
    elif cards[0] in (0, P):
        assert result['scale_count'] == P
        assert result['accepted_leaves'] == [dict(residue=0, depth=0, count=P, start_rank=0)]
    else:
        assert len(cert['anchor_events']) == len(negative)
        assert cert['candidates'] == unique
        assert len(decisions) == len(unique)
        assert len(raw) <= 2 * (len(A) + len(B))
        selected = [u for u, accept in zip(unique, decisions) if accept]
        expected = [dict(residue=u, depth=bits-1, count=1, start_rank=i) for i, u in enumerate(selected)]
        assert result['accepted_leaves'] == expected
        assert result['scale_count'] == len(selected)
        ledger['proper_complete_pools'] += 1
    count = result['scale_count']
    assert result['rank_order'] == 'increasing_scale'
    assert result['representative_scale'] == (2*result['accepted_leaves'][0]['residue']+1 if count else None)
    assert result['work']['domain_points_enumerated'] == 0
    ledger['complete_pools_replayed'] += 1


def mask_code(code, P):
    intervals, lo = [], None
    for j in range(P+1):
        member = j < P and (code >> j) & 1
        if member and lo is None:
            lo = j
        elif not member and lo is not None:
            intervals.append((lo, j))
            lo = None
    return intervals


def literal_scales(bits, A, B, ledger):
    P, M = 1 << (bits-1), 1 << bits
    aset = {x for lo, hi in A for x in range(lo, hi)}
    bset = {x for lo, hi in B for x in range(lo, hi)}
    answer = []
    for c in range(1, M, 2):
        image = {(c*x+(c-1)//2) % P for x in aset}
        ledger['literal_unit_maps'] += 1
        ledger['literal_point_images'] += len(aset)
        if image == bset:
            answer.append(c)
    return answer


def check_access(result, expected, ledger, all_units=False):
    for rank, value in enumerate(expected):
        u = unrank_scale(result, rank)
        r = rank_scale(result, value)
        ledger['access_calls'] += 2
        for row in (u, r):
            ledger['access_bit_work'] += row['work']['bit_work']
        assert u['status'] == r['status'] == 'complete'
        assert u['scale'] == value and r['member'] and r['rank'] == rank
    if all_units:
        expected_set = set(expected)
        for c in range(1, 1 << result['bits'], 2):
            r = rank_scale(result, c)
            ledger['access_calls'] += 1
            ledger['access_bit_work'] += r['work']['bit_work']
            assert r['status'] == 'complete' and r['member'] == (c in expected_set)


def preimage3(P, lo, hi):
    ceil = lambda a: -((-a)//3)
    return normalize([(max(0, ceil(q*P+lo-1)), min(P, ceil(q*P+hi-1)))
                      for q in range(3) if max(0, ceil(q*P+lo-1)) < min(P, ceil(q*P+hi-1))])


def large_case(bits, recipe):
    P, M = 1 << (bits-1), 1 << bits
    L = P//4+1
    if recipe == 'three_odd':
        return preimage3(P, 0, L), [(0, L)], [3]
    if recipe == 'three_even_half':
        return preimage3(P, 0, P//2), [(0, P//2)], sorted([3, P-3])
    if recipe == 'negative_three_odd':
        return preimage3(P, P-L, P), [(0, L)], [M-3]
    if recipe == 'half_stabilizer':
        return [(0, P//2)], [(0, P//2)], [1, P-1]
    if recipe == 'full':
        return [(0, P)], [(0, P)], 'all'
    if recipe == 'empty':
        return [], [], 'all'
    if recipe == 'complement_negative':
        return [(2, P)], [(1, 2), (3, P)], []
    if recipe == 'complement_sign_stabilizer':
        return [(1, P-1)], [(1, P-1)], [1, M-1]
    if recipe == 'unequal':
        return [(0, P//4)], [(0, L)], []
    if recipe == 'touching_full':
        return [(P//2, P), (0, P//4), (P//4, P//2), (0, 0)], [(0, P)], 'all'
    raise ValueError(recipe)


class AuditLimit(Exception):
    pass


class FloorLedger(dict):
    def __init__(self, cap):
        super().__init__()
        self.cap, self.total = cap, 0

    def __setitem__(self, key, value):
        if 'bit_work_proxy' in key:
            self.total += value - self.get(key, 0)
        super().__setitem__(key, value)
        if self.total > self.cap:
            raise AuditLimit('floor_bit_work_cap')


def floor_verify(bits, A, B, result, ledger):
    P, M = 1 << (bits-1), 1 << bits
    A, B = normalize(A), normalize(B)
    card = sum(hi-lo for lo, hi in A)
    if card != sum(hi-lo for lo, hi in B) or card in (0, P):
        return
    for row in result['certificate']['evaluations']:
        c = 2*row['parameter']+1
        signed = c if c < M//2 else c-M
        common = sum(count_modular_progression(P, signed, (signed-1)//2, lo, 1, hi-lo,
                                              target, work=ledger)
                     for lo, hi in A for target in B)
        assert row['accepted'] == (common == card)
        ledger['candidate_images_checked'] = ledger.get('candidate_images_checked', 0) + 1


def write_json(path, value, cap=128000000):
    if path.exists():
        raise FileExistsError(path)
    size = sum(len(fragment.encode()) for fragment in json.JSONEncoder(sort_keys=True, indent=2).iterencode(value))
    if size + 1 > cap:
        raise AuditLimit('summary_byte_cap')
    with path.open('w') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')


def run(phase, decl):
    destination = RESULTS / ('boundary-collision-alignment-' + phase + '.json')
    artifacts = RESULTS / ('boundary-collision-alignment-' + phase + '-artifacts.jsonl.gz')
    failure = RESULTS / ('boundary-collision-alignment-' + phase + '-failure.json')
    if any(p.exists() for p in (destination, artifacts, failure)):
        raise FileExistsError('declared destination already exists')
    started, ledger, work = time.perf_counter(), Counter(), Counter()
    summary = dict(schema='boundary-collision-alignment-controls-v1', phase=phase,
                   declaration=binding(DECL), sources=decl['sources'], outcomes=[], calls=0,
                   all_passed=False, retries=0)
    current = {}
    archive = gzip.open(artifacts, 'wt', compresslevel=6)

    def archive_emit(value):
        encoder = json.JSONEncoder(sort_keys=True, separators=(',', ':'))
        size = 1
        for fragment in encoder.iterencode(value):
            size += len(fragment.encode())
        ledger['archive_preflight_encoding_bytes'] += size
        if ledger['archive_raw_bytes'] + size > decl['checker']['max_archive_raw_bytes']:
            raise AuditLimit('archive_raw_byte_cap')
        for fragment in encoder.iterencode(value):
            archive.write(fragment)
        archive.write('\n')
        ledger['archive_raw_bytes'] += size
        ledger['archive_emission_encoding_bytes'] += size

    def one(label, bits, A, B, caps=None, cap_control=False, expected=None):
        nonlocal current
        current = dict(label=label, bits=bits, A=A, B=B, result=None)
        call_started = time.perf_counter()
        result = align_masks(bits, A, B, caps=caps or decl['caps'])
        producer_seconds = time.perf_counter() - call_started
        audit_started = time.perf_counter()
        current['result'] = result
        current['producer_seconds'] = producer_seconds
        summary['calls'] += 1
        work.update({key: value for key, value in result['work'].items()
                     if key not in ('payload_bits', 'peak_payload_bits')})
        summary['producer_peak_payload_bits'] = max(summary.get('producer_peak_payload_bits', 0),
                                                     result['work']['peak_payload_bits'])
        verify(bits, A, B, result, ledger)
        if not cap_control:
            assert result['status'] == 'complete', 'regular acquisition capped'
        if result['status'] == 'complete' and phase == 'small':
            literal = literal_scales(bits, normalize(A), normalize(B), ledger)
            assert result['scale_count'] == len(literal)
            check_access(result, literal, ledger, all_units=True)
        if result['status'] == 'complete' and phase == 'large':
            floor = FloorLedger(decl['large']['floor_bit_work_cap'])
            try:
                floor_verify(bits, A, B, result, floor)
            finally:
                current['floor_ledger'] = dict(floor)
                current['floor_bit_work'] = floor.total
                ledger['floor_bit_work'] += floor.total
                ledger['floor_candidate_images'] += floor.get('candidate_images_checked', 0)
            if expected == 'all':
                P = 1 << (bits-1)
                assert result['scale_count'] == P
                for rank in sorted({0, P//2, P-1}):
                    u, r = unrank_scale(result, rank), rank_scale(result, 2*rank+1)
                    ledger['access_calls'] += 2
                    ledger['access_bit_work'] += u['work']['bit_work'] + r['work']['bit_work']
                    assert u['status'] == r['status'] == 'complete'
                    assert u['scale'] == 2*rank+1 and r['rank'] == rank
            else:
                assert result['scale_count'] == len(expected)
                check_access(result, expected, ledger)
        outcome = dict(label=label, status=result['status'], reason=result['reason'], stage=result['stage'],
                       producer_seconds=producer_seconds,
                       audit_access_seconds=time.perf_counter()-audit_started,
                       bit_work=result['work']['bit_work'], peak_payload_bits=result['work']['peak_payload_bits'],
                       raw_candidates=result['work']['raw_candidates'], candidates=result['work']['candidates'],
                       input_sha256=digest([bits, A, B], ledger), result_sha256=digest(result, ledger))
        if result['status'] == 'complete':
            outcome['scale_count'] = result['scale_count']
        summary['outcomes'].append(outcome)
        # All large/named/cap transcripts; exhaustive masks bind deterministic recipes/results.
        if phase == 'large' or label[0] != 'exhaustive':
            archive_emit(current)
        return result

    try:
        if phase == 'small':
            for bits in range(1, 5):
                P = 1 << (bits-1)
                masks = [mask_code(code, P) for code in range(1 << P)]
                for a, A in enumerate(masks):
                    for b, B in enumerate(masks):
                        one(['exhaustive', bits, a, b], bits, A, B)
            for recipe in LARGE_RECIPES:
                A, B, expected = large_case(6, recipe)
                one(['named', recipe], 6, A, B)
            rng = random.Random(decl['small']['random_seed'])
            for i in range(decl['small']['random_cases']):
                bits = rng.randrange(2, decl['small']['max_random_bits']+1)
                P = 1 << (bits-1)
                masks = []
                for _ in range(2):
                    points = sorted(rng.randrange(P+1) for _ in range(2*rng.randrange(1, 6)))
                    masks.append([(points[j], points[j+1]) for j in range(0, len(points), 2)])
                one(['random', i], bits, *masks)
            A, B, _ = large_case(6, 'three_odd')
            for key, value in CAP_CONTROLS:
                caps = dict(decl['caps'], **{key: value})
                one(['cap', key, value], 6, A, B, caps=caps, cap_control=True)
            pool = one(['access_reference'], 6, A, B)
            for key, value in ACCESS_CAPS:
                for function, arg in ((rank_scale, 3), (unrank_scale, 0)):
                    r = function(pool, arg, caps={key: value})
                    ledger['access_cap_calls'] += 1
                    ledger['access_bit_work'] += r['work']['bit_work']
                    assert r['status'] == 'resource_limit'
                    assert 'rank' not in r and 'scale' not in r
                    archive_emit(dict(access=function.__name__, cap=[key, value], result=r))
            for name in MALFORMED_ACCESS:
                invalid = dict(pool)
                if name in ('negative_depth', 'huge_depth'):
                    invalid['accepted_leaves'] = [dict(residue=1, depth=-1 if name == 'negative_depth' else 1 << 1000,
                                                       count=1, start_rank=0)]
                    invalid['scale_count'] = 1
                else:
                    values = [3, 1] if name == 'unsorted_singletons' else [1, 1]
                    invalid['accepted_leaves'] = [dict(residue=x, depth=5, count=1, start_rank=i)
                                                   for i, x in enumerate(values)]
                    invalid['scale_count'] = 2
                for function, arg in ((rank_scale, 3), (unrank_scale, 0)):
                    ledger['malformed_access_calls'] += 1
                    try:
                        returned = function(invalid, arg)
                    except ValueError as error:
                        archive_emit(dict(malformed=name, access=function.__name__, error=str(error)))
                    else:
                        raise AssertionError(('malformed pool accepted', name, returned))
        else:
            for bits in decl['large']['word_bits']:
                for recipe in decl['large']['recipes']:
                    A, B, expected = large_case(bits, recipe)
                    one(['large', bits, recipe], bits, A, B, expected=expected)
        summary['all_passed'] = True
    except Exception as error:
        summary.update(error=repr(error), failed_case=current)
        write_json(failure, summary)
        raise
    finally:
        archive.close()
        summary.update(seconds=time.perf_counter()-started, ledger=dict(ledger),
                       producer_work_sums=dict(work), archive=binding(artifacts))
        if not destination.exists():
            write_json(destination, summary)
    print(json.dumps({k: summary[k] for k in ('phase', 'calls', 'all_passed', 'seconds')}), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=['declare', 'small', 'large'])
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    if args.phase == 'declare':
        write_json(DECL, declaration())
        print(json.dumps(binding(DECL)))
        return
    if not args.execute:
        raise SystemExit('execution requires the frozen declaration and --execute')
    decl = load_declaration()
    if args.phase == 'large':
        small = json.loads((RESULTS/'boundary-collision-alignment-small.json').read_text())
        assert small['all_passed'] and small['declaration'] == binding(DECL)
    run(args.phase, decl)


if __name__ == '__main__':
    main()
