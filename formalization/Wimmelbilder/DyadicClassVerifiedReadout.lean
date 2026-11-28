import Wimmelbilder.RetryCostComposition
import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Finset.Prod

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual dyadic factor classes, a remainder-based output check, and the
finite joint law of choosing a class and then its seed. Conditional
arithmetic success is required only at the true factor's unique class. -/

def inDyadicFactorClass (h p : ℕ) : Prop := 2 ^ h ≤ p ∧ p < 2 ^ (h + 1)

def dyadicFactorClasses (n : ℕ) : Finset ℕ := (Finset.range n).erase 0

theorem dyadic_factor_class_membership (n h : ℕ) :
    h ∈ dyadicFactorClasses n ↔ 1 ≤ h ∧ h < n := by
  simp only [dyadicFactorClasses, Finset.mem_erase, Finset.mem_range]
  omega

theorem dyadic_factor_class_count (n : ℕ) :
    (dyadicFactorClasses n).card = n - 1 := by
  by_cases hn : 0 < n
  · simp only [dyadicFactorClasses,
      Finset.card_erase_of_mem (Finset.mem_range.mpr hn), Finset.card_range]
  · have hn0 : n = 0 := by omega
    simp [dyadicFactorClasses, hn0]

/-- The class is acquired by the actual binary logarithm, and is unique. -/
theorem dyadic_factor_class_unique (p : ℕ) (hp : 2 ≤ p) :
    ∃! h : ℕ, 1 ≤ h ∧ inDyadicFactorClass h p := by
  have hp0 : p ≠ 0 := by omega
  have hlow : 1 ≤ p.log2 := (Nat.le_log2 hp0).2 (by simpa using hp)
  refine ⟨p.log2, ⟨hlow, (Nat.log2_eq_iff hp0).1 rfl⟩, ?_⟩
  intro h hh
  exact ((Nat.log2_eq_iff hp0).2 hh.2).symm

/-- An ordered actual factor pair supplies both the smaller-factor square
root bound and a proper divisor; neither is a length-class promise. -/
theorem ordered_factor_bounds (N p q : ℕ) (hp : 2 ≤ p)
    (hpq : p ≤ q) (hN : p * q = N) :
    p ≤ N.sqrt ∧ 1 < p ∧ p < N ∧ N % p = 0 := by
  have hsq : p * p ≤ N := by simpa [hN] using Nat.mul_le_mul_left p hpq
  have hdouble : p * 2 ≤ N := by
    have h := Nat.mul_le_mul_left p (show 2 ≤ q by omega)
    simpa [hN] using h
  refine ⟨Nat.le_sqrt.mpr hsq, by omega, by omega, ?_⟩
  exact Nat.mod_eq_zero_of_dvd ⟨q, hN.symm⟩

/-- Every actual smaller factor occurs in exactly one of at most n public
classes, for any supplied modulus bit bound N<2^n. -/
theorem smaller_factor_public_class (N p q n : ℕ) (hp : 2 ≤ p)
    (hpq : p ≤ q) (hN : p * q = N) (hbits : N < 2 ^ n) :
    ∃! h : ℕ, h ∈ dyadicFactorClasses n ∧ inDyadicFactorClass h p := by
  have hp0 : p ≠ 0 := by omega
  obtain ⟨_, _, hpN, _⟩ := ordered_factor_bounds N p q hp hpq hN
  have hlt : p.log2 < n := (Nat.log2_lt hp0).2 (hpN.trans hbits)
  have hlow : 1 ≤ p.log2 := (Nat.le_log2 hp0).2 (by simpa using hp)
  refine ⟨p.log2, ⟨(dyadic_factor_class_membership n _).2 ⟨hlow, hlt⟩,
      (Nat.log2_eq_iff hp0).1 rfl⟩, ?_⟩
  intro h hh
  exact ((Nat.log2_eq_iff hp0).2 hh.2).symm

/-- A deterministic output check, including its proposed length class.
Unsuccessful or malformed natural candidates return none. -/
def verifiedClassDivisor (N h d : ℕ) : Option ℕ :=
  if 2 ^ h ≤ d ∧ d < 2 ^ (h + 1) ∧ 1 < d ∧ d < N ∧ N % d = 0
  then some d else none

theorem verified_class_divisor_sound (N h d e : ℕ)
    (hout : verifiedClassDivisor N h d = some e) :
    inDyadicFactorClass h e ∧ 1 < e ∧ e < N ∧ e ∣ N := by
  unfold verifiedClassDivisor at hout
  split_ifs at hout with hcheck
  · cases hout
    exact ⟨⟨hcheck.1, hcheck.2.1⟩, hcheck.2.2.1, hcheck.2.2.2.1,
      Nat.dvd_of_mod_eq_zero hcheck.2.2.2.2⟩

/-- Correct-class factor outputs actually pass the remainder check. -/
theorem verified_class_true_factor (N p q h : ℕ) (hp : 2 ≤ p)
    (hpq : p ≤ q) (hN : p * q = N) (hc : inDyadicFactorClass h p) :
    verifiedClassDivisor N h p = some p := by
  obtain ⟨_, hp1, hpN, hmod⟩ := ordered_factor_bounds N p q hp hpq hN
  simp_all [verifiedClassDivisor, inDyadicFactorClass]

def classSeedWeight {Ω : Type*} (classes : Finset ℕ)
    (w : ℕ → Ω → ℚ) (z : ℕ × Ω) : ℚ := w z.1 z.2 / classes.card

def classCandidateAccepted {Ω : Type*} (N : ℕ)
    (candidate : ℕ → Ω → ℕ) (z : ℕ × Ω) : Prop :=
  verifiedClassDivisor N z.1 (candidate z.1 z.2) ≠ none

instance {Ω : Type*} (N : ℕ) (candidate : ℕ → Ω → ℕ) :
    DecidablePred (classCandidateAccepted N candidate) := fun z =>
  inferInstanceAs (Decidable (verifiedClassDivisor N z.1 (candidate z.1 z.2) ≠ none))

/-- The mixture is the actual joint class/seed finite sample space. -/
theorem class_seed_success_decomposition {Ω : Type*}
    (classes : Finset ℕ) (pool : Finset Ω) (w : ℕ → Ω → ℚ)
    (N : ℕ) (candidate : ℕ → Ω → ℕ) :
    finiteSuccessMass (classes ×ˢ pool) (classSeedWeight classes w)
      (classCandidateAccepted N candidate) =
      (∑ h ∈ classes, finiteSuccessMass pool (w h)
        (fun ω => classCandidateAccepted N candidate (h, ω))) / classes.card := by
  unfold finiteSuccessMass classSeedWeight
  simp only [Finset.sum_product, div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro h hh
  apply Finset.sum_congr rfl
  intro ω hω
  by_cases ha : classCandidateAccepted N candidate (h, ω) <;> simp [ha]

/-- Every class's seed cost contributes, including classes with no success
promise. This is an exact identity, with no cost/success independence. -/
theorem class_seed_cost_decomposition {Ω : Type*}
    (classes : Finset ℕ) (pool : Finset Ω) (w C : ℕ → Ω → ℚ) :
    finiteWeightedCost (classes ×ˢ pool) (classSeedWeight classes w)
      (fun z => C z.1 z.2) =
      (∑ h ∈ classes, finiteWeightedCost pool (w h) (C h)) / classes.card := by
  unfold finiteWeightedCost classSeedWeight
  simp only [Finset.sum_product, div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro h hh
  apply Finset.sum_congr rfl
  intro ω hω
  ring

/-- Per-class normalized weights induce a normalized uniform class draw. -/
theorem class_seed_weight_normalized {Ω : Type*}
    (classes : Finset ℕ) (pool : Finset Ω) (w : ℕ → Ω → ℚ)
    (hclasses : classes.Nonempty)
    (hnorm : ∀ h ∈ classes, finiteAttemptMass pool (w h) = 1) :
    finiteAttemptMass (classes ×ˢ pool) (classSeedWeight classes w) = 1 := by
  have hcard : (classes.card : ℚ) ≠ 0 := by
    exact_mod_cast (ne_of_gt (Finset.card_pos.mpr hclasses))
  unfold finiteAttemptMass classSeedWeight
  simp only [Finset.sum_product, div_eq_mul_inv]
  have hsum : ∀ h ∈ classes, (∑ ω ∈ pool, w h ω * (classes.card : ℚ)⁻¹) =
      (classes.card : ℚ)⁻¹ := by
    intro h hh
    rw [← Finset.sum_mul]
    change finiteAttemptMass pool (w h) * _ = _
    rw [hnorm h hh, one_mul]
  rw [Finset.sum_congr rfl hsum]
  simp [hcard]

/-- Only the correct class needs a success promise. All other accepted
outputs are separately verified; their nonnegative masses cannot hurt. -/
theorem class_mixture_correct_class_lower {Ω : Type*}
    (classes : Finset ℕ) (pool : Finset Ω) (w : ℕ → Ω → ℚ)
    (N p q h : ℕ) (candidate : ℕ → Ω → ℕ) (η : ℚ)
    (hp : 2 ≤ p) (hpq : p ≤ q) (hN : p * q = N)
    (hc : inDyadicFactorClass h p) (hmem : h ∈ classes)
    (hw : ∀ j ∈ classes, ∀ ω ∈ pool, 0 ≤ w j ω)
    (hgood : η ≤ finiteSuccessMass pool (w h) (fun ω => candidate h ω = p)) :
    η / classes.card ≤
      finiteSuccessMass (classes ×ˢ pool) (classSeedWeight classes w)
        (classCandidateAccepted N candidate) := by
  classical
  have hlocal : finiteSuccessMass pool (w h) (fun ω => candidate h ω = p) ≤
      finiteSuccessMass pool (w h) (fun ω => classCandidateAccepted N candidate (h, ω)) := by
    unfold finiteSuccessMass
    apply Finset.sum_le_sum
    intro ω hω
    by_cases heq : candidate h ω = p
    · have haccept : classCandidateAccepted N candidate (h, ω) := by
        simp only [classCandidateAccepted, heq, verified_class_true_factor N p q h hp hpq hN hc]
        simp
      simp [heq, haccept]
    · by_cases haccept : classCandidateAccepted N candidate (h, ω)
      · simpa [heq, haccept] using hw h hmem ω hω
      · simp [heq, haccept]
  have hnonneg : ∀ j ∈ classes, 0 ≤ finiteSuccessMass pool (w j)
      (fun ω => classCandidateAccepted N candidate (j, ω)) := by
    intro j hj
    unfold finiteSuccessMass
    exact Finset.sum_nonneg (fun ω hω => by split_ifs <;> simp [hw j hj ω hω])
  have htotal := (hgood.trans hlocal).trans (Finset.single_le_sum hnonneg hmem)
  rw [class_seed_success_decomposition]
  exact div_le_div_of_nonneg_right htotal (Nat.cast_nonneg _)

/-- The public list itself contains the correct class. Its location is an
analytical witness, not an input needed by the uniform selection rule. -/
theorem dyadic_class_mixture_true_factor_lower {Ω : Type*}
    (pool : Finset Ω) (w : ℕ → Ω → ℚ) (N p q n : ℕ)
    (candidate : ℕ → Ω → ℕ) (η : ℚ)
    (hp : 2 ≤ p) (hpq : p ≤ q) (hN : p * q = N) (hbits : N < 2 ^ n)
    (hw : ∀ j ∈ dyadicFactorClasses n, ∀ ω ∈ pool, 0 ≤ w j ω)
    (hgood : η ≤ finiteSuccessMass pool (w p.log2)
      (fun ω => candidate p.log2 ω = p)) :
    η / (n - 1 : ℕ) ≤
      finiteSuccessMass ((dyadicFactorClasses n) ×ˢ pool)
        (classSeedWeight (dyadicFactorClasses n) w) (classCandidateAccepted N candidate) := by
  obtain ⟨h, ⟨hmem, hc⟩, _⟩ := smaller_factor_public_class N p q n hp hpq hN hbits
  have heq : p.log2 = h := (Nat.log2_eq_iff (by omega)).2 hc
  subst h
  simpa only [dyadic_factor_class_count] using
    class_mixture_correct_class_lower (dyadicFactorClasses n) pool w
      N p q p.log2 candidate η hp hpq hN hc hmem hw hgood

#print axioms dyadic_factor_class_membership
#print axioms dyadic_factor_class_count
#print axioms dyadic_factor_class_unique
#print axioms ordered_factor_bounds
#print axioms smaller_factor_public_class
#print axioms verified_class_divisor_sound
#print axioms verified_class_true_factor
#print axioms class_seed_success_decomposition
#print axioms class_seed_cost_decomposition
#print axioms class_seed_weight_normalized
#print axioms class_mixture_correct_class_lower
#print axioms dyadic_class_mixture_true_factor_lower

end SemiprimeDiscussion
