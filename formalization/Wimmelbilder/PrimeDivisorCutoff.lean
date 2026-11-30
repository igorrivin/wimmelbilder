import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Order.Interval.Finset.Nat
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A computable cutoff for the number of distinct prime divisors.
The finite product proof counts the small entries and bounds the product
of the large entries. The prime-divisor corollary uses the actual product
of distinct prime divisors; no bound on that cardinality is a premise.
Class-number estimates, quadratic-form root counts and sampling laws
are not asserted here. -/

/-- A finite set of positive integers with product below `2^b` has at
most `2^k + b/k` entries. The cutoff count is derived from its product. -/
theorem positive_product_cutoff_card
    (s : Finset ℕ) (D b k : ℕ) (hk : 0 < k)
    (hpositive : ∀ p ∈ s, 0 < p)
    (hprod : (∏ p ∈ s, p) ≤ D) (hD : D < 2 ^ b) :
    s.card ≤ 2 ^ k + b / k := by
  classical
  let small := s.filter fun p => p ≤ 2 ^ k
  let large := s.filter fun p => ¬ p ≤ 2 ^ k
  have hsmall : small.card ≤ 2 ^ k := by
    have hsubset : small ⊆ Finset.Icc 1 (2 ^ k) := by
      intro p hp
      have hm := Finset.mem_filter.mp hp
      exact Finset.mem_Icc.mpr ⟨hpositive p hm.1, hm.2⟩
    simpa using Finset.card_le_card hsubset
  have hlarge_prod : (2 ^ k) ^ large.card ≤ ∏ p ∈ large, p := by
    calc
      (2 ^ k) ^ large.card = ∏ _p ∈ large, 2 ^ k := by simp
      _ ≤ ∏ p ∈ large, p := by
        apply Finset.prod_le_prod
        intro p hp
        exact Nat.le_of_lt (Nat.lt_of_not_ge (Finset.mem_filter.mp hp).2)
  have hsubset_prod : (∏ p ∈ large, p) ≤ ∏ p ∈ s, p := by
    apply Finset.prod_le_prod_of_subset_of_one_le
    · exact Finset.filter_subset _ _
    · intro p hp _
      exact hpositive p hp
  have hpower : 2 ^ (k * large.card) < 2 ^ b := by
    rw [pow_mul]
    exact lt_of_le_of_lt (hlarge_prod.trans (hsubset_prod.trans hprod)) hD
  have hexponent : k * large.card < b :=
    (Nat.pow_lt_pow_iff_right (by decide : 1 < (2 : ℕ))).mp hpower
  have hlarge : large.card ≤ b / k := by
    apply (Nat.le_div_iff_mul_le hk).mpr
    simpa [Nat.mul_comm] using Nat.le_of_lt hexponent
  have hsplit : small.card + large.card = s.card :=
    Finset.card_filter_add_card_filter_not (s := s) (fun p => p ≤ 2 ^ k)
  omega

/-- The actual distinct prime divisors satisfy the cutoff, uniformly
for composite and nonsquarefree `D`, without a factorization oracle. -/
theorem prime_divisor_cutoff_card
    (D b k : ℕ) (hDpos : 0 < D) (hD : D < 2 ^ b) (hk : 0 < k) :
    D.primeFactors.card ≤ 2 ^ k + b / k := by
  apply positive_product_cutoff_card D.primeFactors D b k hk
  · intro p hp
    exact (Nat.prime_of_mem_primeFactors hp).pos
  · exact Nat.le_of_dvd hDpos (Nat.prod_primeFactors_dvd D)
  · exact hD

#print axioms positive_product_cutoff_card
#print axioms prime_divisor_cutoff_card

end SemiprimeDiscussion
