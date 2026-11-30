import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite arithmetic of the factored class-source proposal. This module
checks actual shell sums, proposal probabilities and the integer cusp
guard. It does not formalize Kalai's distribution, CRT root assignment,
class-group fibers, Tatuzawa's theorem or expected running time. -/

def factoredClassShellNormalizer (L : ℕ) : ℕ :=
  ∑ j ∈ Finset.range (L + 1), 2 ^ j * (j + 1)

/-- The literal dyadic-shell normalizer has an exact closed form. -/
theorem factored_class_shell_sum (L : ℕ) :
    factoredClassShellNormalizer L = L * 2 ^ (L + 1) + 1 := by
  induction L with
  | zero => norm_num [factoredClassShellNormalizer]
  | succ L ih =>
    change (∑ j ∈ Finset.range ((L + 1) + 1), 2 ^ j * (j + 1)) = _
    rw [Finset.sum_range_succ]
    change factoredClassShellNormalizer L + 2 ^ (L + 1) * (L + 1 + 1) = _
    rw [ih]
    simp only [pow_succ]
    ring

/-- Positivity and the actual size bound follow from the highest shell. -/
theorem factored_class_shell_normalizer_bounds (L A : ℕ) (hA : 2 ^ L ≤ A) :
    0 < factoredClassShellNormalizer L ∧
      factoredClassShellNormalizer L ≤ 2 * A * (L + 1) := by
  rw [factored_class_shell_sum]
  have hpow : 0 < (2 : ℕ) ^ L := pow_pos (by decide) _
  have ha : 1 ≤ A := by omega
  have hmul := Nat.mul_le_mul_left (2 * L) hA
  rw [pow_succ]
  constructor <;> nlinarith

/-- Every actual selected shell has a positive weight at most one. -/
theorem factored_class_shell_weight_bounds (L j : ℕ) (hj : j ≤ L) :
    0 < ((2 : ℚ) ^ j * (j + 1)) / factoredClassShellNormalizer L ∧
      ((2 : ℚ) ^ j * (j + 1)) / factoredClassShellNormalizer L ≤ 1 := by
  have hZ : 0 < factoredClassShellNormalizer L :=
    (factored_class_shell_normalizer_bounds L (2 ^ L) le_rfl).1
  have hsingle : 2 ^ j * (j + 1) ≤ factoredClassShellNormalizer L := by
    unfold factoredClassShellNormalizer
    exact Finset.single_le_sum (f := fun x : ℕ => 2 ^ x * (x + 1))
      (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (by omega))
  have hZq : (0 : ℚ) < factoredClassShellNormalizer L := by exact_mod_cast hZ
  constructor
  · exact div_pos (mul_pos (pow_pos (by norm_num) _) (by positivity)) hZq
  · apply (div_le_one hZq).mpr
    exact_mod_cast hsingle

/-- The actual integer upper-bound guards make the thinning coin valid. -/
theorem factored_class_pair_acceptance_bound (Q u V i : ℕ)
    (hQ : 0 < Q) (hu : 2 ^ i ≤ u) (hV : u * V ≤ 2 * Q - 1) :
    2 ^ i * V < 2 * Q ∧
      0 ≤ ((2 : ℚ) ^ i * V) / (2 * Q) ∧
      ((2 : ℚ) ^ i * V) / (2 * Q) < 1 := by
  have hnum : 2 ^ i * V < 2 * Q := by
    have hm := Nat.mul_le_mul_right V hu
    omega
  have hden : (0 : ℚ) < 2 * Q := by positivity
  refine ⟨hnum, div_nonneg (by positivity) (le_of_lt hden), ?_⟩
  apply (div_lt_one hden).mpr
  exact_mod_cast hnum

/-- The literal shell, interval and thinning masses cancel to one common
mass. All denominator nonvanishing is derived from actual positivity. -/
theorem factored_class_proposal_mass (L j i V : ℕ) (hj : j ≤ L) (hV : 0 < V) :
    (((2 : ℚ) ^ j * (j + 1)) / factoredClassShellNormalizer L) *
      (1 / (j + 1)) * (1 / (2 : ℚ) ^ i) * (1 / V) *
      (((2 : ℚ) ^ i * V) / (2 * (2 : ℚ) ^ j)) =
        1 / (2 * factoredClassShellNormalizer L) := by
  have hw := (factored_class_shell_weight_bounds L j hj).1
  have hZ : (factoredClassShellNormalizer L : ℚ) ≠ 0 := by
    intro hz
    rw [hz, div_zero] at hw
    exact lt_irrefl _ hw
  have hjq : (j : ℚ) + 1 ≠ 0 := by positivity
  have hiq : (2 : ℚ) ^ i ≠ 0 := pow_ne_zero _ (by norm_num)
  have hqq : (2 : ℚ) ^ j ≠ 0 := pow_ne_zero _ (by norm_num)
  have hvq : (V : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hV)
  field_simp [hZ, hjq, hiq, hqq, hvq]

/-- The executable integer cusp guard bounds every reduced coefficient
using an integer upper square-root bound; no real square root is assumed. -/
theorem factored_class_balanced_coefficients (a b c Δ s n : ℤ)
    (ha : 0 < a) (hΔ : 0 < Δ) (hn : 1 ≤ n) (hs : 0 ≤ s)
    (hb : |b| ≤ a) (hred : 3 * a ^ 2 ≤ Δ) (hsq : Δ ≤ s ^ 2)
    (hbalance : s ≤ a * n ^ 6) (hdisc : 4 * a * c = b ^ 2 + Δ) :
    0 < c ∧ a ≤ s ∧ |b| ≤ s ∧ c ≤ s * n ^ 6 := by
  have ha0 : 0 ≤ a := le_of_lt ha
  have hab : b ^ 2 ≤ a ^ 2 := by
    apply (sq_le_sq).mpr
    simpa only [abs_of_nonneg ha0] using hb
  have hasq : a ^ 2 ≤ s ^ 2 := by nlinarith [sq_nonneg a]
  have has : a ≤ s := by
    have hh := (sq_le_sq).mp hasq
    simpa only [abs_of_nonneg ha0, abs_of_nonneg hs] using hh
  have hbsq : b ^ 2 ≤ s ^ 2 := hab.trans hasq
  have hac : 0 < a * c := by nlinarith [sq_nonneg b]
  have hc : 0 < c := (mul_pos_iff_of_pos_left ha).mp hac
  have hp : 0 ≤ n ^ 6 := pow_nonneg (by omega) _
  have hsk : 0 ≤ s * n ^ 6 := mul_nonneg hs hp
  have hmul := mul_le_mul_of_nonneg_left hbalance (show 0 ≤ 2 * s by omega)
  have hbound : a * (2 * c) ≤ a * (s * n ^ 6) := by
    nlinarith [hdisc, hbsq, hsq]
  have hhalf : 2 * c ≤ s * n ^ 6 := (mul_le_mul_iff_of_pos_left ha).mp hbound
  exact ⟨hc, has, hb.trans has, by linarith⟩

#print axioms factored_class_shell_sum
#print axioms factored_class_shell_normalizer_bounds
#print axioms factored_class_shell_weight_bounds
#print axioms factored_class_pair_acceptance_bound
#print axioms factored_class_proposal_mass
#print axioms factored_class_balanced_coefficients

end SemiprimeDiscussion
