import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Finite weighted cost truncation over rational weights. Normalization is
    unnecessary: these statements apply equally to probability mass and
    unnormalized counts. They do not formalize a stochastic program, stopping
    time, or the cost of independent restarts. -/

variable {Ω : Type*}

/-- Weighted total cost on a finite sample space. -/
def finiteWeightedCost (pool : Finset Ω) (w C : Ω → ℚ) : ℚ :=
  ∑ ω ∈ pool, w ω * C ω

/-- Mass of the success event. -/
def finiteSuccessMass (pool : Finset Ω) (w : Ω → ℚ)
    (A : Ω → Prop) [DecidablePred A] : ℚ :=
  ∑ ω ∈ pool, if A ω then w ω else 0

/-- Mass of successes whose cost is at most the cutoff. -/
def finiteTruncatedSuccessMass (pool : Finset Ω) (w C : Ω → ℚ)
    (A : Ω → Prop) [DecidablePred A] (B : ℚ) : ℚ :=
  ∑ ω ∈ pool, if A ω ∧ C ω ≤ B then w ω else 0

/-- Successful mass lost by truncation, multiplied by the cutoff, is at most
    the weighted total cost. This multiplication form even allows a
    nonpositive cutoff; the useful division corollary assumes positivity. -/
theorem finite_cost_truncation_product
    (pool : Finset Ω) (w C : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (B : ℚ) (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hC : ∀ ω ∈ pool, 0 ≤ C ω) :
    B * (finiteSuccessMass pool w A -
      finiteTruncatedSuccessMass pool w C A B) ≤ finiteWeightedCost pool w C := by
  unfold finiteSuccessMass finiteTruncatedSuccessMass finiteWeightedCost
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hA : A ω
  · by_cases hcut : C ω ≤ B
    · simpa [hA, hcut] using mul_nonneg (hw ω hω) (hC ω hω)
    · have hBC : B ≤ C ω := le_of_lt (lt_of_not_ge hcut)
      simpa [hA, hcut, mul_comm] using
        mul_le_mul_of_nonneg_right hBC (hw ω hω)
  · simpa [hA] using mul_nonneg (hw ω hω) (hC ω hω)

/-- Truncation loses at most weighted cost divided by a positive cutoff. -/
theorem finite_cost_truncation_lower
    (pool : Finset Ω) (w C : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (B : ℚ) (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hC : ∀ ω ∈ pool, 0 ≤ C ω) (hB : 0 < B) :
    finiteSuccessMass pool w A - finiteWeightedCost pool w C / B ≤
      finiteTruncatedSuccessMass pool w C A B := by
  have hprod := finite_cost_truncation_product pool w C A B hw hC
  have hloss : finiteSuccessMass pool w A -
      finiteTruncatedSuccessMass pool w C A B ≤ finiteWeightedCost pool w C / B := by
    apply (le_div_iff₀ hB).2
    simpa [mul_comm] using hprod
  linarith

/-- If cutoff times success mass is at least twice a total-cost upper bound,
    truncation retains at least half the success mass. No independence of
    success and cost is assumed, and positive success mass is not needed for
    this algebraic implication. -/
theorem finite_cost_truncation_half_success
    (pool : Finset Ω) (w C : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (B M : ℚ) (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hC : ∀ ω ∈ pool, 0 ≤ C ω) (hB : 0 < B)
    (hcost : finiteWeightedCost pool w C ≤ M)
    (hbudget : 2 * M ≤ B * finiteSuccessMass pool w A) :
    finiteSuccessMass pool w A ≤ 2 * finiteTruncatedSuccessMass pool w C A B := by
  have hprod := finite_cost_truncation_product pool w C A B hw hC
  have hscaled : B * finiteSuccessMass pool w A ≤
      B * (2 * finiteTruncatedSuccessMass pool w C A B) := by
    nlinarith [hprod]
  exact le_of_mul_le_mul_left hscaled hB

#print axioms finite_cost_truncation_product
#print axioms finite_cost_truncation_lower
#print axioms finite_cost_truncation_half_success

end SemiprimeDiscussion
