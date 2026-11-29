import Wimmelbilder.BinomialSelector.BinaryCovarianceTail
import Mathlib.Algebra.Polynomial.Derivative

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! The shared tail's recurrence is derived from its actual finite
progression polynomials. No boundary coefficient is inverted. -/

private theorem progression_ratio_step {F : Type*} [Field F]
    (a r : F) (k : ℕ) (hk : r + (k : F) ≠ 0) :
    (r + (k : F)) *
        (2 ^ (k + 1) * progressionPrefix a 1 (k + 1) /
          progressionPrefix r 1 (k + 1)) =
      2 * (a + (k : F)) *
        (2 ^ k * progressionPrefix a 1 k / progressionPrefix r 1 k) := by
  have hstep (x : F) : progressionPrefix x 1 (k + 1) =
      progressionPrefix x 1 k * (x + (k : F)) := by
    simp [progressionPrefix, Finset.prod_range_succ]
  rw [hstep, hstep, pow_succ]
  simp only [div_eq_mul_inv, mul_inv_rev]
  calc
    (r + (k : F)) *
        (2 ^ k * 2 * (progressionPrefix a 1 k * (a + (k : F))) *
          ((r + (k : F))⁻¹ * (progressionPrefix r 1 k)⁻¹)) =
      ((r + (k : F)) * (r + (k : F))⁻¹) *
        (2 * (a + (k : F)) * (2 ^ k * progressionPrefix a 1 k *
          (progressionPrefix r 1 k)⁻¹)) := by ring
    _ = _ := by rw [mul_inv_cancel₀ hk, one_mul]

theorem progressionSeriesCoefficient_step {F : Type*} [Field F]
    (a : F) (k : ℕ) (hk : ((k + 1 : ℕ) : F) ≠ 0) :
    ((k + 1 : ℕ) : F) * progressionSeriesCoefficient a (k + 1) =
      2 * (a + (k : F)) * progressionSeriesCoefficient a k := by
  unfold progressionSeriesCoefficient
  convert progression_ratio_step a 1 k (by simpa [Nat.cast_add, add_comm] using hk) using 1
  push_cast
  ring

theorem progressionTailCoefficient_step {F : Type*} [Field F]
    (a : F) (m k : ℕ) (hk : ((m + k + 1 : ℕ) : F) ≠ 0) :
    ((m + k + 1 : ℕ) : F) * progressionTailCoefficient a m (k + 1) =
      2 * (a + (m : F) + (k : F)) * progressionTailCoefficient a m k := by
  unfold progressionTailCoefficient
  convert progression_ratio_step (a + (m : F)) (1 + (m : F)) k
    (by simpa [Nat.cast_add, add_assoc, add_comm, add_left_comm] using hk) using 1
  push_cast
  ring

private theorem finiteProgressionSeries_coeff {F : Type*} [Field F]
    (a : F) (n k : ℕ) :
    (finiteProgressionSeries a n).coeff k =
      if k < n then progressionSeriesCoefficient a k else 0 := by
  simp [finiteProgressionSeries, Polynomial.finsetSum_coeff]

private theorem finiteProgressionTail_coeff {F : Type*} [Field F]
    (a : F) (m n k : ℕ) :
    (finiteProgressionTail a m n).coeff k =
      if k < n then progressionTailCoefficient a m k else 0 := by
  simp [finiteProgressionTail, Polynomial.finsetSum_coeff]

noncomputable def sharedTailOperator {F : Type*} [Field F]
    (r s : F) (P : F[X]) : F[X] :=
  X * ((1 - 2 * X) * P.derivative) + (C r - C (2 * s) * X) * P

private theorem euler_coeff {F : Type*} [Field F] (P : F[X]) (k : ℕ) :
    (X * P.derivative).coeff k = (k : F) * P.coeff k := by
  cases k with
  | zero => simp
  | succ k =>
    rw [Polynomial.coeff_X_mul, Polynomial.coeff_derivative]
    push_cast
    ring

private theorem sharedTailOperator_zero {F : Type*} [Field F]
    (r s : F) (P : F[X]) : (sharedTailOperator r s P).coeff 0 = r * P.coeff 0 := by
  simp [sharedTailOperator]

private theorem sharedTailOperator_succ {F : Type*} [Field F]
    (r s : F) (P : F[X]) (k : ℕ) :
    (sharedTailOperator r s P).coeff (k + 1) =
      (r + ((k + 1 : ℕ) : F)) * P.coeff (k + 1) -
        2 * (s + (k : F)) * P.coeff k := by
  have he : sharedTailOperator r s P =
      X * P.derivative - C 2 * (X * (X * P.derivative)) +
        C r * P - C (2 * s) * (X * P) := by
    simp only [sharedTailOperator, map_ofNat]
    ring
  rw [he]
  simp only [Polynomial.coeff_sub, Polynomial.coeff_add, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_mul, Polynomial.coeff_derivative, euler_coeff]
  push_cast
  ring

private theorem zero_low_mul {F : Type*} [Field F]
    (P Q : F[X]) (m : ℕ) (hP : ∀ i < m, P.coeff i = 0)
    {k : ℕ} (hk : k < m) : (P * Q).coeff k = 0 := by
  rw [Polynomial.coeff_mul]
  apply Finset.sum_eq_zero
  intro ij hij
  have he := Finset.mem_antidiagonal.mp hij
  rw [hP ij.1 (by omega), zero_mul]

noncomputable def sharedTailPolynomial {F : Type*} [Field F]
    (a : F) (m : ℕ) : F[X] :=
  finiteProgressionSeries a m * finiteProgressionTail a m m

theorem sharedTailPolynomial_initial {F : Type*} [Field F]
    (a : F) {m : ℕ} (hm : 0 < m) :
    (sharedTailPolynomial a m).coeff 0 = 1 := by
  simp [sharedTailPolynomial, Polynomial.mul_coeff_zero,
    finiteProgressionSeries_coeff, finiteProgressionTail_coeff, hm,
    progressionSeriesCoefficient, progressionTailCoefficient, progressionPrefix]

theorem sharedTailPolynomial_operator {F : Type*} [Field F]
    (a : F) {m : ℕ} (hm : 0 < m)
    (hden : ∀ j : ℕ, 0 < j → j < 2 * m → (j : F) ≠ 0)
    {k : ℕ} (hk : k < m) :
    (sharedTailOperator (m : F) ((m : F) + 2 * a) (sharedTailPolynomial a m)).coeff k =
      (m : F) * progressionSeriesCoefficient a k := by
  let U := finiteProgressionSeries a m
  let V := finiteProgressionTail a m m
  have hU : ∀ j < m, (sharedTailOperator 0 a U).coeff j = 0 := by
    intro j hj
    cases j with
    | zero => simp [sharedTailOperator_zero]
    | succ j =>
      rw [sharedTailOperator_succ]
      simp only [U, finiteProgressionSeries_coeff, ite_eq_left hj,
        ite_eq_left (show j < m by omega), zero_add]
      exact sub_eq_zero.mpr (progressionSeriesCoefficient_step a j
        (hden (j + 1) (by omega) (by omega)))
  have hV : ∀ j < m, (sharedTailOperator (m : F) ((m : F) + a) V - C (m : F)).coeff j = 0 := by
    intro j hj
    cases j with
    | zero =>
      simp [sharedTailOperator_zero, V, finiteProgressionTail_coeff, hm,
        progressionTailCoefficient, progressionPrefix]
    | succ j =>
      rw [Polynomial.coeff_sub, sharedTailOperator_succ]
      simp only [V, finiteProgressionTail_coeff, ite_eq_left hj,
        ite_eq_left (show j < m by omega), Polynomial.coeff_C, Nat.add_one_ne_zero,
        ite_false, sub_zero]
      have hr := progressionTailCoefficient_step a m j
        (hden (m + j + 1) (by omega) (by omega))
      push_cast at hr ⊢
      convert sub_eq_zero.mpr hr using 1
      ring
  have he : sharedTailOperator (m : F) ((m : F) + 2 * a) (U * V) - C (m : F) * U =
      sharedTailOperator 0 a U * V +
        U * (sharedTailOperator (m : F) ((m : F) + a) V - C (m : F)) := by
    simp only [sharedTailOperator, Polynomial.derivative_mul, map_add, map_mul, map_zero, map_ofNat]
    ring
  have hz : (sharedTailOperator (m : F) ((m : F) + 2 * a) (U * V) - C (m : F) * U).coeff k = 0 := by
    rw [he, Polynomial.coeff_add, zero_low_mul _ _ m hU hk]
    rw [mul_comm U, zero_low_mul _ _ m hV hk, add_zero]
  rw [Polynomial.coeff_sub, Polynomial.coeff_C_mul] at hz
  have hz' := sub_eq_zero.mp hz
  simpa [sharedTailPolynomial, U, V, finiteProgressionSeries_coeff, hk] using hz'

theorem sharedTailPolynomial_step {F : Type*} [Field F]
    (a : F) {m : ℕ} (hm : 0 < m)
    (hden : ∀ j : ℕ, 0 < j → j < 2 * m → (j : F) ≠ 0)
    {k : ℕ} (hk : k + 1 < m) :
    ((m + k + 1 : ℕ) : F) * (sharedTailPolynomial a m).coeff (k + 1) =
      2 * ((m : F) + 2 * a + (k : F)) * (sharedTailPolynomial a m).coeff k +
        (m : F) * progressionSeriesCoefficient a (k + 1) := by
  have h := sharedTailPolynomial_operator a hm hden hk
  rw [sharedTailOperator_succ] at h
  have h' := eq_add_of_sub_eq h
  push_cast at h' ⊢
  convert h' using 1 <;> ring

@[ext] structure SharedTailState (F : Type*) where
  term : F
  coefficient : F
  partialSum : F
  denominator : F

noncomputable def sharedTailScaledState {F : Type*} [Field F]
    (a : F) (m k : ℕ) (E : F) : SharedTailState F where
  term := E * progressionSeriesCoefficient a k
  coefficient := E * (sharedTailPolynomial a m).coeff k
  partialSum := E * coefficientPrefixSum (k + 1) (sharedTailPolynomial a m)
  denominator := E

def sharedTailStateStep {F : Type*} [Field F]
    (a : F) (m k : ℕ) (s : SharedTailState F) : SharedTailState F :=
  let A : F := ((k + 1 : ℕ) : F) * ((m + k + 1 : ℕ) : F)
  let H := 2 * (m : F) * (a + (k : F)) * s.term +
    2 * ((m : F) + 2 * a + (k : F)) * ((k + 1 : ℕ) : F) * s.coefficient
  { term := 2 * (a + (k : F)) * ((m + k + 1 : ℕ) : F) * s.term
    coefficient := H
    partialSum := H + A * s.partialSum
    denominator := A * s.denominator }

theorem sharedTailScaledState_initial {F : Type*} [Field F]
    (a : F) {m : ℕ} (hm : 0 < m) :
    sharedTailScaledState a m 0 1 = ⟨1, 1, 1, 1⟩ := by
  apply SharedTailState.ext <;>
    simp [sharedTailScaledState, sharedTailPolynomial_initial a hm,
      coefficientPrefixSum, progressionSeriesCoefficient, progressionPrefix]

theorem sharedTailScaledState_step {F : Type*} [Field F]
    (a E : F) {m : ℕ} (hm : 0 < m)
    (hden : ∀ j : ℕ, 0 < j → j < 2 * m → (j : F) ≠ 0)
    {k : ℕ} (hk : k + 1 < m) :
    sharedTailStateStep a m k (sharedTailScaledState a m k E) =
      sharedTailScaledState a m (k + 1)
        ((((k + 1 : ℕ) : F) * ((m + k + 1 : ℕ) : F)) * E) := by
  let K : F := ((k + 1 : ℕ) : F)
  let M : F := ((m + k + 1 : ℕ) : F)
  let H := sharedTailPolynomial a m
  have hf : K * progressionSeriesCoefficient a (k + 1) =
      2 * (a + (k : F)) * progressionSeriesCoefficient a k :=
    progressionSeriesCoefficient_step a k (hden (k + 1) (by omega) (by omega))
  have hh := sharedTailPolynomial_step a hm hden hk
  change M * H.coeff (k + 1) = _ at hh
  have hs : K * M * H.coeff (k + 1) =
      2 * (m : F) * (a + (k : F)) * progressionSeriesCoefficient a k +
        2 * ((m : F) + 2 * a + (k : F)) * K * H.coeff k := by
    calc
      K * M * H.coeff (k + 1) = K * (M * H.coeff (k + 1)) := by ring
      _ = K * (2 * ((m : F) + 2 * a + (k : F)) * H.coeff k +
          (m : F) * progressionSeriesCoefficient a (k + 1)) := by rw [hh]
      _ = 2 * ((m : F) + 2 * a + (k : F)) * K * H.coeff k +
          (m : F) * (K * progressionSeriesCoefficient a (k + 1)) := by ring
      _ = _ := by rw [hf]; ring
  have hp : coefficientPrefixSum (k + 1 + 1) H =
      coefficientPrefixSum (k + 1) H + H.coeff (k + 1) := by
    simp [coefficientPrefixSum, Finset.sum_range_succ]
  apply SharedTailState.ext
  · change 2 * (a + (k : F)) * M * (E * progressionSeriesCoefficient a k) =
      K * M * E * progressionSeriesCoefficient a (k + 1)
    calc
      _ = E * M * (2 * (a + (k : F)) * progressionSeriesCoefficient a k) := by ring
      _ = E * M * (K * progressionSeriesCoefficient a (k + 1)) := by rw [hf]
      _ = _ := by ring
  · change 2 * (m : F) * (a + (k : F)) * (E * progressionSeriesCoefficient a k) +
        2 * ((m : F) + 2 * a + (k : F)) * K * (E * H.coeff k) =
      K * M * E * H.coeff (k + 1)
    calc
      _ = E * (2 * (m : F) * (a + (k : F)) * progressionSeriesCoefficient a k +
          2 * ((m : F) + 2 * a + (k : F)) * K * H.coeff k) := by ring
      _ = E * (K * M * H.coeff (k + 1)) := by rw [hs]
      _ = _ := by ring
  · change 2 * (m : F) * (a + (k : F)) * (E * progressionSeriesCoefficient a k) +
        2 * ((m : F) + 2 * a + (k : F)) * K * (E * H.coeff k) +
        K * M * (E * coefficientPrefixSum (k + 1) H) =
      K * M * E * coefficientPrefixSum (k + 1 + 1) H
    rw [hp]
    calc
      _ = E * (2 * (m : F) * (a + (k : F)) * progressionSeriesCoefficient a k +
          2 * ((m : F) + 2 * a + (k : F)) * K * H.coeff k) +
          K * M * E * coefficientPrefixSum (k + 1) H := by ring
      _ = _ := by rw [← hs]; ring
  · rfl

private theorem scaled_divisor_cancel {F : Type*} [Field F]
    (E x : F) (hE : E ≠ 0) : E * x / E = x := by
  rw [div_eq_mul_inv, mul_comm E x, mul_assoc, mul_inv_cancel₀ hE, mul_one]

theorem sharedTailScaledState_readout {F : Type*} [Field F]
    (a E : F) {m : ℕ} (hm : 0 < m) (hE : E ≠ 0) :
    let s := sharedTailScaledState a m (m - 1) E
    s.partialSum / s.denominator = coefficientPrefixSum m (sharedTailPolynomial a m) ∧
      (2 * s.coefficient - s.partialSum) / s.denominator =
        coefficientPrefixSum m (binaryCovarianceMultiplier true *
          finiteProgressionSeries a m * finiteProgressionTail a m m) := by
  have hp : coefficientPrefixSum m (binaryCovarianceMultiplier true *
      finiteProgressionSeries a m * finiteProgressionTail a m m) =
      2 * (sharedTailPolynomial a m).coeff (m - 1) -
        coefficientPrefixSum m (sharedTailPolynomial a m) := by
    have h := binaryCovariance_paired_tail (finiteProgressionSeries a m)
      (finiteProgressionTail a m m) hm
    simp only [binaryCovarianceMultiplier, Bool.false_eq_true, ite_false, ite_true, one_mul] at h
    change coefficientPrefixSum m (sharedTailPolynomial a m) +
      coefficientPrefixSum m (binaryCovarianceMultiplier true *
        finiteProgressionSeries a m * finiteProgressionTail a m m) = _ at h
    calc
      _ = (coefficientPrefixSum m (sharedTailPolynomial a m) +
          coefficientPrefixSum m (binaryCovarianceMultiplier true *
            finiteProgressionSeries a m * finiteProgressionTail a m m)) -
          coefficientPrefixSum m (sharedTailPolynomial a m) := by ring
      _ = _ := by rw [h]; rfl
  dsimp [sharedTailScaledState]
  rw [show m - 1 + 1 = m by omega]
  constructor
  · exact scaled_divisor_cancel E _ hE
  · rw [hp]
    calc
      _ = E * (2 * (sharedTailPolynomial a m).coeff (m - 1) -
          coefficientPrefixSum m (sharedTailPolynomial a m)) / E := by congr 1; ring
      _ = _ := scaled_divisor_cancel E _ hE

#print axioms progressionSeriesCoefficient_step
#print axioms progressionTailCoefficient_step
#print axioms sharedTailPolynomial_initial
#print axioms sharedTailPolynomial_operator
#print axioms sharedTailPolynomial_step
#print axioms sharedTailScaledState_initial
#print axioms sharedTailScaledState_step
#print axioms sharedTailScaledState_readout

end SemiprimeDiscussion
