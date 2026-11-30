import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Finite algebra for the divided-difference original-seed readout.
The polynomial identity is supplied explicitly; its integer construction,
field integrality, trace-dual readout, source law and costs are ordinary. -/

/-- Differentiating the actual divided-difference identity acquires the
selected value of `W`. Only the explicit inverse of `Q` is used. -/
theorem divided_difference_seed_derivative {R : Type*} [CommRing R]
    (f W : R[X]) (S Q r g qinv : R) (d : ℕ) (hd : 1 ≤ d)
    (hinv : qinv * Q = 1) (hroot : r = Q * g)
    (hidentity : C (S ^ 2) - C (Q ^ d) * f = (C r - C Q * X) * W) :
    W.eval g = Q ^ (d - 1) * f.derivative.eval g := by
  have hdiff := congrArg (fun p : R[X] => p.derivative.eval g) hidentity
  have hproduct : Q ^ d * f.derivative.eval g = Q * W.eval g := by
    simpa only [derivative_sub, derivative_mul, derivative_C, derivative_X,
      zero_mul, mul_one, zero_add, zero_sub, eval_add, eval_sub, eval_mul,
      eval_neg, eval_C, eval_X, eval_zero, hroot, sub_self, add_zero,
      neg_mul, neg_inj] using hdiff
  have hpower : Q ^ d = Q * Q ^ (d - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel hd]
  calc
    W.eval g = (qinv * Q) * W.eval g := by rw [hinv, one_mul]
    _ = qinv * (Q * W.eval g) := mul_assoc _ _ _
    _ = qinv * (Q ^ d * f.derivative.eval g) := by rw [hproduct]
    _ = Q ^ (d - 1) * f.derivative.eval g := by
      rw [hpower, ← mul_assoc, ← mul_assoc, hinv, one_mul]

/-- A square root of the acquired inverse seed gives a literal inverse
and a square root of the original seed in any commutative residue ring. -/
theorem divided_difference_seed_root_readout {R : Type*} [CommRing R]
    (w y seed : R) (hsquare : y ^ 2 = w) (hcalibration : seed * w = 1) :
    y * (seed * y) = 1 ∧ (seed * y) * y = 1 ∧ (seed * y) ^ 2 = seed := by
  have hinverse : y * (seed * y) = 1 := by
    calc
      y * (seed * y) = seed * y ^ 2 := by ring
      _ = 1 := by rw [hsquare, hcalibration]
  refine ⟨hinverse, ?_, ?_⟩
  · simpa [mul_comm] using hinverse
  · calc
      (seed * y) ^ 2 = seed * (seed * y ^ 2) := by ring
      _ = seed := by rw [hsquare, hcalibration, mul_one]

#print axioms divided_difference_seed_derivative
#print axioms divided_difference_seed_root_readout

end SemiprimeDiscussion
