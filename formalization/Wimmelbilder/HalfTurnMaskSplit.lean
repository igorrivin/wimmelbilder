import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false

open scoped BigOperators

/-! Exact two-sheet mask contraction for a supplied lift
    (x,b) ↦ (f(x),b+e(x)). All sums and mask values below are in F₂.
    The arithmetic acquisition of f/e, dyadic interval decomposition,
    and residual evaluation costs are separate. -/

/-- The lift bit contributes exactly the product of the two slice
differences. Over F₂, differences and sums coincide. -/
theorem half_turn_mask_split
    (S T : ZMod 2 → ZMod 2) (e : ZMod 2) :
    (∑ b : ZMod 2, S b * T (b + e)) =
      S 0 * T 0 + S 1 * T 1 + e * (S 0 + S 1) * (T 0 + T 1) := by
  have h : ∀ (S T : ZMod 2 → ZMod 2) (e : ZMod 2),
      (∑ b : ZMod 2, S b * T (b + e)) =
        S 0 * T 0 + S 1 * T 1 + e * (S 0 + S 1) * (T 0 + T 1) := by
    decide
  exact h S T e

/-- A supplied lifted map admits the exact finite shared-base
contraction. The same base x determines its image and its lift bit. -/
theorem half_turn_lift_contraction
    {X Y : Type*} (pool : Finset X) (f : X → Y) (e : X → ZMod 2)
    (S : X → ZMod 2 → ZMod 2) (T : Y → ZMod 2 → ZMod 2) :
    (∑ x ∈ pool, ∑ b : ZMod 2, S x b * T (f x) (b + e x)) =
      (∑ x ∈ pool, S x 0 * T (f x) 0) +
      (∑ x ∈ pool, S x 1 * T (f x) 1) +
      ∑ x ∈ pool, e x * (S x 0 + S x 1) * (T (f x) 0 + T (f x) 1) := by
  simp_rw [half_turn_mask_split]
  simp only [Finset.sum_add_distrib]

/-- Conjugation transports a supplied map through a bijection. -/
def transportedMap {X Y : Type*} (p : X ≃ Y) (f : X → X) : Y → Y :=
  fun y => p (f (p.symm y))

/-- An involution remains an involution under any bijective change of
coordinates; no arithmetic property of that bijection is assumed. -/
theorem transported_involution
    {X Y : Type*} (p : X ≃ Y) (f : X → X)
    (hf : Function.Involutive f) :
    Function.Involutive (transportedMap p f) := by
  intro y
  simp only [transportedMap, Equiv.symm_apply_apply]
  rw [hf (p.symm y), Equiv.apply_symm_apply]

/-- Fixed points transport through the same bijection. A separately
supplied mask must still be transported and tested at those points. -/
theorem transported_fixed_point_iff
    {X Y : Type*} (p : X ≃ Y) (f : X → X) (y : Y) :
    transportedMap p f y = y ↔ f (p.symm y) = p.symm y := by
  change p (f (p.symm y)) = y ↔ f (p.symm y) = p.symm y
  constructor
  · intro h
    simpa using congrArg p.symm h
  · intro h
    rw [h, Equiv.apply_symm_apply]

/-- If the bijection intertwines the specified half-turn maps and f
commutes with the first one, its conjugate commutes with the second.
This does not assert commutation with any other symmetry. -/
theorem transported_commutation
    {X Y : Type*} (p : X ≃ Y) (f hX : X → X) (hY : Y → Y)
    (hMap : ∀ x, p (hX x) = hY (p x))
    (hComm : ∀ x, f (hX x) = hX (f x)) :
    ∀ y, transportedMap p f (hY y) = hY (transportedMap p f y) := by
  intro y
  have hSymm : p.symm (hY y) = hX (p.symm y) := by
    apply p.injective
    simpa using (hMap (p.symm y)).symm
  simp only [transportedMap, hSymm, hComm, hMap]

#print axioms half_turn_mask_split
#print axioms half_turn_lift_contraction
#print axioms transported_involution
#print axioms transported_fixed_point_iff
#print axioms transported_commutation

end SemiprimeDiscussion
