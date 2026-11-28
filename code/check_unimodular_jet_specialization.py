#!/usr/bin/env python3
"""Independent bounded controls; importing performs no arithmetic experiment."""

import argparse
from collections import Counter
import copy
import hashlib
import json
import math
from pathlib import Path
import time

import check_root_lift_packets as packaging
import check_compact_mask_evaluator as reference
import unimodular_jet_specialization as subject


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'code/results'
DECLARATION = RESULTS/'unimodular-jet-declaration.json'
PREPARATION = RESULTS/'unimodular-jet-preparation.json'
SOURCES = ('unimodular_jet_specialization.py', 'check_unimodular_jet_specialization.py',
           'compact_mask_evaluator.py', 'check_compact_mask_evaluator.py',
           'check_root_lift_packets.py', 'root_lift_packets.py',
           'inverse_involution_parity.py', 'check_cell_union_alignment_v2.py')
SPECIFICATIONS = ('unimodular-jet-specialization-plan.md', 'unimodular-jet-checker-plan.md')
FROZEN = {
    'unimodular_jet_specialization.py': '1448c8d7941e683f2bd57ad00e8fcd4aa2ed7d1f212b189ded1f1cd862d436cb',
    'compact_mask_evaluator.py': '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694',
    'check_compact_mask_evaluator.py': '72820bcaeaf77041340a022655056c806143a86042fa892670737f1871a8daf4',
    'check_root_lift_packets.py': '3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951',
    'root_lift_packets.py': '4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869',
    'inverse_involution_parity.py': '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23',
    'check_cell_union_alignment_v2.py': '12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458'}
AUDIT_CAPS = dict(reference.AUDIT_CAPS,
    max_field_degree=4096, max_integer_bits=65536,
    max_literal_iterations=20000, max_reference_operations=200000000,
    max_audit_bit_work=10**17, max_payload_bits=512000000)
PHASE_CAPS = dict(max_calls=200, max_summed_producer_bit_work=5*10**16,
                  large_producer_bit_work=10**16)
COUNTS = dict(small_boxes=90, small_named=10, small_invalid=20,
              small_caps=20, small_calls=140, large_wide_small_field=24,
              large_actual_fields=2, large_calls=26)
POLICY = dict(retries=0, repaired_sources=0, large_lattice_points_enumerated=0,
              shared_reference_fields=True,
              scope='Supplied rational identities and Laurent diagnostics; no lattice acquisition',
              resource='Large producer caps retained; audit or packaging failure stops phase')
BASES = (((1, 0, 0), (0, 1, 0), (0, 0, 1)),
         ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
         ((1, 1, 0), (0, 1, 1), (0, 0, 1)))


class LoadLedger:
    """Adapt frozen bounded loading to the one independent arithmetic ledger."""
    def __init__(self, audit):
        self.audit = audit

    def reserve(self, bits):
        self.audit.reserve(bits)

    def charge(self, key, amount=1, unit=1):
        self.audit.charge(key, count=amount, bit_cost=unit)


def case(label, terms, form=(3, 0, -4), point=2, degree=4, prefactor=0, **extra):
    return dict(label=label, required_degree=degree, linear_form=list(form),
                point=point, terms=terms, prefactor_exponent=prefactor, **extra)


def term(numerator=(0, 0, 0), rays=(), sign=1):
    return dict(sign=sign, numerator=list(numerator), rays=[list(v) for v in rays])


def box(label, basis, lengths, shift, form, point, degree=4, prefactor=0):
    terms = []
    for corner in range(8):
        numerator = [shift[j]+sum(lengths[i]*basis[i][j]
                     for i in range(3) if corner & (1 << i)) for j in range(3)]
        terms.append(term(numerator, basis, -1 if corner.bit_count() & 1 else 1))
    return case(label, terms, form, point, degree, prefactor,
                box=dict(basis=[list(v) for v in basis], lengths=list(lengths), shift=list(shift)))


def regular_small():
    for b, basis in enumerate(BASES):
        for f, form in enumerate(((1, 0, 0), (3, 0, -4))):
            for point in range(1, 16):
                yield box(f'box-{b}-{f}-{point}', basis, (2, 3, 2), (-2, 1, -1),
                          form, point, prefactor=-3)
    yield case('empty', [])
    yield case('positive-monomial', [term((2, 3, 1))], oracle='monomial')
    yield case('negative-monomial', [term((-7, 1, -3))], prefactor=-5, oracle='monomial')
    row = term((-1, 2, 3), BASES[0])
    yield case('cancel-pair', [row, dict(row, sign=-1)], oracle='zero')
    for rank in (1, 2, 3):
        yield case(f'uncancelled-pole-{rank}', [term(rays=BASES[0][:rank])],
                   form=(0, 0, 0), point=1, must_have_pole=True)
    yield box('zero-length-box', BASES[2], (0, 2, 3), (-1, 0, 2), (3, 0, -4), 2)
    yield case('mixed-pole', [term(), term(rays=BASES[0][:1])],
               form=(0, 0, 0), point=1, must_have_pole=True)
    yield case('saturated-pair', [term((-1, 1, 2), BASES[2][:2])])


def invalid_cases():
    base = case('invalid', [term()])
    changes = [
        ('degree-two', {'required_degree': 2}), ('zero-point', {'point': 0}),
        ('point-outside', {'point': 16}), ('negative-point', {'point': -1}),
        ('short-form', {'linear_form': [1, 2]}),
        ('boolean-form', {'linear_form': [True, 0, 0]}),
        ('nonlist-terms', {'terms': 'invalid'}),
        ('extra-term-field', {'terms': [dict(term(), extra=0)]}),
        ('zero-sign', {'terms': [term(sign=0)]}),
        ('short-numerator', {'terms': [dict(term(), numerator=[1, 2])]}),
        ('string-coordinate', {'terms': [dict(term(), numerator=['x', 0, 0])]}),
        ('too-many-rays', {'terms': [term(rays=BASES[0]+(BASES[0][0],))]}),
        ('short-ray', {'terms': [dict(term(), rays=[[1, 0]])]}),
        ('zero-ray', {'terms': [term(rays=[(0, 0, 0)])]}),
        ('nonprimitive-ray', {'terms': [term(rays=[(2, 0, 0)])]}),
        ('dependent-pair', {'terms': [term(rays=[(1, 0, 0), (1, 0, 0)])]}),
        ('nonsaturated-pair', {'terms': [term(rays=[(1, 0, 0), (1, 2, 0)])]}),
        ('nonunimodular-triple', {'terms': [term(rays=[(1, 0, 0), (0, 1, 0), (1, 0, 2)])]}),
        ('boolean-prefactor', {'prefactor_exponent': True}),
        ('unknown-cap', {'caps': {'not_a_cap': 1}, 'expected_raise': 'ValueError'})]
    for label, change in changes:
        row = copy.deepcopy(base)
        row.update(change, label='invalid-'+label, expected_status='invalid_input')
        yield row


def cap_cases():
    recipe = box('cap', BASES[0], (2, 3, 2), (-2, 1, -1), (3, 0, -4), 2, prefactor=-3)
    limits = [('max_bit_work', 0), ('max_payload_bits', 0),
        ('max_certificate_bits', 0), ('max_live_coefficients', 0),
        ('max_field_dimension', 3), ('max_integer_bits', 1),
        ('max_intermediate_bits', 2), ('max_terms', 0), ('max_jet_order', 3),
        ('max_cache_entries', 0), ('max_field_operations', 0),
        ('max_series_products', 0), ('max_cache_entries', 1), ('max_terms', 7),
        ('max_cache_entries', 2), ('max_field_operations', 1),
        ('max_field_operations', 16), ('max_series_products', 1),
        ('max_series_products', 20), ('max_bit_work', 100000)]
    for i, (name, value) in enumerate(limits):
        row = copy.deepcopy(recipe)
        row.update(label=f'cap-{i}-{name}-{value}', caps={name: value},
                   expected_status='resource_limit', expected_reason=name)
        yield row


def large_cases():
    for bits in (2048, 4096):
        lengths = ((1 << (bits-1))+1, (1 << (bits-2))+3, (1 << (bits-3))+5)
        shift = (-(1 << (bits-1))+3, (1 << (bits-2))-1, -(1 << (bits-3))-1)
        for b, basis in enumerate(BASES):
            for f, form in enumerate(((3, 0, -(1 << bits)), (1, -1, 2))):
                for point in (1, 2):
                    yield box(f'wide-{bits}-{b}-{f}-{point}', basis, lengths, shift,
                        form, point, prefactor=-(1 << (bits-1))+7)
    for degree in (2048, 4096):
        yield box(f'actual-field-{degree}', BASES[0], ((1 << (degree-1))+1, 3, 5),
                  (-(1 << degree)+3, 1, -1), (3, 0, -(1 << degree)), 1,
                  degree=degree, prefactor=-(1 << degree)+1)


def signed_power(field, point, exponent):
    field.audit.integer(exponent)
    if exponent < 0:
        return field.power(field.inverse(point), -exponent)
    return field.power(point, exponent)


def dot(a, b, audit):
    width = max(1, *(x.bit_length() for x in a+b))
    audit.charge('integer_dot_products', bit_cost=128*(width+64)**2)
    return sum(x*y for x, y in zip(a, b))


def monomial_jet(vector, field):
    """Generalized integer binomials, not producer mod-eight powering."""
    jets = reference.ReferenceJets(field, 4)
    result = jets.constant(1)
    for value, eta in zip(vector, (1, 2, 4)):
        coeff = []
        for degree in range(5):
            width = max(1, value.bit_length())
            field.audit.charge('generalized_binomials', bit_cost=128*(width+64)**2)
            choose = math.comb(value, degree) if value >= 0 else math.comb(degree-value-1, degree)
            coeff.append(field.power(eta, degree) if choose & 1 else 0)
        result = jets.mul(result, coeff)
    return result


class Replay:
    def __init__(self, audit):
        self.audit, self.fields = audit, {}
        self.coverage = Counter()

    def field(self, degree):
        self.audit.charge('reference_field_cache_lookups', bit_cost=1024)
        if degree not in self.fields:
            got_degree, chain = reference.q_polynomials(degree, self.audit)
            assert got_degree == degree
            field = reference.ReferenceField(degree, chain[-1], self.audit,
                                             coefficient_lists=degree == 4)
            self.fields[degree] = (field, chain)
        return self.fields[degree]

    def check(self, case, result, large):
        audit = self.audit
        # Bounded certificate traversal before equality/set/list operations.
        stack, objects = [(result, 0)], 0
        while stack:
            value, depth = stack.pop()
            objects += 1
            if depth > 16 or objects > 10000:
                raise reference.AuditLimit('certificate_shape')
            audit.charge('certificate_object_visits', bit_cost=256)
            if type(value) is int:
                if value.bit_length() > 16384:
                    raise reference.AuditLimit('certificate_integer_bits')
                audit.integer(value)
            elif isinstance(value, str):
                if len(value) > 4096:
                    raise reference.AuditLimit('certificate_string_length')
                audit.charge('certificate_string_bytes', len(value), 8)
            elif isinstance(value, dict):
                if len(value) > 128 or len(stack)+2*len(value) > 4096:
                    raise reference.AuditLimit('certificate_container')
                audit.charge('certificate_container_slots', 2*len(value), 128)
                stack.extend((x, depth+1) for pair in value.items() for x in pair)
            elif isinstance(value, (list, tuple)):
                if len(value) > 64 or len(stack)+len(value) > 4096:
                    raise reference.AuditLimit('certificate_container')
                audit.charge('certificate_container_slots', len(value), 128)
                stack.extend((x, depth+1) for x in value)
            else:
                assert value is None or type(value) is bool
        if result.get('status') == 'raised_invalid_caps':
            assert case.get('expected_raise') == 'ValueError'
            return dict(raised_before_meter=True)
        assert result['schema'] == subject.SCHEMA
        assert result['dependency']['compact_mask_evaluator_sha256'] == FROZEN['compact_mask_evaluator.py']
        expected_caps = dict(subject.DEFAULT_CAPS, **case.get('caps', {}))
        assert result['caps'] == expected_caps
        work, cert = result['work'], result['certificate']
        audit.charge('counter_comparisons', len(work), 256)
        assert work['bit_work'] == sum(v for k, v in work.items() if k.endswith('_bit_work'))
        assert work['field_operations_completed'] <= work['field_operations_entered']
        assert work['series_products_completed'] <= work['series_products_entered']
        assert work['certificate_bits'] <= work['payload_bits'] <= work['peak_payload_bits']
        assert work['lattice_points_enumerated'] == work['domain_points_enumerated'] == 0
        assert work['completed_field_levels'] == len(result['field']['polynomials'])
        assert work['validated_terms'] == len(cert['terms'])
        assert work['completed_terms'] == sum(r['state'] == 'complete' for r in cert['terms'])
        assert work['cache_entries'] == sum(len(cert[key]) for key in ('rays', 'scalar_powers', 'field_inverses'))
        for records in (cert['rays'], cert['scalar_powers'], cert['field_inverses']):
            assert [r['id'] for r in records] == list(range(len(records)))
            assert all(r['state'] in ('started', 'complete') for r in records)
            assert all(r['state'] == 'complete' for r in records[:-1])
        assert len({tuple(r['ray']) for r in cert['rays']}) == len(cert['rays'])
        assert len({r['reduced_exponent'] for r in cert['scalar_powers']}) == len(cert['scalar_powers'])
        assert len({r['input'] for r in cert['field_inverses']}) == len(cert['field_inverses'])
        assert [r['id'] for r in cert['terms']] == list(range(len(cert['terms'])))
        complete_terms = [r for r in cert['terms'] if r['state'] == 'complete']
        assert complete_terms == cert['terms'][:len(complete_terms)]
        for i, record in enumerate(cert['terms']):
            assert record['input'] == case['terms'][i]
        if result['status'] != 'complete':
            assert not any(k in result for k in ('laurent_constant', 'laurent_coefficients',
                                               'negative_coefficients_zero', 'laurent_degrees'))
        degree = result['field']['degree']
        if degree is None or not result['field']['polynomials']:
            assert not complete_terms and not cert['rays']
            return dict(terms=0, field_prefix_only=True)
        field, chain = self.field(degree)
        polynomials = result['field']['polynomials']
        assert [r['polynomial'] for r in polynomials] == chain[:len(polynomials)]
        assert [r['degree'] for r in polynomials] == [2 << i for i in range(len(polynomials))]
        if result['field']['modulus'] is not None:
            assert result['field']['modulus'] == chain[-1]
        point, form = case['point'], case['linear_form']
        power_values = {}
        for r in cert['scalar_powers']:
            if r['state'] == 'complete':
                expected = field.power(point, r['reduced_exponent'])
                assert expected == r['value']
                power_values[r['id']] = expected
        for r in cert['field_inverses']:
            if r['state'] == 'complete':
                assert field.inverse(r['input']) == r['value']
        jets3 = reference.ReferenceJets(field, 3)
        rays = {}
        for r in cert['rays']:
            if r['state'] != 'complete':
                continue
            exponent = dot(form, r['ray'], audit)
            assert exponent == r['scalar_exponent']
            assert exponent % ((1 << degree)-1) == r['reduced_scalar_exponent']
            assert cert['scalar_powers'][r['power_id']]['reduced_exponent'] == r['reduced_scalar_exponent']
            scalar = signed_power(field, point, exponent)
            assert scalar == r['scalar'] == power_values[r['power_id']]
            perturbation = monomial_jet(r['ray'], field)
            assert perturbation == r['perturbation_jet']
            assert r['perturbation_exponents_mod8'] == [v % 8 for v in r['ray']]
            den = [field.mul(scalar, x) for x in perturbation]
            den[0] = field.add(den[0], 1)
            assert den == r['denominator_jet']
            valuation = next(i for i, value in enumerate(den) if value)
            assert valuation in (0, 1) and valuation == r['valuation']
            unit = den[valuation:valuation+4]
            assert unit == r['unit_jet']
            assert jets3.mul(unit, r['inverse_jet']) == [1, 0, 0, 0]
            inv = cert['field_inverses'][r['constant_inverse_id']]
            assert inv['state'] == 'complete' and inv['input'] == unit[0]
            assert inv['value'] == r['inverse_jet'][0]
            rays[r['id']] = r
        assert work['singular_ray_entries'] == sum(r['valuation'] == 1 for r in rays.values())
        assert work['nonsingular_ray_entries'] == sum(r['valuation'] == 0 for r in rays.values())
        total = [0, 0, 0, 0]
        for r in complete_terms:
            numerator = r['input']['numerator']
            exponent = dot(form, numerator, audit)
            assert exponent == r['scalar_exponent']
            assert exponent % ((1 << degree)-1) == r['reduced_scalar_exponent']
            assert cert['scalar_powers'][r['power_id']]['reduced_exponent'] == r['reduced_scalar_exponent']
            scalar = signed_power(field, point, exponent)
            assert scalar == power_values[r['power_id']]
            assert r['perturbation_exponents_mod8'] == [v % 8 for v in numerator]
            num = [field.mul(scalar, x) for x in monomial_jet(numerator, field)[:4]]
            assert num == r['numerator_jet']
            assert len(r['ray_ids']) == len(r['input']['rays'])
            pole = 0
            for ray, identity in zip(r['input']['rays'], r['ray_ids']):
                cached = rays[identity]
                assert cached['ray'] == ray
                pole += cached['valuation']
                num = jets3.mul(num, cached['inverse_jet'])
            assert pole == r['pole_order'] and num == r['regularized_jet']
            expected = [num[e+pole] if e+pole >= 0 else 0 for e in (-3, -2, -1, 0)]
            assert expected == r['laurent_coefficients']
            total = [field.add(a, b) for a, b in zip(total, expected)]
            self.coverage['pole_'+str(pole)] += 1
        if result['status'] != 'complete':
            return dict(terms=len(complete_terms), checked_completed_prefix=True)
        assert len(complete_terms) == len(case['terms'])
        assert total == cert['sum_before_prefactor']
        pref = signed_power(field, point, case['prefactor_exponent'])
        assert cert['prefactor']['value'] == pref
        assert cert['prefactor']['reduced_exponent'] == case['prefactor_exponent'] % ((1 << degree)-1)
        assert power_values[cert['prefactor']['power_id']] == pref
        expected = [field.mul(pref, x) for x in total]
        assert result['laurent_degrees'] == [-3, -2, -1, 0]
        assert expected == result['laurent_coefficients']
        assert expected[3] == result['laurent_constant']
        assert (not any(expected[:3])) == result['negative_coefficients_zero']
        if case.get('must_have_pole'):
            assert any(expected[:3])
        oracle = None
        if 'box' in case:
            data = case['box']
            shift_exp = dot(form, data['shift'], audit)+case['prefactor_exponent']
            oracle = signed_power(field, point, shift_exp)
            for ray, length in zip(data['basis'], data['lengths']):
                ratio = signed_power(field, point, dot(form, ray, audit))
                if ratio == 1:
                    audit.charge('geometric_parity_oracles', bit_cost=max(1, length.bit_length()))
                    factor = length & 1
                else:
                    factor = field.mul(field.add(field.power(ratio, length), 1),
                                       field.inverse(field.add(ratio, 1)))
                oracle = field.mul(oracle, factor)
            if not large:
                literal = 0
                for i in range(data['lengths'][0]):
                    for j in range(data['lengths'][1]):
                        for k in range(data['lengths'][2]):
                            audit.charge('literal_iterations', bit_cost=1024)
                            vector = [data['shift'][a]+sum(t*data['basis'][b][a]
                                      for b, t in enumerate((i, j, k))) for a in range(3)]
                            exponent = dot(form, vector, audit)+case['prefactor_exponent']
                            literal = field.add(literal, signed_power(field, point, exponent))
                assert literal == oracle
        elif case.get('oracle') == 'zero' or not case['terms']:
            oracle = 0
        elif case.get('oracle') == 'monomial':
            oracle = signed_power(field, point,
                     dot(form, case['terms'][0]['numerator'], audit)+case['prefactor_exponent'])
        if oracle is not None:
            assert not any(expected[:3]) and expected[3] == oracle
            self.coverage['independent_polynomial_oracles'] += 1
        return dict(terms=len(complete_terms), polynomial_oracle=oracle,
                    negative_coefficients_zero=not any(expected[:3]))


def design(io):
    sources = {name: packaging.binding(ROOT/'code'/name, io) for name in SOURCES}
    for name, digest in FROZEN.items():
        assert sources[name]['sha256'] == digest
    return dict(schema='unimodular-jet-declaration-v1', sources=sources,
                specifications={name: packaging.binding(ROOT/'notes'/name, io) for name in SPECIFICATIONS},
                producer_defaults=subject.DEFAULT_CAPS, audit_caps=AUDIT_CAPS,
                packaging_caps=packaging.CAPS, phase_caps=PHASE_CAPS,
                counts=COUNTS, policy=POLICY,
                metadata_preparation=packaging.binding(PREPARATION, io))


def prepare():
    directory = RESULTS/'unimodular-jet-preparation-artifacts'
    failure_path = RESULTS/'unimodular-jet-preparation-failure.json'
    if any(p.exists() for p in (PREPARATION, Path(str(PREPARATION)+'.pending'),
                               directory, failure_path)):
        raise FileExistsError('preparation destination must be fresh')
    directory.mkdir()
    io, checks = Counter(), []
    attempt, audit, path = Counter(), None, None
    try:
        for i, payload in enumerate((dict(seconds=0.125, exponent=-(1 << 8191)),
                                      dict(status='failure', prefix=[None, True, False]))):
            path = directory/f'roundtrip-{i}.json'
            bound = packaging.write_json(path, payload, io)
            audit = reference.Audit(AUDIT_CAPS)
            assert packaging.load(path, LoadLedger(audit)) == payload
            checks.append(dict(kind='roundtrip', binding=bound, loading_work=dict(audit)))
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
            packaging.encode(dict(payload='x'*100), attempt, 16)
        except packaging.Limit:
            checks.append(dict(kind='byte_cap', work=dict(attempt)))
        else:
            raise AssertionError('byte cap not reached')
        result = dict(schema='unimodular-jet-preparation-v1', checks=checks,
                      producer_calls=0, reference_arithmetic_calls=0,
                      packaging_work=dict(io),
                      sources={n: packaging.binding(ROOT/'code'/n, io) for n in SOURCES})
        result['packaging_work'] = dict(io)
        bound = packaging.write_json(PREPARATION, result, io)
        print(json.dumps(dict(binding=bound, closing_packaging_work=dict(io))))
    except Exception as error:
        failure_io = Counter()
        failure = dict(schema='unimodular-jet-preparation-failure-v1',
                       error=repr(error)[:4096], checks=checks,
                       producer_calls=0, reference_arithmetic_calls=0,
                       packaging_work=dict(io), current_attempt_work=dict(attempt),
                       current_loading_work=dict(audit) if audit is not None else None,
                       current_path=str(path.relative_to(ROOT)) if path is not None else None,
                       artifacts_directory=str(directory.relative_to(ROOT)), no_retry=True)
        packaging.write_json(failure_path, failure, failure_io, failure=True)
        print(json.dumps(dict(failure_packaging_work=dict(failure_io))))
        raise


def declare():
    if DECLARATION.exists():
        raise FileExistsError('declaration destination must be fresh')
    io = Counter()
    bound = packaging.write_json(DECLARATION, design(io), io)
    print(json.dumps(dict(binding=bound, preparation_work=dict(io))))


def fresh(phase):
    stem = RESULTS/f'unimodular-jet-{phase}'
    paths = [Path(str(stem)+suffix) for suffix in
             ('.json', '-progress.json', '-progress.json.pending', '-failure.json', '-artifacts')]
    if any(path.exists() for path in paths):
        raise FileExistsError('all phase destinations must be fresh')
    return stem


def run(phase, declaration_path):
    stem = fresh(phase)
    audit, io = reference.Audit(AUDIT_CAPS), Counter()
    loader = LoadLedger(audit)
    replay, archive = Replay(audit), None
    cases, current, result = None, None, None
    index, entered, stage = -1, False, 'declaration'
    started = time.perf_counter()
    summary = dict(schema='unimodular-jet-controls-v1', phase=phase, calls=0,
                   statuses=Counter(), producer_work=Counter(), outcomes=[], all_checks_passed=False)
    try:
        declaration = packaging.load(declaration_path, loader)
        assert declaration == design(io)
        summary['declaration'] = packaging.binding(declaration_path, io)
        if phase == 'large':
            small_path = RESULTS/'unimodular-jet-small.json'
            small = packaging.load(small_path, loader, packaging.CAPS['max_verified_summary_bytes'])
            assert small['all_checks_passed'] and small['calls'] == COUNTS['small_calls']
            assert small['statuses'] == dict(complete=100, invalid_input=19,
                                             raised_invalid_caps=1, resource_limit=20)
            assert small['declaration'] == summary['declaration']
            for chunk in small['archive']['chunks']:
                assert packaging.binding(ROOT/chunk['path'], io) == {
                    k: chunk[k] for k in ('path', 'bytes', 'sha256')}
            summary['successful_small'] = packaging.binding(small_path, io)
        stage = 'recipe_acquisition'
        audit.reserve(192000000)
        audit.charge('recipe_acquisition', bit_cost=10**9 if phase == 'large' else 10**7)
        cases = list(large_cases()) if phase == 'large' else (
                list(regular_small())+list(invalid_cases())+list(cap_cases()))
        assert len(cases) == COUNTS[phase+'_calls']
        if phase == 'large':
            for row in cases:
                row['caps'] = dict(max_bit_work=PHASE_CAPS['large_producer_bit_work'])
        archive = packaging.Archive(Path(str(stem)+'-artifacts'), io)
        for index, current in enumerate(cases):
            result, entered = None, False
            stage = 'producer'
            if summary['calls'] >= PHASE_CAPS['max_calls']:
                raise reference.AuditLimit('max_calls')
            summary['calls'] += 1
            entered = True
            tick = time.perf_counter()
            try:
                result = subject.specialize_unimodular_gf(current['required_degree'],
                    current['linear_form'], current['point'], current['terms'],
                    prefactor_exponent=current['prefactor_exponent'], caps=current.get('caps'))
            except ValueError as error:
                if current.get('expected_raise') != 'ValueError':
                    raise
                result = dict(status='raised_invalid_caps', reason=str(error), work={})
            producer_seconds = time.perf_counter()-tick
            for key, value in result['work'].items():
                if key not in ('payload_bits', 'peak_payload_bits', 'certificate_bits',
                               'live_coefficients', 'peak_live_coefficients'):
                    summary['producer_work'][key] += value
            if summary['producer_work']['bit_work'] > PHASE_CAPS['max_summed_producer_bit_work']:
                raise reference.AuditLimit('max_summed_producer_bit_work')
            stage = 'independent_replay'
            if current.get('expected_raise'):
                assert result['status'] == 'raised_invalid_caps'
            elif phase == 'large':
                assert result['status'] in ('complete', 'resource_limit')
            else:
                assert result['status'] == current.get('expected_status', 'complete')
            if 'expected_reason' in current:
                assert result['reason'] == current['expected_reason']
            checked = replay.check(current, result, phase == 'large')
            stage = 'archive'
            archive.emit(dict(index=index, case=current, result=result, checked=checked,
                              producer_seconds=producer_seconds))
            summary['statuses'][result['status']] += 1
            summary['outcomes'].append(dict(label=current['label'], status=result['status'],
                constant=result.get('laurent_constant'),
                negative_coefficients_zero=result.get('negative_coefficients_zero'),
                producer_bit_work=result['work'].get('bit_work', 0), producer_seconds=producer_seconds))
            if index % 16 == 15 or phase == 'large':
                summary.update(audit_work=dict(audit), packaging_work=dict(io), coverage=dict(replay.coverage))
                packaging.write_json(Path(str(stem)+'-progress.json'), summary, io, replace=True)
                print(json.dumps(dict(phase=phase, calls=summary['calls'], label=current['label'])), flush=True)
        stage = 'finalization'
        if phase == 'small':
            assert all(replay.coverage['pole_'+str(i)] for i in range(4))
        summary.update(all_checks_passed=True, archive=archive.finish(),
                       audit_work=dict(audit), packaging_work=dict(io),
                       coverage=dict(replay.coverage), seconds=time.perf_counter()-started)
        bound = packaging.write_json(Path(str(stem)+'.json'), summary, io)
        print(json.dumps(dict(binding=bound, final_packaging_work=dict(io))), flush=True)
    except Exception as error:
        summary['all_checks_passed'] = False
        failure = dict(schema='unimodular-jet-failure-v1', stage=stage,
            error=repr(error)[:4096], case=current, acquired_result=result,
            current_call_entered=entered, summary=summary,
            unattempted=[r['label'] for r in cases[max(0, index+int(entered)):]] if cases is not None else None,
            audit_work=dict(audit), coverage=dict(replay.coverage), no_retry=True,
            seconds=time.perf_counter()-started)
        if archive is not None:
            try:
                failure['archive_prefix'] = archive.finish()
            except Exception as closing:
                failure['archive_finalization_error'] = repr(closing)[:1024]
                failure['archive_partial_chunks'] = archive.chunks
                failure['archive_active_path'] = str(archive.path.relative_to(ROOT)) if hasattr(archive, 'path') else None
        failure['packaging_work'] = dict(io)
        failure_io = Counter()
        summary_path = Path(str(stem)+'.json')
        if summary_path.exists():
            failure['partial_summary_path'] = str(summary_path.relative_to(ROOT))
        packaging.write_json(Path(str(stem)+'-failure.json'), failure, failure_io, failure=True)
        print(json.dumps(dict(failure_packaging_work=dict(failure_io))), flush=True)
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=('prepare', 'declare', 'small', 'large'))
    parser.add_argument('--declaration', type=Path, default=DECLARATION)
    args = parser.parse_args()
    if args.phase == 'prepare':
        prepare()
    elif args.phase == 'declare':
        declare()
    else:
        run(args.phase, args.declaration)


if __name__ == '__main__':
    main()
