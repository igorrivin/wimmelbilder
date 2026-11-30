import Wimmelbilder.PrincipalAnchorUnit
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Positivity

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Finite algebra for the direct cubic X³ - A X² - B X - 1.
The explicit inverse and the root/derivative calibration work over
commutative rings. The parity reduction and its absence of roots are
literal finite-field statements. The final inequality concerns the
displayed discriminant expression; its interpretation, prime/source
acquisition, private fibers, and complete costs remain ordinary proofs.
No factoring-rate or multi-unit acquisition theorem is asserted. -/

noncomputable def universalCubicUnitPolynomial {R : Type*} [CommRing R]
    (A B : R) : R[X] :=
  X ^ 3 - C A * X ^ 2 - C B * X - 1

noncomputable def universalCubicUnitInverse {R : Type*} [CommRing R]
    (A B : R) : R[X] :=
  X ^ 2 - C A * X - C B

def universalCubicUnitDiscriminant {R : Type*} [CommRing R]
    (A B : R) : R :=
  A ^ 2 * B ^ 2 + 4 * B ^ 3 - 4 * A ^ 3 - 18 * A * B - 27

/-- The actual defining polynomial is monic with constant coefficient
minus one. -/
theorem universal_cubic_monic_constant {R : Type*} [CommRing R] (A B : R) :
    (universalCubicUnitPolynomial A B).Monic ∧
      (universalCubicUnitPolynomial A B).coeff 0 = -1 := by
  constructor
  · apply monic_of_natDegree_le_of_coeff_eq_one 3
    · have h3 : (X ^ 3 : R[X]).natDegree ≤ 3 := natDegree_X_pow_le 3
      have h2 : (C A * X ^ 2).natDegree ≤ 3 := by
        exact (natDegree_C_mul_le _ _).trans ((natDegree_X_pow_le 2).trans (by decide))
      have h1 : (C B * X).natDegree ≤ 3 := by
        exact (natDegree_C_mul_le _ _).trans (natDegree_X_le.trans (by decide))
      have h32 : (X ^ 3 - C A * X ^ 2).natDegree ≤ 3 := by
        simpa using natDegree_sub_le_of_le h3 h2
      have h321 : (X ^ 3 - C A * X ^ 2 - C B * X).natDegree ≤ 3 := by
        simpa using natDegree_sub_le_of_le h32 h1
      unfold universalCubicUnitPolynomial
      simpa using natDegree_sub_le_of_le h321 (show (1 : R[X]).natDegree ≤ 3 by simp)
    · simp [universalCubicUnitPolynomial, coeff_one]
  · simp [universalCubicUnitPolynomial]

/-- At every root the displayed quadratic is an actual multiplicative
inverse, so no norm hypothesis is needed to acquire a unit. -/
theorem universal_cubic_explicit_unit {R : Type*} [CommRing R] (A B α : R)
    (hroot : (universalCubicUnitPolynomial A B).eval α = 0) :
    α * (universalCubicUnitInverse A B).eval α = 1 ∧ IsUnit α := by
  have hf : α ^ 3 - A * α ^ 2 - B * α - 1 = 0 := by
    simpa only [universalCubicUnitPolynomial, eval_sub, eval_pow,
      eval_mul, eval_X, eval_C, eval_one] using hroot
  have hi : α * (universalCubicUnitInverse A B).eval α = 1 := by
    simp only [universalCubicUnitInverse, eval_sub, eval_pow,
      eval_mul, eval_X, eval_C]
    calc
      α * (α ^ 2 - A * α - B) =
          (α ^ 3 - A * α ^ 2 - B * α - 1) + 1 := by ring
      _ = 1 := by rw [hf, zero_add]
  refine ⟨hi, ⟨⟨α, (universalCubicUnitInverse A B).eval α, hi, ?_⟩, rfl⟩⟩
  simpa only [mul_comm] using hi

/-- The final residue prescriptions give both the actual root and a
literal derivative inverse in a possibly composite residue ring. -/
theorem universal_cubic_modular_calibration
    {R : Type*} [CommRing R] (A B r s : R)
    (hrs : r * s = 1) (hA : A = 2 * r) (hB : B = -r ^ 2 - s) :
    (universalCubicUnitPolynomial A B).eval r = 0 ∧
      (universalCubicUnitPolynomial A B).derivative.eval r = s ∧
      (universalCubicUnitPolynomial A B).derivative.eval r * r = 1 := by
  have hf : (universalCubicUnitPolynomial A B).eval r = 0 := by
    simp only [universalCubicUnitPolynomial, eval_sub, eval_pow,
      eval_mul, eval_X, eval_C, eval_one, hA, hB]
    calc
      r ^ 3 - 2 * r * r ^ 2 - (-r ^ 2 - s) * r - 1 = r * s - 1 := by ring
      _ = 0 := by rw [hrs, sub_self]
  have hd : (universalCubicUnitPolynomial A B).derivative.eval r = s := by
    simp [universalCubicUnitPolynomial, derivative_pow, hA, hB]
    ring
  exact ⟨hf, hd, by rw [hd, mul_comm, hrs]⟩

/-- Even A and odd B have the literal reduction X³ + X + 1. -/
theorem universal_cubic_mod_two (a b : ℤ) :
    (universalCubicUnitPolynomial (2 * a) (2 * b + 1)).map
        (Int.castRingHom (ZMod 2)) =
      (X ^ 3 + X + 1 : (ZMod 2)[X]) := by
  have hz : (2 : ZMod 2) = 0 := by decide
  have hA : (Int.castRingHom (ZMod 2)) (2 * a) = 0 := by simp [hz]
  have hB : (Int.castRingHom (ZMod 2)) (2 * b + 1) = 1 := by simp [hz]
  have hnegX : -(X : (ZMod 2)[X]) = X := by
    ext n
    simp only [coeff_neg, coeff_X]
    split_ifs <;> decide
  have hnegOne : -(1 : (ZMod 2)[X]) = 1 := by
    ext n
    simp only [coeff_neg, coeff_one]
    split_ifs <;> decide
  simp only [universalCubicUnitPolynomial, Polynomial.map_sub, Polynomial.map_pow,
    Polynomial.map_X, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_one,
    hA, hB, C_0, C_1, zero_mul, sub_zero, one_mul]
  rw [sub_eq_add_neg, sub_eq_add_neg, hnegX, hnegOne]

/-- The displayed cubic has no root in the actual two-element field. -/
theorem universal_cubic_mod_two_no_root :
    ∀ x : ZMod 2, (X ^ 3 + X + 1 : (ZMod 2)[X]).eval x ≠ 0 := by
  simp only [eval_add, eval_pow, eval_X, eval_one]
  decide

/-- A sum of nonnegative terms proves negativity of the displayed
cubic-discriminant expression under the acquired size inequalities. -/
theorem universal_cubic_discriminant_negative
    {R : Type*} [CommRing R] [LinearOrder R] [IsStrictOrderedRing R]
    (A B : R) (hB : 1 ≤ B) (hA : 2 * B ^ 2 ≤ A) :
    universalCubicUnitDiscriminant A B < 0 := by
  have hC : 0 ≤ A - 2 * B ^ 2 := by linarith
  have hB0 : 0 ≤ B := by linarith
  have hpos : 0 < 4 * (A - 2 * B ^ 2) ^ 3 +
      23 * (A - 2 * B ^ 2) ^ 2 * B ^ 2 +
      44 * (A - 2 * B ^ 2) * B ^ 4 + 28 * B ^ 6 +
      18 * (A - 2 * B ^ 2) * B + 32 * B ^ 3 + 27 := by positivity
  have hid : universalCubicUnitDiscriminant A B =
      -(4 * (A - 2 * B ^ 2) ^ 3 +
        23 * (A - 2 * B ^ 2) ^ 2 * B ^ 2 +
        44 * (A - 2 * B ^ 2) * B ^ 4 + 28 * B ^ 6 +
        18 * (A - 2 * B ^ 2) * B + 32 * B ^ 3 + 27) := by
    unfold universalCubicUnitDiscriminant
    ring
  rw [hid]
  exact neg_neg_of_pos hpos

#print axioms universal_cubic_monic_constant
#print axioms universal_cubic_explicit_unit
#print axioms universal_cubic_modular_calibration
#print axioms universal_cubic_mod_two
#print axioms universal_cubic_mod_two_no_root
#print axioms universal_cubic_discriminant_negative

end SemiprimeDiscussion
