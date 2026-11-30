import Wimmelbilder.CubicUnitSpecialization

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite identities for the three-anchor cubic construction.
The first statement derives the extra coefficient divisibility from
the actual two values and acquired Bezout certificates. -/

theorem three_anchor_linear_divisibility
    (h : ℕ → ℤ) (q u₁ u₂ d₁ d₂ r₁ s₁ r₂ s₂ a b c : ℤ)
    (hq : q ≠ 0) (hzero : h 0 = q ^ 2)
    (hunit₁ : u₁ * r₁ + q ^ 2 * s₁ = 1)
    (hunit₂ : u₂ * r₂ + q ^ 2 * s₂ = 1)
    (hcoprime : d₁ * a + d₂ * b + q * c = 1)
    (hvalue₁ : commonBinaryValue h 3 u₁ (q * d₁) = q ^ 2)
    (hvalue₂ : commonBinaryValue h 3 u₂ (q * d₂) = q ^ 2) :
    q ∣ h 1 := by
  have hdiv₁ : q ^ 2 ∣ (q * d₁) ^ 2 := ⟨d₁ ^ 2, by ring⟩
  have hdiv₂ : q ^ 2 ∣ (q * d₂) ^ 2 := ⟨d₂ ^ 2, by ring⟩
  have hz : h 0 = 1 * q ^ 2 := by simpa using hzero
  have hv₁ : commonBinaryValue h 3 u₁ (q * d₁) = 1 * q ^ 2 := by
    simpa using hvalue₁
  have hv₂ : commonBinaryValue h 3 u₂ (q * d₂) = 1 * q ^ 2 := by
    simpa using hvalue₂
  obtain ⟨w₁, hw₁⟩ := common_value_linear_divisibility
    h 3 (by decide) u₁ (q * d₁) (q ^ 2) 1 1 r₁ s₁
    hunit₁ hdiv₁ hz hv₁
  obtain ⟨w₂, hw₂⟩ := common_value_linear_divisibility
    h 3 (by decide) u₂ (q * d₂) (q ^ 2) 1 1 r₂ s₂
    hunit₂ hdiv₂ hz hv₂
  have hc₁ : d₁ * h 1 = q * w₁ := by
    apply mul_left_cancel₀ hq
    calc
      q * (d₁ * h 1) = (q * d₁) * h 1 := by ring
      _ = q ^ 2 * w₁ := hw₁
      _ = q * (q * w₁) := by ring
  have hc₂ : d₂ * h 1 = q * w₂ := by
    apply mul_left_cancel₀ hq
    calc
      q * (d₂ * h 1) = (q * d₂) * h 1 := by ring
      _ = q ^ 2 * w₂ := hw₂
      _ = q * (q * w₂) := by ring
  refine ⟨a * w₁ + b * w₂ + c * h 1, ?_⟩
  calc
    h 1 = (d₁ * a + d₂ * b + q * c) * h 1 := by rw [hcoprime, one_mul]
    _ = a * (d₁ * h 1) + b * (d₂ * h 1) + q * c * h 1 := by ring
    _ = q * (a * w₁ + b * w₂ + c * h 1) := by rw [hc₁, hc₂]; ring

/-- The acquired coefficient divisibility and an actual value q²
give the monic cubic value one by cancellation over the integers. -/
theorem three_anchor_normalized_value
    (q u d B C E : ℤ) (hq : q ≠ 0)
    (hvalue : q ^ 2 * u ^ 3 + (q * B) * u ^ 2 * (q * d) +
      C * u * (q * d) ^ 2 + E * (q * d) ^ 3 = q ^ 2) :
    u ^ 3 + B * u ^ 2 * d + C * u * d ^ 2 + (q * E) * d ^ 3 = 1 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hq)
  calc
    q ^ 2 * (u ^ 3 + B * u ^ 2 * d + C * u * d ^ 2 +
        (q * E) * d ^ 3) =
      q ^ 2 * u ^ 3 + (q * B) * u ^ 2 * (q * d) +
        C * u * (q * d) ^ 2 + E * (q * d) ^ 3 := by ring
    _ = q ^ 2 := hvalue
    _ = q ^ 2 * 1 := by ring

/-- The local cubic congruence follows from the actual normalized
value; it is not an independent assumption of compatibility. -/
theorem three_anchor_local_congruence
    (u d B C E : ℤ)
    (hvalue : u ^ 3 + B * u ^ 2 * d + C * u * d ^ 2 + E * d ^ 3 = 1) :
    d ∣ u ^ 3 - 1 := by
  refine ⟨-(B * u ^ 2 + C * u * d + E * d ^ 2), ?_⟩
  nlinarith only [hvalue]

/-- The monic normalized cubic has the required source zero without
dividing by q or by the content of the original cubic. -/
theorem three_anchor_monic_source_identity {R : Type*} [CommRing R]
    (q B C E x y : R) :
    cubicBinaryValue (q * E) C B 1 (q * x) y =
      q * cubicBinaryValue E C (q * B) (q ^ 2) x y := by
  dsimp [cubicBinaryValue]
  ring

/-- Specialization of the monic cubic needs only the acquired
inverse of the anchor denominator. In particular q may be zero
or a zero divisor in the residue ring. -/
theorem three_anchor_monic_specialization {R : Type*} [CommRing R]
    (q B C E x y yi : R)
    (hroot : q * cubicBinaryValue E C (q * B) (q ^ 2) x y = 0)
    (hinverse : y * yi = 1) :
    (cubicCoefficientPolynomial (q * E) C B 1).eval (q * x * yi) = 0 := by
  have hz : cubicBinaryValue (q * E) C B 1 (q * x) y = 0 := by
    rw [three_anchor_monic_source_identity, hroot]
  have hn :
      (cubicCoefficientPolynomial (q * E) C B 1).eval (q * x * yi) =
        cubicBinaryValue (q * E) C B 1 (q * x) y * yi ^ 3 := by
    simp only [cubicCoefficientPolynomial, Polynomial.eval_add,
      Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_pow]
    symm
    calc
      cubicBinaryValue (q * E) C B 1 (q * x) y * yi ^ 3 =
          (q * E) * (y * yi) ^ 3 +
          C * (q * x * yi) * (y * yi) ^ 2 +
          B * (q * x * yi) ^ 2 * (y * yi) +
          1 * (q * x * yi) ^ 3 := by
            dsimp [cubicBinaryValue]
            ring
      _ = _ := by rw [hinverse]; ring
  rw [hn, hz, zero_mul]

/-- The discriminant of three actual linear factors is the square
of their pairwise determinants. This is the positive quartic
leading coefficient in the three-anchor discriminant pencil. -/
theorem three_linear_cubic_discriminant {R : Type*} [CommRing R]
    (a₀ b₀ a₁ b₁ a₂ b₂ : R) :
    cubicDiscriminantValue
        (b₀ * b₁ * b₂)
        (-(a₀ * b₁ * b₂ + b₀ * a₁ * b₂ + b₀ * b₁ * a₂))
        (a₀ * a₁ * b₂ + a₀ * b₁ * a₂ + b₀ * a₁ * a₂)
        (-a₀ * a₁ * a₂) =
      ((a₀ * b₁ - a₁ * b₀) * (a₀ * b₂ - a₂ * b₀) *
        (a₁ * b₂ - a₂ * b₁)) ^ 2 := by
  dsimp [cubicDiscriminantValue]
  ring

#print axioms three_anchor_linear_divisibility
#print axioms three_anchor_normalized_value
#print axioms three_anchor_local_congruence
#print axioms three_anchor_monic_source_identity
#print axioms three_anchor_monic_specialization
#print axioms three_linear_cubic_discriminant

end SemiprimeDiscussion
