import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact favorable endpoint calibration and its rational normalization.
The ring statements use acquired inverse witnesses, so they apply in the
residue ring without assuming it is a field. The final field statement
derives the favorable global square from the actual endpoint equation.
No square condition is imposed on the parameter x. Acquisition costs and
private-root laws are not conclusions of these finite identities. -/

section RingIdentities
variable {R : Type*} [CommRing R]

def endpointSquareCalibration (x c : R) : R :=
  4 * x ^ 4 * c ^ 3 + (4 * x + 1) * c - 1

def endpointSquareCalibrationDenominator (x c : R) : R := 1 + 2 * x ^ 2 * c

def endpointSquareCalibrationB (t : R) : R := 2 * t ^ 2 + 2 * t + 1

/-- The calibration polynomial is the literal discrepancy of two squares. -/
theorem endpoint_square_calibration_identity (x c : R) :
    (1 - 2 * x * c) ^ 2 -
        c * (endpointSquareCalibrationDenominator x c) ^ 2 =
      -endpointSquareCalibration x c := by
  unfold endpointSquareCalibrationDenominator endpointSquareCalibration
  ring

/-- Actual calibration and acquired x/D inverses give the displayed
rational parameter and a square inverse for c. -/
theorem endpoint_square_calibration_forward
    (x c xinv dinv : R)
    (hx : x * xinv = 1)
    (hD : endpointSquareCalibrationDenominator x c * dinv = 1)
    (hg : endpointSquareCalibration x c = 0) :
    let t := x * (1 - 2 * x * c) * dinv
    x = t * endpointSquareCalibrationB t ∧
      c * (endpointSquareCalibrationB t) ^ 2 = 1 := by
  let t := x * (1 - 2 * x * c) * dinv
  have hsq : (1 - 2 * x * c) ^ 2 =
      c * (endpointSquareCalibrationDenominator x c) ^ 2 := by
    have h := endpoint_square_calibration_identity x c
    rw [hg] at h
    linear_combination h
  have htD : t * endpointSquareCalibrationDenominator x c =
      x * (1 - 2 * x * c) := by
    calc
      t * endpointSquareCalibrationDenominator x c =
          x * (1 - 2 * x * c) *
            (endpointSquareCalibrationDenominator x c * dinv) := by dsimp [t]; ring
      _ = x * (1 - 2 * x * c) := by rw [hD, mul_one]
  have htsq : t ^ 2 = x ^ 2 * c := by
    calc
      t ^ 2 = x ^ 2 * (1 - 2 * x * c) ^ 2 * dinv ^ 2 := by
        dsimp [t]
        ring
      _ = x ^ 2 * c * (endpointSquareCalibrationDenominator x c * dinv) ^ 2 := by
        rw [hsq]
        ring
      _ = x ^ 2 * c := by rw [hD]; ring
  have hpoint : x = t * endpointSquareCalibrationB t := by
    dsimp only [endpointSquareCalibrationDenominator] at htD
    dsimp only [endpointSquareCalibrationB]
    linear_combination -htD - (2 * t + 2) * htsq
  change x = t * endpointSquareCalibrationB t ∧ _
  refine ⟨hpoint, ?_⟩
  calc
    c * (endpointSquareCalibrationB t) ^ 2 =
        (x * xinv) ^ 2 * (c * (endpointSquareCalibrationB t) ^ 2) := by
      rw [hx]
      ring
    _ = xinv ^ 2 * (t ^ 2 * (endpointSquareCalibrationB t) ^ 2) := by
      rw [htsq]
      ring
    _ = (x * xinv) ^ 2 := by
      rw [← mul_pow, ← hpoint]
      ring
    _ = 1 := by rw [hx]; ring

/-- Conversely the rational parameter and the written inverse
square imply the original calibration in any commutative ring. -/
theorem endpoint_square_calibration_converse (x c t : R)
    (hpoint : x = t * endpointSquareCalibrationB t)
    (hcal : c * (endpointSquareCalibrationB t) ^ 2 = 1) :
    endpointSquareCalibration x c = 0 := by
  have hB : 4 * t ^ 4 + 4 * t * endpointSquareCalibrationB t + 1 =
      (endpointSquareCalibrationB t) ^ 2 := by
    unfold endpointSquareCalibrationB
    ring
  unfold endpointSquareCalibration
  rw [hpoint]
  calc
    _ = c * (4 * t ^ 4 * (c * (endpointSquareCalibrationB t) ^ 2) ^ 2 +
        4 * t * endpointSquareCalibrationB t + 1) - 1 := by ring
    _ = c * (4 * t ^ 4 + 4 * t * endpointSquareCalibrationB t + 1) - 1 := by
      rw [hcal]
      ring
    _ = 0 := by rw [hB, hcal]; ring

/-- The normalized denominator is a factor of the simple-map gate,
and the same public B is a root of any supplied inverse R of c. -/
theorem endpoint_square_calibration_root_and_gate (x c t target : R)
    (hpoint : x = t * endpointSquareCalibrationB t)
    (hcal : c * (endpointSquareCalibrationB t) ^ 2 = 1)
    (htarget : c * target = 1) :
    endpointSquareCalibrationDenominator x c = 1 + 2 * t ^ 2 ∧
      (endpointSquareCalibrationB t) ^ 2 = target ∧
      (endpointSquareCalibrationB t) ^ 2 + 2 =
        (1 + 2 * t ^ 2) * (3 + 4 * t + 2 * t ^ 2) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold endpointSquareCalibrationDenominator
    rw [hpoint]
    calc
      _ = 1 + 2 * t ^ 2 * (c * (endpointSquareCalibrationB t) ^ 2) := by ring
      _ = 1 + 2 * t ^ 2 := by rw [hcal, mul_one]
  · calc
      (endpointSquareCalibrationB t) ^ 2 =
          (c * target) * (endpointSquareCalibrationB t) ^ 2 := by rw [htarget, one_mul]
      _ = target * (c * (endpointSquareCalibrationB t) ^ 2) := by ring
      _ = target := by rw [hcal, mul_one]
  · unfold endpointSquareCalibrationB
    ring

end RingIdentities

/-- The favorable source equation itself produces the global square.
The nonzero q gate is explicit; no square-class criterion is assumed. -/
theorem endpoint_square_calibration_favorable_square
    {K : Type*} [Field K] (x c b : K)
    (hsource : c * b * (b ^ 2 + (4 * x + 4 * x ^ 4 * c ^ 2)) = 1)
    (hq : b + 2 * x ^ 2 * c ≠ 0) :
    let r := (1 - 2 * x * c * b) / (b + 2 * x ^ 2 * c)
    r ^ 2 = c * b ∧ r ≠ 0 ∧
      (1 / (b * r)) ^ 2 =
        (b ^ 2 + (4 * x + 4 * x ^ 4 * c ^ 2)) / b ^ 2 := by
  let r := (1 - 2 * x * c * b) / (b + 2 * x ^ 2 * c)
  have hc : c ≠ 0 := by intro h; simp [h] at hsource
  have hb : b ≠ 0 := by intro h; simp [h] at hsource
  have hclear : (1 - 2 * x * c * b) ^ 2 =
      c * b * (b + 2 * x ^ 2 * c) ^ 2 := by
    linear_combination -hsource
  have hrsq : r ^ 2 = c * b := by
    dsimp only [r]
    field_simp [hq]
    exact hclear
  have hr : r ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by decide)] at hrsq
    exact (mul_ne_zero hc hb) hrsq.symm
  change r ^ 2 = c * b ∧ r ≠ 0 ∧ _
  refine ⟨hrsq, hr, ?_⟩
  have hbr : b * r ≠ 0 := mul_ne_zero hb hr
  apply mul_left_cancel₀ (pow_ne_zero 2 hbr)
  calc
    (b * r) ^ 2 * (1 / (b * r)) ^ 2 = 1 := by
      rw [one_div, ← mul_pow, mul_inv_cancel₀ hbr, one_pow]
    _ = (b * r) ^ 2 *
        ((b ^ 2 + (4 * x + 4 * x ^ 4 * c ^ 2)) / b ^ 2) := by
      calc
        1 = (c * b) * (b ^ 2 + (4 * x + 4 * x ^ 4 * c ^ 2)) :=
          hsource.symm
        _ = r ^ 2 * (b ^ 2 + (4 * x + 4 * x ^ 4 * c ^ 2)) := by
          rw [hrsq]
        _ = _ := by field_simp [hb]

#print axioms endpoint_square_calibration_identity
#print axioms endpoint_square_calibration_forward
#print axioms endpoint_square_calibration_converse
#print axioms endpoint_square_calibration_root_and_gate
#print axioms endpoint_square_calibration_favorable_square

end SemiprimeDiscussion
