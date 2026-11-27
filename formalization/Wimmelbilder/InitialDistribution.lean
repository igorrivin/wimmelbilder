import Wimmelbilder.ControlProbability

namespace SemiprimeDiscussion

variable {State Action : Type*}

/-- Uniform choice of an initial state, followed by the finite uniform-control
process. By convention the empty initial set has probability zero. -/
def uniformInitialProbability
    (starts : Finset State) (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (d : ℕ) : ℚ :=
  (starts.sum fun x => controlProbability moves step hit d x) / starts.card

theorem uniformInitialProbability_nonneg
    (starts : Finset State) (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (d : ℕ) : 0 ≤ uniformInitialProbability starts moves step hit d := by
  exact div_nonneg
    (Finset.sum_nonneg (fun x _ => controlProbability_nonneg moves step hit d x))
    (by positivity)

theorem uniformInitialProbability_le_one
    (starts : Finset State) (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (d : ℕ) : uniformInitialProbability starts moves step hit d ≤ 1 := by
  by_cases hempty : starts = ∅
  · simp [uniformInitialProbability, hempty]
  · have hcard : (0 : ℚ) < starts.card := by
      exact_mod_cast Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hempty)
    unfold uniformInitialProbability
    apply (div_le_one hcard).2
    calc
      starts.sum (fun x => controlProbability moves step hit d x) ≤
          starts.sum (fun _ => (1 : ℚ)) :=
        Finset.sum_le_sum (fun x _ => controlProbability_le_one moves step hit d x)
      _ = (starts.card : ℚ) := by simp

/-- Only the designated good fraction of starts needs a short successful word.
Neither successful paths nor any success guarantee are assumed for other starts.
The good set and reachability hypotheses are premises, not computed witnesses. -/
theorem initial_fraction_lower_bound
    (starts good : Finset State) (moves : State → Finset Action)
    (step : State → Action → State) (hit : State → Prop) [DecidablePred hit]
    (B : ℕ) (hB : 1 ≤ B) (hcard : ∀ x, (moves x).card ≤ B)
    (d : ℕ) (hsub : good ⊆ starts)
    (hreach : ∀ x ∈ good, CanReach moves step hit d x) :
    ((good.card : ℚ) / (starts.card : ℚ)) * ((1 : ℚ) / (B : ℚ) ^ d) ≤
      uniformInitialProbability starts moves step hit d := by
  classical
  have hgood : (good.card : ℚ) * ((1 : ℚ) / (B : ℚ) ^ d) ≤
      good.sum (fun x => controlProbability moves step hit d x) := by
    calc
      (good.card : ℚ) * ((1 : ℚ) / (B : ℚ) ^ d) =
          good.sum (fun _ => (1 : ℚ) / (B : ℚ) ^ d) := by simp
      _ ≤ good.sum (fun x => controlProbability moves step hit d x) :=
        Finset.sum_le_sum (fun x hx =>
          controlled_probability_lower_bound moves step hit B hB hcard d x (hreach x hx))
  have hsum := hgood.trans (Finset.sum_le_sum_of_subset_of_nonneg hsub
    (fun x _ _ => controlProbability_nonneg moves step hit d x))
  unfold uniformInitialProbability
  rw [div_mul_eq_mul_div]
  exact div_le_div_of_nonneg_right hsum (by positivity)

#print axioms uniformInitialProbability_nonneg
#print axioms uniformInitialProbability_le_one
#print axioms initial_fraction_lower_bound

end SemiprimeDiscussion
