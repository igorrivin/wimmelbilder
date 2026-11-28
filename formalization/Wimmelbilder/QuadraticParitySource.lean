import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! A product-plus-affine Boolean equation has a two-term parity source.
    Unlike the natural-count disjoint split, these two supports may overlap;
    their overlap cancels in F₂. The supplied values u,v,ell are arbitrary
    bits. Acquisition of affine expressions and compiler size are outside
    the scope of these finite identities. -/

/-- A zero indicator is the affine Boolean function 1+a. -/
theorem quadratic_parity_zero_indicator (a : ZMod 2) :
    (if a = 0 then (1 : ZMod 2) else 0) = 1 + a := by
  have h : ∀ a : ZMod 2,
      (if a = 0 then (1 : ZMod 2) else 0) = 1 + a := by decide
  exact h a

/-- The indicator that both supplied bits equal one is their product. -/
theorem quadratic_parity_product_indicator (u v : ZMod 2) :
    (if u = 1 ∧ v = 1 then (1 : ZMod 2) else 0) = u * v := by
  have h : ∀ u v : ZMod 2,
      (if u = 1 ∧ v = 1 then (1 : ZMod 2) else 0) = u * v := by decide
  exact h u v

/-- The two supports need not be disjoint: addition is parity/XOR, not
    addition of natural counts. For affine supplied u,v,ell each support
    is an affine system. -/
theorem quadratic_parity_overlapping_source (u v ell : ZMod 2) :
    (if u * v + ell = 0 then (1 : ZMod 2) else 0) =
      (if ell = 0 then (1 : ZMod 2) else 0) +
      (if u = 1 ∧ v = 1 then (1 : ZMod 2) else 0) := by
  rw [quadratic_parity_zero_indicator, quadratic_parity_zero_indicator,
    quadratic_parity_product_indicator]
  exact (add_left_comm 1 (u * v) ell).trans (add_comm (u * v) (1 + ell))

#print axioms quadratic_parity_zero_indicator
#print axioms quadratic_parity_product_indicator
#print axioms quadratic_parity_overlapping_source

end SemiprimeDiscussion
