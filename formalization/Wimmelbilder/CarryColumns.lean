import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Weighted carry equations telescope over any commutative ring. The
    separate natural-number lemma bounds the next carry. These statements
    do not construct the multiplication columns, prove a solver complete,
    or infer integer equality from an unchecked modular representative. -/

/-- Exact telescoping of `a_k + c_k = b_k + 2 c_(k+1)`; no division or
    inversion is used, so the identity also holds over composite rings. -/
theorem weighted_carry_telescope {R : Type*} [CommRing R]
    (a b c : ℕ → R) (L : ℕ)
    (h : ∀ k < L, a k + c k = b k + 2 * c (k + 1)) :
    (∑ k ∈ Finset.range L, (2 : R) ^ k * (a k - b k)) =
      (2 : R) ^ L * c L - c 0 := by
  induction L with
  | zero => simp
  | succ L ih =>
    have hprev : ∀ k < L, a k + c k = b k + 2 * c (k + 1) :=
      fun k hk => h k (Nat.lt_trans hk (Nat.lt_succ_self L))
    have hlast := eq_sub_of_add_eq (h L (Nat.lt_succ_self L))
    rw [Finset.sum_range_succ, ih hprev, pow_succ, hlast]
    ring

/-- Zero boundary carries make the two weighted column sums equal. -/
theorem weighted_carry_zero_boundaries {R : Type*} [CommRing R]
    (a b c : ℕ → R) (L : ℕ)
    (h : ∀ k < L, a k + c k = b k + 2 * c (k + 1))
    (hfirst : c 0 = 0) (hlast : c L = 0) :
    (∑ k ∈ Finset.range L, (2 : R) ^ k * a k) =
      ∑ k ∈ Finset.range L, (2 : R) ^ k * b k := by
  have htel := weighted_carry_telescope a b c L h
  have hzero : (∑ k ∈ Finset.range L, (2 : R) ^ k * a k) -
      (∑ k ∈ Finset.range L, (2 : R) ^ k * b k) = 0 := by
    simpa [mul_sub, Finset.sum_sub_distrib, hfirst, hlast] using htel
  exact sub_eq_zero.mp hzero

/-- If at most `m` partial-product bits contribute and the incoming carry
    is less than `m`, the next binary carry is still less than `m`.
    The strict incoming bound already implies `m > 0`. -/
theorem binary_column_carry_lt (a c m : ℕ) (ha : a ≤ m) (hc : c < m) :
    (a + c) / 2 < m := by
  omega

#print axioms weighted_carry_telescope
#print axioms weighted_carry_zero_boundaries
#print axioms binary_column_carry_lt

end SemiprimeDiscussion
