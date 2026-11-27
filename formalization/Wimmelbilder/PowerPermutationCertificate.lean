import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Logic.Function.Iterate

namespace SemiprimeDiscussion

/-- The explicit product uses numerical indices `1,...,r`, not an exponentially
    large least-common-multiple index in one power. -/
def powerDifferenceProduct (a b r : ℕ) : ℕ :=
  ∏ j ∈ Finset.Icc 1 r, (a ^ j - b ^ j)

/-- A local power relation propagates along an arbitrary index map. No
    permutation or finiteness assumption is needed for this identity. -/
theorem iterate_power_labels {I G : Type*} [Group G]
    (v : I → G) (π : I → I) (a b : ℕ)
    (hrel : ∀ i, v i ^ a = v (π i) ^ b) (i : I) (k : ℕ) :
    v i ^ (a ^ k) = v ((π^[k]) i) ^ (b ^ k) := by
  induction k with
  | zero => simp
  | succ k ih =>
      calc
        v i ^ (a ^ (k + 1)) = (v i ^ (a ^ k)) ^ a := by
          rw [pow_succ, pow_mul]
        _ = (v ((π^[k]) i) ^ (b ^ k)) ^ a := by rw [ih]
        _ = (v ((π^[k]) i) ^ a) ^ (b ^ k) := by
          simp only [← pow_mul, Nat.mul_comm]
        _ = (v (π ((π^[k]) i)) ^ b) ^ (b ^ k) := by rw [hrel]
        _ = v ((π^[k + 1]) i) ^ (b ^ (k + 1)) := by
          rw [Function.iterate_succ_apply', ← pow_mul, pow_succ, Nat.mul_comm b]

/-- Closing one index cycle produces a difference-power relation. Natural
    subtraction is justified by `b < a`; positivity of the difference additionally
    requires `k > 0`, as supplied in the bounded-cycle wrapper below. -/
theorem cycle_power_annihilator {I G : Type*} [Group G]
    (v : I → G) (π : I → I) (a b : ℕ) (hab : b < a)
    (hrel : ∀ i, v i ^ a = v (π i) ^ b)
    (i : I) (k : ℕ) (hcycle : (π^[k]) i = i) :
    v i ^ (a ^ k - b ^ k) = 1 := by
  have heq := iterate_power_labels v π a b hrel i k
  rw [hcycle] at heq
  rw [pow_sub (v i) (Nat.pow_le_pow_left (Nat.le_of_lt hab) k), heq]
  exact mul_inv_cancel _

/-- Every factor of the explicitly constructed product is positive. -/
theorem powerDifferenceProduct_pos (a b r : ℕ) (hab : b < a) :
    0 < powerDifferenceProduct a b r := by
  unfold powerDifferenceProduct
  apply Nat.pos_of_ne_zero
  apply Finset.prod_ne_zero_iff.mpr
  intro j hj
  have hjpos : 0 < j := lt_of_lt_of_le Nat.zero_lt_one (Finset.mem_Icc.mp hj).1
  exact Nat.ne_of_gt (Nat.sub_pos_of_lt (Nat.pow_lt_pow_left hab (Nat.ne_of_gt hjpos)))

/-- A supplied cycle of length at most `r` is covered by the product exponent. -/
theorem bounded_cycle_product_annihilator {I G : Type*} [Group G]
    (v : I → G) (π : I → I) (a b r : ℕ) (hab : b < a)
    (hrel : ∀ i, v i ^ a = v (π i) ^ b)
    (i : I) (k : ℕ) (hk : 1 ≤ k ∧ k ≤ r)
    (hcycle : (π^[k]) i = i) :
    v i ^ powerDifferenceProduct a b r = 1 := by
  have hdvd : a ^ k - b ^ k ∣ powerDifferenceProduct a b r := by
    exact Finset.dvd_prod_of_mem (fun j : ℕ => a ^ j - b ^ j)
      (Finset.mem_Icc.mpr hk)
  obtain ⟨t, ht⟩ := hdvd
  rw [ht, pow_mul, cycle_power_annihilator v π a b hab hrel i k hcycle, one_pow]

/-- Supplying a bounded cycle for every label annihilates every label with
    one and the same positive, explicitly represented exponent. -/
theorem all_labels_product_annihilator {I G : Type*} [Group G]
    (v : I → G) (π : I → I) (a b r : ℕ) (hab : b < a)
    (hrel : ∀ i, v i ^ a = v (π i) ^ b)
    (hcycles : ∀ i, ∃ k, (1 ≤ k ∧ k ≤ r) ∧ (π^[k]) i = i) :
    ∀ i, v i ^ powerDifferenceProduct a b r = 1 := by
  intro i
  obtain ⟨k, hk, hcycle⟩ := hcycles i
  exact bounded_cycle_product_annihilator v π a b r hab hrel i k hk hcycle

/-- A direct numerical size bound: the product exponent has at most a
    quadratic-in-dimension multiple of the bit length of `a`. -/
theorem powerDifferenceProduct_le (a b r : ℕ) (ha : 1 ≤ a) :
    powerDifferenceProduct a b r ≤ a ^ (r * r) := by
  unfold powerDifferenceProduct
  calc
    (∏ j ∈ Finset.Icc 1 r, (a ^ j - b ^ j)) ≤
        ∏ _j ∈ Finset.Icc 1 r, a ^ r := by
      apply Finset.prod_le_prod₀
      · intro j hj
        exact Nat.zero_le _
      · intro j hj
        exact (Nat.sub_le (a ^ j) (b ^ j)).trans
          (Nat.pow_le_pow_right (lt_of_lt_of_le Nat.zero_lt_one ha)
            (Finset.mem_Icc.mp hj).2)
    _ = (a ^ r) ^ r := by
      simp only [Finset.prod_const, Nat.card_Icc, Nat.add_sub_cancel]
    _ = a ^ (r * r) := by rw [pow_mul]

#print axioms powerDifferenceProduct_le
#print axioms iterate_power_labels
#print axioms cycle_power_annihilator
#print axioms powerDifferenceProduct_pos
#print axioms bounded_cycle_product_annihilator
#print axioms all_labels_product_annihilator

end SemiprimeDiscussion
