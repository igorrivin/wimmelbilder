import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact contraction of a supplied graph x=rho(y). The type X may be
    an entire tuple of simultaneously forced pivots. Every other factor
    and requested pin can be included in F before the substitution. The
    graph parameterization is supplied: this module does not derive it
    from row reduction or formalize a refresh implementation or its cost. -/

/-- Each retained assignment y has exactly one forced tuple x=rho(y),
    so eliminating that tuple introduces no free-variable multiplicity. -/
theorem global_affine_refresh_sum
    {X Y R : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid R]
    (retained : Finset Y) (rho : Y → X) (F : X → Y → R) :
    (∑ y ∈ retained, ∑ x : X, if x = rho y then F x y else 0) =
      ∑ y ∈ retained, F (rho y) y := by
  simp

/-- An arbitrary weighted observable is transported through the same
    graph. The observable need not be affine or have bounded degree. -/
theorem global_affine_refresh_observable
    {X Y R : Type*} [Fintype X] [DecidableEq X] [Semiring R]
    (retained : Finset Y) (rho : Y → X) (F g : X → Y → R) :
    (∑ y ∈ retained, ∑ x : X,
      if x = rho y then F x y * g x y else 0) =
      ∑ y ∈ retained, F (rho y) y * g (rho y) y :=
  global_affine_refresh_sum retained rho (fun x y => F x y * g x y)

/-- Supplied restrictions, including original-variable query pins, are
    evaluated on the reconstructed tuple rather than discarded when the
    forced variables are removed. -/
theorem global_affine_refresh_restriction
    {X Y R : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid R]
    (retained : Finset Y) (rho : Y → X) (F : X → Y → R)
    (P : X → Y → Prop) [∀ x y, Decidable (P x y)] :
    (∑ y ∈ retained, ∑ x : X,
      if x = rho y ∧ P x y then F x y else 0) =
      ∑ y ∈ retained, if P (rho y) y then F (rho y) y else 0 := by
  simpa only [ite_and] using
    global_affine_refresh_sum retained rho (fun x y => if P x y then F x y else 0)

#print axioms global_affine_refresh_sum
#print axioms global_affine_refresh_observable
#print axioms global_affine_refresh_restriction

end SemiprimeDiscussion
