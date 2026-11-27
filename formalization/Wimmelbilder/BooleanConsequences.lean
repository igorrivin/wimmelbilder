import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Sound algebraic consequences and exact candidate rechecking. A single
    evaluation homomorphism represents one shared assignment. The theorems
    do not assert bounded-degree completeness, compute a row space, or
    construct an affine candidate set. -/

/-- A satisfied equation remains satisfied after any left multiplier;
    monomial multiples are a special case. -/
theorem evaluated_multiple_zero {R S : Type*} [Semiring R] [Semiring S]
    (ev : R →+* S) (multiplier equation : R) (h : ev equation = 0) :
    ev (multiplier * equation) = 0 := by
  rw [map_mul, h, mul_zero]

/-- Any finite polynomial-coefficient combination of equations vanishes at
    the same evaluation whenever all its generators vanish there. -/
theorem evaluated_combination_zero {I R S : Type*} [Semiring R] [Semiring S]
    (ev : R →+* S) (indices : Finset I) (coefficient equation : I → R)
    (h : ∀ i ∈ indices, ev (equation i) = 0) :
    ev (∑ i ∈ indices, coefficient i * equation i) = 0 := by
  rw [map_sum]
  apply Finset.sum_eq_zero
  intro i hi
  exact evaluated_multiple_zero ev (coefficient i) (equation i) (h i hi)

/-- Boolean reduction is sound at an explicitly Boolean value. No Boolean
    identity is assumed for arbitrary elements of the coefficient ring. -/
theorem evaluated_boolean_equation_zero {R S : Type*} [Ring R] [Ring S]
    (ev : R →+* S) (x : R) (hx : ev x = 0 ∨ ev x = 1) :
    ev (x * x - x) = 0 := by
  rw [map_sub, map_mul]
  rcases hx with h | h <;> simp [h]

/-- Adding any specified family of such consequences preserves the
    satisfying assignments. Coefficients and generators are fixed; all
    equations are evaluated at one and the same assignment. -/
theorem shared_evaluation_consequences_iff
    {Assignment I J R S : Type*} [Semiring R] [Semiring S]
    (ev : Assignment → R →+* S) (indices : Finset I)
    (equation : I → R) (coefficient : J → I → R) (x : Assignment) :
    (∀ i ∈ indices, ev x (equation i) = 0) ↔
      (∀ i ∈ indices, ev x (equation i) = 0) ∧
      (∀ j, ev x (∑ i ∈ indices, coefficient j i * equation i) = 0) := by
  constructor
  · intro h
    exact ⟨h, fun j => evaluated_combination_zero (ev x) indices (coefficient j) equation h⟩
  · exact And.left

/-- If every original solution lies in a finite candidate set, checking
    every candidate against the original predicate recovers exactly the
    original finite solution set. Affinity of the candidates is unnecessary
    for soundness; it matters only to a separate acquisition/cost argument. -/
theorem rechecked_candidates_eq_solutions
    {Assignment : Type*} [Fintype Assignment] [DecidableEq Assignment]
    (original : Assignment → Prop) [DecidablePred original]
    (candidates : Finset Assignment)
    (hcover : ∀ x, original x → x ∈ candidates) :
    candidates.filter original = Finset.univ.filter original := by
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  exact ⟨And.right, fun hx => ⟨hcover x hx, hx⟩⟩

/-- Candidate rechecking preserves the exact natural-number count. -/
theorem rechecked_candidates_card
    {Assignment : Type*} [Fintype Assignment] [DecidableEq Assignment]
    (original : Assignment → Prop) [DecidablePred original]
    (candidates : Finset Assignment)
    (hcover : ∀ x, original x → x ∈ candidates) :
    (candidates.filter original).card = (Finset.univ.filter original).card := by
  rw [rechecked_candidates_eq_solutions original candidates hcover]

/-- In particular the unscaled count modulo four is preserved, even if
    the candidate set contains extraneous assignments before rechecking. -/
theorem rechecked_candidates_count_mod_four
    {Assignment : Type*} [Fintype Assignment] [DecidableEq Assignment]
    (original : Assignment → Prop) [DecidablePred original]
    (candidates : Finset Assignment)
    (hcover : ∀ x, original x → x ∈ candidates) :
    ((candidates.filter original).card : ZMod 4) =
      ((Finset.univ.filter original).card : ZMod 4) := by
  rw [rechecked_candidates_card original candidates hcover]

#print axioms evaluated_multiple_zero
#print axioms evaluated_combination_zero
#print axioms evaluated_boolean_equation_zero
#print axioms shared_evaluation_consequences_iff
#print axioms rechecked_candidates_eq_solutions
#print axioms rechecked_candidates_card
#print axioms rechecked_candidates_count_mod_four

end SemiprimeDiscussion
