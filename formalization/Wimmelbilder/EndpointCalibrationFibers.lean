import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-! Actual finite fibers of the endpoint calibration map.
The literal quartic has leading coefficient four in odd characteristic.
Its t-fibers have at most four elements. The actual good-parameter set
therefore has at most four times as many elements as its image. Deleted
parameter counts, CRT, sampling laws and acquisition costs are ordinary. -/

noncomputable def endpointCalibrationPolynomial
    {F : Type*} [Field F] (r : F) : F[X] :=
  (C 2 * X ^ 2 + C 2 * X + 1) ^ 2 - C r

/-- The literal quartic is nonzero and has degree four and leading
coefficient four; no degree or nonzero premise is supplied. -/
theorem endpoint_calibration_polynomial_bounds
    {F : Type*} [Field F] (r : F) (htwo : (2 : F) ≠ 0) :
    endpointCalibrationPolynomial r ≠ 0 ∧
      (endpointCalibrationPolynomial r).natDegree = 4 ∧
      (endpointCalibrationPolynomial r).leadingCoeff = 4 := by
  have hexpand : endpointCalibrationPolynomial r =
      C 4 * X ^ 4 + C 8 * X ^ 3 + C 8 * X ^ 2 + C 4 * X + C (1 - r) := by
    unfold endpointCalibrationPolynomial
    simp only [map_sub, map_one, map_ofNat]
    ring
  have hcoeff : (endpointCalibrationPolynomial r).coeff 4 = 4 := by
    rw [hexpand]
    simp [coeff_one]
  have hfour : (4 : F) ≠ 0 := by
    rw [show (4 : F) = 2 * 2 by ring]
    exact mul_ne_zero htwo htwo
  have hterm2 : (C (2 : F) * X ^ 2).natDegree ≤ 2 :=
    (natDegree_C_mul_le _ _).trans (natDegree_X_pow_le 2)
  have hterm1 : (C (2 : F) * X).natDegree ≤ 2 :=
    (natDegree_C_mul_le _ _).trans (by simp)
  have hone : (1 : F[X]).natDegree ≤ 2 := by
    rw [natDegree_one]
    exact Nat.zero_le 2
  have hbase : (C (2 : F) * X ^ 2 + C 2 * X + 1).natDegree ≤ 2 := by
    simpa only [max_self] using
      natDegree_add_le_of_le (natDegree_add_le_of_le hterm2 hterm1) hone
  have hle : (endpointCalibrationPolynomial r).natDegree ≤ 4 := by
    unfold endpointCalibrationPolynomial
    have hpow : ((C (2 : F) * X ^ 2 + C 2 * X + 1) ^ 2).natDegree ≤ 4 := by
      simpa using natDegree_pow_le_of_le 2 hbase
    have hconst : (C r).natDegree ≤ 4 := by simp
    simpa only [max_self] using natDegree_sub_le_of_le hpow hconst
  have hdegree : (endpointCalibrationPolynomial r).natDegree = 4 :=
    natDegree_eq_of_le_of_coeff_ne_zero hle (hcoeff ▸ hfour)
  refine ⟨?_, hdegree, ?_⟩
  · intro hz
    have hc := congrArg (fun p : F[X] => p.coeff 4) hz
    exact hfour (by simpa only [hcoeff, coeff_zero] using hc)
  · simpa only [leadingCoeff, hdegree] using hcoeff

noncomputable def endpointCalibrationRoots
    {F : Type*} [Field F] [Fintype F] (r : F) : Finset F := by
  classical
  exact Finset.univ.filter fun t => (2 * t ^ 2 + 2 * t + 1) ^ 2 = r

/-- At most four actual t-values give any prescribed calibration image. -/
theorem endpoint_calibration_roots_card
    {F : Type*} [Field F] [Fintype F] (r : F) (htwo : (2 : F) ≠ 0) :
    (endpointCalibrationRoots r).card ≤ 4 := by
  classical
  have hp := endpoint_calibration_polynomial_bounds r htwo
  have hs : (endpointCalibrationRoots r).val ⊆
      (endpointCalibrationPolynomial r).roots := by
    intro t ht
    apply (mem_roots hp.1).mpr
    change (endpointCalibrationPolynomial r).eval t = 0
    have h := (Finset.mem_filter.mp ht).2
    simpa only [endpointCalibrationPolynomial, eval_sub, eval_pow, eval_add,
      eval_mul, eval_C, eval_X, eval_one, sub_eq_zero] using h
  exact (card_le_degree_of_subset_roots hs).trans_eq hp.2.1

noncomputable def endpointCalibrationGoodParameters
    {F : Type*} [Field F] [Fintype F] : Finset F := by
  classical
  exact Finset.univ.filter fun t =>
    t * (2 * t ^ 2 + 2 * t + 1) * ((2 * t ^ 2 + 2 * t + 1) ^ 2 + 2) ≠ 0

noncomputable def endpointCalibrationImage
    {F : Type*} [Field F] [Fintype F] : Finset F := by
  classical
  exact (endpointCalibrationGoodParameters (F := F)).image
    fun t => (2 * t ^ 2 + 2 * t + 1) ^ 2

/-- The literal good-parameter set has at most four times the cardinality
of its actual square-image set. The four-fiber bound is proved above,
not supplied as a capacity assumption. -/
theorem endpoint_calibration_image_card
    {F : Type*} [Field F] [Fintype F] (htwo : (2 : F) ≠ 0) :
    (endpointCalibrationGoodParameters (F := F)).card ≤
      4 * (endpointCalibrationImage (F := F)).card := by
  classical
  have hsubset : endpointCalibrationGoodParameters (F := F) ⊆
      (endpointCalibrationImage (F := F)).biUnion endpointCalibrationRoots := by
    intro t ht
    apply Finset.mem_biUnion.mpr
    refine ⟨(2 * t ^ 2 + 2 * t + 1) ^ 2, ?_, ?_⟩
    · exact Finset.mem_image.mpr ⟨t, ht, rfl⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩
  calc
    (endpointCalibrationGoodParameters (F := F)).card ≤
        ((endpointCalibrationImage (F := F)).biUnion endpointCalibrationRoots).card :=
      Finset.card_le_card hsubset
    _ ≤ ∑ r ∈ endpointCalibrationImage (F := F),
        (endpointCalibrationRoots r).card :=
      Finset.card_biUnion_le
    _ ≤ ∑ _r ∈ endpointCalibrationImage (F := F), 4 := by
      apply Finset.sum_le_sum
      intro r hr
      exact endpoint_calibration_roots_card r htwo
    _ = 4 * (endpointCalibrationImage (F := F)).card := by simp [Nat.mul_comm]

#print axioms endpoint_calibration_polynomial_bounds
#print axioms endpoint_calibration_roots_card
#print axioms endpoint_calibration_image_card

end SemiprimeDiscussion
