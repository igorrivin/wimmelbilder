import Wimmelbilder.IntegerMixedDifference
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Integer differences along actual finite permutations have no generalized
zero-kernel.  The proof uses a finite sum of squares and permutation reindexing;
it is not valid after replacing the integers by characteristic two.  The
dyadic gcd identification and sparse-boundary acquisition remain separate. -/

def integerPermutationDifference {X : Type*} (s : X → X) (f : X → ℤ) : X → ℤ :=
  fun x => f (s x) - f x

theorem integer_permutation_difference_zero {X : Type*} (s : X → X) :
    integerPermutationDifference s (0 : X → ℤ) = 0 := by
  funext x
  simp [integerPermutationDifference]

/-- Actual successive orbit differences telescope, for every orbit length.
No cycle, transitivity or finite-domain hypothesis is needed here. -/
theorem integer_permutation_difference_geometric {X : Type*}
    (s : X → X) (f : X → ℤ) (r : ℕ) (x : X) :
    (∑ j ∈ Finset.range r, integerPermutationDifference s f (s^[j] x)) =
      f (s^[r] x) - f x := by
  induction r with
  | zero => simp
  | succ r ih =>
      rw [Finset.sum_range_succ, ih, Function.iterate_succ_apply']
      unfold integerPermutationDifference
      omega

/-- If the actual first difference is invariant under its permutation,
its square norm is zero. This derives zero from an integer finite sum,
not from a supplied mean-zero or orbit-constant hypothesis. -/
theorem integer_invariant_difference_square_sum_zero {X : Type*}
    [Fintype X] (s : X ≃ X) (f : X → ℤ)
    (hInv : ∀ x, integerPermutationDifference s f (s x) =
      integerPermutationDifference s f x) :
    (∑ x, (integerPermutationDifference s f x) ^ 2) = 0 := by
  have hShift :
      (∑ x, integerPermutationDifference s f x * f (s x)) =
        ∑ x, integerPermutationDifference s f x * f x := by
    calc
      (∑ x, integerPermutationDifference s f x * f (s x)) =
          ∑ x, integerPermutationDifference s f (s x) * f (s x) := by
        apply Finset.sum_congr rfl
        intro x _
        rw [hInv]
      _ = ∑ x, integerPermutationDifference s f x * f x :=
        s.sum_comp (fun x => integerPermutationDifference s f x * f x)
  calc
    (∑ x, (integerPermutationDifference s f x) ^ 2) =
        ∑ x, integerPermutationDifference s f x * (f (s x) - f x) := by
      apply Finset.sum_congr rfl
      intro x _
      rw [pow_two]
      rfl
    _ = (∑ x, integerPermutationDifference s f x * f (s x)) -
        ∑ x, integerPermutationDifference s f x * f x := by
      simp only [mul_sub, Finset.sum_sub_distrib]
    _ = 0 := by rw [hShift, sub_self]

/-- A finite integer permutation difference cannot have a nonzero image
lying in its own kernel. Empty finite domains are included. -/
theorem integer_permutation_difference_square_kernel {X : Type*}
    [Fintype X] (s : X ≃ X) (f : X → ℤ)
    (hSecond : integerPermutationDifference s (integerPermutationDifference s f) = 0) :
    integerPermutationDifference s f = 0 := by
  have hInv : ∀ x, integerPermutationDifference s f (s x) =
      integerPermutationDifference s f x := by
    intro x
    have hx := congrFun hSecond x
    exact sub_eq_zero.mp hx
  have hSum := integer_invariant_difference_square_sum_zero s f hInv
  funext x
  have hLe : (integerPermutationDifference s f x) ^ 2 ≤
      ∑ y, (integerPermutationDifference s f y) ^ 2 :=
    Finset.single_le_sum (fun y _ => sq_nonneg _) (Finset.mem_univ x)
  rw [hSum] at hLe
  change integerPermutationDifference s f x = 0
  nlinarith [sq_nonneg (integerPermutationDifference s f x)]

theorem integer_permutation_difference_iterate_zero {X : Type*}
    (s : X → X) (r : ℕ) :
    (integerPermutationDifference s)^[r] (0 : X → ℤ) = 0 := by
  induction r with
  | zero => rfl
  | succ r ih =>
      rw [Function.iterate_succ_apply', ih, integer_permutation_difference_zero]

/-- Every positive power of the actual difference operator has exactly
the first kernel, over the integers on an arbitrary finite permutation. -/
theorem integer_permutation_difference_iterate_kernel {X : Type*}
    [Fintype X] (s : X ≃ X) (r : ℕ) (f : X → ℤ) :
    (integerPermutationDifference s)^[r + 1] f = 0 ↔
      integerPermutationDifference s f = 0 := by
  constructor
  · induction r generalizing f with
    | zero => intro h; simpa using h
    | succ r ih =>
        intro h
        have hSecond : integerPermutationDifference s
            (integerPermutationDifference s f) = 0 := by
          apply ih
          simpa only [Function.iterate_succ_apply] using h
        exact integer_permutation_difference_square_kernel s f hSecond
  · intro h
    rw [Function.iterate_succ_apply, h]
    exact integer_permutation_difference_iterate_zero s r

/-- In particular, positive iterated annihilation is precisely actual
invariance under the permutation, not merely a formal kernel statement. -/
theorem integer_permutation_difference_iterate_iff_invariant {X : Type*}
    [Fintype X] (s : X ≃ X) (r : ℕ) (f : X → ℤ) :
    (integerPermutationDifference s)^[r + 1] f = 0 ↔
      ∀ x, f (s x) = f x := by
  rw [integer_permutation_difference_iterate_kernel]
  constructor
  · intro h x
    exact sub_eq_zero.mp (congrFun h x)
  · intro h
    funext x
    exact sub_eq_zero.mpr (h x)

#print axioms integer_permutation_difference_zero
#print axioms integer_permutation_difference_geometric
#print axioms integer_invariant_difference_square_sum_zero
#print axioms integer_permutation_difference_square_kernel
#print axioms integer_permutation_difference_iterate_zero
#print axioms integer_permutation_difference_iterate_kernel
#print axioms integer_permutation_difference_iterate_iff_invariant

end SemiprimeDiscussion
