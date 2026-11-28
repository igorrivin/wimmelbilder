#!/usr/bin/env python3
"""Unexecuted fixed native-acquisition controls; no calls on import."""
import argparse
from collections import Counter
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import time

import check_root_lift_packets as packaging
import check_compact_mask_evaluator as arithmetic
import check_unimodular_jet_specialization as jet_reference
import latte_single_carry as subject
import unimodular_jet_specialization as jet


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
PREP = RESULTS/'latte-single-carry-preparation.json'
DECL = RESULTS/'latte-single-carry-declaration.json'
FROZEN = dict(jet_reference.FROZEN, **{
    'latte_single_carry.py': '6d04e8b263ed1d84aa0c5f46018ff409f996e2e92c25919d775f49cf9347f89e',
    'latte_unimodular_parser.py': 'd917850fe8d7c0503000565bf77cdd4e9db21d00cafb1aa86a11c574520df828',
    'check_unimodular_jet_specialization.py': '04d107ffbee937f61043c65e8d98fafb5968e0e42406923074d1afc44079a476'})
SOURCES = tuple(FROZEN)+('check_latte_single_carry.py',)
SPECS = ('latte-single-carry-runner-plan.md', 'latte-single-carry-controls-plan.md',
         'latte-checked-writer-build.md')
COUNTS = dict(small_runner_calls=14, small_native_starts_max=9,
              small_jet_calls_max=16, large_runner_calls=4,
              large_native_starts_max=4, large_jet_calls_max=8)
NATIVE_CAPS = dict(subject.DEFAULT_CAPS, max_wrapper_bit_work=10**15)
PARSER_CAPS = dict(subject.rat_parser.DEFAULT_CAPS, max_terms=256,
    max_integer_bits=8192, max_intermediate_bits=24580, max_bit_work=10**14)
JET_CAPS = dict(jet.DEFAULT_CAPS, max_field_dimension=4, max_terms=256,
    max_integer_bits=8192, max_intermediate_bits=32768, max_jet_order=4,
    max_field_operations=1000000, max_series_products=100000,
    max_live_coefficients=1000000, max_certificate_bits=512000000,
    max_payload_bits=1024000000, max_bit_work=10**15)
AUDIT_CAPS = dict(arithmetic.AUDIT_CAPS, max_field_degree=4,
    max_integer_bits=32768, max_literal_iterations=10000,
    max_reference_operations=200000000, max_audit_bit_work=10**18,
    max_payload_bits=1500000000)
CAPS = dict(max_phase_case_bytes=512*1024*1024,
    max_jet_artifact_bytes=16*1024*1024, max_phase_jet_raw_bytes=256*1024*1024,
    max_failure_bytes=64*1024*1024, max_failure_packaging_bit_work=10**16,
    max_total_wrapper_bit_work=2*10**16, max_total_parser_bit_work=2*10**15,
    max_total_jet_bit_work=3*10**16, max_summary_bytes=8*1024*1024)
POLICY = dict(retries=0, cap_changes=0, points=[1, 2], field_degree=4,
    large_domain_enumeration=0, incomplete_large='retain and continue fixed cases',
    fatal='audit, unexpected small outcome, global budget or packaging failure stops suffix',
    assurance='pinned external GF acquisition plus local terms and finite exact values')


class Oracle:
    def __init__(self, audit):
        self.audit = audit
        self.field = None
        self.active = None
        self.prefix = []

    def integer_work(self, kind, *values, factor=128):
        width = sum(self.audit.integer(x) for x in values)+32
        self.audit.charge(kind, bit_cost=factor*width**2)

    def get_field(self):
        if self.field is None:
            degree, chain = arithmetic.q_polynomials(4, self.audit)
            assert degree == 4
            self.field = arithmetic.ReferenceField(4, chain[-1], self.audit,
                                                   coefficient_lists=True)
        return self.field

    def literal(self, q):
        self.prefix = []
        self.integer_work('literal_modulus', q['h'])
        K = 1 << q['h']
        for u in range(q['A'], q['B']):
            self.active = dict(stage='literal_source', source=u)
            self.integer_work('literal_iterations', u, K, q['alpha'], q['beta'], q['p'], q['c'])
            t, residue = divmod(q['alpha']*u+q['beta'], q['p'])
            quotient, image = divmod(q['c']*(2*u+1), K)
            if q['L'] <= residue < q['U'] and quotient % 2:
                v, w = (quotient-1)//2, (image-1)//2
                assert 0 <= w < K//2
                self.prefix.append(dict(u=u, t=t, v=v, w=w))
        return list(self.prefix)

    def determinant(self, rays):
        self.integer_work('determinant_oracles', *(x for row in rays for x in row))
        out = 0
        for permutation in itertools.permutations(range(3)):
            inversions = sum(permutation[i] > permutation[j] for i in range(3) for j in range(i+1, 3))
            out += (-1 if inversions % 2 else 1)*rays[0][permutation[0]]*rays[1][permutation[1]]*rays[2][permutation[2]]
        return out

    def dot(self, left, right):
        self.integer_work('integer_dot_products', *(list(left)+list(right)))
        return sum(a*b for a, b in zip(left, right))

    def laurent(self, terms, form, point, prefactor):
        """Independent binomial jets and nilpotent geometric unit inversion."""
        f = self.get_field()
        js = arithmetic.ReferenceJets(f, 3)
        total = [0, 0, 0, 0]
        self.prefix = []
        for index, term in enumerate(terms):
            self.active = dict(stage='reference_laurent', term=index, completed_terms=len(self.prefix))
            power = jet_reference.signed_power(f, point, self.dot(form, term['numerator']))
            num = [f.mul(power, x) for x in jet_reference.monomial_jet(term['numerator'], f)[:4]]
            pole = 0
            for ray in term['rays']:
                scalar = jet_reference.signed_power(f, point, self.dot(form, ray))
                den = [f.mul(scalar, x) for x in jet_reference.monomial_jet(ray, f)]
                den[0] = f.add(den[0], 1)
                valuation = next(i for i, value in enumerate(den) if value)
                assert valuation in (0, 1)
                pole += valuation
                unit = den[valuation:valuation+4]
                constant_inverse = f.inverse(unit[0])
                nilpotent = [f.mul(constant_inverse, x) for x in unit]
                nilpotent[0] = f.add(nilpotent[0], 1)
                accumulator, product = [1, 0, 0, 0], [1, 0, 0, 0]
                for _ in range(3):
                    product = js.mul(product, nilpotent)
                    accumulator = js.add(accumulator, product)
                inverse = [f.mul(constant_inverse, x) for x in accumulator]
                assert js.mul(unit, inverse) == [1, 0, 0, 0]
                num = js.mul(num, inverse)
            row = [num[e+pole] if e+pole >= 0 else 0 for e in (-3, -2, -1, 0)]
            total = js.add(total, row)
            self.prefix.append(dict(term=index, pole_order=pole, coefficients=row))
        pref = jet_reference.signed_power(f, point, prefactor)
        return [f.mul(pref, x) for x in total]

    def expected(self, q, point, points, large):
        f = self.get_field()
        if not large:
            value = 0
            for row in points:
                value = f.add(value, f.power(point, row['w']))
            return value
        self.integer_work('analytic_progression', *(q.values()))
        K = 1 << q['h']
        assert q['h'] % 2 == 0 and q['c'] == 3 and q['p'] == 1
        lo, hi = (K+2)//6, min(q['B'], (K-4)//3+1)
        length = max(0, hi-lo)
        assert length == (K-4)//(12 if q['B'] == K//4 else 6)
        first = 3*lo+1-K//2
        ratio = f.power(point, 3)
        geometric = length & 1 if ratio == 1 else f.mul(
            f.add(f.power(ratio, length), 1), f.inverse(f.add(ratio, 1)))
        return f.mul(f.power(point, first), geometric)


def query(values):
    return dict(zip(subject.FIELDS, values))


def recipes():
    small = []
    ordinary = [
        ('quarter', (4,1,3,0,0,0,4,0,1)), ('full', (4,1,3,0,0,0,8,0,1)),
        ('periodic', (4,2,5,1,0,0,8,0,1)), ('negative-offset', (5,4,7,3,-5,0,16,1,3)),
        ('negative-slope', (5,8,11,-3,17,2,14,2,7)),
        ('nonunit-slope', (6,16,15,2,-33,1,24,5,12)),
        ('empty-carry', (4,1,1,0,0,0,8,0,1)), ('singleton', (3,4,5,1,0,1,2,1,2))]
    def add(label, request, category='ordinary', native=None, parser=None):
        small.append(dict(label=label, request=request, category=category,
            native_caps=dict(NATIVE_CAPS, **(native or {})),
            parser_caps=dict(PARSER_CAPS, **(parser or {}))))
    for label, values in ordinary:
        add(label, query(values))
    base = query(ordinary[0][1])
    add('empty-source', dict(base, B=0), 'direct_empty')
    add('empty-target', dict(base, U=0), 'direct_empty')
    add('invalid-width', dict(base, h=1), 'invalid')
    add('invalid-period', dict(base, p=3), 'invalid')
    add('cap-before-child', base, 'wall_cap', native={'wall_milliseconds': 0})
    add('cap-parser', base, 'parser_cap', parser={'max_terms': 0})
    large = []
    for h in (2048, 4096):
        for divisor in (4, 2):
            large.append(dict(label=f'h{h}-source-{divisor}', category='ordinary',
                request=query((h,1,3,0,0,0,(1 << h)//divisor,0,1)),
                native_caps=dict(NATIVE_CAPS), parser_caps=dict(PARSER_CAPS)))
    return dict(small=small, large=large)


def bounded_blob(path, value, io, limit, state, failure=False):
    """One bounded gzip object, never a combined phase-sized object."""
    work_limit = CAPS['max_failure_packaging_bit_work'] if failure else packaging.CAPS['max_packaging_bit_work']
    raw = packaging.encode(value, io, limit, work_limit)
    state.update(path=str(path.relative_to(ROOT)), raw_bytes=len(raw), emission_started=False,
                 compression_closed=False)
    io['bit_work'] += 256*(len(raw)+1)
    io['compression_input_bytes'] += len(raw)
    if io['bit_work'] > work_limit:
        raise packaging.Limit('max_packaging_bit_work')
    digest = hashlib.sha256(raw).hexdigest()
    state['raw_sha256'] = digest
    state['emission_started'] = True
    with gzip.open(path, 'xb') as stream:
        io['emission_attempt_bytes'] += len(raw)
        stream.write(raw)
        io['emitted_bytes'] += len(raw)
    state.update(compression_closed=True, compressed_bytes=path.stat().st_size)
    bound = packaging.binding(path, io)
    return dict(bound, raw_bytes=len(raw), raw_sha256=digest)


def design(io, preparation):
    sources = {name: packaging.binding(ROOT/'code'/name, io) for name in SOURCES}
    for name, sha in FROZEN.items():
        assert sources[name]['sha256'] == sha
    assert preparation['sources'] == sources
    io['bit_work'] += 10**8
    if io['bit_work'] > packaging.CAPS['max_packaging_bit_work']:
        raise packaging.Limit('max_packaging_bit_work')
    calls = recipes()
    assert len(calls['small']) == 14 and len(calls['large']) == 4
    return dict(schema='latte-single-carry-declaration-v1', sources=sources,
        specifications={name: packaging.binding(ROOT/'notes'/name, io) for name in SPECS},
        preparation=packaging.binding(PREP, io), native_bindings=preparation['native']['bindings'],
        counts=COUNTS, calls=calls, native_caps=NATIVE_CAPS, parser_caps=PARSER_CAPS,
        jet_caps=JET_CAPS, audit_caps=AUDIT_CAPS, packaging_caps=packaging.CAPS,
        phase_caps=CAPS, policy=POLICY)


def prepare():
    directory = RESULTS/'latte-single-carry-preparation-artifacts'
    failure_path = RESULTS/'latte-single-carry-preparation-failure.json.gz'
    if any(p.exists() for p in (directory, PREP, failure_path)):
        raise FileExistsError('preparation paths must be fresh')
    directory.mkdir()
    io, audit, checks, native = Counter(), arithmetic.Audit(AUDIT_CAPS), [], None
    attempt = Counter()
    try:
        for i, value in enumerate((dict(seconds=0.125, width=1 << 4096), dict(prefix=[None, True, False]))):
            path = directory/f'roundtrip-{i}.json'
            bound = packaging.write_json(path, value, io)
            assert packaging.load(path, jet_reference.LoadLedger(audit)) == value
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
        native = subject.capture_bindings(NATIVE_CAPS)
        if 'bindings' not in native:
            raise RuntimeError('native metadata capture did not complete')
        result = dict(schema='latte-single-carry-preparation-v1', checks=checks, native=native,
            native_instance_calls=0, parser_calls=0, jet_calls=0, reference_arithmetic_calls=0,
            audit_work=dict(audit), sources={n: packaging.binding(ROOT/'code'/n, io) for n in SOURCES})
        for name, sha in FROZEN.items():
            assert result['sources'][name]['sha256'] == sha
        result['packaging_work'] = dict(io)
        bound = packaging.write_json(PREP, result, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io))))
    except Exception as error:
        fi, state = Counter(), {}
        bounded_blob(failure_path, dict(error=repr(error)[:4096], checks=checks,
            native=native, audit_work=dict(audit), packaging_work=dict(io), attempt=dict(attempt),
            native_instance_calls=0, parser_calls=0, jet_calls=0, reference_arithmetic_calls=0),
            fi, CAPS['max_failure_bytes'], state, True)
        print(json.dumps(dict(failure_packaging=dict(fi))))
        raise


def declare():
    if DECL.exists():
        raise FileExistsError('declaration must be fresh')
    audit, io = arithmetic.Audit(AUDIT_CAPS), Counter()
    prep = packaging.load(PREP, jet_reference.LoadLedger(audit))
    bound = packaging.write_json(DECL, design(io, prep), io)
    print(json.dumps(dict(binding=bound, loading_work=dict(audit), packaging_work=dict(io))))


def verify_native(row, result, oracle, io, large, expected_bindings):
    audit = oracle.audit
    audit.charge('native_result_checks', bit_cost=65536)
    assert result['schema'] == subject.SCHEMA and result['request'] in (None, row['request'])
    assert result['caps'] == row['native_caps']
    assert result['closing_work']['native_started'] <= 1
    assert result['closing_work']['parser_calls'] <= result['closing_work']['native_started']
    assert result['closing_work']['wrapper_selected_bit_work'] >= result['work']['wrapper_selected_bit_work']
    if 'bindings_before' in result:
        assert result['bindings_before'] == expected_bindings
    if 'bindings_after' in result:
        assert result['bindings_after'] == expected_bindings
    for item in result['artifacts']:
        if item['hash_status'] == 'complete':
            bound = packaging.binding(Path(result['case_directory'])/item['name'], io)
            assert all(bound[k] == item[k] for k in ('bytes', 'sha256'))
    if 'outcome_binding' in result:
        bound = packaging.binding(Path(result['outcome_binding']['path']), io)
        assert all(bound[k] == result['outcome_binding'][k] for k in ('bytes', 'sha256'))
    if not large:
        expected = {'ordinary':'complete', 'direct_empty':'complete', 'invalid':'invalid',
                    'wall_cap':'resource_limit', 'parser_cap':'resource_limit'}[row['category']]
        assert result['status'] == expected
        if row['category'] == 'wall_cap':
            assert result['reason'] == 'zero native time budget' and result['closing_work']['native_started'] == 0
        if row['category'] == 'parser_cap':
            assert result['parser']['status'] == 'resource_limit' and result['parser']['cap'] == 'max_terms'
    else:
        assert result['status'] in ('complete','resource_limit','native_error','invalid_native_output')
    parsed = result['parser']
    if parsed is not None:
        assert parsed['schema'] == subject.rat_parser.SCHEMA and parsed['caps'] == row['parser_caps']
        assert parsed['source']['writer_sha256'] == subject.rat_parser.WRITER_SHA256
        terms = parsed['terms' if parsed['status'] == 'complete' else 'validated_prefix']
        assert len(terms) == parsed['work']['completed_terms'] == len(parsed['term_spans'])
        assert parsed['work']['selected_bit_work'] <= parsed['caps']['max_bit_work']
        assert parsed['work']['peak_payload_bits'] <= parsed['caps']['max_payload_bits']
        rat = packaging.binding(Path(result['case_directory'])/'carry.in.rat', io)
        assert rat['sha256'] == parsed['input_sha256'] and rat['bytes'] == parsed['input_bytes']
        previous = 0
        for term, span in zip(terms, parsed['term_spans']):
            assert set(term) == {'sign', 'numerator', 'rays'} and term['sign'] in (-1, 1)
            assert len(term['numerator']) == 3 and len(term['rays']) == 3
            assert 0 <= previous <= span['start'] < span['stop'] <= parsed['consumed_bytes'] <= rat['bytes']
            previous = span['stop']
            determinant = oracle.determinant(term['rays'])
            assert determinant in (-1, 1) and determinant == span['determinant']
    if result['status'] != 'complete':
        return None, None
    q = row['request']
    if row['category'] == 'direct_empty':
        assert result['terms'] == [] and result['closing_work']['native_started'] == 0
        assert oracle.literal(q) == []
        return [], []
    assert result['native']['exit']['exit_code'] == 0 and result['parser']['status'] == 'complete'
    terms = result['parser']['terms']
    assert len(terms) <= row['parser_caps']['max_terms']
    oracle.integer_work('substitution_check', *q.values())
    K = 1 << q['h']
    A,B,L,U,alpha,beta,p,c = (q[x] for x in ('A','B','L','U','alpha','beta','p','c'))
    expected_rows = ((1-2*A,2,0,0),(2*B-1,-2,0,0),
        (2*beta-2*L+1,2*alpha,-2*p,0),(2*U-1-2*beta,-2*alpha,2*p,0),
        (c-K,2*c,0,-2*K),(2*K-c,-2*c,0,2*K))
    assert tuple(tuple(x) for x in result['hrep_rows']) == expected_rows
    assert result['gf_substitution'] == dict(linear_form=[q['c'],0,-K], prefactor_exponent=(q['c']-1-K)//2)
    points = [] if large else oracle.literal(q)
    for point in points:
        vector = [1, point['u'], point['t'], point['v']]
        for inequality in result['hrep_rows']:
            assert oracle.dot(vector, inequality) >= 0
        assert oracle.dot([point['u'], point['t'], point['v']], [q['c'],0,-K])+(q['c']-1-K)//2 == point['w']
    return terms, points


def native_metadata(result):
    return {key: result[key] for key in ('status','stage','reason','detail','case_directory',
        'native','work','closing_work','outcome_binding','diagnostic_binding',
        'diagnostic_work','diagnostic_prepaid_bit_charge','diagnostic_failure') if key in result}


def run(phase, declaration_path):
    stem = RESULTS/f'latte-single-carry-{phase}'
    paths = [Path(str(stem)+s) for s in ('.json','-progress.json','-progress.json.pending',
                                      '-failure.json.gz','-cases','-jet-artifacts')]
    if any(path.exists() for path in paths):
        raise FileExistsError('all phase destinations must be fresh')
    audit, io = arithmetic.Audit(AUDIT_CAPS), Counter()
    oracle, loader = Oracle(audit), jet_reference.LoadLedger(audit)
    summary = dict(schema='latte-single-carry-controls-v1', phase=phase, all_passed=False,
        runner_calls=0, jet_calls=0, native_statuses=Counter(), jet_statuses=Counter(),
        native_work=Counter(), parser_work=Counter(), jet_work=Counter(), outcomes=[],
        case_bytes=0, jet_raw_bytes=0, verified_values=0)
    current, acquired, jet_result, cases, index, entered = None, None, None, None, -1, False
    current_point = None
    state, stage, started = {}, 'declaration', time.perf_counter()
    case_root, jet_root = paths[-2:]
    try:
        spec = packaging.load(declaration_path, loader)
        prep = packaging.load(PREP, loader)
        assert spec == design(io, prep)
        summary['declaration'] = packaging.binding(declaration_path, io)
        if phase == 'large':
            small_path = RESULTS/'latte-single-carry-small.json'
            small = packaging.load(small_path, loader, CAPS['max_summary_bytes'])
            assert small['all_passed'] and small['runner_calls'] == 14
            assert small['declaration'] == summary['declaration']
            for outcome in small['outcomes']:
                for bound in [outcome['native'].get('outcome_binding')]+[x['artifact'] for x in outcome['jets']]:
                    if bound is not None:
                        path = Path(bound['path'])
                        actual = packaging.binding(path if path.is_absolute() else ROOT/path, io)
                        assert all(actual[k] == bound[k] for k in ('bytes','sha256'))
            summary['successful_small'] = packaging.binding(small_path, io)
        stage = 'recipe_acquisition'
        audit.reserve(600000000)
        audit.charge('recipe_acquisition', bit_cost=10**9)
        cases = spec['calls'][phase]
        case_root.mkdir()
        jet_root.mkdir()
        for index, current in enumerate(cases):
            entered, acquired, jet_result, state, current_point = False, None, None, {}, None
            stage = 'native_acquisition'
            if summary['runner_calls'] >= COUNTS[phase+'_runner_calls']:
                raise packaging.Limit('max_runner_calls')
            summary['runner_calls'] += 1
            entered = True
            acquired = subject.acquire_single_carry(current['request'],
                (case_root/f'case-{index:04d}').resolve(), spec['native_bindings'],
                current['native_caps'], current['parser_caps'])
            for key, value in acquired['closing_work'].items():
                summary['native_work'][key] += value
            summary['native_work']['diagnostic_prepaid_bit_charge'] += acquired.get('diagnostic_prepaid_bit_charge', 0)
            if acquired['parser']:
                for key, value in acquired['parser']['work'].items():
                    if key in ('maximum_integer_bits','peak_payload_bits'):
                        summary['parser_work'][key] = max(summary['parser_work'][key], value)
                    else:
                        summary['parser_work'][key] += value
            if summary['native_work']['wrapper_selected_bit_work'] > CAPS['max_total_wrapper_bit_work']:
                raise packaging.Limit('max_total_wrapper_bit_work')
            if summary['parser_work']['selected_bit_work'] > CAPS['max_total_parser_bit_work']:
                raise packaging.Limit('max_total_parser_bit_work')
            for path in Path(acquired['case_directory']).iterdir():
                audit.charge('retained_file_checks', bit_cost=2048)
                if path.is_file():
                    summary['case_bytes'] += path.stat().st_size
                    if summary['case_bytes'] > CAPS['max_phase_case_bytes']:
                        raise packaging.Limit('max_phase_case_bytes')
            stage = 'native_audit'
            terms, points = verify_native(current, acquired, oracle, io, phase == 'large', spec['native_bindings'])
            outcome = dict(label=current['label'], native=native_metadata(acquired),
                           literal_points=points, jets=[])
            summary['outcomes'].append(outcome)
            summary['native_statuses'][acquired['status']] += 1
            if terms is not None and current['category'] == 'ordinary':
                for point in POLICY['points']:
                    stage = 'jet_producer'
                    current_point = point
                    if summary['jet_calls'] >= COUNTS[phase+'_jet_calls_max']:
                        raise packaging.Limit('max_jet_calls')
                    summary['jet_calls'] += 1
                    sub = acquired['gf_substitution']
                    jet_result = jet.specialize_unimodular_gf(4, sub['linear_form'], point, terms,
                        prefactor_exponent=sub['prefactor_exponent'], caps=JET_CAPS)
                    for key, value in jet_result['work'].items():
                        if key in ('payload_bits','peak_payload_bits','certificate_bits',
                                   'live_coefficients','peak_live_coefficients'):
                            summary['jet_work'][key] = max(summary['jet_work'][key], value)
                        else:
                            summary['jet_work'][key] += value
                    if summary['jet_work']['bit_work'] > CAPS['max_total_jet_bit_work']:
                        raise packaging.Limit('max_total_jet_bit_work')
                    stage = 'jet_retention'
                    artifact = bounded_blob(jet_root/f'case-{index:04d}-point-{point}.json.gz',
                        jet_result, io, min(CAPS['max_jet_artifact_bytes'],
                            CAPS['max_phase_jet_raw_bytes']-summary['jet_raw_bytes']), state)
                    summary['jet_raw_bytes'] += artifact['raw_bytes']
                    if summary['jet_raw_bytes'] > CAPS['max_phase_jet_raw_bytes']:
                        raise packaging.Limit('max_phase_jet_raw_bytes')
                    record = dict(point=point, status=jet_result['status'], artifact=artifact)
                    outcome['jets'].append(record)
                    summary['jet_statuses'][jet_result['status']] += 1
                    assert jet_result['status'] in ('complete','resource_limit')
                    assert jet_result['caps'] == JET_CAPS
                    work, cert = jet_result['work'], jet_result['certificate']
                    assert work['bit_work'] == sum(v for k,v in work.items() if k.endswith('_bit_work'))
                    assert work['validated_terms'] == len(cert['terms'])
                    assert work['completed_terms'] == sum(x['state'] == 'complete' for x in cert['terms'])
                    assert work['completed_field_levels'] == len(jet_result['field']['polynomials'])
                    for j, term in enumerate(cert['terms']):
                        assert term['input'] == terms[j]
                    if phase == 'small':
                        assert jet_result['status'] == 'complete'
                    stage = 'independent_laurent'
                    if jet_result['status'] == 'complete':
                        actual = oracle.laurent(terms, sub['linear_form'], point, sub['prefactor_exponent'])
                        assert jet_result['field']['modulus'] == oracle.get_field().modulus
                        expected = oracle.expected(current['request'], point, points, phase == 'large')
                        assert actual == [0,0,0,expected]
                        assert jet_result['laurent_coefficients'] == actual
                        assert jet_result['negative_coefficients_zero'] is True
                        assert jet_result['laurent_constant'] == expected
                        record.update(value=expected, verified=True, reference_terms=len(oracle.prefix))
                        summary['verified_values'] += 1
                    else:
                        assert not any(key in jet_result for key in ('laurent_constant','laurent_coefficients'))
                        record.update(verified=False)
            summary.update(audit_work=dict(audit), packaging_work=dict(io))
            packaging.write_json(paths[1], summary, io, replace=True)
            print(json.dumps(dict(phase=phase, calls=summary['runner_calls'], label=current['label'],
                                  status=acquired['status'], verified=summary['verified_values'])), flush=True)
        stage = 'finalization'
        assert summary['runner_calls'] == COUNTS[phase+'_runner_calls']
        assert summary['native_work']['native_started'] <= COUNTS[phase+'_native_starts_max']
        summary.update(all_passed=True, audit_work=dict(audit), packaging_work=dict(io),
                       seconds=time.perf_counter()-started)
        bound = packaging.write_json(paths[0], summary, io)
        print(json.dumps(dict(binding=bound, closing_packaging=dict(io))))
    except Exception as error:
        summary['all_passed'] = False
        fi, fs = Counter(), {}
        failure = dict(stage=stage, error=repr(error)[:4096], case=current,
            acquired_native=acquired, acquired_jet=jet_result, artifact_attempt=state,
            summary=summary, audit_work=dict(audit), audit_active=oracle.active,
            audit_prefix=oracle.prefix, packaging_work=dict(io), no_retry=True,
            current_unattempted_points=[p for p in POLICY['points'] if current_point is None or p > current_point],
            unattempted=[x['label'] for x in cases[max(0,index+int(entered)):]] if cases else None,
            partial_summary_path=str(paths[0].relative_to(ROOT)) if paths[0].exists() else None)
        bound = bounded_blob(paths[3], failure, fi, CAPS['max_failure_bytes'], fs, True)
        print(json.dumps(dict(failure=bound, failure_packaging=dict(fi))))
        raise


def main():
    p = argparse.ArgumentParser()
    p.add_argument('phase', choices=('prepare','declare','small','large'))
    p.add_argument('--declaration', type=Path, default=DECL)
    args = p.parse_args()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare()
    else:
        run(args.phase, args.declaration)


if __name__ == '__main__':
    main()
