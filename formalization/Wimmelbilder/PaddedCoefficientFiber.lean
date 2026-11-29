import Mathlib.Data.Int.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Literal padded residue windows and integer coefficient paths.
The probability law, acceptance bound and construction of a smooth target
are not premises or conclusions of these finite arithmetic statements. -/

def paddedCoefficient (L b r i : ℤ) : ℤ :=
  L + (r - L) % b + b * i

private theorem padded_coefficient_lower (L r : ℤ) {b : ℤ} (hb : 0 < b)
    {i : ℤ} (hi : 0 ≤ i) : L ≤ paddedCoefficient L b r i := by
  have hm := Int.emod_nonneg (r - L) (ne_of_gt hb)
  have hp := mul_nonneg (le_of_lt hb) hi
  dsimp [paddedCoefficient]
  omega

private theorem padded_coefficient_residue (L b r i : ℤ) :
    (paddedCoefficient L b r i - L) % b = (r - L) % b := by
  have he : paddedCoefficient L b r i - L = (r - L) % b + b * i := by
    dsimp [paddedCoefficient]
    ring
  rw [he]
  simp

private theorem padded_coefficient_quotient (L r : ℤ) {b : ℤ} (hb : 0 < b)
    (i : ℤ) : (paddedCoefficient L b r i - L) / b = i := by
  have hlo := Int.emod_nonneg (r - L) (ne_of_gt hb)
  have hhi := Int.emod_lt_of_pos (r - L) hb
  have he : paddedCoefficient L b r i - L = (r - L) % b + b * i := by
    dsimp [paddedCoefficient]
    ring
  rw [he, Int.add_mul_ediv_left _ _ (ne_of_gt hb)]
  have hz : ((r - L) % b) / b = 0 := Int.ediv_eq_zero_of_lt hlo hhi
  omega

private theorem padded_coefficient_decode (L r c : ℤ) {b : ℤ}
    (hr : (c - L) % b = (r - L) % b) :
    paddedCoefficient L b r ((c - L) / b) = c := by
  have hd := Int.emod_add_mul_ediv (c - L) b
  dsimp [paddedCoefficient]
  rw [← hr]
  omega

/-- Every value in the actual signed interval and residue class has
exactly one accepted padded index. Padding is rejected by the upper
endpoint test; no equal-fiber conclusion is supplied as a premise. -/
def paddedCoefficientEquiv (L U r b : ℤ) (K : ℕ) (hb : 0 < b)
    (hcover : U - L + 1 ≤ b * (K : ℤ)) :
    {i : Fin K // paddedCoefficient L b r (i.val : ℤ) ≤ U} ≃
      {c : ℤ // L ≤ c ∧ c ≤ U ∧ (c - L) % b = (r - L) % b} where
  toFun i := ⟨paddedCoefficient L b r (i.val.val : ℤ),
    padded_coefficient_lower L r hb (Int.natCast_nonneg _),
    i.property, padded_coefficient_residue L b r _⟩
  invFun c := by
    have hq0 : 0 ≤ (c.val - L) / b :=
      Int.ediv_nonneg (sub_nonneg.mpr c.property.1) (le_of_lt hb)
    have hqK : (c.val - L) / b < (K : ℤ) :=
      (Int.ediv_lt_iff_lt_mul hb).mpr (by nlinarith [c.property.2.1])
    have hqnat : (((c.val - L) / b).toNat : ℤ) = (c.val - L) / b :=
      Int.toNat_of_nonneg hq0
    refine ⟨⟨((c.val - L) / b).toNat, by omega⟩, ?_⟩
    change paddedCoefficient L b r ((((c.val - L) / b).toNat : ℕ) : ℤ) ≤ U
    rw [hqnat, padded_coefficient_decode L r c.val c.property.2.2]
    exact c.property.2.1
  left_inv i := by
    apply Subtype.ext
    apply Fin.ext
    change ((paddedCoefficient L b r (i.val.val : ℤ) - L) / b).toNat = i.val.val
    rw [padded_coefficient_quotient L r hb]
    simp
  right_inv c := by
    apply Subtype.ext
    have hq0 : 0 ≤ (c.val - L) / b :=
      Int.ediv_nonneg (sub_nonneg.mpr c.property.1) (le_of_lt hb)
    change paddedCoefficient L b r ((((c.val - L) / b).toNat : ℕ) : ℤ) = c.val
    rw [Int.toNat_of_nonneg hq0]
    exact padded_coefficient_decode L r c.val c.property.2.2

def homogeneousCoefficientTail (a b : ℤ) (c : ℕ → ℤ) (m j : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (m + 1 - j), c (j + i) * a ^ (m - (j + i)) * b ^ i

private theorem homogeneous_coefficient_tail_step (a b : ℤ) (c : ℕ → ℤ)
    (m j : ℕ) (hj : j < m) :
    b * homogeneousCoefficientTail a b c m (j + 1) + c j * a ^ (m - j) =
      homogeneousCoefficientTail a b c m j := by
  have hlen : m + 1 - j = (m - j) + 1 := by omega
  have hnext : m + 1 - (j + 1) = m - j := by omega
  simp only [homogeneousCoefficientTail, hlen, hnext, Finset.sum_range_succ']
  simp only [Nat.add_zero, pow_zero, mul_one]
  rw [Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  have he : j + 1 + i = j + (i + 1) := by omega
  rw [he, pow_succ]
  ring

/-- The actual coefficient suffixes construct integral states, including
both endpoints and every digit equation of the homogeneous evaluation. -/
theorem homogeneous_coefficient_tail_certificate (a b : ℤ) (c : ℕ → ℤ) (m : ℕ) :
    homogeneousCoefficientTail a b c m 0 =
        ∑ j ∈ Finset.range (m + 1), c j * a ^ (m - j) * b ^ j ∧
      homogeneousCoefficientTail a b c m m = c m ∧
      ∀ j < m,
        b * homogeneousCoefficientTail a b c m (j + 1) + c j * a ^ (m - j) =
          homogeneousCoefficientTail a b c m j := by
  refine ⟨?_, ?_, ?_⟩
  · simp [homogeneousCoefficientTail]
  · simp [homogeneousCoefficientTail]
  · exact fun j hj => homogeneous_coefficient_tail_step a b c m j hj

private theorem homogeneous_coefficient_telescope (a b : ℤ) (c z : ℕ → ℤ)
    (m n : ℕ) (hstep : ∀ j < n, b * z (j + 1) + c j * a ^ (m - j) = z j) :
    (∑ j ∈ Finset.range n, c j * a ^ (m - j) * b ^ j) + b ^ n * z n = z 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hp := ih (fun j hj => hstep j (Nat.lt_trans hj (Nat.lt_succ_self n)))
    have hn := hstep n (Nat.lt_succ_self n)
    rw [Finset.sum_range_succ, pow_succ]
    calc
      _ = (∑ j ∈ Finset.range n, c j * a ^ (m - j) * b ^ j) +
          b ^ n * (b * z (n + 1) + c n * a ^ (m - n)) := by ring
      _ = _ := by rw [hn, hp]

/-- Accepted integer digit steps and the forced final coefficient give
the literal polynomial value, rather than a modular value certificate. -/
theorem homogeneous_coefficient_reconstruction (a b : ℤ) (c z : ℕ → ℤ) (m : ℕ)
    (hstep : ∀ j < m, b * z (j + 1) + c j * a ^ (m - j) = z j)
    (hlast : c m = z m) :
    (∑ j ∈ Finset.range (m + 1), c j * a ^ (m - j) * b ^ j) = z 0 := by
  have ht := homogeneous_coefficient_telescope a b c z m m hstep
  rw [Finset.sum_range_succ]
  simpa only [Nat.sub_self, pow_zero, mul_one, one_mul, hlast, mul_comm (z m)] using ht

/-- For fixed coefficients and initial target, the integer states are
unique; the literal padded encodings then also force every draw index.
The residue selector may depend on the stage and its current state. -/
theorem padded_coefficient_path_unique (a b : ℤ) (hb : b ≠ 0)
    (c z z' L i i' : ℕ → ℤ) (residue : ℕ → ℤ → ℤ) (m : ℕ)
    (hzero : z 0 = z' 0)
    (hstep : ∀ j < m, b * z (j + 1) + c j * a ^ (m - j) = z j)
    (hstep' : ∀ j < m, b * z' (j + 1) + c j * a ^ (m - j) = z' j)
    (hcode : ∀ j < m, c j = paddedCoefficient (L j) b (residue j (z j)) (i j))
    (hcode' : ∀ j < m, c j = paddedCoefficient (L j) b (residue j (z' j)) (i' j)) :
    (∀ j ≤ m, z j = z' j) ∧ ∀ j < m, i j = i' j := by
  have hz : ∀ j ≤ m, z j = z' j := by
    intro j
    induction j with
    | zero => exact fun _ => hzero
    | succ j ih =>
      intro hj
      have hjm : j < m := by omega
      have hp := ih (by omega)
      have h1 := hstep j hjm
      have h2 := hstep' j hjm
      apply mul_left_cancel₀ hb
      nlinarith [h1, h2, hp]
  refine ⟨hz, ?_⟩
  intro j hj
  have h1 := hcode j hj
  have h2 := hcode' j hj
  rw [hz j (le_of_lt hj)] at h1
  dsimp [paddedCoefficient] at h1 h2
  apply mul_left_cancel₀ hb
  nlinarith [h1, h2]

#print axioms paddedCoefficientEquiv
#print axioms homogeneous_coefficient_tail_certificate
#print axioms homogeneous_coefficient_reconstruction
#print axioms padded_coefficient_path_unique

end SemiprimeDiscussion
