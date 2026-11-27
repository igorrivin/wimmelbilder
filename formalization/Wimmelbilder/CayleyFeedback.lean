import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-- Cayley coordinate; applications below explicitly exclude its zero denominator. -/
def cayleyCoordinate {K : Type*} [Field K] (x : K) : K :=
  (1 + x) / (1 - x)

/-- Replacing a square root by `x * (B / A)` induces the reversed-ratio
    update on its square. This is independent of any factoring interpretation. -/
theorem feedback_square {K : Type*} [Field K]
    (x c A B : K) (hx : x ^ 2 = c) :
    (x * (B / A)) ^ 2 = c * (B / A) ^ 2 := by
  rw [mul_pow, hx]

/-- The rational identity behind the quadratic full-power feedback map. -/
theorem cayley_ratio_identity {K : Type*} [Field K]
    (x A B : K) (hA : A ≠ 0) (hden : A - B * x ≠ 0) :
    cayleyCoordinate (x * (B / A)) = (A + B * x) / (A - B * x) := by
  unfold cayleyCoordinate
  have hscaled : 1 - x * (B / A) ≠ 0 := by
    intro h
    apply hden
    have hh : A - B * x = 0 := by
      field_simp at h
      simpa [mul_comm] using h
    exact hh
  field_simp

/-- If `A+B*x` and `A-B*x` are the two evaluations of the full power,
    feedback is exactly powering in Cayley coordinates. The coefficient
    evaluation identities are hypotheses, not an assumption about a backend. -/
theorem cayley_feedback_power {K : Type*} [Field K]
    (x A B : K) (E : ℕ) (hA : A ≠ 0) (hx : 1 - x ≠ 0)
    (hplus : A + B * x = (1 + x) ^ E)
    (hminus : A - B * x = (1 - x) ^ E) :
    cayleyCoordinate (x * (B / A)) = (cayleyCoordinate x) ^ E := by
  have hden : A - B * x ≠ 0 := by
    rw [hminus]
    exact pow_ne_zero E hx
  rw [cayley_ratio_identity x A B hA hden, hplus, hminus]
  exact (div_pow (1 + x) (1 - x) E).symm

/-- A finite sequence of admissible full-power feedback steps is one iterated
    power in Cayley coordinates. No probability or reachability is asserted. -/
theorem cayley_feedback_iterate {K : Type*} [Field K]
    (x A B : ℕ → K) (E : ℕ)
    (hA : ∀ i, A i ≠ 0) (hx : ∀ i, 1 - x i ≠ 0)
    (hplus : ∀ i, A i + B i * x i = (1 + x i) ^ E)
    (hminus : ∀ i, A i - B i * x i = (1 - x i) ^ E)
    (hstep : ∀ i, x (i + 1) = x i * (B i / A i)) (k : ℕ) :
    cayleyCoordinate (x k) = (cayleyCoordinate (x 0)) ^ (E ^ k) := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [hstep k, cayley_feedback_power (x k) (A k) (B k) E
        (hA k) (hx k) (hplus k) (hminus k), ih]
      rw [← pow_mul, pow_succ]

#print axioms feedback_square
#print axioms cayley_ratio_identity
#print axioms cayley_feedback_power
#print axioms cayley_feedback_iterate

end SemiprimeDiscussion
