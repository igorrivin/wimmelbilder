import Wimmelbilder.PrimeHelperSelector

namespace SemiprimeDiscussion

open scoped BigOperators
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

/-- Normalize a new numerator without assuming that it is already a
factor of the completion product. The quotient identity is literal. -/
theorem normalized_offset_identity (R Q A ℓ D : K)
    (h : Q - R = ℓ * D) :
    (1 - D * A) * R = Q - D * (ℓ + R * A) := by
  have hQ : Q = R + ℓ * D := by
    calc
      Q = (Q - R) + R := by ring
      _ = R + ℓ * D := by rw [h]; ring
  rw [hQ]
  ring

/-- An actual integer inverse column for the multiplication coordinates
constructs an inverse element, without assuming the desired unit law. -/
theorem normalized_coordinate_inverse
    {I : Type*} [Fintype I] [DecidableEq I]
    (basis : I → K) (i₀ : I) (u : K)
    (M : I → I → ℤ) (v : I → ℤ)
    (hb : basis i₀ = 1)
    (ha : ∀ j, u * basis j = ∑ i, (M i j : K) * basis i)
    (hc : ∀ i, (∑ j, M i j * v j) = if i = i₀ then 1 else 0) :
    u * (∑ j, (v j : K) * basis j) = 1 := by
  have hcast (i : I) : (∑ j, (M i j : K) * (v j : K)) =
      if i = i₀ then 1 else 0 := by
    have he := congrArg (fun z : ℤ => (z : K)) (hc i)
    simpa using he
  calc
    _ = ∑ j, (v j : K) * (u * basis j) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _hj
      ring
    _ = ∑ j, ∑ i, ((M i j : K) * (v j : K)) * basis i := by
      apply Finset.sum_congr rfl
      intro j _hj
      rw [ha j, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _hi
      ring
    _ = ∑ i, ∑ j, ((M i j : K) * (v j : K)) * basis i := Finset.sum_comm
    _ = ∑ i, (∑ j, (M i j : K) * (v j : K)) * basis i := by
      apply Finset.sum_congr rfl
      intro i _hi
      exact (Finset.sum_mul _ _ _).symm
    _ = 1 := by simp_rw [hcast]; simp [hb]

/-- The computed integer inverse column gives an actual unit, including
when the coordinates describe an integral polynomial order. -/
theorem normalized_coordinate_isUnit
    {I : Type*} [Fintype I] [DecidableEq I]
    (basis : I → K) (i₀ : I) (u : K)
    (M : I → I → ℤ) (v : I → ℤ)
    (hb : basis i₀ = 1)
    (ha : ∀ j, u * basis j = ∑ i, (M i j : K) * basis i)
    (hc : ∀ i, (∑ j, M i j * v j) = if i = i₀ then 1 else 0) :
    IsUnit u := by
  have huv := normalized_coordinate_inverse basis i₀ u M v hb ha hc
  exact ⟨⟨u, ∑ j, (v j : K) * basis j, huv,
    by simpa only [mul_comm] using huv⟩, rfl⟩

end Ring
end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.normalized_ratio_identities
#print axioms SemiprimeDiscussion.normalized_ratio_at_zero
#print axioms SemiprimeDiscussion.normalized_ratio_isUnit
#print axioms SemiprimeDiscussion.normalized_ratio_specialization
#print axioms SemiprimeDiscussion.normalized_offset_identity
#print axioms SemiprimeDiscussion.normalized_coordinate_inverse
#print axioms SemiprimeDiscussion.normalized_coordinate_isUnit
