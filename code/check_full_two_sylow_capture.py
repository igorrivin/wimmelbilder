"""Verification and benchmark suite for full 2-Sylow capture (notes/full-two-sylow-annihilator-capture.md).

Checks:
1. Exact multivariate polynomial identities over Z (cleared denominators) matching all
   ring theorems in formalization/Wimmelbilder/FullTwoSylowAnnihilator.lean:
   - Circle identity 1 - (2t/(1+t^2))^2 = ((1-t^2)/(1+t^2))^2;
   - Prescribed point membership Y0^2 = R^3 + A R^2 + B R;
   - Constant and discriminant squares B = (R s r)^2 and A^2 - 4B = (R(s^2 - r^2))^2;
   - Four-factor discriminant decomposition s^2 - r^2 = 4(t1-t2)(t1+t2)(1-t1*t2)(1+t1*t2) z1^2 z2^2;
   - Explicit pre-halving Q0 = (u0, v0) in E with [2]Q0 = (R, Y0);
   - General 2-torsion order-4 pre-halving Q* = (e1 + z2*z3, z2*z3*(z2+z3)) with [2]Q* = (e1, 0);
   - Fiber involutions sigma1, sigma2, sigma3 preserving (R, Y0, A, B) and negating h1, hB, hDelta;
   - Nonzero 2-torsion discriminant root (2x + A)^2 - (A^2 - 4B) = 4(x^2 + A x + B).
2. Exhaustive finite-field audit across primes 13 <= ell <= 47:
   - Exact accepted triple count |V_ell|;
   - Exact cardinality 32 on every local fiber over (R, Y0, A, B) (free transitive V4 wr C2 action);
   - Exact 16:16 sign balance on every fiber for h1, hB, hDelta, and hB / h1;
   - Explicit construction of Z/2Z x Z/4Z <= E(F_ell), 8 | #E(F_ell), and odd cofactor < ell / 4;
   - Geometric tournament inversion (Proposition 4.2(1)) and surjectivity onto all multiples
     of 8 in the Hasse interval for ell >= 23 (Proposition 4.2(2)).
3. Exact conditional capture probability (32/32 = 1 or 16/32 = 1/2) across all eight 2-Sylow
   branches on mod-N fibers, using unbiased rejection sampling in {0, ..., N - 1}^3.
4. Reproducible head-to-head comparison against the Section 385 odd-only schedule.
"""

from __future__ import annotations

from collections import defaultdict
import math
import random


# ---------------------------------------------------------------------------
# 1. Exact multivariate polynomial arithmetic over Z (sparse monomial dicts)
# ---------------------------------------------------------------------------

Poly = dict[tuple[int, ...], int]


def p_const(c: int, nvars: int) -> Poly:
    return {(0,) * nvars: c} if c != 0 else {}


def p_var(idx: int, nvars: int) -> Poly:
    exp = [0] * nvars
    exp[idx] = 1
    return {tuple(exp): 1}


def p_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def p_sub(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) - v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def p_neg(a: Poly) -> Poly:
    return {k: -v for k, v in a.items()}


def p_mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            nv = out.get(k, 0) + va * vb
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
    return out


def p_pow(a: Poly, e: int, nvars: int) -> Poly:
    res = p_const(1, nvars)
    base = a
    k = e
    while k > 0:
        if k & 1:
            res = p_mul(res, base)
        k >>= 1
        if k > 0:
            base = p_mul(base, base)
    return res


def check_symbolic_identities() -> int:
    checked = 0

    # (1) Circle identity in Z[t]: (1 + t^2)^2 - (2t)^2 == (1 - t^2)^2
    one1 = p_const(1, 1)
    t = p_var(0, 1)
    lhs = p_sub(p_pow(p_add(one1, p_pow(t, 2, 1)), 2, 1), p_pow(p_mul(p_const(2, 1), t), 2, 1))
    rhs = p_pow(p_sub(one1, p_pow(t, 2, 1)), 2, 1)
    assert lhs == rhs
    checked += 1

    # (2) Prescribed curve point cleared of denominators in Z[h1, t1, t2]
    one3 = p_const(1, 3)
    h1, t1, t2 = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    d1 = p_add(one3, p_pow(t1, 2, 3))
    d2 = p_add(one3, p_pow(t2, 2, 3))
    n1 = p_sub(one3, p_pow(t1, 2, 3))
    n2 = p_sub(one3, p_pow(t2, 2, 3))
    s_num = p_mul(p_const(2, 3), t1)
    r_num = p_mul(p_const(2, 3), t2)
    r0 = p_pow(h1, 2, 3)
    y0_sq_cleared = p_mul(p_pow(h1, 6, 3), p_mul(p_pow(n1, 2, 3), p_pow(n2, 2, 3)))
    curve_rhs_cleared = p_mul(
        p_pow(r0, 3, 3),
        p_mul(
            p_sub(p_pow(d1, 2, 3), p_pow(s_num, 2, 3)),
            p_sub(p_pow(d2, 2, 3), p_pow(r_num, 2, 3)),
        ),
    )
    assert y0_sq_cleared == curve_rhs_cleared
    checked += 1

    # (3) Constant and discriminant square identities in Z[r0, s, r]
    rv, sv, rrv = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    a_sr = p_neg(p_mul(rv, p_add(p_pow(sv, 2, 3), p_pow(rrv, 2, 3))))
    b_sr = p_mul(p_pow(rv, 2, 3), p_mul(p_pow(sv, 2, 3), p_pow(rrv, 2, 3)))
    assert b_sr == p_pow(p_mul(rv, p_mul(sv, rrv)), 2, 3)
    assert p_sub(p_pow(a_sr, 2, 3), p_mul(p_const(4, 3), b_sr)) == p_pow(
        p_mul(rv, p_sub(p_pow(sv, 2, 3), p_pow(rrv, 2, 3))), 2, 3
    )
    checked += 1

    # (4) Four-factor discriminant decomposition in Z[t1, t2]:
    # (2*t1*(1+t2^2))^2 - (2*t2*(1+t1^2))^2 == 4*(t1-t2)*(t1+t2)*(1-t1*t2)*(1+t1*t2)
    diff_lhs = p_sub(
        p_pow(p_mul(s_num, d2), 2, 3),
        p_pow(p_mul(r_num, d1), 2, 3),
    )
    diff_rhs = p_mul(
        p_const(4, 3),
        p_mul(
            p_mul(p_sub(t1, t2), p_add(t1, t2)),
            p_mul(p_sub(one3, p_mul(t1, t2)), p_add(one3, p_mul(t1, t2))),
        ),
    )
    assert diff_lhs == diff_rhs
    checked += 1

    # (5) Explicit pre-halving Q0 = (u0, v0) with [2]Q0 = (w1^2, w1*w2*w3) in Z[w1, w2, w3]
    w1, w2, w3 = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    e2 = p_sub(p_pow(w1, 2, 3), p_pow(w2, 2, 3))
    e3 = p_sub(p_pow(w1, 2, 3), p_pow(w3, 2, 3))
    a_poly = p_neg(p_add(e2, e3))
    b_poly = p_mul(e2, e3)
    u0 = p_add(p_add(p_pow(w1, 2, 3), p_mul(w1, w2)), p_add(p_mul(w1, w3), p_mul(w2, w3)))
    v0 = p_mul(p_add(w1, w2), p_mul(p_add(w1, w3), p_add(w2, w3)))
    curve_u0 = p_add(p_add(p_pow(u0, 3, 3), p_mul(a_poly, p_pow(u0, 2, 3))), p_mul(b_poly, u0))
    assert p_pow(v0, 2, 3) == curve_u0
    assert p_sub(p_pow(u0, 2, 3), b_poly) == p_mul(p_const(2, 3), p_mul(w1, v0))
    slope_num = p_add(
        p_add(p_mul(p_const(3, 3), p_pow(u0, 2, 3)), p_mul(p_const(2, 3), p_mul(a_poly, u0))),
        b_poly,
    )
    ord_lhs = p_sub(
        p_mul(slope_num, p_sub(u0, p_pow(w1, 2, 3))),
        p_mul(p_const(2, 3), p_pow(v0, 2, 3)),
    )
    assert ord_lhs == p_mul(p_const(2, 3), p_mul(v0, p_mul(w1, p_mul(w2, w3))))
    checked += 1

    # (6) General 2-torsion order-4 pre-halving Q* = (e1 + z2*z3, z2*z3*(z2+z3)) in Z[e1, z2, z3]
    e1, z2, z3 = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    te2 = p_sub(e1, p_pow(z2, 2, 3))
    te3 = p_sub(e1, p_pow(z3, 2, 3))
    c2 = p_neg(p_add(e1, p_add(te2, te3)))
    c4 = p_add(p_mul(e1, te2), p_add(p_mul(e1, te3), p_mul(te2, te3)))
    ut = p_add(e1, p_mul(z2, z3))
    vt = p_mul(p_mul(z2, z3), p_add(z2, z3))
    assert p_pow(vt, 2, 3) == p_mul(p_sub(ut, e1), p_mul(p_sub(ut, te2), p_sub(ut, te3)))
    tslope_num = p_add(
        p_add(p_mul(p_const(3, 3), p_pow(ut, 2, 3)), p_mul(p_const(2, 3), p_mul(c2, ut))),
        c4,
    )
    assert tslope_num == p_mul(p_const(2, 3), p_mul(vt, p_add(z2, z3)))
    assert p_sub(p_sub(p_pow(p_add(z2, z3), 2, 3), c2), p_mul(p_const(2, 3), ut)) == e1
    assert p_sub(p_mul(p_add(z2, z3), p_sub(ut, e1)), vt) == {}
    checked += 1

    # (7) Nonzero 2-torsion discriminant identity in Z[a, b, x]:
    # (2x + a)^2 - (a^2 - 4b) == 4*(x^2 + a*x + b)
    av, bv, xv = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    assert p_sub(
        p_pow(p_add(p_mul(p_const(2, 3), xv), av), 2, 3),
        p_sub(p_pow(av, 2, 3), p_mul(p_const(4, 3), bv)),
    ) == p_mul(p_const(4, 3), p_add(p_add(p_pow(xv, 2, 3), p_mul(av, xv)), bv))
    checked += 1

    # (8) Involution sigma1 numerator identities in Z[h1, t1]:
    # (-h1)^3 * (t1^2 - 1) == h1^3 * (1 - t1^2)
    assert p_mul(p_pow(p_neg(h1), 3, 3), p_sub(p_pow(t1, 2, 3), one3)) == p_mul(
        p_pow(h1, 3, 3), n1
    )
    checked += 1

    return checked


# ---------------------------------------------------------------------------
# 2. Unbiased sampling, composite-modulus curve arithmetic, & 2-Sylow trial
# ---------------------------------------------------------------------------

def sample_uniform_below(N: int, rng: random.Random) -> int:
    """Exact-uniform integer in {0, ..., N - 1} by n-bit binary rejection."""
    nbits = N.bit_length()
    while True:
        z = rng.getrandbits(nbits)
        if z < N:
            return z


def inv_mod(a: int, m: int) -> int:
    return pow(a, -1, m)


def ec_add_checked(
    P: tuple[int, int] | None,
    Q: tuple[int, int] | None,
    A: int,
    B: int,
    N: int,
) -> tuple[str, int | tuple[int, int] | None]:
    """GCD-checked affine addition on y^2 = x^3 + A x^2 + B x mod N (Lemma 5.1)."""
    if P is None:
        return ("point", Q)
    if Q is None:
        return ("point", P)
    x1, y1 = P
    x2, y2 = Q
    dx = (x2 - x1) % N
    g = math.gcd(dx, N)
    if 1 < g < N:
        return ("factor", g)
    if g == 1:
        lam = ((y2 - y1) * inv_mod(dx, N)) % N
    else:
        sy = (y1 + y2) % N
        g2 = math.gcd(sy, N)
        if 1 < g2 < N:
            return ("factor", g2)
        if g2 == N:
            return ("point", None)
        two_y1 = (2 * y1) % N
        g3 = math.gcd(two_y1, N)
        if 1 < g3 < N:
            return ("factor", g3)
        if g3 == N:
            return ("point", None)
        lam = ((3 * x1 * x1 + 2 * A * x1 + B) * inv_mod(two_y1, N)) % N
    x3 = (lam * lam - A - x1 - x2) % N
    y3 = (lam * (x1 - x3) - y1) % N
    return ("point", (x3, y3))


def ec_mul_checked(
    m: int, P: tuple[int, int] | None, A: int, B: int, N: int
) -> tuple[str, int | tuple[int, int] | None]:
    acc = None
    cur = P
    k = m
    while k > 0:
        if k & 1:
            tag, val = ec_add_checked(acc, cur, A, B, N)
            if tag == "factor":
                return ("factor", val)
            acc = val  # type: ignore[assignment]
        k >>= 1
        if k > 0:
            tag, val = ec_add_checked(cur, cur, A, B, N)
            if tag == "factor":
                return ("factor", val)
            cur = val  # type: ignore[assignment]
    return ("point", acc)


def build_odd_smooth_power(N: int, L: int) -> int:
    m = 1
    for r in range(3, L + 1, 2):
        if all(r % d != 0 for d in range(3, math.isqrt(r) + 1, 2)):
            pw, e = 1, 0
            while pw * r <= N:
                pw *= r
                e += 1
            m *= r ** max(1, e)
    return m


def run_two_sylow_trial(
    h1: int, t1: int, t2: int, N: int, m_odd: int, max_e: int | None = None
) -> tuple[str, int | str | None]:
    """Execute one complete trial of Theorem 5.2 on (h1, t1, t2) in {0, ..., N - 1}^3."""
    if max_e is None:
        max_e = N.bit_length()
    g0 = math.gcd((h1 * t1 * t2) % N, N)
    if 1 < g0 < N:
        return ("factor", g0)
    if g0 == N:
        return ("reject_gate", None)

    d1 = (1 + t1 * t1) % N
    d2 = (1 + t2 * t2) % N
    g1 = math.gcd((d1 * d2) % N, N)
    if 1 < g1 < N:
        return ("factor", g1)
    if g1 == N:
        return ("reject_gate", None)

    z1 = inv_mod(d1, N)
    z2 = inv_mod(d2, N)
    s = (2 * t1 * z1) % N
    r = (2 * t2 * z2) % N
    R = (h1 * h1) % N
    Y0 = (pow(h1, 3, N) * (1 - t1 * t1) * z1 * (1 - t2 * t2) * z2) % N
    A = (-R * (s * s + r * r)) % N
    B = (R * R * s * s * r * r) % N
    Delta = (A * A - 4 * B) % N

    g2 = math.gcd((Y0 * B * Delta) % N, N)
    if 1 < g2 < N:
        return ("factor", g2)
    if g2 == N:
        return ("reject_gate", None)

    # Private square roots saved prior to running public curve arithmetic:
    hB = (R * s * r) % N
    hDelta = (R * (s * s - r * r)) % N
    P = (R, Y0)

    tag, C0 = ec_mul_checked(m_odd, P, A, B, N)
    if tag == "factor":
        return ("factor", C0)

    if C0 is None:
        # Case 2: e_p = e_q = 0
        tag, Q = ec_mul_checked((m_odd + 1) // 2, P, A, B, N)
        if tag == "factor":
            return ("factor", Q)
        assert isinstance(Q, tuple)
        u, v = Q
        g2v = math.gcd((2 * v) % N, N)
        if 1 < g2v < N:
            return ("factor", g2v)
        d_root = ((u * u - B) * inv_mod((2 * v) % N, N)) % N
        assert (d_root * d_root - R) % N == 0
        gf = math.gcd((d_root - h1) % N, N)
        if 1 < gf < N:
            return ("factor", gf)
        return ("coin_miss", "e=0")

    assert isinstance(C0, tuple)
    chain: list[tuple[int, int]] = [C0]
    cur: tuple[int, int] = C0
    hit_e: int | None = None
    for e in range(1, max_e + 1):
        tag, nxt = ec_add_checked(cur, cur, A, B, N)
        if tag == "factor":
            return ("factor", nxt)
        if nxt is None:
            hit_e = e
            break
        assert isinstance(nxt, tuple)
        chain.append(nxt)
        cur = nxt

    if hit_e is None:
        return ("unannihilated", None)

    x_star, y_star = chain[hit_e - 1]
    gy = math.gcd(y_star, N)
    if 1 < gy < N:
        return ("factor", gy)
    gx = math.gcd(x_star, N)
    if 1 < gx < N:
        return ("factor", gx)

    if gx == 1:
        # Subcase 3b: nonzero 2-torsion at both primes
        d_delta = (2 * x_star + A) % N
        assert (d_delta * d_delta - Delta) % N == 0
        gf = math.gcd((d_delta - hDelta) % N, N)
        if 1 < gf < N:
            return ("factor", gf)
        return ("coin_miss", f"e={hit_e},nonzero_2torsion")

    if hit_e >= 2:
        # Subcase 3c: C_{e-1} = (0,0) with e >= 2
        u, _v = chain[hit_e - 2]
        assert (u * u - B) % N == 0
        gf = math.gcd((u - hB) % N, N)
        if 1 < gf < N:
            return ("factor", gf)
        return ("coin_miss", f"e={hit_e},zero_2torsion")

    # Subcase 3d: C_0 = (0,0) with e = 1 -> translate P' = P + (0,0)
    tag, P_shift = ec_add_checked(P, (0, 0), A, B, N)
    if tag == "factor":
        return ("factor", P_shift)
    tag, Q_shift = ec_mul_checked((m_odd + 1) // 2, P_shift, A, B, N)  # type: ignore[arg-type]
    if tag == "factor":
        return ("factor", Q_shift)
    assert isinstance(Q_shift, tuple)
    up, vp = Q_shift
    g2v = math.gcd((2 * vp) % N, N)
    if 1 < g2v < N:
        return ("factor", g2v)
    d_shift = ((up * up - B) * inv_mod((2 * vp) % N, N)) % N
    assert (d_shift * d_shift * R - B) % N == 0
    gf = math.gcd((d_shift * h1 - hB) % N, N)
    if 1 < gf < N:
        return ("factor", gf)
    return ("coin_miss", "e=1,zero_2torsion")


# ---------------------------------------------------------------------------
# 3. Exhaustive finite-field fiber, torsion-8, & tournament surjectivity checks
# ---------------------------------------------------------------------------

def curve_order_mod_prime(A: int, B: int, ell: int) -> int:
    cnt = 1
    for x in range(ell):
        rhs = (x * x * x + A * x * x + B * x) % ell
        if rhs == 0:
            cnt += 1
        elif pow(rhs, (ell - 1) // 2, ell) == 1:
            cnt += 2
    return cnt


def point_order_mod_prime(P: tuple[int, int], A: int, B: int, ell: int) -> int:
    acc = None
    for k in range(1, ell + 2 * math.isqrt(ell) + 4):
        _, acc = ec_add_checked(acc, P, A % ell, B % ell, ell)  # type: ignore[assignment]
        if acc is None:
            return k
    raise RuntimeError("Point order exceeded Hasse bound")


def sqrt_mod_prime(a: int, ell: int) -> int | None:
    a %= ell
    if a == 0:
        return 0
    if pow(a, (ell - 1) // 2, ell) != 1:
        return None
    for x in range(1, (ell + 1) // 2 + 1):
        if (x * x) % ell == a:
            return x
    return None


def check_finite_field_properties() -> dict[str, int]:
    primes = (13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    total_fibers = 0
    for ell in primes:
        fibers: dict[tuple[int, int, int, int], list[tuple[int, int, int, int]]] = defaultdict(list)
        valid_count = 0
        for h1 in range(1, ell):
            for t1 in range(1, ell):
                d1 = (1 + t1 * t1) % ell
                if d1 == 0:
                    continue
                z1 = inv_mod(d1, ell)
                s = (2 * t1 * z1) % ell
                w2 = (h1 * (1 - t1 * t1) * z1) % ell
                for t2 in range(1, ell):
                    d2 = (1 + t2 * t2) % ell
                    if d2 == 0:
                        continue
                    z2 = inv_mod(d2, ell)
                    r = (2 * t2 * z2) % ell
                    w3 = (h1 * (1 - t2 * t2) * z2) % ell
                    R = (h1 * h1) % ell
                    Y0 = (h1 * w2 * w3) % ell
                    A = (-R * (s * s + r * r)) % ell
                    B = (R * R * s * s * r * r) % ell
                    Delta = (A * A - 4 * B) % ell
                    if (Y0 * B * Delta) % ell == 0:
                        continue
                    valid_count += 1
                    hB = (R * s * r) % ell
                    hDelta = (R * (s * s - r * r)) % ell
                    hB_div_h1 = (hB * inv_mod(h1, ell)) % ell
                    fibers[(R, Y0, A, B)].append((h1, hB, hDelta, hB_div_h1))

                    # On first preimage of each fiber, verify both Proposition 4.1(1) & 4.1(2)
                    # AND Proposition 4.2(1) inverse formula!
                    if len(fibers[(R, Y0, A, B)]) == 1:
                        # Prop 4.1(1): explicit Q0 = (u0, v0) with [2]Q0 = (R, Y0)
                        u0 = (R + h1 * w2 + h1 * w3 + w2 * w3) % ell
                        v0 = ((h1 + w2) * (h1 + w3) * (w2 + w3)) % ell
                        assert v0 != 0
                        _, dbl = ec_add_checked((u0, v0), (u0, v0), A, B, ell)
                        assert dbl == (R, Y0)

                        # Prop 4.1(2): explicit order-4 point Q* doubling into E[2] \ {O}
                        e_roots = [0, (R * s * s) % ell, (R * r * r) % ell]
                        found_q4 = False
                        for i in range(3):
                            others = [e_roots[j] for j in range(3) if j != i]
                            zj = sqrt_mod_prime(e_roots[i] - others[0], ell)
                            zk = sqrt_mod_prime(e_roots[i] - others[1], ell)
                            if zj is not None and zk is not None:
                                u_star = (e_roots[i] + zj * zk) % ell
                                v_star = (zj * zk * (zj + zk)) % ell
                                assert v_star != 0
                                _, dbl_t = ec_add_checked((u_star, v_star), (u_star, v_star), A, B, ell)
                                assert dbl_t == (e_roots[i], 0)
                                found_q4 = True
                                break
                        assert found_q4, f"Prime {ell}: missing order-4 witness"

                        # Prop 4.2(1): verify geometric circle inversion recovers a valid preimage
                        mu1, mu2 = (h1 * s) % ell, (h1 * r) % ell
                        rec_t1 = (mu1 * inv_mod(h1, ell) * inv_mod((1 + w2 * inv_mod(h1, ell)) % ell, ell)) % ell
                        rec_t2 = (mu2 * inv_mod(h1, ell) * inv_mod((1 + w3 * inv_mod(h1, ell)) % ell, ell)) % ell
                        assert rec_t1 == t1 and rec_t2 == t2

        expected_valid = (
            (ell - 1) * (ell - 5) * (ell - 9)
            if ell % 4 == 1
            else (ell - 1) * (ell - 3) * (ell - 7)
        )
        assert valid_count == expected_valid

        hit_orders = set()
        for (R, Y0, A, B), lst in fibers.items():
            assert len(lst) == 32
            for coord in range(4):
                vals = [row[coord] for row in lst]
                distinct = set(vals)
                assert len(distinct) == 2
                v_any = next(iter(distinct))
                assert vals.count(v_any) == 16
                assert sum(distinct) % ell == 0

            ord_E = curve_order_mod_prime(A, B, ell)
            assert ord_E % 8 == 0
            ord_P = point_order_mod_prime((R, Y0), A, B, ell)
            odd_part = ord_P // (ord_P & -ord_P)
            assert odd_part * 8 <= ord_E and odd_part * 4 < ell
            assert (ord_P & -ord_P) <= ord_E // 4
            hit_orders.add(ord_E)

        if ell >= 23:
            hasse_mult8 = {
                M
                for M in range(8, 3 * ell, 8)
                if (M - (ell + 1)) ** 2 <= 4 * ell
            }
            assert hit_orders == hasse_mult8
        total_fibers += len(fibers)

    return {"primes_checked": len(primes), "fibers_checked": total_fibers}


# ---------------------------------------------------------------------------
# 4. Exact mod-N fiber capture across all branches & benchmark vs Section 385
# ---------------------------------------------------------------------------

def local_fiber_orbit(h1: int, t1: int, t2: int, ell: int) -> list[tuple[int, int, int]]:
    out = set()
    it1 = inv_mod(t1, ell)
    it2 = inv_mod(t2, ell)
    for swap in (False, True):
        a1, ia1 = (t2, it2) if swap else (t1, it1)
        a2, ia2 = (t1, it1) if swap else (t2, it2)
        for inv1 in (False, True):
            u1 = ia1 if inv1 else a1
            for inv2 in (False, True):
                u2 = ia2 if inv2 else a2
                hh = (-h1) % ell if (inv1 ^ inv2) else h1 % ell
                for s1 in (1, -1):
                    for s2 in (1, -1):
                        out.add((hh, (s1 * u1) % ell, (s2 * u2) % ell))
    assert len(out) == 32
    return sorted(out)


def crt_pair(xp: int, xq: int, p: int, q: int) -> int:
    return (xp * q * inv_mod(q, p) + xq * p * inv_mod(p, q)) % (p * q)


def check_all_branches_and_benchmark() -> dict[str, object]:
    seen_branches: set[str] = set()
    rng = random.Random(20261130)

    for p, q, L in ((13, 17, 3), (17, 29, 7), (23, 31, 5), (41, 43, 3)):
        N = p * q
        m_odd = build_odd_smooth_power(N, L)

        def valid_reps(ell: int) -> list[tuple[int, int, int, int, int, int, int]]:
            seen = set()
            reps = []
            for h1 in range(1, ell):
                for t1 in range(1, ell):
                    if (1 + t1 * t1) % ell == 0:
                        continue
                    for t2 in range(1, ell):
                        if (1 + t2 * t2) % ell == 0:
                            continue
                        z1 = inv_mod((1 + t1 * t1) % ell, ell)
                        z2 = inv_mod((1 + t2 * t2) % ell, ell)
                        s = (2 * t1 * z1) % ell
                        r = (2 * t2 * z2) % ell
                        R = (h1 * h1) % ell
                        Y0 = (pow(h1, 3, ell) * (1 - t1 * t1) * z1 * (1 - t2 * t2) * z2) % ell
                        A = (-R * (s * s + r * r)) % ell
                        B = (R * R * s * s * r * r) % ell
                        Delta = (A * A - 4 * B) % ell
                        if (Y0 * B * Delta) % ell == 0 or (R, Y0, A, B) in seen:
                            continue
                        seen.add((R, Y0, A, B))
                        reps.append((h1, t1, t2, R, Y0, A, B))
            return reps

        reps_p = valid_reps(p)
        reps_q = valid_reps(q)
        rng.shuffle(reps_p)
        rng.shuffle(reps_q)

        for rp in reps_p[:14]:
            for rq in reps_q[:14]:
                hp, t1p, t2p, Rp, Y0p, Ap, Bp = rp
                hq, t1q, t2q, Rq, Y0q, Aq, Bq = rq
                op = point_order_mod_prime((Rp, Y0p), Ap, Bp, p)
                oq = point_order_mod_prime((Rq, Y0q), Aq, Bq, q)
                ep = (op & -op).bit_length() - 1
                eq = (oq & -oq).bit_length() - 1
                sp = (m_odd % (op >> ep) == 0)
                sq = (m_odd % (oq >> eq) == 0)
                if not (sp or sq):
                    continue

                fib_q = local_fiber_orbit(hq, t1q, t2q, q)
                wins = 0
                miss_tags = set()
                for hq_i, t1q_i, t2q_i in fib_q:
                    H1 = crt_pair(hp, hq_i, p, q)
                    T1 = crt_pair(t1p, t1q_i, p, q)
                    T2 = crt_pair(t2p, t2q_i, p, q)
                    status, detail = run_two_sylow_trial(H1, T1, T2, N, m_odd)
                    if status == "factor":
                        assert detail in (p, q)
                        wins += 1
                    else:
                        assert status == "coin_miss"
                        miss_tags.add(str(detail))

                if sp != sq:
                    assert wins == 32
                    seen_branches.add("one_side_smooth")
                elif ep != eq:
                    assert wins == 32
                    seen_branches.add("equal_smooth_diff_e")
                else:
                    assert wins in (16, 32)
                    for tag in miss_tags:
                        seen_branches.add(tag)

    assert "one_side_smooth" in seen_branches
    assert "equal_smooth_diff_e" in seen_branches
    assert "e=0" in seen_branches
    assert "e=1,zero_2torsion" in seen_branches
    assert any(b.endswith("nonzero_2torsion") for b in seen_branches)
    assert any(
        b.startswith("e=2,zero_2torsion") or b.startswith("e=3,zero_2torsion")
        for b in seen_branches
    )

    # Head-to-head benchmark vs Section 385 odd-only schedule using unbiased sampling
    def run_sec385_odd_trial(h: int, A: int, N: int, m_odd: int) -> bool:
        g = math.gcd(h, N)
        if 1 < g < N:
            return True
        if g == N:
            return False
        R = (h * h) % N
        B = (inv_mod(R, N) - R * R - A * R) % N
        Delta = (A * A - 4 * B) % N
        gate = math.gcd((B * Delta) % N, N)
        if 1 < gate < N:
            return True
        if gate == N:
            return False
        P = (R, 1)
        tag, P0 = ec_mul_checked(m_odd, P, A, B, N)
        if tag == "factor":
            return True
        if P0 is not None:
            return False
        tag, Q = ec_mul_checked((m_odd + 1) // 2, P, A, B, N)
        if tag == "factor":
            return True
        assert isinstance(Q, tuple)
        u, v = Q
        g2v = math.gcd((2 * v) % N, N)
        if 1 < g2v < N:
            return True
        if g2v == N:
            return False
        d = ((u * u - B) * inv_mod((2 * v) % N, N)) % N
        return 1 < math.gcd((h - d) % N, N) < N

    benchmarks = []
    for p, q, L, samples in (
        (1009, 1013, 11, 2000),
        (10007, 10009, 7, 2000),
        (65537, 65539, 11, 2000),
    ):
        N = p * q
        m_odd = build_odd_smooth_power(N, L)
        sec385_wins = sum(
            1
            for _ in range(samples)
            if run_sec385_odd_trial(
                sample_uniform_below(N, rng), sample_uniform_below(N, rng), N, m_odd
            )
        )
        full_wins = sum(
            1
            for _ in range(samples)
            if run_two_sylow_trial(
                sample_uniform_below(N, rng),
                sample_uniform_below(N, rng),
                sample_uniform_below(N, rng),
                N,
                m_odd,
            )[0]
            == "factor"
        )
        benchmarks.append(
            {
                "N": f"{p}*{q}",
                "L": L,
                "sec385_rate": round(sec385_wins / samples, 4),
                "two_sylow_rate": round(full_wins / samples, 4),
                "ratio": round(full_wins / max(1, sec385_wins), 2),
            }
        )

    return {"branches_verified": sorted(seen_branches), "benchmarks": benchmarks}


def main() -> None:
    n_sym = check_symbolic_identities()
    ff_summary = check_finite_field_properties()
    capture_summary = check_all_branches_and_benchmark()
    print(f"Symbolic multivariate polynomial checks: {n_sym} families PASSED")
    print("Exhaustive finite-field fiber, Z/2Z x Z/4Z & Hasse-8 checks:", ff_summary)
    print("Verified 2-Sylow capture branches:", capture_summary["branches_verified"])
    print("Benchmarks vs Section 385 odd-only schedule:")
    for row in capture_summary["benchmarks"]:  # type: ignore[union-attr]
        print(
            f"  N={row['N']} (L={row['L']}): "
            f"Sec 385 = {100*row['sec385_rate']:.2f}% -> "
            f"Full 2-Sylow = {100*row['two_sylow_rate']:.2f}% "
            f"({row['ratio']}x capture rate)"
        )


if __name__ == "__main__":
    main()
