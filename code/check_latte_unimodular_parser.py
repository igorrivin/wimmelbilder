#!/usr/bin/env python3
"""Fixed bounded parser controls; no parser/native/evaluator call on import."""
import argparse
from collections import Counter
import hashlib
from itertools import permutations
import json
from pathlib import Path
import time

import check_root_lift_packets as packaging
import latte_unimodular_parser as subject

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
PREP = RESULTS/'latte-parser-preparation.json'
DECL = RESULTS/'latte-parser-declaration.json'
WRITER = ROOT.parent/'round13_sources/latte-source/code/latte/genFunction/maple.cpp'
SOURCES = ('latte_unimodular_parser.py', 'check_latte_unimodular_parser.py',
           'check_root_lift_packets.py', 'root_lift_packets.py', 'inverse_involution_parity.py')
SPECS = ('latte-unimodular-parser-contract.md', 'latte-parser-controls-plan.md')
FROZEN = {'latte_unimodular_parser.py': 'd917850fe8d7c0503000565bf77cdd4e9db21d00cafb1aa86a11c574520df828',
          'check_root_lift_packets.py': '3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
          'root_lift_packets.py': '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
          'inverse_involution_parity.py': '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'}
COUNTS = dict(small_valid=14, wide_valid=2, invalid_bytes=24, caps=10,
              api_rejections=7, calls=57)
CAPS = dict(max_calls=57, max_audit_operations=2000000,
            max_audit_bit_work=10**13, max_audit_payload_bits=64000000,
            max_summed_parser_bit_work=10**14, max_writer_bytes=1048576)
POLICY = dict(retries=0, native_calls=0, field_evaluator_calls=0,
              unexpected_outcome='retain current result and stop remaining calls')
IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
SIGNED = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))
SHEAR = ((1, 2, 0), (0, 1, -3), (0, 0, 1))


class Audit(Counter):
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


def row(numerator=(0, 0, 0), rays=IDENTITY, sign=1):
    return dict(sign=sign, numerator=list(numerator), rays=[list(v) for v in rays])


def monomial(vector):
    parts = []
    for i, value in enumerate(vector):
        if not value:
            continue
        text = f'x[{i}]'
        if value < 0:
            text += '^('+str(value)+')'
        elif value > 1:
            text += '^'+str(value)
        parts.append(text)
    return '*'.join(parts) or '1'


def writer(term, explicit_positive=False):
    sign = '(-1)*' if term['sign'] == -1 else '(1)*' if explicit_positive else ''
    return (sign+monomial(term['numerator'])+'/('+ '*'.join(
            '(1-'+monomial(v)+')' for v in term['rays'])+')').encode('ascii')


def fixture(label, data, expected, segments, status='complete', **extra):
    return dict(label=label, input_hex=data.hex(), expected=expected,
                segments_hex=[s.hex() for s in segments], expected_status=status, **extra)


def recipes():
    valid = [('identity', [row()], False), ('negative-coefficient', [row(sign=-1)], False),
        ('explicit-positive', [row((1, 2, 3))], True),
        ('signed-numerator', [row((-1, -2, 3))], False),
        ('signed-basis', [row((2, -3, 1), SIGNED)], False),
        ('sheared-basis', [row((-3, 1, 2), SHEAR)], False),
        ('three-terms', [row(), row((-1, 2, 0), SIGNED, -1), row((0, 0, 2), SHEAR)], False),
        ('whitespace', [row(), row((1, 0, -2), SHEAR, -1)], False),
        ('empty', [], False), ('whitespace-only', [], False),
        ('positive-two', [row((2, 0, 0))], False),
        ('last-variable', [row((0, 0, -1))], False),
        ('middle-variable', [row((0, -3, 0))], False),
        ('negative-shear', [row((-17, 23, -32), SHEAR, -1)], False)]
    for label, terms, explicit in valid:
        pieces = [writer(t, explicit) for t in terms]
        data = b' + '.join(pieces)
        if label in ('whitespace', 'whitespace-only'):
            data = b' \t\r\n'+b' \n + \t'.join(pieces)+b'\v\f \n'
        yield fixture(label, data, terms, pieces)
    for bits in (2048, 4096):
        basis = ((1, (1 << (bits-1))+1, 0), (0, 1, -((1 << (bits-1))-1)), (0, 0, 1))
        term = row(((1 << bits)-1, -((1 << bits)-3), 0), basis, -1)
        data = writer(term)
        yield fixture(f'wide-{bits}', data, [term], [data])
    simple = writer(row())
    denominator = simple[2:]
    invalid = [
        ('assignment', b'gF:='+simple, False), ('semicolon', simple+b';', True),
        ('injection', b'__import__("os")', False), ('comment', simple+b'#comment', True),
        ('leading-plus', b'+'+simple, False), ('trailing-plus', simple+b'+', True),
        ('double-plus', simple+b'++'+simple, True), ('coefficient-zero', b'(0)*'+simple, False),
        ('coefficient-two', b'(2)*'+simple, False), ('rational-coefficient', b'(1/2)*'+simple, False),
        ('numerator-sum', b'(x[0]+x[1])/'+denominator, False),
        ('numerator-parentheses', b'(x[0]*x[1])/'+denominator, False),
        ('extra-variable', b'x[3]/'+denominator, False),
        ('variable-order', b'x[1]*x[0]/'+denominator, False),
        ('duplicate-variable', b'x[0]*x[0]/'+denominator, False),
        ('exponent-zero', b'x[0]^0/'+denominator, False),
        ('exponent-one', b'x[0]^1/'+denominator, False),
        ('negative-zero', b'x[0]^(-0)/'+denominator, False),
        ('leading-zero', b'x[0]^02/'+denominator, False),
        ('negative-leading-zero', b'x[0]^(-01)/'+denominator, False),
        ('two-rays', b'1/((1-x[0])*(1-x[1]))', False),
        ('nonunimodular', writer(row(rays=((1, 0, 0), (0, 1, 0), (1, 0, 2)))), False),
        ('zero-ray', writer(row(rays=((1, 0, 0), (0, 1, 0), (0, 0, 0)))), False),
        ('nonascii', simple+b'\xff', True)]
    for label, data, prefix in invalid:
        yield fixture('invalid-'+label, data, [row()] if prefix else [],
                      [simple] if prefix else [], 'invalid')
    doubled = simple+b' + '+simple
    caps = [
        ('bytes-zero', simple, {'max_input_bytes': 0}, 'max_input_bytes', 0),
        ('terms-zero', simple, {'max_terms': 0}, 'max_terms', 0),
        ('integer-zero', simple, {'max_integer_bits': 0}, 'max_integer_bits', 0),
        ('intermediate-zero', simple, {'max_intermediate_bits': 0}, 'max_intermediate_bits', 0),
        ('payload-zero', simple, {'max_payload_bits': 0}, 'max_payload_bits', 0),
        ('work-zero', simple, {'max_bit_work': 0}, 'max_bit_work', 0),
        ('one-term-prefix', doubled, {'max_terms': 1}, 'max_terms', 1),
        ('bytes-nonzero', doubled, {'max_input_bytes': len(simple)}, 'max_input_bytes', 0),
        ('validated-uncommitted', simple, {'max_integer_bits': 8, 'max_payload_bits': 40000}, 'max_payload_bits', 0),
        ('decimal-prefix', writer(row(((1 << 63)+1, 0, 0))), {'max_bit_work': 10000}, 'max_bit_work', 0)]
    for label, data, override, cap, prefix in caps:
        yield fixture('cap-'+label, data, [row()] if prefix else [],
                      [simple] if prefix else [], 'resource_limit', caps=override, expected_cap=cap)
    for label, kind, caps in (
        ('string', 'str', None), ('bytearray', 'bytearray', None),
        ('caps-list', 'bytes', []), ('caps-unknown', 'bytes', {'unknown': 1}),
        ('caps-negative', 'bytes', {'max_terms': -1}),
        ('caps-boolean', 'bytes', {'max_terms': True}),
        ('caps-wide', 'bytes', {'max_terms': 1 << 65})):
        yield fixture('api-'+label, simple, [], [], 'raised', input_kind=kind,
                      caps=caps, expected_exception='TypeError' if kind != 'bytes' else 'ValueError')


def determinant(rows, audit):
    width = max(1, *(x.bit_length() for v in rows for x in v))
    audit.charge('determinant_oracles', unit=256*(3*width+128)**2)
    result = 0
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        product = rows[0][p[0]]*rows[1][p[1]]*rows[2][p[2]]
        result += -product if inversions & 1 else product
    return result


def check(case, data, result, audit):
    audit.charge('result_comparisons', unit=4096+128*len(data))
    assert result['status'] == case['expected_status']
    if result['status'] == 'raised':
        assert result['exception'] == case['expected_exception']
        return dict(raised_before_parsing=True)
    assert result['schema'] == subject.SCHEMA
    assert result['source'] == dict(commit=subject.LATTE_COMMIT, writer=subject.WRITER_PATH,
                                    writer_sha256=subject.WRITER_SHA256)
    assert result['caps'] == dict(subject.DEFAULT_CAPS, **case.get('caps', {}))
    work = result['work']
    assert len(work) <= 32 and all(type(x) is int and x >= 0 for x in work.values())
    assert work['input_bytes'] == result['input_bytes'] == len(data)
    assert work['scanned_bytes'] == result['consumed_bytes'] <= len(data)
    assert work['selected_bit_work'] <= result['caps']['max_bit_work']
    assert work['peak_payload_bits'] <= result['caps']['max_payload_bits']
    if result['input_sha256'] is not None:
        audit.charge('input_hash_bytes', len(data), 128)
        assert result['input_sha256'] == hashlib.sha256(data).hexdigest()
    key = 'terms' if result['status'] == 'complete' else 'validated_prefix'
    assert key in result and ('validated_prefix' if key == 'terms' else 'terms') not in result
    assert result[key] == case['expected']
    assert len(result['term_spans']) == len(result[key]) == work['completed_terms']
    assert work['determinant_checks'] >= work['completed_terms']
    cursor = 0
    for term, span, encoded in zip(result[key], result['term_spans'], case['segments_hex']):
        segment = bytes.fromhex(encoded)
        audit.charge('span_search_bytes', len(data), 64)
        start = data.index(segment, cursor)
        stop = start+len(segment)
        assert span['start'] == start and span['stop'] == stop
        expected = determinant(term['rays'], audit)
        assert expected in (-1, 1) and span['determinant'] == expected
        cursor = stop
    if result['status'] == 'complete':
        assert result['consumed_bytes'] == len(data)
        assert result['cap'] is result['attempted'] is result['reason'] is None
    elif result['status'] == 'resource_limit':
        assert result['cap'] == case['expected_cap']
        assert result['attempted'] > result['caps'][result['cap']]
    if case['label'] == 'cap-validated-uncommitted':
        assert work['determinant_checks'] == 1 and work['completed_terms'] == 0
    if case['label'] == 'cap-decimal-prefix':
        assert work['decimal_digits'] > 0 and work['integer_tokens'] == 0
    return dict(verified_terms=len(result[key]), consumed_bytes=result['consumed_bytes'])


def writer_binding(io):
    size = WRITER.stat().st_size
    if size > CAPS['max_writer_bytes']:
        raise packaging.Limit('max_writer_bytes')
    io['hash_bytes'] += size
    io['bit_work'] += 128*size
    if io['bit_work'] > packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('max_packaging_bit_work')
    raw = WRITER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == subject.WRITER_SHA256
    return dict(path=str(WRITER), bytes=size, sha256=digest)


def design(io):
    sources = {name: packaging.binding(ROOT/'code'/name, io) for name in SOURCES}
    for name, digest in FROZEN.items():
        assert sources[name]['sha256'] == digest
    return dict(schema='latte-parser-declaration-v1', sources=sources,
        specifications={n: packaging.binding(ROOT/'notes'/n, io) for n in SPECS},
        writer=writer_binding(io), preparation=packaging.binding(PREP, io),
        parser_caps=subject.DEFAULT_CAPS, audit_caps=CAPS,
        packaging_caps=packaging.CAPS, counts=COUNTS, policy=POLICY)


def prepare():
    directory = RESULTS/'latte-parser-preparation-artifacts'
    failure_path = RESULTS/'latte-parser-preparation-failure.json'
    if any(p.exists() for p in (PREP, directory, failure_path)):
        raise FileExistsError('preparation paths must be fresh')
    directory.mkdir()
    io, checks, audit, attempt = Counter(), [], Audit(), Counter()
    try:
        for i, value in enumerate((dict(seconds=0.125, exponent=-(1 << 4095)),
                                   dict(prefix=[None, True, False], status='failure'))):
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
        result = dict(schema='latte-parser-preparation-v1', checks=checks,
            parser_calls=0, native_calls=0, field_calls=0, loading_work=dict(audit),
            sources={n: packaging.binding(ROOT/'code'/n, io) for n in SOURCES})
        result['packaging_work'] = dict(io)
        bound = packaging.write_json(PREP, result, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io))))
    except Exception as error:
        failure_io = Counter()
        packaging.write_json(failure_path, dict(error=repr(error)[:4096], checks=checks,
            loading_work=dict(audit), packaging_work=dict(io), attempt_work=dict(attempt),
            artifacts_directory=str(directory.relative_to(ROOT)), parser_calls=0, no_retry=True),
            failure_io, failure=True)
        print(json.dumps(dict(failure_packaging=dict(failure_io))))
        raise


def declare():
    if DECL.exists():
        raise FileExistsError('declaration path must be fresh')
    io = Counter()
    bound = packaging.write_json(DECL, design(io), io)
    print(json.dumps(dict(binding=bound, work=dict(io))))


def run(declaration):
    stem = RESULTS/'latte-parser-controls'
    if any(Path(str(stem)+s).exists() for s in ('.json', '-progress.json',
            '-progress.json.pending', '-failure.json', '-artifacts')):
        raise FileExistsError('run paths must be fresh')
    audit, io = Audit(), Counter()
    archive, cases, current, result = None, None, None, None
    stage, index, entered = 'declaration', -1, False
    started = time.perf_counter()
    summary = dict(schema='latte-parser-controls-v1', calls=0, statuses=Counter(),
                   parser_work=Counter(), outcomes=[], all_passed=False,
                   native_calls=0, field_calls=0)
    try:
        spec = packaging.load(declaration, audit)
        assert spec == design(io)
        summary['declaration'] = packaging.binding(declaration, io)
        stage = 'recipe_acquisition'
        audit.reserve(32000000)
        audit.charge('recipe_acquisition', unit=10**11)
        cases = list(recipes())
        assert len(cases) == COUNTS['calls']
        archive = packaging.Archive(Path(str(stem)+'-artifacts'), io)
        for index, current in enumerate(cases):
            result, entered = None, False
            stage = 'input_decoding'
            audit.charge('input_decoding', len(current['input_hex']), 64)
            data = bytes.fromhex(current['input_hex'])
            kind = current.get('input_kind', 'bytes')
            supplied = data.decode('ascii') if kind == 'str' else bytearray(data) if kind == 'bytearray' else data
            stage = 'parser'
            if summary['calls'] >= CAPS['max_calls']:
                raise packaging.Limit('max_calls')
            summary['calls'] += 1
            entered = True
            tick = time.perf_counter()
            try:
                result = subject.parse_latte_rat(supplied, caps=current.get('caps'))
            except (TypeError, ValueError) as error:
                if current['expected_status'] != 'raised':
                    raise
                result = dict(status='raised', exception=type(error).__name__,
                              reason=str(error), work={})
            elapsed = time.perf_counter()-tick
            for key, value in result['work'].items():
                if key not in ('peak_payload_bits', 'retained_term_bits', 'maximum_integer_bits'):
                    summary['parser_work'][key] += value
            if summary['parser_work']['selected_bit_work'] > CAPS['max_summed_parser_bit_work']:
                raise packaging.Limit('max_summed_parser_bit_work')
            stage = 'independent_audit'
            checked = check(current, data, result, audit)
            stage = 'archive'
            archive.emit(dict(index=index, case=current, result=result,
                              checked=checked, parser_seconds=elapsed))
            summary['statuses'][result['status']] += 1
            summary['outcomes'].append(dict(label=current['label'], status=result['status'],
                                           parser_seconds=elapsed))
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
            audit_work=dict(audit), no_retry=True, seconds=time.perf_counter()-started,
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
    parser.add_argument('phase', choices=('prepare', 'declare', 'run'))
    parser.add_argument('--declaration', type=Path, default=DECL)
    args = parser.parse_args()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare()
    else:
        run(args.declaration)


if __name__ == '__main__':
    main()
