#!/usr/bin/env python3
"""Quadratic norm-one sources, checked powers, and exact bounded source laws.

Public routines receive N, a unit discriminant D of Jacobi symbol -1, an
explicit positive exponent E, and a raw pair. They receive no factors.
One draw is one draw: norm/character rejections never trigger hidden retries.
The exact tables use supplied small diagnostic primes, separately from the
public routines. Large controls are measurements, not an acquisition bound.
"""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import gcd
from pathlib import Path
import random
from time import perf_counter


def integer(x, name, lo=0):
    if type(x) is not int or x < lo:
        raise ValueError(f'{name} must be an integer >= {lo}')
    return x


def frac(x):
    return [x.numerator, x.denominator]


def jacobi(a, n):
    if n < 3 or n % 2 == 0:
        raise ValueError('Jacobi denominator must be odd and >= 3')
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def empty_work():
    return dict(gcds=0, jacobi_evaluations=0, inversions=0,
                quadratic_multiplications=0, scalar_multiplications=0,
                scalar_additions=0, checked_factor_divisions=0)


def qmul(x, y, D, N, work=None):
    a, b = x
    c, d = y
    ac, bd, ad, bc = a*c % N, b*d % N, a*d % N, b*c % N
    Dbd = D*bd % N
    if work is not None:
        work['quadratic_multiplications'] += 1
        work['scalar_multiplications'] += 5
        work['scalar_additions'] += 2
    return ((ac+Dbd) % N, (ad+bc) % N)


def qpow(x, E, D, N, work=None):
    if E < 1:
        raise ValueError('positive exponent required')
    out = tuple(x)
    for bit in bin(E)[3:]:
        out = qmul(out, out, D, N, work)
        if bit == '1':
            out = qmul(out, x, D, N, work)
    return out


def norm(x, D, N, work=None):
    a, b = x
    aa, bb = a*a % N, b*b % N
    Dbb = D*bb % N
    if work is not None:
        work['scalar_multiplications'] += 3
        work['scalar_additions'] += 1
    return (aa-Dbb) % N


def source_plan(N, E):
    n, e = N.bit_length(), E.bit_length()
    q = e+E.bit_count()-2
    return dict(modulus_bits=n, exponent_bits=e,
                quadratic_multiplication_bound=q,
                scalar_multiplication_bound=12+5*q,
                scalar_addition_bound=5+2*q,
                gcd_bound=3, jacobi_bound=2, inversion_bound=1,
                integer_payload_bit_bound=128*(n+e+1))


def torus_draw(N, D, E, a, b, *, character=None,
               max_modulus_bits=8192, max_exponent_bits=16384,
               max_quadratic_multiplications=32768,
               max_storage_bits=8_000_000):
    """One raw draw and power, with factor/rejection/resource outcomes retained."""
    for name, value, lo in (('N', N, 3), ('D', D, 1), ('E', E, 1),
                            ('a', a, 0), ('b', b, 0)):
        integer(value, name, lo)
    if N % 2 == 0 or D >= N or a >= N or b >= N:
        raise ValueError('odd N and canonical D,a,b required')
    if character is not None and (type(character) is not int or character not in (-1, 1)):
        raise ValueError('character must be None, -1 or 1')
    for key, val in (('max_modulus_bits', max_modulus_bits),
                     ('max_exponent_bits', max_exponent_bits),
                     ('max_quadratic_multiplications', max_quadratic_multiplications),
                     ('max_storage_bits', max_storage_bits)):
        integer(val, key)
    work = empty_work()
    base = dict(N=N, D=D, E=E, raw_pair=[a, b], character=character,
                work=work, public_inputs_only=True,
                limits=dict(max_modulus_bits=max_modulus_bits,
                            max_exponent_bits=max_exponent_bits,
                            max_quadratic_multiplications=max_quadratic_multiplications,
                            max_storage_bits=max_storage_bits))
    # Check encoded sizes before traversing exponent bits or forming products.
    if N.bit_length() > max_modulus_bits or E.bit_length() > max_exponent_bits:
        return dict(base, status='resource_limit', reason='integer_bits')
    plan = source_plan(N, E)
    base['plan'] = plan
    if (plan['quadratic_multiplication_bound'] > max_quadratic_multiplications
            or plan['integer_payload_bit_bound'] > max_storage_bits):
        return dict(base, status='resource_limit', reason='power_or_storage')
    dg = gcd(D, N)
    work['gcds'] += 1
    base['discriminant_gcd'] = dg
    if 1 < dg < N:
        work['checked_factor_divisions'] += 1
        assert N % dg == 0
        return dict(base, status='factor', reason='discriminant_gcd', factor=dg)
    dj = jacobi(D, N)
    work['jacobi_evaluations'] += 1
    base['discriminant_jacobi'] = dj
    if dg != 1 or dj != -1:
        raise ValueError('D must be a unit of Jacobi symbol -1')
    aa, bb = a*a % N, b*b % N
    Dbb = D*bb % N
    work['scalar_multiplications'] += 3
    work['scalar_additions'] += 1
    nu = (aa-Dbb) % N
    ng = gcd(nu, N)
    work['gcds'] += 1
    base.update(norm=nu, norm_gcd=ng)
    if 1 < ng < N:
        assert N % ng == 0
        work['checked_factor_divisions'] += 1
        return dict(base, status='factor', reason='norm_gcd', factor=ng)
    if ng == N:
        ag = gcd(a, N)
        work['gcds'] += 1
        base['norm_zero_coordinate_gcd'] = ag
        if 1 < ag < N:
            assert N % ag == 0
            work['checked_factor_divisions'] += 1
            return dict(base, status='factor', reason='norm_zero_refinement', factor=ag)
        return dict(base, status='norm_rejected', reason='whole_norm_zero')
    chi = jacobi(nu, N)
    work['jacobi_evaluations'] += 1
    base['norm_character'] = chi
    if character is not None and chi != character:
        return dict(base, status='character_rejected')
    inv = pow(nu, -1, N)
    work['inversions'] += 1
    ab = a*b % N
    z = (((aa+Dbb)*inv) % N, ((ab+ab)*inv) % N)
    work['scalar_multiplications'] += 3
    work['scalar_additions'] += 2
    zn = norm(z, D, N, work)
    assert zn == 1
    image = qpow(z, E, D, N, work)
    image_norm = norm(image, D, N, work)
    assert image_norm == 1
    assert work['quadratic_multiplications'] == plan['quadratic_multiplication_bound']
    assert work['scalar_multiplications'] == plan['scalar_multiplication_bound']
    assert work['scalar_additions'] == plan['scalar_addition_bound']
    return dict(base, status='accepted', inverse_norm=inv, torus=list(z),
                torus_norm=zn, image=list(image), image_norm=image_norm)


def choose_discriminant(N, *, max_candidates=256, max_modulus_bits=8192):
    """Scan D=2,3,...; retain a proper gcd before the first Jacobi-negative unit."""
    integer(N, 'N', 3)
    integer(max_candidates, 'max_candidates')
    integer(max_modulus_bits, 'max_modulus_bits')
    if N % 2 == 0:
        raise ValueError('odd N required')
    if N.bit_length() > max_modulus_bits:
        return dict(status='resource_limit', reason='modulus_bits', trials=[])
    trials = []
    for D in range(2, min(N, 2+max_candidates)):
        g = gcd(D, N)
        if 1 < g < N:
            assert N % g == 0
            trials.append(dict(D=D, gcd=g))
            return dict(status='factor', factor=g, trials=trials)
        j = jacobi(D, N)
        trials.append(dict(D=D, gcd=g, jacobi=j))
        if j == -1:
            return dict(status='selected', D=D, trials=trials)
    return dict(status='resource_limit', reason='candidate_cap', trials=trials)


def pair_readout(N, x, y, *, max_modulus_bits=8192):
    """Both coefficient gcds; joint equality is recorded as a distinct test."""
    integer(N, 'N', 3)
    integer(max_modulus_bits, 'max_modulus_bits')
    if N % 2 == 0:
        raise ValueError('odd N required')
    for z in (x, y):
        if not isinstance(z, (tuple, list)) or len(z) != 2:
            raise ValueError('two coordinates required')
        if any(type(a) is not int or not 0 <= a < N for a in z):
            raise ValueError('canonical coordinates required')
    if N.bit_length() > max_modulus_bits:
        return dict(status='resource_limit', reason='modulus_bits', gcds=0)
    diffs = [(a-b) % N for a, b in zip(x, y)]
    gs = [gcd(a, N) for a in diffs]
    joint = gcd(gs[0], diffs[1])
    factors = sorted(set(g for g in gs if 1 < g < N))
    for g in factors:
        assert N % g == 0
    return dict(status='factor' if factors else 'miss', factors=factors,
                differences=diffs, coordinate_gcds=gs, joint_equality_gcd=joint,
                joint_equality_factor=1 < joint < N,
                gcds=3, scalar_subtractions=2,
                checked_factor_divisions=len(factors))


def local_mul(x, y, D, ell):
    # Independent four-term convolution followed by T^2=D reduction.
    poly = [0, 0, 0]
    for i in range(2):
        for j in range(2):
            poly[i+j] += x[i]*y[j]
    return ((poly[0]+D*poly[2]) % ell, poly[1] % ell)


def local_power(x, e, D, ell):
    # Right-to-left, independent of the public left-to-right power routine.
    out = (1, 0)
    while e:
        if e & 1:
            out = local_mul(out, x, D, ell)
        x = local_mul(x, x, D, ell)
        e //= 2
    return out


def legendre(x, ell):
    z = pow(x % ell, (ell-1)//2, ell)
    return -1 if z == ell-1 else z


def pattern(x, y):
    a, b = x[0] == y[0], x[1] == y[1]
    return 'I' if a and b else 'R' if a else 'S' if b else 'O'


def pattern_law(h):
    out = dict(I=Fraction(1, h), R=Fraction(h-gcd(2, h), h*h),
               S=Fraction(0) if h % 2 else Fraction(h-(2 if h % 4 == 0 else 0), h*h))
    out['O'] = 1-sum(out.values())
    return out


def local_table(ell, D, E):
    if not 3 <= ell <= 29 or any(ell % j == 0 for j in range(2, ell)):
        raise ValueError('small odd diagnostic prime required')
    if type(E) is not int or not 1 <= E <= 100_000:
        raise ValueError('diagnostic exponent cap')
    s = legendre(D, ell)
    if s == 0:
        raise ValueError('unit D required')
    H = ell-s
    hilbert = Counter()
    chars = {}
    raw_unit_count = 0
    for a, b in product(range(ell), repeat=2):
        nu = (a*a-D*b*b) % ell
        if not nu:
            continue
        raw_unit_count += 1
        inv = pow(nu, -1, ell)
        z = ((a*a+D*b*b)*inv % ell, 2*a*b*inv % ell)
        # Multiplication identity z*conjugate(w)=w certifies the map.
        assert local_mul(z, (a, -b % ell), D, ell) == (a, b)
        assert local_mul(z, (z[0], -z[1] % ell), D, ell) == (1, 0)
        chi = legendre(nu, ell)
        assert local_power(z, H//2, D, ell) == (chi % ell, 0)
        assert chars.get(z, chi) == chi
        chars[z] = chi
        hilbert[z] += 1
    assert raw_unit_count == (ell-1)*H
    assert len(hilbert) == H and set(hilbert.values()) == {ell-1}
    g, h = gcd(H, E), H//gcd(H, E)
    images = Counter()
    char_images = {-1: Counter(), 1: Counter()}
    rows = []
    for z in sorted(hilbert):
        y = local_power(z, E, D, ell)
        assert y == qpow(z, E, D, ell)
        images[y] += 1
        char_images[chars[z]][y] += 1
        rows.append(dict(z=list(z), character=chars[z], image=list(y),
                         raw_fiber_size=hilbert[z]))
    assert len(images) == h and set(images.values()) == {g}
    image_rows = []
    for y in sorted(images):
        intrinsic = None if h % 2 else (1 if local_power(y, h//2, D, ell) == (1, 0) else -1)
        plus, minus = char_images[1][y], char_images[-1][y]
        if h % 2:
            assert plus == minus == g//2
        else:
            assert char_images[intrinsic][y] == g
            assert char_images[-intrinsic][y] == 0
        image_rows.append(dict(image=list(y), preimages=images[y],
                               plus_preimages=plus, minus_preimages=minus,
                               intrinsic_character=intrinsic))
    counts = Counter(pattern(x, y) for x, y in product(images, repeat=2))
    predicted = pattern_law(h)
    assert all(Fraction(counts[t], h*h) == predicted[t] for t in 'IRSO')
    return dict(ell=ell, D=D % ell, E=E, splitting_sign=s, H=H, kernel_size=g,
                image_size=h, raw_unit_count=raw_unit_count, rows=rows,
                image_rows=image_rows, coordinate_patterns={t: counts[t] for t in 'IRSO'},
                coordinate_pattern_probabilities={t: frac(predicted[t]) for t in 'IRSO'})


def exact_joint(p, q, D, E, character, left, right):
    Hp, Hq = left['H'], right['H']
    hp, hq = left['image_size'], right['image_size']
    hist = Counter()
    for x, y in product(left['rows'], right['rows']):
        if character is None or x['character']*y['character'] == character:
            hist[(tuple(x['image']), tuple(y['image']))] += 1
    denominator = Hp*Hq if character is None else Hp*Hq//2
    assert sum(hist.values()) == denominator
    independent = character is None or hp % 2 == 1 or hq % 2 == 1
    if independent:
        assert len(hist) == hp*hq
        assert all(Fraction(v, denominator) == Fraction(1, hp*hq) for v in hist.values())
    else:
        assert len(hist) == hp*hq//2
        for (x, y), v in hist.items():
            xp = local_power(x, hp//2, D, p)[0]
            yq = local_power(y, hq//2, D, q)[0]
            chi = (1 if xp == 1 else -1)*(1 if yq == 1 else -1)
            assert chi == character
            assert Fraction(v, denominator) == Fraction(2, hp*hq)
    joint_hit = coordinate_hit = global_repeat = 0
    pattern_pairs = Counter()
    for ((xp, xq), nx), ((yp, yq), ny) in product(hist.items(), repeat=2):
        w = nx*ny
        a, b = pattern(xp, yp), pattern(xq, yq)
        pattern_pairs[(a, b)] += w
        joint_hit += w*((xp == yp) != (xq == yq))
        coordinate_hit += w*(a != b)
        global_repeat += w*(xp == yp and xq == yq)
    den2 = denominator**2
    predicted_joint = Fraction(1, hp)+Fraction(1, hq)-Fraction(2 if independent else 4, hp*hq)
    assert Fraction(joint_hit, den2) == predicted_joint
    predicted_coordinate = None
    if independent:
        lp, lq = pattern_law(hp), pattern_law(hq)
        predicted_coordinate = 1-sum(lp[t]*lq[t] for t in 'IRSO')
        assert Fraction(coordinate_hit, den2) == predicted_coordinate
    up, uq = left['raw_unit_count'], right['raw_unit_count']
    raw_total = (p*q)**2
    raw_whole_norm_zero = (p*p-up)*(q*q-uq)
    raw_factor = raw_total-up*uq-1
    raw_zero = 1
    char_reject = 0 if character is None else up*uq//2
    raw_accept = up*uq-char_reject
    assert raw_factor+raw_zero+char_reject+raw_accept == raw_total
    return dict(character=character, accepted_torus_pairs=denominator,
                powered_images_independent=independent,
                histogram=[dict(p_image=list(x), q_image=list(y), count=n)
                           for (x, y), n in sorted(hist.items())],
                ordered_pair_denominator=den2,
                ordered_pattern_pairs=[dict(p_pattern=a, q_pattern=b, count=pattern_pairs[a, b])
                                       for a, b in product('IRSO', repeat=2)],
                joint_equality_factor_count=joint_hit,
                joint_equality_factor_probability=frac(Fraction(joint_hit, den2)),
                coordinate_factor_count=coordinate_hit,
                coordinate_factor_probability=frac(Fraction(coordinate_hit, den2)),
                independent_coordinate_formula=None if predicted_coordinate is None else frac(predicted_coordinate),
                global_repeated_image_count=global_repeat,
                raw_total=raw_total, raw_factor_count=raw_factor,
                raw_whole_norm_zero_before_refinement=raw_whole_norm_zero,
                raw_norm_reject_count=raw_zero, raw_character_reject_count=char_reject,
                raw_accept_count=raw_accept, raw_acceptance_probability=frac(Fraction(raw_accept, raw_total)))


def crt(x, y, p, q):
    return (x+p*((y-x)*pow(p, -1, q) % q)) % (p*q)


def small_checks():
    models = []
    total_local_raw = total_torus_rows = total_joint_pairs = 0
    declared = ((3, 5, 7), (3, 5, 11), (5, 7, 2), (7, 11, 2), (11, 13, 5), (13, 17, 2))
    for p, q, D in declared:
        N = p*q
        chosen = choose_discriminant(N)
        assert gcd(D, N) == 1 and jacobi(D, N) == -1
        for E in sorted(set((1, 2, 6, N-1, N+1))):
            left, right = local_table(p, D, E), local_table(q, D, E)
            assert left['splitting_sign'] == -right['splitting_sign']
            laws = [exact_joint(p, q, D, E, c, left, right) for c in (None, -1, 1)]
            for law in laws:
                total_joint_pairs += law['ordered_pair_denominator']
            if E == N+1:
                common = gcd(left['H'], right['H'])
                assert left['kernel_size'] == right['kernel_size'] == common
                assert gcd(left['image_size'], right['image_size']) == 1
                assert all(law['powered_images_independent'] for law in laws)
            if E == N-1:
                assert gcd(E, gcd(left['H'], right['H'])) in (1, 2)
            models.append(dict(N=N, p=p, q=q, D=D, E=E,
                               fixed_diagnostic_discriminant=True, discriminant_scan_control=chosen,
                               local_tables=[left, right], laws=laws))
            total_local_raw += p*p+q*q
            total_torus_rows += left['H']+right['H']
    public = []
    # Declared raw pairs retain every exit; include both simultaneous norm zeros
    # and ordinary proper raw gcds, with no source retry.
    for N, D, E, a, b, c in (
            (15, 7, 16, 0, 0, None), (15, 7, 16, 5, 5, None),
            (15, 7, 16, 1, 1, None),
            (15, 7, 16, 3, 0, None), (15, 7, 16, 1, 0, -1),
            (15, 7, 16, 1, 2, -1), (15, 11, 2, 1, 3, -1),
            (35, 2, 36, 2, 1, None),
            (35, 2, 2, 1, 1, -1), (77, 2, 78, 4, 3, None),
            (143, 5, 144, 2, 3, 1), (221, 2, 222, 5, 7, None),
            (35, 5, 36, 1, 0, None)):
        row = torus_draw(N, D, E, a, b, character=c)
        if row['status'] == 'accepted':
            assert row['image'] == list(local_power(tuple(row['torus']), E, D, N))
        public.append(row)
    # Literal public-path counts for two declared complete raw grids.
    raw_controls = []
    for N, D in ((15, 7), (15, 11), (35, 2)):
        for c in (None, -1, 1):
            counts = Counter()
            image_counts = Counter()
            for a, b in product(range(N), repeat=2):
                row = torus_draw(N, D, N+1, a, b, character=c)
                counts[row['status']] += 1
                if row['status'] == 'accepted':
                    image_counts[tuple(row['image'])] += 1
            raw_controls.append(dict(N=N, D=D, E=N+1, character=c,
                                     statuses=dict(sorted(counts.items())),
                                     images=[dict(image=list(z), count=n) for z, n in sorted(image_counts.items())]))
            p, q = (3, 5) if N == 15 else (5, 7)
            l, r = local_table(p, D, N+1), local_table(q, D, N+1)
            law = exact_joint(p, q, D, N+1, c, l, r)
            assert counts['factor'] == law['raw_factor_count']
            assert counts['norm_rejected'] == law['raw_norm_reject_count']
            assert counts['character_rejected'] == law['raw_character_reject_count']
            assert counts['accepted'] == law['raw_accept_count']
    # Public pair readouts cover every CRT pair in three small image models.
    pair_checks = []
    pair_count = 0
    for N, p, q, D, E in ((15, 3, 5, 7, 1), (15, 3, 5, 11, 2),
                          (35, 5, 7, 2, 2), (77, 7, 11, 2, 78)):
        lt, rt = local_table(p, D, E), local_table(q, D, E)
        images = [(tuple(x['image']), tuple(y['image'])) for x, y in product(lt['image_rows'], rt['image_rows'])]
        factors = joint = repeats = 0
        witnesses = {}
        for (xp, xq), (yp, yq) in product(images, repeat=2):
            x = tuple(crt(a, b, p, q) for a, b in zip(xp, xq))
            y = tuple(crt(a, b, p, q) for a, b in zip(yp, yq))
            rec = pair_readout(N, x, y)
            expected = pattern(xp, yp) != pattern(xq, yq)
            assert (rec['status'] == 'factor') == expected
            assert rec['joint_equality_factor'] == ((xp == yp) != (xq == yq))
            factors += expected
            joint += rec['joint_equality_factor']
            repeats += x == y
            tag = 'factor_extra' if expected and not rec['joint_equality_factor'] else rec['status']
            witnesses.setdefault(tag, dict(x=list(x), y=list(y), readout=rec))
        pair_count += len(images)**2
        pair_checks.append(dict(N=N, D=D, E=E, distinct_images=len(images),
                                ordered_pairs=len(images)**2, coordinate_factor_count=factors,
                                joint_equality_factor_count=joint, repeated_images=repeats,
                                witnesses=witnesses))
    caps = [torus_draw(35, 2, 36, 2, 1, **kw) for kw in (
        {'max_modulus_bits': 5}, {'max_exponent_bits': 5},
        {'max_quadratic_multiplications': 0}, {'max_storage_bits': 0})]
    assert all(x['status'] == 'resource_limit' and not any(x['work'].values()) for x in caps)
    caps += [choose_discriminant(35, max_candidates=0),
             pair_readout(35, (1, 0), (1, 0), max_modulus_bits=5)]
    malformed = []
    for args in ((15, 7, 0, 1, 0), (14, 3, 2, 1, 0), (15, 7, 2, 15, 0), (15, 1, 2, 1, 0)):
        try:
            torus_draw(*args)
        except ValueError as err:
            malformed.append(dict(arguments=list(args), error=str(err)))
        else:
            raise AssertionError('malformed input accepted')
    return dict(schema='torus-source-checks-v1', all_passed=True,
                scope='Exact bounded diagnostic laws; no general acquisition bound.',
                declared_pairs=[[3, 5], [5, 7], [7, 11], [11, 13], [13, 17]],
                declared_discriminants=[list(x) for x in declared],
                models=models, public_draws=public, complete_raw_controls=raw_controls,
                pair_readout_controls=pair_checks, caps=caps, malformed=malformed,
                summary=dict(models=len(models), local_raw_pairs=total_local_raw,
                             local_torus_rows=total_torus_rows,
                             ordered_torus_pairs_in_laws=total_joint_pairs,
                             literal_public_raw_pairs=sum(x['N']**2 for x in raw_controls),
                             literal_public_image_pairs=pair_count, caps=len(caps),
                             malformed=len(malformed)))


def large_checks():
    fixture = Path(__file__).parent/'fixtures'/'orders-inputs.json'
    raw = fixture.read_bytes()
    data = json.loads(raw)
    models = []
    # These seeds and sizes were declared before any large draw was run.
    seeds = {2048: [2026112721, 2026112722], 4096: [2026112731, 2026112732]}
    for prior in data['models']:
        bits, N = prior['bits'], prior['N']
        if bits not in seeds:
            continue
        assert N.bit_length() == bits
        start = perf_counter()
        selection = choose_discriminant(N, max_candidates=256)
        selection_time = perf_counter()-start
        E = N+1
        if selection['status'] != 'selected':
            # A bounded deterministic scan is not guaranteed to find D.
            unused_draws = []
            for seed in seeds[bits]:
                rng = random.Random(seed)
                unused_draws.append(dict(seed=seed, raw_pair=[rng.randrange(N), rng.randrange(N)],
                                         status='not_run', reason='discriminant_scan_exit'))
            models.append(dict(bits=bits, N=N, E=E, selection=selection,
                               discriminant_scan_cap=256,
                               elapsed_discriminant_scan_seconds=selection_time,
                               draws=unused_draws, pair_readouts=[]))
            continue
        D = selection['D']
        draws = []
        for seed in seeds[bits]:
            rng = random.Random(seed)
            a, b = rng.randrange(N), rng.randrange(N)
            variants = []
            for c in (None, -1):
                start = perf_counter()
                row = torus_draw(N, D, E, a, b, character=c)
                elapsed = perf_counter()-start
                # This separate check is outside the measured public routine.
                if row['status'] == 'accepted':
                    assert tuple(row['image']) == local_power(tuple(row['torus']), E, D, N)
                variants.append(dict(character=c, elapsed_public_draw_seconds=elapsed, result=row))
            draws.append(dict(seed=seed, raw_pair=[a, b], variants=variants))
        readouts = []
        for c in (None, -1):
            images = [v['result']['image'] for d in draws for v in d['variants']
                      if v['character'] == c and v['result']['status'] == 'accepted']
            if len(images) == 2:
                start = perf_counter()
                out = pair_readout(N, images[0], images[1])
                elapsed = perf_counter()-start
                readouts.append(dict(character=c, elapsed_public_readout_seconds=elapsed, result=out))
            else:
                readouts.append(dict(character=c, result=dict(status='insufficient_accepted_draws',
                                                               accepted_draws=len(images))))
        models.append(dict(bits=bits, N=N, D=D, E=E, selection=selection,
                           discriminant_scan_cap=256,
                           elapsed_discriminant_scan_seconds=selection_time,
                           draws=draws, pair_readouts=readouts))
    assert [m['bits'] for m in models] == [2048, 4096]
    return dict(schema='torus-source-large-v1', all_passed=True,
                fixture='code/fixtures/orders-inputs.json', fixture_sha256=sha256(raw).hexdigest(),
                scope='Two raw draws per fixed modulus; no reseeding and no acquisition-rate claim.',
                timing_scope='Public routines only; independent right-to-left checks excluded.',
                method='Python integer binary powering in dimension two; no local factors supplied.',
                models=models,
                summary=dict(raw_draws=sum(len(m['draws']) for m in models),
                             planned_character_variants=8,
                             character_variants=sum(len(d.get('variants', [])) for m in models for d in m['draws']),
                             statuses=dict(Counter(v['result']['status'] for m in models
                                                   for d in m['draws'] for v in d.get('variants', []))),
                             readout_statuses=[r['result']['status'] for m in models for r in m['pair_readouts']] ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('checks', 'large'))
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = small_checks() if args.mode == 'checks' else large_checks()
    result['source'] = 'code/torus_source.py'
    result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['summary'], sort_keys=True))


if __name__ == '__main__':
    main()
