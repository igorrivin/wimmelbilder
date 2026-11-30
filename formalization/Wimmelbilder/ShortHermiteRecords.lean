import Mathlib.Algebra.Polynomial.Derivative

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Literal value and derivative corrections for short Hermite records.
The univariate formulas apply after dehomogenizing the ordinary binary
construction. Coordinate inverses, short derivative acquisition, carry
heights, positivity and source costs remain ordinary mathematics. -/

/-- An actual linear-factor correction preserves the value at its root
and changes the derivative by the displayed evaluation. -/
theorem short_hermite_linear_update {R : Type*} [CommRing R]
    (F U : R[X]) (a b x : R) (hroot : b * x = a) :
    (F + (C b * X - C a) * U).eval x = F.eval x ∧
      (F + (C b * X - C a) * U).derivative.eval x =
        F.derivative.eval x + b * U.eval x := by
  have hvalue : (C b * X - C a : R[X]).eval x = 0 := by
    simp [hroot]
  have hderivative : (C b * X - C a : R[X]).derivative = C b := by
    simp
  constructor
  · simp [hvalue]
  · simp [derivative_add, derivative_mul, hvalue, hderivative]

/-- An actual squared linear factor preserves both value and derivative
at its root. No derivative-equality premise is supplied. -/
theorem short_hermite_double_update {R : Type*} [CommRing R]
    (F U : R[X]) (a b x : R) (hroot : b * x = a) :
    (F + (C b * X - C a) ^ 2 * U).eval x = F.eval x ∧
      (F + (C b * X - C a) ^ 2 * U).derivative.eval x =
        F.derivative.eval x := by
  have hvalue : (C b * X - C a : R[X]).eval x = 0 := by
    simp [hroot]
  constructor
  · simp [hvalue]
  · simp [derivative_add, derivative_mul, derivative_pow, hvalue]

#print axioms short_hermite_linear_update
#print axioms short_hermite_double_update

end SemiprimeDiscussion
