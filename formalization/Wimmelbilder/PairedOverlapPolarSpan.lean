import Wimmelbilder.HalfturnPolarCompletion
import Wimmelbilder.QuadraticSpanPooling

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped TensorProduct

/-! Exact row-span equivalence for actual paired-overlap and scaled-alignment
polar rows in characteristic two. The bilinear row map is not assumed to
be symmetric. Domain acquisition, root values, endpoint catalogues and
algorithmic cost are outside these coefficient identities. -/

section RowSpans

variable {R V X : Type*} [CommRing R] [CharP R 2]
  [AddCommGroup V] [Module R V] [AddCommGroup X] [Module R X]

def ordinaryPolarRows (B : V →ₗ[R] V →ₗ[R] X) : Set X :=
  {z | ∃ f h, z = B f h + B h f}

def pairedOverlapRow (B : V →ₗ[R] V →ₗ[R] X)
    (T : V →ₗ[R] V) (f h : V) : X :=
  B f (T h) + B (T f) h

def pairedOverlapRows (B : V →ₗ[R] V →ₗ[R] X)
    (T : V →ₗ[R] V) (D : Submodule R V) : Set X :=
  {z | ∃ f ∈ D, ∃ h ∈ D, z = pairedOverlapRow B T f h}

def scaledAlignmentPolarRows (B : V →ₗ[R] V →ₗ[R] X)
    (T : V →ₗ[R] V) (D : Submodule R V) : Set X :=
  {z | ∃ f ∈ D, ∃ h ∈ D, z = halfturnPolar B T f h}

/-- An actual paired-overlap row differs from its alignment polar by
the ordinary symmetric polar of `T f` and `h`. -/
theorem paired_overlap_as_alignment_polar
    (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (f h : V) :
    pairedOverlapRow B T f h =
      halfturnPolar B T f h + (B (T f) h + B h (T f)) := by
  unfold pairedOverlapRow halfturnPolar
  symm
  calc
    (B f (T h) + B h (T f)) + (B (T f) h + B h (T f)) =
        (B f (T h) + B (T f) h) + (B h (T f) + B h (T f)) := by ac_rfl
    _ = _ := by rw [halfturn_module_add_self (R := R), add_zero]

/-- The converse exchange retains the same ordinary symmetric polar. -/
theorem alignment_polar_as_paired_overlap
    (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (f h : V) :
    halfturnPolar B T f h =
      pairedOverlapRow B T f h + (B (T f) h + B h (T f)) := by
  rw [paired_overlap_as_alignment_polar]
  rw [add_assoc, halfturn_module_add_self (R := R), add_zero]

/-- Membership agrees in any actual row space containing ordinary polars. -/
theorem paired_overlap_mem_iff_alignment_polar
    (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V)
    (L : Submodule R X)
    (hpolars : ∀ x y, B x y + B y x ∈ L) (f h : V) :
    pairedOverlapRow B T f h ∈ L ↔ halfturnPolar B T f h ∈ L := by
  constructor
  · intro hr
    rw [alignment_polar_as_paired_overlap]
    exact L.add_mem hr (hpolars (T f) h)
  · intro hp
    rw [paired_overlap_as_alignment_polar]
    exact L.add_mem hp (hpolars (T f) h)

/-- Equality of the whole generated row spaces, after adjoining ordinary
symmetric polars. Neither transport invariance nor a row identity is a premise. -/
theorem paired_overlap_polar_span_eq
    (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (D : Submodule R V) :
    Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (pairedOverlapRows B T D) =
      Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (scaledAlignmentPolarRows B T D) := by
  apply le_antisymm
  · apply sup_le le_sup_left
    apply Submodule.span_le.mpr
    rintro z ⟨f, hf, h, hh, rfl⟩
    rw [paired_overlap_as_alignment_polar]
    apply Submodule.add_mem
    · exact Submodule.mem_sup_right (Submodule.subset_span ⟨f, hf, h, hh, rfl⟩)
    · exact Submodule.mem_sup_left (Submodule.subset_span ⟨T f, h, rfl⟩)
  · apply sup_le le_sup_left
    apply Submodule.span_le.mpr
    rintro z ⟨f, hf, h, hh, rfl⟩
    rw [alignment_polar_as_paired_overlap]
    apply Submodule.add_mem
    · exact Submodule.mem_sup_right (Submodule.subset_span ⟨f, hf, h, hh, rfl⟩)
    · exact Submodule.mem_sup_left (Submodule.subset_span ⟨T f, h, rfl⟩)

/-- Any additional named row space can be adjoined to both sides. This
does not add unspecified alignment diagonals to the paired-only menu. -/
theorem paired_overlap_polar_span_with_rows
    (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (D : Submodule R V)
    (L : Submodule R X) :
    L ⊔ (Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (pairedOverlapRows B T D)) =
      L ⊔ (Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (scaledAlignmentPolarRows B T D)) := by
  rw [paired_overlap_polar_span_eq]

/-- Original paired transport rows have a first operand in `D` and a
second operand in the actual image `T(D)`, with the inverse applied to it. -/
def inverseDomainOverlapRows (B : V →ₗ[R] V →ₗ[R] X)
    (T : V ≃ₗ[R] V) (D : Submodule R V) : Set X :=
  {z | ∃ f ∈ D, ∃ g ∈ D.map T.toLinearMap,
    z = B f g + B (T f) (T.symm g)}

omit [CharP R 2] in
/-- The actual image-domain and inverse operations reparameterize exactly
by `g=T h`, `h∈D`; no surjectivity onto a separately named domain is assumed. -/
theorem inverse_domain_overlap_rows_eq
    (B : V →ₗ[R] V →ₗ[R] X) (T : V ≃ₗ[R] V) (D : Submodule R V) :
    inverseDomainOverlapRows B T D = pairedOverlapRows B T.toLinearMap D := by
  ext z
  constructor
  · rintro ⟨f, hf, g, hg, hz⟩
    obtain ⟨h, hh, heq⟩ := Submodule.mem_map.mp hg
    refine ⟨f, hf, h, hh, ?_⟩
    rw [← heq] at hz
    simpa only [pairedOverlapRow, LinearEquiv.coe_coe, T.symm_apply_apply] using hz
  · rintro ⟨f, hf, h, hh, hz⟩
    refine ⟨f, hf, T h, Submodule.mem_map.mpr ⟨h, hh, rfl⟩, ?_⟩
    simpa only [pairedOverlapRow, LinearEquiv.coe_coe, T.symm_apply_apply] using hz

/-- Complete span equivalence in the original two-domain formulation. -/
theorem inverse_domain_overlap_polar_span_eq
    (B : V →ₗ[R] V →ₗ[R] X) (T : V ≃ₗ[R] V) (D : Submodule R V) :
    Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (inverseDomainOverlapRows B T D) =
      Submodule.span R (ordinaryPolarRows B) ⊔
        Submodule.span R (scaledAlignmentPolarRows B T.toLinearMap D) := by
  rw [inverse_domain_overlap_rows_eq, paired_overlap_polar_span_eq]

/-- Actual tensor rows instantiate the proved bilinear span theorem. -/
theorem tensor_paired_overlap_polar_span_eq
    (T : V →ₗ[R] V) (D : Submodule R V) :
    Submodule.span R (ordinaryPolarRows (TensorProduct.mk R V V)) ⊔
        Submodule.span R (pairedOverlapRows (TensorProduct.mk R V V) T D) =
      Submodule.span R (ordinaryPolarRows (TensorProduct.mk R V V)) ⊔
        Submodule.span R (scaledAlignmentPolarRows (TensorProduct.mk R V V) T D) :=
  paired_overlap_polar_span_eq (TensorProduct.mk R V V) T D

end RowSpans

#print axioms paired_overlap_as_alignment_polar
#print axioms alignment_polar_as_paired_overlap
#print axioms paired_overlap_mem_iff_alignment_polar
#print axioms paired_overlap_polar_span_eq
#print axioms paired_overlap_polar_span_with_rows
#print axioms inverse_domain_overlap_rows_eq
#print axioms inverse_domain_overlap_polar_span_eq
#print axioms tensor_paired_overlap_polar_span_eq

end SemiprimeDiscussion
