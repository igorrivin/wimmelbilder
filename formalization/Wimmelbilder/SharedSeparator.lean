import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact contraction across common variables. The separator is summed
    once, after the two conditional tables have been multiplied entrywise.
    No acquisition method or small-width representation is asserted. -/

/-- Summing private assignments separately is exact while retaining the
    same separator value in both conditional factors. This is not the
    product of two independently summed separator totals. -/
theorem shared_separator_contraction
    {S A B R : Type*} [CommSemiring R]
    (separators : Finset S) (leftAssignments : Finset A)
    (rightAssignments : Finset B) (f : S → A → R) (g : S → B → R) :
    (∑ s ∈ separators, ∑ a ∈ leftAssignments, ∑ b ∈ rightAssignments,
      f s a * g s b) =
      ∑ s ∈ separators,
        (∑ a ∈ leftAssignments, f s a) * (∑ b ∈ rightAssignments, g s b) := by
  simp only [Finset.sum_mul]
  simp only [Finset.mul_sum]

/-- Indicators multiply to the indicator of conjunction on one assignment. -/
theorem shared_assignment_indicator_product
    {R : Type*} [Semiring R] (P Q : Prop) [Decidable P] [Decidable Q] :
    (if P ∧ Q then (1 : R) else 0) =
      (if P then (1 : R) else 0) * (if Q then (1 : R) else 0) := by
  by_cases hp : P <;> by_cases hq : Q <;> simp [hp, hq]

/-- Exact joint counting for two predicates whose private assignments
    overlap only in their explicitly shared separator argument. -/
theorem shared_separator_conjunction_count
    {S A B : Type*}
    (separators : Finset S) (leftAssignments : Finset A)
    (rightAssignments : Finset B) (P : S → A → Prop) (Q : S → B → Prop)
    [∀ s a, Decidable (P s a)]
    [∀ s b, Decidable (Q s b)] :
    (∑ s ∈ separators, ∑ a ∈ leftAssignments, ∑ b ∈ rightAssignments,
      if P s a ∧ Q s b then (1 : ℕ) else 0) =
      ∑ s ∈ separators,
        (∑ a ∈ leftAssignments, if P s a then (1 : ℕ) else 0) *
        (∑ b ∈ rightAssignments, if Q s b then (1 : ℕ) else 0) := by
  simp_rw [shared_assignment_indicator_product]
  exact shared_separator_contraction separators leftAssignments rightAssignments
    (fun s a => if P s a then 1 else 0) (fun s b => if Q s b then 1 else 0)

/-! The following values are supplied conditional counts. Their acquisition
    from polynomial constraints is checked separately in Python. Indices
    0,...,7 encode the common separator's three bits in little-endian order. -/

def suppliedSeparatorLeftTable : ℕ → ℕ
  | 0 => 4
  | 1 => 3
  | 2 => 3
  | 3 => 2
  | 4 => 2
  | 5 => 3
  | 6 => 3
  | 7 => 4
  | _ => 0

def suppliedSeparatorRightTable : ℕ → ℕ
  | 0 => 3
  | 1 => 4
  | 2 => 4
  | 3 => 3
  | 4 => 3
  | 5 => 4
  | 6 => 4
  | 7 => 3
  | _ => 0

/-- Kernel-checked contraction of supplied tables, not a proof of their
    acquisition from the arithmetic constraints. -/
theorem supplied_separator_contraction_84 :
    (∑ s ∈ Finset.range 8,
      suppliedSeparatorLeftTable s * suppliedSeparatorRightTable s) = 84 := by
  decide

theorem supplied_separator_marginal_totals :
    (∑ s ∈ Finset.range 8, suppliedSeparatorLeftTable s) = 24 ∧
      (∑ s ∈ Finset.range 8, suppliedSeparatorRightTable s) = 28 := by
  decide

#print axioms shared_separator_contraction
#print axioms shared_assignment_indicator_product
#print axioms shared_separator_conjunction_count
#print axioms supplied_separator_contraction_84
#print axioms supplied_separator_marginal_totals

end SemiprimeDiscussion
