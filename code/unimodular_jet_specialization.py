#!/usr/bin/env python3
"""Bounded Laurent specialization of supplied signed unimodular GF terms.

This module does not acquire or certify a lattice decomposition. A completed
constant is a polynomial value only under the caller's supplied integer
identity. Importing the module runs no producer or reference arithmetic.
"""

from compact_mask_evaluator import (
    BinaryField, DEFAULT_CAPS as FIELD_CAPS, Evaluator as FieldEvaluator,
    Meter as FieldMeter, ResourceLimit, Series)


SCHEMA = 'unimodular-jet-specialization-v1'
FIELD_SOURCE_SHA256 = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
DEFAULT_CAPS = dict(FIELD_CAPS, max_terms=256, max_cache_entries=4096)
TERM_FIELDS = ('sign', 'numerator', 'rays')
EXTRA_CAPS = ('max_terms', 'max_cache_entries')


class Meter(FieldMeter):
    def __init__(self, caps=None):
        if caps is None:
            caps = {}
        if (not isinstance(caps, dict) or len(caps) > len(DEFAULT_CAPS)
                or set(caps) - set(DEFAULT_CAPS)):
            raise ValueError('unknown resource cap')
        if any(type(v) is not int or v < 0 for v in caps.values()):
            raise ValueError('caps must be nonnegative integers')
        super().__init__({k: v for k, v in caps.items() if k not in EXTRA_CAPS})
        self.caps.update({k: caps.get(k, DEFAULT_CAPS[k]) for k in EXTRA_CAPS})
        self.work.update(validated_terms=0, completed_terms=0,
                         validated_ray_lists=0, gcd_steps=0,
                         scalar_exponent_reductions=0,
                         perturbation_exponent_reductions=0,
                         cache_entries=0, cache_lookups=0, cache_hits=0,
                         cache_misses=0, singular_ray_entries=0,
                         nonsingular_ray_entries=0, lattice_points_enumerated=0,
                         signed_terms_reduced=0)


class Specializer:
    def __init__(self, required_degree, linear_form, point, terms,
                 prefactor_exponent, caps):
        self.meter = Meter(caps)
        self.required_degree = required_degree
        self.raw_linear_form = linear_form
        self.point = point
        self.raw_terms = terms
        self.prefactor_exponent = prefactor_exponent
        self.stage, self.active_term = 'validation', None
        self.field_descriptor = dict(required_degree=None, degree=None,
                                     modulus=None, polynomials=[])
        self.certificate = dict(linear_form=None, point=None,
                                prefactor_exponent=None, terms=[], rays=[],
                                scalar_powers=[], field_inverses=[])
        self.ray_cache, self.power_cache, self.inverse_cache = [], [], []
        self.field = None

    def vector(self, raw, name):
        if not isinstance(raw, (list, tuple)) or len(raw) != 3:
            raise ValueError(name + ' must have exactly three integer coordinates')
        widths = [self.meter.integer(x, name) for x in raw]
        self.meter.charge('vector_validation_bit_work', sum(widths) + 384)
        return tuple(raw), max(widths)

    def dot(self, a, b, kind):
        width_a = max(1, *(v.bit_length() for v in a))
        width_b = max(1, *(v.bit_length() for v in b))
        self.meter.integer_step(kind, width_a + width_b,
                                width_a + width_b + 3)
        return sum(x*y for x, y in zip(a, b))

    def cross(self, a, b):
        w = max(1, *(x.bit_length() for x in a+b))
        self.meter.integer_step('ray_minor_arithmetic', 2*w, 2*w+2)
        return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
                a[0]*b[1]-a[1]*b[0])

    def gcd(self, a, b):
        w = max(1, a.bit_length(), b.bit_length())
        self.meter.integer_step('gcd_sign_normalization', w, w)
        a, b = abs(a), abs(b)
        while b:
            w = max(1, a.bit_length(), b.bit_length())
            self.meter.integer_step('ray_euclidean_gcd', w, w)
            a, b = b, a % b
            self.meter.work['gcd_steps'] += 1
        return a

    def check_rays(self, rays):
        for ray in rays:
            if self.gcd(self.gcd(ray[0], ray[1]), ray[2]) != 1:
                raise ValueError('denominator ray is not primitive')
        if len(rays) == 2:
            minors = self.cross(rays[0], rays[1])
            if self.gcd(self.gcd(minors[0], minors[1]), minors[2]) != 1:
                raise ValueError('two denominator rays do not form a saturated basis')
        elif len(rays) == 3:
            determinant = self.dot(self.cross(rays[0], rays[1]), rays[2],
                                   'ray_determinant_arithmetic')
            if determinant not in (-1, 1):
                raise ValueError('denominator rays are not a unimodular basis')
        self.meter.work['validated_ray_lists'] += 1

    def validate(self):
        m = self.meter
        # Result shells and diagnostics have a fixed pre-reserved envelope.
        m.reserve(32768, certificate=True)
        m.integer(self.required_degree, 'required_degree')
        if self.required_degree < 3:
            raise ValueError('required_degree must be at least three')
        m.guard('max_field_dimension', self.required_degree)
        m.charge('field_dimension_bit_work', 256)
        self.D = 1 << (self.required_degree-1).bit_length()
        m.guard('max_field_dimension', self.D)
        self.field_descriptor.update(required_degree=self.required_degree,
                                     degree=self.D)
        # Covers fixed-length arithmetic/jet temporaries, not retained entries.
        m.guard('max_jet_order', 4)
        m.reserve(64*(self.D+m.caps['max_intermediate_bits']+256))
        m.reserve(4096*(self.D+128), coefficients=512)
        m.reserve(64*(self.D+128), certificate=True, coefficients=16)
        self.linear_form, ell_width = self.vector(self.raw_linear_form, 'linear_form')
        self.linear_form_width = ell_width
        point_width = m.integer(self.point, 'point')
        if self.point <= 0 or point_width > self.D:
            raise ValueError('point must be nonzero in the acquired field')
        pref_width = m.integer(self.prefactor_exponent, 'prefactor_exponent')
        m.reserve(4*(ell_width+point_width+pref_width+128), certificate=True)
        self.certificate.update(linear_form=list(self.linear_form), point=self.point,
                                prefactor_exponent=self.prefactor_exponent)
        if not isinstance(self.raw_terms, (list, tuple)):
            raise ValueError('terms must be a finite list or tuple')
        m.guard('max_terms', len(self.raw_terms))
        m.charge('term_container_bit_work', 128*(len(self.raw_terms)+1))
        for index, raw in enumerate(self.raw_terms):
            self.active_term = index
            if (not isinstance(raw, dict) or len(raw) != 3
                    or set(raw) != set(TERM_FIELDS)):
                raise ValueError('invalid term fields')
            if type(raw['sign']) is not int or raw['sign'] not in (-1, 1):
                raise ValueError('term sign must be +1 or -1')
            numerator, width = self.vector(raw['numerator'], 'numerator')
            if not isinstance(raw['rays'], (list, tuple)) or len(raw['rays']) > 3:
                raise ValueError('a term must have at most three denominator rays')
            rays = []
            for item in raw['rays']:
                ray, ray_width = self.vector(item, 'ray')
                width = max(width, ray_width)
                rays.append(ray)
            self.check_rays(rays)
            # Full eventual term certificate, including all fixed-length arrays.
            m.reserve(128*(self.D+width+ell_width+128),
                      certificate=True, coefficients=32)
            self.certificate['terms'].append(dict(
                id=index, input=dict(sign=raw['sign'], numerator=list(numerator),
                                     rays=[list(v) for v in rays]),
                state='validated'))
            m.work['validated_terms'] += 1
        self.active_term = None

    def lookup(self, cache, key, key_width, kind):
        m = self.meter
        m.active_operation = dict(kind='cache_lookup', cache=kind)
        # Charge a full deterministic scan, including comparisons of huge keys.
        m.charge('cache_lookup_bit_work', (len(cache)+1)*8*(key_width+128))
        m.work['cache_lookups'] += 1
        for old_key, record in cache:
            if old_key == key:
                m.work['cache_hits'] += 1
                return record
        m.work['cache_misses'] += 1
        return None

    def start_cache_entry(self, kind, bits, coefficients=0):
        m = self.meter
        m.active_operation = dict(kind='cache_reservation', cache=kind)
        m.guard('max_cache_entries', m.work['cache_entries']+1)
        m.reserve(bits, certificate=True, coefficients=coefficients)
        m.work['cache_entries'] += 1

    def scalar_power(self, exponent):
        m = self.meter
        width = max(1, exponent.bit_length())
        m.integer_step('signed_scalar_exponent_reduction', width+self.D, self.D)
        reduced = exponent % self.multiplicative_order
        m.work['scalar_exponent_reductions'] += 1
        old = self.lookup(self.power_cache, reduced, self.D, 'scalar_power')
        if old is not None:
            return old['value'], reduced, old['id']
        self.start_cache_entry('scalar_power', 8*(self.D+128), 1)
        record = dict(id=len(self.certificate['scalar_powers']),
                      reduced_exponent=reduced, state='started')
        self.certificate['scalar_powers'].append(record)
        value = self.field.power(self.point, reduced)
        m.charge('cache_commit_bit_work', 4*(self.D+128))
        record.update(value=value, state='complete')
        self.power_cache.append((reduced, record))
        return value, reduced, record['id']

    def inverse(self, value):
        assert value != 0
        old = self.lookup(self.inverse_cache, value, self.D, 'field_inverse')
        if old is not None:
            return old['value'], old['id']
        self.start_cache_entry('field_inverse', 8*(self.D+128), 2)
        record = dict(id=len(self.certificate['field_inverses']),
                      input=value, state='started')
        self.certificate['field_inverses'].append(record)
        result = self.field.inverse(value)
        self.meter.charge('cache_commit_bit_work', 4*(self.D+128))
        record.update(value=result, state='complete')
        self.inverse_cache.append((value, record))
        return result, record['id']

    def monomial(self, vector):
        m, jets = self.meter, self.jets4
        reductions = []
        for v in vector:
            width = max(1, v.bit_length())
            m.integer_step('signed_perturbation_exponent_reduction', width, 3)
            reductions.append(v % 8)
            m.work['perturbation_exponent_reductions'] += 1
        result = jets.constant(1)
        for eta, exponent in zip((1, 2, 4), reductions):
            result = jets.mul(result, jets.power(jets.linear(1, eta), exponent))
        return result, reductions

    def invert_unit(self, unit):
        assert len(unit) == 4 and unit[0]
        f = self.field
        inverse_constant, inverse_id = self.inverse(unit[0])
        result = [inverse_constant, 0, 0, 0]
        for n in range(1, 4):
            self.meter.charge('unit_inverse_control_bit_work', 16*(self.D+128))
            total = 0
            for i in range(1, n+1):
                if unit[i] and result[n-i]:
                    total = f.add(total, f.mul(unit[i], result[n-i]))
            result[n] = f.mul(inverse_constant, total) if total else 0
        return result, inverse_id

    def ray_data(self, ray):
        m = self.meter
        width = sum(max(1, v.bit_length()) for v in ray)
        old = self.lookup(self.ray_cache, ray, width, 'ray')
        if old is not None:
            return old
        self.start_cache_entry('ray',
                               64*(self.D+width+self.linear_form_width+128)+8192, 32)
        record = dict(id=len(self.certificate['rays']), ray=list(ray), state='started')
        self.certificate['rays'].append(record)
        exponent = self.dot(self.linear_form, ray, 'ray_scalar_exponent')
        record['scalar_exponent'] = exponent
        scalar, reduced, power_id = self.scalar_power(exponent)
        record.update(reduced_scalar_exponent=reduced, scalar=scalar,
                      power_id=power_id)
        perturbation, reductions = self.monomial(ray)
        record.update(perturbation_exponents_mod8=reductions,
                      perturbation_jet=perturbation)
        denominator = [self.field.mul(scalar, x) if x else 0
                       for x in perturbation]
        denominator[0] = self.field.add(1, denominator[0])
        valuation = 0 if denominator[0] else 1
        # Derived from validated primitiveness and independent eta elements.
        assert denominator[valuation] != 0
        unit = denominator[valuation:valuation+4]
        record.update(denominator_jet=denominator, valuation=valuation, unit_jet=unit)
        inverse_jet, inverse_id = self.invert_unit(unit)
        m.charge('cache_commit_bit_work', 32*(self.D+128))
        record.update(inverse_jet=inverse_jet, constant_inverse_id=inverse_id,
                      state='complete')
        self.ray_cache.append((ray, record))
        counter = 'singular_ray_entries' if valuation else 'nonsingular_ray_entries'
        m.work[counter] += 1
        return record

    def evaluate_term(self, record):
        m, f = self.meter, self.field
        self.active_term = record['id']
        record['state'] = 'started'
        raw = record['input']
        numerator = tuple(raw['numerator'])
        exponent = self.dot(self.linear_form, numerator, 'numerator_scalar_exponent')
        record['scalar_exponent'] = exponent
        scalar, reduced, power_id = self.scalar_power(exponent)
        record.update(reduced_scalar_exponent=reduced, power_id=power_id)
        perturbation, reductions = self.monomial(numerator)
        unit_product = [f.mul(scalar, x) if x else 0 for x in perturbation[:4]]
        record.update(perturbation_exponents_mod8=reductions,
                      numerator_jet=unit_product[:], ray_ids=[])
        pole_order = 0
        for ray in raw['rays']:
            item = self.ray_data(tuple(ray))
            record['ray_ids'].append(item['id'])
            pole_order += item['valuation']
            unit_product = self.jets3.mul(unit_product, item['inverse_jet'])
        assert 0 <= pole_order <= 3
        coefficients = [unit_product[e+pole_order] if e+pole_order >= 0 else 0
                        for e in (-3, -2, -1, 0)]
        # Both allowed signs become one in characteristic two. Preserve sign.
        m.charge('signed_term_reduction_bit_work', 128)
        m.work['signed_terms_reduced'] += 1
        m.charge('term_commit_bit_work', 16*(self.D+128))
        record.update(pole_order=pole_order, regularized_jet=unit_product,
                      laurent_coefficients=coefficients, state='complete')
        m.work['completed_terms'] += 1
        return coefficients

    def result_base(self, status):
        return dict(schema=SCHEMA, status=status,
                    dependency=dict(compact_mask_evaluator_sha256=FIELD_SOURCE_SHA256),
                    field=self.field_descriptor, certificate=self.certificate,
                    caps=dict(self.meter.caps), work=dict(self.meter.work),
                    stage=self.stage, active_term=self.active_term,
                    active_operation=self.meter.active_operation,
                    rejected_reservation=self.meter.rejected_reservation,
                    interpretation='A supplied integer polynomial identity is required '
                                   'to interpret the Laurent constant as its value.')

    def run(self):
        try:
            self.validate()
            # The exact frozen construction shares this same cumulative meter.
            FieldEvaluator.construct_field(self)
            self.stage = 'jet_setup'
            self.meter.integer_step('field_order_acquisition', self.D, self.D+1)
            self.multiplicative_order = (1 << self.D)-1
            self.jets4, self.jets3 = Series(self.field, 4), Series(self.field, 3)
            prefactor, pref_reduced, pref_id = self.scalar_power(self.prefactor_exponent)
            self.certificate['prefactor'] = dict(reduced_exponent=pref_reduced,
                                                 power_id=pref_id, value=prefactor)
            self.stage = 'terms'
            total = [0, 0, 0, 0]
            for record in self.certificate['terms']:
                coefficients = self.evaluate_term(record)
                total = [self.field.add(a, b) for a, b in zip(total, coefficients)]
            self.active_term = None
            self.stage = 'final_laurent_sum'
            self.certificate['sum_before_prefactor'] = total[:]
            answer = [self.field.mul(prefactor, x) if x else 0 for x in total]
            self.meter.charge('output_materialization_bit_work', 16*(self.D+128))
            self.stage = 'complete'
            self.meter.active_operation = None
            result = self.result_base('complete')
            result.update(laurent_degrees=[-3, -2, -1, 0],
                          laurent_coefficients=answer,
                          negative_coefficients_zero=not any(answer[:3]),
                          laurent_constant=answer[3])
            return result
        except ResourceLimit as exc:
            result = self.result_base('resource_limit')
            result['reason'] = str(exc)
            return result
        except ValueError as exc:
            result = self.result_base('invalid_input')
            result['reason'] = str(exc)
            return result


def specialize_unimodular_gf(required_degree, linear_form, point, terms,
                            *, prefactor_exponent=0, caps=None):
    """Specialize a supplied sum; no identity/acquisition/fingerprint assertion.

    Coefficient order is -3,-2,-1,0. A cap or invalid input returns no final
    coefficient fields; its certificate may retain completed term coefficients.
    Malformed caps raise ValueError before construction. No call uses z=0.
    """
    return Specializer(required_degree, linear_form, point, terms,
                       prefactor_exponent, caps).run()
