import Wimmelbilder.ParallelCosetMerge
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact local arithmetic for a parity-only affine-message compiler.
    Reducing natural coefficients modulo two commutes with finite addition,
    multiplication, and summation. Private-variable rules apply after all
    factors that depend on that variable, including requested pins, have
    been included. No implementation, elimination order, acquisition bound,
    or global compiler complexity is formalized here. General affine-fiber
    parity is already covered by AffineFiberParity. -/

/-- A natural weighted indicator may be reduced coefficientwise. -/
theorem affine_parity_cast_indicator (P : Prop) [Decidable P] (weight : ℕ) :
    ((if P then weight else 0 : ℕ) : ZMod 2) =
      if P then (weight : ZMod 2) else 0 := by
  by_cases h : P <;> simp [h]

/-- The parity of a finite sum of products is unchanged if every supplied
    weighted indicator is reduced before any multiplication or addition.
    Pin predicates may be included among the supplied factors. -/
theorem affine_parity_sum_product_cast {X J : Type*}
    (states : Finset X) (factors : Finset J)
    (support : J → X → Prop) [∀ j x, Decidable (support j x)]
    (weight : J → X → ℕ) :
    ((∑ x ∈ states, ∏ j ∈ factors,
      if support j x then weight j x else 0 : ℕ) : ZMod 2) =
      ∑ x ∈ states, ∏ j ∈ factors,
        if support j x then (weight j x : ZMod 2) else 0 := by
  simp only [Nat.cast_sum, Nat.cast_prod, affine_parity_cast_indicator]

/-- Addition of two terms with identical support adds their parity
    weights, so an implementation can combine them by XOR. -/
theorem affine_parity_same_support_add (P : Prop) [Decidable P]
    (a b : ZMod 2) :
    (if P then a else 0) + (if P then b else 0) =
      if P then a + b else 0 := by
  by_cases h : P <;> simp [h]

/-- Two identical weighted terms cancel, including when their shared
    support is nonempty. This is specific to parity coefficients. -/
theorem affine_parity_duplicate_cancel (P : Prop) [Decidable P]
    (weight : ZMod 2) :
    (if P then weight else 0) + (if P then weight else 0) = 0 := by
  exact CharTwo.add_self_eq_zero _

/-- An affine pivot fixing the private bit substitutes its forced value.
    The remaining supplied expression can include any other factors or
    pins depending on that bit. -/
theorem affine_parity_forced_substitution (t : ZMod 2)
    (f : ZMod 2 → ZMod 2) :
    (∑ z : ZMod 2, if z = t then f z else 0) = f t := by
  simp

/-- If the entire current term is independent of an unforced private bit,
    its two equal contributions cancel. This hypothesis does not permit
    postponing a pin or any other factor that depends on that bit. -/
theorem affine_parity_unforced_cancellation (weight : ZMod 2) :
    (∑ _z : ZMod 2, weight) = 0 := by
  have h : ∀ w : ZMod 2, (∑ _z : ZMod 2, w) = 0 := by decide
  exact h weight

/-- Both consistency cases for a zero pivot coefficient contribute zero
    in parity; a nonzero coefficient forces exactly one private value. -/
theorem affine_parity_single_equation (a b weight : ZMod 2) :
    (∑ z : ZMod 2, if a * z = b then weight else 0) =
      if a = 0 then 0 else weight := by
  have h : ∀ a b w : ZMod 2,
      (∑ z : ZMod 2, if a * z = b then w else 0) =
        if a = 0 then 0 else w := by decide
  exact h a b weight

/-- Distinct parallel supports with the same parity weight merge into
    their affine parent. This is obtained from the exact natural-number
    identity, retaining its difference-pivot hypothesis. -/
theorem affine_parity_parallel_merge {I : Type*}
    [Fintype I] [DecidableEq I]
    (y b c : I → ZMod 2) (k : I) (hk : b k + c k = 1)
    (weight : ZMod 2) :
    (if parallelCosetParent y b c k then weight else 0) =
      (if y = b then weight else 0) + (if y = c then weight else 0) := by
  have h := congrArg (fun a : ℕ => (a : ZMod 2))
    (parallel_coset_weighted_indicator y b c k hk weight.val)
  simpa only [Nat.cast_add, affine_parity_cast_indicator,
    ZMod.natCast_zmod_val] using h

#print axioms affine_parity_cast_indicator
#print axioms affine_parity_sum_product_cast
#print axioms affine_parity_same_support_add
#print axioms affine_parity_duplicate_cancel
#print axioms affine_parity_forced_substitution
#print axioms affine_parity_unforced_cancellation
#print axioms affine_parity_single_equation
#print axioms affine_parity_parallel_merge

end SemiprimeDiscussion
