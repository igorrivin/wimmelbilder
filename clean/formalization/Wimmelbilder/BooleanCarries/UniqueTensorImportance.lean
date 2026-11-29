import Wimmelbilder.FourierGaussian.FourierImportance
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section NaturalContraction
variable {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I]

/-- A complete assignment has the product of its actual natural-valued local entries. -/
def tensorProductWeight (f : J → I → ℕ) (i : I) : ℕ := ∏ j, f j i

def tensorProductContraction (f : J → I → ℕ) : ℕ := ∑ i, tensorProductWeight f i

omit [DecidableEq I] in
theorem tensor_product_contraction_zero (f : J → I → ℕ) :
    tensorProductContraction f = 0 ↔ ∀ i, tensorProductWeight f i = 0 := by
  simp [tensorProductContraction]

private theorem tensor_weight_indicator (f : J → I → ℕ)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) :
    ∀ i, tensorProductWeight f i = if i = z then 1 else 0 := by
  classical
  have he := Finset.sum_erase_add (s := Finset.univ)
    (f := tensorProductWeight f) (Finset.mem_univ z)
  have hrest : (∑ i ∈ Finset.univ.erase z, tensorProductWeight f i) = 0 := by
    change _ + tensorProductWeight f z = tensorProductContraction f at he
    rw [hz, hZ] at he
    omega
  intro i
  by_cases hi : i = z
  · subst i
    simp [hz]
  · rw [ite_eq_right hi]
    have hmem : i ∈ Finset.univ.erase z := by simp [hi]
    have hle := Finset.single_le_sum (f := tensorProductWeight f)
      (fun a _ha => Nat.zero_le (tensorProductWeight f a)) hmem
    rw [hrest] at hle
    exact Nat.eq_zero_of_le_zero hle

/-- Integrality and the actual sum force one positive complete assignment. -/
theorem tensor_product_contraction_one (f : J → I → ℕ)
    (hZ : tensorProductContraction f = 1) :
    ∃! z, tensorProductWeight f z ≠ 0 := by
  classical
  have hex : ∃ z, tensorProductWeight f z ≠ 0 := by
    by_contra h
    have hall : ∀ i, tensorProductWeight f i = 0 := by
      intro i
      by_contra hi
      exact h ⟨i, hi⟩
    have hzero := (tensor_product_contraction_zero f).mpr hall
    omega
  obtain ⟨z, hz⟩ := hex
  have hle : tensorProductWeight f z ≤ 1 := by
    have h := Finset.single_le_sum (f := tensorProductWeight f)
      (fun i _hi => Nat.zero_le (tensorProductWeight f i)) (Finset.mem_univ z)
    change tensorProductWeight f z ≤ tensorProductContraction f at h
    rwa [hZ] at h
  have hz1 : tensorProductWeight f z = 1 := by omega
  refine ⟨z, hz, ?_⟩
  intro i hi
  have h := tensor_weight_indicator f hZ z hz1 i
  by_contra hiz
  simp [hiz] at h
  exact hi h

omit [Fintype I] [DecidableEq I] in
/-- A unit-weight assignment has unit multiplicity at every local table. -/
theorem tensor_product_local_units (f : J → I → ℕ) (z : I)
    (hz : tensorProductWeight f z = 1) : ∀ j, f j z = 1 := by
  simpa [tensorProductWeight] using (Finset.prod_eq_one_iff.mp hz)

end NaturalContraction

section Importance
variable {I J K : Type*} [Fintype I] [Fintype J] [DecidableEq I] [Field K]

def tensorImportanceSample (f : J → I → ℕ) (q : I → K) (i : I) : K :=
  (tensorProductWeight f i : K) / q i

private theorem tensor_importance_indicator (f : J → I → ℕ) (q : I → K)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) :
    ∀ i, tensorImportanceSample f q i = if i = z then 1 / q z else 0 := by
  classical
  intro i
  unfold tensorImportanceSample
  rw [tensor_weight_indicator f hZ z hz i]
  split_ifs with h
  · subst i
    simp
  · simp

/-- The actual normalized sample is unbiased; zero proposal mass away from
the unique positive assignment is allowed. -/
theorem tensor_unique_proposal_mean (f : J → I → ℕ) (q : I → K)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) (hqz : q z ≠ 0) :
    (∑ i, q i * tensorImportanceSample f q i) = 1 := by
  classical
  simp_rw [tensor_importance_indicator f q hZ z hz]
  simp [mul_ite, hqz]

/-- The second moment is exactly the reciprocal proposal mass of the witness. -/
theorem tensor_unique_proposal_second_moment (f : J → I → ℕ) (q : I → K)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) (hqz : q z ≠ 0) :
    (∑ i, q i * tensorImportanceSample f q i ^ 2) = 1 / q z := by
  classical
  simp_rw [tensor_importance_indicator f q hZ z hz]
  simp only [ite_pow, zero_pow (by decide : 2 ≠ 0), mul_ite, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  field_simp

/-- Centering at the derived unit mean gives the exact variance formula. -/
theorem tensor_unique_proposal_variance (f : J → I → ℕ) (q : I → K)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) (hqz : q z ≠ 0)
    (hs : ∑ i, q i = 1) :
    (∑ i, q i * (tensorImportanceSample f q i - 1) ^ 2) = 1 / q z - 1 := by
  have hi (i : I) : q i * (tensorImportanceSample f q i - 1) ^ 2 =
      q i * tensorImportanceSample f q i ^ 2 -
        2 * (q i * tensorImportanceSample f q i) + q i := by ring
  simp_rw [hi]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    tensor_unique_proposal_mean f q hZ z hz hqz,
    tensor_unique_proposal_second_moment f q hZ z hz hqz, hs]
  ring

/-- The mass of assignments that actually pass the product test is the
same witness mass appearing in the moment formulas. -/
theorem tensor_unique_proposal_hit_mass (f : J → I → ℕ) (q : I → K)
    (hZ : tensorProductContraction f = 1) (z : I)
    (hz : tensorProductWeight f z = 1) :
    (∑ i, if tensorProductWeight f i ≠ 0 then q i else 0) = q z := by
  classical
  simp_rw [tensor_weight_indicator f hZ z hz]
  have hi (i : I) :
      (if (if i = z then (1 : ℕ) else 0) ≠ 0 then q i else 0) =
        if i = z then q i else 0 := by
    by_cases h : i = z <;> simp [h]
  simp_rw [hi]
  simp

end Importance

#print axioms tensor_product_contraction_zero
#print axioms tensor_product_contraction_one
#print axioms tensor_product_local_units
#print axioms tensor_unique_proposal_mean
#print axioms tensor_unique_proposal_second_moment
#print axioms tensor_unique_proposal_variance
#print axioms tensor_unique_proposal_hit_mass

end SemiprimeDiscussion
