import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact finite comparisons for the supplied kappa=12004 ledger.
The child-scale parameters are characterized by polynomial equations.
Arithmetic source estimates, real-power identities, complete recursion
and expected-work bounds remain ordinary mathematics. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The actual direct-work and two child-work comparisons. -/
def retunedShapeLedgerFits (theta lambda C : K) : Prop :=
  73484 < C ∧ 24120 + theta * C < C ∧ 73282 + lambda * C < C

/-- Exact cube comparisons bound both supplied child-scale parameters.
The second bound retains the actual equation 3922 * lambda^3 = 1. -/
theorem retuned_shape_cube_brackets (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (_hlambda : 0 ≤ lambda) (hlambda_cube : 3922 * lambda ^ 3 = 1) :
    (92797 / 116917 < theta ∧ theta < 92798 / 116918) ∧
      lambda < 1 / 15 := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · by_contra h
    have hle : theta ≤ 92797 / 116917 := le_of_not_gt h
    have hp := pow_le_pow_left₀ htheta hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : (92798 / 116918 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 92798 / 116918) hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : (1 / 15 : K) ≤ lambda := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 1 / 15) hle 3
    norm_num at hp
    nlinarith [hlambda_cube]

/-- All three actual ledger inequalities hold for a natural comparison
constant precisely from 116918 onward. No desired fit is a premise. -/
theorem retuned_shape_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 3922 * lambda ^ 3 = 1)
    (C : ℕ) :
    retunedShapeLedgerFits theta lambda (C : K) ↔ 116918 ≤ C := by
  obtain ⟨⟨hlo, hhi⟩, hlam⟩ :=
    retuned_shape_cube_brackets theta lambda htheta htheta_cube hlambda hlambda_cube
  have htheta_one : theta < 1 :=
    hhi.trans (by norm_num : (92798 / 116918 : K) < 1)
  have hpos : 0 ≤ 1 - theta := le_of_lt (sub_pos.mpr htheta_one)
  have hupper : 24120 + theta * 116918 < (116918 : K) := by
    linarith
  have hlower : (116917 : K) < 24120 + theta * 116917 := by
    linarith
  constructor
  · rintro ⟨hzero, hone, htwo⟩
    by_contra h
    have hC : C ≤ 116917 := by omega
    have hcast : (C : K) ≤ 116917 := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    nlinarith
  · intro hC
    have hcast : (116918 : K) ≤ (C : K) := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    have hCpos : (0 : K) < (C : K) := by linarith
    have hlamC := mul_lt_mul_of_pos_right hlam hCpos
    refine ⟨?_, ?_, ?_⟩
    · linarith
    · nlinarith
    · linarith

end OrderedField

#print axioms retuned_shape_cube_brackets
#print axioms retuned_shape_ledger_integer_iff

end SemiprimeDiscussion
