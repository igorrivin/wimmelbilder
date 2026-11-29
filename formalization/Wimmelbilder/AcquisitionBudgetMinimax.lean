import Mathlib.Order.Monotone.Basic
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact scalar minimization for a supplied positive fixed point.
The logarithmic loss, fixed-point existence, source budgets and
asymptotic cost interpretation remain ordinary mathematics. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The three literal terms of the relaxed acquisition budget. -/
def acquisitionBudget (A lambda : K) (phi : K → K) (d b : K) : K :=
  max b (max (d * lambda) (phi (A / (d * b))))

/-- A positive fixed point is a lower bound for every positive choice
of degree and base parameters. Monotonicity is needed only at positive
arguments; no budget comparison is supplied as a premise. -/
theorem acquisition_budget_lower_bound (A lambda t : K) (phi : K → K)
    (hA : 0 < A) (hlambda : 0 < lambda) (ht : 0 < t)
    (hmono : MonotoneOn phi (Set.Ioi (0 : K)))
    (hfixed : phi (A * lambda / t ^ 2) = t)
    (d b : K) (hd : 0 < d) (hb : 0 < b) :
    t ≤ acquisitionBudget A lambda phi d b := by
  by_contra h
  have hsmall : acquisitionBudget A lambda phi d b < t := lt_of_not_ge h
  change max b (max (d * lambda) (phi (A / (d * b)))) < t at hsmall
  obtain ⟨hbt, hrest⟩ := max_lt_iff.mp hsmall
  obtain ⟨hdlt, hphit⟩ := max_lt_iff.mp hrest
  have hprod : (d * b) * lambda < t ^ 2 := by
    have hleft := mul_lt_mul_of_pos_right hdlt hb
    have hright := mul_lt_mul_of_pos_left hbt ht
    simpa only [pow_two, mul_assoc, mul_comm, mul_left_comm] using
      hleft.trans hright
  have ht2 : 0 < t ^ 2 := pow_pos ht 2
  have hdb : 0 < d * b := mul_pos hd hb
  have harg : A * lambda / t ^ 2 < A / (d * b) := by
    apply (div_lt_div_iff₀ ht2 hdb).2
    simpa only [mul_assoc, mul_comm, mul_left_comm] using
      mul_lt_mul_of_pos_left hprod hA
  have hle := hmono (div_pos (mul_pos hA hlambda) ht2)
    (div_pos hA hdb) harg.le
  rw [hfixed] at hle
  exact (lt_irrefl t) (hle.trans_lt hphit)

/-- The positive choice b = t and d = t / lambda attains the lower
bound: all three literal budget terms equal the same fixed point. -/
theorem acquisition_budget_attained (A lambda t : K) (phi : K → K)
    (hlambda : 0 < lambda) (ht : 0 < t)
    (hfixed : phi (A * lambda / t ^ 2) = t) :
    0 < t / lambda ∧ acquisitionBudget A lambda phi (t / lambda) t = t := by
  refine ⟨div_pos ht hlambda, ?_⟩
  have hmul : (t / lambda) * lambda = t :=
    div_mul_cancel₀ t (ne_of_gt hlambda)
  have harg : A / ((t / lambda) * t) = A * lambda / t ^ 2 := by
    rw [div_mul_eq_mul_div, div_div_eq_mul_div, pow_two]
  simp only [acquisitionBudget, hmul, harg, hfixed, max_self]

end OrderedField

#print axioms acquisition_budget_lower_bound
#print axioms acquisition_budget_attained

end SemiprimeDiscussion
