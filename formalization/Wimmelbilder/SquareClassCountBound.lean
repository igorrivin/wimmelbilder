import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-!
Finite Rankin counting, with every multiplicity retained.  The first theorem
factors a finite majorant and is independent of the choice of analytic
weights.  The second derives a concrete exponent-one majorant directly from
the integer constraint `d * m^2 <= X`.  Infinite Euler products, real powers,
and asymptotic source probabilities are not asserted in this module.
-/

/-- A finite set of accepted pairs is bounded by a separable nonnegative
majorant.  Acceptance may be arbitrarily correlated across the two indices. -/
theorem finite_pair_count_le_separable_weights
    {K ι κ : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (s : Finset ι) (t : Finset κ) (A : Finset (ι × κ))
    (hA : A ⊆ s.product t) (C : K) (w : ι → K) (z : κ → K)
    (hC : 0 ≤ C) (hw : ∀ i ∈ s, 0 ≤ w i) (hz : ∀ j ∈ t, 0 ≤ z j)
    (hmajorant : ∀ p ∈ A, 1 ≤ C * w p.1 * z p.2) :
    (A.card : K) ≤ C * (∑ i ∈ s, w i) * ∑ j ∈ t, z j := by
  classical
  calc
    (A.card : K) = ∑ _p ∈ A, (1 : K) := by simp
    _ ≤ ∑ p ∈ A, C * w p.1 * z p.2 := Finset.sum_le_sum hmajorant
    _ ≤ ∑ p ∈ s.product t, C * w p.1 * z p.2 := by
      apply Finset.sum_le_sum_of_subset_of_nonneg hA
      intro p hp _
      obtain ⟨hi, hj⟩ := Finset.mem_product.mp hp
      exact mul_nonneg (mul_nonneg hC (hw p.1 hi)) (hz p.2 hj)
    _ = C * (∑ i ∈ s, w i) * ∑ j ∈ t, z j := by
      rw [Finset.product_eq_sprod, Finset.sum_product]
      simp_rw [← Finset.mul_sum]
      rw [← Finset.sum_mul, ← Finset.mul_sum]

/-- The actual finite multiplicity count for `d * m^2 <= X` has a Rankin
bound with exponent one.  No hypothesis about per-class counts is supplied. -/
theorem squareclass_finite_count_rankin_one
    (s t : Finset ℕ) (X : ℕ)
    (hs : ∀ d ∈ s, 0 < d) (ht : ∀ m ∈ t, 0 < m) :
    (((s.product t).filter (fun p => p.1 * p.2 ^ 2 ≤ X)).card : ℚ) ≤
      (X : ℚ) * (∑ d ∈ s, (d : ℚ)⁻¹) * ∑ m ∈ t, ((m : ℚ) ^ 2)⁻¹ := by
  apply finite_pair_count_le_separable_weights s t _ (Finset.filter_subset _ _)
    (X : ℚ) (fun d => (d : ℚ)⁻¹) (fun m => ((m : ℚ) ^ 2)⁻¹)
  · positivity
  · intro d _
    positivity
  · intro m _
    positivity
  · intro p hp
    obtain ⟨hp, hsize⟩ := Finset.mem_filter.mp hp
    obtain ⟨hd, hm⟩ := Finset.mem_product.mp hp
    have hden : 0 < (p.1 : ℚ) * (p.2 : ℚ) ^ 2 := by
      exact_mod_cast Nat.mul_pos (hs p.1 hd) (pow_pos (ht p.2 hm) 2)
    have hsize' : (p.1 : ℚ) * (p.2 : ℚ) ^ 2 ≤ (X : ℚ) := by
      exact_mod_cast hsize
    have h := (one_le_div hden).mpr hsize'
    simpa only [div_eq_mul_inv, mul_inv_rev, mul_assoc, mul_left_comm, mul_comm] using h

/-- Supplied finite Euler-sum bounds combine with the proved integer-pair
count.  Acquisition and estimates for these two finite sums remain separate. -/
theorem squareclass_finite_count_of_euler_bounds
    (s t : Finset ℕ) (X : ℕ) (P Z : ℚ)
    (hs : ∀ d ∈ s, 0 < d) (ht : ∀ m ∈ t, 0 < m)
    (hP : 0 ≤ P) (_hZ : 0 ≤ Z)
    (hclasses : (∑ d ∈ s, (d : ℚ)⁻¹) ≤ P)
    (hmultipliers : (∑ m ∈ t, ((m : ℚ) ^ 2)⁻¹) ≤ Z) :
    (((s.product t).filter (fun p => p.1 * p.2 ^ 2 ≤ X)).card : ℚ) ≤
      (X : ℚ) * P * Z := by
  apply (squareclass_finite_count_rankin_one s t X hs ht).trans
  apply mul_le_mul
  · exact mul_le_mul_of_nonneg_left hclasses (by positivity)
  · exact hmultipliers
  · exact Finset.sum_nonneg (fun m _ => inv_nonneg.mpr (sq_nonneg (m : ℚ)))
  · exact mul_nonneg (by positivity) hP

#print axioms finite_pair_count_le_separable_weights
#print axioms squareclass_finite_count_rankin_one
#print axioms squareclass_finite_count_of_euler_bounds

end SemiprimeDiscussion
