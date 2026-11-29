import Mathlib.Algebra.GroupWithZero.Units.Fintype
import Mathlib.Algebra.Ring.Units
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- A literal inverse identifies the unique slope on which the affine edge vanishes. -/
theorem support_affine_zero_iff {R : Type*} [CommRing R]
    (a b h : R) (hab : a * b = 1) : a * h + 1 = 0 ↔ h = -b := by
  constructor
  · intro hz
    have hb : b * (a * h + 1) = 0 := by rw [hz, mul_zero]
    have he : b * (a * h + 1) = h + b := by
      calc
        _ = (a * b) * h + b := by ring
        _ = h + b := by rw [hab, one_mul]
    rw [he] at hb
    exact eq_neg_of_add_eq_zero_left hb
  · intro hh
    rw [hh, mul_neg, hab, neg_add_cancel]

/-- Once a scalar vanishes in the residue ring, all its affine edges equal one. -/
theorem support_zero_multiplier_edges {R I : Type*} [CommRing R]
    (a : R) (h : I → R) (ha : a = 0) : ∀ i, a * h i + 1 = 1 := by
  intro i
  rw [ha, zero_mul, zero_add]

section CollisionSets

variable {I R : Type*} [LinearOrder I] [CommRing R] [DecidableEq R]

/-- One orientation of each unordered pair with an equal unit slope. -/
noncomputable def supportCollisionPairs (s : Finset I) (h : I → R) :
    Finset (I × I) := by
  classical
  exact (s ×ˢ s).filter fun ij =>
    ij.1 < ij.2 ∧ h ij.1 = h ij.2 ∧ IsUnit (h ij.1)

/-- Actual unit residue values occurring at two distinct index labels. -/
noncomputable def supportRepeatedSlopes (s : Finset I) (h : I → R) : Finset R := by
  classical
  exact (s.image h).filter fun v => IsUnit v ∧
    ∃ i ∈ s, ∃ j ∈ s, i < j ∧ h i = v ∧ h j = v

private theorem support_mem_repeated (s : Finset I) (h : I → R) (v : R) :
    v ∈ supportRepeatedSlopes s h ↔ v ∈ s.image h ∧ IsUnit v ∧
      ∃ i ∈ s, ∃ j ∈ s, i < j ∧ h i = v ∧ h j = v := by
  classical
  simp only [supportRepeatedSlopes, Finset.mem_filter]

/-- Every repeated unit class is realized by an actual colliding pair, and conversely. -/
theorem support_collision_image (s : Finset I) (h : I → R) :
    (supportCollisionPairs s h).image (fun ij => h ij.1) =
      supportRepeatedSlopes s h := by
  classical
  ext v
  constructor
  · intro hv
    obtain ⟨⟨i, j⟩, hij, hiv⟩ := Finset.mem_image.mp hv
    obtain ⟨hmem, hlt, heq, hunit⟩ := Finset.mem_filter.mp hij
    obtain ⟨hi, hj⟩ := Finset.mem_product.mp hmem
    apply (support_mem_repeated s h v).mpr
    refine ⟨Finset.mem_image.mpr ⟨i, hi, hiv⟩, ?_⟩
    exact ⟨hiv ▸ hunit, i, hi, j, hj, hlt, hiv, heq.symm.trans hiv⟩
  · intro hv
    obtain ⟨_himage, hunit, i, hi, j, hj, hlt, hiv, hjv⟩ :=
      (support_mem_repeated s h v).mp hv
    apply Finset.mem_image.mpr
    refine ⟨(i, j), ?_, hiv⟩
    apply Finset.mem_filter.mpr
    exact ⟨Finset.mem_product.mpr ⟨hi, hj⟩, hlt,
      hiv.trans hjv.symm, hiv.symm ▸ hunit⟩

/-- The number of actual repeated unit residues is at most the unordered collision count. -/
theorem support_repeated_card_le_pairs (s : Finset I) (h : I → R) :
    (supportRepeatedSlopes s h).card ≤ (supportCollisionPairs s h).card := by
  classical
  rw [← support_collision_image]
  exact Finset.card_image_le

/-- Actual unit multipliers for which at least two labeled affine edges vanish. -/
noncomputable def supportBadUnits [Fintype R]
    (s : Finset I) (h : I → R) : Finset Rˣ := by
  classical
  exact Finset.univ.filter fun a =>
    ∃ i ∈ s, ∃ j ∈ s, i < j ∧
      (a : R) * h i + 1 = 0 ∧ (a : R) * h j + 1 = 0

/-- Negative inversion is the actual bijective residue correspondence, so the
bad unit multipliers have exactly the repeated-unit-slope count. -/
theorem support_bad_units_exact_count [Fintype R]
    (s : Finset I) (h : I → R) :
    (supportBadUnits s h).image (fun a => -((a⁻¹ : Rˣ) : R)) =
        supportRepeatedSlopes s h ∧
      (supportBadUnits s h).card = (supportRepeatedSlopes s h).card := by
  classical
  have himage : (supportBadUnits s h).image (fun a => -((a⁻¹ : Rˣ) : R)) =
      supportRepeatedSlopes s h := by
    ext v
    constructor
    · intro hv
      obtain ⟨a, ha, hav⟩ := Finset.mem_image.mp hv
      obtain ⟨_ha, i, hi, j, hj, hlt, hzi, hzj⟩ := Finset.mem_filter.mp ha
      have hia := (support_affine_zero_iff (a : R) (↑(a⁻¹) : R) (h i)
        (by simp)).mp hzi
      have hja := (support_affine_zero_iff (a : R) (↑(a⁻¹) : R) (h j)
        (by simp)).mp hzj
      have hiv : h i = v := hia.trans hav
      have hjv : h j = v := hja.trans hav
      apply (support_mem_repeated s h v).mpr
      refine ⟨Finset.mem_image.mpr ⟨i, hi, hiv⟩, ?_⟩
      refine ⟨?_, i, hi, j, hj, hlt, hiv, hjv⟩
      exact hav ▸ (a⁻¹).isUnit.neg
    · intro hv
      obtain ⟨_himage, hunit, i, hi, j, hj, hlt, hiv, hjv⟩ :=
        (support_mem_repeated s h v).mp hv
      obtain ⟨u, hu⟩ := hunit
      let a : Rˣ := -(u⁻¹)
      have hav : -((a⁻¹ : Rˣ) : R) = v := by simp [a, hu]
      apply Finset.mem_image.mpr
      refine ⟨a, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, hav⟩
      refine ⟨i, hi, j, hj, hlt, ?_, ?_⟩
      · apply (support_affine_zero_iff (a : R) (↑(a⁻¹) : R) (h i) (by simp)).mpr
        exact hiv.trans hav.symm
      · apply (support_affine_zero_iff (a : R) (↑(a⁻¹) : R) (h j) (by simp)).mpr
        exact hjv.trans hav.symm
  refine ⟨himage, ?_⟩
  rw [← himage]
  symm
  apply Finset.card_image_of_injective
  intro a b hab
  apply inv_injective
  apply Units.ext
  exact neg_injective hab

end CollisionSets

#print axioms support_affine_zero_iff
#print axioms support_zero_multiplier_edges
#print axioms support_collision_image
#print axioms support_repeated_card_le_pairs
#print axioms support_bad_units_exact_count

end SemiprimeDiscussion
