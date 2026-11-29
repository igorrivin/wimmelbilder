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

/-! The refined smoothness-density ledger has the same child parameters
but smaller direct and field-call coefficients. The original exports
above retain their statements and proofs. -/

def refinedDensityLedgerFits (theta lambda C : K) : Prop :=
  34562 / 3 < C ∧ 9344 / 3 + theta * C < C ∧
    33956 / 3 + lambda * C < C

def refinedDensityCoordinateThreshold (theta : K) : K :=
  (9344 / 3) / (1 - theta)

private theorem refined_density_boundary_polynomial :
    (2 : ℤ) * (3 * 15097 - 9344) ^ 3 - (3 * 15097) ^ 3 =
      -3803130925 ∧
    (2 : ℤ) * (3 * 15098 - 9344) ^ 3 - (3 * 15098) ^ 3 =
      995477816 := by
  norm_num

private theorem refined_density_parameters (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    35947 / 45291 < theta ∧ theta < 35950 / 45294 ∧ lambda < 1 / 11 := by
  obtain ⟨_, _, hlam⟩ :=
    broad_band_cube_brackets theta lambda htheta htheta_cube hlambda hlambda_cube
  refine ⟨?_, ?_, hlam.trans (by norm_num : (8014 / 91134 : K) < 1 / 11)⟩
  · by_contra h
    have hle : theta ≤ 35947 / 45291 := le_of_not_gt h
    have hp := pow_le_pow_left₀ htheta hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  · by_contra h
    have hle : (35950 / 45294 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 35950 / 45294) hle 3
    norm_num at hp
    nlinarith [htheta_cube]

/-- The refined coordinate-child threshold lies between 15097 and 15098
and strictly dominates both other supplied thresholds. -/
theorem refined_density_coordinate_threshold (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    15097 < refinedDensityCoordinateThreshold theta ∧
    refinedDensityCoordinateThreshold theta < 15098 ∧
    34562 / 3 < refinedDensityCoordinateThreshold theta ∧
    (33956 / 3) / (1 - lambda) < refinedDensityCoordinateThreshold theta := by
  obtain ⟨hlo, hhi, hlam⟩ :=
    refined_density_parameters theta lambda htheta htheta_cube hlambda hlambda_cube
  have htheta_one : theta < 1 :=
    hhi.trans (by norm_num : (35950 / 45294 : K) < 1)
  have hlambda_one : lambda < 1 := hlam.trans (by norm_num : (1 / 11 : K) < 1)
  have hden : 0 < 1 - theta := sub_pos.mpr htheta_one
  have hlow : (15097 : K) < refinedDensityCoordinateThreshold theta := by
    unfold refinedDensityCoordinateThreshold
    rw [lt_div_iff₀ hden]
    linarith
  have hupp : refinedDensityCoordinateThreshold theta < (15098 : K) := by
    unfold refinedDensityCoordinateThreshold
    rw [div_lt_iff₀ hden]
    linarith
  have hfield : (33956 / 3 : K) / (1 - lambda) < 186758 / 15 := by
    rw [div_lt_iff₀ (sub_pos.mpr hlambda_one)]
    linarith
  have hfield_low : (33956 / 3 : K) / (1 - lambda) < 15097 :=
    hfield.trans (by norm_num : (186758 / 15 : K) < 15097)
  exact ⟨hlow, hupp, (by linarith), hfield_low.trans hlow⟩

/-- The refined ledger's three actual strict inequalities hold at a natural
comparison constant exactly from 15098 onward. -/
theorem refined_density_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1)
    (C : ℕ) :
    refinedDensityLedgerFits theta lambda (C : K) ↔ 15098 ≤ C := by
  obtain ⟨hlo, hhi, hlam⟩ :=
    refined_density_parameters theta lambda htheta htheta_cube hlambda hlambda_cube
  have htheta_one : theta < 1 :=
    hhi.trans (by norm_num : (35950 / 45294 : K) < 1)
  have hlambda_one : lambda < 1 := hlam.trans (by norm_num : (1 / 11 : K) < 1)
  have htpos : 0 ≤ 1 - theta := le_of_lt (sub_pos.mpr htheta_one)
  have hlpos : 0 ≤ 1 - lambda := le_of_lt (sub_pos.mpr hlambda_one)
  have htupper : 9344 / 3 + theta * 15098 < (15098 : K) := by linarith
  have hlupper : 33956 / 3 + lambda * 15098 < (15098 : K) := by linarith
  have htlower : (15097 : K) < 9344 / 3 + theta * 15097 := by linarith
  constructor
  · rintro ⟨hzero, hone, htwo⟩
    by_contra h
    have hC : C ≤ 15097 := by omega
    have hcast : (C : K) ≤ 15097 := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast htpos
    nlinarith
  · intro hC
    have hcast : (15098 : K) ≤ (C : K) := by exact_mod_cast hC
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
#print axioms refined_density_coordinate_threshold
#print axioms refined_density_ledger_integer_iff

end SemiprimeDiscussion
