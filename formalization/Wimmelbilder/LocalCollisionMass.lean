import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Rat.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Finite weighted mismatch identities for an arbitrary joint cell table.
    Coordinates need not be independent. No normalization, sampling process,
    probability measure, or independence between separate draws is asserted.
    The semiring identities apply directly to natural-number counts; the
    rational corollaries allow nonnegative normalized or unnormalized mass. -/

variable {A B R : Type*} [Fintype A] [Fintype B]
  [DecidableEq A] [DecidableEq B]

/-- First-coordinate marginal weight. -/
def collisionRowMass [AddCommMonoid R] (w : A → B → R) (a : A) : R :=
  ∑ b, w a b

/-- Second-coordinate marginal weight. -/
def collisionColumnMass [AddCommMonoid R] (w : A → B → R) (b : B) : R :=
  ∑ a, w a b

/-- Weight of cells with exactly one matching coordinate relative to (a,b). -/
def conditionalMismatchMass [AddCommMonoid R] (w : A → B → R) (a : A) (b : B) : R :=
  (∑ b', if b = b' then 0 else w a b') +
    ∑ a', if a = a' then 0 else w a' b

/-- Total ordered-pair mismatch weight, obtained by weighting the first cell. -/
def pairMismatchMass [Semiring R] (w : A → B → R) : R :=
  ∑ a, ∑ b, w a b * conditionalMismatchMass w a b

/-- Removing one term from a sum and restoring it leaves the full sum. -/
theorem excluded_sum_add_self
    {I : Type*} [Fintype I] [DecidableEq I] [AddCommMonoid R]
    (f : I → R) (i : I) :
    (∑ j, if i = j then 0 else f j) + f i = ∑ j, f j := by
  have h : (∑ j, if i = j then f j else 0) = f i := by simp
  rw [← h, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j hj
  split <;> simp

/-- Conditional mismatch plus twice the joint cell is the sum of marginals.
    The subtraction-free form is valid for natural counts as well as weights. -/
theorem conditional_mismatch_add_diagonal [CommSemiring R]
    (w : A → B → R) (a : A) (b : B) :
    conditionalMismatchMass w a b + 2 * w a b =
      collisionRowMass w a + collisionColumnMass w b := by
  unfold conditionalMismatchMass collisionRowMass collisionColumnMass
  calc
    _ = ((∑ b', if b = b' then 0 else w a b') + w a b) +
        ((∑ a', if a = a' then 0 else w a' b) + w a b) := by ring
    _ = _ := by rw [excluded_sum_add_self, excluded_sum_add_self]

/-- The conditional definition is exactly the weighted indicator sum for
    equality in one coordinate and inequality in the other. -/
theorem conditional_mismatch_indicator [CommSemiring R]
    (w : A → B → R) (a : A) (b : B) :
    conditionalMismatchMass w a b =
      ∑ a', ∑ b',
        if (a = a' ∧ b ≠ b') ∨ (a ≠ a' ∧ b = b') then w a' b' else 0 := by
  have hcell : ∀ a' b',
      (if (a = a' ∧ b ≠ b') ∨ (a ≠ a' ∧ b = b') then w a' b' else 0) =
      (if a = a' then (if b = b' then 0 else w a' b') else 0) +
      (if b = b' then (if a = a' then 0 else w a' b') else 0) := by
    intro a' b'
    by_cases ha : a = a' <;> by_cases hb : b = b' <;> simp [ha, hb]
  simp_rw [hcell]
  simp only [Finset.sum_add_distrib]
  unfold conditionalMismatchMass
  congr 1
  · simp
  · simp

/-- Exact squared-marginal formula, in subtraction-free semiring form.
    It does not factor the joint table into a product of marginals. -/
theorem pair_mismatch_add_diagonal_squares [CommSemiring R]
    (w : A → B → R) :
    pairMismatchMass w + 2 * (∑ a, ∑ b, w a b ^ 2) =
      (∑ a, collisionRowMass w a ^ 2) +
        ∑ b, collisionColumnMass w b ^ 2 := by
  calc
    _ = ∑ a, ∑ b, (w a b * conditionalMismatchMass w a b + 2 * w a b ^ 2) := by
      simp [pairMismatchMass, Finset.sum_add_distrib, Finset.mul_sum]
    _ = ∑ a, ∑ b, (w a b * collisionRowMass w a + w a b * collisionColumnMass w b) := by
      apply Finset.sum_congr rfl
      intro a ha
      apply Finset.sum_congr rfl
      intro b hb
      calc
        _ = w a b * (conditionalMismatchMass w a b + 2 * w a b) := by ring
        _ = _ := by rw [conditional_mismatch_add_diagonal]; ring
    _ = _ := by
      simp only [Finset.sum_add_distrib]
      congr 1
      · simp only [← Finset.sum_mul, collisionRowMass, pow_two]
      · rw [Finset.sum_comm]
        simp only [← Finset.sum_mul, collisionColumnMass, pow_two]

/-- The familiar difference formula for arbitrary rational joint weights. -/
theorem rational_pair_mismatch_formula (w : A → B → ℚ) :
    pairMismatchMass w =
      (∑ a, collisionRowMass w a ^ 2) + (∑ b, collisionColumnMass w b ^ 2) -
        2 * (∑ a, ∑ b, w a b ^ 2) :=
  (eq_sub_iff_add_eq).mpr (pair_mismatch_add_diagonal_squares w)

/-- The conditional rational formula h = row + column - twice the cell. -/
theorem rational_conditional_mismatch_formula (w : A → B → ℚ) (a : A) (b : B) :
    conditionalMismatchMass w a b = collisionRowMass w a +
      collisionColumnMass w b - 2 * w a b :=
  (eq_sub_iff_add_eq).mpr (conditional_mismatch_add_diagonal w a b)

/-- Nonnegative joint weights give nonnegative conditional mismatch mass. -/
theorem conditional_mismatch_nonneg (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) (a : A) (b : B) :
    0 ≤ conditionalMismatchMass w a b := by
  apply add_nonneg
  · apply Finset.sum_nonneg
    intro b' hb'
    split
    · exact le_rfl
    · exact hw a b'
  · apply Finset.sum_nonneg
    intro a' ha'
    split
    · exact le_rfl
    · exact hw a' b

/-- Nonnegative joint weights give nonnegative total mismatch mass. -/
theorem pair_mismatch_nonneg (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) : 0 ≤ pairMismatchMass w := by
  apply Finset.sum_nonneg
  intro a ha
  apply Finset.sum_nonneg
  intro b hb
  exact mul_nonneg (hw a b) (conditional_mismatch_nonneg w hw a b)

omit [DecidableEq A] [DecidableEq B] in
/-- Joint squared mass is no larger than squared row-marginal mass. -/
theorem joint_squares_le_row_squares (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) :
    (∑ a, ∑ b, w a b ^ 2) ≤ ∑ a, collisionRowMass w a ^ 2 := by
  calc
    _ ≤ ∑ a, ∑ b, w a b * collisionRowMass w a := by
      apply Finset.sum_le_sum
      intro a ha
      apply Finset.sum_le_sum
      intro b hb
      have hcell : w a b ≤ collisionRowMass w a :=
        Finset.single_le_sum (fun b' hb' => hw a b') (Finset.mem_univ b)
      simpa only [pow_two] using mul_le_mul_of_nonneg_left hcell (hw a b)
    _ = _ := by simp only [← Finset.sum_mul, collisionRowMass, pow_two]

omit [DecidableEq A] [DecidableEq B] in
/-- Joint squared mass is no larger than squared column-marginal mass. -/
theorem joint_squares_le_column_squares (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) :
    (∑ a, ∑ b, w a b ^ 2) ≤ ∑ b, collisionColumnMass w b ^ 2 := by
  have h := joint_squares_le_row_squares (fun b a => w a b) (fun b a => hw a b)
  rw [Finset.sum_comm] at h
  exact h

/-- Dropping the nonnegative joint square correction gives an upper bound.
    No coordinate-independence premise is needed. -/
theorem pair_mismatch_le_marginal_squares (w : A → B → ℚ) :
    pairMismatchMass w ≤ (∑ a, collisionRowMass w a ^ 2) +
      ∑ b, collisionColumnMass w b ^ 2 := by
  have h := pair_mismatch_add_diagonal_squares w
  have hq : 0 ≤ ∑ a, ∑ b, w a b ^ 2 :=
    Finset.sum_nonneg (fun a ha => Finset.sum_nonneg (fun b hb => sq_nonneg (w a b)))
  linarith

/-- Unequal marginal concentration forces mismatch: each marginal square
    sum is bounded by the other plus the mismatch mass. Equivalently, their
    absolute difference is a lower bound on mismatch mass. -/
theorem marginal_concentration_mismatch_bounds (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) :
    ((∑ a, collisionRowMass w a ^ 2) ≤ pairMismatchMass w +
      ∑ b, collisionColumnMass w b ^ 2) ∧
    ((∑ b, collisionColumnMass w b ^ 2) ≤ pairMismatchMass w +
      ∑ a, collisionRowMass w a ^ 2) := by
  have hid := pair_mismatch_add_diagonal_squares w
  have hrow := joint_squares_le_row_squares w hw
  have hcol := joint_squares_le_column_squares w hw
  constructor <;> linarith

/-- Absolute marginal-concentration difference is a lower bound on mismatch. -/
theorem marginal_concentration_absolute_lower (w : A → B → ℚ)
    (hw : ∀ a b, 0 ≤ w a b) :
    |(∑ a, collisionRowMass w a ^ 2) - (∑ b, collisionColumnMass w b ^ 2)| ≤
      pairMismatchMass w := by
  obtain ⟨hrow, hcol⟩ := marginal_concentration_mismatch_bounds w hw
  apply abs_le.mpr
  constructor <;> linarith

/-- Direct natural-count upper bound, without subtraction or normalization. -/
theorem nat_pair_mismatch_le_marginal_squares (w : A → B → ℕ) :
    pairMismatchMass w ≤ (∑ a, collisionRowMass w a ^ 2) +
      ∑ b, collisionColumnMass w b ^ 2 := by
  rw [← pair_mismatch_add_diagonal_squares w]
  exact Nat.le_add_right _ _

#print axioms conditional_mismatch_add_diagonal
#print axioms conditional_mismatch_indicator
#print axioms pair_mismatch_add_diagonal_squares
#print axioms rational_pair_mismatch_formula
#print axioms pair_mismatch_nonneg
#print axioms pair_mismatch_le_marginal_squares
#print axioms marginal_concentration_mismatch_bounds
#print axioms marginal_concentration_absolute_lower
#print axioms nat_pair_mismatch_le_marginal_squares

end SemiprimeDiscussion
