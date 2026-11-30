import Mathlib.Analysis.Complex.Norm
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A finite complex inequality for the Mellin weight of t(1-t).
The comparison is derived from the strip hypotheses. Hadamard products,
zeta zeros, contour shifts, infinite sums and prime supply are not
assertions of this module. -/

/-- On the closed critical strip, the actual complex Mellin weight is
bounded by the positive real part of the resolvent at two. -/
theorem smoothed_zeta_weight_le_resolvent (s : ℂ)
    (hlo : 0 ≤ s.re) (hhi : s.re ≤ 1) :
    ‖1 / ((s + 1) * (s + 2))‖ ≤ ((2 - s)⁻¹).re := by
  let a : ℝ := 2 - s.re
  have ha : 1 ≤ a := by dsimp [a]; linarith
  have ha0 : 0 ≤ a := le_trans (by norm_num) ha
  have hsq1 : ‖s + 1‖ ^ 2 = (s.re + 1) ^ 2 + s.im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp [pow_two]
  have hsq2 : ‖s + 2‖ ^ 2 = (s.re + 2) ^ 2 + s.im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp [pow_two]
  have hsqd : ‖2 - s‖ ^ 2 = a ^ 2 + s.im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp [a, pow_two]
  have hx0 : 0 < ‖s + 1‖ := by
    have h := Complex.re_le_norm (s + 1)
    simp only [Complex.add_re, Complex.one_re] at h
    linarith
  have hy0 : 0 < ‖s + 2‖ := by
    have h := Complex.re_le_norm (s + 2)
    norm_num at h
    linarith
  have hz0 : 0 < ‖2 - s‖ := by
    have h := Complex.re_le_norm (2 - s)
    norm_num at h
    dsimp [a] at ha
    linarith
  have hfirst : 1 + s.im ^ 2 ≤ ‖s + 1‖ ^ 2 := by
    nlinarith [sq_nonneg s.re]
  have hasq : 1 ≤ a ^ 2 := by nlinarith
  have hscaled : ‖2 - s‖ ^ 2 ≤ (a * ‖s + 1‖) ^ 2 := by
    have hm := mul_le_mul_of_nonneg_left hfirst (sq_nonneg a)
    have ht := mul_nonneg (sub_nonneg.mpr hasq) (sq_nonneg s.im)
    nlinarith
  have hleft : ‖2 - s‖ ≤ a * ‖s + 1‖ := by
    have hp := mul_nonneg ha0 hx0.le
    nlinarith
  have hright : ‖2 - s‖ ≤ ‖s + 2‖ := by
    dsimp [a] at hsqd
    nlinarith
  have hprod : ‖2 - s‖ ^ 2 ≤ a * (‖s + 1‖ * ‖s + 2‖) := by
    calc
      ‖2 - s‖ ^ 2 = ‖2 - s‖ * ‖2 - s‖ := by ring
      _ ≤ (a * ‖s + 1‖) * ‖s + 2‖ :=
        mul_le_mul hleft hright hz0.le (mul_nonneg ha0 hx0.le)
      _ = a * (‖s + 1‖ * ‖s + 2‖) := by ring
  have hre : ((2 - s)⁻¹).re = a / ‖2 - s‖ ^ 2 := by
    rw [Complex.inv_re, Complex.normSq_eq_norm_sq]
    simp [a]
  have hnorm1 : ‖(1 : ℂ)‖ = 1 := by simpa using Complex.norm_natCast 1
  rw [hre, Complex.norm_div, hnorm1, Complex.norm_mul]
  apply (div_le_div_iff₀ (mul_pos hx0 hy0) (sq_pos_of_pos hz0)).mpr
  simpa only [one_mul] using hprod

/-- A finite indexed collection of points in the strip obeys the
summed comparison; multiplicities can be represented by repeated indices. -/
theorem smoothed_zeta_finite_weight_sum {ι : Type*} (S : Finset ι) (s : ι → ℂ)
    (hlo : ∀ i ∈ S, 0 ≤ (s i).re) (hhi : ∀ i ∈ S, (s i).re ≤ 1) :
    (∑ i ∈ S, ‖1 / ((s i + 1) * (s i + 2))‖) ≤
      ∑ i ∈ S, ((2 - s i)⁻¹).re := by
  exact Finset.sum_le_sum fun i hi =>
    smoothed_zeta_weight_le_resolvent (s i) (hlo i hi) (hhi i hi)

/-- The explicit numerical cutoff dominates the three displayed error
terms. Identifying these terms with analytic errors is an ordinary proof. -/
theorem smoothed_zeta_explicit_cutoff (Λ : ℝ) (hΛ : 1 ≤ Λ) :
    40 * Λ * (64 * Λ) ^ 62 + 64 * Λ ^ 2 * (64 * Λ) +
        64 * Λ * (64 * Λ) ^ 33 < (64 * Λ) ^ 64 / 12 := by
  let B : ℝ := 64 * Λ
  have hb64 : 64 ≤ B := by dsimp [B]; linarith
  have hb1 : 1 ≤ B := by linarith
  have hb0 : 0 ≤ B := by linarith
  have hbpos : 0 < B := by linarith
  have hb40 : 40 ≤ B := by linarith
  change 40 * Λ * B ^ 62 + 64 * Λ ^ 2 * B + 64 * Λ * B ^ 33 < B ^ 64 / 12
  have hfirst : 40 * Λ * B ^ 62 ≤ B ^ 64 / 64 := by
    calc
      40 * Λ * B ^ 62 = (40 * B ^ 62) * B / 64 := by dsimp [B]; ring
      _ ≤ (B * B ^ 62) * B / 64 :=
        div_le_div_of_nonneg_right
          (mul_le_mul_of_nonneg_right
            (mul_le_mul_of_nonneg_right hb40 (pow_nonneg hb0 62)) hb0) (by norm_num)
      _ = B ^ 64 / 64 := by ring
  have hsecond : 64 * Λ ^ 2 * B ≤ B ^ 64 / 64 := by
    calc
      64 * Λ ^ 2 * B = B ^ 3 / 64 := by dsimp [B]; ring
      _ ≤ B ^ 64 / 64 := div_le_div_of_nonneg_right
        (pow_le_pow_right₀ hb1 (by decide : 3 ≤ 64)) (by norm_num)
  have hb30 : 64 ≤ B ^ 30 := by
    calc
      64 ≤ B := hb64
      _ = B ^ 1 := by ring
      _ ≤ B ^ 30 := pow_le_pow_right₀ hb1 (by decide : 1 ≤ 30)
  have hthird : 64 * Λ * B ^ 33 ≤ B ^ 64 / 64 := by
    calc
      64 * Λ * B ^ 33 = B ^ 34 := by dsimp [B]; ring
      _ ≤ B ^ 64 / 64 := by
        apply (le_div_iff₀ (by norm_num : (0 : ℝ) < 64)).mpr
        calc
          B ^ 34 * 64 = 64 * B ^ 34 := by ring
          _ ≤ B ^ 30 * B ^ 34 :=
            mul_le_mul_of_nonneg_right hb30 (pow_nonneg hb0 34)
          _ = B ^ 64 := by ring
  have hpow : 0 < B ^ 64 := pow_pos hbpos _
  linarith

#print axioms smoothed_zeta_weight_le_resolvent
#print axioms smoothed_zeta_finite_weight_sum
#print axioms smoothed_zeta_explicit_cutoff

end SemiprimeDiscussion
