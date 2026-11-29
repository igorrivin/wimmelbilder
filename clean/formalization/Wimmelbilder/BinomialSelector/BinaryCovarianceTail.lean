import Wimmelbilder.BinomialSelector.ProgressionPrefixBlocks
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Support
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Retained coefficient sums of an actual squared polynomial, including
the linked cross term. The boundary coefficient is never inverted. -/

def coefficientPrefixSum {R : Type*} [Semiring R] (n : ℕ) (P : R[X]) : R :=
  ∑ k ∈ Finset.range n, P.coeff k

private theorem coefficientPrefixSum_add {R : Type*} [Semiring R]
    (n : ℕ) (P Q : R[X]) :
    coefficientPrefixSum n (P + Q) = coefficientPrefixSum n P + coefficientPrefixSum n Q := by
  simp [coefficientPrefixSum, Finset.sum_add_distrib]

private theorem coefficientPrefixSum_C_mul {R : Type*} [Semiring R]
    (n : ℕ) (c : R) (P : R[X]) :
    coefficientPrefixSum n (C c * P) = c * coefficientPrefixSum n P := by
  simp [coefficientPrefixSum, Finset.mul_sum]

private theorem coefficientPrefixSum_sub {R : Type*} [Ring R]
    (n : ℕ) (P Q : R[X]) :
    coefficientPrefixSum n (P - Q) = coefficientPrefixSum n P - coefficientPrefixSum n Q := by
  simp [coefficientPrefixSum, Finset.sum_sub_distrib]

theorem coefficientPrefixSum_shift {R : Type*} [Semiring R]
    (P : R[X]) (n k : ℕ) :
    coefficientPrefixSum (n + k) (X ^ n * P) = coefficientPrefixSum k P := by
  unfold coefficientPrefixSum
  rw [Finset.sum_range_add]
  have hz : (∑ i ∈ Finset.range n, (X ^ n * P).coeff i) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    rw [Polynomial.coeff_X_pow_mul']
    simp [Nat.not_le_of_gt (Finset.mem_range.mp hi)]
  rw [hz, zero_add]
  apply Finset.sum_congr rfl
  intro i _
  simpa [Nat.add_comm] using Polynomial.coeff_X_pow_mul P n i

private theorem coefficientPrefixSum_eval_one {R : Type*} [Semiring R]
    (P : R[X]) {n : ℕ} (hn : P.natDegree < n) :
    coefficientPrefixSum n P = P.eval 1 := by
  have h := congrArg (fun Q : R[X] => Q.eval 1) (P.as_sum_range' n hn)
  simpa [coefficientPrefixSum, Polynomial.eval_finsetSum] using h.symm

noncomputable def binaryCovarianceMultiplier {R : Type*} [Ring R] (b : Bool) : R[X] :=
  if b then 1 - 2 * X else 1

private theorem binaryCovarianceMultiplier_degree {R : Type*} [CommRing R]
    (b : Bool) : (binaryCovarianceMultiplier (R := R) b).natDegree ≤ 1 := by
  cases b
  · simp [binaryCovarianceMultiplier]
  · unfold binaryCovarianceMultiplier
    simp only [ite_true]
    apply (Polynomial.natDegree_sub_le _ _).trans
    apply max_le
    · simp
    · apply Polynomial.natDegree_mul_le.trans
      simpa using (Polynomial.natDegree_X_le (R := R))

theorem binaryCovariance_retained_tail {R : Type*} [CommRing R]
    (b : Bool) (U V : R[X]) (c : R) (m : ℕ) (hU : U.natDegree < m) :
    coefficientPrefixSum (2 * m)
      (binaryCovarianceMultiplier b * (U + C c * X ^ m * V) ^ 2) =
      (-1 : R) ^ b.toNat * (U.eval 1) ^ 2 +
        2 * c * coefficientPrefixSum m (binaryCovarianceMultiplier b * U * V) := by
  let h : R[X] := binaryCovarianceMultiplier b
  have hexpand : h * (U + C c * X ^ m * V) ^ 2 =
      h * U ^ 2 + C (2 * c) * (X ^ m * (h * U * V)) +
        X ^ (2 * m) * (C (c ^ 2) * h * V ^ 2) := by
    rw [show 2 * m = m + m by omega, pow_add]
    simp only [map_mul, map_pow, map_ofNat]
    ring
  have hdeg : (h * U ^ 2).natDegree < 2 * m := by
    have hm := binaryCovarianceMultiplier_degree (R := R) b
    have hp : (U ^ 2).natDegree ≤ 2 * U.natDegree := Polynomial.natDegree_pow_le
    have hx : (h * U ^ 2).natDegree ≤ h.natDegree + (U ^ 2).natDegree :=
      Polynomial.natDegree_mul_le
    change h.natDegree ≤ 1 at hm
    omega
  change coefficientPrefixSum (2 * m) (h * (U + C c * X ^ m * V) ^ 2) = _
  rw [hexpand, coefficientPrefixSum_add, coefficientPrefixSum_add,
    coefficientPrefixSum_C_mul, coefficientPrefixSum_eval_one _ hdeg]
  have hcross := coefficientPrefixSum_shift (h * U * V) m m
  have htail := coefficientPrefixSum_shift (C (c ^ 2) * h * V ^ 2) (2 * m) 0
  rw [show m + m = 2 * m by omega] at hcross
  simp only [Nat.add_zero, coefficientPrefixSum, Finset.range_zero, Finset.sum_empty] at htail
  change coefficientPrefixSum (2 * m)
    (X ^ (2 * m) * (C (c ^ 2) * h * V ^ 2)) = 0 at htail
  rw [hcross, htail, add_zero]
  have heval : h.eval 1 = (-1 : R) ^ b.toNat := by
    cases b
    · simp [h, binaryCovarianceMultiplier]
    · simp [h, binaryCovarianceMultiplier]; ring
  simp [Polynomial.eval_mul, Polynomial.eval_pow, heval, h]

theorem binaryCovariance_zero_boundary {R : Type*} [CommRing R]
    (b : Bool) (U V : R[X]) (c : R) (m : ℕ) (hU : U.natDegree < m)
    (hc : c = 0) :
    coefficientPrefixSum (2 * m)
      (binaryCovarianceMultiplier b * (U + C c * X ^ m * V) ^ 2) =
      (-1 : R) ^ b.toNat * (U.eval 1) ^ 2 := by
  rw [binaryCovariance_retained_tail b U V c m hU, hc]
  simp

theorem binaryCovariance_paired_tail {R : Type*} [CommRing R]
    (U V : R[X]) {m : ℕ} (hm : 0 < m) :
    coefficientPrefixSum m (binaryCovarianceMultiplier false * U * V) +
      coefficientPrefixSum m (binaryCovarianceMultiplier true * U * V) =
        2 * (U * V).coeff (m - 1) := by
  have hshift : coefficientPrefixSum m (X * (U * V)) =
      coefficientPrefixSum (m - 1) (U * V) := by
    have h := coefficientPrefixSum_shift (U * V) 1 (m - 1)
    simpa [show 1 + (m - 1) = m by omega] using h
  have hlast : coefficientPrefixSum m (U * V) =
      coefficientPrefixSum (m - 1) (U * V) + (U * V).coeff (m - 1) := by
    rw [show m = (m - 1) + 1 by omega]
    simp [coefficientPrefixSum, Finset.sum_range_succ]
  have he : (1 - 2 * X) * U * V = U * V - C 2 * (X * (U * V)) := by
    simp only [map_ofNat]
    ring
  simp only [binaryCovarianceMultiplier, Bool.false_eq_true, ite_false, ite_true, one_mul]
  rw [he, coefficientPrefixSum_sub, coefficientPrefixSum_C_mul, hshift, hlast]
  ring

noncomputable def progressionSeriesCoefficient {F : Type*} [Field F]
    (a : F) (k : ℕ) : F :=
  2 ^ k * progressionPrefix a 1 k / progressionPrefix 1 1 k

noncomputable def progressionTailCoefficient {F : Type*} [Field F]
    (a : F) (m j : ℕ) : F :=
  2 ^ j * progressionPrefix (a + (m : F)) 1 j /
    progressionPrefix (1 + (m : F)) 1 j

theorem progressionSeriesCoefficient_split {F : Type*} [Field F]
    (a : F) (m j : ℕ) :
    progressionSeriesCoefficient a (m + j) =
      progressionSeriesCoefficient a m * progressionTailCoefficient a m j := by
  unfold progressionSeriesCoefficient progressionTailCoefficient
  rw [progressionPrefix_split, progressionPrefix_split, pow_add]
  simp only [one_mul, div_eq_mul_inv, mul_inv_rev]
  ring

noncomputable def finiteProgressionSeries {F : Type*} [Field F]
    (a : F) (n : ℕ) : F[X] :=
  ∑ k ∈ Finset.range n, C (progressionSeriesCoefficient a k) * X ^ k

noncomputable def finiteProgressionTail {F : Type*} [Field F]
    (a : F) (m n : ℕ) : F[X] :=
  ∑ k ∈ Finset.range n, C (progressionTailCoefficient a m k) * X ^ k

theorem finiteProgressionSeries_split {F : Type*} [Field F]
    (a : F) (m n : ℕ) :
    finiteProgressionSeries a (m + n) = finiteProgressionSeries a m +
      C (progressionSeriesCoefficient a m) * X ^ m * finiteProgressionTail a m n := by
  unfold finiteProgressionSeries finiteProgressionTail
  rw [Finset.sum_range_add, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  rw [progressionSeriesCoefficient_split, map_mul, pow_add]
  ring

private theorem finiteProgressionSeries_degree {F : Type*} [Field F]
    (a : F) {m : ℕ} (hm : 0 < m) :
    (finiteProgressionSeries a m).natDegree < m := by
  have hb (s : Finset ℕ) (hs : s ⊆ Finset.range m) :
      (∑ k ∈ s, C (progressionSeriesCoefficient a k) * X ^ k).natDegree ≤ m - 1 := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert k s hk ih =>
      rw [Finset.sum_insert hk]
      apply (Polynomial.natDegree_add_le _ _).trans
      apply max_le
      · apply Polynomial.natDegree_mul_le.trans
        have hklt := Finset.mem_range.mp (hs (Finset.mem_insert_self _ _))
        simp only [Polynomial.natDegree_C, zero_add, Polynomial.natDegree_X_pow]
        omega
      · exact ih (fun j hj => hs (Finset.mem_insert_of_mem hj))
  have h := hb (Finset.range m) (Finset.Subset.refl _)
  unfold finiteProgressionSeries
  omega

theorem finiteProgressionSeries_retained_tail {F : Type*} [Field F]
    (a : F) (b : Bool) {m : ℕ} (hm : 0 < m) :
    coefficientPrefixSum (2 * m)
      (binaryCovarianceMultiplier b * (finiteProgressionSeries a (2 * m)) ^ 2) =
      (-1 : F) ^ b.toNat * ((finiteProgressionSeries a m).eval 1) ^ 2 +
        2 * progressionSeriesCoefficient a m * coefficientPrefixSum m
          (binaryCovarianceMultiplier b * finiteProgressionSeries a m *
            finiteProgressionTail a m m) := by
  rw [show 2 * m = m + m by omega, finiteProgressionSeries_split]
  rw [show m + m = 2 * m by omega]
  exact binaryCovariance_retained_tail b _ _ _ m (finiteProgressionSeries_degree a hm)

#print axioms coefficientPrefixSum_shift
#print axioms binaryCovariance_retained_tail
#print axioms binaryCovariance_zero_boundary
#print axioms binaryCovariance_paired_tail
#print axioms progressionSeriesCoefficient_split
#print axioms finiteProgressionSeries_split
#print axioms finiteProgressionSeries_retained_tail

end SemiprimeDiscussion
