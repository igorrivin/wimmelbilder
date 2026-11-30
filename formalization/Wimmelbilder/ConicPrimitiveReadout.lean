import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual denominator readout from a primitive integral conic point.
No squarefreeness, factorization, or supplied proper-factor conclusion is
assumed. Acquiring the point and a class half remain separate operations. -/

private theorem conic_not_both_full_divisibility
    (N : ℕ) (hN : 1 < N) (A B C m x y z u : ℤ)
    (hA : IsCoprime A (N : ℤ)) (hm : IsCoprime m (N : ℤ))
    (hxy : IsCoprime x y) (hu : u = A * x + B * y)
    (hq : u ^ 2 + (m * (N : ℤ)) * y ^ 2 = C * z ^ 2)
    (hzN : (N : ℤ) ∣ z) (huN : (N : ℤ) ∣ u) : False := by
  have hN0 : (N : ℤ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
  obtain ⟨z₀, hz₀⟩ := hzN
  obtain ⟨u₀, hu₀⟩ := huN
  have hid : (N : ℤ) *
      (m * y ^ 2 - (N : ℤ) * (C * z₀ ^ 2 - u₀ ^ 2)) = 0 := by
    rw [hz₀, hu₀] at hq
    linear_combination hq
  have hmy : (N : ℤ) ∣ m * y ^ 2 := by
    refine ⟨C * z₀ ^ 2 - u₀ ^ 2, ?_⟩
    exact sub_eq_zero.mp ((mul_eq_zero.mp hid).resolve_left hN0)
  have hy2 : (N : ℤ) ∣ y ^ 2 := hm.symm.dvd_of_dvd_mul_left hmy
  obtain ⟨p, hp, hpN⟩ := Nat.exists_prime_and_dvd (show N ≠ 1 by omega)
  have hpN' : (p : ℤ) ∣ (N : ℤ) := Int.natCast_dvd_natCast.mpr hpN
  have hpy : (p : ℤ) ∣ y := by
    apply Int.natCast_dvd.mpr
    apply hp.dvd_of_dvd_pow (n := 2)
    simpa only [Int.natAbs_pow] using Int.natCast_dvd.mp (hpN'.trans hy2)
  have hpu : (p : ℤ) ∣ u := hpN'.trans ⟨u₀, hu₀⟩
  have hpAx : (p : ℤ) ∣ A * x := by
    have hh := dvd_sub hpu (dvd_mul_of_dvd_right hpy B)
    simpa only [hu, add_sub_cancel_right] using hh
  have hpx : (p : ℤ) ∣ x :=
    (hA.symm.of_isCoprime_of_dvd_left hpN').dvd_of_dvd_mul_left hpAx
  obtain ⟨v, w, hvw⟩ := hxy
  have hp1 : (p : ℤ) ∣ 1 := by
    rw [← hvw]
    exact dvd_add (dvd_mul_of_dvd_right hpx v) (dvd_mul_of_dvd_right hpy w)
  exact hp.not_dvd_one (Int.natCast_dvd_natCast.mp hp1)

/-- The actual two gcds produce either a unit denominator or a proper factor,
for arbitrary positive moduli, including nonsquarefree ones. -/
theorem conic_primitive_gcd_trichotomy
    (N : ℕ) (hN : 1 < N) (A B C m x y z u : ℤ)
    (hA : IsCoprime A (N : ℤ)) (hm : IsCoprime m (N : ℤ))
    (hxy : IsCoprime x y) (hu : u = A * x + B * y)
    (hq : u ^ 2 + (m * (N : ℤ)) * y ^ 2 = C * z ^ 2) :
    Int.gcd z (N : ℤ) = 1 ∨
      (1 < Int.gcd z (N : ℤ) ∧ Int.gcd z (N : ℤ) < N) ∨
      (1 < Int.gcd u (N : ℤ) ∧ Int.gcd u (N : ℤ) < N) := by
  have hN0 : (N : ℤ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
  have hzpos := Int.gcd_pos_of_ne_zero_right z hN0
  have hzle : Int.gcd z (N : ℤ) ≤ N := by
    simpa only [Int.natAbs_natCast] using Int.gcd_le_natAbs_right z hN0
  by_cases hz1 : Int.gcd z (N : ℤ) = 1
  · exact Or.inl hz1
  by_cases hzlt : Int.gcd z (N : ℤ) < N
  · exact Or.inr (Or.inl ⟨by omega, hzlt⟩)
  have hzfull : Int.gcd z (N : ℤ) = N := by omega
  have hzN : (N : ℤ) ∣ z := by
    simpa only [hzfull] using Int.gcd_dvd_left z (N : ℤ)
  have hu2 : (N : ℤ) ∣ u ^ 2 := by
    have hz2 : (N : ℤ) ∣ C * z ^ 2 :=
      dvd_mul_of_dvd_right (dvd_pow hzN (by decide : (2 : ℕ) ≠ 0)) C
    have hmy : (N : ℤ) ∣ (m * (N : ℤ)) * y ^ 2 := by
      exact dvd_mul_of_dvd_left (dvd_mul_left (N : ℤ) m) _
    have hh := dvd_sub hz2 hmy
    simpa only [← hq, add_sub_cancel_right] using hh
  have hunot1 : Int.gcd u (N : ℤ) ≠ 1 := by
    intro hu1
    have hc := (Int.isCoprime_iff_gcd_eq_one.mpr hu1).symm.pow_right (n := 2)
    obtain ⟨v, w, hvw⟩ := hc
    have hdiv : (N : ℤ) ∣ 1 := by
      rw [← hvw]
      exact dvd_add (dvd_mul_left (N : ℤ) v) (dvd_mul_of_dvd_right hu2 w)
    have hh := Nat.le_of_dvd Nat.one_pos (Int.natCast_dvd_natCast.mp hdiv)
    omega
  have hupos := Int.gcd_pos_of_ne_zero_right u hN0
  have hule : Int.gcd u (N : ℤ) ≤ N := by
    simpa only [Int.natAbs_natCast] using Int.gcd_le_natAbs_right u hN0
  have hunotfull : Int.gcd u (N : ℤ) ≠ N := by
    intro hfull
    have huN : (N : ℤ) ∣ u := by
      simpa only [hfull] using Int.gcd_dvd_left u (N : ℤ)
    exact conic_not_both_full_divisibility N hN A B C m x y z u
      hA hm hxy hu hq hzN huN
  exact Or.inr (Or.inr ⟨by omega, by omega⟩)

/-- An inverse of the denominator in the actual residue ring specializes the
literal conic equation to the public square root. -/
theorem conic_primitive_inverse_root
    (N : ℕ) (C m y z u : ℤ)
    (hq : u ^ 2 + (m * (N : ℤ)) * y ^ 2 = C * z ^ 2)
    (zinv : ZMod N) (hinv : (z : ZMod N) * zinv = 1) :
    ((u : ZMod N) * zinv) ^ 2 = (C : ZMod N) := by
  have hcast := congrArg (fun t : ℤ => (t : ZMod N)) hq
  have heq : (u : ZMod N) ^ 2 = (C : ZMod N) * (z : ZMod N) ^ 2 := by
    simpa using hcast
  calc
    ((u : ZMod N) * zinv) ^ 2 = (u : ZMod N) ^ 2 * zinv ^ 2 := mul_pow _ _ _
    _ = (C : ZMod N) * ((z : ZMod N) * zinv) ^ 2 := by rw [heq]; ring
    _ = (C : ZMod N) := by rw [hinv]; ring

#print axioms conic_primitive_gcd_trichotomy
#print axioms conic_primitive_inverse_root

end SemiprimeDiscussion
