import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

local instance : NoZeroDivisors (ZMod 2) where
  eq_zero_or_eq_zero_of_mul_eq_zero := by
    exact (by decide : ∀ {a b : ZMod 2}, a * b = 0 → a = 0 ∨ b = 0)

section RingIdentities
variable {R : Type*} [CommRing R]

/-- The literal defect of the chosen square lift; 2d=c(c-1) avoids division by two. -/
theorem mixed_unit_lift_defect (c d x : R) (hd : 2 * d = c * (c - 1)) :
    (1 + c * x ^ 2) - (1 + c * x) ^ 2 =
      -2 * (c * x + d * x ^ 2) := by
  calc
    _ = -2 * c * x - (c * (c - 1)) * x ^ 2 := by ring
    _ = _ := by rw [← hd]; ring

/-- Two lifts differing by twice an element have squares differing by a multiple of four. -/
theorem mixed_square_lift_difference (x y : R) :
    (x + 2 * y) ^ 2 - x ^ 2 = 4 * (x * y + y ^ 2) := by
  ring

/-- The three actual normalized defects add modulo four. -/
theorem mixed_three_defect_product (a b c : R) :
    (1 + 2 * a) * (1 + 2 * b) * (1 + 2 * c) - 1 =
      2 * (a + b + c) + 4 * (a * b + a * c + b * c + 2 * a * b * c) := by
  ring

end RingIdentities

section CharacteristicTwo
variable {R : Type*} [CommRing R] [CharP R 2]

/-- Clearing the actual unit denominators gives the three concrete numerators. -/
theorem mixed_defect_denominator_clearing (x y z : R)
    (hy : x * y = 1) (hz : (x + 1) * z = 1) :
    x ^ 2 * (x + 1) ^ 2 * (x * z ^ 2) = x ^ 3 ∧
    x ^ 2 * (x + 1) ^ 2 * y ^ 2 = x ^ 2 + 1 ∧
    x ^ 2 * (x + 1) ^ 2 * z = x ^ 3 + x ^ 2 := by
  constructor
  · calc
      _ = x ^ 3 * ((x + 1) * z) ^ 2 := by ring
      _ = _ := by rw [hz]; ring
  constructor
  · calc
      _ = (x * y) ^ 2 * (x + 1) ^ 2 := by ring
      _ = _ := by rw [hy, CharTwo.add_sq]; ring
  · calc
      _ = x ^ 2 * (x + 1) * ((x + 1) * z) := by ring
      _ = _ := by rw [hz]; ring

end CharacteristicTwo

/-- The cleared numerator of a combination of the residue classes 1,2,3 modulo four. -/
noncomputable def mixedDefectNumerator (a b c : ZMod 2) : (ZMod 2)[X] :=
  C a * X ^ 3 + C b * (X ^ 2 + 1) + C c * (X ^ 3 + X ^ 2)

theorem mixed_defect_numerator_normal_form (a b c : ZMod 2) :
    mixedDefectNumerator a b c =
      C (a + c) * X ^ 3 + C (b + c) * X ^ 2 + C b := by
  simp only [mixedDefectNumerator, map_add]
  ring

/-- These are actual coefficients, not a supplied abstract independence premise. -/
theorem mixed_defect_numerator_coefficients (a b c : ZMod 2) :
    (mixedDefectNumerator a b c).coeff 0 = b ∧
    (mixedDefectNumerator a b c).coeff 2 = b + c ∧
    (mixedDefectNumerator a b c).coeff 3 = a + c := by
  rw [mixed_defect_numerator_normal_form]
  simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul_X_pow, Polynomial.coeff_C]
  simp

theorem mixed_defect_numerator_zero_iff (a b c : ZMod 2) :
    mixedDefectNumerator a b c = 0 ↔ a = 0 ∧ b = 0 ∧ c = 0 := by
  constructor
  · intro h
    obtain ⟨h0, h2, h3⟩ := mixed_defect_numerator_coefficients a b c
    rw [h] at h0 h2 h3
    have hb : b = 0 := by simpa using h0.symm
    have hc : c = 0 := by simpa [hb] using h2.symm
    have ha : a = 0 := by simpa [hc] using h3.symm
    exact ⟨ha, hb, hc⟩
  · rintro ⟨rfl, rfl, rfl⟩
    simp [mixedDefectNumerator]

theorem mixed_defect_numerator_degree (a b c : ZMod 2) :
    (mixedDefectNumerator a b c).natDegree ≤ 3 := by
  rw [mixed_defect_numerator_normal_form]
  apply Polynomial.natDegree_add_le_of_degree_le
  · apply Polynomial.natDegree_add_le_of_degree_le
    · exact Polynomial.natDegree_C_mul_X_pow_le (a + c) 3
    · exact (Polynomial.natDegree_C_mul_X_pow_le (b + c) 2).trans (by decide)
  · simp

/-- This is the actual reduction when the three c_i have residues 1,2,3 modulo four. -/
noncomputable def mixedOddResidueSeptic : (ZMod 2)[X] := X ^ 7 + X ^ 3 + 1

theorem mixed_odd_residue_septic_expansion :
    (X : (ZMod 2)[X]) * ((X ^ 2 + 1) * X ^ 2 * (X ^ 2 + 1)) + 1 =
      mixedOddResidueSeptic := by
  have htwo : (2 : (ZMod 2)[X]) = 0 := CharTwo.two_eq_zero
  calc
    _ = X ^ 7 + 2 * X ^ 5 + X ^ 3 + 1 := by ring
    _ = _ := by rw [htwo]; simp [mixedOddResidueSeptic]

/-- No nonzero defect combination vanishes in the actual degree-seven quotient. -/
theorem mixed_septic_defect_divisibility_iff (a b c : ZMod 2) :
    mixedOddResidueSeptic ∣ mixedDefectNumerator a b c ↔
      a = 0 ∧ b = 0 ∧ c = 0 := by
  constructor
  · intro hd
    have hzero : mixedDefectNumerator a b c = 0 := by
      by_contra hn
      have hlarge : 7 ≤ mixedOddResidueSeptic.natDegree :=
        Polynomial.le_natDegree_of_ne_zero
          (by simp [mixedOddResidueSeptic, Polynomial.coeff_one])
      have hle := Polynomial.natDegree_le_of_dvd hd hn
      have hsmall := mixed_defect_numerator_degree a b c
      omega
    exact (mixed_defect_numerator_zero_iff a b c).mp hzero
  · rintro ⟨rfl, rfl, rfl⟩
    simp [mixedDefectNumerator]

#print axioms mixed_unit_lift_defect
#print axioms mixed_square_lift_difference
#print axioms mixed_three_defect_product
#print axioms mixed_defect_denominator_clearing
#print axioms mixed_defect_numerator_normal_form
#print axioms mixed_defect_numerator_coefficients
#print axioms mixed_defect_numerator_zero_iff
#print axioms mixed_defect_numerator_degree
#print axioms mixed_odd_residue_septic_expansion
#print axioms mixed_septic_defect_divisibility_iff

end SemiprimeDiscussion
