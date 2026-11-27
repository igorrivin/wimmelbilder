import Mathlib.Data.Finset.Card

namespace SemiprimeDiscussion

/-! Exact rechecking after projection. The candidate pool may contain
    extraneous projected values; every actual solution must be covered.
    Injectivity on the solution set is an explicit hypothesis. This module
    constructs neither a linear image basis nor a decision algorithm for the
    existential recheck, and makes no complexity or completeness claim. -/

/-- Rechecking projected candidates by existence of an original solution
    gives exactly the image of the original finite solution set. -/
theorem rechecked_projection_eq_image
    {Assignment Observed : Type*} [DecidableEq Observed]
    (solutions : Finset Assignment) (observe : Assignment → Observed)
    (candidates : Finset Observed)
    (hcover : ∀ x ∈ solutions, observe x ∈ candidates) :
    candidates.filter (fun y => ∃ x ∈ solutions, observe x = y) =
      solutions.image observe := by
  classical
  ext y
  simp only [Finset.mem_filter, Finset.mem_image]
  constructor
  · exact And.right
  · rintro ⟨x, hx, hxy⟩
    exact ⟨hxy ▸ hcover x hx, x, hx, hxy⟩

/-- If observation is injective on actual solutions, the projected
    existential recheck preserves their exact natural-number count. -/
theorem rechecked_projection_card
    {Assignment Observed : Type*} [DecidableEq Observed]
    (solutions : Finset Assignment) (observe : Assignment → Observed)
    (candidates : Finset Observed)
    (hcover : ∀ x ∈ solutions, observe x ∈ candidates)
    (hinjective : Set.InjOn observe (↑solutions : Set Assignment)) :
    (candidates.filter (fun y => ∃ x ∈ solutions, observe x = y)).card =
      solutions.card := by
  classical
  rw [rechecked_projection_eq_image solutions observe candidates hcover]
  exact Finset.card_image_of_injOn hinjective

#print axioms rechecked_projection_eq_image
#print axioms rechecked_projection_card

end SemiprimeDiscussion
