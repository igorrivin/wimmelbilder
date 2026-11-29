import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual deterministic oracle runs. Agreement is required only on the
    hypothetical exact trajectory. A separate option-valued run permits
    aborts, which are absorbing and cannot reroute the computation. -/

def semanticOracleRun {S Q A : Type*}
    (ask : S → Q) (step : S → A → S) (oracle : Q → A) (initial : S) : Nat → S
  | 0 => initial
  | n + 1 => step (semanticOracleRun ask step oracle initial n)
      (oracle (ask (semanticOracleRun ask step oracle initial n)))

/-- Answers need agree only on states queried by the exact run. -/
theorem semantic_oracle_run_eq_on_exact_path
    {S Q A : Type*} (ask : S → Q) (step : S → A → S)
    (exact sampled : Q → A) (initial : S) (n : Nat)
    (h : ∀ j < n, sampled (ask (semanticOracleRun ask step exact initial j)) =
      exact (ask (semanticOracleRun ask step exact initial j))) :
    semanticOracleRun ask step sampled initial n = semanticOracleRun ask step exact initial n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      have hn := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self n)))
      simp only [semanticOracleRun, hn, h n (Nat.lt_succ_self n)]

/-- Any actual state disagreement has a first preceding query discrepancy
at a state shared by the two runs. No agreement of the final states is
assumed in this argument. -/
theorem semantic_oracle_first_disagreement
    {S Q A : Type*} (ask : S → Q) (step : S → A → S)
    (exact sampled : Q → A) (initial : S) (n : Nat)
    (hne : semanticOracleRun ask step sampled initial n ≠
      semanticOracleRun ask step exact initial n) :
    ∃ j < n,
      semanticOracleRun ask step sampled initial j = semanticOracleRun ask step exact initial j ∧
      sampled (ask (semanticOracleRun ask step exact initial j)) ≠
        exact (ask (semanticOracleRun ask step exact initial j)) := by
  induction n with
  | zero => exact (hne rfl).elim
  | succ n ih =>
      by_cases hn : semanticOracleRun ask step sampled initial n =
          semanticOracleRun ask step exact initial n
      · refine ⟨n, Nat.lt_succ_self n, hn, ?_⟩
        intro ha
        apply hne
        simp only [semanticOracleRun, hn, ha]
      · obtain ⟨j, hj, he, ha⟩ := ih hn
        exact ⟨j, Nat.lt_trans hj (Nat.lt_succ_self n), he, ha⟩

def abortingSemanticOracleRun {S Q A : Type*}
    (ask : S → Q) (step : S → A → S) (oracle : Q → Option A) (initial : S) : Nat → Option S
  | 0 => some initial
  | n + 1 => (abortingSemanticOracleRun ask step oracle initial n).bind
      (fun state => (oracle (ask state)).map (step state))

/-- Point-dependent caps may stop a run. If every returned answer on the
exact trajectory is correct, the run is either stopped or still on that
trajectory. No premise is needed on unvisited queries. -/
theorem aborting_semantic_oracle_exact_path
    {S Q A : Type*} (ask : S → Q) (step : S → A → S)
    (exact : Q → A) (sampled : Q → Option A) (initial : S) (n : Nat)
    (h : ∀ j < n, ∀ a,
      sampled (ask (semanticOracleRun ask step exact initial j)) = some a →
      a = exact (ask (semanticOracleRun ask step exact initial j))) :
    abortingSemanticOracleRun ask step sampled initial n = none ∨
      abortingSemanticOracleRun ask step sampled initial n =
        some (semanticOracleRun ask step exact initial n) := by
  induction n with
  | zero => exact Or.inr rfl
  | succ n ih =>
      rcases ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self n))) with hstop | heq
      · exact Or.inl (by simp [abortingSemanticOracleRun, hstop])
      · cases ha : sampled (ask (semanticOracleRun ask step exact initial n)) with
        | none => exact Or.inl (by simp [abortingSemanticOracleRun, heq, ha])
        | some a =>
            have hv := h n (Nat.lt_succ_self n) a ha
            exact Or.inr (by simp [abortingSemanticOracleRun, semanticOracleRun, heq, ha, hv])

/-- A completed capped state is exactly the corresponding ideal state. -/
theorem aborting_semantic_oracle_completed_state
    {S Q A : Type*} (ask : S → Q) (step : S → A → S)
    (exact : Q → A) (sampled : Q → Option A) (initial : S) (n : Nat)
    (h : ∀ j < n, ∀ a,
      sampled (ask (semanticOracleRun ask step exact initial j)) = some a →
      a = exact (ask (semanticOracleRun ask step exact initial j)))
    (state : S) (hstate : abortingSemanticOracleRun ask step sampled initial n = some state) :
    state = semanticOracleRun ask step exact initial n := by
  rcases aborting_semantic_oracle_exact_path ask step exact sampled initial n h with hs | he
  · rw [hstate] at hs
    cases hs
  · rw [hstate] at he
    exact Option.some.inj he

#print axioms semantic_oracle_run_eq_on_exact_path
#print axioms semantic_oracle_first_disagreement
#print axioms aborting_semantic_oracle_exact_path
#print axioms aborting_semantic_oracle_completed_state

end SemiprimeDiscussion
