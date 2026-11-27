import Wimmelbilder.PrimeDeficiencyProbability
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

/-- If a one-trial bad-and-accepted mass is at most 1/r and acceptance
    mass is at least tau>0, the conditional bad mass is at most 1/(r*tau).
    No independence of badness and acceptance is assumed. -/
theorem conditional_acceptance_deficiency_bound
    (joint acceptance r tau : ℚ)
    (hr : 0 < r) (htau : 0 < tau)
    (haccept : tau ≤ acceptance) (hjoint : joint ≤ 1 / r) :
    joint / acceptance ≤ 1 / (r * tau) := by
  have hapos : 0 < acceptance := htau.trans_le haccept
  calc
    joint / acceptance ≤ (1 / r) / acceptance :=
      div_le_div_of_nonneg_right hjoint hapos.le
    _ ≤ (1 / r) / tau :=
      div_le_div_of_nonneg_left (one_div_pos.mpr hr).le htau haccept
    _ = 1 / (r * tau) := by rw [div_div]

/-- An actual finite accepted subset of cyclic coordinates satisfies the
    conditional bound. The accepted subset may depend arbitrarily on the
    coordinate. Its relative size, rather than an independence premise, is used. -/
theorem accepted_cyclic_deficiency_bound {a r : ℕ}
    (ha : 0 < a) (hr : 0 < r) (hra : r ∣ a)
    (A : Finset ℕ) (_hA : A ⊆ Finset.range a)
    (tau : ℚ) (htau : 0 < tau)
    (haccept : tau ≤ (A.card : ℚ) / (a : ℚ)) :
    ((A ∩ deficientCoordinates a r).card : ℚ) / (A.card : ℚ) ≤
      1 / ((r : ℚ) * tau) := by
  have hjoint : ((A ∩ deficientCoordinates a r).card : ℚ) / (a : ℚ) ≤
      (1 : ℚ) / (r : ℚ) := by
    calc
      ((A ∩ deficientCoordinates a r).card : ℚ) / (a : ℚ) ≤
          ((deficientCoordinates a r).card : ℚ) / (a : ℚ) := by
        apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
        exact_mod_cast Finset.card_le_card (Finset.inter_subset_right
          (s₁ := A) (s₂ := deficientCoordinates a r))
      _ = 1 / (r : ℚ) := deficiency_probability_exact ha hr hra
  have hrq : (0 : ℚ) < r := by exact_mod_cast hr
  have ha0 : (a : ℚ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt ha
  have h := conditional_acceptance_deficiency_bound
    (((A ∩ deficientCoordinates a r).card : ℚ) / (a : ℚ))
    ((A.card : ℚ) / (a : ℚ)) (r : ℚ) tau hrq htau haccept hjoint
  simpa only [div_div_div_cancel_right₀ ha0] using h

/-- Above the threshold r*tau>=2, accepted bad mass is at most one half. -/
theorem conditional_acceptance_deficiency_le_half
    (joint acceptance r tau : ℚ)
    (hr : 0 < r) (htau : 0 < tau)
    (haccept : tau ≤ acceptance) (hjoint : joint ≤ 1 / r)
    (hthreshold : 2 ≤ r * tau) :
    joint / acceptance ≤ 1 / 2 := by
  apply (conditional_acceptance_deficiency_bound joint acceptance r tau
    hr htau haccept hjoint).trans
  exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) hthreshold

/-- A finite history decomposition turns conditional survival bounds into
    a mass recurrence. The conditional probabilities may vary with history. -/
theorem survival_step_from_histories {History : Type*}
    (histories : Finset History) (mass survive : History → ℚ)
    (hmass : ∀ h ∈ histories, 0 ≤ mass h)
    (hsurvive : ∀ h ∈ histories, survive h ≤ 1 / 2) :
    histories.sum (fun h => mass h * survive h) ≤ (histories.sum mass) / 2 := by
  calc
    histories.sum (fun h => mass h * survive h) ≤
        histories.sum (fun h => mass h * (1 / 2)) := by
      apply Finset.sum_le_sum
      intro h hh
      exact mul_le_mul_of_nonneg_left (hsurvive h hh) (hmass h hh)
    _ = (histories.sum mass) / 2 := by
      simp only [div_eq_mul_inv, one_mul, Finset.sum_mul]

/-- The accepted-history form of the recurrence. Fresh-coordinate bounds
    and acceptance lower bounds must hold at every contributing history. -/
theorem accepted_history_survival_step {History : Type*}
    (histories : Finset History) (mass joint acceptance : History → ℚ)
    (r tau : ℚ) (hr : 0 < r) (htau : 0 < tau)
    (hthreshold : 2 ≤ r * tau)
    (hmass : ∀ h ∈ histories, 0 ≤ mass h)
    (haccept : ∀ h ∈ histories, tau ≤ acceptance h)
    (hjoint : ∀ h ∈ histories, joint h ≤ 1 / r) :
    histories.sum (fun h => mass h * (joint h / acceptance h)) ≤
      (histories.sum mass) / 2 := by
  apply survival_step_from_histories histories mass
    (fun h => joint h / acceptance h) hmass
  intro h hh
  exact conditional_acceptance_deficiency_le_half (joint h) (acceptance h)
    r tau hr htau (haccept h hh) (hjoint h hh) hthreshold

/-- Generic accepted-batch tail. The recurrence is a hypothesis, not an
    assertion that an arbitrary relation-selection algorithm satisfies it. -/
theorem halving_survival_tail (F : ℕ → ℚ)
    (hzero : F 0 ≤ 1) (hstep : ∀ j, F (j + 1) ≤ F j / 2)
    (t : ℕ) : F t ≤ 1 / (2 : ℚ) ^ t := by
  induction t with
  | zero => simpa using hzero
  | succ t ih =>
    calc
      F (t + 1) ≤ F t / 2 := hstep t
      _ ≤ (1 / (2 : ℚ) ^ t) / 2 :=
        div_le_div_of_nonneg_right ih (by norm_num)
      _ = 1 / (2 : ℚ) ^ (t + 1) := by
        rw [pow_succ, div_mul_eq_div_div]

/-- A union estimate needs no independence between bad-prime events. -/
theorem accepted_batch_union_bound {Index : Type*}
    (R : Finset Index) (F : Index → ℕ → ℚ)
    (hzero : ∀ r ∈ R, F r 0 ≤ 1)
    (hstep : ∀ r ∈ R, ∀ j, F r (j + 1) ≤ F r j / 2)
    (t : ℕ) (badMass : ℚ)
    (hunion : badMass ≤ R.sum (fun r => F r t)) :
    badMass ≤ (R.card : ℚ) / (2 : ℚ) ^ t := by
  calc
    badMass ≤ R.sum (fun r => F r t) := hunion
    _ ≤ R.sum (fun _ => 1 / (2 : ℚ) ^ t) := by
      apply Finset.sum_le_sum
      intro r hr
      exact halving_survival_tail (F r) (hzero r hr) (hstep r hr) t
    _ = (R.card : ℚ) / (2 : ℚ) ^ t := by
      simp [div_eq_mul_inv]

/-- The integer schedule 2*|R|<=2^t makes the union bound at most one half. -/
theorem accepted_batch_union_le_half {Index : Type*}
    (R : Finset Index) (F : Index → ℕ → ℚ)
    (hzero : ∀ r ∈ R, F r 0 ≤ 1)
    (hstep : ∀ r ∈ R, ∀ j, F r (j + 1) ≤ F r j / 2)
    (t : ℕ) (henough : 2 * R.card ≤ 2 ^ t)
    (badMass : ℚ) (hunion : badMass ≤ R.sum (fun r => F r t)) :
    badMass ≤ 1 / 2 := by
  apply (accepted_batch_union_bound R F hzero hstep t badMass hunion).trans
  have hpow : (0 : ℚ) < (2 : ℚ) ^ t := pow_pos (by norm_num) t
  apply (div_le_div_iff₀ hpow (by norm_num : (0 : ℚ) < 2)).mpr
  have hcast : (2 : ℚ) * (R.card : ℚ) ≤ (2 : ℚ) ^ t := by
    exact_mod_cast henough
  simpa only [one_mul, mul_comm] using hcast

#print axioms conditional_acceptance_deficiency_bound
#print axioms accepted_cyclic_deficiency_bound
#print axioms conditional_acceptance_deficiency_le_half
#print axioms survival_step_from_histories
#print axioms accepted_history_survival_step
#print axioms halving_survival_tail
#print axioms accepted_batch_union_bound
#print axioms accepted_batch_union_le_half

end SemiprimeDiscussion
