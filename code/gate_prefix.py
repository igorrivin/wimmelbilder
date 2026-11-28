"""Exact translated carry-orbit prefixes: masks, field values and Gram entries.

Source-only prototype. Importing this file performs no experiment. All public
operations return a complete answer or a retained resource/validation prefix.
The Gram routine is exact and does not depend on a field fingerprint.
"""

import compact_mask_evaluator as gf
import inverse_involution_parity as roots


SCHEMA = 'gate-prefix-v1'
GF_SOURCE_SHA256 = '4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694'
ROOT_SOURCE_SHA256 = '16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23'
FEATURE_FIELDS = ('h', 'translation', 'length')
DEFAULT_CAPS = dict(
    max_word_bits=8192, max_integer_bits=16384, max_features=64,
    max_pairs=4096, max_root_helper_calls=16384,
    max_field_dimension=8192, max_gf_calls=2, max_gf_requests=256,
    max_gf_bit_work=10**18, max_gf_field_operations=1000000,
    max_gf_frames=100000, max_gf_series_products=1000000,
    max_gf_helper_payload_bits=4000000000,
    max_side_payload_bits=16000000,
    max_payload_bits=16000000000, max_bit_work=10**18)


class ResourceLimit(Exception):
    pass


def _helper_proxy(work):
    return sum(value for key, value in work.items()
               if key.endswith('_bit_work_proxy') or key.endswith('_bit_proxy'))


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if (type(caps) is not dict or len(caps) > len(self.caps)
                    or set(caps) - set(self.caps)):
                raise ValueError('unknown resource cap')
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 or v.bit_length() > 64
               for v in self.caps.values()):
            raise ValueError('caps must be nonnegative at-most-64-bit integers')
        self.work = dict(bit_work=0, payload_bits=0, peak_payload_bits=0,
            compiled_features=0, membership_tests=0, completed_pairs=0,
            root_helper_calls=0, completed_root_helpers=0,
            gf_calls=0, completed_gf_calls=0, gf_selected_bit_work=0,
            gf_field_operations=0, gf_frames=0, gf_series_products=0,
            domain_points_enumerated=0)
        self.active = 'validation'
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

    def reserve(self, bits, claim=False):
        self.guard('max_payload_bits', self.work['payload_bits'] + bits)
        if not claim:
            self.charge('storage_bit_work', bits)
        self.work['payload_bits'] += bits
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'],
                                              self.work['payload_bits'])

    def release(self, bits):
        self.work['payload_bits'] -= bits
        assert self.work['payload_bits'] >= 0

    def integer(self, value, label):
        if type(value) is not int:
            raise ValueError(label + ' must be an integer')
        size = max(1, value.bit_length())
        self.guard('max_integer_bits', size)
        self.charge('input_bit_work', size + 128)
        return size

    def arithmetic(self, label, bits, steps=1):
        self.active = label
        self.charge('integer_arithmetic_bit_work', 64 * (bits+128)**2 * steps)


class Operation:
    def __init__(self, name, caps):
        self.name, self.meter = name, Meter(caps)
        self.cert = dict(features=[], root_helpers=[], gram_pairs=[],
                         gf_stages=[], side_field=None, value_prefix=[])
        self.side = None
        self.side_adopted = dict(bit_work=0, field_operations_entered=0,
                                 frames=0, series_products_entered=0)

    def root_helper(self, kind, value, bits):
        meter = self.meter
        meter.active = dict(kind=kind, bits=bits)
        meter.guard('max_root_helper_calls', meter.work['root_helper_calls']+1)
        # Canonical arguments have at most bits bits. These allowances exceed
        # every named proxy in the frozen routines; observed proxies are a
        # diagnostic subset of this charge, not a second additive cost.
        allowance = 512 * (bits+2)**2
        meter.reserve(64*(bits+128))
        meter.charge('root_helper_allowance_bit_work', allowance)
        record = dict(kind=kind, bits=bits, input=value, allowance=allowance,
                      work={}, state='entered')
        self.cert['root_helpers'].append(record)
        meter.work['root_helper_calls'] += 1
        if kind == 'inverse':
            answer = roots.inverse_odd_mod_power_two(value, bits, work=record['work'])
        else:
            assert kind == 'roots'
            answer = roots.odd_square_roots_mod_power_two(value, bits, work=record['work'])
        record.update(state='complete', answer=answer,
                      observed_proxy=_helper_proxy(record['work']))
        meter.work['completed_root_helpers'] += 1
        assert record['observed_proxy'] <= allowance
        return answer

    def compile(self, raw):
        meter = self.meter
        if (type(raw) is not dict or len(raw) != len(FEATURE_FIELDS)
                or set(raw) != set(FEATURE_FIELDS)):
            raise ValueError('feature must have exactly h, translation, length')
        widths = [meter.integer(raw[key], key) for key in FEATURE_FIELDS]
        h, translation, length = (raw[key] for key in FEATURE_FIELDS)
        if h < 3 or translation % 2 != 1 or length < 0:
            raise ValueError('require h >= 3, odd translation, nonnegative length')
        meter.guard('max_word_bits', h)
        meter.guard('max_features', len(self.cert['features'])+1)
        meter.reserve(512*(h+max(widths)+128))
        meter.arithmetic('feature_normalization', h+max(widths)+2)
        K, period = 1 << h, 1 << (h-1)
        upper = 2*K
        a, r = translation % upper, length % period
        record = dict(id=len(self.cert['features']), input=dict(raw), state='normalized',
            feature=dict(h=h, translation=a, length=r), action_scale=a % K,
            period=period, upper_modulus=upper)
        self.cert['features'].append(record)
        d = self.root_helper('inverse', a, h+1)
        inverse_three = self.root_helper('inverse', 3, h+1)
        meter.arithmetic('coherent_half_prefix_power', h+2,
                         2*max(1, (r//2).bit_length())+8)
        half_lift = (3*pow(inverse_three, r//2, upper)) % upper
        b = (half_lift*half_lift*pow(inverse_three,1+(r&1),upper)) % upper
        first, second = (3*d) % upper, (b*d) % upper
        residues = [1, 3] if a % 8 in (1, 3) else [5, 7]
        M = K//4
        record.update(inverse_translation=d, inverse_three=inverse_three,
            half_prefix_lift=half_lift, prefix_lift=b, carry_lifts=[first, second],
            canonical_carries=[first % K, second % K],
            coset_residues=residues, guard_phase=(first//K) ^ (second//K))
        terms = []
        meter.arithmetic('four_mask_compilation', h+4, 8)
        for carry in record['canonical_carries']:
            for residue in residues:
                terms.append(dict(prefactor_exponent=(residue-1)//2,
                    residue=residue, carry=carry,
                    request=dict(kind='mask', L0=0, U0=M//2, modulus=M,
                        slope=carry % M, offset=(carry*residue//8) % M,
                        L1=M//2, U1=M)))
        record.update(state='complete', terms=terms, guard_length=M//2)
        meter.work['compiled_features'] += 1
        return record

    def contains(self, record, point):
        h = record['feature']['h']
        self.meter.arithmetic('point_membership', h+max(1, point.bit_length())+2)
        self.meter.work['membership_tests'] += 1
        K = 1 << h
        x = point % K
        if x % 8 not in record['coset_residues']:
            return 0
        first, second = record['carry_lifts']
        return ((first*x//K) ^ (second*x//K)) & 1

    def prefix_at_roots(self, h, length, lift, candidates, pair, endpoint):
        # A small Gram-local prefix, without a four-mask compiler or an orbit
        # enumeration. It is retained independently of the public features.
        meter = self.meter
        meter.reserve(128*(h+128))
        record = dict(endpoint=endpoint, length=length, state='entered',
                      memberships=[], value_prefix=0)
        pair['prefixes'].append(record)
        meter.arithmetic('root_prefix_normalization', h+2)
        K, period = 1 << h, 1 << (h-1)
        # The endpoint may exceed the feature period. Its UNREDUCED half
        # remains below the period, and the supplied lift retains the phase.
        assert 0 <= length < period and 0 < lift < 2*K and lift % 2 == 1
        record.update(reduced_length=length, lift=lift)
        for x in candidates:
            meter.arithmetic('root_prefix_membership', h+2)
            meter.work['membership_tests'] += 1
            bit = int(x % 8 in (1,3)) & (((3*x//K) ^ (lift*x//K)) & 1)
            record['memberships'].append(dict(root=x, value=bit))
            record['value_prefix'] ^= bit
        record.update(state='complete', value=record['value_prefix'])
        return record

    def gf_caps(self, requests):
        meter = self.meter
        cap = dict(gf.DEFAULT_CAPS)
        cap.update(max_field_dimension=meter.caps['max_field_dimension'],
            max_requests=requests,
            max_bit_work=max(0,min(meter.caps['max_gf_bit_work']-meter.work['gf_selected_bit_work'],
                                  meter.caps['max_bit_work']-meter.work['bit_work'])),
            max_field_operations=max(0,meter.caps['max_gf_field_operations']-meter.work['gf_field_operations']),
            max_frames=max(0,meter.caps['max_gf_frames']-meter.work['gf_frames']),
            max_series_products=max(0,meter.caps['max_gf_series_products']-meter.work['gf_series_products']),
            max_payload_bits=min(gf.DEFAULT_CAPS['max_payload_bits'],meter.caps['max_gf_helper_payload_bits']))
        return cap

    def adopt_gf_work(self, work):
        meter = self.meter
        meter.work['gf_selected_bit_work'] += work['bit_work']
        meter.work['gf_field_operations'] += work['field_operations_entered']
        meter.work['gf_frames'] += work['frames']
        meter.work['gf_series_products'] += work['series_products_entered']
        meter.charge('gf_and_side_bit_work', work['bit_work'])
        meter.guard('max_gf_bit_work', meter.work['gf_selected_bit_work'])

    def gf_call(self, degree, requests, label):
        meter = self.meter
        meter.active = dict(kind='gf_stage', label=label)
        meter.guard('max_gf_calls', meter.work['gf_calls']+1)
        meter.guard('max_gf_requests', len(requests))
        caps = self.gf_caps(len(requests))
        claim = caps['max_payload_bits']+65536
        meter.reserve(claim, claim=True)
        row = dict(label=label, state='entered', caps=caps)
        self.cert['gf_stages'].append(row)
        meter.work['gf_calls'] += 1
        result = gf.evaluate_batch(degree, requests, caps=caps)
        row.update(state='returned', result=result)
        if result['status'] == 'complete':
            meter.work['completed_gf_calls'] += 1
        retained = result['work']['payload_bits']+65536
        assert retained <= claim
        meter.release(claim-retained)
        self.adopt_gf_work(result['work'])
        if result['status'] != 'complete':
            raise ResourceLimit('gf:'+str(result['reason']))
        row['state'] = 'adopted'
        return result

    def side_budget(self):
        # A continuing side meter uses its prior totals plus the remaining
        # joint allowances, never a fresh field-operation or work budget.
        remaining = self.gf_caps(0)
        for key, workkey in (('max_bit_work','bit_work'),
                ('max_field_operations','field_operations_entered'),
                ('max_frames','frames'), ('max_series_products','series_products_entered')):
            self.side.caps[key] = self.side.work[workkey] + remaining[key]
        self.cert['side_field']['budget_history'].append(dict(self.side.caps))

    def sync_side(self):
        if self.side is None:
            return
        record = self.cert['side_field']
        record.update(active_operation=self.side.active_operation,
                      rejected_reservation=self.side.rejected_reservation)
        delta = {key:self.side.work[key]-old for key,old in self.side_adopted.items()}
        self.side_adopted = {key:self.side.work[key] for key in self.side_adopted}
        self.adopt_gf_work(delta)

    def result(self, status, reason=None, answer=None):
        out = dict(schema=SCHEMA, operation=self.name, status=status, reason=reason,
            caps=self.meter.caps, work=self.meter.work, active_operation=self.meter.active,
            rejected_reservation=self.meter.rejected, certificate=self.cert,
            source_bindings=dict(compact_mask_evaluator=GF_SOURCE_SHA256,
                                 inverse_involution_parity=ROOT_SOURCE_SHA256),
            scope='Exact mask functions, exact supplied-point values and exact Gram entries; '
                  'no tensor-membership or factorization assertion.',
            resource_scope='Selected bit-work proxy and logical retained/scratch reservations; '
                'not Python RSS. Caller-owned input, loading, serialization and independent audit '
                'are separate. Resource prefixes are not a complete answer.')
        if status == 'complete':
            out.update(answer)
        return out

    def run(self, body):
        try:
            answer = body()
            self.meter.active = 'output_materialization'
            self.meter.charge('output_bit_work', 2048)
            self.meter.active = None
            return self.result('complete', answer=answer)
        except (ResourceLimit, gf.ResourceLimit) as error:
            # side ledgers are attached by reference before any side work;
            # adopt even a failed field operation's entered counters.
            try:
                self.sync_side()
            except ResourceLimit:
                pass
            return self.result('resource_limit', str(error))
        except ValueError as error:
            return self.result('invalid', str(error))


def gate_prefix(h, translation, length, caps=None):
    """Acquire T_translation F_length; translation is retained modulo 2K."""
    op = Operation('descriptor', caps)
    def body():
        record = op.compile(dict(h=h, translation=translation, length=length))
        return dict(feature=record['feature'], descriptor=record)
    return op.run(body)


def membership(feature, point, caps=None):
    """Evaluate a mask at an arbitrary integer point reduced modulo K.

    Even residues have value zero; negative odd representatives are allowed.
    """
    op = Operation('membership', caps)
    def body():
        op.meter.integer(point, 'point')
        record = op.compile(feature)
        value = op.contains(record, point)
        op.cert['point'] = point
        return dict(value=value)
    return op.run(body)


def compile_masks(feature, caps=None):
    """Return four raw-mask templates, prefactors and the explicit coset guard."""
    op = Operation('mask_compilation', caps)
    def body():
        record = op.compile(feature)
        return dict(feature=record['feature'], terms=record['terms'],
                    guard_phase=record['guard_phase'],
                    guard_length=record['guard_length'],
                    guard_exponents=[(t-1)//2 for t in record['coset_residues']])
    return op.run(body)


def _feature_list(features, op):
    if type(features) not in (list, tuple):
        raise ValueError('features must be a finite list or tuple')
    op.meter.guard('max_features', len(features))
    op.meter.reserve(512*(len(features)+1))
    return [op.compile(raw) for raw in features]


def _geometric(field, point, length):
    """Return sum_{i<length} point^i by binary concatenation, including 0/1."""
    field.meter.charge('geometric_control_bit_work', (length.bit_length()+128)**2)
    power, total = 1, 0
    for index in range(length.bit_length()-1, -1, -1):
        total = field.add(total, field.mul(power, total))
        power = field.mul(power, power)
        if (length >> index) & 1:
            total = field.add(total, power)
            power = field.mul(power, point)
    return total


def evaluate_prefixes(required_degree, point, features, caps=None):
    """Exact generating values sum_x mask(x)*point^((x-1)/2).

    One empty frozen batch acquires the field; a separate continuing side
    meter computes point^4, prefactors and combinations. One further frozen
    batch evaluates exactly four masks per supplied feature. Both field
    constructions and every side operation consume the joint GF allowances.
    """
    op = Operation('field_values', caps)
    def body():
        meter = op.meter
        meter.integer(required_degree, 'required_degree')
        meter.integer(point, 'point')
        if required_degree < 0 or point < 0:
            raise ValueError('degree and field point must be nonnegative')
        meter.guard('max_field_dimension', max(2, required_degree))
        meter.arithmetic('field_dimension', max(1,required_degree.bit_length()))
        D = 1 << (max(2,required_degree)-1).bit_length()
        meter.guard('max_field_dimension', D)
        if point.bit_length() > D:
            raise ValueError('point is outside the acquired field')
        records = _feature_list(features, op)
        meter.guard('max_gf_requests', 4*len(records))
        meter.reserve(128*(len(records)+1)*(D+meter.caps['max_word_bits']+128))
        first = op.gf_call(required_degree, [], 'field_acquisition')
        modulus = first['field']['modulus']
        assert first['field']['degree'] == D
        side_caps = op.gf_caps(0)
        side_caps['max_payload_bits'] = meter.caps['max_side_payload_bits']
        side_caps['max_certificate_bits'] = 0
        meter.reserve(side_caps['max_payload_bits']+65536, claim=True)
        op.side = gf.Meter(side_caps)
        op.cert['side_field'] = dict(initial_caps=dict(op.side.caps),
            budget_history=[dict(op.side.caps)], work=op.side.work,
            degree=D, modulus=modulus, point=point, state='entered')
        # BinaryField relies on its caller's arena for multiplication scratch.
        arena = 64*(D+max((r['feature']['h'] for r in records), default=1)+256)
        op.side.reserve(arena)
        field = gf.BinaryField(D, modulus, op.side)
        transformed = field.mul(field.mul(point, point), field.mul(point, point))
        prefactors = [field.power(point, rho) for rho in range(4)]
        op.cert['side_field'].update(transformed_point=transformed, prefactors=prefactors,
                                     state='point_prepared')
        op.sync_side()
        requests = []
        for record in records:
            for term in record['terms']:
                requests.append(dict(term['request'], point=transformed))
        second = op.gf_call(required_degree, requests, 'four_masks_per_feature')
        meter.arithmetic('field_identity_check', D+1)
        assert second['field']['degree'] == D and second['field']['modulus'] == modulus
        op.side_budget()
        values = []
        for i,record in enumerate(records):
            meter.active = dict(kind='field_combination', feature=i)
            value = 0
            for j,term in enumerate(record['terms']):
                value = field.add(value,field.mul(prefactors[term['prefactor_exponent']],
                                                  second['values'][4*i+j]))
            guard_value = 0
            if record['guard_phase']:
                rho = [(t-1)//2 for t in record['coset_residues']]
                guard_value = field.mul(field.add(prefactors[rho[0]],prefactors[rho[1]]),
                    _geometric(field,transformed,record['guard_length']))
                value = field.add(value,guard_value)
            values.append(value)
            op.cert['value_prefix'].append(dict(feature=i, guard_value=guard_value, value=value))
        op.cert['side_field']['state'] = 'complete'
        op.side.release(arena)
        op.sync_side()
        return dict(field=dict(required_degree=required_degree,degree=D,modulus=modulus),
                    point=point, values=values)
    return op.run(body)


def gram_matrix(N, features, caps=None):
    """Exact symmetric Gram matrix K_N(T_a F_r,T_b F_s), all at one width.

    Each upper-triangular pair independently acquires two root sets and
    evaluates three guarded prefixes; no whole-domain enumeration or sampled
    functional-identity assumption is involved. Empty features yield [].
    """
    op = Operation('gram_matrix', caps)
    def body():
        meter = op.meter
        meter.integer(N, 'N')
        if N % 2 != 1:
            raise ValueError('N must be odd')
        records = _feature_list(features, op)
        widths = {row['feature']['h'] for row in records}
        if len(widths) > 1:
            raise ValueError('Gram features must have a common width')
        R = len(records)
        meter.guard('max_pairs', R*(R+1)//2)
        meter.reserve(128*(R*R+1))
        matrix = [[0]*R for _ in range(R)]
        if not records:
            return dict(N=N, h=None, matrix=matrix)
        h = records[0]['feature']['h']
        meter.arithmetic('gram_numerator', h+max(1,N.bit_length())+2)
        K, canonical_N = 1 << h, N % (1 << h)
        op.cert['gram_input'] = dict(N=N, canonical_N=canonical_N, h=h)
        for i,left in enumerate(records):
            for j in range(i,R):
                right = records[j]
                meter.active = dict(kind='gram_pair', i=i,j=j)
                meter.reserve(512*(h+128))
                meter.arithmetic('gram_pair_scales_and_cached_lifts', h+2, 16)
                c = (left['action_scale']*right['action_scale']) % K
                scales = [c, (3*c)%K]
                inverse = (left['inverse_translation']*right['inverse_translation']) % K
                inverses = [inverse, (inverse*left['inverse_three']) % K]
                r, s = left['feature']['length'],right['feature']['length']
                sum_lift = (left['half_prefix_lift']*right['half_prefix_lift']*
                    pow(left['inverse_three'],1+((r&1)*(s&1)),2*K)) % (2*K)
                lifts = [left['half_prefix_lift'],right['half_prefix_lift'],sum_lift]
                pair = dict(i=i,j=j,scales=scales,inverses=inverses,
                    unreduced_sum=r+s,prefix_lifts=lifts,roots=[],prefixes=[],state='entered')
                op.cert['gram_pairs'].append(pair)
                for scale,inverse in zip(scales,inverses):
                    meter.arithmetic('root_target', h+2)
                    target = (canonical_N*inverse) % K
                    candidates = op.root_helper('roots',target,h)
                    pair['roots'].append(dict(scale=scale,target=target,roots=candidates))
                value = 0
                for endpoint,lift in zip((r,s,r+s),lifts):
                    prefix = op.prefix_at_roots(h, endpoint//2,lift,
                        pair['roots'][endpoint&1]['roots'], pair, endpoint)
                    value ^= prefix['value']
                pair.update(state='complete',value=value)
                matrix[i][j] = matrix[j][i] = value
                meter.work['completed_pairs'] += 1
        return dict(N=canonical_N,h=h,matrix=matrix)
    return op.run(body)
