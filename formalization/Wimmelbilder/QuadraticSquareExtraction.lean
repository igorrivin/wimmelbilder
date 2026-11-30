import Wimmelbilder.QuadraticNormCoordinates

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact square extraction in quadratic coordinates. These statements
check the norm test, the nonzero-real-coordinate reconstruction, and
the exceptional zero-second-coordinate branches. They do not assert
an algorithm for acquiring a useful square or a complexity bound. -/

/-- Squaring in the quadratic coordinate algebra with generator squared D. -/
def quadraticPairSquare {R : Type*} [CommRing R]
    (D : R) (z : R × R) : R × R :=
  quadraticPairMul D z z

theorem quadratic_pair_square_coordinates {R : Type*} [CommRing R]
    (D u v : R) :
    quadraticPairSquare D (u, v) = (u ^ 2 + D * v ^ 2, 2 * u * v) := by
  ext <;> simp only [quadraticPairSquare, quadraticPairMul] <;> ring

/-- A quadratic square has a scalar-square norm. -/
theorem quadratic_square_norm_identity {R : Type*} [CommRing R]
    (D u v : R) :
    (u ^ 2 + D * v ^ 2) ^ 2 - D * (2 * u * v) ^ 2 =
      (u ^ 2 - D * v ^ 2) ^ 2 := by
  ring

/-- Coordinate equations for an actual square root. -/
def QuadraticHasSquareRoot {F : Type*} [Field F] (D A B : F) : Prop :=
  ∃ u v : F, u ^ 2 + D * v ^ 2 = A ∧ 2 * u * v = B

/-- Necessity of the scalar norm square and the selected half-sum square. -/
theorem quadratic_square_extraction_necessary {F : Type*} [Field F]
    (D A B u v : F) (htwo : (2 : F) ≠ 0)
    (hA : u ^ 2 + D * v ^ 2 = A) (hB : 2 * u * v = B) :
    (u ^ 2 - D * v ^ 2) ^ 2 = A ^ 2 - D * B ^ 2 ∧
      u ^ 2 = (A + (u ^ 2 - D * v ^ 2)) / 2 := by
  constructor
  · rw [← hA, ← hB]
    exact (quadratic_square_norm_identity D u v).symm
  · rw [← hA]
    field_simp [htwo]
    ring

/-- The acquired half-sum root and nonzero denominator reconstruct a
literal quadratic square root; the scalar norm condition is sufficient. -/
theorem quadratic_square_extraction_reconstruction {F : Type*} [Field F]
    (D A B q u : F) (htwo : (2 : F) ≠ 0) (hu0 : u ≠ 0)
    (hq : q ^ 2 = A ^ 2 - D * B ^ 2)
    (hu : u ^ 2 = (A + q) / 2) :
    u ^ 2 + D * (B / (2 * u)) ^ 2 = A ∧
      2 * u * (B / (2 * u)) = B := by
  have htwo_u : 2 * u ^ 2 = A + q := by
    rw [hu]
    field_simp [htwo]
  have hqform : q = 2 * u ^ 2 - A := by
    calc
      q = (A + q) - A := by ring
      _ = 2 * u ^ 2 - A := by rw [htwo_u]
  have hDB : D * B ^ 2 = 4 * u ^ 2 * (A - u ^ 2) := by
    calc
      D * B ^ 2 = A ^ 2 - (A ^ 2 - D * B ^ 2) := by ring
      _ = A ^ 2 - q ^ 2 := by rw [hq]
      _ = 4 * u ^ 2 * (A - u ^ 2) := by rw [hqform]; ring
  constructor
  · field_simp [htwo, hu0]
    rw [hDB]
    ring
  · field_simp [htwo, hu0]

/-- Away from zero second coordinate, the scalar test and reconstruction
are complete, including the required nonzero half-sum root. -/
theorem quadratic_square_extraction_iff {F : Type*} [Field F]
    (D A B : F) (htwo : (2 : F) ≠ 0) (hB0 : B ≠ 0) :
    QuadraticHasSquareRoot D A B ↔
      ∃ q u : F, q ^ 2 = A ^ 2 - D * B ^ 2 ∧
        u ^ 2 = (A + q) / 2 ∧ u ≠ 0 := by
  constructor
  · rintro ⟨u, v, hA, hB⟩
    obtain ⟨hnorm, hhalf⟩ :=
      quadratic_square_extraction_necessary D A B u v htwo hA hB
    refine ⟨u ^ 2 - D * v ^ 2, u, hnorm, hhalf, ?_⟩
    intro hu0
    apply hB0
    rw [← hB, hu0]
    ring
  · rintro ⟨q, u, hnorm, hhalf, hu0⟩
    exact ⟨u, B / (2 * u),
      quadratic_square_extraction_reconstruction D A B q u htwo hu0 hnorm hhalf⟩

/-- If the second coordinate vanishes, the square root has one zero
coordinate. This form does not require nonzero D. -/
theorem quadratic_square_zero_second_iff {F : Type*} [Field F]
    (D A : F) (htwo : (2 : F) ≠ 0) :
    QuadraticHasSquareRoot D A 0 ↔
      (∃ u : F, u ^ 2 = A) ∨ ∃ v : F, D * v ^ 2 = A := by
  constructor
  · rintro ⟨u, v, hA, hB⟩
    have huv : u * v = 0 := by
      apply (mul_eq_zero.mp (show (2 : F) * (u * v) = 0 by
        simpa only [mul_assoc] using hB)).resolve_left htwo
    rcases mul_eq_zero.mp huv with hu | hv
    · right
      refine ⟨v, ?_⟩
      simpa only [hu, zero_pow (by decide : 2 ≠ 0), zero_add] using hA
    · left
      refine ⟨u, ?_⟩
      simpa only [hv, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero] using hA
  · rintro (⟨u, hu⟩ | ⟨v, hv⟩)
    · exact ⟨u, 0, by simpa using hu, by ring⟩
    · exact ⟨0, v, by simpa using hv, by ring⟩

/-- The two scalar branches are A and A/D when D is nonzero. -/
theorem quadratic_square_zero_second_div_iff {F : Type*} [Field F]
    (D A : F) (htwo : (2 : F) ≠ 0) (hD : D ≠ 0) :
    QuadraticHasSquareRoot D A 0 ↔
      (∃ u : F, u ^ 2 = A) ∨ ∃ v : F, v ^ 2 = A / D := by
  rw [quadratic_square_zero_second_iff D A htwo]
  constructor
  · rintro (hu | ⟨v, hv⟩)
    · exact Or.inl hu
    · right
      refine ⟨v, ?_⟩
      apply (eq_div_iff hD).mpr
      simpa only [mul_comm] using hv
  · rintro (hu | ⟨v, hv⟩)
    · exact Or.inl hu
    · right
      refine ⟨v, ?_⟩
      have heq := (eq_div_iff hD).mp hv
      simpa only [mul_comm] using heq

/-- Specialization of the quadratic generator transports the coordinate
square to an actual square in the target ring. -/
theorem quadratic_square_specialization
    {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (D u v : R) (δ : S) (hδ : δ ^ 2 = φ D) :
    (φ u + φ v * δ) ^ 2 =
      φ (u ^ 2 + D * v ^ 2) + φ (2 * u * v) * δ := by
  simp only [map_add, map_mul, map_pow, map_ofNat]
  rw [← hδ]
  ring

#print axioms quadratic_pair_square_coordinates
#print axioms quadratic_square_norm_identity
#print axioms quadratic_square_extraction_necessary
#print axioms quadratic_square_extraction_reconstruction
#print axioms quadratic_square_extraction_iff
#print axioms quadratic_square_zero_second_iff
#print axioms quadratic_square_zero_second_div_iff
#print axioms quadratic_square_specialization

end SemiprimeDiscussion
