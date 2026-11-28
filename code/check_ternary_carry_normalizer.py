#!/usr/bin/env python3
"""Declared ternary descriptor controls; no subject/reference call on import."""
import argparse
from collections import Counter
import json
from pathlib import Path
import time

import check_root_lift_packets as packaging
import ternary_carry_normalizer as subject


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
PREP = RESULTS/'ternary-carry-preparation.json'
DECL = RESULTS/'ternary-carry-declaration.json'
SOURCES = ('ternary_carry_normalizer.py', 'check_ternary_carry_normalizer.py',
           'check_root_lift_packets.py', 'root_lift_packets.py', 'inverse_involution_parity.py')
SPECS = ('ternary-carry-normalizer-plan.md', 'ternary-carry-controls-plan.md')
PROOF_SOURCE = ROOT/'formalization/Wimmelbilder/RepeatedTripleCarry.lean'
PROOF_SHA256 = '1218fc670e2143623bec3f81f632d212ee7b0503818b2c0d4826d403b0bf1f66'
FROZEN = {
    'ternary_carry_normalizer.py': '5d7e635a9820bbc33968768d39454b7ee4f4ee83301104eca93696911173a569',
    'check_root_lift_packets.py': '3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py': '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py': '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
}
COUNTS = dict(small_regular=120, invalid=10, active_caps=8, small_calls=138,
              large_calls=28, total_calls=166)
CAPS = dict(max_audit_operations=10000000, max_audit_bit_work=10**17,
            max_audit_payload_bits=64000000, max_summed_producer_bit_work=10**15,
            max_small_calls=138, max_large_calls=28, max_prior_summary_bytes=8388608)
POLICY = dict(retries=0, cap_raises=0, random_points=0,
              full_domain_enumeration_max_h=9, reference_path_depth_max=4095,
              large_prerequisite='all 138 declared small calls passed with bound archive',
              failure='retain acquired result and paid ledgers; stop unattempted suffix',
              scope='Partial affine carry operators, not factor-prefix readout')


class Audit(Counter):
    def __init__(self):
        super().__init__()
        self.active = None
        self.reference_prefix = []

    def charge(self, key, amount=1, unit=1):
        self[key] += amount
        self['operations'] += amount
        self['bit_work'] += amount*unit
        if self['operations'] > CAPS['max_audit_operations']:
            raise packaging.Limit('max_audit_operations')
        if self['bit_work'] > CAPS['max_audit_bit_work']:
            raise packaging.Limit('max_audit_bit_work')

    def reserve(self, bits):
        self['peak_reserved_bits'] = max(self['peak_reserved_bits'], bits)
        if bits > CAPS['max_audit_payload_bits']:
            raise packaging.Limit('max_audit_payload_bits')


def case(label, h, m, reflected=False, *, category='regular', override=None, **extra):
    return dict(label=label, h=h, m=m, reflected=reflected, category=category,
                caps=dict(subject.DEFAULT_CAPS, **(override or {})), **extra)


def recipes():
    small, large = [], []
    for h in range(2, 10):
        for m in range(h+2):
            for reflected in (False, True):
                small.append(case(f'h{h}-m{m}-r{int(reflected)}', h, m, reflected))
    invalid = [
        ('width-one', 1, 0, False), ('width-negative', -1, 0, False),
        ('width-overwide', 1 << 65, 0, False), ('depth-negative', 8, -1, False),
        ('width-boolean', True, 0, False), ('depth-boolean', 8, True, False),
        ('reflection-integer', 8, 1, 1), ('width-float', 8.0, 1, False),
        ('depth-string', 8, '1', False)]
    for label, h, m, reflected in invalid:
        small.append(case('invalid-'+label, h, m, reflected, category='invalid',
                          expected_status='invalid_input'))
    bad = case('invalid-unknown-cap', 8, 1, category='invalid',
               expected_status='raised', expected_exception='ValueError')
    bad['caps'] = {'unknown_cap': 1}
    small.append(bad)
    cap_rows = [
        ('width', 1, {'max_width': 1}, 'max_width', 'validation', (0, 0, 0)),
        ('depth-encoding', 0, {'max_exponent_input_bits': 0},
         'max_exponent_input_bits', 'validation', (0, 0, 0)),
        ('integer-zero', 1, {'max_integer_bits': 0},
         'max_integer_bits', 'early_nilpotence', (0, 0, 0)),
        ('payload-zero', 1, {'max_payload_bits': 0},
         'max_payload_bits', 'validation', (0, 0, 0)),
        ('work-zero', 1, {'max_bit_work': 0},
         'max_bit_work', 'validation', (0, 0, 0)),
        ('after-power', 1, {'max_integer_bits': 12},
         'max_integer_bits', 'power_acquisition', (1, 1, 0)),
        ('after-offset', 1, {'max_integer_bits': 21},
         'max_integer_bits', 'affine_descriptor', (1, 2, 1)),
        ('before-descriptor', 1, {'max_integer_bits': 23},
         'max_integer_bits', 'affine_descriptor', (1, 2, 4))]
    for label, m, override, cap, stage, counters in cap_rows:
        small.append(case('cap-'+label, 8, m, category='cap', override=override,
                          expected_status='resource_limit', expected_cap=cap,
                          expected_stage=stage, expected_counters=list(counters)))
    for h in (2048, 4096):
        for m in (0, 1, h//4, 5*h//8, 3*h//4, h, 1 << h):
            for reflected in (False, True):
                depth_label = 'huge' if m > h else str(m)
                large.append(case(f'h{h}-m{depth_label}-r{int(reflected)}',
                                  h, m, reflected, category='wide'))
    return dict(small=small, large=large)


def reference_scale(m, audit):
    """Repeated-times-three reference, independent of subject square-and-multiply."""
    a = 1
    audit.active = dict(stage='reference_power', exponent=m, completed_steps=0, value=a)
    for step in range(m):
        audit.charge('reference_power_steps', unit=64*(a.bit_length()+4)**2)
        a *= 3
        audit.active.update(completed_steps=step+1, value=a)
    return a


def reference_path(x, m, K, reflected, audit):
    h = K.bit_length()-1
    y, steps = x, 0
    audit.active = dict(stage='reference_path', source=x, depth=m, reflected=reflected,
                        completed_steps=0, residue=y)
    for _ in range(m):
        audit.charge('reference_orbit_steps', unit=128*(h+4)**2)
        quotient, remainder = divmod(3*y, K)
        steps += 1
        audit.active.update(completed_steps=steps, quotient=quotient, residue=remainder)
        if quotient % 2 == 0:
            return dict(accepted=False, output_index=None, steps=steps)
        y = remainder
    audit.charge('reference_endpoint', unit=64*(h+4))
    if reflected:
        y = K-y
    assert 0 < y < K and y % 2 == 1
    return dict(accepted=True, output_index=(y-1)//2, steps=steps)


def verify(case_data, result, audit, large=False):
    audit.active = dict(stage='case_validation', label=case_data['label'])
    audit.reference_prefix = []
    audit.charge('result_validation', unit=65536)
    if case_data['category'] == 'invalid':
        assert result['status'] == case_data['expected_status']
        if result['status'] == 'raised':
            assert result['exception'] == case_data['expected_exception']
            return dict(api_rejection=True)
        assert result['stage'] == 'validation'
        assert result['input'] is None
    else:
        assert result['status'] == case_data.get('expected_status', 'complete')
    if result['status'] != 'raised':
        assert result['schema'] == subject.SCHEMA and result['caps'] == case_data['caps']
        work = result['work']
        assert len(work) <= 16 and all(type(v) is int and v >= 0 for v in work.values())
        assert work['selected_bit_work'] <= result['caps']['max_bit_work']
        assert work['reserved_payload_bits'] <= result['caps']['max_payload_bits']
        assert work['source_points_enumerated'] == work['modular_orbit_steps'] == 0
    if result['status'] != 'complete':
        assert 'descriptor' not in result and 'zero' not in result
        if result['status'] == 'resource_limit':
            pending = result['pending_limit']
            assert pending['cap'] == case_data['expected_cap']
            assert pending['attempted'] > result['caps'][pending['cap']]
            assert result['stage'] == case_data['expected_stage']
            assert [work[k] for k in ('power_loop_iterations', 'integer_products',
                                      'integer_divisions')] == case_data['expected_counters']
        return dict(expected_nonanswer=True, stage=result['stage'])
    h, m, reflected = case_data['h'], case_data['m'], case_data['reflected']
    assert result['stage'] == 'complete' and result['pending_limit'] is None
    assert result['input'] == dict(h=h, m=m, reflected=reflected)
    audit.charge('reference_modulus_acquisition', unit=128*(h+1))
    K, H = 1 << h, 1 << (h-1)
    a, lower, upper = None, None, None
    if m >= h:
        assert result['zero'] is True and result['reason'] == 'm_ge_h'
        assert 'scale' not in result and 'descriptor' not in result
        assert work['power_loop_iterations'] == work['integer_products'] == work['integer_divisions'] == 0
    else:
        a = reference_scale(m, audit)
        audit.charge('reference_interval_division', unit=128*(h+a.bit_length()+4)**2)
        J = (H-1)//a
        lower, upper = (H-J)//2, (H+J+1)//2
        assert result['scale'] == a
        assert result['zero'] == (lower == upper)
        if result['zero']:
            assert 'descriptor' not in result
            assert result['reason'] == 'sharp_odd_source_threshold'
        else:
            desc = result['descriptor']
            assert set(desc) == {'h', 'source_lower', 'source_upper', 'multiplier', 'shift', 'source_count'}
            assert desc['h'] == h and (desc['source_lower'], desc['source_upper']) == (lower, upper)
            assert desc['source_count'] == upper-lower
            assert desc['multiplier'] == (-a if reflected else a)
            # Acquire the offset from an actual surviving modular path.
            anchor = reference_path(2*lower+1, m, K, reflected, audit)
            audit.reference_prefix.append(dict(kind='anchor', source_index=lower, **anchor))
            assert anchor['accepted']
            audit.charge('reference_anchor_shift', unit=128*(h+a.bit_length()+4)**2)
            assert desc['shift'] == anchor['output_index']-desc['multiplier']*lower
            # Check the source-offset metadata from the same path, undoing reflection.
            raw_output = H-1-anchor['output_index'] if reflected else anchor['output_index']
            assert result['source_offset'] == a*(2*lower+1)-(2*raw_output+1)
    if large and m >= h:
        audit.charge('proved_cutoff_cases')
        return dict(complete=True, early_zero=True, path_points=[],
                    reference_power_acquired=False, full_domain_enumerated=False)
    if large:
        audit.charge('selected_point_acquisition', unit=4096*(h+1))
        points = {0, 1, H//2-1, H//2, H-2, H-1}
        for endpoint in (lower, upper):
            for delta in (-1, 0, 1):
                u = endpoint+delta
                if 0 <= u < H:
                    points.add(u)
        indices = sorted(points)
    else:
        indices = range(H)
    audit.reserve(1048576+128*(h+16)*(len(indices)+1))
    checked, surviving = [], 0
    for u in indices:
        audit.charge('selected_points' if large else 'literal_sources', unit=64*(h+4))
        ref = reference_path(2*u+1, m, K, reflected, audit)
        audit.reference_prefix.append(dict(kind='point', source_index=u, **ref))
        accepted = not result['zero'] and result['descriptor']['source_lower'] <= u < result['descriptor']['source_upper']
        assert ref['accepted'] == accepted
        if accepted:
            audit.charge('descriptor_point_evaluation', unit=128*(h+(a or 1).bit_length()+4)**2)
            got = result['descriptor']['multiplier']*u+result['descriptor']['shift']
            assert got == ref['output_index'] and 0 <= got < H
            surviving += 1
        checked.append(dict(source_index=u, **ref))
    if not large:
        expected_count = 0 if result['zero'] else result['descriptor']['source_count']
        assert surviving == expected_count
        outputs = [p['output_index'] for p in checked if p['accepted']]
        audit.charge('literal_injectivity_sort', unit=128*(h+4)*(len(outputs)+1)**2)
        assert len(set(outputs)) == surviving
    return dict(complete=True, early_zero=(m >= h), path_points=checked,
                reference_power_acquired=(a is not None), full_domain_enumerated=not large,
                surviving_checked_points=surviving)


def design(io):
    sources = {n: packaging.binding(ROOT/'code'/n, io) for n in SOURCES}
    for name, digest in FROZEN.items():
        assert sources[name]['sha256'] == digest
    # Bound fixed input construction/width comparisons, including binary depths.
    io['bit_work'] += 10**8
    if io['bit_work'] > packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('max_packaging_bit_work')
    calls = recipes()
    assert len(calls['small']) == 138 and len(calls['large']) == 28
    proof_source = packaging.binding(PROOF_SOURCE, io)
    assert proof_source['sha256'] == PROOF_SHA256
    return dict(schema='ternary-carry-declaration-v1', sources=sources,
        specifications={n: packaging.binding(ROOT/'notes'/n, io) for n in SPECS},
        proof_source=proof_source, preparation=packaging.binding(PREP, io), calls=calls,
        default_producer_caps=subject.DEFAULT_CAPS, audit_caps=CAPS,
        packaging_caps=packaging.CAPS, counts=COUNTS, policy=POLICY)


def prepare():
    directory = RESULTS/'ternary-carry-preparation-artifacts'
    failure_path = RESULTS/'ternary-carry-preparation-failure.json'
    if any(p.exists() for p in (PREP, directory, failure_path)):
        raise FileExistsError('preparation paths must be fresh')
    directory.mkdir()
    io, checks, audit, attempt = Counter(), [], Audit(), Counter()
    try:
        for i, value in enumerate((dict(seconds=0.25, binary_depth=1 << 4096),
                                   dict(status='resource_limit', prefix=[None, False, True]))):
            path = directory/f'roundtrip-{i}.json'
            bound = packaging.write_json(path, value, io)
            assert packaging.load(path, audit) == value
            checks.append(dict(kind='roundtrip', binding=bound))
        for value in (float('nan'), float('inf'), -float('inf')):
            attempt = Counter()
            try:
                packaging.encode(dict(value=value), attempt, 1000)
            except ValueError:
                checks.append(dict(kind='nonfinite_rejected', work=dict(attempt)))
            else:
                raise AssertionError('nonfinite accepted')
        attempt = Counter()
        try:
            packaging.encode(dict(value='x'*100), attempt, 16)
        except packaging.Limit:
            checks.append(dict(kind='byte_cap', work=dict(attempt)))
        else:
            raise AssertionError('byte cap missed')
        result = dict(schema='ternary-carry-preparation-v1', checks=checks,
            producer_calls=0, reference_arithmetic_calls=0, loading_work=dict(audit),
            sources={n: packaging.binding(ROOT/'code'/n, io) for n in SOURCES})
        result['packaging_work'] = dict(io)
        bound = packaging.write_json(PREP, result, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io))))
    except Exception as error:
        failure_io = Counter()
        packaging.write_json(failure_path, dict(error=repr(error)[:4096], checks=checks,
            loading_work=dict(audit), packaging_work=dict(io), attempt_work=dict(attempt),
            artifacts_directory=str(directory.relative_to(ROOT)), producer_calls=0,
            reference_arithmetic_calls=0, no_retry=True), failure_io, failure=True)
        print(json.dumps(dict(failure_packaging=dict(failure_io))))
        raise


def declare():
    if DECL.exists():
        raise FileExistsError('declaration path must be fresh')
    io = Counter()
    bound = packaging.write_json(DECL, design(io), io)
    print(json.dumps(dict(binding=bound, work=dict(io))))


def run(phase, declaration):
    stem = RESULTS/f'ternary-carry-{phase}'
    if any(Path(str(stem)+s).exists() for s in ('.json', '-progress.json',
            '-progress.json.pending', '-failure.json', '-artifacts')):
        raise FileExistsError('phase paths must be fresh')
    audit, io = Audit(), Counter()
    archive, cases, current, result = None, None, None, None
    stage, index, entered, prior = 'declaration', -1, False, None
    started = time.perf_counter()
    summary = dict(schema='ternary-carry-controls-v1', phase=phase, calls=0,
                   statuses=Counter(), producer_work=Counter(), outcomes=[], all_passed=False)
    try:
        spec = packaging.load(declaration, audit)
        assert spec == design(io)
        summary['declaration'] = packaging.binding(declaration, io)
        if phase == 'large':
            stage = 'prior_small'
            prior_path = RESULTS/'ternary-carry-small.json'
            prior = packaging.load(prior_path, audit, CAPS['max_prior_summary_bytes'])
            assert prior['all_passed'] and prior['phase'] == 'small' and prior['calls'] == 138
            assert prior['declaration'] == summary['declaration']
            for chunk in prior['archive']['chunks']:
                actual = packaging.binding(ROOT/chunk['path'], io)
                assert all(actual[k] == chunk[k] for k in ('path', 'bytes', 'sha256'))
            summary['accepted_small'] = packaging.binding(prior_path, io)
            prior = None
        stage = 'recipe_acquisition'
        audit.reserve(32000000)
        audit.charge('recipe_acquisition', unit=10**8)
        cases = spec['calls'][phase]
        archive = packaging.Archive(Path(str(stem)+'-artifacts'), io)
        for index, current in enumerate(cases):
            result, entered = None, False
            stage = 'producer'
            if summary['calls'] >= CAPS['max_'+phase+'_calls']:
                raise packaging.Limit('max_calls')
            summary['calls'] += 1
            entered = True
            tick = time.perf_counter()
            try:
                result = subject.normalize_ternary_chain(current['h'], current['m'],
                    reflected=current['reflected'], caps=current['caps'])
            except (TypeError, ValueError) as error:
                if current.get('expected_status') != 'raised':
                    raise
                result = dict(status='raised', exception=type(error).__name__,
                              reason=str(error), work={})
            elapsed = time.perf_counter()-tick
            for key, value in result['work'].items():
                if key == 'reserved_payload_bits':
                    summary['producer_work'][key] = max(summary['producer_work'][key], value)
                else:
                    summary['producer_work'][key] += value
            if summary['producer_work']['selected_bit_work'] > CAPS['max_summed_producer_bit_work']:
                raise packaging.Limit('max_summed_producer_bit_work')
            stage = 'independent_audit'
            checked = verify(current, result, audit, large=phase == 'large')
            stage = 'archive'
            archive.emit(dict(index=index, case=current, result=result,
                              checked=checked, producer_seconds=elapsed))
            summary['statuses'][result['status']] += 1
            summary['outcomes'].append(dict(label=current['label'], status=result['status'],
                zero=result.get('zero'), reason=result.get('reason'), stage=result.get('stage'),
                source_count=result.get('descriptor', {}).get('source_count'), producer_seconds=elapsed))
            if index % 16 == 15:
                summary.update(audit_work=dict(audit), packaging_work=dict(io))
                packaging.write_json(Path(str(stem)+'-progress.json'), summary, io, replace=True)
                print(json.dumps(dict(calls=summary['calls'], label=current['label'])), flush=True)
        stage = 'finalization'
        summary.update(all_passed=True, archive=archive.finish(), audit_work=dict(audit),
                       packaging_work=dict(io), seconds=time.perf_counter()-started)
        bound = packaging.write_json(Path(str(stem)+'.json'), summary, io)
        print(json.dumps(dict(binding=bound, final_packaging=dict(io))))
    except Exception as error:
        summary['all_passed'] = False
        failure = dict(stage=stage, error=repr(error)[:4096], case=current,
            acquired_result=result, current_call_entered=entered, summary=summary,
            audit_work=dict(audit), audit_active=audit.active,
            audit_reference_prefix=audit.reference_prefix,
            no_retry=True, seconds=time.perf_counter()-started,
            unattempted=[x['label'] for x in cases[max(0,index+int(entered)):]] if cases is not None else None)
        if archive is not None:
            try:
                failure['archive_prefix'] = archive.finish()
            except Exception as closing:
                failure['archive_close_error'] = repr(closing)[:1024]
                failure['archive_chunks'] = archive.chunks
                failure['archive_active_path'] = str(archive.path.relative_to(ROOT)) if hasattr(archive, 'path') else None
        failure['packaging_work'] = dict(io)
        failure_io = Counter()
        if Path(str(stem)+'.json').exists():
            failure['partial_summary_path'] = str(Path(str(stem)+'.json').relative_to(ROOT))
        packaging.write_json(Path(str(stem)+'-failure.json'), failure, failure_io, failure=True)
        print(json.dumps(dict(failure_packaging=dict(failure_io))))
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=('prepare', 'declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    args = parser.parse_args()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare()
    else:
        run(args.phase, args.declaration)


if __name__ == '__main__':
    main()
