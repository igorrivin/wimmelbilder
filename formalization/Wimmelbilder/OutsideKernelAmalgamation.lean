import Mathlib.Algebra.Module.Submodule.Ker
import Mathlib.Algebra.Module.Submodule.Range
import Mathlib.LinearAlgebra.Span.Defs
import Mathlib.Tactic.Abel

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Pooling feature spaces before restricting outside can acquire support
that neither input space has separately. These are identities for actual
submodules and a linear restriction map, not assumed numerical ranks. -/

section Witness

variable {F V Y : Type*} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup Y] [Module F Y]

theorem pooled_kernel_mem_iff_matched_lifts
    (O : V →ₗ[F] Y) (W₁ W₂ : Submodule F V) (z : V) :
    z ∈ (W₁ ⊔ W₂) ⊓ O.ker ↔
      ∃ u ∈ W₁, ∃ v ∈ W₂, O u = O v ∧ z = u - v := by
  constructor
  · rintro ⟨hz, hOz⟩
    obtain ⟨u, hu, v, hv, huv⟩ := Submodule.mem_sup.mp hz
    refine ⟨u, hu, -v, W₂.neg_mem hv, ?_, ?_⟩
    · have he : O u + O v = 0 := by
        rw [← map_add, huv]
        exact hOz
      simpa using eq_neg_of_add_eq_zero_left he
    · simpa using huv.symm
  · rintro ⟨u, hu, v, hv, he, rfl⟩
    constructor
    · exact Submodule.sub_mem_sup hu hv
    · change O (u - v) = 0
      rw [map_sub, he, sub_self]

/-- A matched outside value produces no new supported direction exactly
when it already has a preimage in the common feature space. -/
theorem matched_lifts_old_kernel_iff
    (O : V →ₗ[F] Y) (W₁ W₂ : Submodule F V)
    (u v : V) (hu : u ∈ W₁) (hv : v ∈ W₂) (he : O u = O v) :
    u - v ∈ (W₁ ⊓ O.ker) ⊔ (W₂ ⊓ O.ker) ↔
      O u ∈ (W₁ ⊓ W₂).map O := by
  constructor
  · intro hz
    obtain ⟨k₁, hk₁, k₂, hk₂, hsum⟩ := Submodule.mem_sup.mp hz
    refine Submodule.mem_map.mpr ⟨u - k₁, ⟨W₁.sub_mem hu hk₁.1, ?_⟩, ?_⟩
    · have hw : u - k₁ = v + k₂ := by
        have h := congrArg (fun z : V => z + v - k₁) hsum
        simpa only [sub_eq_add_neg] using (show u - k₁ = v + k₂ by
          abel_nf at h ⊢
          exact h.symm)
      rw [hw]
      exact W₂.add_mem hv hk₂.1
    · rw [map_sub, show O k₁ = 0 from hk₁.2, sub_zero]
  · intro hy
    obtain ⟨w, hw, how⟩ := Submodule.mem_map.mp hy
    apply Submodule.mem_sup.mpr
    refine ⟨u - w, ⟨W₁.sub_mem hu hw.1, ?_⟩,
      w - v, ⟨W₂.sub_mem hw.2 hv, ?_⟩, ?_⟩
    · change O (u - w) = 0
      rw [map_sub, how, sub_self]
    · change O (w - v) = 0
      rw [map_sub, how, he, sub_self]
    · abel

/-- Pooling cannot discard any of the separately localized features. -/
theorem sum_local_kernels_le_pooled
    (O : V →ₗ[F] Y) (W₁ W₂ : Submodule F V) :
    (W₁ ⊓ O.ker) ⊔ (W₂ ⊓ O.ker) ≤ (W₁ ⊔ W₂) ⊓ O.ker := by
  apply sup_le
  · intro x hx
    exact ⟨Submodule.mem_sup_left hx.1, hx.2⟩
  · intro x hx
    exact ⟨Submodule.mem_sup_right hx.1, hx.2⟩

/-- Exact dimension-free criterion for whether pooling creates additional
supported functions. The intersection on the right is before mapping. -/
theorem pooled_kernel_eq_sum_iff
    (O : V →ₗ[F] Y) (W₁ W₂ : Submodule F V) :
    (W₁ ⊔ W₂) ⊓ O.ker = (W₁ ⊓ O.ker) ⊔ (W₂ ⊓ O.ker) ↔
      W₁.map O ⊓ W₂.map O = (W₁ ⊓ W₂).map O := by
  constructor
  · intro hK
    apply le_antisymm
    · intro y hy
      obtain ⟨u, hu, huy⟩ := Submodule.mem_map.mp hy.1
      obtain ⟨v, hv, hvy⟩ := Submodule.mem_map.mp hy.2
      have he : O u = O v := huy.trans hvy.symm
      have hz : u - v ∈ (W₁ ⊔ W₂) ⊓ O.ker :=
        (pooled_kernel_mem_iff_matched_lifts O W₁ W₂ (u - v)).mpr
          ⟨u, hu, v, hv, he, rfl⟩
      rw [hK] at hz
      rw [← huy]
      exact (matched_lifts_old_kernel_iff O W₁ W₂ u v hu hv he).mp hz
    · intro y hy
      obtain ⟨w, hw, hwy⟩ := Submodule.mem_map.mp hy
      exact ⟨Submodule.mem_map.mpr ⟨w, hw.1, hwy⟩,
        Submodule.mem_map.mpr ⟨w, hw.2, hwy⟩⟩
  · intro hO
    apply le_antisymm
    · intro z hz
      obtain ⟨u, hu, v, hv, he, rfl⟩ :=
        (pooled_kernel_mem_iff_matched_lifts O W₁ W₂ z).mp hz
      apply (matched_lifts_old_kernel_iff O W₁ W₂ u v hu hv he).mpr
      rw [← hO]
      exact ⟨Submodule.mem_map.mpr ⟨u, hu, rfl⟩,
        Submodule.mem_map.mpr ⟨v, hv, he.symm⟩⟩
    · exact sum_local_kernels_le_pooled O W₁ W₂

end Witness

#print axioms pooled_kernel_mem_iff_matched_lifts
#print axioms matched_lifts_old_kernel_iff
#print axioms sum_local_kernels_le_pooled
#print axioms pooled_kernel_eq_sum_iff

end SemiprimeDiscussion
