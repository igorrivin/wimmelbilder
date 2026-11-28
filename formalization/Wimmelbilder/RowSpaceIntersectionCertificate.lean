import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Set.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An exact relation-kernel certificate for an intersection of images.
    The groups and maps are supplied. Applied to row-coefficient maps,
    this identifies the projected dependency space with the intersection
    of the two row spaces. It does not compute a basis, perform Gaussian
    elimination, test affine consistency, or bound implementation costs.
    An augmented constant coordinate is ordinary vector data here. -/

variable {U V W : Type*} [AddCommGroup U] [AddCommGroup V] [AddCommGroup W]

/-- The dependency relation for the two supplied additive maps. -/
def rowSpaceRelationKernel (A : U →+ W) (B : V →+ W) : Set (U × V) :=
  {uv | A uv.1 + B uv.2 = 0}

/-- Projecting a dependency through its A part gives exactly the common
    image. The reverse direction changes the sign of the B preimage;
    in characteristic two this sign change is the identity. -/
theorem row_space_relation_kernel_image (A : U →+ W) (B : V →+ W) :
    (fun uv : U × V => A uv.1) '' rowSpaceRelationKernel A B =
      Set.range A ∩ Set.range B := by
  ext w
  constructor
  · rintro ⟨⟨u, v⟩, hRelation, rfl⟩
    change A u + B v = 0 at hRelation
    refine ⟨⟨u, rfl⟩, ⟨-v, ?_⟩⟩
    rw [map_neg]
    exact (eq_neg_of_add_eq_zero_left hRelation).symm
  · rintro ⟨⟨u, hu⟩, ⟨v, hv⟩⟩
    refine ⟨(u, -v), ?_, hu⟩
    change A u + B (-v) = 0
    rw [map_neg, hu, hv, add_neg_cancel]

/-- Membership form: a projected dependency is a certificate of membership
    in both row images, and every common image element has such a certificate. -/
theorem row_space_intersection_certificate (A : U →+ W) (B : V →+ W) (w : W) :
    (∃ u : U, ∃ v : V, A u + B v = 0 ∧ A u = w) ↔
      (∃ u : U, A u = w) ∧ (∃ v : V, B v = w) := by
  have h := Set.ext_iff.mp (row_space_relation_kernel_image A B) w
  simpa only [Set.mem_image, rowSpaceRelationKernel, Set.mem_ofPred_eq,
    Set.mem_inter_iff, Set.mem_range, Prod.exists] using h

#print axioms row_space_relation_kernel_image
#print axioms row_space_intersection_certificate

end SemiprimeDiscussion
