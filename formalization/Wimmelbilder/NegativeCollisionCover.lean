import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A positive integer anchor in a zero coefficient class must collide
with a negative term.  Supplied collision covers therefore contain every
parameter with exact cancellation.  The modular slopes, acquisition of
their roots and verification of sparse boundaries are ordinary applications,
not hypotheses silently supplied by this finite combinatorial module. -/

/-- Exact cancellation in the anchor's exponent class forces a negative
term in that same class.  Weights need not be restricted to ±1. -/
theorem positive_anchor_negative_collision {I E : Type*} [DecidableEq E]
    (terms : Finset I) (w : I → ℤ) (e : I → E) (anchor : I)
    (hAnchor : anchor ∈ terms) (hPositive : 0 < w anchor)
    (hZero : (terms.filter (fun j => e j = e anchor)).sum w = 0) :
    ∃ j ∈ terms, e j = e anchor ∧ w j < 0 := by
  classical
  by_contra hNone
  have hNonnegative : ∀ j ∈ terms.filter (fun j => e j = e anchor), 0 ≤ w j := by
    intro j hj
    obtain ⟨hjTerms, hjExp⟩ := Finset.mem_filter.mp hj
    exact le_of_not_gt (fun hNegative => hNone ⟨j, hjTerms, hjExp, hNegative⟩)
  have hAnchorClass : anchor ∈ terms.filter (fun j => e j = e anchor) :=
    Finset.mem_filter.mpr ⟨hAnchor, rfl⟩
  have hLe : w anchor ≤ (terms.filter (fun j => e j = e anchor)).sum w :=
    Finset.single_le_sum hNonnegative hAnchorClass
  rw [hZero] at hLe
  exact (not_le_of_gt hPositive) hLe

/-- If every possible negative-anchor collision is covered by a supplied
finite candidate set, exact cancellation forces membership in their union.
Only the anchor class needs to vanish for this necessary condition. -/
theorem negative_collision_candidate_cover {I E U : Type*}
    [DecidableEq E] [DecidableEq U]
    (terms : Finset I) (w : I → ℤ) (e : U → I → E) (anchor : I)
    (candidates : I → Finset U) (u : U)
    (hAnchor : anchor ∈ terms) (hPositive : 0 < w anchor)
    (hZero : (terms.filter (fun j => e u j = e u anchor)).sum w = 0)
    (hCover : ∀ j ∈ terms, w j < 0 → e u j = e u anchor → u ∈ candidates j) :
    u ∈ (terms.filter (fun j => w j < 0)).biUnion candidates := by
  obtain ⟨j, hj, hExp, hNegative⟩ :=
    positive_anchor_negative_collision terms w (e u) anchor hAnchor hPositive hZero
  exact Finset.mem_biUnion.mpr
    ⟨j, Finset.mem_filter.mpr ⟨hj, hNegative⟩, hCover j hj hNegative hExp⟩

/-- Supplied individual root-count bounds add to a bound on the candidate
union; overlapping candidate sets are deduplicated, never counted as extra
necessary parameters.  This does not assert any modular root bound. -/
theorem negative_collision_candidate_card_bound {I U : Type*} [DecidableEq U]
    (terms : Finset I) (w : I → ℤ) (candidates : I → Finset U) (bound : I → ℕ)
    (hBound : ∀ j ∈ terms, w j < 0 → (candidates j).card ≤ bound j) :
    ((terms.filter (fun j => w j < 0)).biUnion candidates).card ≤
      ∑ j ∈ terms.filter (fun j => w j < 0), bound j := by
  apply Finset.card_biUnion_le.trans
  apply Finset.sum_le_sum
  intro j hj
  obtain ⟨hjTerms, hNegative⟩ := Finset.mem_filter.mp hj
  exact hBound j hjTerms hNegative

#print axioms positive_anchor_negative_collision
#print axioms negative_collision_candidate_cover
#print axioms negative_collision_candidate_card_bound

end SemiprimeDiscussion
