import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! Exact supplied-value identities for compressing the XOR of two affine
    indicators inside a common support. The ordinary affine-hull argument
    supplies the common support and the two extra forms. This module does
    not acquire those forms, compute row-space intersections, prove a rank
    bound, or verify an implementation or its cost. -/

/-- Over F₂ the XOR of the two zero indicators is the one indicator of
    the sum. Either supplied form may be identically zero. -/
theorem affine_xor_zero_indicators (u v : ZMod 2) :
    (if u = 0 then (1 : ZMod 2) else 0) +
      (if v = 0 then (1 : ZMod 2) else 0) =
      if u + v = 1 then (1 : ZMod 2) else 0 := by
  have h : ∀ u v : ZMod 2,
      (if u = 0 then (1 : ZMod 2) else 0) +
        (if v = 0 then (1 : ZMod 2) else 0) =
        if u + v = 1 then (1 : ZMod 2) else 0 := by decide
  exact h u v

/-- Any common parity weight, including the rest of a product, may be
    retained without an independence assumption. -/
theorem affine_xor_common_weight (weight u v : ZMod 2) :
    weight * (if u = 0 then (1 : ZMod 2) else 0) +
      weight * (if v = 0 then (1 : ZMod 2) else 0) =
      weight * (if u + v = 1 then (1 : ZMod 2) else 0) := by
  rw [← mul_add, affine_xor_zero_indicators]

/-- Restricting to a common support preserves the same exact identity.
    No affine assumption is needed for the supplied support predicate. -/
theorem affine_xor_common_support (H : Prop) [Decidable H]
    (weight u v : ZMod 2) :
    (if H ∧ u = 0 then weight else 0) +
      (if H ∧ v = 0 then weight else 0) =
      if H ∧ u + v = 1 then weight else 0 := by
  by_cases hH : H
  · have h : ∀ w u v : ZMod 2,
        (if u = 0 then w else 0) + (if v = 0 then w else 0) =
          if u + v = 1 then w else 0 := by decide
    simpa only [hH, true_and] using h weight u v
  · simp only [hH, false_and, ↓reduceIte, add_zero]

/-- Arbitrary supplied assignment-dependent forms and common weights
    give an equality of functions. This is the pullback used by an exact
    message rewrite, before any sum over assignments. -/
theorem affine_xor_pullback {X : Type*} (weight u v : X → ZMod 2) :
    (fun x => weight x * (if u x = 0 then (1 : ZMod 2) else 0) +
      weight x * (if v x = 0 then (1 : ZMod 2) else 0)) =
    (fun x => weight x * (if u x + v x = 1 then (1 : ZMod 2) else 0)) := by
  funext x
  exact affine_xor_common_weight (weight x) (u x) (v x)

#print axioms affine_xor_zero_indicators
#print axioms affine_xor_common_weight
#print axioms affine_xor_common_support
#print axioms affine_xor_pullback

end SemiprimeDiscussion
