import Wimmelbilder.QuadraticWorklist

namespace SemiprimeDiscussion

/-! The linear lifting step used when eliminating known affine equations.
    Identification of polynomial kernel pieces with affine-ideal multiples
    remains an ordinary argument. No acquisition or cost bound is assumed. -/

section Projection

variable {K V W I J : Type*} [Ring K]
  [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- A kernel contained in the current higher space permits every low
    projected row to be lifted back to an actually low current row. -/
theorem filtered_map_intersection
    (projection : V →ₗ[K] W) (S low higher : Submodule K V)
    (space_bound : S ≤ higher) (low_bound : low ≤ higher)
    (kernel_available : LinearMap.ker projection ⊓ higher ≤ S) :
    (S ⊓ low).map projection = S.map projection ⊓ low.map projection := by
  apply le_antisymm
  · rintro z ⟨x, hx, rfl⟩
    exact ⟨⟨x, hx.1, rfl⟩, ⟨x, hx.2, rfl⟩⟩
  · rintro z ⟨⟨x, hx, hpx⟩, ⟨y, hy, hpy⟩⟩
    have hzero : projection (x-y) = 0 := by simp [map_sub, hpx, hpy]
    have hdiff : x-y ∈ S := kernel_available
      ⟨hzero, higher.sub_mem (space_bound hx) (low_bound hy)⟩
    have hyS : y ∈ S := by
      have h := S.sub_mem hx hdiff
      simpa using h
    exact ⟨y, ⟨hyS, hy⟩, hpy⟩

/-- A stable space transports through a degree-preserving projection
    once the prolongation and filtered-kernel hypotheses are supplied. -/
theorem filtered_worklist_fixed_image
    (projection : V →ₗ[K] W)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (R low higher : Submodule K V) (targetLow : Submodule K W)
    (low_image : low.map projection = targetLow)
    (prolong_image : (worklistProlong f R).map projection =
      worklistProlong g (R.map projection))
    (space_bound : worklistProlong f R ≤ higher) (low_bound : low ≤ higher)
    (kernel_available : LinearMap.ker projection ⊓ higher ≤ worklistProlong f R)
    (fixed : worklistLowStep low f R = R) :
    worklistLowStep targetLow g (R.map projection) = R.map projection := by
  unfold worklistLowStep
  rw [← prolong_image, ← low_image]
  rw [← filtered_map_intersection projection (worklistProlong f R) low higher
    space_bound low_bound kernel_available]
  change (worklistLowStep low f R).map projection = R.map projection
  rw [fixed]

#print axioms filtered_map_intersection
#print axioms filtered_worklist_fixed_image

end Projection
end SemiprimeDiscussion
