"""Executable witnesses and checks for the proved structural obstructions.

Corresponds to:
- Lean modules: `Wimmelbilder.Collars.GridPolynomialCover`,
  `Wimmelbilder.BooleanCarries.AnchoredCarryBitCut`,
  `Wimmelbilder.FourierGaussian.FourierImportance`.
- Manuscript: Section 7 (Proved Obstructions and Complexity Barriers).
"""
from __future__ import annotations


def check_grid_polynomial_cover_obstruction() -> int:
    """Verify `GridPolynomialCover.lean`: any family of nonzero polynomials f_i(x, y) over F_p
    of separate degree <= d_i whose zero sets cover X x Y satisfies sum_i d_i >= min(|X|, |Y|).

    Checks over F_7 that no pair of degree-1 bivariate polynomials can cover a 3 x 3 grid
    (since 1 + 1 = 2 < 3), whereas three degree-1 polynomials suffice.
    """
    p = 7
    grid = [(x, y) for x in range(3) for y in range(3)]

    # Enumerate all nonzero separate-degree-1 polynomials c00 + c10*x + c01*y + c11*x*y mod 7
    polys = [
        (c00, c10, c01, c11)
        for c00 in range(p)
        for c10 in range(p)
        for c01 in range(p)
        for c11 in range(p)
        if (c00, c10, c01, c11) != (0, 0, 0, 0)
    ]

    def zero_mask(coeffs: tuple[int, int, int, int]) -> int:
        c00, c10, c01, c11 = coeffs
        mask = 0
        for idx, (x, y) in enumerate(grid):
            if (c00 + c10 * x + c01 * y + c11 * x * y) % p == 0:
                mask |= 1 << idx
        return mask

    masks = {zero_mask(poly) for poly in polys}
    full = (1 << len(grid)) - 1
    # Verify NO pair of masks covers all 9 points (sum d_i = 2 < min(3, 3))
    for m1 in masks:
        for m2 in masks:
            assert (m1 | m2) != full, "Violated GridPolynomialCover bound!"

    # Whereas 3 lines x = 0, x = 1, x = 2 have sum d_i = 3 == min(3, 3) and cover!
    line_masks = [zero_mask((-k % p, 1, 0, 0)) for k in range(3)]
    assert (line_masks[0] | line_masks[1] | line_masks[2]) == full
    return len(masks)


def check_anchored_carry_cut_identity_minor(t: int = 4) -> int:
    """Verify `AnchoredCarryBitCut.lean`: across an interleaved low/high bit cut of width t,
    the crossed anchored endpoint matrix M[b, b'] is literally the 2^t x 2^t identity matrix!

    Specifically, for q = 2^t, z >= q, odd a0 < q, and v = (a0 * b) mod q, define
    crossedAnchoredEndpoint = z * b' + (a0 * b) // q. There exists a valid selector < q
    satisfying q * C + v == (q * z + a0) * selector iff b' == b!
    """
    q = 1 << t
    z = q  # satisfies q <= z (e.g. m = 2*t + 1 -> z = 2^(m - t - 1) = 2^t)
    checked = 0
    for a0 in (1, 3, 5, q - 1):
        mat = []
        for b in range(q):
            v = (a0 * b) % q
            row = []
            for b_prime in range(q):
                c_end = z * b_prime + (a0 * b) // q
                lhs = q * c_end + v
                valid = any(lhs == (q * z + a0) * sel for sel in range(q))
                row.append(1 if valid else 0)
                checked += 1
            mat.append(row)
        # Verify mat is the exact q x q identity matrix!
        for i in range(q):
            for j in range(q):
                assert mat[i][j] == (1 if i == j else 0)
    return checked


def check_real_stability_obstructions() -> dict:
    """Verify Manuscript Section 5.3 / `solved-conjectures-acquisition-review.md` obstructions:
    1. Boolean multiplication gate polynomial g(x, y, z) = 1 + x + y + x*y*z is NOT real stable:
       specializing z = 2 > 0 yields 1 + x + y + 2*x*y, which vanishes at x = y = (-1 + i)/2
       in the open upper half-plane Im(x) = Im(y) = 1/2 > 0!
    2. Bit-copying transforms the real-stable polynomial (x0 + x1)*y0 into f = x0*y0 + x1*y1,
       which vanishes at x0 = y0 = 1 + i, x1 = y1 = -1 + i (all four in Im > 0)!
    """
    x = complex(-0.5, 0.5)
    y = complex(-0.5, 0.5)
    z = 2.0
    assert x.imag > 0 and y.imag > 0
    mul_gate_val = 1 + x + y + x * y * z
    assert abs(mul_gate_val) < 1e-15

    x0 = y0 = complex(1.0, 1.0)
    x1 = y1 = complex(-1.0, 1.0)
    assert all(v.imag > 0 for v in (x0, y0, x1, y1))
    copy_val = x0 * y0 + x1 * y1
    assert abs(copy_val) < 1e-15

    return {"mul_gate_upper_half_plane_zero": True, "bit_copy_upper_half_plane_zero": True}


def check_fourier_importance_cauchy_bound() -> int:
    """Verify `FourierImportance.lean` & `UniqueTensorImportance.lean`:
    For a nonnegative tensor contraction sum_x w(x) = 1 supported on a single witness x_*,
    importance sampling with proposal q(x) satisfies E[Y] = 1 and Var(Y) = 1 / q(x_*) - 1.
    """
    probs = [0.02, 0.18, 0.30, 0.50]
    witness = 0  # q_* = 0.02 -> Var(Y) = 50 - 1 = 49
    # Y(x) = w(x) / q(x) where w(x_*) = 1 and w(x) = 0 otherwise
    mean_y = sum(probs[i] * ((1.0 if i == witness else 0.0) / probs[i]) for i in range(len(probs)))
    second_moment = sum(
        probs[i] * (((1.0 if i == witness else 0.0) / probs[i]) ** 2) for i in range(len(probs))
    )
    var_y = second_moment - mean_y * mean_y
    assert abs(mean_y - 1.0) < 1e-12
    assert abs(var_y - (1.0 / probs[witness] - 1.0)) < 1e-12
    return len(probs)


def run_checks() -> dict:
    masks = check_grid_polynomial_cover_obstruction()
    cut_entries = check_anchored_carry_cut_identity_minor(t=4)
    stab = check_real_stability_obstructions()
    imp = check_fourier_importance_cauchy_bound()
    return {
        "grid_cover_distinct_zero_masks": masks,
        "carry_cut_matrix_entries_verified": cut_entries,
        "stability_obstructions": stab,
        "importance_variance_identities": imp,
    }


if __name__ == "__main__":
    print(run_checks())
