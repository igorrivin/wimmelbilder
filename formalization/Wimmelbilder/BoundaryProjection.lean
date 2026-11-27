import Wimmelbilder.WorklistGenerators

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Boundary substitutions need not be injective or surjective. An affine
    combination of ambient multiplication operators suffices to lift every
    reached low boundary row into any stable ambient extension. Boolean
    substitution, preimage-basis acquisition, flatness dimensions and costs
    are separate ordinary constructions, not formalized by this module. -/

section Boundary

variable {K V W I J : Type*} [Semiring K]
  [AddCommMonoid V] [Module K V] [AddCommMonoid W] [Module K W]
  [Fintype I]

/-- Affine compatibility of multiplication lifts a whole boundary
    prolongation into the ambient prolongation of its image. -/
theorem boundary_projection_prolong_le
    (projection : W →ₗ[K] V)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (forms : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, projection (g j x) = constant • projection x +
        ∑ i, coefficient i • f i (projection x))
    (S : Submodule K W) :
    (worklistProlong g S).map projection ≤ worklistProlong f (S.map projection) := by
  have hle : worklistProlong g S ≤
      (worklistProlong f (S.map projection)).comap projection := by
    refine sup_le ?_ (iSup_le fun j => ?_)
    · intro x hx
      exact (show S.map projection ≤ worklistProlong f (S.map projection)
        from le_sup_left) ⟨x, hx, rfl⟩
    · rintro y ⟨x, hx, rfl⟩
      obtain ⟨constant, coefficient, hform⟩ := forms j
      change projection (g j x) ∈ worklistProlong f (S.map projection)
      rw [hform x]
      exact worklist_affine_operator_mem f (S.map projection) (projection x)
        ⟨x, hx, rfl⟩ constant coefficient
  rintro y ⟨x, hx, rfl⟩
  exact hle hx

/-- The low preimage of an ambient stable space is boundary-stable.
    Only low-degree preservation and affine multiplication compatibility
    are needed; no lifting of every ambient row is assumed. -/
theorem boundary_projection_preimage_fixed
    (projection : W →ₗ[K] V)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (low : Submodule K V) (boundaryLow : Submodule K W)
    (low_preserved : boundaryLow.map projection ≤ low)
    (forms : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, projection (g j x) = constant • projection x +
        ∑ i, coefficient i • f i (projection x))
    (R : Submodule K V) (fixed : worklistLowStep low f R = R) :
    worklistLowStep boundaryLow g (boundaryLow ⊓ R.comap projection) =
      boundaryLow ⊓ R.comap projection := by
  let P : Submodule K W := boundaryLow ⊓ R.comap projection
  have image_le : P.map projection ≤ R := by
    rintro y ⟨x, hx, rfl⟩
    exact hx.2
  have prolong_le : worklistProlong f (P.map projection) ≤ worklistProlong f R :=
    sup_le_sup image_le (iSup_mono fun _ => Submodule.map_mono image_le)
  apply le_antisymm
  · intro x hx
    have hin : projection x ∈ worklistProlong f R :=
      prolong_le (boundary_projection_prolong_le projection f g forms P ⟨x, hx.1, rfl⟩)
    have hlow : projection x ∈ low := low_preserved ⟨x, hx.2, rfl⟩
    have hR : projection x ∈ R := by
      have h : projection x ∈ worklistLowStep low f R := ⟨hin, hlow⟩
      simpa only [fixed] using h
    exact ⟨hx.2, hR⟩
  · intro x hx
    exact ⟨(show P ≤ worklistProlong g P from le_sup_left) hx, hx.1⟩

/-- Every reached low boundary consequence lifts into every stable
    ambient extension of the initial images. This applies also before
    the boundary queue finishes; it makes no capped-cost comparison. -/
theorem boundary_projection_reached_low_lift
    (projection : W →ₗ[K] V)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (low : Submodule K V) (boundaryLow : Submodule K W)
    (low_preserved : boundaryLow.map projection ≤ low)
    (forms : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, projection (g j x) = constant • projection x +
        ∑ i, coefficient i • f i (projection x))
    (initial S : Submodule K W) (input_low : initial ≤ boundaryLow)
    (reach : WorklistReach boundaryLow g initial S)
    (R : Submodule K V) (contains : initial.map projection ≤ R)
    (fixed : worklistLowStep low f R = R) :
    (S ⊓ boundaryLow).map projection ≤ R := by
  have hcontains : initial ≤ boundaryLow ⊓ R.comap projection := by
    intro x hx
    exact ⟨input_low hx, contains ⟨x, hx, rfl⟩⟩
  have hfixed := boundary_projection_preimage_fixed projection f g low boundaryLow
    low_preserved forms R fixed
  have hle := worklist_low_le_stable boundaryLow g initial S
    (boundaryLow ⊓ R.comap projection) reach hcontains hfixed
  rintro y ⟨x, hx, rfl⟩
  exact (hle hx).2

/-- Sound evaluation pulls back along the boundary substitution.
    The evaluation compatibility is supplied at the same assignment. -/
theorem boundary_projection_vanishing
    (projection : W →ₗ[K] V) (evaluation : V →ₗ[K] K)
    (boundaryEvaluation : W →ₗ[K] K)
    (same_assignment : ∀ x, boundaryEvaluation x = evaluation (projection x))
    (R : Submodule K V) (vanishes : R ≤ LinearMap.ker evaluation)
    (boundaryLow : Submodule K W) :
    boundaryLow ⊓ R.comap projection ≤ LinearMap.ker boundaryEvaluation := by
  intro x hx
  change boundaryEvaluation x = 0
  rw [same_assignment x]
  exact vanishes hx.2

#print axioms boundary_projection_prolong_le
#print axioms boundary_projection_preimage_fixed
#print axioms boundary_projection_reached_low_lift
#print axioms boundary_projection_vanishing

end Boundary
end SemiprimeDiscussion
