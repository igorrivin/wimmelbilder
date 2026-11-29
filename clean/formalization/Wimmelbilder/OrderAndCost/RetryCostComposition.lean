import Wimmelbilder.OrderAndCost.CostTruncation
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Finite rational Bellman algebra and sequential composition. A
    supplied retry self-loop is eliminated exactly; successful outcomes
    may have different continuation values. These finite identities do
    not construct an infinite execution or establish its expectation. -/

def finiteAttemptMass {Ω : Type*} (pool : Finset Ω) (w : Ω → ℚ) : ℚ :=
  ∑ ω ∈ pool, w ω

def finiteFailureMass {Ω : Type*} (pool : Finset Ω) (w : Ω → ℚ)
    (A : Ω → Prop) [DecidablePred A] : ℚ :=
  ∑ ω ∈ pool, if A ω then 0 else w ω

def finiteSuccessfulContinuation {Ω : Type*} (pool : Finset Ω)
    (w V : Ω → ℚ) (A : Ω → Prop) [DecidablePred A] : ℚ :=
  ∑ ω ∈ pool, if A ω then w ω * V ω else 0

theorem finite_attempt_mass_split {Ω : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (A : Ω → Prop) [DecidablePred A] :
    finiteAttemptMass pool w = finiteSuccessMass pool w A + finiteFailureMass pool w A := by
  unfold finiteAttemptMass finiteSuccessMass finiteFailureMass
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω _
  by_cases hA : A ω <;> simp [hA]

theorem finite_retry_continuation_split {Ω : Type*}
    (pool : Finset Ω) (w V : Ω → ℚ) (A : Ω → Prop) [DecidablePred A] (T : ℚ) :
    (∑ ω ∈ pool, w ω * (if A ω then V ω else T)) =
      finiteSuccessfulContinuation pool w V A + finiteFailureMass pool w A * T := by
  unfold finiteSuccessfulContinuation finiteFailureMass
  rw [Finset.sum_mul, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω _
  by_cases hA : A ω <;> simp [hA]

/-- Exact removal of a retry self-loop with unnormalized finite weights.
    The continuation numerator includes only successes and retains their
    individual weights; no cost/success independence is assumed. -/
theorem finite_retry_self_loop {Ω : Type*}
    (pool : Finset Ω) (w C V : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (T : ℚ) (hs : 0 < finiteSuccessMass pool w A)
    (hBellman : finiteAttemptMass pool w * T = finiteWeightedCost pool w C +
      ∑ ω ∈ pool, w ω * (if A ω then V ω else T)) :
    T = (finiteWeightedCost pool w C + finiteSuccessfulContinuation pool w V A) /
      finiteSuccessMass pool w A := by
  rw [finite_retry_continuation_split pool w V A T, finite_attempt_mass_split pool w A] at hBellman
  apply (eq_div_iff (ne_of_gt hs)).mpr
  linarith

/-- A constant success continuation gives mean attempt cost divided by
    success mass, plus that continuation. Scaling all weights cancels. -/
theorem finite_retry_constant_continuation {Ω : Type*}
    (pool : Finset Ω) (w C : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (T V : ℚ) (hs : 0 < finiteSuccessMass pool w A)
    (hBellman : finiteAttemptMass pool w * T = finiteWeightedCost pool w C +
      ∑ ω ∈ pool, w ω * (if A ω then V else T)) :
    T = finiteWeightedCost pool w C / finiteSuccessMass pool w A + V := by
  have h := finite_retry_self_loop pool w C (fun _ => V) A T hs hBellman
  have hcont : finiteSuccessfulContinuation pool w (fun _ => V) A =
      finiteSuccessMass pool w A * V := by
    unfold finiteSuccessfulContinuation finiteSuccessMass
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro ω _
    by_cases hA : A ω <;> simp [hA]
  rw [hcont, add_div, mul_div_cancel_left₀ V (ne_of_gt hs)] at h
  exact h

/-- An upper bound on all successful continuations gives the correctly
    weighted upper bound, even when continuation values vary by outcome. -/
theorem finite_successful_continuation_le {Ω : Type*}
    (pool : Finset Ω) (w V : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (D : ℚ) (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hV : ∀ ω ∈ pool, A ω → V ω ≤ D) :
    finiteSuccessfulContinuation pool w V A ≤ finiteSuccessMass pool w A * D := by
  unfold finiteSuccessfulContinuation finiteSuccessMass
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro ω hω
  by_cases hA : A ω
  · simpa [hA] using mul_le_mul_of_nonneg_left (hV ω hω hA) (hw ω hω)
  · simp [hA]

/-- Bounding the continuation on every successful outcome bounds the
    solved Bellman value without replacing its weighted average by an
    unrelated constant. -/
theorem finite_retry_continuation_bound {Ω : Type*}
    (pool : Finset Ω) (w C V : Ω → ℚ) (A : Ω → Prop) [DecidablePred A]
    (T D : ℚ) (hs : 0 < finiteSuccessMass pool w A)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hV : ∀ ω ∈ pool, A ω → V ω ≤ D)
    (hBellman : finiteAttemptMass pool w * T = finiteWeightedCost pool w C +
      ∑ ω ∈ pool, w ω * (if A ω then V ω else T)) :
    T ≤ finiteWeightedCost pool w C / finiteSuccessMass pool w A + D := by
  rw [finite_retry_self_loop pool w C V A T hs hBellman]
  apply (div_le_iff₀ hs).mpr
  have hcont := finite_successful_continuation_le pool w V A D hw hV
  rw [add_mul, div_mul_cancel₀ _ (ne_of_gt hs)]
  linarith

/-- A finite one-stage normalized Bellman equation; probabilistic
    interpretation is separate, so only positive s is needed here. -/
theorem normalized_retry_self_loop (μ s T V : ℚ) (hs : 0 < s)
    (hBellman : T = μ + (1 - s) * T + s * V) :
    T = μ / s + V := by
  have hmul : (T - V) * s = μ := by nlinarith [hBellman]
  have hratio : T - V = μ / s := (eq_div_iff (ne_of_gt hs)).mpr hmul
  linarith

theorem retry_ratio_le (μ s B η : ℚ) (hμ : 0 ≤ μ) (hB : μ ≤ B)
    (hη : 0 < η) (hs : η ≤ s) :
    μ / s ≤ B / η := by
  have hspos := lt_of_lt_of_le hη hs
  apply (div_le_div_iff₀ hspos hη).mpr
  calc
    μ * η ≤ B * η := mul_le_mul_of_nonneg_right hB (le_of_lt hη)
    _ ≤ B * s := mul_le_mul_of_nonneg_left hs (hμ.trans hB)

/-- Uniform per-query ratio bounds sum without any assumption that the
    query costs or completion events are independent. -/
theorem finite_retry_ratio_sum_le {I : Type*} (queries : Finset I)
    (μ s : I → ℚ) (B η : ℚ) (hη : 0 < η)
    (hμ0 : ∀ i ∈ queries, 0 ≤ μ i) (hμB : ∀ i ∈ queries, μ i ≤ B)
    (hs : ∀ i ∈ queries, η ≤ s i) :
    (∑ i ∈ queries, μ i / s i) ≤ (queries.card : ℚ) * (B / η) := by
  calc
    (∑ i ∈ queries, μ i / s i) ≤ ∑ _i ∈ queries, B / η := by
      apply Finset.sum_le_sum
      intro i hi
      exact retry_ratio_le (μ i) (s i) B η (hμ0 i hi) (hμB i hi) hη (hs i hi)
    _ = _ := by simp

/-- Averaging over supplied finite history weights preserves the same
    ratio bound. This is finite algebra, not a construction of histories. -/
theorem finite_weighted_retry_ratio_le {H : Type*} (histories : Finset H)
    (p μ s : H → ℚ) (B η : ℚ) (hη : 0 < η)
    (hp : ∀ h ∈ histories, 0 ≤ p h)
    (hμ0 : ∀ h ∈ histories, 0 ≤ μ h) (hμB : ∀ h ∈ histories, μ h ≤ B)
    (hs : ∀ h ∈ histories, η ≤ s h) :
    (∑ h ∈ histories, p h * (μ h / s h)) ≤
      (∑ h ∈ histories, p h) * (B / η) := by
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro h hh
  exact mul_le_mul_of_nonneg_left
    (retry_ratio_le (μ h) (s h) B η (hμ0 h hh) (hμB h hh) hη (hs h hh)) (hp h hh)

/-- A finite chain of certified-success stages has the exact sum of
    local retry ratios as its Bellman value. Infinite stopping-time
    semantics are not part of the supplied finite equations. -/
theorem finite_sequential_retry_identity (q : ℕ) (μ s T : ℕ → ℚ)
    (hs : ∀ i < q, 0 < s i)
    (hBellman : ∀ i < q, T i = μ i + (1 - s i) * T i + s i * T (i + 1))
    (hEnd : T q = 0) :
    T 0 = ∑ i ∈ Finset.range q, μ i / s i := by
  have hpartial : ∀ k ≤ q, T 0 = (∑ i ∈ Finset.range k, μ i / s i) + T k := by
    intro k
    induction k with
    | zero => intro _; simp
    | succ k ih =>
      intro hk
      have hprev := ih (by omega)
      have hstep := normalized_retry_self_loop (μ k) (s k) (T k) (T (k + 1))
        (hs k (by omega)) (hBellman k (by omega))
      rw [Finset.sum_range_succ]
      linarith
  simpa only [hEnd, add_zero] using hpartial q (by rfl)

/-- Uniform positive completion and bounded mean attempt cost imply
    the advertised q*B/eta bound for those finite Bellman equations. -/
theorem finite_sequential_retry_bound (q : ℕ) (μ s T : ℕ → ℚ) (B η : ℚ)
    (hη : 0 < η) (hμ0 : ∀ i < q, 0 ≤ μ i) (hμB : ∀ i < q, μ i ≤ B)
    (hs : ∀ i < q, η ≤ s i)
    (hBellman : ∀ i < q, T i = μ i + (1 - s i) * T i + s i * T (i + 1))
    (hEnd : T q = 0) :
    T 0 ≤ (q : ℚ) * (B / η) := by
  rw [finite_sequential_retry_identity q μ s T
    (fun i hi => lt_of_lt_of_le hη (hs i hi)) hBellman hEnd]
  simpa only [Finset.card_range] using
    finite_retry_ratio_sum_le (Finset.range q) μ s B η hη
      (fun i hi => hμ0 i (Finset.mem_range.mp hi))
      (fun i hi => hμB i (Finset.mem_range.mp hi))
      (fun i hi => hs i (Finset.mem_range.mp hi))

#print axioms finite_attempt_mass_split
#print axioms finite_retry_continuation_split
#print axioms finite_retry_self_loop
#print axioms finite_retry_constant_continuation
#print axioms finite_successful_continuation_le
#print axioms finite_retry_continuation_bound
#print axioms normalized_retry_self_loop
#print axioms retry_ratio_le
#print axioms finite_retry_ratio_sum_le
#print axioms finite_weighted_retry_ratio_le
#print axioms finite_sequential_retry_identity
#print axioms finite_sequential_retry_bound

end SemiprimeDiscussion
