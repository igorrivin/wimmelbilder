import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

open scoped BigOperators

/-! Finite arithmetic for a supplied residual partition and pointwise
    menu bound. No geometric acquisition, all-origin property, or
    algorithmic running-time lower bound is asserted by this module. -/

/-- Splitting a nonnegative mass cannot reduce the sum of its truncated
pieces below the truncated total. -/
theorem min_add_le_min_add_min (a b c : ℕ) :
    min a (b + c) ≤ min a b + min a c := by
  omega

/-- The same truncation inequality for an arbitrary finite family,
including the empty family. -/
theorem min_sum_le_sum_min
    {J : Type*} (parts : Finset J) (a : ℕ) (b : J → ℕ) :
    min a (∑ j ∈ parts, b j) ≤ ∑ j ∈ parts, min a (b j) := by
  classical
  induction parts using Finset.induction_on with
  | empty => simp
  | @insert j parts hj ih =>
    simp only [Finset.sum_insert hj]
    exact (min_add_le_min_add_min a (b j) (∑ j ∈ parts, b j)).trans
      (Nat.add_le_add_left ih (min a (b j)))

/-- Full Cartesian partitioning cannot make the sum of pairwise minima
smaller than the minimum of the two total masses. -/
theorem cartesian_min_sum_lower_bound
    {I J : Type*} (left : Finset I) (right : Finset J)
    (a : I → ℕ) (b : J → ℕ) :
    min (∑ i ∈ left, a i) (∑ j ∈ right, b j) ≤
      ∑ i ∈ left, ∑ j ∈ right, min (a i) (b j) := by
  calc
    min (∑ i ∈ left, a i) (∑ j ∈ right, b j) =
        min (∑ j ∈ right, b j) (∑ i ∈ left, a i) := min_comm _ _
    _ ≤ ∑ i ∈ left, min (∑ j ∈ right, b j) (a i) :=
      min_sum_le_sum_min left (∑ j ∈ right, b j) a
    _ = ∑ i ∈ left, min (a i) (∑ j ∈ right, b j) := by
      simp only [min_comm]
    _ ≤ ∑ i ∈ left, ∑ j ∈ right, min (a i) (b j) := by
      apply Finset.sum_le_sum
      intro i hi
      exact min_sum_le_sum_min right (a i) b

/-- Any supplied per-pair score dominating the pairwise minimum obeys
the same total bound. This isolates the numerical interface from the
geometric proof that an actual residual menu satisfies it. -/
theorem residual_score_sum_lower_bound
    {I J : Type*} (left : Finset I) (right : Finset J)
    (a : I → ℕ) (b : J → ℕ) (score : I → J → ℕ)
    (hScore : ∀ i ∈ left, ∀ j ∈ right, min (a i) (b j) ≤ score i j) :
    min (∑ i ∈ left, a i) (∑ j ∈ right, b j) ≤
      ∑ i ∈ left, ∑ j ∈ right, score i j := by
  apply (cartesian_min_sum_lower_bound left right a b).trans
  apply Finset.sum_le_sum
  intro i hi
  apply Finset.sum_le_sum
  intro j hj
  exact hScore i hi j hj

/-- When the boundary alternatives all equal a+b and a≤R, the stated
menu is exactly one query charge plus min(a,b). -/
theorem zero_overlap_menu_score
    (R a b : ℕ) (hA : a ≤ R) :
    1 + min R (min a (min b (a + b))) = 1 + min a b := by
  have hSum : b ≤ a + b := by omega
  have hMin : min a b ≤ R := (min_le_left a b).trans hA
  rw [min_eq_left hSum, min_eq_right hMin]

/-- The concrete zero-overlap menu obeys the partition bound under
explicit per-source-piece bounds. Empty source or target families are
included, and no positivity assumption on the pieces is needed. -/
theorem zero_overlap_menu_sum_lower_bound
    {I J : Type*} (left : Finset I) (right : Finset J)
    (R : ℕ) (a : I → ℕ) (b : J → ℕ)
    (hA : ∀ i ∈ left, a i ≤ R) :
    min (∑ i ∈ left, a i) (∑ j ∈ right, b j) ≤
      ∑ i ∈ left, ∑ j ∈ right,
        (1 + min R (min (a i) (min (b j) (a i + b j)))) := by
  apply residual_score_sum_lower_bound left right a b
    (fun i j => 1 + min R (min (a i) (min (b j) (a i + b j))))
  intro i hi j hj
  rw [zero_overlap_menu_score R (a i) (b j) (hA i hi)]
  omega

#print axioms min_add_le_min_add_min
#print axioms min_sum_le_sum_min
#print axioms cartesian_min_sum_lower_bound
#print axioms residual_score_sum_lower_bound
#print axioms zero_overlap_menu_score
#print axioms zero_overlap_menu_sum_lower_bound

end SemiprimeDiscussion
