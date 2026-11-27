import Wimmelbilder.SmallPrimeCompletion
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace SemiprimeDiscussion

/-- Coordinates 1,...,a are a complete cyclic residue system, including
    residue zero at coordinate a. The stored index is k in range a. -/
def deficientCoordinates (a r : ℕ) : Finset ℕ :=
  (Finset.range a).filter (fun k => r ∣ k + 1)

/-- Exact deficiency probability. Primality is unnecessary for this count;
    positive divisibility of a is the complete hypothesis. -/
theorem deficiency_probability_exact {a r : ℕ}
    (ha : 0 < a) (hr : 0 < r) (hra : r ∣ a) :
    ((deficientCoordinates a r).card : ℚ) / (a : ℚ) = 1 / (r : ℚ) := by
  have ha0 : (a : ℚ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt ha
  have hr0 : (r : ℚ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hproduct : ((a / r : ℕ) : ℚ) * (r : ℚ) = (a : ℚ) := by
    exact_mod_cast Nat.div_mul_cancel hra
  rw [deficientCoordinates, Nat.card_multiples]
  apply (div_eq_div_iff ha0 hr0).mpr
  simpa only [one_mul] using hproduct

/-- The union of deficient-coordinate sets for a finite public or diagnostic
    set of divisors. No independence of these events is assumed. -/
def badCoordinates (a : ℕ) (R : Finset ℕ) : Finset ℕ :=
  R.biUnion (fun r => deficientCoordinates a r)

/-- Finite union bound, normalized by the full cyclic coordinate space. -/
theorem deficiency_union_bound {a : ℕ} (ha : 0 < a) (R : Finset ℕ)
    (hR : ∀ r ∈ R, 0 < r ∧ r ∣ a) :
    ((badCoordinates a R).card : ℚ) / (a : ℚ) ≤
      R.sum (fun r => (1 : ℚ) / (r : ℚ)) := by
  have hcard : ((badCoordinates a R).card : ℚ) ≤
      R.sum (fun r => ((deficientCoordinates a r).card : ℚ)) := by
    unfold badCoordinates
    exact_mod_cast (Finset.card_biUnion_le
      (s := R) (t := fun r => deficientCoordinates a r))
  calc
    ((badCoordinates a R).card : ℚ) / (a : ℚ) ≤
        (R.sum (fun r => ((deficientCoordinates a r).card : ℚ))) / (a : ℚ) :=
      div_le_div_of_nonneg_right hcard (Nat.cast_nonneg _)
    _ = R.sum (fun r => ((deficientCoordinates a r).card : ℚ) / (a : ℚ)) :=
      by simp only [div_eq_mul_inv, Finset.sum_mul]
    _ = R.sum (fun r => (1 : ℚ) / (r : ℚ)) := by
      apply Finset.sum_congr rfl
      intro r hr
      exact deficiency_probability_exact ha (hR r hr).1 (hR r hr).2

/-- A strict lower cutoff gives the familiar |R|/B bound. -/
theorem large_divisor_deficiency_bound {a B : ℕ}
    (ha : 0 < a) (hB : 0 < B) (R : Finset ℕ)
    (hR : ∀ r ∈ R, B < r ∧ r ∣ a) :
    ((badCoordinates a R).card : ℚ) / (a : ℚ) ≤
      (R.card : ℚ) / (B : ℚ) := by
  have hBq : (0 : ℚ) < B := by exact_mod_cast hB
  calc
    ((badCoordinates a R).card : ℚ) / (a : ℚ) ≤
        R.sum (fun r => (1 : ℚ) / (r : ℚ)) :=
      deficiency_union_bound ha R (fun r hr => ⟨hB.trans (hR r hr).1, (hR r hr).2⟩)
    _ ≤ R.sum (fun _ => (1 : ℚ) / (B : ℚ)) := by
      apply Finset.sum_le_sum
      intro r hr
      have hBr : (B : ℚ) ≤ r := by exact_mod_cast (hR r hr).1.le
      exact div_le_div_of_nonneg_left (by decide) hBq hBr
    _ = (R.card : ℚ) / (B : ℚ) := by simp [div_eq_mul_inv]

/-- Selection-safe subtraction. A may be chosen with arbitrary dependence
    on the bad event; there is no independence or conditional-uniformity premise.
    The ambient-size interpretation applies when both finite sets lie in an
    ambient space of size a. -/
theorem finite_selection_subtraction {X : Type*} [DecidableEq X]
    (A bad : Finset X) {a : ℕ} (ha : 0 < a) :
    (A.card : ℚ) / (a : ℚ) - (bad.card : ℚ) / (a : ℚ) ≤
      ((A \ bad).card : ℚ) / (a : ℚ) := by
  have hcard : (A.card : ℚ) ≤ ((A \ bad).card : ℚ) + (bad.card : ℚ) := by
    exact_mod_cast (Finset.card_le_card_sdiff_add_card (s := A) (t := bad))
  have hsub : (A.card : ℚ) - (bad.card : ℚ) ≤ ((A \ bad).card : ℚ) :=
    (sub_le_iff_le_add).mpr hcard
  rw [← sub_div]
  exact div_le_div_of_nonneg_right hsub (le_of_lt (Nat.cast_pos.mpr ha))

/-- Direct tau-minus-epsilon statement for an arbitrary selected subset
    of cyclic coordinates, with no postselection independence assumption. -/
theorem selected_large_divisor_good_bound {a B : ℕ}
    (ha : 0 < a) (hB : 0 < B) (R A : Finset ℕ)
    (_hA : A ⊆ Finset.range a)
    (hR : ∀ r ∈ R, B < r ∧ r ∣ a) :
    (A.card : ℚ) / (a : ℚ) - (R.card : ℚ) / (B : ℚ) ≤
      ((A \ badCoordinates a R).card : ℚ) / (a : ℚ) := by
  calc
    (A.card : ℚ) / (a : ℚ) - (R.card : ℚ) / (B : ℚ) ≤
        (A.card : ℚ) / (a : ℚ) - ((badCoordinates a R).card : ℚ) / (a : ℚ) :=
      sub_le_sub_left (large_divisor_deficiency_bound ha hB R hR) _
    _ ≤ ((A \ badCoordinates a R).card : ℚ) / (a : ℚ) :=
      finite_selection_subtraction A (badCoordinates a R) ha

#print axioms deficiency_probability_exact
#print axioms deficiency_union_bound
#print axioms large_divisor_deficiency_bound
#print axioms finite_selection_subtraction
#print axioms selected_large_divisor_good_bound

end SemiprimeDiscussion
