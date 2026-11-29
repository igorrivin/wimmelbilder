import Wimmelbilder.PrimeHelperSelector

namespace SemiprimeDiscussion

set_option autoImplicit false

section Ring
variable {K : Type*} [CommRing K]

/-- The literal completion supplies both a polynomial inverse and the
cross-multiplied ratio, without division or an ideal factorization. -/
theorem normalized_ratio_identities (L₀ Lᵢ A ℓ D : K)
    (h : Lᵢ - L₀ = ℓ * D) :
    (1 - D * Lᵢ * A) * (1 + D * L₀ * A) =
        1 - D ^ 2 * A * (ℓ + L₀ * Lᵢ * A) ∧
      (1 - D * Lᵢ * A) * L₀ = Lᵢ - D * (ℓ + L₀ * Lᵢ * A) := by
  have hL : Lᵢ = L₀ + ℓ * D := by
    calc
      Lᵢ = (Lᵢ - L₀) + L₀ := by ring
      _ = L₀ + ℓ * D := by rw [h]; ring
  rw [hL]
  constructor <;> ring

/-- At an actual zero of the completion, the displayed expressions
are mutual inverses and the first has the stated ratio equation. -/
theorem normalized_ratio_at_zero (L₀ Lᵢ A ℓ D : K)
    (h : Lᵢ - L₀ = ℓ * D) (hF : ℓ + L₀ * Lᵢ * A = 0) :
    (1 - D * Lᵢ * A) * (1 + D * L₀ * A) = 1 ∧
      (1 - D * Lᵢ * A) * L₀ = Lᵢ := by
  simpa only [hF, mul_zero, sub_zero] using
    normalized_ratio_identities L₀ Lᵢ A ℓ D h

/-- An explicit unit in the ambient commutative ring; the ring may be
an integral polynomial quotient. -/
theorem normalized_ratio_isUnit (L₀ Lᵢ A ℓ D : K)
    (h : Lᵢ - L₀ = ℓ * D) (hF : ℓ + L₀ * Lᵢ * A = 0) :
    IsUnit (1 - D * Lᵢ * A) := by
  have huv := (normalized_ratio_at_zero L₀ Lᵢ A ℓ D h hF).1
  exact ⟨⟨1 - D * Lᵢ * A, 1 + D * L₀ * A, huv,
    by simpa only [mul_comm] using huv⟩, rfl⟩

/-- A map that sends the denominator to one sends the acquired unit
to the numerator image. All equalities follow from the completion. -/
theorem normalized_ratio_specialization
    {R : Type*} [CommRing R] (φ : K →+* R)
    (L₀ Lᵢ A ℓ D : K) (r : R)
    (h : Lᵢ - L₀ = ℓ * D) (hF : ℓ + L₀ * Lᵢ * A = 0)
    (hL₀ : φ L₀ = 1) (hLᵢ : φ Lᵢ = r) :
    φ (1 - D * Lᵢ * A) = r := by
  have heq := congrArg φ (normalized_ratio_at_zero L₀ Lᵢ A ℓ D h hF).2
  simpa only [map_mul, hL₀, hLᵢ, mul_one] using heq

end Ring
end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.normalized_ratio_identities
#print axioms SemiprimeDiscussion.normalized_ratio_at_zero
#print axioms SemiprimeDiscussion.normalized_ratio_isUnit
#print axioms SemiprimeDiscussion.normalized_ratio_specialization
