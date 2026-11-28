import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual natural div/mod update behind the compact-mask denominator
exponents. Sampling, root counts, the logarithmic Euclidean length, and
the evaluator's cost bounds are ordinary arguments, not claims here. -/

theorem mask_euclid_initial_invariant (M a : ℕ) :
    M = M * 1 + a * 0 := by simp

theorem mask_euclid_step_invariant (M p r u v : ℕ)
    (h : M = p * v + r * u) :
    M = r * (u + (p / r) * v) + (p % r) * v := by
  calc
    M = p * v + r * u := h
    _ = (p % r + r * (p / r)) * v + r * u := by
      rw [Nat.mod_add_div]
    _ = r * (u + (p / r) * v) + (p % r) * v := by ring

theorem mask_euclid_denominator_pos (p r u v : ℕ)
    (hr : 0 < r) (horder : r ≤ p) (hv : 0 < v) :
    0 < u + (p / r) * v := by
  have hq : 0 < p / r := Nat.div_pos horder hr
  have hp : 0 < (p / r) * v := Nat.mul_pos hq hv
  omega

theorem mask_euclid_denominator_le (M p r u v : ℕ)
    (hr : 0 < r) (h : M = p * v + r * u) :
    u + (p / r) * v ≤ M := by
  have hs := mask_euclid_step_invariant M p r u v h
  have hrone : 1 ≤ r := by omega
  have he : u + (p / r) * v ≤ r * (u + (p / r) * v) := by
    simpa using Nat.mul_le_mul_right (u + (p / r) * v) hrone
  omega

theorem mask_euclid_step_bounds (M p r u v : ℕ)
    (hr : 0 < r) (horder : r ≤ p) (hv : 0 < v)
    (h : M = p * v + r * u) :
    p % r < r ∧ 1 ≤ p / r ∧
      1 ≤ u + (p / r) * v ∧ u + (p / r) * v ≤ M := by
  have hq := Nat.div_pos horder hr
  have hp := mask_euclid_denominator_pos p r u v hr horder hv
  exact ⟨Nat.mod_lt p hr, by omega, by omega,
    mask_euclid_denominator_le M p r u v hr h⟩

/-- The denominator weight is the displayed positive continuant exponent;
the following swap transports the exponent pair to `(v, u + q*v)`. -/
theorem mask_euclid_normalized_weight {R : Type*} [Monoid R]
    (t : R) (u v q : ℕ) :
    t ^ u * (t ^ v) ^ q = t ^ (u + q * v) := by
  rw [← pow_mul, ← pow_add]
  simp [Nat.mul_comm]

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.mask_euclid_initial_invariant
#print axioms SemiprimeDiscussion.mask_euclid_step_invariant
#print axioms SemiprimeDiscussion.mask_euclid_denominator_pos
#print axioms SemiprimeDiscussion.mask_euclid_denominator_le
#print axioms SemiprimeDiscussion.mask_euclid_step_bounds
#print axioms SemiprimeDiscussion.mask_euclid_normalized_weight
