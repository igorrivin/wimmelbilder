import Wimmelbilder.OrderAndCost.ExpectedDimensionCredit
import Wimmelbilder.OrderAndCost.CappedMeanDrift

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Conditional paid progress on an actual finite path pool. History fibers
are constructed from labels, not supplied as a partition. Their unnormalized
weighted inequalities aggregate and telescope. Probability filtrations,
infinite horizons and arithmetic progress laws remain outside this module. -/

/-- The weighted quantity on the paths with this actual history label. -/
def finiteHistoryCost {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : Ω → H) (w C : Ω → ℚ) (h : H) : ℚ :=
  finiteWeightedCost (pool.filter fun ω => history ω = h) w C

/-- Every path appears in exactly one reached history fiber. -/
theorem finite_history_cost_partition {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : Ω → H) (w C : Ω → ℚ) :
    (∑ h ∈ pool.image history, finiteHistoryCost pool history w C h) =
      finiteWeightedCost pool w C := by
  classical
  unfold finiteHistoryCost finiteWeightedCost
  simp only [Finset.sum_filter]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro ω hω
  simp [eq_comm, Finset.mem_image_of_mem history hω]

/-- This is the finite conditional-to-total step. No conditional independence
or product of marginal averages is used. The fiber inequalities are the
conditional inequalities with their history masses multiplied through. -/
theorem finite_history_cost_step {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : Ω → H) (w C V next overhead : Ω → ℚ)
    (A : ℚ)
    (hlocal : ∀ h ∈ pool.image history,
      finiteHistoryCost pool history w C h ≤
        A * (finiteHistoryCost pool history w V h -
          finiteHistoryCost pool history w next h) +
        finiteHistoryCost pool history w overhead h) :
    finiteWeightedCost pool w C ≤
      A * (finiteWeightedCost pool w V - finiteWeightedCost pool w next) +
        finiteWeightedCost pool w overhead := by
  have hs := Finset.sum_le_sum (fun h hh => hlocal h hh)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib] at hs
  simpa only [finite_history_cost_partition] using hs

/-- Actual history fibers at every stage imply the terminal-potential bound.
The history labels and conditional laws may vary arbitrarily with the stage. -/
theorem finite_history_cost_telescope {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : ℕ → Ω → H) (w : Ω → ℚ)
    (C V overhead : ℕ → Ω → ℚ) (A : ℚ) (T : ℕ)
    (hlocal : ∀ t < T, ∀ h ∈ pool.image (history t),
      finiteHistoryCost pool (history t) w (C t) h ≤
        A * (finiteHistoryCost pool (history t) w (V t) h -
          finiteHistoryCost pool (history t) w (V (t + 1)) h) +
        finiteHistoryCost pool (history t) w (overhead t) h) :
    finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, C t ω) +
        A * finiteWeightedCost pool w (V T) ≤
      A * finiteWeightedCost pool w (V 0) +
        finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, overhead t ω) := by
  rw [finite_weighted_stage_sum, finite_weighted_stage_sum]
  induction T with
  | zero => simp
  | succ T ih =>
      have hp := ih (fun t ht => hlocal t (by omega))
      have hs := finite_history_cost_step pool (history T) w
        (C T) (V T) (V (T + 1)) (overhead T) A (hlocal T (by omega))
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      linarith

/-- Nonnegative terminal potential may be discarded. Every paid outcome,
including failed or capped trials, belongs in C or the explicit overhead. -/
theorem finite_history_total_cost_bound {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : ℕ → Ω → H) (w : Ω → ℚ)
    (C V overhead : ℕ → Ω → ℚ) (A : ℚ) (T : ℕ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hA : 0 ≤ A)
    (hV : ∀ ω ∈ pool, 0 ≤ V T ω)
    (hlocal : ∀ t < T, ∀ h ∈ pool.image (history t),
      finiteHistoryCost pool (history t) w (C t) h ≤
        A * (finiteHistoryCost pool (history t) w (V t) h -
          finiteHistoryCost pool (history t) w (V (t + 1)) h) +
        finiteHistoryCost pool (history t) w (overhead t) h) :
    finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, C t ω) ≤
      A * finiteWeightedCost pool w (V 0) +
        finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, overhead t ω) := by
  have ht := finite_history_cost_telescope pool history w C V overhead A T hlocal
  have hn : 0 ≤ finiteWeightedCost pool w (V T) :=
    Finset.sum_nonneg fun ω hω => mul_nonneg (hw ω hω) (hV ω hω)
  have hm := mul_nonneg hA hn
  linarith

/-- The actual stage cost, stopped at the supplied path's terminal time. -/
def stoppedStageCost {Ω : Type*} (C : ℕ → Ω → ℚ) (τ : Ω → ℕ)
    (t : ℕ) (ω : Ω) : ℚ := if t < τ ω then C t ω else 0

/-- An exact count of the active indices, rather than an assumed time bound. -/
theorem finite_active_stage_count (T τ : ℕ) :
    (∑ t ∈ Finset.range T, if t < τ then (1 : ℚ) else 0) = (min T τ : ℕ) := by
  induction T with
  | zero => simp
  | succ T ih =>
      rw [Finset.sum_range_succ, ih]
      by_cases h : T < τ
      · have h1 : min T τ = T := by omega
        have h2 : min (T + 1) τ = T + 1 := by omega
        simp [h, h1, h2]
      · have h1 : min T τ = τ := by omega
        have h2 : min (T + 1) τ = τ := by omega
        simp [h, h1, h2]

/-- Unit lower cost on each active stage pays for the actual active count. -/
theorem stopped_cost_pays_active_count {Ω : Type*}
    (C : ℕ → Ω → ℚ) (τ : Ω → ℕ) (T : ℕ) (ω : Ω)
    (hC : ∀ t < T, t < τ ω → 1 ≤ C t ω) :
    (min T (τ ω) : ℕ) ≤ ∑ t ∈ Finset.range T, stoppedStageCost C τ t ω := by
  rw [← finite_active_stage_count T (τ ω)]
  apply Finset.sum_le_sum
  intro t ht
  by_cases ha : t < τ ω
  · simpa [stoppedStageCost, ha] using hC t (Finset.mem_range.mp ht) ha
  · simp [stoppedStageCost, ha]

/-- Stopped history laws bound the weighted number of active attempts.
The potential is itself frozen at τ; no later fake drop can pay earlier work. -/
theorem finite_history_stopped_active_bound {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : ℕ → Ω → H) (w : Ω → ℚ)
    (C V overhead : ℕ → Ω → ℚ) (τ : Ω → ℕ) (A : ℚ) (T : ℕ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hA : 0 ≤ A)
    (hV : ∀ ω ∈ pool, 0 ≤ V (min T (τ ω)) ω)
    (hC : ∀ ω ∈ pool, ∀ t < T, t < τ ω → 1 ≤ C t ω)
    (hlocal : ∀ t < T, ∀ h ∈ pool.image (history t),
      finiteHistoryCost pool (history t) w (stoppedStageCost C τ t) h ≤
        A * (finiteHistoryCost pool (history t) w (fun ω => V (min t (τ ω)) ω) h -
          finiteHistoryCost pool (history t) w (fun ω => V (min (t + 1) (τ ω)) ω) h) +
        finiteHistoryCost pool (history t) w (stoppedStageCost overhead τ t) h) :
    finiteWeightedCost pool w (fun ω => (min T (τ ω) : ℕ)) ≤
      A * finiteWeightedCost pool w (V 0) +
        finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T,
          stoppedStageCost overhead τ t ω) := by
  have hcost := finite_history_total_cost_bound pool history w
    (stoppedStageCost C τ) (fun t ω => V (min t (τ ω)) ω)
    (stoppedStageCost overhead τ) A T hw hA hV hlocal
  have hle : finiteWeightedCost pool w (fun ω => (min T (τ ω) : ℕ)) ≤
      finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T,
        stoppedStageCost C τ t ω) := by
    apply Finset.sum_le_sum
    intro ω hω
    exact mul_le_mul_of_nonneg_left
      (stopped_cost_pays_active_count C τ T ω (hC ω hω)) (hw ω hω)
  exact hle.trans (by simpa using hcost)

/-- The finite terminal-time tail follows from the paid active count.
No independence, normalization or infinite execution is asserted. -/
theorem finite_active_count_tail {Ω : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (τ : Ω → ℕ) (T : ℕ) (budget : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hT : 0 < T)
    (hcount : finiteWeightedCost pool w (fun ω => (min T (τ ω) : ℕ)) ≤ budget) :
    finiteSuccessMass pool w (fun ω => T < τ ω) ≤ budget / (T : ℚ) := by
  have htail := finite_mass_threshold_tail pool w
    (fun ω => (min T (τ ω) : ℕ)) (fun ω => T < τ ω) (T : ℚ) hw
    (fun ω _ => Nat.cast_nonneg _) (by exact_mod_cast hT)
    (by intro ω _ ht; simp [Nat.min_eq_left (by omega : T ≤ τ ω)])
  exact htail.trans (div_le_div_of_nonneg_right hcount (by positivity))

#print axioms finite_history_cost_partition
#print axioms finite_history_cost_step
#print axioms finite_history_cost_telescope
#print axioms finite_history_total_cost_bound
#print axioms finite_active_stage_count
#print axioms stopped_cost_pays_active_count
#print axioms finite_history_stopped_active_bound
#print axioms finite_active_count_tail

end SemiprimeDiscussion
