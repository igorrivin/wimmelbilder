import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The exact integer denominator makes a strict reciprocal-denominator
gap rigid. The field can be the real field used by the analytic estimate. -/
theorem square_selector_denominator_gap (B z q : ℤ) (hB : 0 < B)
    (hgap : |(z : K) - (q : K) / (B : K)| < 1 / (B : K)) :
    B * z = q := by
  have hBK : (0 : K) < (B : K) := by exact_mod_cast hB
  have hB0 : (B : K) ≠ 0 := ne_of_gt hBK
  have he : (z : K) - (q : K) / (B : K) =
      ((B * z - q : ℤ) : K) / (B : K) := by
    push_cast
    field_simp
  rw [he, abs_div, abs_of_pos hBK] at hgap
  have hsmall : |((B * z - q : ℤ) : K)| < 1 :=
    (div_lt_div_iff_of_pos_right hBK).mp hgap
  by_contra hne
  have hn : B * z - q ≠ 0 := sub_ne_zero.mpr hne
  have hlarge : (1 : K) ≤ |((B * z - q : ℤ) : K)| := by
    exact_mod_cast Int.one_le_abs hn
  exact (not_lt_of_ge hlarge) hsmall

end OrderedField

/-- The actual integer residual; Q is the denominator-cleared polynomial. -/
noncomputable def squareSelectorResidual (B : ℤ) (P Q : ℤ[X]) : ℤ[X] :=
  C (B ^ 2) * P - Q ^ 2

/-- An actual square value and the strict analytic gap force both the
literal residual equation and the integer-divisibility filter. -/
theorem square_selector_residual_eval
    {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (B x z : ℤ) (P Q : ℤ[X]) (hB : 0 < B)
    (hsquare : P.eval x = z ^ 2)
    (hgap : |(z : K) - ((Q.eval x : ℤ) : K) / (B : K)| < 1 / (B : K)) :
    (squareSelectorResidual B P Q).eval x = 0 ∧ B ∣ Q.eval x := by
  have he := square_selector_denominator_gap B z (Q.eval x) hB hgap
  constructor
  · simp only [squareSelectorResidual, eval_sub, eval_mul, eval_C, eval_pow]
    rw [hsquare, ← he]
    ring
  · exact ⟨z, he.symm⟩

private theorem square_selector_short_difference (a m : ℤ)
    (hlo : -m < a) (hhi : a < m) (hdiv : m ∣ a) : a = 0 := by
  by_cases ha : 0 ≤ a
  · exact Int.eq_zero_of_dvd_of_nonneg_of_lt ha hhi hdiv
  · have hna : 0 ≤ -a := by linarith
    have hnm : -a < m := by linarith
    have hn := Int.eq_zero_of_dvd_of_nonneg_of_lt hna hnm (dvd_neg.mpr hdiv)
    linarith

/-- A progression with step strictly above T has at most one positive
integer in the strict low window x < T. -/
theorem square_selector_progression_window_unique (m T r x y : ℤ)
    (hm : T < m) (hx0 : 0 < x) (hy0 : 0 < y)
    (hxT : x < T) (hyT : y < T)
    (hx : m ∣ x - r) (hy : m ∣ y - r) : x = y := by
  have hd : m ∣ x - y := by
    convert dvd_sub hx hy using 1; ring
  have he := square_selector_short_difference (x - y) m
    (by linarith) (by linarith) hd
  linarith

/-- The least positive representative 0 < r <= m is the actual only
possible low candidate. This includes the residue-zero case r = m. -/
theorem square_selector_low_candidate (m T r x : ℤ)
    (hm : T < m) (hr0 : 0 < r) (hrm : r ≤ m)
    (hx0 : 0 < x) (hxT : x < T) (hx : m ∣ x - r) : x = r := by
  have he := square_selector_short_difference (x - r) m
    (by linarith) (by linarith) hx
  linarith

/-- Every actual positive square point in the progression is either its
single low candidate or a root of the explicit integer residual passing
the denominator filter. The analytic premise is only a gap at genuine
nonnegative square witnesses in the high range, not a coverage oracle. -/
theorem square_selector_candidate_coverage
    {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (B m T r : ℤ) (P Q : ℤ[X]) (hB : 0 < B)
    (hm : T < m) (hr0 : 0 < r) (hrm : r ≤ m)
    (hgap : ∀ x z : ℤ, T ≤ x → 0 ≤ z → P.eval x = z ^ 2 →
      |(z : K) - ((Q.eval x : ℤ) : K) / (B : K)| < 1 / (B : K))
    (x : ℤ) (hx0 : 0 < x) (hx : m ∣ x - r)
    (hsquare : ∃ z : ℤ, 0 ≤ z ∧ P.eval x = z ^ 2) :
    x = r ∨ ((squareSelectorResidual B P Q).eval x = 0 ∧ B ∣ Q.eval x) := by
  by_cases hlow : x < T
  · exact Or.inl (square_selector_low_candidate m T r x hm hr0 hrm hx0 hlow hx)
  · obtain ⟨z, hz, hsq⟩ := hsquare
    exact Or.inr (square_selector_residual_eval B x z P Q hB hsq
      (hgap x z (le_of_not_gt hlow) hz hsq))

#print axioms square_selector_denominator_gap
#print axioms square_selector_residual_eval
#print axioms square_selector_progression_window_unique
#print axioms square_selector_low_candidate
#print axioms square_selector_candidate_coverage

end SemiprimeDiscussion
