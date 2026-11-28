import Wimmelbilder.RetryCostComposition

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A profile moment is needed only on successful seeds. This is finite
    rational algebra; no conditional sampler, success classifier, execution
    coupling, or infinite expectation is constructed. Actual capped work
    remains a separate all-outcome premise. -/

/-- Only the successful profile moment pays for successful mass lost
by truncation. No nonnegativity assumption on failed-seed profiles is
needed, since those values disappear from both sides. -/
theorem success_profile_truncation_product
    {Ω : Type*} (pool : Finset Ω) (w S : Ω → ℚ)
    (G : Ω → Prop) [DecidablePred G] (B : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hS : ∀ ω ∈ pool, G ω → 0 ≤ S ω) :
    B * (finiteSuccessMass pool w G - finiteTruncatedSuccessMass pool w S G B) ≤
      finiteSuccessfulContinuation pool w S G := by
  unfold finiteSuccessMass finiteTruncatedSuccessMass finiteSuccessfulContinuation
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hG : G ω
  · by_cases hcut : S ω ≤ B
    · simpa [hG, hcut] using mul_nonneg (hw ω hω) (hS ω hω hG)
    · have hBS : B ≤ S ω := le_of_lt (lt_of_not_ge hcut)
      simpa [hG, hcut, mul_comm] using
        mul_le_mul_of_nonneg_right hBS (hw ω hω)
  · simp [hG]

/-- The exact success-weighted Markov inequality, with unnormalized
seed weights and a positive cutoff. -/
theorem success_profile_truncation_lower
    {Ω : Type*} (pool : Finset Ω) (w S : Ω → ℚ)
    (G : Ω → Prop) [DecidablePred G] (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hS : ∀ ω ∈ pool, G ω → 0 ≤ S ω) (hB : 0 < B)
    (hMoment : finiteSuccessfulContinuation pool w S G ≤ M) :
    finiteSuccessMass pool w G - M / B ≤
      finiteTruncatedSuccessMass pool w S G B := by
  have hprod := success_profile_truncation_product pool w S G B hw hS
  have hloss : finiteSuccessMass pool w G - finiteTruncatedSuccessMass pool w S G B ≤
      M / B := by
    apply (le_div_iff₀ hB).mpr
    simpa only [mul_comm] using hprod.trans hMoment
  linarith

/-- A supplied conditional mean bound is written without division as
successful moment ≤ P times success mass. B≥2P retains at least half
the success mass, even when no all-seed profile moment is bounded. -/
theorem success_profile_conditional_half
    {Ω : Type*} (pool : Finset Ω) (w S : Ω → ℚ)
    (G : Ω → Prop) [DecidablePred G] (B P : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hS : ∀ ω ∈ pool, G ω → 0 ≤ S ω) (hB : 0 < B)
    (hMoment : finiteSuccessfulContinuation pool w S G ≤
      P * finiteSuccessMass pool w G) (hBudget : 2 * P ≤ B) :
    finiteSuccessMass pool w G ≤ 2 * finiteTruncatedSuccessMass pool w S G B := by
  have hs0 : 0 ≤ finiteSuccessMass pool w G := by
    unfold finiteSuccessMass
    apply Finset.sum_nonneg
    intro ω hω
    by_cases hG : G ω
    · simpa [hG] using hw ω hω
    · simp [hG]
  have hprod := success_profile_truncation_product pool w S G B hw hS
  have hscaled := mul_le_mul_of_nonneg_right hBudget hs0
  have hbound : B * finiteSuccessMass pool w G ≤
      B * (2 * finiteTruncatedSuccessMass pool w S G B) := by
    nlinarith
  exact le_of_mul_le_mul_left hbound hB

/-- A separate all-outcome capped-work bound and normalized finite
Bellman equation give 2Q/sigma. The original success probability need
only exceed supplied sigma; unsuccessful profiles are unrestricted. -/
theorem success_profile_capped_bellman_bound
    {Ω : Type*} (pool : Finset Ω) (w S C : Ω → ℚ)
    (G : Ω → Prop) [DecidablePred G] (B P Q sigma T : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hS : ∀ ω ∈ pool, G ω → 0 ≤ S ω) (hB : 0 < B)
    (hMoment : finiteSuccessfulContinuation pool w S G ≤
      P * finiteSuccessMass pool w G) (hBudget : 2 * P ≤ B)
    (hNorm : finiteAttemptMass pool w = 1)
    (hSigma : 0 < sigma) (hSuccess : sigma ≤ finiteSuccessMass pool w G)
    (hC0 : ∀ ω ∈ pool, 0 ≤ C ω) (hCQ : ∀ ω ∈ pool, C ω ≤ Q)
    (hBellman : T = finiteWeightedCost pool w C +
      (1 - finiteTruncatedSuccessMass pool w S G B) * T) :
    T ≤ 2 * Q / sigma := by
  have hHalf := success_profile_conditional_half pool w S G B P hw hS hB hMoment hBudget
  have hRetained : sigma / 2 ≤ finiteTruncatedSuccessMass pool w S G B := by linarith
  have hRetainedPos : 0 < finiteTruncatedSuccessMass pool w S G B := by linarith
  have hMean0 : 0 ≤ finiteWeightedCost pool w C := by
    unfold finiteWeightedCost
    exact Finset.sum_nonneg (fun ω hω => mul_nonneg (hw ω hω) (hC0 ω hω))
  have hMeanQ : finiteWeightedCost pool w C ≤ Q := by
    calc
      finiteWeightedCost pool w C ≤ ∑ ω ∈ pool, w ω * Q := by
        unfold finiteWeightedCost
        apply Finset.sum_le_sum
        intro ω hω
        exact mul_le_mul_of_nonneg_left (hCQ ω hω) (hw ω hω)
      _ = Q := by
        rw [← Finset.sum_mul]
        change finiteAttemptMass pool w * Q = Q
        rw [hNorm, one_mul]
  have hEquation : T = finiteWeightedCost pool w C +
      (1 - finiteTruncatedSuccessMass pool w S G B) * T +
      finiteTruncatedSuccessMass pool w S G B * 0 := by
    simpa only [mul_zero, add_zero] using hBellman
  have hValue := normalized_retry_self_loop (finiteWeightedCost pool w C)
    (finiteTruncatedSuccessMass pool w S G B) T 0 hRetainedPos hEquation
  have hRatio := retry_ratio_le (finiteWeightedCost pool w C)
    (finiteTruncatedSuccessMass pool w S G B) Q (sigma / 2)
    hMean0 hMeanQ (by linarith) hRetained
  rw [hValue, add_zero]
  calc
    finiteWeightedCost pool w C / finiteTruncatedSuccessMass pool w S G B ≤
        Q / (sigma / 2) := hRatio
    _ = 2 * Q / sigma := by rw [div_div_eq_mul_div]; ring

#print axioms success_profile_truncation_product
#print axioms success_profile_truncation_lower
#print axioms success_profile_conditional_half
#print axioms success_profile_capped_bellman_bound

end SemiprimeDiscussion
