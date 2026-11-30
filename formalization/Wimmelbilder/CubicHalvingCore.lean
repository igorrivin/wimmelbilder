import Wimmelbilder.GcdFreeSquareClasses
import Mathlib.Algebra.GCDMonoid.Basic
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-!
Finite arithmetic of the integral halving quartic.  The cube decomposition below
is derived from the actual gcd of the coefficient and the slope.  No elliptic
curve, sampling, or probability assertion is made here.
-/

namespace SemiprimeDiscussion

/-- Dividing the literal quartic by the square of a common divisor. -/
theorem cubic_halving_normalized_identity
    (a b c e s g A S : ℤ) (hg : g ≠ 0)
    (ha : a = g * A) (hs : s = g * S)
    (hq : s ^ 4 - 2 * a * c * s ^ 2 - 8 * a * b * s + a ^ 2 * e ^ 2 = 0) :
    g ^ 2 * S ^ 4 = A * (2 * g * c * S ^ 2 + 8 * b * S - A * e ^ 2) := by
  have hz : g ^ 2 *
      (g ^ 2 * S ^ 4 - A * (2 * g * c * S ^ 2 + 8 * b * S - A * e ^ 2)) = 0 := by
    rw [ha, hs] at hq
    linear_combination hq
  have hz' := (mul_eq_zero.mp hz).resolve_left (pow_ne_zero 2 hg)
  exact sub_eq_zero.mp hz'

private theorem coprime_nilpotent_perturbation
    (A g U V W : ℤ) (hdiv : A ∣ g ^ 2) (hAU : IsCoprime A U) :
    IsCoprime A (U + g * V - A * W) := by
  obtain ⟨t, ht⟩ := hdiv
  obtain ⟨p, q, hpq⟩ := hAU
  refine ⟨p ^ 2 * A + 2 * p * q * U +
    q ^ 2 * (t * V ^ 2 - 2 * g * V * W + A * W ^ 2),
    q ^ 2 * (U - g * V + A * W), ?_⟩
  calc
    _ = (p * A + q * U) ^ 2 + q ^ 2 * V ^ 2 * (A * t - g ^ 2) := by ring
    _ = 1 := by rw [← ht, sub_self, hpq]; ring

/-- The normalized factor is coprime to `A`; this conclusion is not supplied
as a premise.  Oddness rules out the only extra prime in the coefficient `8`. -/
theorem cubic_halving_normalized_coprime
    (a b c e g A S : ℤ) (ha : A ∣ a) (hao : Odd a)
    (hab : Int.gcd a b = 1) (hAS : Int.gcd A S = 1)
    (hid : g ^ 2 * S ^ 4 = A * (2 * g * c * S ^ 2 + 8 * b * S - A * e ^ 2)) :
    A ∣ g ^ 2 ∧ IsCoprime A (2 * g * c * S ^ 2 + 8 * b * S - A * e ^ 2) := by
  have hcop : IsCoprime A S := Int.isCoprime_iff_gcd_eq_one.mpr hAS
  have hdiv : A ∣ g ^ 2 := (hcop.pow_right (n := 4)).dvd_of_dvd_mul_right
    ⟨_, hid⟩
  have htwo : IsCoprime A (2 : ℤ) :=
    hao.isCoprime_two.of_isCoprime_of_dvd_left ha
  have height : IsCoprime A (8 : ℤ) := by
    simpa using htwo.pow_right (n := 3)
  have hb : IsCoprime A b :=
    (Int.isCoprime_iff_gcd_eq_one.mpr hab).of_isCoprime_of_dvd_left ha
  have hU : IsCoprime A (8 * b * S) := (height.mul_right hb).mul_right hcop
  refine ⟨hdiv, ?_⟩
  convert coprime_nilpotent_perturbation A g (8 * b * S) (2 * c * S ^ 2)
    (e ^ 2) hdiv hU using 1; ring

private theorem positive_coprime_square_factor
    (A D z : ℤ) (ha : 0 < A) (hc : IsCoprime A D) (he : A * D = z ^ 2) :
    ∃ r : ℤ, 0 < r ∧ A = r ^ 2 := by
  have hnat : Nat.gcd A.natAbs D.natAbs = 1 :=
    Int.isCoprime_iff_gcd_eq_one.mp hc
  have hu : IsUnit (GCDMonoid.gcd A.natAbs D.natAbs) := by
    change IsUnit (Nat.gcd A.natAbs D.natAbs)
    rw [hnat]
    exact isUnit_one
  have he' : A.natAbs * D.natAbs = z.natAbs ^ 2 := by
    simpa only [Int.natAbs_mul, Int.natAbs_pow] using congrArg Int.natAbs he
  obtain ⟨r, hr⟩ := exists_eq_pow_of_mul_eq_pow hu he'
  have hr' : A = (r : ℤ) ^ 2 := by
    have hh := congrArg (fun n : ℕ => (n : ℤ)) hr
    simpa only [Int.natCast_natAbs, abs_of_pos ha, Nat.cast_pow] using hh
  refine ⟨r, ?_, hr'⟩
  have hn : r ≠ 0 := by intro h; simp [h] at hr'; omega
  exact_mod_cast Nat.pos_of_ne_zero hn

/-- The actual gcd recovers a positive cube core, without factoring `a` and
without assuming that `a / gcd(a,s)` is a square. -/
theorem cubic_halving_gcd_cube_core
    (a b c e s : ℤ) (ha : 0 < a) (hao : Odd a)
    (hab : Int.gcd a b = 1) (hs : s ≠ 0)
    (hq : s ^ 4 - 2 * a * c * s ^ 2 - 8 * a * b * s + a ^ 2 * e ^ 2 = 0) :
    ∃ u r : ℤ, 0 < u ∧ 0 < r ∧ a = u * r ^ 3 ∧
      u * r = (Int.gcd a s : ℤ) ∧ u * r ∣ s ∧
      a / (Int.gcd a s : ℤ) = r ^ 2 := by
  have hgn : 0 < Int.gcd a s := by
    apply Nat.pos_of_ne_zero
    intro hz
    exact hs (Int.gcd_eq_zero_iff.mp hz).2
  have hg : (0 : ℤ) < Int.gcd a s := by exact_mod_cast hgn
  obtain ⟨A, S, hAS, haA, hsS⟩ := Int.exists_gcd_one hgn
  have hA : 0 < A := by nlinarith [haA]
  have hid := cubic_halving_normalized_identity a b c e s (Int.gcd a s) A S
    (ne_of_gt hg) (by simpa [mul_comm] using haA) (by simpa [mul_comm] using hsS) hq
  obtain ⟨hdiv, hcop⟩ := cubic_halving_normalized_coprime a b c e
    (Int.gcd a s) A S ⟨_, haA⟩ hao hab hAS hid
  obtain ⟨r, hr, hAr⟩ := positive_coprime_square_factor A
    (2 * (Int.gcd a s : ℤ) * c * S ^ 2 + 8 * b * S - A * e ^ 2)
    ((Int.gcd a s : ℤ) * S ^ 2) hA hcop (by rw [← hid]; ring)
  have hrg : r ∣ (Int.gcd a s : ℤ) := by
    apply (Int.pow_dvd_pow_iff (by decide : (2 : ℕ) ≠ 0)).mp
    simpa only [hAr] using hdiv
  obtain ⟨u, hu⟩ := hrg
  have hup : 0 < u := by nlinarith [hu]
  refine ⟨u, r, hup, hr, ?_, ?_, ?_, ?_⟩
  · rw [haA, hAr, hu]; ring
  · simpa [mul_comm] using hu.symm
  · refine ⟨S, ?_⟩
    rw [hsS, hu]; ring
  · calc
      a / (Int.gcd a s : ℤ) = (A * (Int.gcd a s : ℤ)) / (Int.gcd a s : ℤ) :=
        congrArg (fun z : ℤ => z / (Int.gcd a s : ℤ)) haA
      _ = A := Int.mul_ediv_cancel A (ne_of_gt hg)
      _ = r ^ 2 := hAr

/-- The slope bound contracts the recovered residual coefficient by positive
cancellation.  It makes no claim about how often a quartic has an integer root. -/
theorem cubic_halving_cube_core_size
    (a b u r s : ℤ) (hu : 0 < u) (hr : 0 < r)
    (ha : a = u * r ^ 3) (hs : u * r ≤ |s|)
    (hc : |s| ^ 3 ≤ 16 * a * b) : u ^ 2 ≤ 16 * b := by
  have hpow : (u * r) ^ 3 ≤ |s| ^ 3 :=
    pow_le_pow_left₀ (le_of_lt (mul_pos hu hr)) hs 3
  have hap : 0 < a := by rw [ha]; exact mul_pos hu (pow_pos hr 3)
  have hm : u ^ 2 * a ≤ 16 * a * b := by
    calc
      u ^ 2 * a = (u * r) ^ 3 := by rw [ha]; ring
      _ ≤ |s| ^ 3 := hpow
      _ ≤ 16 * a * b := hc
  nlinarith

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.cubic_halving_normalized_identity
#print axioms SemiprimeDiscussion.cubic_halving_normalized_coprime
#print axioms SemiprimeDiscussion.cubic_halving_gcd_cube_core
#print axioms SemiprimeDiscussion.cubic_halving_cube_core_size
