#!/usr/bin/env python3
"""Bounded partial-feature root readout with one shared binary fingerprint.

Importing this module runs no experiment. Positive readouts are conditional
on a faithful fingerprint and the explicitly supplied known-row premises.
The public entry draws once from Random(seed); the private fixed-probe
entry is solely an independent-checker interface and carries no random
error guarantee. Frozen compact-mask arithmetic is imported unchanged.
"""

import random

import compact_mask_evaluator as gf


SCHEMA = 'compact-feature-readout-v1'
GF_SOURCE_SHA = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
FEATURE_FIELDS = ('modulus', 'slope', 'offset', 'lo', 'hi')
TARGET_FIELDS = ('left', 'right', 'outputs')
KNOWN_FIELDS = ('terms', 'value', 'label', 'premise')
DEFAULT_CAPS = dict(
    max_word_bits=8192, max_integer_bits=16384, max_seed_bits=256,
    max_input_features=512, max_catalogue_features=1024, max_pivots=2,
    max_target_terms=4096, max_outputs=16, max_known_rows=64,
    max_known_terms=4096, max_generators=128, max_field_dimension=8192,
    max_gf_calls=16, max_gf_batch_size=128,
    max_gf_bit_work=10**18, max_gf_field_operations=1000000,
    max_gf_frames=100000, max_gf_series_products=1000000,
    max_gf_helper_payload_bits=4000000000,
    max_tensor_coordinates=262144, max_equations=20000,
    max_root_trials=200000, max_string_chars=4096,
    max_certificate_bits=6000000000, max_payload_bits=8000000000,
    max_bit_work=10**18)


class ResourceLimit(Exception):
    pass


class InconsistentSample(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if (not isinstance(caps, dict) or len(caps) > len(self.caps) or
                    set(caps) - set(self.caps)):
                raise ValueError('unknown cap')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError('caps must be nonnegative integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
            certificate_bits=0, validated_features=0, validated_targets=0,
            validated_known_rows=0, known_terms=0, catalogue_features=0,
            feature_lookup_tests=0, image_acquisitions=0, modular_inverses=0,
            gf_calls=0, gf_completed_calls=0, gf_adopted_calls=0, gf_selected_work=0,
            gf_field_operations=0, gf_frames=0, gf_series_products=0,
            sampled_features=0, feature_basis_dimension=0,
            root_trials=0, committed_root_levels=0, completed_root_targets=0,
            tensor_products=0, equations=0, equation_reductions=0,
            basis_tests=0, basis_xors=0, completed_menus=0,
            literal_domain_points=0)
        self.active = None
        self.rejected = None

    def guard(self, key, value):
        if value > self.caps[key]:
            self.rejected = dict(cap=key, requested=value, limit=self.caps[key])
            raise ResourceLimit(key)

    def charge(self, key, value):
        assert type(value) is int and value >= 0
        self.work[key] = self.work.get(key, 0) + value
        self.work['bit_work'] += value
        self.guard('max_bit_work', self.work['bit_work'])

    def reserve(self, bits, *, certificate=True, helper_claim=False):
        self.guard('max_payload_bits', self.work['payload_bits'] + bits)
        if certificate:
            self.guard('max_certificate_bits', self.work['certificate_bits'] + bits)
        if not helper_claim:
            self.charge('storage_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], self.work['payload_bits'])
        if certificate:
            self.work['certificate_bits'] += bits

    def release(self, bits, *, certificate=False):
        self.work['payload_bits'] -= bits
        if certificate:
            self.work['certificate_bits'] -= bits
        assert 0 <= self.work['certificate_bits'] <= self.work['payload_bits']

    def integer(self, value, label):
        if type(value) is not int:
            raise ValueError(label + ' must be an integer')
        width = max(1, value.bit_length())
        self.guard('max_integer_bits', width)
        self.charge('validation_bit_work', width + 128)
        return width

    def text(self, value, label):
        if not isinstance(value, str):
            raise ValueError(label + ' must be a string')
        self.guard('max_string_chars', len(value))
        self.charge('validation_bit_work', 32*len(value)+128)


class Reader:
    def __init__(self, N, bits, features, target_terms, output_count, pivots,
                 probe_seed, known_rows, caps, test_probe=None):
        self.N, self.bits, self.q = N, bits, output_count
        self.raw_features, self.raw_targets = features, target_terms
        self.raw_pivots, self.raw_known = pivots, known_rows
        self.seed, self.test_probe = probe_seed, test_probe
        self.meter = Meter(caps)
        self.stage = 'validation'
        self.cert = dict(inputs=dict(features=[], target_terms=[], known_rows=[], pivots=[]),
            catalogue=[], images=[], scale_box=[], root_scales=[],
            generators={}, gf_batches=[], feature_basis=[], coordinates=[],
            roots=[], marginals=[], equations=[], menus={})
        self.probe = None
        self.field_dimension = None
        self.field_modulus = None
        self.catalogue = []
        self.input_ids = []
        self.bases = {'baseline': [], 'enriched': []}
        self.contradiction = None

    def integer_work(self, kind, multiplier=1, width=None):
        width = self.bits if width is None else width
        self.meter.active = dict(kind=kind, width=width)
        self.meter.charge('integer_bit_work', multiplier*32*(width+128)**2)

    @staticmethod
    def fields(raw, expected):
        if (not isinstance(raw, dict) or len(raw) != len(expected) or
                set(raw) != set(expected)):
            raise ValueError('invalid record fields')

    @staticmethod
    def sequence(value, label):
        if not isinstance(value, (list, tuple)):
            raise ValueError(label + ' must be a finite list or tuple')

    def validate(self):
        meter = self.meter
        meter.reserve(65536)
        nwidth = meter.integer(self.N, 'N')
        meter.integer(self.bits, 'bits'); meter.integer(self.q, 'output_count')
        meter.integer(self.seed, 'probe_seed')
        if self.N % 2 != 1 or self.bits < 1 or self.q < 1 or self.seed < 0:
            raise ValueError('odd N, positive bits/outputs and nonnegative seed required')
        meter.guard('max_word_bits', self.bits)
        meter.guard('max_outputs', self.q)
        meter.guard('max_seed_bits', self.seed.bit_length())
        self.global_scratch = 128*(nwidth+self.bits+meter.caps['max_field_dimension']+256)
        meter.reserve(self.global_scratch, certificate=False)
        self.integer_work('modulus_and_numerator', width=max(nwidth, self.bits))
        self.M, self.P = 1 << self.bits, 1 << (self.bits-1)
        self.numerator = self.N % self.M
        for value, label, key in (
            (self.raw_features, 'features', 'max_input_features'),
            (self.raw_targets, 'target_terms', 'max_target_terms'),
            (self.raw_known, 'known_rows', 'max_known_rows')):
            self.sequence(value, label); meter.guard(key, len(value))
        self.sequence(self.raw_pivots, 'pivots')
        meter.guard('max_pivots', len(self.raw_pivots))
        for number, raw in enumerate(self.raw_features):
            meter.active = dict(kind='feature_validation', index=number)
            self.fields(raw, FEATURE_FIELDS)
            widths = [meter.integer(raw[key], key) for key in FEATURE_FIELDS]
            p, a, b, lo, hi = (raw[key] for key in FEATURE_FIELDS)
            self.integer_work('feature_domain', width=max(widths))
            if not (0 < p <= self.P and self.P % p == 0 and 0 <= a < p and
                    0 <= b < p and 0 <= lo <= hi <= p and (p == 1 or a % 2 == 1)):
                raise ValueError('feature requires p dividing P and reduced unit slope')
            meter.reserve(sum(widths)+2048)
            self.cert['inputs']['features'].append(dict(raw))
            meter.work['validated_features'] += 1
        for number, raw in enumerate(self.raw_targets):
            meter.active = dict(kind='target_validation', index=number)
            self.fields(raw, TARGET_FIELDS)
            for key in TARGET_FIELDS:
                meter.integer(raw[key], key)
            if not (0 <= raw['left'] < len(self.raw_features) and
                    0 <= raw['right'] < len(self.raw_features) and
                    0 < raw['outputs'] and raw['outputs'].bit_length() <= self.q):
                raise ValueError('invalid target feature index or output vector')
            meter.reserve(self.q+2048)
            self.cert['inputs']['target_terms'].append(dict(raw))
            meter.work['validated_targets'] += 1
        pivot_ids = []
        for index in self.raw_pivots:
            meter.integer(index, 'pivot')
            if not 0 <= index < len(self.raw_features) or index in pivot_ids:
                raise ValueError('invalid or repeated pivot index')
            pivot_ids.append(index)
        self.cert['inputs']['pivots'] = pivot_ids
        for number, raw in enumerate(self.raw_known):
            meter.active = dict(kind='known_row_validation', index=number)
            self.fields(raw, KNOWN_FIELDS)
            meter.integer(raw['value'], 'known value')
            meter.text(raw['label'], 'known label'); meter.text(raw['premise'], 'known premise')
            if raw['value'] not in (0, 1):
                raise ValueError('known value must be binary')
            self.sequence(raw['terms'], 'known terms')
            meter.guard('max_known_terms', meter.work['known_terms']+len(raw['terms']))
            meter.reserve(32*(len(raw['label'])+len(raw['premise']))+2048+512*len(raw['terms']))
            terms = []
            for term in raw['terms']:
                self.sequence(term, 'known term')
                if len(term) != 2:
                    raise ValueError('known term is a pair')
                for index in term:
                    meter.integer(index, 'known feature index')
                    if not 0 <= index < len(self.raw_features):
                        raise ValueError('known feature index out of range')
                terms.append(list(term)); meter.work['known_terms'] += 1
            self.cert['inputs']['known_rows'].append(dict(terms=terms, value=raw['value'],
                label=raw['label'], premise=raw['premise']))
            meter.work['validated_known_rows'] += 1

    def intern(self, feature):
        p, a, b, lo, hi = feature
        if lo == hi:
            feature = (1, 0, 0, 0, 0)
        elif lo == 0 and hi == p:
            feature = (1, 0, 0, 0, 1)
        for number, old in enumerate(self.catalogue):
            self.meter.charge('catalogue_key_bit_work', 5*(self.bits+128))
            self.meter.work['feature_lookup_tests'] += 1
            if old == feature:
                return number
        self.meter.guard('max_catalogue_features', len(self.catalogue)+1)
        self.meter.reserve(5*(self.bits+128)+2048)
        number = len(self.catalogue)
        self.catalogue.append(feature)
        self.cert['catalogue'].append(dict(id=number, **dict(zip(FEATURE_FIELDS, feature))))
        self.meter.work['catalogue_features'] += 1
        return number

    def inverse(self, scale):
        self.integer_work('unit_inverse', multiplier=self.bits+1)
        answer = pow(scale, -1, self.M)
        assert scale*answer % self.M == 1
        self.meter.work['modular_inverses'] += 1
        return answer

    def image(self, feature_id, scale, inverse):
        self.integer_work('feature_image', multiplier=3)
        p, a, b, lo, hi = self.catalogue[feature_id]
        image = (p, a*inverse % p, (a*((inverse-1)//2)+b) % p, lo, hi)
        result = self.intern(image)
        self.meter.reserve(4*(self.bits+128)+1024)
        self.cert['images'].append(dict(source=feature_id, scale=scale, inverse=inverse, result=result))
        self.meter.work['image_acquisitions'] += 1
        return result

    def append_unique(self, values, value):
        self.meter.charge('index_scan_bit_work', (len(values)+1)*128)
        if value not in values:
            self.meter.guard('max_generators', len(values)+1)
            values.append(value)

    def acquire_catalogue(self):
        self.stage = 'catalogue'
        self.one = self.intern((1, 0, 0, 0, 1))
        self.meter.guard('max_generators', 1)
        for raw in self.cert['inputs']['features']:
            self.input_ids.append(self.intern(tuple(raw[key] for key in FEATURE_FIELDS)))
        self.cert['input_catalogue_ids'] = list(self.input_ids)
        powers = []
        for base in (3, 5, 7):
            self.integer_work('scale_generator_reduction')
            scale = base % self.M
            powers.append((self.inverse(scale), 1, scale))
        scales = []
        for i in range(3):
            for j in range(3):
                for h in range(3):
                    self.integer_work('scale_box_product', multiplier=3)
                    scale = powers[0][i]*powers[1][j]*powers[2][h] % self.M
                    self.meter.charge('scale_key_bit_work', (len(scales)+1)*(self.bits+128))
                    if scale not in scales:
                        scales.append(scale)
                        self.meter.reserve(self.bits+1024)
                        self.cert['scale_box'].append(dict(scale=scale, exponents=[i-1,j-1,h-1]))
        base_generators, enriched = [self.one], [self.one]
        for pivot in self.cert['inputs']['pivots']:
            self.append_unique(base_generators, self.input_ids[pivot])
        for scale in scales:
            inverse = self.inverse(scale)
            for pivot in self.cert['inputs']['pivots']:
                self.append_unique(enriched, self.image(self.input_ids[pivot], scale, inverse))
        assert all(g in enriched for g in base_generators)
        self.generators = dict(baseline=base_generators, enriched=enriched)
        self.cert['generators'] = {key:list(values) for key,values in self.generators.items()}
        rootscales = []
        self.root_images = []
        for base in (1, 3, 5, 7):
            self.integer_work('root_scale_reduction')
            scale = base % self.M
            if scale in rootscales:
                continue
            rootscales.append(scale)
            inverse = self.inverse(scale)
            images = [self.image(g, scale, inverse) for g in enriched]
            self.root_images.append(images)
            self.meter.reserve(2*(self.bits+128)+128*len(images)+1024)
            self.cert['root_scales'].append(dict(scale=scale, inverse=inverse, generator_images=images))
        self.K = len(self.catalogue)
        self.meter.charge('catalogue_preflight_bit_work', 1024*(self.K+self.bits+1))
        self.planned_equations = (2*self.K+len(self.cert['inputs']['known_rows'])+
            len(self.root_images)*len(enriched)*(len(enriched)+1)//2)
        self.meter.guard('max_equations', self.planned_equations)
        self.cert['planned_equations'] = self.planned_equations
        self.required_degree = max(2, self.K+self.bits+128,
            self.bits+3*(self.bits+1).bit_length()+128)
        self.field_dimension = 1 << (self.required_degree-1).bit_length()
        self.meter.guard('max_field_dimension', self.field_dimension)

    def fingerprint(self):
        self.stage = 'fingerprint'
        meter = self.meter
        meter.active = dict(kind='probe_acquisition', degree=self.field_dimension)
        meter.reserve(self.field_dimension+32768)
        meter.charge('probe_bit_work', 1048576+8*(self.field_dimension+self.seed.bit_length()+128))
        if self.test_probe is None:
            point = random.Random(self.seed).getrandbits(self.field_dimension)
            source = 'seeded_random'
        else:
            meter.integer(self.test_probe, 'test_probe')
            point = self.test_probe
            source = 'test_supplied'
            if point < 0 or point.bit_length() > self.field_dimension:
                raise ValueError('test probe outside field')
        self.probe = dict(source=source, seed=self.seed, point=point,
            field_degree=self.field_dimension, catalogue_count=self.K,
            required_degree=self.required_degree,
            ideal_uniform_false_dependency_exponent=(self.K+self.bits-self.field_dimension
                if self.test_probe is None else None),
            law='Ideal uniform field sampling is a theorem premise; fixed seeded controls do not establish it.')
        batch_size = min(128, meter.caps['max_gf_batch_size'])
        if batch_size == 0:
            meter.guard('max_gf_batch_size', 1)
        values = []
        for start in range(0, self.K, batch_size):
            meter.active = dict(kind='gf_batch_preflight', start=start)
            meter.guard('max_gf_calls', meter.work['gf_calls']+1)
            stop = min(self.K, start+batch_size)
            meter.reserve((stop-start)*(8*(self.bits+self.field_dimension+128)+2048), certificate=False)
            request_scratch = (stop-start)*(8*(self.bits+self.field_dimension+128)+2048)
            helper_caps = dict(gf.DEFAULT_CAPS)
            helper_caps.update(max_field_dimension=meter.caps['max_field_dimension'],
                max_requests=batch_size,
                max_bit_work=min(gf.DEFAULT_CAPS['max_bit_work'],
                    max(0,meter.caps['max_gf_bit_work']-meter.work['gf_selected_work']),
                    max(0,meter.caps['max_bit_work']-meter.work['bit_work'])),
                max_field_operations=max(0,meter.caps['max_gf_field_operations']-meter.work['gf_field_operations']),
                max_frames=max(0,meter.caps['max_gf_frames']-meter.work['gf_frames']),
                max_series_products=max(0,meter.caps['max_gf_series_products']-meter.work['gf_series_products']),
                max_payload_bits=min(gf.DEFAULT_CAPS['max_payload_bits'],meter.caps['max_gf_helper_payload_bits']))
            claim = helper_caps['max_payload_bits']+65536
            try:
                meter.reserve(claim, helper_claim=True)
                requests = [dict(kind='mask', L0=0, U0=self.P, modulus=p,
                    slope=a, offset=b, L1=lo, U1=hi, point=point)
                    for p,a,b,lo,hi in self.catalogue[start:stop]]
                record = dict(id=len(self.cert['gf_batches']), start=start, stop=stop,
                    state='entered', helper_caps=helper_caps)
                self.cert['gf_batches'].append(record)
                meter.work['gf_calls'] += 1
                result = gf.evaluate_batch(self.required_degree, requests, caps=helper_caps)
                record.update(state='returned', result=result)
                if result['status'] == 'complete':
                    meter.work['gf_completed_calls'] += 1
                # The paid helper result is attached before any outer guard.
                retained = result['work']['payload_bits']+65536
                assert retained <= claim
                meter.release(claim-retained, certificate=True)
                meter.work['gf_selected_work'] += result['work']['bit_work']
                meter.work['gf_field_operations'] += result['work']['field_operations_entered']
                meter.work['gf_frames'] += result['work']['frames']
                meter.work['gf_series_products'] += result['work']['series_products_entered']
                meter.charge('gf_helper_bit_work', result['work']['bit_work'])
                if result['status'] != 'complete':
                    raise ResourceLimit('gf:'+result['reason'])
                modulus = result['field']['modulus']
                if self.field_modulus is None:
                    self.field_modulus = modulus
                assert modulus == self.field_modulus and result['field']['degree'] == self.field_dimension
                meter.reserve((stop-start)*(self.field_dimension+128))
                values.extend(result['values'])
                meter.work['sampled_features'] += stop-start
                record['state'] = 'adopted'
                meter.work['gf_adopted_calls'] += 1
            finally:
                meter.release(request_scratch)
        self.sampled_values = values
        self.cert['sampled_values'] = values

    def feature_coordinates(self):
        self.stage = 'feature_coordinates'
        basis, coordinates = [], []
        meter, D = self.meter, self.field_dimension
        for feature_id, initial in enumerate(self.sampled_values):
            meter.active = dict(kind='feature_coordinate', feature=feature_id)
            meter.reserve(D+4*self.K+2048)
            value, coordinate = initial, 0
            for item in basis:
                meter.charge('feature_elimination_bit_work', D+2*self.K+128)
                if (value >> item['pivot']) & 1:
                    value ^= item['remainder']; coordinate ^= item['coordinate']
            if value:
                index = len(basis)
                entry = dict(pivot=value.bit_length()-1, remainder=value,
                    coordinate=coordinate ^ (1 << index), feature=feature_id, index=index)
                position = 0
                while position < len(basis) and basis[position]['pivot'] > entry['pivot']:
                    meter.charge('feature_basis_index_bit_work', 128); position += 1
                basis.insert(position, entry)
                coordinate = 1 << index
                self.cert['feature_basis'].append(entry)
            coordinates.append(coordinate)
        self.coords = coordinates
        self.d = len(basis)
        meter.work['feature_basis_dimension'] = self.d
        self.dimension = self.d*self.d
        meter.guard('max_tensor_coordinates', self.dimension)
        self.cert['coordinates'] = coordinates
        self.cert['tensor_dimension'] = self.dimension

    def membership(self, feature, physical):
        self.integer_work('root_membership', multiplier=3)
        p,a,b,lo,hi = self.catalogue[feature]
        return int(lo <= (a*((physical-1)//2)+b) % p < hi)

    def roots(self):
        self.stage = 'roots'
        for number, scale in enumerate(self.cert['root_scales']):
            self.integer_work('root_target', multiplier=3)
            target = scale['inverse']*self.numerator % self.M
            self.meter.reserve(2*(self.bits+128)+2048)
            record = dict(id=number, scale=scale['scale'], target=target,
                levels=[], state='lifting', generator_membership=[])
            self.cert['roots'].append(record)
            roots = [0]
            for width in range(1, self.bits+1):
                self.meter.active = dict(kind='root_level', target_id=number, width=width)
                self.meter.reserve(8*(width+128)+2048)
                self.integer_work('root_modulus', width=width)
                modulus, half = 1 << width, 1 << (width-1)
                candidates = []
                for root in roots:
                    for value in (root, root+half):
                        self.meter.guard('max_root_trials', self.meter.work['root_trials']+1)
                        self.integer_work('root_candidate', multiplier=3, width=width)
                        self.meter.work['root_trials'] += 1
                        if value*value % modulus == target % modulus:
                            candidates.append(value)
                self.meter.charge('root_sort_bit_work', 128*(width+128))
                roots = sorted(candidates)
                assert len(roots) <= 4
                record['levels'].append(dict(bits=width, roots=list(roots)))
                self.meter.work['committed_root_levels'] += 1
            record['roots'] = roots
            for generator in self.generators['enriched']:
                self.meter.reserve(2048)
                hits = [index for index,root in enumerate(roots) if self.membership(generator,root)]
                record['generator_membership'].append(dict(generator=generator,hits=hits,parity=len(hits)&1))
            record['state'] = 'complete'
            self.meter.work['completed_root_targets'] += 1

    def tensor(self, left, right):
        self.meter.active = dict(kind='tensor_product', dimension=self.dimension)
        self.meter.charge('tensor_bit_work', (left.bit_count()+1)*(self.dimension+self.d+128))
        self.meter.work['tensor_products'] += 1
        answer, remaining = 0, left
        while remaining:
            index = (remaining & -remaining).bit_length()-1
            answer ^= right << (index*self.d)
            remaining &= remaining-1
        return answer

    def reduce(self, row, value, proof, basis):
        for old in basis:
            self.meter.charge('row_reduction_bit_work', self.dimension+2*self.meter.caps['max_equations']+256)
            self.meter.work['basis_tests'] += 1
            if (row >> old['pivot']) & 1:
                row ^= old['row']; value ^= old['value']; proof ^= old['proof']
                self.meter.work['basis_xors'] += 1
        return row,value,proof

    def equation(self, kind, row, value, details, baseline):
        meter = self.meter
        meter.active = dict(kind='equation_preflight', equation_kind=kind)
        meter.guard('max_equations', len(self.cert['equations'])+1)
        number = len(self.cert['equations'])
        meter.reserve(6*(self.dimension+meter.caps['max_equations']+1024)+8192)
        record = dict(id=number, kind=kind, row=row, value=value, details=details,
            menus=['baseline','enriched'] if baseline else ['enriched'], reductions={})
        self.cert['equations'].append(record); meter.work['equations'] += 1
        for menu in record['menus']:
            meter.active = dict(kind='equation_reduction', equation=number, menu=menu)
            reduced,rhs,proof = self.reduce(row,value,1 << number,self.bases[menu])
            result = dict(row=reduced,value=rhs,proof=proof)
            record['reductions'][menu] = result
            meter.work['equation_reductions'] += 1
            if reduced == 0:
                if rhs:
                    self.contradiction = dict(menu=menu,equation=number,proof=proof)
                    raise InconsistentSample('zero coefficient row has nonzero right-hand side')
                result['kind'] = 'dependent'
            else:
                entry = dict(row=reduced,value=rhs,proof=proof,pivot=reduced.bit_length()-1,equation=number)
                position = 0
                while position < len(self.bases[menu]) and self.bases[menu][position]['pivot'] > entry['pivot']:
                    meter.charge('row_basis_index_bit_work',128);position += 1
                self.bases[menu].insert(position,entry)
                result.update(kind='basis',pivot=entry['pivot'])

    def acquire_equations(self):
        self.stage = 'equations'
        scratch = 16*(self.dimension+self.meter.caps['max_equations']+1024)
        self.meter.reserve(scratch,certificate=False)
        try:
            for feature,predicate in enumerate(self.catalogue):
                p,a,b,lo,hi = predicate
                self.integer_work('marginal_count', multiplier=2)
                epsilon = ((self.P//p)&1)*((hi-lo)&1)
                self.meter.reserve(2048)
                self.cert['marginals'].append(dict(feature=feature,parity=epsilon))
                for axis in (0,1):
                    left,right = (feature,self.one) if axis == 0 else (self.one,feature)
                    row = self.tensor(self.coords[left],self.coords[right])
                    self.equation('marginal',row,epsilon,dict(feature=feature,axis=axis),True)
            for number,known in enumerate(self.cert['inputs']['known_rows']):
                row = 0
                for left,right in known['terms']:
                    row ^= self.tensor(self.coords[self.input_ids[left]],self.coords[self.input_ids[right]])
                    self.meter.charge('known_row_xor_bit_work',self.dimension+128)
                self.equation('known',row,known['value'],dict(known_row=number),True)
            self.meter.charge('generator_index_bit_work',128*(len(self.generators['baseline'])+1)**2)
            baseline = set(self.generators['baseline'])
            generators = self.generators['enriched']
            for scale_id,images in enumerate(self.root_images):
                memberships = self.cert['roots'][scale_id]['generator_membership']
                for i,left in enumerate(generators):
                    row = self.tensor(self.coords[left],self.coords[images[i]])
                    self.equation('root_diagonal',row,memberships[i]['parity'],
                        dict(scale=scale_id,left=left,right=left),left in baseline)
                    for j in range(i+1,len(generators)):
                        right = generators[j]
                        row = (self.tensor(self.coords[left],self.coords[images[j]]) ^
                               self.tensor(self.coords[right],self.coords[images[i]]))
                        self.meter.charge('polar_xor_bit_work',self.dimension+128)
                        self.equation('root_polar',row,0,
                            dict(scale=scale_id,left=left,right=right),left in baseline and right in baseline)
        finally:
            self.meter.release(scratch)

    def read_targets(self):
        self.stage = 'target_readout'
        meter = self.meter
        meter.reserve((8*self.q+32)*(self.dimension+meter.caps['max_equations']+1024))
        targets = [0]*self.q
        for term in self.cert['inputs']['target_terms']:
            row = self.tensor(self.coords[self.input_ids[term['left']]],self.coords[self.input_ids[term['right']]])
            for output in range(self.q):
                meter.charge('target_output_bit_work',self.dimension+self.q+128)
                if (term['outputs'] >> output)&1:
                    targets[output] ^= row
        self.cert['target_rows'] = targets
        answers = {}
        for menu in ('baseline','enriched'):
            record = dict(state='reducing',source_rank=len(self.bases[menu]),
                basis=list(self.bases[menu]),outputs=[],relations=[],quotient_basis=[])
            self.cert['menus'][menu] = record
            determined,values = 0,0
            quotient = []
            for output,target in enumerate(targets):
                meter.active = dict(kind='target_reduction',menu=menu,output=output)
                remainder,rhs,proof = self.reduce(target,0,0,self.bases[menu])
                item = dict(output=output,remainder=remainder,value=rhs,source_combination=proof)
                record['outputs'].append(item)
                if not remainder:
                    determined |= 1 << output
                    if rhs: values |= 1 << output
                else:
                    free = (remainder & -remainder).bit_length()-1
                    witness = 1 << free
                    for old in reversed(self.bases[menu]):
                        meter.charge('homogeneous_witness_bit_work',self.dimension+128)
                        if (old['row'] & witness).bit_count()&1:
                            witness ^= 1 << old['pivot']
                    meter.charge('homogeneous_witness_bit_work',self.dimension+128)
                    assert (target & witness).bit_count()&1
                    item['homogeneous_witness'] = witness
                reduced,value,combination = remainder,rhs,1 << output
                for old in quotient:
                    meter.charge('target_quotient_bit_work',self.dimension+2*self.q+128)
                    if (reduced >> old['pivot'])&1:
                        reduced ^= old['row']; value ^= old['value']; combination ^= old['outputs']
                if reduced:
                    entry = dict(pivot=reduced.bit_length()-1,row=reduced,value=value,outputs=combination)
                    quotient.append(entry)
                    meter.charge('target_quotient_sort_bit_work',(len(quotient)+1)**2*128)
                    quotient.sort(key=lambda x:-x['pivot'])
                else:
                    record['relations'].append(dict(outputs=combination,value=value))
            record.update(state='complete',quotient_basis=quotient,delta=len(quotient),
                determined_mask=determined,values_on_determined=values)
            answers[menu] = dict(source_rank=record['source_rank'],delta=len(quotient),
                determined_mask=determined,values_on_determined=values,
                relations=record['relations'])
            meter.work['completed_menus'] += 1
        assert answers['enriched']['delta'] <= answers['baseline']['delta']
        return answers

    def result(self,status,reason=None):
        return dict(schema=SCHEMA,status=status,reason=reason,stage=self.stage,
            active_operation=self.meter.active,rejected_reservation=self.meter.rejected,
            caps=self.meter.caps,work=self.meter.work,N=self.N,bits=self.bits,output_count=self.q,
            probe=self.probe,field_modulus=self.field_modulus,certificate=self.cert,
            contradiction=self.contradiction,gf_source_sha256=GF_SOURCE_SHA,
            scope='Positive readouts and delta gains require faithful fingerprint coordinates and true explicit known-row premises. No semiprime premise is inferred.',
            negative_span_scope='A sampled nonmembership witness implies functional nonmembership in this supplied coefficient-row span; it is not an alternative inverse graph or a general unreadability theorem.',
            resource_scope='Logical producer/helper reservations and selected work; caller input/loading, Python RSS, hashing and serialization are separate. Caps have no final menu answers.')

    def run(self):
        try:
            self.validate(); self.acquire_catalogue(); self.fingerprint()
            self.feature_coordinates(); self.roots(); self.acquire_equations()
            answers = self.read_targets()
            self.stage = 'output_materialization'
            self.meter.active = dict(kind='menu_answers')
            self.meter.charge('output_materialization_bit_work',8192+1024*self.q)
            self.stage, self.meter.active = 'complete',None
            result = self.result('complete'); result['menus'] = answers
            return result
        except ResourceLimit as error:
            return self.result('resource_limit',str(error))
        except InconsistentSample as error:
            return self.result('inconsistent_sample',str(error))


def readout_compact_features(N,bits,features,target_terms,output_count,pivots,
                            *,probe_seed,known_rows=(),caps=None):
    """One seeded, bounded partial-feature attempt; no automatic retry."""
    return Reader(N,bits,features,target_terms,output_count,pivots,
                  probe_seed,known_rows,caps).run()


def _readout_at_probe(N,bits,features,target_terms,output_count,pivots,
                     *,probe,known_rows=(),caps=None):
    """Test-only exact supplied point; no uniform-probe probability claim."""
    return Reader(N,bits,features,target_terms,output_count,pivots,
                  0,known_rows,caps,test_probe=probe).run()
