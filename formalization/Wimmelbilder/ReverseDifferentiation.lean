import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Forward perturbations and reverse adjoints for fixed addition/product
    expressions. Identities hold over a commutative ring, including rings
    with nilpotents. There is no value-dependent pruning or Boolean
    idempotence. This module does not verify a shared DAG, a Python tape,
    its storage, or a linear-time implementation of the recursive rules. -/

/-- A fixed arithmetic expression; input values do not select its shape. -/
inductive ArithmeticExpr (I R : Type*) where
  | const : R → ArithmeticExpr I R
  | input : I → ArithmeticExpr I R
  | add : ArithmeticExpr I R → ArithmeticExpr I R → ArithmeticExpr I R
  | mul : ArithmeticExpr I R → ArithmeticExpr I R → ArithmeticExpr I R

/-- Ordinary evaluation of the fixed expression. -/
def arithmeticValue {I R : Type*} [CommRing R]
    (x : I → R) : ArithmeticExpr I R → R
  | .const a => a
  | .input i => x i
  | .add f g => arithmeticValue x f + arithmeticValue x g
  | .mul f g => arithmeticValue x f * arithmeticValue x g

/-- Forward directional derivative, with the product rule imposed locally. -/
def arithmeticDirectional {I R : Type*} [CommRing R]
    (x v : I → R) : ArithmeticExpr I R → R
  | .const _ => 0
  | .input i => v i
  | .add f g => arithmeticDirectional x v f + arithmeticDirectional x v g
  | .mul f g => arithmeticDirectional x v f * arithmeticValue x g +
      arithmeticValue x f * arithmeticDirectional x v g

/-- Reverse adjoint contributions to each input. Repeated occurrences add,
    rather than being identified by Boolean idempotence. -/
def arithmeticPullback {I R : Type*} [CommRing R] [DecidableEq I]
    (x : I → R) : ArithmeticExpr I R → R → I → R
  | .const _, _ => fun _ => 0
  | .input i, adj => fun j => if j = i then adj else 0
  | .add f g, adj => fun j =>
      arithmeticPullback x f adj j + arithmeticPullback x g adj j
  | .mul f g, adj => fun j =>
      arithmeticPullback x f (adj * arithmeticValue x g) j +
      arithmeticPullback x g (adj * arithmeticValue x f) j

/-- Over a square-zero perturbation, forward propagation is exact, not an
    asymptotic approximation. This also validates evaluation in dual rings. -/
theorem arithmetic_square_zero_expansion
    {I R : Type*} [CommRing R]
    (f : ArithmeticExpr I R) (x v : I → R) (epsilon : R)
    (hepsilon : epsilon * epsilon = 0) :
    arithmeticValue (fun i => x i + epsilon * v i) f =
      arithmeticValue x f + epsilon * arithmeticDirectional x v f := by
  induction f with
  | const a => simp [arithmeticValue, arithmeticDirectional]
  | input i => rfl
  | add f g hf hg =>
    simp only [arithmeticValue, arithmeticDirectional, hf, hg]
    ring
  | mul f g hf hg =>
    simp only [arithmeticValue, arithmeticDirectional, hf, hg]
    calc
      _ = arithmeticValue x f * arithmeticValue x g +
          epsilon * (arithmeticDirectional x v f * arithmeticValue x g +
            arithmeticValue x f * arithmeticDirectional x v g) +
          (epsilon * epsilon) *
            (arithmeticDirectional x v f * arithmeticDirectional x v g) := by ring
      _ = _ := by rw [hepsilon]; ring

/-- Reverse contributions paired with any input direction equal the
    outgoing adjoint times the forward directional derivative. -/
theorem arithmetic_pullback_pairing
    {I R : Type*} [Fintype I] [DecidableEq I] [CommRing R]
    (f : ArithmeticExpr I R) (x v : I → R) (adj : R) :
    (∑ i, arithmeticPullback x f adj i * v i) =
      adj * arithmeticDirectional x v f := by
  induction f generalizing adj with
  | const a => simp [arithmeticPullback, arithmeticDirectional]
  | input i => simp [arithmeticPullback, arithmeticDirectional, ite_mul]
  | add f g hf hg =>
    simp only [arithmeticPullback, arithmeticDirectional, add_mul,
      Finset.sum_add_distrib, hf, hg]
    ring
  | mul f g hf hg =>
    simp only [arithmeticPullback, arithmeticDirectional, add_mul,
      Finset.sum_add_distrib, hf, hg]
    ring

/-- One reverse pass with output adjoint one gives all input-direction
    coefficients in the preceding exact pairing identity. -/
theorem arithmetic_gradient_directional
    {I R : Type*} [Fintype I] [DecidableEq I] [CommRing R]
    (f : ArithmeticExpr I R) (x v : I → R) :
    (∑ i, arithmeticPullback x f 1 i * v i) =
      arithmeticDirectional x v f := by
  simpa using arithmetic_pullback_pairing f x v (1 : R)

#print axioms arithmetic_square_zero_expansion
#print axioms arithmetic_pullback_pairing
#print axioms arithmetic_gradient_directional

end SemiprimeDiscussion
