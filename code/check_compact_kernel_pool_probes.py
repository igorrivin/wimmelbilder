"""Verification suite for compact square-kernel readout, full-pool unit recombination,
and asymmetric-prefix lattice ideal probes.

Companion notes:
- notes/compact-square-kernel-readout.md
- notes/full-pool-unit-recombination.md
- notes/asymmetric-prefix-lattice-probes.md
- notes/compact-kernel-pool-probes-formalization.md
- formalization/Wimmelbilder/CompactKernelPoolProbes.lean
"""

from __future__ import annotations

from fractions import Fraction
import math
import random


# ---------------------------------------------------------------------------
# Univariate polynomial arithmetic over Z and Q
# ---------------------------------------------------------------------------

def poly_trim(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out if out else [Fraction(0)]


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    out = [
        (a[i] if i < len(a) else Fraction(0))
        + (b[i] if i < len(b) else Fraction(0))
        for i in range(n)
    ]
    return poly_trim(out)


def poly_sub(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    out = [
        (a[i] if i < len(a) else Fraction(0))
        - (b[i] if i < len(b) else Fraction(0))
        for i in range(n)
    ]
    return poly_trim(out)


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai != 0:
            for j, bj in enumerate(b):
                out[i + j] += ai * bj
    return poly_trim(out)


def poly_divmod(num: list[Fraction], den: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    num = poly_trim(num)
    den = poly_trim(den)
    d_deg = len(den) - 1
    assert den[-1] != 0
    if len(num) - 1 < d_deg:
        return [Fraction(0)], num
    rem = list(num)
    quot = [Fraction(0)] * (len(num) - d_deg)
    for k in range(len(num) - 1, d_deg - 1, -1):
        if len(rem) - 1 == k and rem[k] != 0:
            c = rem[k] / den[-1]
            quot[k - d_deg] = c
            for j in range(d_deg + 1):
                rem[k - d_deg + j] -= c * den[j]
            rem = poly_trim(rem)
    return poly_trim(quot), poly_trim(rem)


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0)]
    return poly_trim([Fraction(i) * p[i] for i in range(1, len(p))])


def poly_eval_mod(p_int: list[int], x: int, mod: int) -> int:
    acc = 0
    for c in reversed(p_int):
        acc = (acc * x + c) % mod
    return acc


def poly_resultant(a: list[Fraction], b: list[Fraction]) -> Fraction:
    """Exact resultant Res(a, b) over Q by Euclidean remainder sequence."""
    a = poly_trim(a)
    b = poly_trim(b)
    if len(a) == 1 and a[0] == 0:
        return Fraction(0)
    if len(b) == 1 and b[0] == 0:
        return Fraction(0)
    res = Fraction(1)
    while len(b) - 1 > 0:
        da = len(a) - 1
        db = len(b) - 1
        _, rem = poly_divmod(a, b)
        if len(rem) == 1 and rem[0] == 0:
            return Fraction(0)
        dr = len(rem) - 1
        if (da * db) % 2 == 1:
            res = -res
        res *= b[-1] ** (da - dr)
        a, b = b, rem
    da = len(a) - 1
    return res * (b[0] ** da)


# ---------------------------------------------------------------------------
# 1. Suite 1: Degree-32 separating-prime cutoff (Proposition 2.1)
# ---------------------------------------------------------------------------

def check_degree_32_cutoff() -> None:
    lambdas = [
        Fraction(1),
        Fraction(3, 2),
        Fraction(2),
        Fraction(4),
        Fraction(10),
        Fraction(100),
        Fraction(1000),
    ]
    for lam in lambdas:
        K = 512 * lam
        X = K ** 32
        lhs_poly = 40 * lam * (K ** 31) + 32 * (lam ** 2) * K + 32 * lam * (K ** 17)
        mid_bound = Fraction(642, 8192) * X
        rhs_main = X / 12
        assert lhs_poly <= mid_bound < rhs_main, f"Failed polynomial cutoff at Lambda={lam}"

        # Also check exact real log X < 32 K
        lam_f = float(lam)
        K_f = 512.0 * lam_f
        log_X = 32.0 * math.log(K_f)
        assert log_X < 32.0 * K_f
        actual_ratio = (
            40.0 * lam_f / K_f
            + (lam_f ** 2) * log_X / (K_f ** 32)
            + lam_f * log_X / (K_f ** 16)
        )
        assert actual_ratio < 642.0 / 8192.0 < 1.0 / 12.0

        # Compare bit length against old X_old = (64 * Lambda)^64
        bits_new = 32.0 * math.log2(512.0 * lam_f)
        bits_old = 64.0 * math.log2(64.0 * lam_f)
        assert bits_new < bits_old
        if lam >= 1000:
            assert bits_new < 0.60 * bits_old

    print("[PASS] Suite 1: Degree-32 prime cutoff X = (512 * Lambda)^32 verified across 7 scales.")


# ---------------------------------------------------------------------------
# 2. Suite 2: Compact square-kernel & non-maximal order Dedekind-trace readout
# ---------------------------------------------------------------------------

def power_traces(f_int: list[int], max_pow: int) -> list[int]:
    """Exact Newton-sum traces Tr_{K/Q}(alpha^k) for monic f_int of degree d."""
    d = len(f_int) - 1
    assert f_int[-1] == 1
    # f(T) = T^d + a_1 T^{d-1} + ... + a_d, where a_k = f_int[d - k]
    a = [f_int[d - k] for k in range(d + 1)]
    tr = [0] * (max_pow + 1)
    tr[0] = d
    for k in range(1, max_pow + 1):
        if k <= d:
            s = -k * a[k]
            for j in range(1, k):
                s -= a[j] * tr[k - j]
            tr[k] = s
        else:
            s = 0
            for j in range(1, d + 1):
                s -= a[j] * tr[k - j]
            tr[k] = s
    return tr


def dedekind_trace_poly(f_int: list[int], y_q: list[Fraction]) -> list[int]:
    """Compute S(T) = Tr_{K/Q}(y * (f(T) - f(alpha))/(T - alpha)) in Z[T]."""
    d = len(f_int) - 1
    trs = power_traces(f_int, 2 * d)
    # t_s = Tr(y * alpha^s) for 0 <= s < d
    t = []
    for s in range(d):
        val = sum(
            (y_q[ell] if ell < len(y_q) else Fraction(0)) * trs[ell + s]
            for ell in range(d)
        )
        assert val.denominator == 1, f"Non-integral trace {val} for non-integral y!"
        t.append(int(val))
    # S_j = sum_{m = j+1}^d f_m * t_{m - 1 - j}
    S = []
    for j in range(d):
        coeff = sum(f_int[m] * t[m - 1 - j] for m in range(j + 1, d + 1))
        S.append(coeff)
    return S


def check_compact_dedekind_readout() -> None:
    # Integral y outside Z[alpha], with y^2 in Z[alpha].
    # The last model comes from theta^3-theta-1=0 and alpha=theta^2+2theta:
    # [O_K:Z[alpha]]=5, theta=(5alpha+4-alpha^2)/5, and
    # y=theta+1 satisfies y^2=alpha+1. Its selected root modulo 5 is simple.
    models = [
        (
            "quadratic_nonmaximal",
            [20, 0, 1],
            [Fraction(1), Fraction(1, 2)],
        ),
        (
            "cubic_nonmaximal",
            [4, -4, 0, 1],
            [Fraction(1), Fraction(0), Fraction(1, 2)],
        ),
        (
            "quartic_nonmaximal",
            [-4, 4, 0, 0, 1],
            [Fraction(1), Fraction(0), Fraction(1, 2), Fraction(0)],
        ),
        (
            "cubic_shared_index_nonmaximal",
            [-7, -9, -2, 1],
            [Fraction(9, 5), Fraction(1), Fraction(-1, 5)],
        ),
    ]

    checked_semiprimes = 0
    for name, f_int, y_q in models:
        d = len(f_int) - 1
        f_q = [Fraction(c) for c in f_int]
        fp_int = [i * f_int[i] for i in range(1, d + 1)]
        fp_q = [Fraction(c) for c in fp_int]

        # Compute eta_1(alpha) = y^2 mod f(T), must lie in Z[alpha] while y not in Z[alpha]!
        assert any(c.denominator > 1 for c in y_q)
        _, eta1_q = poly_divmod(poly_mul(y_q, y_q), f_q)
        assert all(c.denominator == 1 for c in eta1_q)
        p1_int = [int(eta1_q[i]) if i < len(eta1_q) else 0 for i in range(d)]

        # Base atom 2 (fractional denominator q_2 = 3): p_2(T) = 3 + T, q_2 = 3
        p2_int = [3, 1] + [0] * (d - 2)
        q_den = [1, 3]
        p_atoms = [p1_int, p2_int]

        # Build a multiplicative DAG producing huge signed exponents (> 2^90):
        # Node 0: a_1, Node 1: a_2
        # Node 2: a_1^(-1) * a_2^2
        # Node 3: Node2^(2^45 + 1) => e = [-(2^45 + 1), 2*(2^45 + 1)]
        # Node 4: Node3^(2^45 - 1) * a_1^0 => e_1 = -(2^90 - 1) (ODD NEGATIVE!), e_2 = 2*(2^90 - 1) (EVEN!)
        big_m1 = (1 << 45) + 1
        big_m2 = (1 << 45) - 1
        e_vec = [-(big_m1 * big_m2), 2 * big_m1 * big_m2]
        assert abs(e_vec[0]) > (1 << 89) and e_vec[0] < 0

        # Parity split w_i = 2*z_i + b_i with b_i in {0, 1}
        b_vec = [w % 2 for w in e_vec]
        z_vec = [(w - (w % 2)) // 2 for w in e_vec]
        assert b_vec == [1, 0]
        assert [2 * z + b for z, b in zip(z_vec, b_vec)] == e_vec

        # Reduced 0-1 polynomial eta_c(T) = prod_{b_i=1} (q_i * p_i(T)) = p_1(T), q_c = 1
        q_c = 1
        eta_c_q = [Fraction(c) for c in p1_int]
        S_int = dedekind_trace_poly(f_int, y_q)
        S_q = [Fraction(c) for c in S_int]

        # Verify Theorem 4.1(2): S_c(T)^2 - f'(T)^2 * eta_c(T) = f(T) * Q_c(T) in Z[T]!
        diff_q = poly_sub(poly_mul(S_q, S_q), poly_mul(poly_mul(fp_q, fp_q), eta_c_q))
        Q_q, rem_q = poly_divmod(diff_q, f_q)
        assert rem_q == [Fraction(0)], f"{name}: nonzero remainder {rem_q}"
        assert all(c.denominator == 1 for c in Q_q), f"{name}: non-integral quotient {Q_q}"

        # Find two distinct primes with selected simple roots and unit atom values.
        split_primes = []
        for pr in range(11, 400):
            if all(pr % k != 0 for k in range(2, int(math.isqrt(pr)) + 1)):
                for r0 in range(1, pr):
                    if poly_eval_mod(f_int, r0, pr) == 0:
                        df_m = poly_eval_mod(fp_int, r0, pr)
                        v1_m = poly_eval_mod(p1_int, r0, pr)
                        v2_m = poly_eval_mod(p2_int, r0, pr)
                        if df_m != 0 and v1_m != 0 and v2_m != 0:
                            split_primes.append((pr, r0))
                            break
            if len(split_primes) == 2:
                break
        assert len(split_primes) == 2, f"Not enough split primes for {name}"
        (p_a, g_a), (p_b, g_b) = split_primes
        N = p_a * p_b
        g = next(x for x in range(N) if x % p_a == g_a and x % p_b == g_b)
        if name == "cubic_shared_index_nonmaximal":
            N, g = 35, 28
            assert math.gcd(5, N) == 5  # 5 divides the actual order index.
            assert poly_eval_mod(fp_int, g, N) == 26
        assert poly_eval_mod(f_int, g, N) == 0

        S_g = poly_eval_mod(S_int, g, N)
        fp_g = poly_eval_mod(fp_int, g, N)
        a_vals = [
            (poly_eval_mod(p_atoms[i], g, N) * pow(q_den[i], -1, N)) % N
            for i in range(2)
        ]
        z_prod = 1
        for i in range(2):
            z_prod = (z_prod * pow(a_vals[i], z_vec[i], N)) % N
        r_c = (S_g * pow(q_c * fp_g, -1, N) * z_prod) % N

        gamma_g = 1
        for i in range(2):
            gamma_g = (gamma_g * pow(a_vals[i], e_vec[i], N)) % N
        assert (r_c * r_c) % N == gamma_g, f"{name}: modular root mismatch!"
        checked_semiprimes += 1

    print(
        f"[PASS] Suite 2: Compact Dedekind-trace readout verified across {checked_semiprimes} "
        "non-maximal orders (degrees 2, 3, 4) with >90-bit signed exponents."
    )


# ---------------------------------------------------------------------------
# 3. Suite 3: Full-pool HNF odd-sum recombination & Cramer-sublattice trap
# ---------------------------------------------------------------------------

def int_kernel_hnf(E: list[list[int]]) -> list[list[int]]:
    """Exact saturated Z-basis of ker_Z(E) via unimodular column HNF."""
    s = len(E)
    P = len(E[0])
    A = [row[:] for row in E]
    U = [[1 if i == j else 0 for j in range(P)] for i in range(P)]
    piv = 0
    for r in range(s):
        while True:
            nz = [c for c in range(piv, P) if A[r][c] != 0]
            if not nz:
                break
            c_min = min(nz, key=lambda c: abs(A[r][c]))
            if c_min != piv:
                for rr in range(s):
                    A[rr][piv], A[rr][c_min] = A[rr][c_min], A[rr][piv]
                for rr in range(P):
                    U[rr][piv], U[rr][c_min] = U[rr][c_min], U[rr][piv]
            if A[r][piv] < 0:
                for rr in range(s):
                    A[rr][piv] = -A[rr][piv]
                for rr in range(P):
                    U[rr][piv] = -U[rr][piv]
            if len(nz) == 1:
                piv += 1
                break
            for c in range(piv + 1, P):
                if A[r][c] != 0:
                    q_div = A[r][c] // A[r][piv]
                    for rr in range(s):
                        A[rr][c] -= q_div * A[rr][piv]
                    for rr in range(P):
                        U[rr][c] -= q_div * U[rr][piv]
    basis = [[U[i][c] for i in range(P)] for c in range(piv, P)]
    for v in basis:
        assert all(sum(E[r][i] * v[i] for i in range(P)) == 0 for r in range(s))
    return basis


def check_odd_sum_hnf_and_cramer_trap() -> None:
    # The even-determinant pivot C=diag(2,1) gives the unsaturated Cramer
    # vector (-2,-2,2), whereas the integer kernel contains (-1,-1,1).
    E_trap = [
        [2, 0, 2],
        [0, 1, 1],
    ]
    cramer_vec = [-2, -2, 2]
    assert all(sum(E_trap[r][i] * cramer_vec[i] for i in range(3)) == 0 for r in range(2))
    assert sum(cramer_vec) % 2 == 0, "Cramer vector masked the odd sum!"

    hnf_basis = int_kernel_hnf(E_trap)
    assert len(hnf_basis) == 1
    e_vec = hnf_basis[0]
    assert sum(e_vec) % 2 == 1, "Saturated HNF recovered the odd-sum kernel vector!"

    # Test Theorem 2.1(3) 4-root fiber bijection mod N = 17 * 19 = 323
    N = 17 * 19
    eta0_mod = (4 * 9) % N  # 36, square mod 17 and mod 19
    betas_mod = [5, 7, 11]
    u_half = (sum(e_vec) - 1) // 2
    C_pub = pow(eta0_mod, -u_half, N)
    for i in range(3):
        C_pub = (C_pub * pow(betas_mod[i], e_vec[i], N)) % N
    vareps_mod = pow(eta0_mod, -(2 * u_half + 1), N)
    for i in range(3):
        vareps_mod = (vareps_mod * pow(betas_mod[i], 2 * e_vec[i], N)) % N

    fiber_eta0 = {h for h in range(1, N) if math.gcd(h, N) == 1 and (h * h) % N == eta0_mod}
    fiber_vareps = {h for h in range(1, N) if math.gcd(h, N) == 1 and (h * h) % N == vareps_mod}
    assert len(fiber_eta0) == 4 and len(fiber_vareps) == 4
    mapped = {(C_pub * pow(h, -1, N)) % N for h in fiber_eta0}
    assert mapped == fiber_vareps
    for h in fiber_eta0:
        img = (C_pub * pow(h, -1, N)) % N
        back = (C_pub * pow(img, -1, N)) % N
        assert back == h

    # Full-pool HNF is complete for the ACQUIRED presentation, which need not
    # capture all actual relations when noninvertible sums stop refinement.
    # In Z[z], z^3=16: K1=4O, K2=zO, H=K1+K2=(4,z,z^2).
    # Products of this basis generate H^2=(16,4z,z^2), of index64 != index(H)^2.
    h_basis = [[4, 0, 0], [0, 1, 0], [0, 0, 1]]
    h2_basis = [[16, 0, 0], [0, 4, 0], [0, 0, 1]]
    f_counter = [Fraction(-16), Fraction(0), Fraction(0), Fraction(1)]
    products = []
    for x in h_basis:
        for y in h_basis:
            _, rem = poly_divmod(poly_mul(list(map(Fraction, x)), list(map(Fraction, y))), f_counter)
            v = [int(rem[j]) if j < len(rem) else 0 for j in range(3)]
            assert all(v[j] % h2_basis[j][j] == 0 for j in range(3))
            products.append(v)
    assert all(v in products for v in h2_basis)
    assert 16 * 4 != 4 ** 2
    assert int_kernel_hnf([[1, 0], [0, 1]]) == []
    actual_relation = [-2, 3]
    assert sum(actual_relation) % 2 == 1
    assert 4 ** 2 == 16  # z^3=16 gives K1^(-2)K2^3=O.
    assert (pow(36, 3, 55) - 16) % 55 == 0
    assert (3 * 36 ** 2) % 55 == 38
    assert all(math.gcd(x, 55) == 1 for x in (4, 36, 38))

    print("[PASS] Suite 3: Saturated HNF odd-sum capture (vs Cramer even-det trap) & 4-root bijection verified.")


# ---------------------------------------------------------------------------
# 4. Suite 4: End-to-end non-principal 2-torsion ideal recombination & split
# ---------------------------------------------------------------------------

def check_nonprincipal_ideal_factoring() -> None:
    # K = Q(sqrt(-5)), f(T) = T^2 + 5, J = (3, 1 + alpha) non-principal in Cl(O_K) = Z/2Z,
    # J^2 = (2 - alpha), rational anchor r0/Q = 138/1, N = 138^2 + 5 = 19049 = 43 * 443.
    r_val, p, q = 138, 43, 443
    N = p * q
    eta0_g = (2 - r_val) % N

    small_primes = [
        pr for pr in range(2, 150)
        if all(pr % d != 0 for d in range(2, int(math.isqrt(pr)) + 1))
        and pr not in (p, q)
    ]
    sep_roots = [
        (pr, a)
        for pr in range(151, 230)
        if all(pr % d != 0 for d in range(2, int(math.isqrt(pr)) + 1))
        for a in range(pr)
        if (a * a + 5) % pr == 0
    ]
    ideal_primes = [
        (2, 1, True),
        (3, 1, False),
        (3, 2, False),
        (5, 0, True),
        (7, 3, False),
        (7, 4, False),
        (23, 8, False),
        (23, 15, False),
        (29, 13, False),
        (29, 16, False),
    ]

    def lift_root(pr: int, r0: int, kmax: int = 16) -> int:
        r, mod = r0 % pr, pr
        for _ in range(1, kmax):
            r += (-((r * r + 5) // mod) * pow(2 * r, -1, pr)) % pr * mod
            mod *= pr
        return r

    lifted = {
        (pr, r0): lift_root(pr, r0)
        for pr, r0, is_ram in ideal_primes
        if not is_ram
    }

    def smooth_fac(m: int) -> list[int] | None:
        if m == 0:
            return None
        exps = [1 if m < 0 else 0]
        m = abs(m)
        for pr in small_primes:
            c = 0
            while m % pr == 0:
                m //= pr
                c += 1
            exps.append(c)
        return exps if m == 1 else None

    def factor_ideal_K(x: int, y: int) -> list[int] | None:
        nm = x * x + 5 * y * y
        if nm == 0 or nm % 3 != 0:
            return None
        vec, prod_nm = [], 3
        for pr, r0, is_ram in ideal_primes:
            if is_ram:
                e, t = 0, nm
                while t % pr == 0:
                    t //= pr
                    e += 1
                vec.append(e)
                prod_nm *= pr ** e
            else:
                g0 = math.gcd(abs(x), abs(y))
                v0 = 0
                while g0 % pr == 0:
                    g0 //= pr
                    v0 += 1
                tx, ty = x // (pr ** v0), y // (pr ** v0)
                val = tx - ty * lifted[(pr, r0)]
                v1 = 0
                while val % pr == 0 and v1 < 15:
                    val //= pr
                    v1 += 1
                if v1 == 15:
                    return None
                e = v0 + v1 - (1 if (pr == 3 and r0 == 1) else 0)
                if e < 0:
                    return None
                vec.append(e)
                prod_nm *= pr ** e
        return vec if prod_nm == nm else None

    all_cands = []
    for y in range(-25, 26):
        for x in range(-50, 51):
            if (x - y) % 3 != 0 or (x, y) == (0, 0):
                continue
            V = x + r_val * y
            if V == 0 or math.gcd(abs(V), N) != 1:
                continue
            iv = factor_ideal_K(x, y)
            rv = smooth_fac(V)
            if iv is not None and rv is not None:
                all_cands.append((x * x + 5 * y * y, x, y, V, iv, rv))
    all_cands.sort()
    probes = [(x, y, V, iv, rv) for _, x, y, V, iv, rv in all_cands[:220]]

    P = len(probes)
    s = len(ideal_primes)
    E = [[probes[i][3][j] for i in range(P)] for j in range(s)]
    ker_basis = int_kernel_hnf(E)

    # Because [J] != [O] in Cl(O_K), EVERY vector in ker_Z(E) must have EVEN sum!
    assert all(sum(w) % 2 == 0 for w in ker_basis)
    assert any((sum(w) // 2) % 2 == 1 for w in ker_basis)

    dk = len(ker_basis)
    num_rat = 1 + len(small_primes)
    basis_elim = []
    sol_c = None
    for r_idx, w in enumerate(ker_basis):
        u_p = sum(w) // 2
        chi_K = []
        for pr, a_sep in sep_roots:
            val_sep = pow((2 - a_sep) % pr, -u_p, pr)
            for i in range(P):
                val_sep = (val_sep * pow((probes[i][0] + probes[i][1] * a_sep) % pr, w[i], pr)) % pr
            chi_K.append(0 if pow(val_sep, (pr - 1) // 2, pr) == 1 else 1)
        rat_par = [sum(w[i] * probes[i][4][m] for i in range(P)) % 2 for m in range(num_rat)]
        cur_v = chi_K + rat_par
        cur_u = u_p % 2
        cur_c = [1 if j == r_idx else 0 for j in range(dk)]
        for piv_idx, pv, pu, pc in basis_elim:
            if cur_v[piv_idx]:
                cur_v = [a ^ b for a, b in zip(cur_v, pv)]
                cur_u ^= pu
                cur_c = [a ^ b for a, b in zip(cur_c, pc)]
        if any(cur_v):
            basis_elim.append((cur_v.index(1), cur_v, cur_u, cur_c))
        elif cur_u == 1:
            sol_c = cur_c
            break

    assert sol_c is not None
    w_tot = [sum(sol_c[r_idx] * ker_basis[r_idx][i] for r_idx in range(dk)) for i in range(P)]
    u_tot = sum(w_tot) // 2
    assert u_tot % 2 == 1

    rat_exps = [sum(w_tot[i] * probes[i][4][m] for i in range(P)) for m in range(num_rat)]
    assert all(e % 2 == 0 for e in rat_exps)

    # The finite test does not claim to enumerate the astronomical analytic
    # cutoff. Certify the selected field product directly, so its squarehood
    # does not depend on completeness of the small separating-prime sample.
    def qmul(x, y):
        return (x[0] * y[0] - 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def qpow(x, exponent):
        if exponent < 0:
            nm = x[0] ** 2 + 5 * x[1] ** 2
            x, exponent = (x[0] / nm, -x[1] / nm), -exponent
        acc = (Fraction(1), Fraction(0))
        while exponent:
            if exponent & 1:
                acc = qmul(acc, x)
            x = qmul(x, x)
            exponent >>= 1
        return acc

    selected_unit = qpow((Fraction(2), Fraction(-1)), -u_tot)
    for i in range(P):
        selected_unit = qmul(selected_unit, qpow((Fraction(probes[i][0]), Fraction(probes[i][1])), w_tot[i]))
    assert selected_unit == (Fraction(1), Fraction(0))
    R_rat_mod = 1
    for m_idx, pr in enumerate(small_primes):
        R_rat_mod = (R_rat_mod * pow(pr, rat_exps[1 + m_idx] // 2, N)) % N

    v_half = (u_tot - 1) // 2
    h_pub = (pow(R_rat_mod, -1, N) * pow(eta0_g, v_half + 1, N)) % N
    assert (h_pub * h_pub) % N == eta0_g

    hp = next(h for h in range(1, p) if (h * h) % p == eta0_g % p)
    hq = next(h for h in range(1, q) if (h * h) % q == eta0_g % q)
    factors_found = set()
    proper_count = 0
    for sp in (1, -1):
        for sq in (1, -1):
            h_priv = next(x for x in range(N) if x % p == (sp * hp) % p and x % q == (sq * hq) % q)
            d_fac = math.gcd((h_pub - h_priv) % N, N)
            if 1 < d_fac < N:
                proper_count += 1
                factors_found.add(d_fac)
    assert proper_count == 2 and factors_found == {43, 443}
    print(
        f"[PASS] Suite 4: End-to-end non-principal ideal J=(3,1+sqrt(-5)) recombination extracted "
        f"h_pub={h_pub} and factored N={N} -> {sorted(factors_found)} (2/4 private roots)."
    )


# ---------------------------------------------------------------------------
# 5. Suite 5: Exact rational 3/4-LLL asymmetric-prefix vs symmetric r=2t probes
# ---------------------------------------------------------------------------

def lll_reduce_exact(basis: list[list[int]]) -> tuple[list[list[int]], list[Fraction]]:
    """Exact Fraction 3/4-LLL reduction on row basis in Z^r; returns (reduced_basis, rho_sq)."""
    m = len(basis)
    n = len(basis[0])
    B = [row[:] for row in basis]

    def gs_compute() -> tuple[list[list[Fraction]], list[list[Fraction]], list[Fraction]]:
        b_star: list[list[Fraction]] = []
        mu = [[Fraction(0)] * m for _ in range(m)]
        rho_sq: list[Fraction] = []
        for i in range(m):
            vi = [Fraction(x) for x in B[i]]
            for j in range(i):
                num = sum(Fraction(B[i][c]) * b_star[j][c] for c in range(n))
                mu[i][j] = num / rho_sq[j]
                for c in range(n):
                    vi[c] -= mu[i][j] * b_star[j][c]
            b_star.append(vi)
            rho_sq.append(sum(vi[c] * vi[c] for c in range(n)))
        return b_star, mu, rho_sq

    _, mu, rho_sq = gs_compute()
    k = 1
    half = Fraction(1, 2)
    three_quarters = Fraction(3, 4)
    while k < m:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > half:
                # Nearest integer rounding with deterministic tie rule
                value = mu[k][j]
                q_int = (2 * value.numerator + value.denominator) // (2 * value.denominator)
                for c in range(n):
                    B[k][c] -= q_int * B[j][c]
                _, mu, rho_sq = gs_compute()
        if rho_sq[k] >= (three_quarters - mu[k][k - 1] ** 2) * rho_sq[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            _, mu, rho_sq = gs_compute()
            k = max(k - 1, 1)
    return B, rho_sq


def check_asymmetric_lll_probes() -> None:
    # 5a. Check Lemma 2.1 across 1,000 exact rational pairs (A, C)
    rng = random.Random(20261130)
    for _ in range(1000):
        A = Fraction(rng.randint(1, 5000), rng.randint(1, 50))
        C = Fraction(rng.randint(1, 5000), rng.randint(1, 50))
        u = 1
        while Fraction(u * u) * C < A:
            u += 1
        assert Fraction((u - 1) ** 2) * C < A <= Fraction(u * u) * C
        lhs_sq = (C * (u - 1) + A / u) ** 2
        assert lhs_sq <= 4 * C * A

    # 5b. Check actual truncated ideal lattices Lambda_r in degree D = 18:
    # Let f(X) = X^18 + 3*X + 5 (H_f = 9), ideal I = (S, X - g0) of index S = f(g0)!
    # (Also note: at D = 14, g0 = 17, r_sym = 14 already fails r < D whereas r_asym = 12 < 14 passes!)
    D = 18
    f_q = [Fraction(5), Fraction(3)] + [Fraction(0)] * (D - 2) + [Fraction(1)]
    H_f = 9
    h = math.log2(H_f)

    g0 = 5
    S = (g0 ** D) + 3 * g0 + 5  # I = (S, alpha - g0) is an actual ideal of Z[alpha] of index S (~41.8 bits)
    L = math.log2(S)

    # Symmetric schedule from short-lattice-ideal-probes.md:
    C_sym = D + 2.0 * h
    t_sym = math.ceil(math.sqrt(D * L / C_sym))
    r_sym = 2 * t_sym
    assert r_sym < D

    # Asymmetric schedule with s_0 = 2 (Theorem 2.2):
    s0 = 2
    u_asym = 1
    while (1 << (D * u_asym * u_asym)) * (H_f ** (4 * u_asym * u_asym)) < (S ** (4 * D)):
        u_asym += 1
    r_asym = s0 - 1 + u_asym
    assert r_asym < D

    def build_and_reduce(r_dim: int) -> tuple[list[list[int]], list[Fraction]]:
        # Basis of {c in Z^r : c_0 + c_1 g0 + ... + c_{r-1} g0^{r-1} == 0 mod S}:
        # Row 0: (S, 0, ..., 0), Row j (1 <= j < r): (-g0^j mod S, 0, ..., 1 at j, ..., 0)
        rows = [[S] + [0] * (r_dim - 1)]
        for j in range(1, r_dim):
            row = [0] * r_dim
            row[0] = (-pow(g0, j, S)) % S
            row[j] = 1
            rows.append(row)
        return lll_reduce_exact(rows)

    B_sym, rho_sym = build_and_reduce(r_sym)
    B_asym, rho_asym = build_and_reduce(r_asym)

    # Verify Proposition 1.1 bound on EVERY vector k = 1..r_asym of B_asym:
    for k_idx in range(1, r_asym + 1):
        vec = B_asym[k_idx - 1]
        norm_squared = sum(c * c for c in vec)
        suffix_rank = r_asym - k_idx + 1
        # Clear the fractional powers in the squared Proposition 1.1 bound.
        assert norm_squared ** (2 * suffix_rank) <= (
            (1 << ((r_asym + k_idx - 2) * suffix_rank)) * S ** 4
        )
        # Verify membership in I = (S, alpha - g0):
        assert sum(vec[j] * pow(g0, j, S) for j in range(r_asym)) % S == 0

    # Compare certified worst-case norm bit bounds AND actual max |Nm(b_k(alpha))| on box prefix!
    cert_sym = 2.0 * math.sqrt(D * (D + 2.0 * h) * L) + (D + 2.0 * h)
    cert_asym = math.sqrt(D * (D + 4.0 * h) * L) + (D + 4.0 * h) / 4.0 + (D / 2.0 + h) * (s0 - 1)
    assert cert_asym < cert_sym

    max_actual_sym = max(
        math.log2(abs(int(poly_resultant(f_q, [Fraction(c) for c in B_sym[i]]))))
        for i in range(t_sym)
    )
    max_actual_asym = max(
        math.log2(abs(int(poly_resultant(f_q, [Fraction(c) for c in B_asym[i]]))))
        for i in range(s0)
    )
    assert max_actual_asym < max_actual_sym

    print(
        f"[PASS] Suite 5: Asymmetric-prefix 3/4-LLL probes verified (D={D}, log2(S)={L:.1f}): "
        f"certified lead {cert_asym:.1f} < {cert_sym:.1f} bits; "
        f"actual max prefix log2|Nm| = {max_actual_asym:.2f} < {max_actual_sym:.2f} bits."
    )


def main() -> None:
    check_degree_32_cutoff()
    check_compact_dedekind_readout()
    check_odd_sum_hnf_and_cramer_trap()
    check_nonprincipal_ideal_factoring()
    check_asymmetric_lll_probes()
    print("\nAll 5 verification suites passed successfully.")


if __name__ == "__main__":
    main()
