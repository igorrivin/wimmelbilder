import Wimmelbilder.DegreeScaledLedger

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact finite arithmetic for the supplied joint parameter tuple.
The source estimates, analytic guards, asymptotic child sizes and complete
expected-work recursion are ordinary mathematical obligations. No ledger
comparison is assumed in the public comparison theorems below. -/

/-- The actual integer and rational coefficients of the joint tuple. -/
theorem joint_parameter_exact_values :
    (284 : ℕ) ^ 3 = 22906304 ∧
    (2001 : ℚ) = 2000 + 1 ∧
    (15041 / 3 : ℚ) = 2001 + 2 * 4504 / 3 + 10 ∧
    (15295 : ℚ) = 2 * 5732 + 3821 + 10 ∧
    (72935 / 3 : ℚ) = 15041 / 3 + 15295 + 2 * 2001 + 1 ∧
    (15044 / 3 : ℚ) = 15041 / 3 + 1 ∧
    (60929 / 3 : ℚ) = 15041 / 3 + 15295 + 1 := by
  norm_num

/-- Literal margins for coefficient height, value transfer, rational
density, incoming means, cutoff decrease and the retained point cap. -/
theorem joint_parameter_finite_margins :
    (6 : ℚ) * 11461000 - (8 * 2048 + 22906304 * (3 + 6 / 4504)) =
      106624 / 563 ∧
    (4 : ℚ) * 2048 - 22906304 / 4504 = 1748808 / 563 ∧
    (3821 : ℚ) - 22906304 * (1 + 3 / 4504) / (3 * 2000) =
      312373 / 422250 ∧
    (0 : ℚ) < 312373 / 422250 ∧
    (11 : ℚ) * 2000 - 3821 - (6 * 11461000 + 6 * 2000) / (3 * 2000) = 6716 ∧
    (8 : ℚ) * 2000 - 3821 = 12179 ∧
    (2000 : ℚ) * (5732 - 1) - 11461000 = 1000 ∧
    (15295 : ℚ) - (2 * 5732 + 3821) = 10 ∧
    (1 / 284 : ℚ) ^ 3 = 1 / 22906304 ∧
    (1471 : ℕ) * 3 < 4504 ∧
    (4097 : ℕ) < 5732 ∧
    (85 : ℚ) < 72935 / 852 ∧ (72935 / 852 : ℚ) < 86 ∧
    (2 : ℚ) * (57891 / 72935) ^ 3 - 1 =
      49305997567 / 387978770000375 ∧
    (72935 / 3 : ℚ) - (60929 / 3) * (11 / 10) = 59131 / 30 := by
  norm_num

/-- All five direct-work terms lie strictly below the actual direct
coefficient, including the reconstruction term. -/
theorem joint_parameter_direct_work :
    (3 : ℚ) * 2001 < 72935 / 3 ∧
    (15041 / 3 : ℚ) + 15295 + 2000 < 72935 / 3 ∧
    (15041 / 3 : ℚ) + 15295 + 2 * 2001 < 72935 / 3 ∧
    (28 : ℚ) < 72935 / 3 ∧
    (12 : ℚ) * 2001 + 100 = 24112 ∧
    (24112 : ℚ) < 72935 / 3 := by
  norm_num

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def jointParameterLedgerFits (theta lambda C : K) : Prop :=
  (1 / 284) * (72935 / 3) < C ∧
    (1 / 284) * (15044 / 3) + theta * C < C ∧
    (1 / 284) * (60929 / 3) + lambda * C < C

/-- The actual cube equations put both child thresholds strictly below
the direct coefficient; none of these inequalities is a premise. -/
theorem joint_parameter_child_comparisons (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    theta < 57891 / 72935 ∧ lambda < 1 / 11 ∧
      (15044 / 3) / (1 - theta) < (72935 / 3 : K) ∧
      (60929 / 3) / (1 - lambda) < (72935 / 3 : K) := by
  have ht : theta < 57891 / 72935 := by
    by_contra h
    have hle : (57891 / 72935 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 57891 / 72935) hle 3
    norm_num at hp
    nlinarith [htheta_cube]
  obtain ⟨_, _, hl⟩ := broad_band_cube_brackets theta lambda
    htheta htheta_cube hlambda hlambda_cube
  have hlam : lambda < 1 / 11 :=
    hl.trans (by norm_num : (8014 / 91134 : K) < 1 / 11)
  have htden : 0 < 1 - theta := by linarith
  have hlden : 0 < 1 - lambda := by linarith
  refine ⟨ht, hlam, ?_, ?_⟩
  · rw [div_lt_iff₀ htden]
    nlinarith
  · have hupp : (60929 / 3 : K) / (1 - lambda) < (60929 / 3) * (11 / 10) := by
      rw [div_lt_iff₀ hlden]
      nlinarith
    exact hupp.trans (by norm_num : (60929 / 3 : K) * (11 / 10) < 72935 / 3)

/-- At scale one over 284 the direct threshold is the exact strict
threshold for all three joint comparisons. -/
theorem joint_parameter_ledger_threshold_iff (theta lambda C : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    jointParameterLedgerFits theta lambda C ↔ (72935 / 852 : K) < C := by
  obtain ⟨ht, hl, hcoord, hraw⟩ := joint_parameter_child_comparisons theta lambda
    htheta htheta_cube hlambda hlambda_cube
  have htden : 0 < 1 - theta := by linarith
  have hlden : 0 < 1 - lambda := by linarith
  have hcoord' : (15044 / 3 : K) < (72935 / 3) * (1 - theta) :=
    (div_lt_iff₀ htden).mp hcoord
  have hraw' : (60929 / 3 : K) < (72935 / 3) * (1 - lambda) :=
    (div_lt_iff₀ hlden).mp hraw
  have heq : (1 / 284 : K) * (72935 / 3) = 72935 / 852 := by norm_num
  constructor
  · rintro ⟨hfirst, _, _⟩
    simpa only [heq] using hfirst
  · intro hC
    have htmono := mul_lt_mul_of_pos_left hC htden
    have hlmono := mul_lt_mul_of_pos_left hC hlden
    refine ⟨by simpa only [heq] using hC, ?_, ?_⟩ <;> nlinarith

/-- A natural comparison constant satisfies the actual joint ledger
exactly from 86 onward. -/
theorem joint_parameter_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1)
    (C : ℕ) :
    jointParameterLedgerFits theta lambda (C : K) ↔ 86 ≤ C := by
  rw [joint_parameter_ledger_threshold_iff theta lambda (C : K)
    htheta htheta_cube hlambda hlambda_cube]
  have hlo : (85 : K) < 72935 / 852 := by norm_num
  have hhi : (72935 / 852 : K) < 86 := by norm_num
  constructor
  · intro h
    by_contra hn
    have hnat : C ≤ 85 := by omega
    have hcast : (C : K) ≤ 85 := by exact_mod_cast hnat
    linarith
  · intro h
    have hcast : (86 : K) ≤ (C : K) := by exact_mod_cast h
    exact hhi.trans_le hcast

end OrderedField

#print axioms joint_parameter_exact_values
#print axioms joint_parameter_finite_margins
#print axioms joint_parameter_direct_work
#print axioms joint_parameter_child_comparisons
#print axioms joint_parameter_ledger_threshold_iff
#print axioms joint_parameter_ledger_integer_iff

end SemiprimeDiscussion
