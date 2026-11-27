import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators

namespace SemiprimeDiscussion

open scoped BigOperators

/-- Integer exponent addition becomes multiplication, over a finite index set. -/
theorem monomial_zpow_sum {I G : Type*} [CommGroup G]
    (s : Finset I) (g : G) (f : I → ℤ) :
    g ^ (∑ i ∈ s, f i) = ∏ i ∈ s, g ^ f i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih => simp [hi, zpow_add, ih]

/-- Any explicit integer combination of verified monomial columns is another
    verified relation. This theorem does not assume a determinant or an order. -/
theorem monomial_column_combination {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (g : I → G) (B : I → J → ℤ) (z : J → ℤ)
    (hcolumns : ∀ j, (∏ i, g i ^ B i j) = 1) :
    (∏ i, g i ^ (∑ j, B i j * z j)) = 1 := by
  calc
    (∏ i, g i ^ (∑ j, B i j * z j)) =
        ∏ i, ∏ j, (g i ^ B i j) ^ z j := by
      apply Finset.prod_congr rfl
      intro i hi
      rw [monomial_zpow_sum]
      simp only [zpow_mul]
    _ = ∏ j, ∏ i, (g i ^ B i j) ^ z j := Finset.prod_comm
    _ = ∏ j, (∏ i, g i ^ B i j) ^ z j := by
      apply Finset.prod_congr rfl
      intro j hj
      exact Finset.prod_zpow _ _ _
    _ = 1 := by simp [hcolumns]

/-- A checked integer-vector witness `B*z = M*e_j` isolates one generator.
    Rectangular and singular relation arrays are allowed. -/
theorem monomial_witness_annihilates {I J G : Type*}
    [Fintype I] [Fintype J] [DecidableEq I] [CommGroup G]
    (g : I → G) (B : I → J → ℤ) (z : J → ℤ) (j : I) (M : ℤ)
    (hcolumns : ∀ k, (∏ i, g i ^ B i k) = 1)
    (hwitness : ∀ i, (∑ k, B i k * z k) = if i = j then M else 0) :
    g j ^ M = 1 := by
  have h := monomial_column_combination g B z hcolumns
  simpa [hwitness] using h

/-- A signed annihilator gives the natural absolute-value annihilator. -/
theorem monomial_natAbs_annihilates {G : Type*} [Group G]
    (g : G) (M : ℤ) (h : g ^ M = 1) : g ^ M.natAbs = 1 := by
  rcases le_total 0 M with hnonneg | hnonpos
  · rw [← zpow_natCast, Int.natAbs_of_nonneg hnonneg]
    exact h
  · rw [← zpow_natCast, Int.ofNat_natAbs_of_nonpos hnonpos, zpow_neg, h, inv_one]

/-- Nonzero checked witness coefficient yields a positive scalar relation. -/
theorem monomial_witness_positive {I J G : Type*}
    [Fintype I] [Fintype J] [DecidableEq I] [CommGroup G]
    (g : I → G) (B : I → J → ℤ) (z : J → ℤ) (j : I) (M : ℤ)
    (hcolumns : ∀ k, (∏ i, g i ^ B i k) = 1)
    (hwitness : ∀ i, (∑ k, B i k * z k) = if i = j then M else 0)
    (hM : M ≠ 0) :
    0 < M.natAbs ∧ g j ^ M.natAbs = 1 := by
  exact ⟨Int.natAbs_pos.mpr hM,
    monomial_natAbs_annihilates _ _
      (monomial_witness_annihilates g B z j M hcolumns hwitness)⟩

#print axioms monomial_column_combination
#print axioms monomial_witness_annihilates
#print axioms monomial_witness_positive

end SemiprimeDiscussion
