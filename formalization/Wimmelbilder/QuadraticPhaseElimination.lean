import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact local identities for Boolean quadratic phases. The phase
    variable lives in F₂, while its sign and the displayed sums live in ℤ.
    The finite kernel checks below do not formalize acquisition of a phase
    representation, a complete Gauss-sum compiler, or its complexity. -/

def quadraticPhaseSign (x : ZMod 2) : ℤ :=
  if x = 0 then 1 else -1

/-- The two-element additive character turns phase addition into sign
    multiplication. -/
theorem quadratic_phase_sign_add (x y : ZMod 2) :
    quadraticPhaseSign (x + y) =
      quadraticPhaseSign x * quadraticPhaseSign y := by
  have h : ∀ x y : ZMod 2,
      quadraticPhaseSign (x + y) =
        quadraticPhaseSign x * quadraticPhaseSign y := by decide
  exact h x y

/-- Eliminating a Boolean variable with a linear phase gives the exact
    integer zero test for its coefficient. -/
theorem quadratic_phase_linear_sum (a : ZMod 2) :
    (∑ u : ZMod 2, quadraticPhaseSign (u * a)) =
      if a = 0 then (2 : ℤ) else 0 := by
  have h : ∀ a : ZMod 2,
      (∑ u : ZMod 2, quadraticPhaseSign (u * a)) =
        if a = 0 then (2 : ℤ) else 0 := by decide
  exact h a

/-- Eliminating a coupled pair preserves the remaining quadratic phase,
    with an exact factor two and the correction a*b. -/
theorem quadratic_phase_pair_sum (a b c : ZMod 2) :
    (∑ u : ZMod 2, ∑ v : ZMod 2,
      quadraticPhaseSign (u * v + u * a + v * b + c)) =
      2 * quadraticPhaseSign (c + a * b) := by
  have h : ∀ a b c : ZMod 2,
      (∑ u : ZMod 2, ∑ v : ZMod 2,
        quadraticPhaseSign (u * v + u * a + v * b + c)) =
        2 * quadraticPhaseSign (c + a * b) := by decide
  exact h a b c

/-- The total of an even/odd convolution is the product of the totals.
    This identity applies to natural counts as well as ring coefficients. -/
theorem even_odd_convolution_total
    {R : Type*} [CommSemiring R] (e₁ o₁ e₂ o₂ : R) :
    (e₁ * e₂ + o₁ * o₂) + (e₁ * o₂ + o₁ * e₂) =
      (e₁ + o₁) * (e₂ + o₂) := by
  ring

/-- The signed difference of an even/odd convolution is the product of
    the signed differences. Over integers no precision is discarded. -/
theorem even_odd_convolution_difference
    {R : Type*} [CommRing R] (e₁ o₁ e₂ o₂ : R) :
    (e₁ * e₂ + o₁ * o₂) - (e₁ * o₂ + o₁ * e₂) =
      (e₁ - o₁) * (e₂ - o₂) := by
  ring

#print axioms quadratic_phase_sign_add
#print axioms quadratic_phase_linear_sum
#print axioms quadratic_phase_pair_sum
#print axioms even_odd_convolution_total
#print axioms even_odd_convolution_difference

end SemiprimeDiscussion
