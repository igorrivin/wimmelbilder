import Wimmelbilder.InitialDistribution
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-- An elementary finite-restart bound. Interpreting `(1-p)^k` as failure
probability requires independent attempts of success probability p; this is
an algebraic bound, not a verification of a pseudorandom generator. -/
theorem failure_power_le_reciprocal (p : ℚ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    (k : ℕ) : (1 - p) ^ k ≤ 1 / (1 + (k : ℚ) * p) := by
  have hq : 0 ≤ 1 - p := sub_nonneg.mpr hp1
  have hmain : ∀ j : ℕ, (1 + (j : ℚ) * p) * (1 - p) ^ j ≤ 1 := by
    intro j
    induction j with
    | zero => norm_num
    | succ j ih =>
      have hstep : (1 + ((j + 1 : ℕ) : ℚ) * p) * (1 - p) ≤
          1 + (j : ℚ) * p := by
        push_cast
        have hsquare : 0 ≤ ((j : ℚ) + 1) * p ^ 2 := by positivity
        nlinarith
      calc
        (1 + ((j + 1 : ℕ) : ℚ) * p) * (1 - p) ^ (j + 1) =
            ((1 + ((j + 1 : ℕ) : ℚ) * p) * (1 - p)) * (1 - p) ^ j := by
          rw [pow_succ]
          ring
        _ ≤ (1 + (j : ℚ) * p) * (1 - p) ^ j :=
          mul_le_mul_of_nonneg_right hstep (pow_nonneg hq j)
        _ ≤ 1 := ih
  have hden : 0 < 1 + (k : ℚ) * p := by positivity
  exact (le_div_iff₀ hden).2 (by simpa [mul_comm] using hmain k)

/-- At least inverse-p attempts make the independent failure expression at
most one half. It is not necessary for every starting state to succeed. -/
theorem failure_power_le_half (p : ℚ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    (k : ℕ) (henough : 1 ≤ (k : ℚ) * p) : (1 - p) ^ k ≤ 1 / 2 := by
  have hden : (0 : ℚ) < 1 + (k : ℚ) * p := by positivity
  have hrecip : (1 : ℚ) / (1 + (k : ℚ) * p) ≤ 1 / 2 := by
    apply (div_le_iff₀ hden).2
    nlinarith
  exact (failure_power_le_reciprocal p hp0 hp1 k).trans hrecip

#print axioms failure_power_le_reciprocal
#print axioms failure_power_le_half

end SemiprimeDiscussion
