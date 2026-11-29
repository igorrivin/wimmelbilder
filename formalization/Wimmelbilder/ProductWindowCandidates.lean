import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Order.Interval.Finset.Nat

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual positive product pairs are encoded by their product and first
factor. The finite divisor sigma is a counting object, not an acquisition
algorithm or a supplied counting oracle. -/

def productDivisorParameters (x : ℕ × ℕ) : Σ _m : ℕ, ℕ :=
  ⟨x.1 * x.2, x.1⟩

def decodeProductDivisor (t : Σ _m : ℕ, ℕ) : ℕ × ℕ :=
  (t.2, t.1 / t.2)

def productWindowDivisors (L U : ℕ) : Finset (Σ _m : ℕ, ℕ) :=
  (Finset.Icc (max 1 L) U).sigma Nat.divisors

/-- Natural division recovers the actual second factor, not a supplied witness. -/
theorem product_divisor_parameters_decode (x : ℕ × ℕ) (hP : 0 < x.1) :
    decodeProductDivisor (productDivisorParameters x) = x := by
  rcases x with ⟨P, Q⟩
  change (P, P * Q / P) = (P, Q)
  rw [Nat.mul_div_cancel_left Q hP]

/-- Different positive-first-coordinate pairs cannot have the same encoding. -/
theorem product_divisor_parameters_injective :
    Set.InjOn productDivisorParameters {x | 0 < x.1} := by
  intro x hx y hy he
  have hx' := product_divisor_parameters_decode x hx
  have hy' := product_divisor_parameters_decode y hy
  rw [← hx', ← hy', he]

/-- Every actual positive pair in the product window reaches its divisor fiber. -/
theorem product_divisor_parameters_mem (L U : ℕ) (x : ℕ × ℕ)
    (hP : 0 < x.1) (hQ : 0 < x.2)
    (hL : L ≤ x.1 * x.2) (hU : x.1 * x.2 ≤ U) :
    productDivisorParameters x ∈ productWindowDivisors L U := by
  have hprod : 0 < x.1 * x.2 := Nat.mul_pos hP hQ
  apply Finset.mem_sigma.mpr
  refine ⟨Finset.mem_Icc.mpr ⟨?_, hU⟩, ?_⟩
  · exact max_le hprod hL
  · exact Nat.mem_divisors.mpr ⟨⟨x.2, rfl⟩, Nat.ne_of_gt hprod⟩

/-- Conversely, each listed divisor reconstructs a positive pair in the
same window, and re-encoding returns the original sigma element. -/
theorem product_window_divisors_decode (L U : ℕ) (t : Σ _m : ℕ, ℕ)
    (ht : t ∈ productWindowDivisors L U) :
    0 < (decodeProductDivisor t).1 ∧ 0 < (decodeProductDivisor t).2 ∧
      L ≤ (decodeProductDivisor t).1 * (decodeProductDivisor t).2 ∧
      (decodeProductDivisor t).1 * (decodeProductDivisor t).2 ≤ U ∧
      productDivisorParameters (decodeProductDivisor t) = t := by
  rcases t with ⟨m, d⟩
  have hh := Finset.mem_sigma.mp ht
  have hwin := Finset.mem_Icc.mp hh.1
  change max 1 L ≤ m ∧ m ≤ U at hwin
  have hm : 0 < m := (Nat.zero_lt_one).trans_le ((le_max_left 1 L).trans hwin.1)
  have hd : 0 < d := Nat.pos_of_mem_divisors hh.2
  have hmul : d * (m / d) = m := Nat.mul_div_cancel' (Nat.dvd_of_mem_divisors hh.2)
  have hquot : 0 < m / d := Nat.pos_of_mul_pos_left (hmul.symm ▸ hm)
  change 0 < d ∧ 0 < m / d ∧ L ≤ d * (m / d) ∧
    d * (m / d) ≤ U ∧ (⟨d * (m / d), d⟩ : Σ _m : ℕ, ℕ) = ⟨m, d⟩
  refine ⟨hd, hquot, ?_, ?_, ?_⟩
  · rw [hmul]
    exact (le_max_right 1 L).trans hwin.1
  · simpa only [hmul] using hwin.2
  · rw [hmul]

/-- The actual finite target cardinality is the sum of divisor counts. -/
theorem product_window_divisors_card (L U : ℕ) :
    (productWindowDivisors L U).card =
      ∑ m ∈ Finset.Icc (max 1 L) U, m.divisors.card := by
  exact Finset.card_sigma _ _

/-- Any finite set of positive physical pairs in the product window obeys
the divisor-sum bound, with no deduplication of distinct pairs sharing a product. -/
theorem product_window_candidates_card_le (L U : ℕ) (s : Finset (ℕ × ℕ))
    (hs : ∀ x ∈ s, 0 < x.1 ∧ 0 < x.2 ∧ L ≤ x.1 * x.2 ∧ x.1 * x.2 ≤ U) :
    s.card ≤ ∑ m ∈ Finset.Icc (max 1 L) U, m.divisors.card := by
  rw [← product_window_divisors_card]
  apply Finset.card_le_card_of_injOn productDivisorParameters
  · intro x hx
    change productDivisorParameters x ∈ productWindowDivisors L U
    exact product_divisor_parameters_mem L U x
      (hs x hx).1 (hs x hx).2.1 (hs x hx).2.2.1 (hs x hx).2.2.2
  · intro x hx y hy he
    exact product_divisor_parameters_injective (hs x hx).1 (hs y hy).1 he

#print axioms product_divisor_parameters_decode
#print axioms product_divisor_parameters_injective
#print axioms product_divisor_parameters_mem
#print axioms product_window_divisors_decode
#print axioms product_window_divisors_card
#print axioms product_window_candidates_card_le

end SemiprimeDiscussion
