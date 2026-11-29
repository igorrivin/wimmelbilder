import Wimmelbilder.OrderAndCost.RetryCostComposition
import Wimmelbilder.OrderAndCost.SharedProbePrefixCoupling

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
set_option maxHeartbeats 1000000
attribute [local instance] Classical.propDecidable

/-! Finite weighted drift and capped coupling. The weighted functions,
    drift inequalities, and per-query error masses are supplied. Actual
    deterministic oracle runs provide the first-error implication; no
    stochastic process, arithmetic drift law, or running time is assumed
    to follow from finite algebra alone. -/

theorem finite_event_mass_mono {Ω : Type*} (pool : Finset Ω) (w : Ω → ℚ)
    (A B : Ω → Prop) [DecidablePred A] [DecidablePred B]
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hAB : ∀ ω ∈ pool, A ω → B ω) :
    finiteSuccessMass pool w A ≤ finiteSuccessMass pool w B := by
  unfold finiteSuccessMass
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hA : A ω
  · simp [hA, hAB ω hω hA]
  · by_cases hB : B ω <;> simp [hA, hB, hw ω hω]

theorem finite_event_mass_union_le {Ω : Type*} (pool : Finset Ω) (w : Ω → ℚ)
    (A B : Ω → Prop) [DecidablePred A] [DecidablePred B]
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) :
    finiteSuccessMass pool w (fun ω => A ω ∨ B ω) ≤
      finiteSuccessMass pool w A + finiteSuccessMass pool w B := by
  unfold finiteSuccessMass
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hA : A ω <;> by_cases hB : B ω <;> simp [hA, hB, hw ω hω]

/-- A finite union bound with actual predicates and possibly unequal
event masses; it does not require independence or normalized weights. -/
theorem finite_event_mass_exists_le {Ω I : Type*} (pool : Finset Ω)
    (indices : Finset I) (w : Ω → ℚ) (A : I → Ω → Prop)
    [∀ i, DecidablePred (A i)]
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) :
    finiteSuccessMass pool w (fun ω => ∃ i ∈ indices, A i ω) ≤
      ∑ i ∈ indices, finiteSuccessMass pool w (A i) := by
  classical
  induction indices using Finset.induction_on with
  | empty => simp [finiteSuccessMass]
  | @insert i indices hi ih =>
      simp only [Finset.mem_insert, exists_eq_or_imp]
      calc
        finiteSuccessMass pool w (fun ω => A i ω ∨ ∃ j ∈ indices, A j ω) ≤
            finiteSuccessMass pool w (A i) +
              finiteSuccessMass pool w (fun ω => ∃ j ∈ indices, A j ω) :=
          finite_event_mass_union_le pool w _ _ hw
        _ ≤ finiteSuccessMass pool w (A i) +
            ∑ j ∈ indices, finiteSuccessMass pool w (A j) := add_le_add le_rfl ih
        _ = _ := by rw [Finset.sum_insert hi]

/-- Iterating the supplied finite weighted drift, without replacing a
joint expectation by a product of unrelated means. -/
theorem finite_weighted_geometric_drift {Ω : Type*} (pool : Finset Ω)
    (w : Ω → ℚ) (X : ℕ → Ω → ℚ) (a : ℚ) (ha : 0 ≤ a)
    (T : ℕ) (hstep : ∀ t < T, finiteWeightedCost pool w (X (t + 1)) ≤
      a * finiteWeightedCost pool w (X t)) :
    finiteWeightedCost pool w (X T) ≤
      a ^ T * finiteWeightedCost pool w (X 0) := by
  have hbound : ∀ k ≤ T, finiteWeightedCost pool w (X k) ≤
      a ^ k * finiteWeightedCost pool w (X 0) := by
    intro k
    induction k with
    | zero => intro _; simp
    | succ k ih =>
        intro hk
        calc
          finiteWeightedCost pool w (X (k + 1)) ≤
              a * finiteWeightedCost pool w (X k) := hstep k (by omega)
          _ ≤ a * (a ^ k * finiteWeightedCost pool w (X 0)) :=
            mul_le_mul_of_nonneg_left (ih (by omega)) ha
          _ = a ^ (k + 1) * finiteWeightedCost pool w (X 0) := by
            rw [pow_succ]; ring
  exact hbound T le_rfl

/-- Terminal failure is dominated by actual nonnegative terminal mass.
For killed mass, the failed event is survival past the horizon and the
threshold premise holds on that event. -/
theorem finite_mass_threshold_tail {Ω : Type*} (pool : Finset Ω)
    (w X : Ω → ℚ) (failed : Ω → Prop) [DecidablePred failed] (B : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hX : ∀ ω ∈ pool, 0 ≤ X ω)
    (hB : 0 < B) (hthreshold : ∀ ω ∈ pool, failed ω → B ≤ X ω) :
    finiteSuccessMass pool w failed ≤ finiteWeightedCost pool w X / B := by
  apply (le_div_iff₀ hB).mpr
  unfold finiteSuccessMass finiteWeightedCost
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hf : failed ω
  · simpa [hf] using mul_le_mul_of_nonneg_left (hthreshold ω hω hf) (hw ω hω)
  · simpa [hf] using mul_nonneg (hw ω hω) (hX ω hω)

/-- The terminal tail follows from actual weighted drift and threshold
domination. Neither probability normalization nor independence is needed. -/
theorem finite_drift_threshold_tail {Ω : Type*} (pool : Finset Ω)
    (w : Ω → ℚ) (X : ℕ → Ω → ℚ) (failed : Ω → Prop) [DecidablePred failed]
    (T : ℕ) (a B : ℚ) (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hX : ∀ ω ∈ pool, 0 ≤ X T ω) (ha : 0 ≤ a) (hB : 0 < B)
    (hstep : ∀ t < T, finiteWeightedCost pool w (X (t + 1)) ≤
      a * finiteWeightedCost pool w (X t))
    (hthreshold : ∀ ω ∈ pool, failed ω → B ≤ X T ω) :
    finiteSuccessMass pool w failed ≤
      a ^ T * finiteWeightedCost pool w (X 0) / B := by
  exact (finite_mass_threshold_tail pool w (X T) failed B hw hX hB hthreshold).trans
    (div_le_div_of_nonneg_right (finite_weighted_geometric_drift pool w X a ha T hstep)
      (le_of_lt hB))

/-- The error events below are discrepancies on the actual exact path.
The failed sampled run is covered by ideal failure or one such error,
using the existing exact-path coupling theorem. -/
theorem finite_oracle_failure_union {Ω S Q A : Type*} (pool : Finset Ω)
    (w : Ω → ℚ) (ask : S → Q) (step : S → A → S)
    (exact sampled : Ω → Q → A) (initial : Ω → S)
    (success : S → Prop) (T : ℕ) (hw : ∀ ω ∈ pool, 0 ≤ w ω) :
    finiteSuccessMass pool w (fun ω =>
      ¬ success (semanticOracleRun ask step (sampled ω) (initial ω) T)) ≤
    finiteSuccessMass pool w (fun ω =>
      ¬ success (semanticOracleRun ask step (exact ω) (initial ω) T)) +
    ∑ t ∈ Finset.range T, finiteSuccessMass pool w (fun ω =>
      sampled ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t)) ≠
      exact ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t))) := by
  classical
  let failed : Ω → Prop := fun ω =>
    ¬ success (semanticOracleRun ask step (exact ω) (initial ω) T)
  let bad : ℕ → Ω → Prop := fun t ω =>
    sampled ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t)) ≠
    exact ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t))
  have hcover : ∀ ω ∈ pool,
      ¬ success (semanticOracleRun ask step (sampled ω) (initial ω) T) →
        failed ω ∨ ∃ t ∈ Finset.range T, bad t ω := by
    intro ω _ hfail
    by_cases hi : failed ω
    · exact Or.inl hi
    · right
      have hne : semanticOracleRun ask step (sampled ω) (initial ω) T ≠
          semanticOracleRun ask step (exact ω) (initial ω) T := by
        intro heq
        apply hi
        simpa only [failed, ← heq] using hfail
      obtain ⟨t, ht, _, hbad⟩ := semantic_oracle_first_disagreement
        ask step (exact ω) (sampled ω) (initial ω) T hne
      exact ⟨t, Finset.mem_range.mpr ht, hbad⟩
  exact (finite_event_mass_mono pool w _ _ hw hcover).trans
    ((finite_event_mass_union_le pool w failed _ hw).trans
      (add_le_add le_rfl (by
        simpa only [finiteSuccessMass, bad] using
          finite_event_mass_exists_le pool (Finset.range T) w bad hw)))

/-- Combining finite drift with actual deterministic coupling gives the
explicit capped-pass failure bound. The per-query bounds may already
be averages of dependent history-conditional error bounds. -/
theorem finite_drift_oracle_failure_bound {Ω S Q A : Type*} (pool : Finset Ω)
    (w : Ω → ℚ) (X : ℕ → Ω → ℚ) (ask : S → Q) (step : S → A → S)
    (exact sampled : Ω → Q → A) (initial : Ω → S)
    (success : S → Prop) (T : ℕ) (a B ε : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hX : ∀ ω ∈ pool, 0 ≤ X T ω)
    (ha : 0 ≤ a) (hB : 0 < B)
    (hstep : ∀ t < T, finiteWeightedCost pool w (X (t + 1)) ≤
      a * finiteWeightedCost pool w (X t))
    (hthreshold : ∀ ω ∈ pool,
      ¬ success (semanticOracleRun ask step (exact ω) (initial ω) T) → B ≤ X T ω)
    (herror : ∀ t < T, finiteSuccessMass pool w (fun ω =>
      sampled ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t)) ≠
      exact ω (ask (semanticOracleRun ask step (exact ω) (initial ω) t))) ≤ ε) :
    finiteSuccessMass pool w (fun ω =>
      ¬ success (semanticOracleRun ask step (sampled ω) (initial ω) T)) ≤
      a ^ T * finiteWeightedCost pool w (X 0) / B + (T : ℚ) * ε := by
  classical
  apply (finite_oracle_failure_union pool w ask step exact sampled initial success T hw).trans
  apply add_le_add
  · exact finite_drift_threshold_tail pool w X _ T a B hw hX ha hB hstep hthreshold
  · calc
      _ ≤ ∑ _t ∈ Finset.range T, ε :=
        Finset.sum_le_sum (fun t ht => herror t (Finset.mem_range.mp ht))
      _ = _ := by simp

/-- For normalized finite weights, a quarter ideal tail and quarter
total discrepancy budget give at least half successful real passes. -/
theorem finite_capped_pass_half_success {Ω : Type*} (pool : Finset Ω)
    (w : Ω → ℚ) (success : Ω → Prop) [DecidablePred success]
    (tail errors : ℚ) (hNorm : finiteAttemptMass pool w = 1)
    (hfail : finiteSuccessMass pool w (fun ω => ¬ success ω) ≤ tail + errors)
    (htail : tail ≤ 1 / 4) (herrors : errors ≤ 1 / 4) :
    1 / 2 ≤ finiteSuccessMass pool w success := by
  have hsplit := finite_attempt_mass_split pool w success
  have hcomp : finiteFailureMass pool w success =
      finiteSuccessMass pool w (fun ω => ¬ success ω) := by
    unfold finiteFailureMass finiteSuccessMass
    apply Finset.sum_congr rfl
    intro ω _
    by_cases hs : success ω <;> simp [hs]
  rw [hNorm, hcomp] at hsplit
  linarith

#print axioms finite_event_mass_mono
#print axioms finite_event_mass_union_le
#print axioms finite_event_mass_exists_le
#print axioms finite_weighted_geometric_drift
#print axioms finite_mass_threshold_tail
#print axioms finite_drift_threshold_tail
#print axioms finite_oracle_failure_union
#print axioms finite_drift_oracle_failure_bound
#print axioms finite_capped_pass_half_success

end SemiprimeDiscussion
