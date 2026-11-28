import Wimmelbilder.CyclicGateInverse
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! An actual finite rectangular convolution in characteristic two reduces
to three parity-selected prefixes. The geometric specialization is a ring
identity, hence applies to coefficient polynomials without enumerating their
coefficients. Arithmetic carry/root realizations remain ordinary proofs. -/

def paritySelectedPrefix {R : Type*} [CommRing R] (w : ℕ → R) (n : ℕ) : R :=
  ∑ i ∈ Finset.range (n / 2), w (2 * i + n % 2)

section Prefix

variable {R : Type*} [CommRing R]

theorem parity_selected_prefix_zero (w : ℕ → R) :
    paritySelectedPrefix w 0 = 0 := by simp [paritySelectedPrefix]

theorem parity_selected_prefix_one (w : ℕ → R) :
    paritySelectedPrefix w 1 = 0 := by simp [paritySelectedPrefix]

theorem parity_selected_prefix_step_two (w : ℕ → R) (n : ℕ) :
    paritySelectedPrefix w (n + 2) = paritySelectedPrefix w n + w n := by
  have hd : (n + 2) / 2 = n / 2 + 1 := by omega
  have hm : (n + 2) % 2 = n % 2 := by omega
  have hr : 2 * (n / 2) + n % 2 = n := by omega
  simp only [paritySelectedPrefix, hd, hm, Finset.sum_range_succ, hr]

theorem parity_selected_adjacent_prefixes (w : ℕ → R) (n : ℕ) :
    paritySelectedPrefix w n + paritySelectedPrefix w (n + 1) =
      ∑ i ∈ Finset.range n, w i := by
  induction n with
  | zero => simp [paritySelectedPrefix]
  | succ n ih =>
    rw [show n + 1 + 1 = n + 2 by omega, parity_selected_prefix_step_two]
    calc
      paritySelectedPrefix w (n + 1) + (paritySelectedPrefix w n + w n) =
          (paritySelectedPrefix w n + paritySelectedPrefix w (n + 1)) + w n := by ring
      _ = _ := by rw [ih, Finset.sum_range_succ]

variable [CharP R 2]

/-- No independence, approximation, or sampled equality is involved:
this is the actual finite sum for arbitrary supplied sequence w. -/
theorem rectangular_convolution_three_prefixes (w : ℕ → R) (r s : ℕ) :
    (∑ i ∈ Finset.range r, ∑ j ∈ Finset.range s, w (i + j)) =
      paritySelectedPrefix w r + paritySelectedPrefix w s +
        paritySelectedPrefix w (r + s) := by
  induction r with
  | zero => simp [paritySelectedPrefix, CharTwo.add_self_eq_zero]
  | succ r ih =>
    rw [Finset.sum_range_succ, ih]
    have hw : (∑ j ∈ Finset.range s, w (r + j)) =
        (paritySelectedPrefix w r + paritySelectedPrefix w (r + 1)) +
        (paritySelectedPrefix w (r + s) + paritySelectedPrefix w (r + s + 1)) := by
      rw [parity_selected_adjacent_prefixes, parity_selected_adjacent_prefixes,
        Finset.sum_range_add]
      simp only [← add_assoc, CharTwo.add_self_eq_zero, zero_add]
    rw [hw]
    calc
      (paritySelectedPrefix w r + paritySelectedPrefix w s + paritySelectedPrefix w (r+s)) +
          ((paritySelectedPrefix w r + paritySelectedPrefix w (r+1)) +
            (paritySelectedPrefix w (r+s) + paritySelectedPrefix w (r+s+1))) =
        (paritySelectedPrefix w r + paritySelectedPrefix w r) +
          (paritySelectedPrefix w (r+s) + paritySelectedPrefix w (r+s)) +
          (paritySelectedPrefix w (r+1) + paritySelectedPrefix w s +
            paritySelectedPrefix w (r+s+1)) := by ring
      _ = _ := by
        rw [CharTwo.add_self_eq_zero, CharTwo.add_self_eq_zero, zero_add, zero_add]
        congr 2 <;> omega

/-- A universal coefficient identity: instantiate the ring with a polynomial
or cyclic group algebra to obtain the exact parity split of two geometric
prefix products. Their lengths need not be bounded by a cyclic period. -/
theorem geometric_prefix_product_three_prefixes (t : R) (r s : ℕ) :
    (∑ i ∈ Finset.range r, t ^ i) * (∑ j ∈ Finset.range s, t ^ j) =
      paritySelectedPrefix (fun n => t ^ n) r +
      paritySelectedPrefix (fun n => t ^ n) s +
      paritySelectedPrefix (fun n => t ^ n) (r + s) := by
  rw [Finset.sum_mul]
  simp_rw [Finset.mul_sum, ← pow_add]
  exact rectangular_convolution_three_prefixes (fun n => t ^ n) r s

end Prefix

#print axioms parity_selected_prefix_zero
#print axioms parity_selected_prefix_one
#print axioms parity_selected_prefix_step_two
#print axioms parity_selected_adjacent_prefixes
#print axioms rectangular_convolution_three_prefixes
#print axioms geometric_prefix_product_three_prefixes

end SemiprimeDiscussion
