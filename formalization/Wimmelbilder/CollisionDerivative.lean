import Mathlib.Algebra.Polynomial.Derivative

namespace SemiprimeDiscussion

open scoped BigOperators
open Polynomial

/-! Formal derivative readout for an indexed product of linear factors.
    The coefficient ring may have zero divisors and observed values may
    repeat. This is an algebraic identity, not an algorithm or probability
    theorem, and nonunit detection alone is not asserted to give a factor. -/

/-- Evaluating the derivative of the full product at an indexed root gives
    exactly the product of its differences from all other indexed roots.
    Distinct indices may carry equal values. -/
theorem collision_derivative_eval
    {I R : Type*} [DecidableEq I] [CommRing R]
    (s : Finset I) (x : I → R) (i : I) (hi : i ∈ s) :
    eval (x i) (derivative (∏ j ∈ s, (X - C (x j)))) =
      ∏ j ∈ s.erase i, (x i - x j) := by
  rw [← Finset.mul_prod_erase s (fun j => X - C (x j)) hi]
  rw [derivative_mul, derivative_X_sub_C]
  simp [eval_prod]

/-- Finite-type specialization: the omitted position is the index i, not
    the value x i, so multiplicities of repeated observations are retained. -/
theorem collision_derivative_eval_univ
    {I R : Type*} [Fintype I] [DecidableEq I] [CommRing R]
    (x : I → R) (i : I) :
    eval (x i) (derivative (∏ j, (X - C (x j)))) =
      ∏ j ∈ Finset.univ.erase i, (x i - x j) :=
  collision_derivative_eval Finset.univ x i (Finset.mem_univ i)

/-- A nonunit derivative value is equivalent to at least one nonunit
    indexed difference. This remains valid over arbitrary commutative rings. -/
theorem nonunit_collision_derivative_iff
    {I R : Type*} [DecidableEq I] [CommRing R]
    (s : Finset I) (x : I → R) (i : I) (hi : i ∈ s) :
    ¬ IsUnit (eval (x i) (derivative (∏ j ∈ s, (X - C (x j))))) ↔
      ∃ j ∈ s.erase i, ¬ IsUnit (x i - x j) := by
  classical
  rw [collision_derivative_eval s x i hi]
  simp only [IsUnit.prod_iff, not_forall, exists_prop]

#print axioms collision_derivative_eval
#print axioms collision_derivative_eval_univ
#print axioms nonunit_collision_derivative_iff

end SemiprimeDiscussion
