import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact finite comparisons for the supplied broad-band ledger. The
arithmetic source, child-size asymptotics and complete expected-work
recursion are separate ordinary mathematical arguments. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def broadBandLedgerFits (theta lambda C : K) : Prop :=
  83726 / 3 < C ∧ 9344 / 3 + theta * C < C ∧
    83120 / 3 + lambda * C < C

def broadBandFieldThreshold (lambda : K) : K :=
  (83120 / 3) / (1 - lambda)

private theorem broad_band_boundary_polynomial :
    (1471 : ℤ) * (3 * 30377 - 83120) ^ 3 - (3 * 30377) ^ 3 =
      -567094459190 ∧
    (1471 : ℤ) * (3 * 30378 - 83120) ^ 3 - (3 * 30378) ^ 3 =
      208105226320 := by
  norm_num

/-- Cube monotonicity gives rational bounds for the actual child parameters. -/
theorem broad_band_cube_brackets (theta lambda : K)
    (_htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    theta < 4 / 5 ∧ 8011 / 91131 < lambda ∧ lambda < 8014 / 91134 := by
  refine ⟨?_, ?_, ?_⟩
  · by_contra h
    have hle : (4 / 5 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀ (by norm_num : (0 : K) ≤ 4 / 5) hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : lambda ≤ 8011 / 91131 := le_of_not_gt h
    have hp := pow_le_pow_left₀ hlambda hle 3
    norm_num at hp
    nlinarith [hlambda_cube]
  · by_contra h
    have hle : (8014 / 91134 : K) ≤ lambda := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 8014 / 91134) hle 3
    norm_num at hp
    nlinarith [hlambda_cube]

/-- The field-child threshold lies strictly between the two stated integers
and strictly dominates both other supplied ledger thresholds. -/
theorem broad_band_field_threshold (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    30377 < broadBandFieldThreshold lambda ∧
    broadBandFieldThreshold lambda < 30378 ∧
    83726 / 3 < broadBandFieldThreshold lambda ∧
    (9344 / 3) / (1 - theta) < broadBandFieldThreshold lambda := by
  obtain ⟨ht, hlo, hhi⟩ :=
    broad_band_cube_brackets theta lambda htheta htheta_cube hlambda hlambda_cube
  have htheta_one : theta < 1 := ht.trans (by norm_num : (4 / 5 : K) < 1)
  have hlambda_one : lambda < 1 :=
    hhi.trans (by norm_num : (8014 / 91134 : K) < 1)
  have hden : 0 < 1 - lambda := sub_pos.mpr hlambda_one
  have hlow : (30377 : K) < broadBandFieldThreshold lambda := by
    unfold broadBandFieldThreshold
    rw [lt_div_iff₀ hden]
    linarith
  have hupp : broadBandFieldThreshold lambda < (30378 : K) := by
    unfold broadBandFieldThreshold
    rw [div_lt_iff₀ hden]
    linarith
  have hrational : (9344 / 3 : K) / (1 - theta) < 30377 := by
    rw [div_lt_iff₀ (sub_pos.mpr htheta_one)]
    linarith
  exact ⟨hlow, hupp, (by linarith), hrational.trans hlow⟩

/-- The actual three strict comparisons hold for natural C precisely from
30378 onward; neither a ledger fit nor a threshold inequality is a premise. -/
theorem broad_band_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1)
    (C : ℕ) :
    broadBandLedgerFits theta lambda (C : K) ↔ 30378 ≤ C := by
  obtain ⟨ht, hlo, hhi⟩ :=
    broad_band_cube_brackets theta lambda htheta htheta_cube hlambda hlambda_cube
  have htheta_one : theta < 1 := ht.trans (by norm_num : (4 / 5 : K) < 1)
  have hlambda_one : lambda < 1 :=
    hhi.trans (by norm_num : (8014 / 91134 : K) < 1)
  have htpos : 0 ≤ 1 - theta := le_of_lt (sub_pos.mpr htheta_one)
  have hlpos : 0 ≤ 1 - lambda := le_of_lt (sub_pos.mpr hlambda_one)
  have htupper : 9344 / 3 + theta * 30378 < (30378 : K) := by linarith
  have hlupper : 83120 / 3 + lambda * 30378 < (30378 : K) := by linarith
  have hllower : (30377 : K) < 83120 / 3 + lambda * 30377 := by linarith
  constructor
  · rintro ⟨hzero, hone, htwo⟩
    by_contra h
    have hC : C ≤ 30377 := by omega
    have hcast : (C : K) ≤ 30377 := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hlpos
    nlinarith
  · intro hC
    have hcast : (30378 : K) ≤ (C : K) := by exact_mod_cast hC
    have htmono := mul_le_mul_of_nonneg_left hcast htpos
    have hlmono := mul_le_mul_of_nonneg_left hcast hlpos
    refine ⟨?_, ?_, ?_⟩
    · linarith
    · nlinarith
    · nlinarith

end OrderedField

#print axioms broad_band_cube_brackets
#print axioms broad_band_field_threshold
#print axioms broad_band_ledger_integer_iff

end SemiprimeDiscussion
