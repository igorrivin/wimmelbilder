import Mathlib.Data.Rat.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

variable {State Action : Type*}

/-- Reach a successful state using at most d available controls. -/
def CanReach (moves : State → Finset Action) (step : State → Action → State)
    (hit : State → Prop) : ℕ → State → Prop
  | 0, x => hit x
  | d + 1, x => hit x ∨ ∃ a ∈ moves x, CanReach moves step hit d (step x a)

/-- Exact rational probability for fresh uniform choices from the available moves.
An empty move set at a nonsuccessful state has probability zero. -/
def controlProbability (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit] :
    ℕ → State → ℚ
  | 0, x => if hit x then 1 else 0
  | d + 1, x => if hit x then 1 else
      ((moves x).sum fun a => controlProbability moves step hit d (step x a)) /
        (moves x).card

theorem controlProbability_nonneg (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (d : ℕ) (x : State) : 0 ≤ controlProbability moves step hit d x := by
  induction d generalizing x with
  | zero => simp only [controlProbability]; split <;> norm_num
  | succ d ih =>
    simp only [controlProbability]
    split
    · norm_num
    · exact div_nonneg (Finset.sum_nonneg fun a _ => ih (step x a)) (by positivity)

theorem controlProbability_le_one (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (d : ℕ) (x : State) : controlProbability moves step hit d x ≤ 1 := by
  induction d generalizing x with
  | zero => simp only [controlProbability]; split <;> norm_num
  | succ d ih =>
    by_cases hx : hit x
    · simp [controlProbability, hx]
    · by_cases hempty : moves x = ∅
      · simp [controlProbability, hx, hempty]
      · have hcard : (0 : ℚ) < (moves x).card := by
          exact_mod_cast Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hempty)
        simp only [controlProbability, ite_eq_right hx]
        apply (div_le_one hcard).2
        calc
          (moves x).sum (fun a => controlProbability moves step hit d (step x a)) ≤
              (moves x).sum (fun _ => (1 : ℚ)) :=
            Finset.sum_le_sum (fun a _ => ih (step x a))
          _ = ((moves x).card : ℚ) := by simp

/-- The reachability premise is explicit: this theorem does not assert that
arbitrary semiprimes admit short separating control sequences. -/
theorem controlled_probability_lower_bound
    (moves : State → Finset Action) (step : State → Action → State)
    (hit : State → Prop) [DecidablePred hit]
    (B : ℕ) (hB : 1 ≤ B) (hcard : ∀ x, (moves x).card ≤ B)
    (d : ℕ) (x : State) (hreach : CanReach moves step hit d x) :
    (1 : ℚ) / (B : ℚ) ^ d ≤ controlProbability moves step hit d x := by
  have hBq : (1 : ℚ) ≤ B := by exact_mod_cast hB
  have hBpos : (0 : ℚ) < B := lt_of_lt_of_le (by norm_num) hBq
  induction d generalizing x with
  | zero =>
    have hx : hit x := hreach
    simp [controlProbability, hx]
  | succ d ih =>
    by_cases hx : hit x
    · simp only [controlProbability, ite_eq_left hx]
      apply (div_le_one (by positivity)).2
      exact one_le_pow₀ hBq
    · obtain ⟨a, ha, hnext⟩ := (show ∃ a ∈ moves x, CanReach moves step hit d (step x a) from
        (show hit x ∨ ∃ a ∈ moves x, CanReach moves step hit d (step x a) from hreach).resolve_left hx)
      have hsize : 0 < (moves x).card := Finset.card_pos.mpr ⟨a, ha⟩
      have hsizeq : (0 : ℚ) < (moves x).card := by exact_mod_cast hsize
      have hcapq : ((moves x).card : ℚ) ≤ B := by exact_mod_cast hcard x
      have hsingle : controlProbability moves step hit d (step x a) ≤
          (moves x).sum (fun b => controlProbability moves step hit d (step x b)) :=
        Finset.single_le_sum (fun b _ => controlProbability_nonneg moves step hit d (step x b)) ha
      have hsum := le_trans (ih (step x a) hnext) hsingle
      simp only [controlProbability, ite_eq_right hx]
      calc
        (1 : ℚ) / (B : ℚ) ^ (d + 1) = ((1 : ℚ) / (B : ℚ) ^ d) / B := by
          rw [pow_succ, div_mul_eq_div_div]
        _ ≤ ((1 : ℚ) / (B : ℚ) ^ d) / (moves x).card :=
          div_le_div_of_nonneg_left (by positivity) hsizeq hcapq
        _ ≤ ((moves x).sum fun b => controlProbability moves step hit d (step x b)) /
            (moves x).card := div_le_div_of_nonneg_right hsum (le_of_lt hsizeq)

/-- The finite L=6 illustration: at most 60 controls and a separating
word of length at most two imply success at least 1/3600. Reachability is
still a premise, not asserted for arbitrary arithmetic states. -/
theorem sixty_controls_two_steps
    (moves : State → Finset Action) (step : State → Action → State)
    (hit : State → Prop) [DecidablePred hit]
    (hcard : ∀ x, (moves x).card ≤ 60)
    (x : State) (hreach : CanReach moves step hit 2 x) :
    (1 : ℚ) / 3600 ≤ controlProbability moves step hit 2 x := by
  have h := controlled_probability_lower_bound moves step hit 60 (by norm_num)
    hcard 2 x hreach
  norm_num at h ⊢
  exact h

#print axioms controlProbability_le_one
#print axioms sixty_controls_two_steps
#print axioms controlled_probability_lower_bound

end SemiprimeDiscussion
