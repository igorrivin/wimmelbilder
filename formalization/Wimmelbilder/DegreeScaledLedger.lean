import Wimmelbilder.BroadBandLedger

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Literal scaling of the refined-density ledger. The admissibility of a
degree schedule, its source estimates and the expected-work recursion are
separate ordinary mathematical obligations. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def degreeScaledLedgerFits (a theta lambda C : K) : Prop :=
  a * (34562 / 3) < C ∧ a * (9344 / 3) + theta * C < C ∧
    a * (33956 / 3) + lambda * C < C

def degreeScaledCoordinateThreshold (a theta : K) : K :=
  a * refinedDensityCoordinateThreshold theta

private theorem degree_scaled_comparison (a b theta C : K) (ha : 0 < a) :
    a * b + theta * C < C ↔ b + theta * (C / a) < C / a := by
  have hdiv : (a * b + theta * C) / a = b + theta * (C / a) := by
    rw [add_div, mul_div_cancel_left₀ b (ne_of_gt ha), mul_div_assoc]
  rw [← hdiv]
  exact (div_lt_div_iff_of_pos_right ha).symm

/-- Positive scaling is an exact change of comparison variable for all
three literal inequalities, not just an implication at the endpoint. -/
theorem degree_scaled_ledger_fit_iff (a theta lambda C : K) (ha : 0 < a) :
    degreeScaledLedgerFits a theta lambda C ↔
      refinedDensityLedgerFits theta lambda (C / a) := by
  unfold degreeScaledLedgerFits refinedDensityLedgerFits
  have hfirst : a * (34562 / 3) < C ↔ (34562 / 3 : K) < C / a := by
    rw [lt_div_iff₀ ha]
    rw [mul_comm]
  rw [hfirst, degree_scaled_comparison a (9344 / 3) theta C ha,
    degree_scaled_comparison a (33956 / 3) lambda C ha]

/-- The coordinate-child endpoint remains the binding endpoint for every
positive scale. Both competing thresholds are the actual scaled ones. -/
theorem degree_scaled_threshold_dominates (a theta lambda : K)
    (ha : 0 < a)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    a * (34562 / 3) < degreeScaledCoordinateThreshold a theta ∧
      (a * (33956 / 3)) / (1 - lambda) <
        degreeScaledCoordinateThreshold a theta := by
  obtain ⟨_, _, hdirect, hfield⟩ :=
    refined_density_coordinate_threshold theta lambda
      htheta htheta_cube hlambda hlambda_cube
  constructor
  · exact mul_lt_mul_of_pos_left hdirect ha
  · have h := mul_lt_mul_of_pos_left hfield ha
    simpa only [degreeScaledCoordinateThreshold, mul_div_assoc] using h

/-- Under the actual child cube equations, the scaled ledger holds exactly
above the scaled coordinate endpoint over the ordered field. -/
theorem degree_scaled_ledger_threshold_iff (a theta lambda C : K)
    (ha : 0 < a)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    degreeScaledLedgerFits a theta lambda C ↔
      degreeScaledCoordinateThreshold a theta < C := by
  obtain ⟨ht, _, hl⟩ :=
    broad_band_cube_brackets theta lambda htheta htheta_cube hlambda hlambda_cube
  have htden : 0 < 1 - theta := by linarith
  have hlden : 0 < 1 - lambda := by linarith
  have hcoord : (a * (9344 / 3)) / (1 - theta) =
      degreeScaledCoordinateThreshold a theta := by
    simp only [degreeScaledCoordinateThreshold, refinedDensityCoordinateThreshold,
      mul_div_assoc]
  obtain ⟨hdirect, hfield⟩ := degree_scaled_threshold_dominates a theta lambda ha
    htheta htheta_cube hlambda hlambda_cube
  constructor
  · intro h
    rw [← hcoord, div_lt_iff₀ htden]
    rcases h with ⟨_, hchild, _⟩
    nlinarith
  · intro h
    have hchild : a * (9344 / 3) < C * (1 - theta) := by
      apply (div_lt_iff₀ htden).mp
      simpa only [hcoord] using h
    have hother : a * (33956 / 3) < C * (1 - lambda) :=
      (div_lt_iff₀ hlden).mp (hfield.trans h)
    exact ⟨hdirect.trans h, by nlinarith, by nlinarith⟩

/-- The scale one tenth places the actual binding endpoint strictly
between 1509 and 1510. The cube equations are the same child parameters. -/
theorem degree_tenth_threshold_bracket (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1) :
    1509 < degreeScaledCoordinateThreshold (1 / 10) theta ∧
      degreeScaledCoordinateThreshold (1 / 10) theta < 1510 := by
  obtain ⟨hlo, hhi, _, _⟩ := refined_density_coordinate_threshold theta lambda
    htheta htheta_cube hlambda hlambda_cube
  unfold degreeScaledCoordinateThreshold
  constructor <;> linarith

/-- The three scaled strict comparisons hold at a natural comparison
constant exactly from 1510 onward. -/
theorem degree_tenth_ledger_integer_iff (theta lambda : K)
    (htheta : 0 ≤ theta) (htheta_cube : 2 * theta ^ 3 = 1)
    (hlambda : 0 ≤ lambda) (hlambda_cube : 1471 * lambda ^ 3 = 1)
    (C : ℕ) :
    degreeScaledLedgerFits (1 / 10) theta lambda (C : K) ↔ 1510 ≤ C := by
  rw [degree_scaled_ledger_threshold_iff (1 / 10) theta lambda (C : K)
    (by norm_num) htheta htheta_cube hlambda hlambda_cube]
  obtain ⟨hlo, hhi⟩ := degree_tenth_threshold_bracket theta lambda
    htheta htheta_cube hlambda hlambda_cube
  constructor
  · intro h
    by_contra hn
    have hnat : C ≤ 1509 := by omega
    have hcast : (C : K) ≤ 1509 := by exact_mod_cast hnat
    linarith
  · intro h
    have hcast : (1510 : K) ≤ (C : K) := by exact_mod_cast h
    exact hhi.trans_le hcast

end OrderedField

/-- Literal rational margins used by the proposed degree schedule. This
does not assert that its analytic estimates or source guards hold. -/
theorem degree_thousandth_finite_margins :
    (1 / 10 : ℚ) ^ 3 = 1 / 1000 ∧
    (8 : ℚ) + 1000 * (3 + 6 / 4504) < 3072 ∧
    ((1000 : ℚ) * (1 + 3 / 4504) / 100) / 3 < 4 ∧
    (1000 : ℚ) < 11 * 100 - 4 - 2 * (3072 + 6 * 100) / 100 ∧
    (1000 : ℚ) / 4504 < 4 ∧
    (512 : ℚ) < 100 * (4097 - 1) ∧
    (8194 : ℚ) + 4 < 8204 := by
  norm_num

#print axioms degree_scaled_ledger_fit_iff
#print axioms degree_scaled_threshold_dominates
#print axioms degree_scaled_ledger_threshold_iff
#print axioms degree_tenth_threshold_bracket
#print axioms degree_tenth_ledger_integer_iff
#print axioms degree_thousandth_finite_margins

end SemiprimeDiscussion
