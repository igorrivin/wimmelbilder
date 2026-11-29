import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Sum

namespace SemiprimeDiscussion

set_option autoImplicit false

variable {L R : Type*}

/-- Literal left neighbors inside the supplied finite candidate pool. -/
noncomputable def twoStarLeftNeighbors (edge : L → R → Prop)
    (leftPool : Finset L) (y : R) : Finset L := by
  classical
  exact leftPool.filter (fun x => edge x y)

/-- Literal right neighbors inside the supplied finite candidate pool. -/
noncomputable def twoStarRightNeighbors (edge : L → R → Prop)
    (rightPool : Finset R) (x : L) : Finset R := by
  classical
  exact rightPool.filter (edge x)

/-- A selected right vertex witnesses containment of the whole selected
    left side in its actual filtered neighbor set. -/
theorem two_star_left_subset_neighbors (edge : L → R → Prop)
    (leftPool left : Finset L) (right : Finset R)
    (hleft : left ⊆ leftPool)
    (hcross : ∀ x ∈ left, ∀ y ∈ right, edge x y)
    {y : R} (hy : y ∈ right) :
    left ⊆ twoStarLeftNeighbors edge leftPool y := by
  classical
  intro x hx
  exact Finset.mem_filter.mpr ⟨hleft hx, hcross x hx y hy⟩

/-- The same argument retains the actual right-side labels. -/
theorem two_star_right_subset_neighbors (edge : L → R → Prop)
    (rightPool right : Finset R) (left : Finset L)
    (hright : right ⊆ rightPool)
    (hcross : ∀ x ∈ left, ∀ y ∈ right, edge x y)
    {x : L} (hx : x ∈ left) :
    right ⊆ twoStarRightNeighbors edge rightPool x := by
  classical
  intro y hy
  exact Finset.mem_filter.mpr ⟨hright hy, hcross x hx y hy⟩

/-- Actual opposite-degree bounds control each side of a nonempty
    cross-complete selection; no selected-cardinality bound is assumed. -/
theorem two_star_nonempty_card_bounds (edge : L → R → Prop)
    (leftPool left : Finset L) (rightPool right : Finset R) (D : ℕ)
    (hleft : left ⊆ leftPool) (hright : right ⊆ rightPool)
    (hleftDegree : ∀ y ∈ rightPool, (twoStarLeftNeighbors edge leftPool y).card ≤ D)
    (hrightDegree : ∀ x ∈ leftPool, (twoStarRightNeighbors edge rightPool x).card ≤ D)
    (hcross : ∀ x ∈ left, ∀ y ∈ right, edge x y)
    (hneLeft : left.Nonempty) (hneRight : right.Nonempty) :
    left.card ≤ D ∧ right.card ≤ D := by
  obtain ⟨x, hx⟩ := hneLeft
  obtain ⟨y, hy⟩ := hneRight
  constructor
  · exact (Finset.card_le_card
      (two_star_left_subset_neighbors edge leftPool left right hleft hcross hy)).trans
        (hleftDegree y (hright hy))
  · exact (Finset.card_le_card
      (two_star_right_subset_neighbors edge rightPool right left hright hcross hx)).trans
        (hrightDegree x (hleft hx))

/-- Tagging the two sides prevents any accidental identification of labels.
    A selection using both sides has at most twice the opposite degree. -/
theorem two_star_tagged_card_bound (edge : L → R → Prop)
    (leftPool left : Finset L) (rightPool right : Finset R) (D : ℕ)
    (hleft : left ⊆ leftPool) (hright : right ⊆ rightPool)
    (hleftDegree : ∀ y ∈ rightPool, (twoStarLeftNeighbors edge leftPool y).card ≤ D)
    (hrightDegree : ∀ x ∈ leftPool, (twoStarRightNeighbors edge rightPool x).card ≤ D)
    (hcross : ∀ x ∈ left, ∀ y ∈ right, edge x y)
    (hneLeft : left.Nonempty) (hneRight : right.Nonempty) :
    (left.disjSum right).card ≤ 2 * D := by
  have h := two_star_nonempty_card_bounds edge leftPool left rightPool right D
    hleft hright hleftDegree hrightDegree hcross hneLeft hneRight
  rw [Finset.card_disjSum, Nat.two_mul]
  exact Nat.add_le_add h.1 h.2

/-- A larger cross-complete selection must use just one side. -/
theorem two_star_large_selection_one_side (edge : L → R → Prop)
    (leftPool left : Finset L) (rightPool right : Finset R) (D : ℕ)
    (hleft : left ⊆ leftPool) (hright : right ⊆ rightPool)
    (hleftDegree : ∀ y ∈ rightPool, (twoStarLeftNeighbors edge leftPool y).card ≤ D)
    (hrightDegree : ∀ x ∈ leftPool, (twoStarRightNeighbors edge rightPool x).card ≤ D)
    (hcross : ∀ x ∈ left, ∀ y ∈ right, edge x y)
    (hlarge : 2 * D < (left.disjSum right).card) :
    left = ∅ ∨ right = ∅ := by
  classical
  by_cases hL : left = ∅
  · exact Or.inl hL
  by_cases hR : right = ∅
  · exact Or.inr hR
  have hb := two_star_tagged_card_bound edge leftPool left rightPool right D
    hleft hright hleftDegree hrightDegree hcross
    (Finset.nonempty_iff_ne_empty.mpr hL) (Finset.nonempty_iff_ne_empty.mpr hR)
  exact False.elim ((Nat.not_lt_of_ge hb) hlarge)

#print axioms two_star_left_subset_neighbors
#print axioms two_star_right_subset_neighbors
#print axioms two_star_nonempty_card_bounds
#print axioms two_star_tagged_card_bound
#print axioms two_star_large_selection_one_side

end SemiprimeDiscussion
