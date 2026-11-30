import Wimmelbilder.CubicUnitSpecialization

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! Literal arithmetic for the conic source 5u² + v² = 1 and
the cubic X³ + (25 - 5b)X² + bX - 1. The finite statements do
not assert uniform sampling, a signature, or useful seed rank. -/

def conicCubicValue {R : Type*} [CommRing R] (b x : R) : R :=
  x ^ 3 + (25 - 5 * b) * x ^ 2 + b * x - 1

noncomputable def conicCubicPolynomial {R : Type*} [CommRing R]
    (b : R) : R[X] :=
  cubicCoefficientPolynomial (-1) b (25 - 5 * b) 1

private theorem conic_cubic_eval {R : Type*} [CommRing R] (b x : R) :
    (conicCubicPolynomial b).eval x = conicCubicValue b x := by
  simp only [conicCubicPolynomial, cubicCoefficientPolynomial,
    Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_X, Polynomial.eval_pow]
  dsimp [conicCubicValue]
  ring

/-- An acquired denominator inverse gives an actual point of the
conic, without a square-root oracle or a field assumption. -/
theorem conic_cubic_parameter_point {R : Type*} [CommRing R]
    (t z : R) (hden : (1 + 5 * t ^ 2) * z = 1) :
    5 * (2 * t * z) ^ 2 + ((1 - 5 * t ^ 2) * z) ^ 2 = 1 := by
  calc
    5 * (2 * t * z) ^ 2 + ((1 - 5 * t ^ 2) * z) ^ 2 =
        ((1 + 5 * t ^ 2) * z) ^ 2 := by ring
    _ = 1 := by rw [hden]; ring

/-- Every literal conic point with the displayed unit denominators
has the claimed parameter and reconstructs both coordinates. The
inverse for 1 + 5t² is derived from the conic equation. -/
theorem conic_cubic_parameter_reconstruction {R : Type*} [CommRing R]
    (u v j twoi : R) (hconic : 5 * u ^ 2 + v ^ 2 = 1)
    (hinverse : (1 + v) * j = 1) (htwo : (2 : R) * twoi = 1) :
    (1 + 5 * (u * j) ^ 2) * ((1 + v) * twoi) = 1 ∧
      2 * (u * j) * ((1 + v) * twoi) = u ∧
      (1 - 5 * (u * j) ^ 2) * ((1 + v) * twoi) = v := by
  have hfactor : 5 * u ^ 2 = (1 - v) * (1 + v) := by
    calc
      5 * u ^ 2 = (5 * u ^ 2 + v ^ 2) - v ^ 2 := by ring
      _ = (1 - v) * (1 + v) := by rw [hconic]; ring
  have hcancel : 5 * u ^ 2 * j = 1 - v := by
    calc
      5 * u ^ 2 * j = (1 - v) * ((1 + v) * j) := by rw [hfactor]; ring
      _ = 1 - v := by rw [hinverse, mul_one]
  refine ⟨?_, ?_, ?_⟩
  · calc
      (1 + 5 * (u * j) ^ 2) * ((1 + v) * twoi) =
          ((1 + v) + (5 * u ^ 2 * j) * ((1 + v) * j)) * twoi := by ring
      _ = 1 := by rw [hinverse, mul_one, hcancel]; convert htwo using 1; ring
  · calc
      2 * (u * j) * ((1 + v) * twoi) =
          u * ((1 + v) * j) * (2 * twoi) := by ring
      _ = u := by rw [hinverse, htwo, mul_one, mul_one]
  · calc
      (1 - 5 * (u * j) ^ 2) * ((1 + v) * twoi) =
          ((1 + v) - (5 * u ^ 2 * j) * ((1 + v) * j)) * twoi := by ring
      _ = v * (2 * twoi) := by rw [hinverse, mul_one, hcancel]; ring
      _ = v := by rw [htwo, mul_one]

/-- The public coefficient equation derives the actual polynomial
root. No desired cubic root is assumed as a premise. -/
theorem conic_cubic_public_root {R : Type*} [CommRing R]
    (b r : R)
    (hcoefficient : b * r * (1 - 5 * r) = 1 - r ^ 3 - 25 * r ^ 2) :
    (conicCubicPolynomial b).eval r = 0 := by
  rw [conic_cubic_eval]
  calc
    conicCubicValue b r =
        r ^ 3 + 25 * r ^ 2 - 1 + b * r * (1 - 5 * r) := by
          dsimp [conicCubicValue]
          ring
    _ = 0 := by rw [hcoefficient]; ring

/-- At an actual cubic root, both original atoms have explicit
polynomial inverses and hence are units in the same ring. -/
theorem conic_cubic_units {R : Type*} [CommRing R]
    (b x : R) (hroot : (conicCubicPolynomial b).eval x = 0) :
    x * (x ^ 2 + (25 - 5 * b) * x + b) = 1 ∧
      (1 - 5 * x) * (25 * x ^ 2 + (630 - 125 * b) * x + 126) = 1 ∧
      IsUnit x ∧ IsUnit (1 - 5 * x) := by
  have hz : conicCubicValue b x = 0 := by
    simpa only [conic_cubic_eval] using hroot
  have hx : x * (x ^ 2 + (25 - 5 * b) * x + b) = 1 := by
    calc
      x * (x ^ 2 + (25 - 5 * b) * x + b) =
          conicCubicValue b x + 1 := by dsimp [conicCubicValue]; ring
      _ = 1 := by rw [hz, zero_add]
  have he : (1 - 5 * x) *
      (25 * x ^ 2 + (630 - 125 * b) * x + 126) = 1 := by
    calc
      (1 - 5 * x) * (25 * x ^ 2 + (630 - 125 * b) * x + 126) =
          1 - 125 * conicCubicValue b x := by dsimp [conicCubicValue]; ring
      _ = 1 := by rw [hz, mul_zero, sub_zero]
  refine ⟨hx, he, ?_, ?_⟩
  · exact ⟨⟨x, x ^ 2 + (25 - 5 * b) * x + b, hx,
      by simpa only [mul_comm] using hx⟩, rfl⟩
  · exact ⟨⟨1 - 5 * x, 25 * x ^ 2 + (630 - 125 * b) * x + 126, he,
      by simpa only [mul_comm] using he⟩, rfl⟩

/-- The additional linear atom is an actual unit, but its relation
to the original two atoms is already forced by the cubic equation. -/
theorem conic_cubic_third_unit {R : Type*} [CommRing R]
    (b x : R) (hroot : (conicCubicPolynomial b).eval x = 0) :
    (1 - 5 * x) * (1 - (b - 5) * x) = x ^ 3 ∧
      IsUnit (1 - (b - 5) * x) := by
  have hz : conicCubicValue b x = 0 := by
    simpa only [conic_cubic_eval] using hroot
  have hrelation : (1 - 5 * x) * (1 - (b - 5) * x) = x ^ 3 := by
    calc
      (1 - 5 * x) * (1 - (b - 5) * x) =
          x ^ 3 - conicCubicValue b x := by dsimp [conicCubicValue]; ring
      _ = x ^ 3 := by rw [hz, sub_zero]
  have hx := (conic_cubic_units b x hroot).1
  have hinverse : (1 - (b - 5) * x) *
      ((x ^ 2 + (25 - 5 * b) * x + b) ^ 3 * (1 - 5 * x)) = 1 := by
    calc
      (1 - (b - 5) * x) *
          ((x ^ 2 + (25 - 5 * b) * x + b) ^ 3 * (1 - 5 * x)) =
          ((1 - 5 * x) * (1 - (b - 5) * x)) *
            (x ^ 2 + (25 - 5 * b) * x + b) ^ 3 := by ring
      _ = x ^ 3 * (x ^ 2 + (25 - 5 * b) * x + b) ^ 3 := by rw [hrelation]
      _ = (x * (x ^ 2 + (25 - 5 * b) * x + b)) ^ 3 := by ring
      _ = 1 := by rw [hx]; ring
  refine ⟨hrelation, ?_⟩
  exact ⟨⟨1 - (b - 5) * x,
    (x ^ 2 + (25 - 5 * b) * x + b) ^ 3 * (1 - 5 * x),
    hinverse, by simpa only [mul_comm] using hinverse⟩, rfl⟩

/-- The actual coefficient identities of a cubic square root give
both the Pell-type relation and its literal square certificate.
No Pell conclusion or desired square identity is a premise. -/
theorem conic_cubic_square_certificate {R : Type*} [CommRing R]
    (a b c ε x : R) (hε : ε ^ 2 = 1)
    (hquadratic : 25 - 5 * b = 2 * c - a ^ 2)
    (hlinear : b = c ^ 2 - 2 * a * ε) :
    (5 * c + 1) ^ 2 - 5 * (a + 5 * ε) ^ 2 = 1 ∧
      conicCubicValue b x = x * (x + c) ^ 2 - (a * x + ε) ^ 2 := by
  constructor
  · calc
      (5 * c + 1) ^ 2 - 5 * (a + 5 * ε) ^ 2 =
          1 + 25 * ((c ^ 2 - 2 * a * ε) - b) +
            5 * ((2 * c - a ^ 2) - (25 - 5 * b)) +
            125 * (1 - ε ^ 2) := by ring
      _ = 1 := by rw [← hlinear, ← hquadratic, hε]; ring
  · dsimp [conicCubicValue]
    rw [hquadratic, hlinear]
    calc
      x ^ 3 + (2 * c - a ^ 2) * x ^ 2 +
          (c ^ 2 - 2 * a * ε) * x - 1 =
          x * (x + c) ^ 2 - (a * x + ε) ^ 2 + (ε ^ 2 - 1) := by ring
      _ = _ := by rw [hε]; ring

#print axioms conic_cubic_parameter_point
#print axioms conic_cubic_parameter_reconstruction
#print axioms conic_cubic_public_root
#print axioms conic_cubic_units
#print axioms conic_cubic_third_unit
#print axioms conic_cubic_square_certificate

end SemiprimeDiscussion
