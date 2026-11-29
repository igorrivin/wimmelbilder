"""Numerical illustrations of Gaussian masks and quadratic character identities.

Atom parameters are rational, but evaluation uses ordinary floating point.
The quadrature degree is heuristic and the checks truncate the lattice. This
module supplies neither certified error bounds nor the polynomial-time
quadratic-polygon evaluator discussed in the manuscript.

Corresponds to:
- Lean modules: `Wimmelbilder.FourierGaussian.BilinearCharacterSum`,
  `QuadraticTriangleCharacter`, `FiniteMaskProductError`, `ProductCollisionParameters`.
- Manuscript: Section 4 (Quadratic Character Sums on Rational Polygons & Gaussian Targets).
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import ceil, cos, exp, gcd, log, pi, sin


@dataclass(frozen=True)
class GaussianAtom1D:
    """Represents (u * x + v) * exp(-pi * gamma * (x - mu)^2) with exact rational parameters."""
    u: Fraction
    v: Fraction
    gamma: Fraction
    mu: Fraction

    def eval(self, x: int | float) -> float:
        xf = float(x)
        lin = float(self.u) * xf + float(self.v)
        exponent = -pi * float(self.gamma) * (xf - float(self.mu)) ** 2
        if exponent < -700.0:
            return 0.0
        return lin * exp(exponent)


def _lagrange_quadrature_weights(lo: Fraction, hi: Fraction, degree: int) -> list[tuple[Fraction, Fraction]]:
    """Exact rational Newton-Cotes quadrature nodes and weights on [lo, hi] of given degree."""
    width = hi - lo
    nodes = [lo + width * Fraction(i, degree) for i in range(degree + 1)]
    result = []
    for i in range(degree + 1):
        # Build Lagrange basis polynomial L_i(t) on u = (t - lo) / width in [0, 1]
        # L_i(u) = prod_{j != i} (u - j/d) / (i/d - j/d)
        poly = [Fraction(1)]
        denom = Fraction(1)
        u_i = Fraction(i, degree)
        for j in range(degree + 1):
            if j == i:
                continue
            u_j = Fraction(j, degree)
            denom *= (u_i - u_j)
            nxt = [Fraction(0)] * (len(poly) + 1)
            for k, c in enumerate(poly):
                nxt[k] -= c * u_j
                nxt[k + 1] += c
            poly = nxt
        # Integrate sum_k poly[k] * u^k over u in [0, 1] -> sum_k poly[k] / (k + 1)
        integral_u = sum(c / (k + 1) for k, c in enumerate(poly))
        weight = width * integral_u / denom
        result.append((nodes[i], weight))
    return result


def construct_gaussian_window(
    lo: int, hi: int, b_prec: int = 12, piece_subdivisions: int = 8
) -> list[GaussianAtom1D]:
    """Construct rational Gaussian atoms intended to approximate [lo <= x <= hi].

    Illustrates the multiscale dyadic erf-difference construction in Section 4.1.
    `b_prec` sets a target error, not a certified accuracy: the interpolation
    degree below has no proved whole-lattice error constant in this code.
    """
    if lo > hi:
        return []
    R = hi - lo + 1
    L = Fraction(2 * lo - 1, 2)
    H = Fraction(2 * hi + 1, 2)

    # Initial smoothing scale s0 <= 1 / (4 * (b_prec + 2)) as a power of two
    target_inv = 4 * (b_prec + 2)
    k0 = target_inv.bit_length()
    s0 = Fraction(1, 1 << k0)

    scales: list[Fraction] = []
    s = s0
    while s < R:
        scales.append(s)
        s *= 2
    s_J = s

    # Heuristic degree of the theoretical asymptotic form; 1.8 is not certified.
    degree = max(4, ceil((b_prec + 8 + log(R + len(scales) + 2, 2)) / 1.8))

    # Quadrature rule on [1/2, 1] for edge atoms W_s - W_{2s}
    edge_nodes: list[tuple[Fraction, Fraction]] = []
    half = Fraction(1, 2)
    step = Fraction(1, 2 * piece_subdivisions)
    for p in range(piece_subdivisions):
        edge_nodes.extend(_lagrange_quadrature_weights(half + p * step, half + (p + 1) * step, degree))

    # Quadrature rule on [-1/2, 1/2] for the retained coarse window W_{s_J}
    coarse_nodes: list[tuple[Fraction, Fraction]] = []
    c_step = Fraction(1, piece_subdivisions)
    for p in range(piece_subdivisions):
        coarse_nodes.extend(
            _lagrange_quadrature_weights(-half + p * c_step, -half + (p + 1) * c_step, degree)
        )

    atoms: list[GaussianAtom1D] = []
    # 1. Retained coarse term W_{s_J}(x) = kappa * int_{-1/2}^{1/2} exp(-pi * ((x - c)/s_J - kappa*t)^2) dt
    center = (L + H) / 2
    kappa = Fraction(R, 1) / s_J
    gamma_coarse = Fraction(1, 1) / (s_J * s_J)
    for t_node, w_node in coarse_nodes:
        atoms.append(
            GaussianAtom1D(
                u=Fraction(0),
                v=kappa * w_node,
                gamma=gamma_coarse,
                mu=center + Fraction(R, 1) * t_node,
            )
        )

    # 2. Multiscale boundary terms W_{s_j}(x) - W_{2 s_j}(x)
    for sj in scales:
        inv_sj = Fraction(1, 1) / sj
        for t_node, w_node in edge_nodes:
            gamma_edge = (t_node * t_node) / (sj * sj)
            # + y_L * w_node * exp(-pi * t^2 * y_L^2), where y_L = (x - L) / sj
            atoms.append(
                GaussianAtom1D(
                    u=w_node * inv_sj,
                    v=-w_node * L * inv_sj,
                    gamma=gamma_edge,
                    mu=L,
                )
            )
            # - y_H * w_node * exp(-pi * t^2 * y_H^2), where y_H = (x - H) / sj
            atoms.append(
                GaussianAtom1D(
                    u=-w_node * inv_sj,
                    v=w_node * H * inv_sj,
                    gamma=gamma_edge,
                    mu=H,
                )
            )
    return atoms


def eval_gaussian_window(atoms: list[GaussianAtom1D], x: int) -> float:
    return sum(atom.eval(x) for atom in atoms)


def bilinear_character_sum(N: int, c: int) -> complex:
    """Direct evaluation of G_N(c) = sum_{x, y mod N} exp(2*pi*i * c*x*y / N) = N * gcd(c, N)."""
    total = 0j
    two_pi_over_N = 2.0 * pi / N
    for x in range(N):
        # Inner sum over y is N if N | c*x else 0, but compute literally to verify orthogonality
        for y in range(N):
            angle = two_pi_over_N * ((c * x * y) % N)
            total += complex(cos(angle), sin(angle))
    return total


def triangle_quadratic_character_sum(M: int, alpha: Fraction, beta: Fraction) -> tuple[complex, complex]:
    """Verify `QuadraticTriangleCharacter.lean`: pairing (x, y) with (M - 1 - y, M - 1 - x) or
    opposite-frequency decomposition reduces 2D unshifted triangle sums to 1D Gauss sums.

    Computes S_tri directly in O(M^2) work. When beta == -alpha, recomputes
    only its real part in O(M) via symmetry: Re(S_tri) = (|G|^2 + M)/2.
    The second returned value reuses the directly computed imaginary part.
    """
    direct = 0j
    for x in range(M):
        for y in range(x + 1):
            phase = 2.0 * pi * float(alpha * x * x + beta * y * y)
            direct += complex(cos(phase), sin(phase))

    # When beta == -alpha, 2 * Re(S_tri) = |sum_{x=0}^{M-1} exp(2*pi*i*alpha*x^2)|^2 + M!
    g1 = sum(complex(cos(2.0 * pi * float(alpha * x * x)), sin(2.0 * pi * float(alpha * x * x))) for x in range(M))
    fast_real = 0.5 * ((g1.real ** 2 + g1.imag ** 2) + M) if beta == -alpha else direct.real
    return direct, complex(fast_real, direct.imag)


def squared_product_gaussian_target(N: int, lo: int, hi: int) -> float:
    """Return a truncated floating-point illustration of the Gaussian target H_N(I).

    The mathematical target sums exp(-pi*(n+4)*(P*Q-N)^2) over all P in I
    and 1 <= Q < 2^n. Here only five Q values near N/P are inspected for each P,
    and underflow tails are discarded. Section 4.3's bound for the full sum
    does not certify this routine's floating-point error or polynomial cost.
    """
    n = N.bit_length()
    T = 1 << n
    kappa = n + 4
    total = 0.0
    for P in range(lo, hi + 1):
        # Only Q near N / P has non-negligible exp(-pi * kappa * (PQ - N)^2); check neighbors
        q0 = max(1, N // P)
        for Q in range(max(1, q0 - 2), min(T, q0 + 3)):
            defect = P * Q - N
            exponent = -pi * kappa * (defect * defect)
            if exponent > -700.0:
                total += exp(exponent)
    return total


def run_checks() -> dict:
    """Check finite numerical illustrations of mask, character, and rounding identities.

    These tests are not whole-lattice error or floating-point certificates.
    """
    # 1. Truncated L1 sums for the rational Gaussian window expansion
    mask_checks = 0
    for lo, hi, b_prec in ((3, 9, 8), (0, 0, 10), (-5, 12, 8)):
        atoms = construct_gaussian_window(lo, hi, b_prec=b_prec)
        l1_err = sum(
            abs(eval_gaussian_window(atoms, x) - (1.0 if lo <= x <= hi else 0.0))
            for x in range(lo - 40, hi + 41)
        )
        assert l1_err <= 2.0 ** (-b_prec), f"Truncated L1 sum {l1_err} exceeded 2^-{b_prec}"
        mask_checks += 1

    # 2. Bilinear character sum G_N(c) = N * gcd(c, N) and alternating progression bridge
    # (1/N) * sum_{i < ell} (-1)^i G_N(a + i) == (p - 1) * (-1)^i_* on a separating progression
    gauss_checks = 0
    p, q = 5, 11
    N = p * q
    for c in (0, 1, 5, 11, 15):
        val = bilinear_character_sum(N, c)
        assert abs(val - N * gcd(c, N)) < 1e-7
        gauss_checks += 1
    a = (N + 1) // 2  # 28; -a mod 5 == 2 < ell = 4
    ell = 4
    i_star = (-a) % p
    agg = sum(((-1) ** i) * (N * gcd(a + i, N)) for i in range(ell)) // N
    assert agg == (p - 1) * ((-1) ** i_star)
    gauss_checks += 1

    # 3. Triangle opposite-frequency identity (QuadraticTriangleCharacter.lean)
    d_val, fast_val = triangle_quadratic_character_sum(17, Fraction(3, 17), Fraction(-3, 17))
    assert abs(d_val.real - fast_val.real) < 1e-9

    # 4. Squared-product Gaussian target rounding (Manuscript Section 4.3)
    target_checks = 0
    for p, q in ((7, 13), (11, 19), (23, 41)):
        N = p * q
        s = int(N ** 0.5)
        for lo, hi in ((2, p - 1), (p, p), (2, s), (p + 1, s)):
            if lo <= hi:
                h_val = squared_product_gaussian_target(N, lo, hi)
                indicator = 1 if lo <= p <= hi else 0
                assert 0.0 <= h_val - indicator < 1.0 / 16.0
                assert round(h_val) == indicator
                target_checks += 1

    return {
        "gaussian_window_truncated_l1_checks": mask_checks,
        "bilinear_character_checks": gauss_checks,
        "squared_product_target_checks": target_checks,
    }


if __name__ == "__main__":
    print(run_checks())
