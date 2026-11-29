import Wimmelbilder.NormalizedRatioUnits
import Wimmelbilder.UnimodularRootFibers

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section Coordinates
variable {I J R : Type*} [DecidableEq I] [DecidableEq J] [CommRing R]

/-- Literal outer-product coordinates of the distinguished constant tensor
force reciprocal constant coordinates and zero off-constant coordinates.
No domain or nonzero-coefficient premise is needed. -/
theorem full_tensor_outer_coordinates (a : I → R) (b : J → R) (i₀ : I) (j₀ : J)
    (h : ∀ i j, a i * b j = if i = i₀ ∧ j = j₀ then 1 else 0) :
    a i₀ * b j₀ = 1 ∧
      (∀ i, a i = if i = i₀ then a i₀ else 0) ∧
      (∀ j, b j = if j = j₀ then b j₀ else 0) := by
  have hunit : a i₀ * b j₀ = 1 := by simpa using h i₀ j₀
  refine ⟨hunit, ?_, ?_⟩
  · intro i
    by_cases hi : i = i₀
    · simp [hi]
    · have hz : a i * b j₀ = 0 := by simpa [hi] using h i j₀
      simp only [ite_eq_right hi]
      calc
        a i = a i * (a i₀ * b j₀) := by rw [hunit, mul_one]
        _ = (a i * b j₀) * a i₀ := by ring
        _ = 0 := by rw [hz, zero_mul]
  · intro j
    by_cases hj : j = j₀
    · simp [hj]
    · have hz : a i₀ * b j = 0 := by simpa [hj] using h i₀ j
      simp only [ite_eq_right hj]
      calc
        b j = (a i₀ * b j₀) * b j := by rw [hunit, one_mul]
        _ = (a i₀ * b j) * b j₀ := by ring
        _ = 0 := by rw [hz, zero_mul]

/-- Actual finite basis reconstructions become scalar constants from the
outer-product coordinate equality, rather than from a supplied support claim. -/
theorem full_tensor_reconstructed_constants
    [Fintype I] [Fintype J]
    {K L : Type*} [CommRing K] [CommRing L]
    (φ : R →+* K) (ψ : R →+* L)
    (a : I → R) (b : J → R) (v : I → K) (w : J → L) (i₀ : I) (j₀ : J)
    (hv : v i₀ = 1) (hw : w j₀ = 1)
    (h : ∀ i j, a i * b j = if i = i₀ ∧ j = j₀ then 1 else 0) :
    (∑ i, φ (a i) * v i) = φ (a i₀) ∧
      (∑ j, ψ (b j) * w j) = ψ (b j₀) := by
  obtain ⟨_hu, ha, hb⟩ := full_tensor_outer_coordinates a b i₀ j₀ h
  constructor
  · calc
      _ = φ (a i₀) * v i₀ := by
        apply Finset.sum_eq_single i₀
        · intro i _hi hne
          have hz : a i = 0 := by simpa [hne] using ha i
          rw [hz, map_zero, zero_mul]
        · intro hi
          exact False.elim (hi (Finset.mem_univ i₀))
      _ = _ := by rw [hv, mul_one]
  · calc
      _ = ψ (b j₀) * w j₀ := by
        apply Finset.sum_eq_single j₀
        · intro j _hj hne
          have hz : b j = 0 := by simpa [hne] using hb j
          rw [hz, map_zero, zero_mul]
        · intro hj
          exact False.elim (hj (Finset.mem_univ j₀))
      _ = _ := by rw [hw, mul_one]

/-- The reconstructed factors have literal inverses given by the opposite
constant coefficient. This is valid in arbitrary coefficient-algebra rings. -/
theorem full_tensor_reconstructed_units
    [Fintype I] [Fintype J]
    {K L : Type*} [CommRing K] [CommRing L]
    (φ : R →+* K) (ψ : R →+* L)
    (a : I → R) (b : J → R) (v : I → K) (w : J → L) (i₀ : I) (j₀ : J)
    (hv : v i₀ = 1) (hw : w j₀ = 1)
    (h : ∀ i j, a i * b j = if i = i₀ ∧ j = j₀ then 1 else 0) :
    IsUnit (∑ i, φ (a i) * v i) ∧ IsUnit (∑ j, ψ (b j) * w j) := by
  obtain ⟨ha, hb⟩ := full_tensor_reconstructed_constants φ ψ a b v w i₀ j₀ hv hw h
  rw [ha, hb]
  have hu := (full_tensor_outer_coordinates a b i₀ j₀ h).1
  have hφ : φ (a i₀) * φ (b j₀) = 1 := by rw [← map_mul, hu, map_one]
  have hψ : ψ (b j₀) * ψ (a i₀) = 1 := by rw [← map_mul, mul_comm, hu, map_one]
  constructor
  · exact ⟨⟨φ (a i₀), φ (b j₀), hφ, by simpa only [mul_comm] using hφ⟩, rfl⟩
  · exact ⟨⟨ψ (b j₀), ψ (a i₀), hψ, by simpa only [mul_comm] using hψ⟩, rfl⟩

end Coordinates

section CommonComponent
variable {G H A : Type*} [Group G] [Group H] [Group A]

private theorem common_component_other_witness (f : G →* A) (g : H →* A)
    (z : {z : G × H // f z.1 * g z.2 = 1}) :
    ∃ y, g y = f z.val.1 := by
  refine ⟨z.val.2⁻¹, ?_⟩
  rw [map_inv]
  calc
    (g z.val.2)⁻¹ = 1 * (g z.val.2)⁻¹ := by rw [one_mul]
    _ = (f z.val.1 * g z.val.2) * (g z.val.2)⁻¹ := by rw [z.property]
    _ = f z.val.1 := by simp [mul_assoc]

/-- The actual kernel of multiplication of two embedded groups is in
bijection with their common image. The second witness is inverted; no
intersection-rank or relation-lattice conclusion is supplied. -/
noncomputable def common_component_kernel_equiv
    (f : G →* A) (g : H →* A)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    {z : G × H // f z.1 * g z.2 = 1} ≃
      {a : A // (∃ x, f x = a) ∧ (∃ y, g y = a)} where
  toFun z := ⟨f z.val.1, ⟨⟨z.val.1, rfl⟩, common_component_other_witness f g z⟩⟩
  invFun a := ⟨(Classical.choose a.property.1, (Classical.choose a.property.2)⁻¹), by
    rw [map_inv, Classical.choose_spec a.property.1, Classical.choose_spec a.property.2]
    exact mul_inv_cancel a.val⟩
  left_inv z := by
    apply Subtype.ext
    apply Prod.ext
    · apply hf
      exact Classical.choose_spec
        (show ∃ x, f x = f z.val.1 from ⟨z.val.1, rfl⟩)
    · apply hg
      rw [map_inv]
      have hy := Classical.choose_spec (common_component_other_witness f g z)
      rw [hy]
      have he : f z.val.1 = (g z.val.2)⁻¹ := by
        calc
          f z.val.1 = (f z.val.1 * g z.val.2) * (g z.val.2)⁻¹ := by simp [mul_assoc]
          _ = (g z.val.2)⁻¹ := by rw [z.property, one_mul]
      rw [he, inv_inv]
  right_inv a := by
    apply Subtype.ext
    exact Classical.choose_spec a.property.1

end CommonComponent

#print axioms full_tensor_outer_coordinates
#print axioms full_tensor_reconstructed_constants
#print axioms full_tensor_reconstructed_units
#print axioms common_component_kernel_equiv

end SemiprimeDiscussion
