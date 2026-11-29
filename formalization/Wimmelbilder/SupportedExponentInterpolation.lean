import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

section
variable {R : Type*} [CommRing R]

noncomputable def supportedQuadratic (c : R) : R[X] :=
  X ^ 2 + C c * X - 1

noncomputable def supportedOtherProduct {I : Type*}
    (s : Finset I) (c : R) (a : I → R) : R[X] :=
  ∏ i ∈ s, supportedQuadratic (c + a i)

/-- The literal finite polynomial; no interpolation or evaluation
conclusion is supplied as part of its definition. -/
noncomputable def supportedExponentPolynomial {I : Type*}
    (s : Finset I) (c t : R) (a : I → R) : R[X] :=
  1 - C t * supportedOtherProduct s c a * (X + C c) ^ (s.card - 1)

/-- The inverse needed by the construction is derived from the actual
quadratic root equation, even in a ring with zero divisors. -/
theorem supported_root_inverse (c y : R) (hy : y ^ 2 + c * y - 1 = 0) :
    y * (y + c) = 1 := by
  calc
    y * (y + c) = (y ^ 2 + c * y - 1) + 1 := by ring
    _ = 1 := by rw [hy, zero_add]

/-- Every shifted quadratic has its literal linear value at the base root. -/
theorem supported_shifted_quadratic_eval (c a y : R)
    (hy : y ^ 2 + c * y - 1 = 0) :
    (supportedQuadratic (c + a)).eval y = a * y := by
  simp only [supportedQuadratic, eval_sub, eval_add, eval_pow, eval_X,
    eval_mul, eval_C, eval_one]
  calc
    y ^ 2 + (c + a) * y - 1 = (y ^ 2 + c * y - 1) + a * y := by ring
    _ = a * y := by rw [hy, zero_add]

/-- The actual finite product retains all shifted factors and their
multiplicities; its evaluation is the acquired coefficient product. -/
theorem supported_other_product_eval {I : Type*}
    (s : Finset I) (c : R) (a : I → R) (y : R)
    (hy : y ^ 2 + c * y - 1 = 0) :
    (supportedOtherProduct s c a).eval y = (∏ i ∈ s, a i) * y ^ s.card := by
  rw [supportedOtherProduct, eval_prod]
  simp_rw [supported_shifted_quadratic_eval c _ y hy]
  rw [Finset.prod_mul_distrib]
  simp only [Finset.prod_const]

/-- The specific power cancellation uses the derived inverse rather
than a supplied division or invertibility oracle. -/
theorem supported_inverse_power (c y : R) (r : ℕ) (hr : 1 ≤ r)
    (hy : y ^ 2 + c * y - 1 = 0) :
    y ^ r * (y + c) ^ (r - 1) = y := by
  have hp : y ^ r = y ^ (r - 1) * y := by
    rw [← pow_succ, Nat.sub_add_cancel hr]
  calc
    y ^ r * (y + c) ^ (r - 1) =
        y * (y ^ (r - 1) * (y + c) ^ (r - 1)) := by rw [hp]; ring
    _ = y * (y * (y + c)) ^ (r - 1) := by rw [mul_pow]
    _ = y := by rw [supported_root_inverse c y hy, one_pow, mul_one]

/-- The initialized coefficient relation derives the desired base
value of the actual polynomial, without assuming interpolation. -/
theorem supported_exponent_base_eval {I : Type*}
    (s : Finset I) (hs : 1 ≤ s.card) (c t : R) (a : I → R)
    (hc : c = t * ∏ i ∈ s, a i) (y : R)
    (hy : y ^ 2 + c * y - 1 = 0) :
    (supportedExponentPolynomial s c t a).eval y = y ^ 2 := by
  rw [supportedExponentPolynomial, eval_sub, eval_one, eval_mul, eval_mul,
    eval_C, supported_other_product_eval s c a y hy,
    eval_pow, eval_add, eval_X, eval_C]
  calc
    1 - t * ((∏ i ∈ s, a i) * y ^ s.card) * (y + c) ^ (s.card - 1) =
        1 - (t * ∏ i ∈ s, a i) *
          (y ^ s.card * (y + c) ^ (s.card - 1)) := by ring
    _ = 1 - c * y := by rw [← hc, supported_inverse_power c y s.card hs hy]
    _ = y ^ 2 := by
      calc
        1 - c * y = y ^ 2 - (y ^ 2 + c * y - 1) := by ring
        _ = y ^ 2 := by rw [hy, sub_zero]

/-- At a root of any retained shifted factor, that literal factor
annihilates the finite product and leaves the value one. -/
theorem supported_exponent_other_eval {I : Type*} [DecidableEq I]
    (s : Finset I) (c t : R) (a : I → R) (j : I) (hj : j ∈ s)
    (z : R) (hz : z ^ 2 + (c + a j) * z - 1 = 0) :
    (supportedExponentPolynomial s c t a).eval z = 1 := by
  have hz' : (supportedQuadratic (c + a j)).eval z = 0 := by
    simpa only [supportedQuadratic, eval_sub, eval_add, eval_pow, eval_X,
      eval_mul, eval_C, eval_one] using hz
  have hp : (supportedOtherProduct s c a).eval z = 0 := by
    rw [supportedOtherProduct, eval_prod]
    exact Finset.prod_eq_zero hj hz'
  simp only [supportedExponentPolynomial, eval_sub, eval_one, eval_mul,
    eval_C, hp, mul_zero, zero_mul, sub_zero]

end

#print axioms supported_root_inverse
#print axioms supported_shifted_quadratic_eval
#print axioms supported_other_product_eval
#print axioms supported_inverse_power
#print axioms supported_exponent_base_eval
#print axioms supported_exponent_other_eval

end SemiprimeDiscussion
