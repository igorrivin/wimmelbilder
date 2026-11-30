import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The finite algebra behind sampling a prescribed quadratic-character
pattern. Character-sum estimates and the exceptional set are explicit
hypotheses. This file does not assert a finite-field Weil bound or count
irreducible polynomials. The final conclusion counts the actual finite
set satisfying every prescribed sign outside the exceptional set. -/

/-- The product mask for a prescribed sign pattern. -/
def squarePatternWeight {A : Type*} {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (x : A) : ℚ :=
  ∏ i, (1 + eps i * chi i x) / 2

/-- The actual points satisfying all signs outside the supplied bad set. -/
def squarePatternSelected {A : Type*} [Fintype A] [DecidableEq A] {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (B : Finset A) : Finset A :=
  (Finset.univ \ B).filter (fun x => ∀ i, chi i x = eps i)

private theorem square_pattern_factor_bounds (e c : ℚ)
    (he : e = -1 ∨ e = 1) (hc : c = -1 ∨ c = 0 ∨ c = 1) :
    0 ≤ (1 + e * c) / 2 ∧ (1 + e * c) / 2 ≤ 1 := by
  rcases he with rfl | rfl <;>
    rcases hc with rfl | rfl | rfl <;> norm_num

private theorem square_pattern_factor_indicator (e c : ℚ)
    (he : e = -1 ∨ e = 1) (hc : c = -1 ∨ c = 0 ∨ c = 1)
    (hc0 : c ≠ 0) :
    (1 + e * c) / 2 = if c = e then 1 else 0 := by
  rcases he with rfl | rfl <;>
    rcases hc with rfl | rfl | rfl <;> norm_num at *

/-- The product mask lies in the unit interval, including at character zeros. -/
theorem square_pattern_weight_bounds {A : Type*} {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ)
    (heps : ∀ i, eps i = -1 ∨ eps i = 1)
    (hchi : ∀ i x, chi i x = -1 ∨ chi i x = 0 ∨ chi i x = 1)
    (x : A) :
    0 ≤ squarePatternWeight eps chi x ∧ squarePatternWeight eps chi x ≤ 1 := by
  unfold squarePatternWeight
  constructor
  · exact Finset.prod_nonneg fun i _ =>
      (square_pattern_factor_bounds (eps i) (chi i x) (heps i) (hchi i x)).1
  · exact Finset.prod_le_one₀
      (fun i _ =>
        (square_pattern_factor_bounds (eps i) (chi i x) (heps i) (hchi i x)).1)
      (fun i _ =>
        (square_pattern_factor_bounds (eps i) (chi i x) (heps i) (hchi i x)).2)

/-- Away from all character zeros the mask is the literal sign indicator. -/
theorem square_pattern_weight_indicator {A : Type*} {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ)
    (heps : ∀ i, eps i = -1 ∨ eps i = 1)
    (hchi : ∀ i x, chi i x = -1 ∨ chi i x = 0 ∨ chi i x = 1)
    (x : A) (hzero : ∀ i, chi i x ≠ 0) :
    squarePatternWeight eps chi x = if ∀ i, chi i x = eps i then 1 else 0 := by
  classical
  have hfactor (i : Fin m) :=
    square_pattern_factor_indicator (eps i) (chi i x) (heps i) (hchi i x) (hzero i)
  unfold squarePatternWeight
  split_ifs with hmatch
  · apply Finset.prod_eq_one
    intro i _
    rw [hfactor i, ite_eq_left (hmatch i)]
  · obtain ⟨i, hi⟩ := not_forall.mp hmatch
    apply Finset.prod_eq_zero (Finset.mem_univ i)
    rw [hfactor i, ite_eq_right hi]

/-- The exact finite powerset expansion of the mask. This is an identity,
not an exponentially enumerated sampling algorithm. -/
theorem square_pattern_weight_expansion {A : Type*} {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (x : A) :
    squarePatternWeight eps chi x =
      (∑ S ∈ (Finset.univ : Finset (Fin m)).powerset,
        ∏ i ∈ S, eps i * chi i x) / (2 : ℚ) ^ m := by
  unfold squarePatternWeight
  rw [Finset.prod_div_distrib]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  rw [Finset.prod_one_add]

/-- Bounds for the nonempty character sums give a lower bound on the
actual total product-mask weight. All character estimates are hypotheses. -/
theorem square_pattern_mass_lower_bound {A : Type*} [Fintype A] {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (H : ℚ) (hH : 0 ≤ H)
    (hsum : ∀ S : Finset (Fin m), S.Nonempty →
      |∑ x : A, ∏ i ∈ S, eps i * chi i x| ≤ (m : ℚ) * H) :
    (Fintype.card A : ℚ) / (2 : ℚ) ^ m - (m : ℚ) * H ≤
      ∑ x : A, squarePatternWeight eps chi x := by
  classical
  let C : Finset (Finset (Fin m)) := Finset.univ.powerset
  let T : Finset (Fin m) → ℚ := fun S => ∑ x : A, ∏ i ∈ S, eps i * chi i x
  have hmH : 0 ≤ (m : ℚ) * H := mul_nonneg (Nat.cast_nonneg _) hH
  have hshift (S : Finset (Fin m)) (_hS : S ∈ C) :
      0 ≤ T S + (m : ℚ) * H := by
    by_cases hS : S = ∅
    · simp only [hS, T, Finset.prod_empty, Finset.sum_const, Finset.card_univ,
        nsmul_eq_mul, mul_one]
      exact add_nonneg (Nat.cast_nonneg _) hmH
    · have hbound := (abs_le.mp (hsum S (Finset.nonempty_iff_ne_empty.mpr hS))).1
      change -((m : ℚ) * H) ≤ T S at hbound
      linarith
  have hsingle : (Fintype.card A : ℚ) ≤ ∑ S ∈ C, (T S + (m : ℚ) * H) := by
    calc
      _ ≤ T ∅ + (m : ℚ) * H := by
        simpa [T] using (show (Fintype.card A : ℚ) ≤
          (Fintype.card A : ℚ) + (m : ℚ) * H from le_add_of_nonneg_right hmH)
      _ ≤ _ := Finset.single_le_sum hshift (by simp [C])
  have htotal : (Fintype.card A : ℚ) ≤
      (∑ S ∈ C, T S) + (2 : ℚ) ^ m * ((m : ℚ) * H) := by
    simpa [Finset.sum_add_distrib, C, Finset.card_powerset, nsmul_eq_mul,
      Nat.cast_pow] using hsingle
  have hmass : (∑ x : A, squarePatternWeight eps chi x) =
      (∑ S ∈ C, T S) / (2 : ℚ) ^ m := by
    simp_rw [square_pattern_weight_expansion, div_eq_mul_inv]
    rw [← Finset.sum_mul, Finset.sum_comm]
  have hpower : 0 < (2 : ℚ) ^ m := by positivity
  apply (sub_le_iff_le_add).2
  apply (div_le_iff₀ hpower).2
  rw [hmass, add_mul, div_mul_cancel₀ _ (ne_of_gt hpower)]
  nlinarith

/-- The actual selected-set cardinality loses at most the size of the
bad set from the total mask weight. The bad set must contain every zero. -/
theorem square_pattern_weight_le_count_add_bad
    {A : Type*} [Fintype A] [DecidableEq A] {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (B : Finset A)
    (heps : ∀ i, eps i = -1 ∨ eps i = 1)
    (hchi : ∀ i x, chi i x = -1 ∨ chi i x = 0 ∨ chi i x = 1)
    (hbad : ∀ x i, chi i x = 0 → x ∈ B) :
    (∑ x : A, squarePatternWeight eps chi x) ≤
      (squarePatternSelected eps chi B).card + (B.card : ℚ) := by
  classical
  have hselected :
      (∑ x ∈ Finset.univ \ B, squarePatternWeight eps chi x) =
        ((squarePatternSelected eps chi B).card : ℚ) := by
    calc
      _ = ∑ x ∈ Finset.univ \ B, if ∀ i, chi i x = eps i then (1 : ℚ) else 0 := by
        apply Finset.sum_congr rfl
        intro x hx
        apply square_pattern_weight_indicator eps chi heps hchi x
        intro i hzero
        exact (Finset.mem_sdiff.mp hx).2 (hbad x i hzero)
      _ = _ := by simp [squarePatternSelected]
  have hB : (∑ x ∈ B, squarePatternWeight eps chi x) ≤ (B.card : ℚ) := by
    calc
      _ ≤ ∑ _x ∈ B, (1 : ℚ) := Finset.sum_le_sum fun x _ =>
        (square_pattern_weight_bounds eps chi heps hchi x).2
      _ = _ := by simp
  have hpartition := Finset.sum_sdiff (f := squarePatternWeight eps chi)
    (Finset.subset_univ B)
  rw [hselected] at hpartition
  linarith

/-- Literal selected-pattern count, derived from the finite product
expansion, the assumed nonempty character-sum bounds, and the actual bad set. -/
theorem square_pattern_count_lower_bound
    {A : Type*} [Fintype A] [DecidableEq A] {m : ℕ}
    (eps : Fin m → ℚ) (chi : Fin m → A → ℚ) (B : Finset A)
    (heps : ∀ i, eps i = -1 ∨ eps i = 1)
    (hchi : ∀ i x, chi i x = -1 ∨ chi i x = 0 ∨ chi i x = 1)
    (hbad : ∀ x i, chi i x = 0 → x ∈ B)
    (H : ℚ) (hH : 0 ≤ H)
    (hsum : ∀ S : Finset (Fin m), S.Nonempty →
      |∑ x : A, ∏ i ∈ S, eps i * chi i x| ≤ (m : ℚ) * H) :
    (Fintype.card A : ℚ) / (2 : ℚ) ^ m - (m : ℚ) * H - (B.card : ℚ) ≤
      ((squarePatternSelected eps chi B).card : ℚ) := by
  have hmass := square_pattern_mass_lower_bound eps chi H hH hsum
  have hcount := square_pattern_weight_le_count_add_bad eps chi B heps hchi hbad
  linarith

#print axioms square_pattern_weight_bounds
#print axioms square_pattern_weight_indicator
#print axioms square_pattern_weight_expansion
#print axioms square_pattern_mass_lower_bound
#print axioms square_pattern_weight_le_count_add_bad
#print axioms square_pattern_count_lower_bound

end SemiprimeDiscussion
