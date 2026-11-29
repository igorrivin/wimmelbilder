import Wimmelbilder.CommonValueBinaryForm

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! A cubic common-value quotient specializes through its second linear
denominator. Cancellation takes place over the integers, before any
residue map, so the determinant and the common value need not be units. -/

def cubicBinaryValue {R : Type*} [CommRing R]
    (c₀ c₁ c₂ c₃ x y : R) : R :=
  c₀ * y ^ 3 + c₁ * x * y ^ 2 + c₂ * x ^ 2 * y + c₃ * x ^ 3

noncomputable def cubicCoefficientPolynomial {R : Type*} [CommRing R]
    (c₀ c₁ c₂ c₃ : R) : R[X] :=
  C c₀ + C c₁ * X + C c₂ * X ^ 2 + C c₃ * X ^ 3

noncomputable def cubicPointTransform {R : Type*} [CommRing R]
    (c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ : R) : R[X] :=
  cubicBinaryValue (C c₀) (C c₁) (C c₂) (C c₃)
    (C a₁ - C a₂ * X) (C b₁ - C b₂ * X)

/-- The literal four coefficients of the transformed cubic give its
cleared homogeneous substitution, over any commutative ring. -/
theorem cubic_homogeneous_transform {R : Type*} [CommRing R]
    (c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ q₀ q₁ q₂ q₃ : R)
    (htransform : cubicPointTransform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ =
      cubicCoefficientPolynomial q₀ q₁ q₂ q₃) :
    cubicBinaryValue (C q₀) (C q₁) (C q₂) (C q₃)
        (C a₁ - C b₁ * X) (C a₂ - C b₂ * X) =
      C (-(a₁ * b₂ - a₂ * b₁)) ^ 3 *
        cubicCoefficientPolynomial c₀ c₁ c₂ c₃ := by
  let t₀ := cubicBinaryValue c₀ c₁ c₂ c₃ a₁ b₁
  let t₁ := -3 * c₀ * b₁ ^ 2 * b₂ -
    c₁ * (a₂ * b₁ ^ 2 + 2 * a₁ * b₁ * b₂) -
    c₂ * (a₁ ^ 2 * b₂ + 2 * a₁ * a₂ * b₁) - 3 * c₃ * a₁ ^ 2 * a₂
  let t₂ := 3 * c₀ * b₁ * b₂ ^ 2 +
    c₁ * (a₁ * b₂ ^ 2 + 2 * a₂ * b₁ * b₂) +
    c₂ * (a₂ ^ 2 * b₁ + 2 * a₁ * a₂ * b₂) + 3 * c₃ * a₁ * a₂ ^ 2
  let t₃ := -cubicBinaryValue c₀ c₁ c₂ c₃ a₂ b₂
  have hexpand : cubicPointTransform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ =
      cubicCoefficientPolynomial t₀ t₁ t₂ t₃ := by
    dsimp [cubicPointTransform, cubicCoefficientPolynomial, cubicBinaryValue,
      t₀, t₁, t₂, t₃]
    simp only [map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat]
    ring
  have heq := hexpand.symm.trans htransform
  have h₀ : t₀ = q₀ := by
    have h := congrArg (fun p : R[X] => p.coeff 0) heq
    simpa [cubicCoefficientPolynomial] using h
  have h₁ : t₁ = q₁ := by
    have h := congrArg (fun p : R[X] => p.coeff 1) heq
    simpa [cubicCoefficientPolynomial] using h
  have h₂ : t₂ = q₂ := by
    have h := congrArg (fun p : R[X] => p.coeff 2) heq
    simpa [cubicCoefficientPolynomial] using h
  have h₃ : t₃ = q₃ := by
    have h := congrArg (fun p : R[X] => p.coeff 3) heq
    simpa [cubicCoefficientPolynomial] using h
  rw [← h₀, ← h₁, ← h₂, ← h₃]
  dsimp [cubicBinaryValue, cubicCoefficientPolynomial, t₀, t₁, t₂, t₃]
  simp only [map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat]
  ring

/-- The actual integral quotient and v dividing the determinant square
acquire the integral scalar and the cancelled polynomial identity.
No inverse of v or of the determinant is used. -/
theorem cubic_integral_cleared_identity
    (c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ q₀ q₁ q₂ q₃ v : ℤ)
    (hv : v ≠ 0) (hdiv : v ∣ (a₁ * b₂ - a₂ * b₁) ^ 2)
    (htransform : cubicPointTransform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ =
      C v * cubicCoefficientPolynomial q₀ q₁ q₂ q₃) :
    ∃ k : ℤ, v * k = (-(a₁ * b₂ - a₂ * b₁)) ^ 3 ∧
      cubicBinaryValue (C q₀) (C q₁) (C q₂) (C q₃)
          (C a₁ - C b₁ * X) (C a₂ - C b₂ * X) =
        C k * cubicCoefficientPolynomial c₀ c₁ c₂ c₃ := by
  obtain ⟨w, hw⟩ := hdiv
  let D := a₁ * b₂ - a₂ * b₁
  let k := -D * w
  have hk : v * k = (-D) ^ 3 := by
    change D ^ 2 = v * w at hw
    calc
      v * k = -D * (v * w) := by dsimp [k]; ring
      _ = (-D) ^ 3 := by rw [← hw]; ring
  have hscaled : cubicPointTransform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ =
      cubicCoefficientPolynomial (v * q₀) (v * q₁) (v * q₂) (v * q₃) := by
    rw [htransform]
    simp only [cubicCoefficientPolynomial, map_mul]
    ring
  have hgeom := cubic_homogeneous_transform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂
    (v * q₀) (v * q₁) (v * q₂) (v * q₃) hscaled
  refine ⟨k, hk, ?_⟩
  apply mul_left_cancel₀ (C_ne_zero.mpr hv)
  calc
    C v * cubicBinaryValue (C q₀) (C q₁) (C q₂) (C q₃)
        (C a₁ - C b₁ * X) (C a₂ - C b₂ * X) =
      cubicBinaryValue (C (v * q₀)) (C (v * q₁))
        (C (v * q₂)) (C (v * q₃))
          (C a₁ - C b₁ * X) (C a₂ - C b₂ * X) := by
            simp only [cubicBinaryValue, map_mul]
            ring
    _ = C (-D) ^ 3 * cubicCoefficientPolynomial c₀ c₁ c₂ c₃ := hgeom
    _ = C v * (C k * cubicCoefficientPolynomial c₀ c₁ c₂ c₃) := by
      rw [← map_pow, ← hk, map_mul]
      ring

private theorem cubic_inverse_normalization {R : Type*} [CommRing R]
    (q₀ q₁ q₂ q₃ x y yi : R) (hy : y * yi = 1) :
    (cubicCoefficientPolynomial q₀ q₁ q₂ q₃).eval (x * yi) =
      cubicBinaryValue q₀ q₁ q₂ q₃ x y * yi ^ 3 := by
  simp only [cubicCoefficientPolynomial, eval_add, eval_mul, eval_C, eval_X, eval_pow]
  symm
  calc
    cubicBinaryValue q₀ q₁ q₂ q₃ x y * yi ^ 3 =
        q₀ * (y * yi) ^ 3 + q₁ * (x * yi) * (y * yi) ^ 2 +
          q₂ * (x * yi) ^ 2 * (y * yi) + q₃ * (x * yi) ^ 3 := by
            dsimp [cubicBinaryValue]
            ring
    _ = _ := by rw [hy]; ring

/-- Every actual residue zero specializes the quotient through an
acquired inverse of the second linear denominator. There is no unit
premise on the common value, determinant, leading coefficient or derivative. -/
theorem cubic_quotient_specialization {R : Type*} [CommRing R]
    (φ : ℤ →+* R)
    (c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ q₀ q₁ q₂ q₃ v : ℤ)
    (hv : v ≠ 0) (hdiv : v ∣ (a₁ * b₂ - a₂ * b₁) ^ 2)
    (htransform : cubicPointTransform c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ =
      C v * cubicCoefficientPolynomial q₀ q₁ q₂ q₃)
    (m yi : R)
    (hroot : ((cubicCoefficientPolynomial c₀ c₁ c₂ c₃).map φ).eval m = 0)
    (hinverse : (φ a₂ - φ b₂ * m) * yi = 1) :
    ((cubicCoefficientPolynomial q₀ q₁ q₂ q₃).map φ).eval
      ((φ a₁ - φ b₁ * m) * yi) = 0 := by
  obtain ⟨k, _hk, hclear⟩ := cubic_integral_cleared_identity
    c₀ c₁ c₂ c₃ a₁ b₁ a₂ b₂ q₀ q₁ q₂ q₃ v hv hdiv htransform
  have heval := congrArg (fun p : ℤ[X] => (p.map φ).eval m) hclear
  have hzero : cubicBinaryValue (φ q₀) (φ q₁) (φ q₂) (φ q₃)
      (φ a₁ - φ b₁ * m) (φ a₂ - φ b₂ * m) = 0 := by
    simpa only [cubicBinaryValue, Polynomial.map_add, Polynomial.map_mul,
      Polynomial.map_pow, Polynomial.map_sub, Polynomial.map_C, Polynomial.map_X,
      eval_add, eval_mul, eval_pow, eval_sub, eval_C, eval_X, hroot, mul_zero]
      using heval
  have hmap : (cubicCoefficientPolynomial q₀ q₁ q₂ q₃).map φ =
      cubicCoefficientPolynomial (φ q₀) (φ q₁) (φ q₂) (φ q₃) := by
    simp only [cubicCoefficientPolynomial, Polynomial.map_add, Polynomial.map_mul,
      Polynomial.map_pow, Polynomial.map_C, Polynomial.map_X]
  rw [hmap, cubic_inverse_normalization _ _ _ _ _ _ _ hinverse, hzero, zero_mul]

def cubicDiscriminantValue {R : Type*} [CommRing R]
    (A B C D : R) : R :=
  B ^ 2 * C ^ 2 - 4 * A * C ^ 3 - 4 * B ^ 3 * D -
    27 * A ^ 2 * D ^ 2 + 18 * A * B * C * D

/-- The full discriminant expansion when only the cubic and quadratic
coefficients change. In particular its literal cubic coefficient is
minus four times the cube of the quadratic increment times the constant. -/
theorem cubic_discriminant_shift {R : Type*} [CommRing R]
    (A B C D a b t : R) :
    cubicDiscriminantValue (A + t * a) (B + t * b) C D =
      cubicDiscriminantValue A B C D +
        t * (2 * B * b * C ^ 2 - 4 * a * C ^ 3 - 12 * B ^ 2 * b * D -
          54 * A * a * D ^ 2 + 18 * (a * B + A * b) * C * D) +
        t ^ 2 * (b ^ 2 * C ^ 2 - 12 * B * b ^ 2 * D -
          27 * a ^ 2 * D ^ 2 + 18 * a * b * C * D) -
        4 * b ^ 3 * D * t ^ 3 := by
  dsimp [cubicDiscriminantValue]
  ring

#print axioms cubic_homogeneous_transform
#print axioms cubic_integral_cleared_identity
#print axioms cubic_quotient_specialization
#print axioms cubic_discriminant_shift

end SemiprimeDiscussion
