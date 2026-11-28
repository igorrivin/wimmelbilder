import Wimmelbilder.OneHotPrefixReadout
import Mathlib.Algebra.BigOperators.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Exact finite moment compression of actual coefficient/value pairs.
The same weights act on both coordinates. No rank preservation, random
law or algorithmic complexity is assumed by the soundness statements. -/

abbrev AffineCoefficientRow (V R : Type*) := (V → R) × R

def affineResidual {V R : Type*} [Fintype V] [CommRing R] (x : V → R) :
    AffineCoefficientRow V R →ₗ[R] R where
  toFun row := (∑ v, row.1 v * x v) - row.2
  map_add' a b := by
    change (∑ v, (a.1 v + b.1 v) * x v) - (a.2 + b.2) = _
    simp only [add_mul, Finset.sum_add_distrib]
    exact add_sub_add_comm _ _ _ _
  map_smul' c row := by
    change (∑ v, (c * row.1 v) * x v) - c * row.2 =
      c * ((∑ v, row.1 v * x v) - row.2)
    simp only [mul_assoc, ← Finset.mul_sum, mul_sub]

def momentAffineRow {J V R : Type*} [Fintype J] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R)
    (degree : ℕ) : AffineCoefficientRow V R :=
  ∑ j, (delta j * alpha j ^ degree) • source j

/-- This is the explicit same-weight coefficient and RHS formula,
including zero alpha and degree zero. -/
theorem moment_affine_coordinates
    {J V R : Type*} [Fintype J] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R)
    (degree : ℕ) :
    (∀ v, (momentAffineRow source alpha delta degree).1 v =
      ∑ j, delta j * alpha j ^ degree * (source j).1 v) ∧
    (momentAffineRow source alpha delta degree).2 =
      ∑ j, delta j * alpha j ^ degree * (source j).2 := by
  classical
  have hcoords (s : Finset J) :
      (∀ v, (∑ j ∈ s, (delta j * alpha j ^ degree) • source j).1 v =
        ∑ j ∈ s, delta j * alpha j ^ degree * (source j).1 v) ∧
      (∑ j ∈ s, (delta j * alpha j ^ degree) • source j).2 =
        ∑ j ∈ s, delta j * alpha j ^ degree * (source j).2 := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert j s hj ih =>
        constructor
        · intro v
          rw [Finset.sum_insert hj, Finset.sum_insert hj]
          change (delta j * alpha j ^ degree) * (source j).1 v +
            (∑ k ∈ s, (delta k * alpha k ^ degree) • source k).1 v = _
          rw [ih.1 v]
        · rw [Finset.sum_insert hj, Finset.sum_insert hj]
          change (delta j * alpha j ^ degree) * (source j).2 +
            (∑ k ∈ s, (delta k * alpha k ^ degree) • source k).2 = _
          rw [ih.2]
  exact hcoords Finset.univ

/-- Applying the actual affine residual to a moment row is exactly the
same moment of original residuals, not an assumed row-space inclusion. -/
theorem moment_affine_residual
    {J V R : Type*} [Fintype J] [Fintype V] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R)
    (degree : ℕ) (x : V → R) :
    affineResidual x (momentAffineRow source alpha delta degree) =
      ∑ j, (delta j * alpha j ^ degree) * affineResidual x (source j) := by
  simp only [momentAffineRow, map_sum, map_smul, smul_eq_mul]

theorem moment_affine_preserves_solution
    {J V R : Type*} [Fintype J] [Fintype V] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R)
    (x : V → R) (hsource : ∀ j, affineResidual x (source j) = 0) (degree : ℕ) :
    affineResidual x (momentAffineRow source alpha delta degree) = 0 := by
  rw [moment_affine_residual]
  simp [hsource]

/-- Every retained moment row and all of its combinations belong to
the original augmented row span. This inclusion is derived from the
actual finite moments for every choice of weights. -/
theorem moment_affine_span_le
    {J V R : Type*} [Fintype J] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R) (count : ℕ) :
    Submodule.span R (Set.range (fun i : Fin count => momentAffineRow source alpha delta i)) ≤
      Submodule.span R (Set.range source) := by
  apply Submodule.span_le.mpr
  rintro row ⟨i, rfl⟩
  unfold momentAffineRow
  apply Submodule.sum_mem
  intro j _
  apply Submodule.smul_mem
  exact Submodule.subset_span ⟨j, rfl⟩

/-- Every original affine solution satisfies every row derived from
the retained moment span, including a rank-deficient draw. -/
theorem moment_affine_span_solution
    {J V R : Type*} [Fintype J] [Fintype V] [CommRing R]
    (source : J → AffineCoefficientRow V R) (alpha delta : J → R) (count : ℕ)
    (x : V → R) (hsource : ∀ j, affineResidual x (source j) = 0)
    (row : AffineCoefficientRow V R)
    (hrow : row ∈ Submodule.span R
      (Set.range (fun i : Fin count => momentAffineRow source alpha delta i))) :
    affineResidual x row = 0 := by
  have horiginal := moment_affine_span_le source alpha delta count hrow
  clear hrow
  induction horiginal using Submodule.span_induction with
  | mem row hrow => obtain ⟨j, rfl⟩ := hrow; exact hsource j
  | zero => exact map_zero _
  | add a b ha hb iha ihb => simp only [map_add, iha, ihb, add_zero]
  | smul c a ha ih => simp only [map_smul, ih, smul_zero]

def affineScalarMap {V R F : Type*} [CommRing R] [CommRing F]
    (embed : R →+* F) (row : AffineCoefficientRow V R) : AffineCoefficientRow V F :=
  (fun v => embed (row.1 v), embed row.2)

theorem affine_residual_scalar_map
    {V R F : Type*} [Fintype V] [CommRing R] [CommRing F]
    (embed : R →+* F) (row : AffineCoefficientRow V R) (x : V → R) :
    affineResidual (fun v => embed (x v)) (affineScalarMap embed row) =
      embed (affineResidual x row) := by
  simp [affineResidual, affineScalarMap, map_sub, map_sum, map_mul]

/-- The augmented row for the actual affine target relation
sum_i lambda_i*(constant_i + weights_i dot x) = answer. -/
def affineTargetRelationRow {I V R : Type*} [Fintype I] [CommRing R]
    (weights : I → V → R) (constants coeff : I → R) (answer : R) :
    AffineCoefficientRow V R :=
  (∑ i, coeff i • (weights i, -constants i)) + (0, answer)

theorem affine_target_relation_residual
    {I V R : Type*} [Fintype I] [Fintype V] [CommRing R]
    (weights : I → V → R) (constants coeff : I → R) (answer : R) (x : V → R) :
    affineResidual x (affineTargetRelationRow weights constants coeff answer) =
      (∑ i, coeff i * (constants i + ∑ v, weights i v * x v)) - answer := by
  simp only [affineTargetRelationRow, map_add, map_sum, map_smul, smul_eq_mul]
  simp [affineResidual, sub_eq_add_neg, add_comm]

/-- Sound binary readout through an actual injective field embedding.
Both coefficients and original RHS values are embedded and compressed;
the target is a binary affine relation. No rank or probability premise
is required for this conclusion. -/
theorem moment_affine_binary_target_sound
    {J I V F : Type*} [Fintype J] [Fintype I] [Fintype V] [CommRing F]
    (embed : ZMod 2 →+* F) (hinjective : Function.Injective embed)
    (source : J → AffineCoefficientRow V (ZMod 2)) (alpha delta : J → F) (count : ℕ)
    (x : V → ZMod 2) (hsource : ∀ j, affineResidual x (source j) = 0)
    (weights : I → V → ZMod 2) (constants coeff : I → ZMod 2) (answer : ZMod 2)
    (hrow : affineScalarMap embed (affineTargetRelationRow weights constants coeff answer) ∈
      Submodule.span F (Set.range (fun i : Fin count =>
        momentAffineRow (fun j => affineScalarMap embed (source j)) alpha delta i))) :
    (∑ i, coeff i * (constants i + oneHotPairing (weights i) x)) = answer := by
  have hsourceF : ∀ j,
      affineResidual (fun v => embed (x v)) (affineScalarMap embed (source j)) = 0 := by
    intro j
    rw [affine_residual_scalar_map, hsource j, map_zero]
  have hres := moment_affine_span_solution (fun j => affineScalarMap embed (source j))
    alpha delta count (fun v => embed (x v)) hsourceF _ hrow
  rw [affine_residual_scalar_map] at hres
  have hbinary : affineResidual x (affineTargetRelationRow weights constants coeff answer) = 0 :=
    hinjective (hres.trans (map_zero embed).symm)
  rw [affine_target_relation_residual] at hbinary
  exact sub_eq_zero.mp hbinary

#print axioms moment_affine_coordinates
#print axioms moment_affine_residual
#print axioms moment_affine_preserves_solution
#print axioms moment_affine_span_le
#print axioms moment_affine_span_solution
#print axioms affine_residual_scalar_map
#print axioms affine_target_relation_residual
#print axioms moment_affine_binary_target_sound

end SemiprimeDiscussion
