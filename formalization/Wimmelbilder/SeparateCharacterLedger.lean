import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite comparisons for the proposed separate-character ledger.
These statements certify its supplied constants and child equations.
The character estimates, source construction, recursion and expected
work are separate ordinary mathematical arguments. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The rational character cutoff at exponent 8/3 has precisely this
integer threshold among the supplied geometrically admissible parameters. -/
theorem separate_character_cutoff_iff (kappa : ℕ) (hkappa : 7 ≤ kappa) :
    (12 : K) / ((kappa : K) - 7 / 2) < 1 / 375 ↔ 4504 ≤ kappa := by
  have hk : (7 : K) ≤ (kappa : K) := by exact_mod_cast hkappa
  have hden : (0 : K) < (kappa : K) - 7 / 2 := by linarith
  rw [div_lt_iff₀ hden]
  constructor
  · intro h
    by_contra hn
    have hnat : kappa ≤ 4503 := by omega
    have hcast : (kappa : K) ≤ 4503 := by exact_mod_cast hnat
    linarith
  · intro h
    have hcast : (4504 : K) ≤ (kappa : K) := by exact_mod_cast h
    linarith

/-- The direct work and the two charged recursive-child comparisons. -/
def separateCharacterLedgerFits (theta lambda C : K) : Prop :=
  33914 < C ∧ 9120 + theta * C < C ∧ 33712 + lambda * C < C

/-- Exact rational brackets for both child-scale parameters. -/
theorem separate_character_cube_brackets (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    (35087 / 44207 < theta ∧ theta < 35088 / 44208) ∧
      lambda < 1 / 11 := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · by_contra h
    have hle : theta ≤ 35087 / 44207 := le_of_not_gt h
    have hp := pow_le_pow_left₀ htheta hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : (35088 / 44208 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 35088 / 44208) hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : (1 / 11 : K) ≤ lambda := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 1 / 11) hle 3
    norm_num at hp
    nlinarith [hlambda_cube]

/-- All three supplied ledger comparisons hold for natural C exactly
from 44208 onward; no ledger fit is assumed. -/
theorem separate_character_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda_cube : 1471 * lambda ^ 3 = 1) (C : ℕ) :
    separateCharacterLedgerFits theta lambda (C : K) ↔ 44208 ≤ C := by
  obtain ⟨⟨hlo, hhi⟩, hlam⟩ :=
    separate_character_cube_brackets theta lambda htheta htheta_cube hlambda_cube
  have htheta_one : theta < 1 :=
    hhi.trans (by norm_num : (35088 / 44208 : K) < 1)
  have hpos : 0 ≤ 1 - theta := le_of_lt (sub_pos.mpr htheta_one)
  have hupper : 9120 + theta * 44208 < (44208 : K) := by
    linarith
  have hlower : (44207 : K) < 9120 + theta * 44207 := by
    linarith
  constructor
  · rintro ⟨hzero, hone, htwo⟩
    by_contra h
    have hC : C ≤ 44207 := by omega
    have hcast : (C : K) ≤ 44207 := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    nlinarith
  · intro hC
    have hcast : (44208 : K) ≤ (C : K) := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    have hCpos : (0 : K) < (C : K) := by linarith
    have hlamC := mul_lt_mul_of_pos_right hlam hCpos
    refine ⟨?_, ?_, ?_⟩
    · linarith
    · nlinarith
    · linarith

end OrderedField

#print axioms separate_character_cutoff_iff
#print axioms separate_character_cube_brackets
#print axioms separate_character_ledger_integer_iff

end SemiprimeDiscussion
