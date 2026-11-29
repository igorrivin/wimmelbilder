import Wimmelbilder.GridPolynomialCover

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section RingIdentities
variable {R : Type*} [CommRing R]

/-- The literal cleared error when a coefficient changes by four times k
and the proposed square multiplier is (pi+2k)/pi. -/
theorem normalized_four_shift_square_error (a c k pi u : R)
    (hu : pi ^ 2 * u = a ^ 2 + c * a - 1) :
    (a ^ 2 + (c + 4 * k) * a - 1) * pi ^ 2 -
        (pi + 2 * k) ^ 2 * (a ^ 2 + c * a - 1) =
      4 * pi ^ 2 * (k * a - k * pi * u - k ^ 2 * u) := by
  calc
    _ = 4 * k * a * pi ^ 2 -
        (4 * k * pi + 4 * k ^ 2) * (a ^ 2 + c * a - 1) := by ring
    _ = _ := by rw [← hu]; ring

/-- The normalized error bracket separates the high-depth inverse defect
from the two integer-even terms used by the local valuation argument. -/
theorem normalized_four_shift_bracket (a pi N k v : R)
    (hpi : pi = a + N) :
    k * a * v - k * pi - k ^ 2 =
      k * a * (v - 1) - k * (N + 1) + (k - k ^ 2) := by
  rw [hpi]
  ring

/-- The exact Newton residual identity, prior to any completeness or
valuation assertion. -/
theorem normalized_newton_square_residual (u x t : R)
    (ht : u - x ^ 2 = 2 * x * t) :
    u - (x + t) ^ 2 = -t ^ 2 := by
  calc
    _ = (u - x ^ 2) - 2 * x * t - t ^ 2 := by ring
    _ = _ := by rw [ht]; ring

/-- Clearing the one seed inverse in the actual public derivative test
produces the stated quadratic, with no supplied nonzero-polynomial premise. -/
theorem normalized_derivative_filter_identity (a b m x z : R)
    (hx : x * z = 1) :
    x * (a * x - 2 * m - 4 * (b + z)) =
      a * x ^ 2 - 2 * (m + 2 * b) * x - 4 := by
  calc
    _ = a * x ^ 2 - 2 * (m + 2 * b) * x - 4 * (x * z) := by ring
    _ = _ := by rw [hx]; ring

end RingIdentities

noncomputable def normalizedDerivativeFilter {F : Type*} [Field F]
    (a b : F) : F[X] := C a * X ^ 2 - C (2 * b) * X - C 4

theorem normalized_derivative_filter_degree {F : Type*} [Field F]
    (a b : F) (ha : a ≠ 0) : (normalizedDerivativeFilter a b).natDegree = 2 := by
  apply Polynomial.natDegree_eq_of_le_of_coeff_ne_zero
  · unfold normalizedDerivativeFilter
    apply (Polynomial.natDegree_sub_le _ _).trans
    apply max_le
    · apply (Polynomial.natDegree_sub_le _ _).trans
      apply max_le
      · exact Polynomial.natDegree_C_mul_X_pow_le a 2
      · have h := Polynomial.natDegree_mul_le
          (p := (C (2 * b) : F[X])) (q := X)
        simp only [Polynomial.natDegree_C, Polynomial.natDegree_X] at h
        omega
    · simp
  · simpa [normalizedDerivativeFilter, Polynomial.coeff_sub,
      Polynomial.coeff_C_mul, Polynomial.coeff_X] using ha

/-- At most two images in the actual finite seed set fail the simple-root
test at one prime, after all other images have been fixed. -/
theorem normalized_derivative_filter_root_card {F : Type*} [Field F]
    [DecidableEq F] (a b : F) (ha : a ≠ 0) (seeds : Finset F) :
    (seeds.filter fun x => (normalizedDerivativeFilter a b).eval x = 0).card ≤ 2 := by
  classical
  let zeros := seeds.filter fun x => (normalizedDerivativeFilter a b).eval x = 0
  have hd := normalized_derivative_filter_degree a b ha
  have hn : normalizedDerivativeFilter a b ≠ 0 := by
    intro hz
    rw [hz, Polynomial.natDegree_zero] at hd
    omega
  by_contra hbad
  have hlt : 2 < zeros.card := Nat.lt_of_not_ge hbad
  have hg : gridSeparateDegreeBound (C (normalizedDerivativeFilter a b)) 2 := by
    constructor
    · simp
    · intro i
      by_cases hi : i = 0
      · simpa [hi] using hd.le
      · simp [Polynomial.coeff_C, hi]
  have he := grid_polynomial_eq_zero zeros zeros (C (normalizedDerivativeFilter a b))
    2 hg hlt hlt (by
      intro x hx y _hy
      simpa [gridPolynomialEval] using (Finset.mem_filter.mp hx).2)
  have hc := congrArg (fun p : F[X][X] => p.coeff 0) he
  exact hn (by simpa using hc)

#print axioms normalized_four_shift_square_error
#print axioms normalized_four_shift_bracket
#print axioms normalized_newton_square_residual
#print axioms normalized_derivative_filter_identity
#print axioms normalized_derivative_filter_degree
#print axioms normalized_derivative_filter_root_card

end SemiprimeDiscussion
