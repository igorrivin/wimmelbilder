import Wimmelbilder.CostTruncation
import Wimmelbilder.RetryCostComposition

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A finite first-moment bound for every node actually visited by a
    supplied seed. Visits and profiles may depend on the same seed;
    no independence is assumed. Work and Bellman hypotheses are separate. -/

/-- Sum of the nonnegative profiles on the nodes visited by one seed. -/
def visitedProfileSum {Ω I : Type*} (nodes : Finset I)
    (visit : Ω → I → Prop) [∀ ω i, Decidable (visit ω i)]
    (profile : Ω → I → ℚ) (ω : Ω) : ℚ :=
  ∑ i ∈ nodes, if visit ω i then profile ω i else 0

/-- Every visited node stays below the supplied threshold. -/
def allVisitedProfileCaps {Ω I : Type*} (nodes : Finset I)
    (visit : Ω → I → Prop) (profile : Ω → I → ℚ) (B : ℚ) (ω : Ω) : Prop :=
  ∀ i ∈ nodes, visit ω i → profile ω i ≤ B

instance allVisitedProfileCapsDecidable
    {Ω I : Type*} (nodes : Finset I) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B : ℚ) :
    DecidablePred (allVisitedProfileCaps nodes visit profile B) :=
  fun _ => by unfold allVisitedProfileCaps; infer_instance

theorem visited_profile_sum_nonneg
    {Ω I : Type*} (nodes : Finset I) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (ω : Ω)
    (hProfile : ∀ i ∈ nodes, 0 ≤ profile ω i) :
    0 ≤ visitedProfileSum nodes visit profile ω := by
  unfold visitedProfileSum
  apply Finset.sum_nonneg
  intro i hi
  by_cases hv : visit ω i
  · simpa only [ite_eq_left hv] using hProfile i hi
  · simp only [ite_eq_right hv, le_refl]

/-- Each visited profile is bounded by the complete visited sum. -/
theorem visited_profile_le_sum
    {Ω I : Type*} (nodes : Finset I) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (ω : Ω)
    (hProfile : ∀ i ∈ nodes, 0 ≤ profile ω i)
    (i : I) (hi : i ∈ nodes) (hv : visit ω i) :
    profile ω i ≤ visitedProfileSum nodes visit profile ω := by
  have hTerms : ∀ j ∈ nodes, 0 ≤ (if visit ω j then profile ω j else 0) := by
    intro j hj
    by_cases hjv : visit ω j
    · simpa only [ite_eq_left hjv] using hProfile j hj
    · simp only [ite_eq_right hjv, le_refl]
  simpa only [visitedProfileSum, ite_eq_left hv] using Finset.single_le_sum hTerms hi

/-- If every visited size is at least one, its sum also charges the
number of visited nodes, including nodes with zero underlying profile. -/
theorem visited_node_count_le_sum
    {Ω I : Type*} (nodes : Finset I) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (size : Ω → I → ℚ) (ω : Ω)
    (hSize : ∀ i ∈ nodes, visit ω i → 1 ≤ size ω i) :
    (((nodes.filter (visit ω)).card : ℕ) : ℚ) ≤
      visitedProfileSum nodes visit size ω := by
  classical
  have hCount : (((nodes.filter (visit ω)).card : ℕ) : ℚ) =
      ∑ i ∈ nodes, if visit ω i then (1 : ℚ) else 0 := by
    rw [Finset.card_eq_sum_ones, Nat.cast_sum]
    simp only [Nat.cast_one, Finset.sum_filter]
  rw [hCount]
  unfold visitedProfileSum
  apply Finset.sum_le_sum
  intro i hi
  by_cases hv : visit ω i
  · simpa only [ite_eq_left hv] using hSize i hi hv
  · simp only [ite_eq_right hv, le_refl]

/-- A cap on the sum suffices for caps on all visited nodes. The
converse is not needed and generally fails when several nodes are visited. -/
theorem visited_sum_cap_implies_all_caps
    {Ω I : Type*} (nodes : Finset I) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B : ℚ) (ω : Ω)
    (hProfile : ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hSum : visitedProfileSum nodes visit profile ω ≤ B) :
    allVisitedProfileCaps nodes visit profile B ω := by
  intro i hi hv
  exact (visited_profile_le_sum nodes visit profile ω hProfile i hi hv).trans hSum

/-- The sum-truncated mass is contained in the all-visited-nodes cap
mass. The visits can encode arbitrary decisions depending on the seed. -/
theorem sum_cap_mass_le_visited_cap_mass
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i) :
    finiteTruncatedSuccessMass pool w (visitedProfileSum nodes visit profile)
        (fun _ => True) B ≤
      finiteSuccessMass pool w (allVisitedProfileCaps nodes visit profile B) := by
  classical
  unfold finiteTruncatedSuccessMass finiteSuccessMass
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hSum : visitedProfileSum nodes visit profile ω ≤ B
  · have hAll := visited_sum_cap_implies_all_caps nodes visit profile B ω
      (hProfile ω hω) hSum
    simp [hSum, hAll]
  · by_cases hAll : allVisitedProfileCaps nodes visit profile B ω
    · simpa [hSum, hAll] using hw ω hω
    · simp [hSum, hAll]

/-- A supplied first moment of the visited sum bounds the mass lost
when any visited profile exceeds B. Normalization is not required. -/
theorem visited_profile_cap_mass_lower
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M) :
    finiteAttemptMass pool w - M / B ≤
      finiteSuccessMass pool w (allVisitedProfileCaps nodes visit profile B) := by
  classical
  have hNonneg : ∀ ω ∈ pool, 0 ≤ visitedProfileSum nodes visit profile ω :=
    fun ω hω => visited_profile_sum_nonneg nodes visit profile ω (hProfile ω hω)
  have hLower := finite_cost_truncation_lower pool w
    (visitedProfileSum nodes visit profile) (fun _ => True) B hw hNonneg hB
  have hTotal : finiteSuccessMass pool w (fun _ => True) = finiteAttemptMass pool w := by
    simp [finiteSuccessMass, finiteAttemptMass]
  rw [hTotal] at hLower
  have hRatio : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) / B ≤ M / B :=
    div_le_div_of_nonneg_right hMoment (le_of_lt hB)
  have hContained := sum_cap_mass_le_visited_cap_mass pool nodes w visit profile B hw hProfile
  linarith

/-- The corresponding half-mass statement allows unnormalized weights.
Its budget premise explicitly scales by the total seed mass. -/
theorem visited_profile_cap_half_mass
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M)
    (hBudget : 2 * M ≤ B * finiteAttemptMass pool w) :
    finiteAttemptMass pool w ≤
      2 * finiteSuccessMass pool w (allVisitedProfileCaps nodes visit profile B) := by
  classical
  have hNonneg : ∀ ω ∈ pool, 0 ≤ visitedProfileSum nodes visit profile ω :=
    fun ω hω => visited_profile_sum_nonneg nodes visit profile ω (hProfile ω hω)
  have hTotal : finiteSuccessMass pool w (fun _ => True) = finiteAttemptMass pool w := by
    simp [finiteSuccessMass, finiteAttemptMass]
  have hScaled : 2 * M ≤ B * finiteSuccessMass pool w (fun _ => True) := by
    simpa only [hTotal] using hBudget
  have hHalf := finite_cost_truncation_half_success pool w
    (visitedProfileSum nodes visit profile) (fun _ => True) B M hw hNonneg hB hMoment hScaled
  rw [hTotal] at hHalf
  have hContained := sum_cap_mass_le_visited_cap_mass pool nodes w visit profile B hw hProfile
  linarith

/-- For normalized weights, B≥2M retains at least half the seed mass.
B is required positive even when the supplied moment upper bound is zero. -/
theorem visited_profile_cap_normalized_half
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M)
    (hNorm : finiteAttemptMass pool w = 1) (hBudget : 2 * M ≤ B) :
    (1 : ℚ) / 2 ≤
      finiteSuccessMass pool w (allVisitedProfileCaps nodes visit profile B) := by
  have hScaled : 2 * M ≤ B * finiteAttemptMass pool w := by
    simpa only [hNorm, mul_one] using hBudget
  have hHalf := visited_profile_cap_half_mass pool nodes w visit profile B M
    hw hProfile hB hMoment hScaled
  rw [hNorm] at hHalf
  linarith

/-- The stronger cumulative cap event itself retains the usual
first-moment lower bound, before weakening to individual node caps. -/
theorem visited_profile_cumulative_mass_lower
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M) :
    finiteAttemptMass pool w - M / B ≤
      finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) := by
  have hNonneg : ∀ ω ∈ pool, 0 ≤ visitedProfileSum nodes visit profile ω :=
    fun ω hω => visited_profile_sum_nonneg nodes visit profile ω (hProfile ω hω)
  have hLower := finite_cost_truncation_lower pool w
    (visitedProfileSum nodes visit profile) (fun _ => True) B hw hNonneg hB
  have hTotal : finiteSuccessMass pool w (fun _ => True) = finiteAttemptMass pool w := by
    simp [finiteSuccessMass, finiteAttemptMass]
  have hTrunc : finiteTruncatedSuccessMass pool w (visitedProfileSum nodes visit profile)
      (fun _ => True) B =
      finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) := by
    simp only [finiteTruncatedSuccessMass, finiteSuccessMass, true_and]
  rw [hTotal, hTrunc] at hLower
  have hRatio : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) / B ≤ M / B :=
    div_le_div_of_nonneg_right hMoment (le_of_lt hB)
  linarith

/-- With normalized weights and B≥2M, at least half the seeds obey
one cumulative cap. No uniform bound on the ambient node index set is
needed for this finite inequality. -/
theorem visited_profile_cumulative_half
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M)
    (hNorm : finiteAttemptMass pool w = 1) (hBudget : 2 * M ≤ B) :
    (1 : ℚ) / 2 ≤
      finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) := by
  have hLower := visited_profile_cumulative_mass_lower pool nodes w visit profile B M
    hw hProfile hB hMoment
  rw [hNorm] at hLower
  have hRatio : M / B ≤ (1 : ℚ) / 2 := by
    apply (div_le_iff₀ hB).mpr
    linarith
  linarith

/-- A separate bound on complete capped-attempt work and a supplied
normalized retry equation give the finite Bellman bound 2P. The profile
moment alone does not imply this work premise or the retry equation. -/
theorem visited_profile_capped_bellman_bound
    {Ω I : Type*} (pool : Finset Ω) (nodes : Finset I)
    (w C : Ω → ℚ) (visit : Ω → I → Prop)
    [∀ ω i, Decidable (visit ω i)] (profile : Ω → I → ℚ) (B M P T : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hProfile : ∀ ω ∈ pool, ∀ i ∈ nodes, 0 ≤ profile ω i)
    (hB : 0 < B)
    (hMoment : finiteWeightedCost pool w (visitedProfileSum nodes visit profile) ≤ M)
    (hNorm : finiteAttemptMass pool w = 1) (hBudget : 2 * M ≤ B)
    (hCost0 : ∀ ω ∈ pool, 0 ≤ C ω) (hCostP : ∀ ω ∈ pool, C ω ≤ P)
    (hBellman : T = finiteWeightedCost pool w C +
      (1 - finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B)) * T) :
    T ≤ 2 * P := by
  classical
  have hHalf := visited_profile_cumulative_half pool nodes w visit profile B M
    hw hProfile hB hMoment hNorm hBudget
  have hs : 0 < finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) := by
    linarith
  have hMean0 : 0 ≤ finiteWeightedCost pool w C := by
    unfold finiteWeightedCost
    exact Finset.sum_nonneg (fun ω hω => mul_nonneg (hw ω hω) (hCost0 ω hω))
  have hMeanP : finiteWeightedCost pool w C ≤ P := by
    calc
      finiteWeightedCost pool w C ≤ ∑ ω ∈ pool, w ω * P := by
        unfold finiteWeightedCost
        apply Finset.sum_le_sum
        intro ω hω
        exact mul_le_mul_of_nonneg_left (hCostP ω hω) (hw ω hω)
      _ = P := by
        rw [← Finset.sum_mul]
        change finiteAttemptMass pool w * P = P
        rw [hNorm, one_mul]
  have hEquation : T = finiteWeightedCost pool w C +
      (1 - finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B)) * T +
      finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) * 0 := by
    simpa only [mul_zero, add_zero] using hBellman
  have hValue := normalized_retry_self_loop (finiteWeightedCost pool w C)
    (finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B)) T 0 hs hEquation
  have hRatio := retry_ratio_le (finiteWeightedCost pool w C)
    (finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B)) P (1 / 2)
    hMean0 hMeanP (by norm_num) hHalf
  rw [hValue, add_zero]
  calc
    finiteWeightedCost pool w C /
        finiteSuccessMass pool w (fun ω => visitedProfileSum nodes visit profile ω ≤ B) ≤
        P / (1 / 2) := hRatio
    _ = 2 * P := by ring

#print axioms visited_profile_sum_nonneg
#print axioms visited_profile_le_sum
#print axioms visited_node_count_le_sum
#print axioms visited_sum_cap_implies_all_caps
#print axioms sum_cap_mass_le_visited_cap_mass
#print axioms visited_profile_cap_mass_lower
#print axioms visited_profile_cap_half_mass
#print axioms visited_profile_cap_normalized_half
#print axioms visited_profile_cumulative_mass_lower
#print axioms visited_profile_cumulative_half
#print axioms visited_profile_capped_bellman_bound

end SemiprimeDiscussion
