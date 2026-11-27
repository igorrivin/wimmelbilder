import Wimmelbilder.FilteredProjection

namespace SemiprimeDiscussion

/-! Least-stable-space transport through a supplied filtered projection.
    The Boolean affine-ideal/kernel identifications are hypotheses in this
    abstract module. It does not construct an affine substitution, prove
    an arithmetic completeness theorem, or verify a refresh implementation. -/

section Refresh

variable {K V W I J : Type*} [Ring K]
  [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- Prolongation is monotone in the retained row space. -/
theorem refresh_prolong_mono (f : I → V →ₗ[K] V)
    {R S : Submodule K V} (h : R ≤ S) :
    worklistProlong f R ≤ worklistProlong f S :=
  sup_le_sup h (iSup_mono fun i => Submodule.map_mono h)

/-- Low preimages of stable target spaces are stable when the filtered
    operator families intertwine. No kernel-availability assumption is
    needed in this direction. -/
theorem affine_refresh_preimage_fixed
    (projection : V →ₗ[K] W) (low : Submodule K V) (targetLow : Submodule K W)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (low_image : low.map projection = targetLow)
    (compatible : ∀ S ≤ low,
      (worklistProlong f S).map projection = worklistProlong g (S.map projection))
    (U : Submodule K W) (fixed : worklistLowStep targetLow g U = U) :
    worklistLowStep low f (low ⊓ U.comap projection) = low ⊓ U.comap projection := by
  let P : Submodule K V := low ⊓ U.comap projection
  have image_le : P.map projection ≤ U := by
    rintro y ⟨x, hx, rfl⟩
    exact hx.2
  apply le_antisymm
  · intro x hx
    have hprolong : projection x ∈ worklistProlong g U := by
      have hximage : projection x ∈ (worklistProlong f P).map projection :=
        ⟨x, hx.1, rfl⟩
      rw [compatible P inf_le_left] at hximage
      exact refresh_prolong_mono g image_le hximage
    have hxlow : projection x ∈ targetLow := by
      rw [← low_image]
      exact ⟨x, hx.2, rfl⟩
    have hxU : projection x ∈ U := by
      have h : projection x ∈ worklistLowStep targetLow g U := ⟨hprolong, hxlow⟩
      simpa only [fixed] using h
    exact ⟨hx.2, hxU⟩
  · intro x hx
    exact ⟨(show P ≤ worklistProlong f P from le_sup_left) hx, hx.1⟩

/-- Containment of an initially low space corresponds exactly to
    containment of its projected image. -/
theorem affine_refresh_containment_iff
    (projection : V →ₗ[K] W) (initial low : Submodule K V)
    (input_low : initial ≤ low) (U : Submodule K W) :
    initial ≤ low ⊓ U.comap projection ↔ initial.map projection ≤ U := by
  constructor
  · intro h y hy
    rcases hy with ⟨x, hx, rfl⟩
    exact (h hx).2
  · intro h x hx
    exact ⟨input_low hx, h ⟨x, hx, rfl⟩⟩

/-- A low space containing the low kernel is the complete low preimage
    of its projected image. This is the recovery direction of affine
    elimination, not only an image-space statement. -/
theorem affine_refresh_preimage_recovery
    (projection : V →ₗ[K] W) (R low : Submodule K V)
    (row_low : R ≤ low) (kernel_low : LinearMap.ker projection ⊓ low ≤ R) :
    R = low ⊓ (R.map projection).comap projection := by
  apply le_antisymm
  · intro x hx
    exact ⟨row_low hx, ⟨x, hx, rfl⟩⟩
  · rintro x ⟨hxlow, y, hy, heq⟩
    have hdiff : x-y ∈ R := kernel_low
      ⟨by change projection (x-y)=0; simp [map_sub, heq],
       low.sub_mem hxlow (row_low hy)⟩
    have h := R.add_mem hdiff hy
    simpa using h

/-- The least stable source space maps to the least stable target space,
    and is recovered by low preimage. Kernel availability is explicit;
    deriving it from known affine equations is an ordinary separate proof. -/
theorem affine_refresh_least_transport
    (projection : V →ₗ[K] W)
    (f : I → V →ₗ[K] V) (g : J → W →ₗ[K] W)
    (initial R low higher : Submodule K V) (targetLow : Submodule K W)
    (input_low : initial ≤ low)
    (low_image : low.map projection = targetLow)
    (compatible : ∀ S ≤ low,
      (worklistProlong f S).map projection = worklistProlong g (S.map projection))
    (contains : initial ≤ R)
    (fixed : worklistLowStep low f R = R)
    (least : ∀ S, initial ≤ S → worklistLowStep low f S = S → R ≤ S)
    (space_bound : worklistProlong f R ≤ higher) (low_bound : low ≤ higher)
    (kernel_available : LinearMap.ker projection ⊓ higher ≤ worklistProlong f R) :
    initial.map projection ≤ R.map projection ∧
      worklistLowStep targetLow g (R.map projection) = R.map projection ∧
      (∀ U, initial.map projection ≤ U → worklistLowStep targetLow g U = U →
        R.map projection ≤ U) ∧
      R = low ⊓ (R.map projection).comap projection := by
  have row_low : R ≤ low := by
    rw [← fixed]
    exact inf_le_right
  have image_fixed := filtered_worklist_fixed_image projection f g R low higher targetLow
    low_image (compatible R row_low) space_bound low_bound kernel_available fixed
  have kernel_low : LinearMap.ker projection ⊓ low ≤ R := by
    intro x hx
    have h : x ∈ worklistLowStep low f R :=
      ⟨kernel_available ⟨hx.1, low_bound hx.2⟩, hx.2⟩
    simpa only [fixed] using h
  refine ⟨Submodule.map_mono contains, image_fixed, ?_,
    affine_refresh_preimage_recovery projection R low row_low kernel_low⟩
  intro U hcontains hfixed
  have hinitial : initial ≤ low ⊓ U.comap projection :=
    (affine_refresh_containment_iff projection initial low input_low U).mpr hcontains
  have hsource := least (low ⊓ U.comap projection) hinitial
    (affine_refresh_preimage_fixed projection low targetLow f g low_image compatible U hfixed)
  rintro y ⟨x, hx, rfl⟩
  exact (hsource hx).2

end Refresh

/-- Exact finite-prefix bound under any integer shrink ratio. A strict
    ratio a<b and the geometric-series cost interpretation are separate
    ordinary hypotheses/arguments. -/
theorem affine_refresh_geometric_power_bound (size : Nat → Nat) (a b : Nat)
    (shrink : ∀ k, b*size (k+1) ≤ a*size k) :
    ∀ k, b^k*size k ≤ a^k*size 0 := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    calc
      b^(k+1)*size (k+1) = b^k*(b*size (k+1)) := by simp [pow_succ, Nat.mul_assoc]
      _ ≤ b^k*(a*size k) := Nat.mul_le_mul_left _ (shrink k)
      _ = a*(b^k*size k) := by ac_rfl
      _ ≤ a*(a^k*size 0) := Nat.mul_le_mul_left _ ih
      _ = a^(k+1)*size 0 := by simp [pow_succ, Nat.mul_assoc, Nat.mul_comm]

#print axioms affine_refresh_preimage_fixed
#print axioms affine_refresh_containment_iff
#print axioms affine_refresh_preimage_recovery
#print axioms affine_refresh_least_transport
#print axioms affine_refresh_geometric_power_bound

end SemiprimeDiscussion
