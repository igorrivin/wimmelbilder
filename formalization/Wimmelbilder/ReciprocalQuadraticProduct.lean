import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact two-branch identities for the actual quadratic product, followed
by the two ordered-field bracket consequences used in the diagonal case.
No sum-of-squares representation, source-sign theorem or signature
exclusion is assumed or proved here. -/

section Ring
variable {R : Type*} [CommRing R]

def reciprocalDifference (y : Rˣ) : R := (y : R) - ↑(y⁻¹)
def reciprocalSum (y : Rˣ) : R := (y : R) + ↑(y⁻¹)

def reciprocalQuadraticValue (c x : R) : R := x ^ 2 + c * x - 1

def reciprocalQuadraticProduct {I : Type*} (S : Finset I) (c : I → R) (x : R) : R :=
  ∏ i ∈ S, reciprocalQuadraticValue (c i) x

def reciprocalLinearProduct {I : Type*} (S : Finset I) (c : I → R) (z : R) : R :=
  ∏ i ∈ S, (z + c i)

/-- Both actual quadratic factors share the same z-coordinate. -/
theorem reciprocal_quadratic_factor (c : R) (y : Rˣ) :
    reciprocalQuadraticValue c (y : R) =
      (y : R) * (reciprocalDifference y + c) ∧
    reciprocalQuadraticValue c (-(↑(y⁻¹) : R)) =
      (-(↑(y⁻¹) : R)) * (reciprocalDifference y + c) := by
  have hc : (y : R) * ↑(y⁻¹) - 1 = 0 := by
    rw [Units.mul_inv, sub_self]
  constructor
  · apply sub_eq_zero.mp
    calc
      _ = (y : R) * ↑(y⁻¹) - 1 := by
        simp only [reciprocalQuadraticValue, reciprocalDifference]
        ring
      _ = 0 := hc
  · apply sub_eq_zero.mp
    calc
      _ = (y : R) * ↑(y⁻¹) - 1 := by
        simp only [reciprocalQuadraticValue, reciprocalDifference]
        ring
      _ = 0 := hc

/-- The literal finite product transforms on both branches, retaining
all factors and including the empty product. -/
theorem reciprocal_quadratic_product {I : Type*}
    (S : Finset I) (c : I → R) (y : Rˣ) :
    reciprocalQuadraticProduct S c (y : R) =
      (y : R) ^ S.card * reciprocalLinearProduct S c (reciprocalDifference y) ∧
    reciprocalQuadraticProduct S c (-(↑(y⁻¹) : R)) =
      (-(↑(y⁻¹) : R)) ^ S.card *
        reciprocalLinearProduct S c (reciprocalDifference y) := by
  have hp (a : R) := (reciprocal_quadratic_factor a y).1
  have hn (a : R) := (reciprocal_quadratic_factor a y).2
  simp only [reciprocalQuadraticProduct, reciprocalLinearProduct]
  constructor
  · simp_rw [hp]
    rw [Finset.prod_mul_distrib]
    simp only [Finset.prod_const]
  · simp_rw [hn]
    rw [Finset.prod_mul_distrib]
    simp only [Finset.prod_const]

/-- The displayed negative reciprocal has the displayed actual inverse;
it fixes z and negates w.  No inverse-selection premise is needed. -/
theorem reciprocal_branch_coordinates (y : Rˣ) :
    (-(↑(y⁻¹) : R)) - (-(y : R)) = reciprocalDifference y ∧
    (-(↑(y⁻¹) : R)) + (-(y : R)) = -reciprocalSum y ∧
    (-(↑(y⁻¹) : R)) * (-(y : R)) = 1 := by
  constructor
  · simp only [reciprocalDifference]
    ring
  constructor
  · simp only [reciprocalSum]
    ring
  · calc
      _ = (y : R) * ↑(y⁻¹) := by ring
      _ = 1 := Units.mul_inv y

/-- For even cardinality, the actual diagonal completion on both
branches has the two normalized brackets used in the sign argument. -/
theorem reciprocal_even_diagonal {I : Type*}
    (S : Finset I) (c : I → R) (n : ℕ) (hn : S.card = 2 * n)
    (y : Rˣ) (t : R) :
    let A := reciprocalLinearProduct S c (reciprocalDifference y)
    (y : R) ^ S.card + reciprocalQuadraticProduct S c (y : R) *
        ((y : R) ^ 2 + t * (y : R) + 1) =
      (y : R) ^ S.card * (1 + (y : R) * (reciprocalSum y + t) * A) ∧
    (-(↑(y⁻¹) : R)) ^ S.card +
        reciprocalQuadraticProduct S c (-(↑(y⁻¹) : R)) *
          ((-(↑(y⁻¹) : R)) ^ 2 + t * (-(↑(y⁻¹) : R)) + 1) =
      (↑(y⁻¹) : R) ^ S.card *
        (1 + (↑(y⁻¹) : R) * (reciprocalSum y - t) * A) := by
  have hpos : (y : R) ^ 2 + t * (y : R) + 1 =
      (y : R) * (reciprocalSum y + t) := by
    calc
      _ = (y : R) ^ 2 + t * (y : R) + (y : R) * ↑(y⁻¹) := by
        rw [Units.mul_inv]
      _ = _ := by simp only [reciprocalSum]; ring
  have hneg : (-(↑(y⁻¹) : R)) ^ 2 + t * (-(↑(y⁻¹) : R)) + 1 =
      (↑(y⁻¹) : R) * (reciprocalSum y - t) := by
    calc
      _ = (-(↑(y⁻¹) : R)) ^ 2 + t * (-(↑(y⁻¹) : R)) +
          (y : R) * ↑(y⁻¹) := by rw [Units.mul_inv]
      _ = _ := by simp only [reciprocalSum]; ring
  have hpower : (-(↑(y⁻¹) : R)) ^ S.card = (↑(y⁻¹) : R) ^ S.card := by
    rw [hn]
    simp only [pow_mul, neg_sq]
  dsimp only
  constructor
  · rw [(reciprocal_quadratic_product S c y).1, hpos]
    ring
  · rw [(reciprocal_quadratic_product S c y).2, hpower, hneg]
    ring

end Ring

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Multiplying by the two actual positive reciprocal weights makes the
t-terms cancel.  The resulting negative sum rules out both even brackets. -/
theorem reciprocal_even_brackets_impossible (y A t : K)
    (hy : 0 < y) (hA : A ≤ -1) :
    ¬(0 ≤ 1 + y * (y + y⁻¹ + t) * A ∧
      0 ≤ 1 + y⁻¹ * (y + y⁻¹ - t) * A) := by
  rintro ⟨hleft, hright⟩
  have hi : 0 < y⁻¹ := inv_pos.mpr hy
  have hc : y * y⁻¹ = 1 := mul_inv_cancel₀ (ne_of_gt hy)
  have hs :
      (1 + y * (y + y⁻¹ + t) * A) * y⁻¹ +
        (1 + y⁻¹ * (y + y⁻¹ - t) * A) * y =
      (y + y⁻¹) * (1 + 2 * A) := by
    calc
      _ = (y + y⁻¹) + 2 * A * (y + y⁻¹) * (y * y⁻¹) := by ring
      _ = _ := by rw [hc]; ring
  have hnonneg : 0 ≤ (y + y⁻¹) * (1 + 2 * A) := by
    rw [← hs]
    exact add_nonneg (mul_nonneg hleft (le_of_lt hi))
      (mul_nonneg hright (le_of_lt hy))
  have hnegative : (y + y⁻¹) * (1 + 2 * A) < 0 :=
    mul_neg_of_pos_of_neg (add_pos hy hi) (by linarith)
  exact (not_lt_of_ge hnonneg) hnegative

/-- The odd lower-shift reciprocal brackets force the same scalar
nonnegativity as the middle odd shift.  This uses the actual inverse. -/
theorem reciprocal_odd_brackets_nonnegative (y B : K) (hy : y ≠ 0)
    (hleft : 0 ≤ 1 + y ^ 2 * B)
    (hright : 0 ≤ 1 + (y⁻¹) ^ 2 * B) :
    0 ≤ 1 + B := by
  have hc : y ^ 2 * (y⁻¹) ^ 2 = 1 := by
    rw [← mul_pow, mul_inv_cancel₀ hy, one_pow]
  have hscaled : 0 ≤ y ^ 2 + B := by
    calc
      0 ≤ y ^ 2 * (1 + (y⁻¹) ^ 2 * B) :=
        mul_nonneg (sq_nonneg y) hright
      _ = y ^ 2 + (y ^ 2 * (y⁻¹) ^ 2) * B := by ring
      _ = y ^ 2 + B := by rw [hc, one_mul]
  by_contra hn
  have hB : B < -1 := by linarith
  have hsquare : 1 < y ^ 2 := by linarith
  have hproduct : y ^ 2 * B < B := by
    simpa only [one_mul] using
      mul_lt_mul_of_neg_right hsquare (show B < 0 by linarith)
  linarith

end OrderedField

#print axioms reciprocal_quadratic_factor
#print axioms reciprocal_quadratic_product
#print axioms reciprocal_branch_coordinates
#print axioms reciprocal_even_diagonal
#print axioms reciprocal_even_brackets_impossible
#print axioms reciprocal_odd_brackets_nonnegative

end SemiprimeDiscussion
