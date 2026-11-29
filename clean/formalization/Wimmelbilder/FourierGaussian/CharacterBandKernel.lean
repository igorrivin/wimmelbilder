import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
open Polynomial
set_option autoImplicit false

/-! The actual finite reciprocal kernel and its polynomial acquisition.
No analytic error estimate, lattice generating function, or complexity
statement is assumed or formalized here. -/

def characterBandRatio {K : Type*} [Field K] (z₀ z : K) : K :=
  (z - z₀) / (1 - z₀)

def characterBandKernel {K : Type*} [Field K] (J : ℕ) (z₀ z : K) : K :=
  (1 - z₀)⁻¹ * ∑ k ∈ Finset.range (J + 1), (characterBandRatio z₀ z) ^ k

theorem character_band_kernel_zero {K : Type*} [Field K] (z₀ z : K) :
    characterBandKernel 0 z₀ z = (1 - z₀)⁻¹ := by
  simp [characterBandKernel]

/-- Actual Horner dataflow for the finite kernel, without an infinite series. -/
theorem character_band_kernel_horner {K : Type*} [Field K]
    (J : ℕ) (z₀ z : K) :
    characterBandKernel (J + 1) z₀ z =
      (1 - z₀)⁻¹ * (1 + (z - z₀) * characterBandKernel J z₀ z) := by
  simp only [characterBandKernel, geom_sum_succ]
  simp only [characterBandRatio, div_eq_mul_inv]
  ring

/-- Multiplication by the desired denominator leaves one explicit power residual. -/
theorem character_band_kernel_telescope {K : Type*} [Field K]
    (J : ℕ) (z₀ z : K) (hz₀ : z₀ ≠ 1) :
    (1 - z) * characterBandKernel J z₀ z =
      1 - (characterBandRatio z₀ z) ^ (J + 1) := by
  have hα : 1 - z₀ ≠ 0 := sub_ne_zero.mpr (Ne.symm hz₀)
  have hf : 1 - z = (1 - z₀) * (1 - characterBandRatio z₀ z) := by
    unfold characterBandRatio
    field_simp
    ring
  rw [hf, characterBandKernel]
  calc
    _ = ((1 - z₀) * (1 - z₀)⁻¹) *
        ((∑ k ∈ Finset.range (J + 1), characterBandRatio z₀ z ^ k) *
          (1 - characterBandRatio z₀ z)) := by ring
    _ = 1 - characterBandRatio z₀ z ^ (J + 1) := by
      rw [mul_inv_cancel₀ hα, one_mul, geom_sum_mul_neg]

/-- Exact error, with both forbidden denominator values explicitly excluded. -/
theorem character_band_kernel_residual {K : Type*} [Field K]
    (J : ℕ) (z₀ z : K) (hz₀ : z₀ ≠ 1) (hz : z ≠ 1) :
    characterBandKernel J z₀ z - (1 - z)⁻¹ =
      -(characterBandRatio z₀ z) ^ (J + 1) / (1 - z) := by
  have hα : 1 - z ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  apply (eq_div_iff hα).mpr
  rw [sub_mul, inv_mul_cancel₀ hα,
    mul_comm (characterBandKernel J z₀ z) (1 - z),
    character_band_kernel_telescope J z₀ z hz₀]
  ring

/-- An actual polynomial built by Horner updates, not a supplied coefficient list. -/
noncomputable def characterBandPolynomial {K : Type*} [Field K] (z₀ : K) : ℕ → K[X]
  | 0 => C ((1 - z₀)⁻¹)
  | J + 1 => C ((1 - z₀)⁻¹) *
      (1 + (X - C z₀) * characterBandPolynomial z₀ J)

theorem character_band_polynomial_eval {K : Type*} [Field K]
    (J : ℕ) (z₀ z : K) :
    (characterBandPolynomial z₀ J).eval z = characterBandKernel J z₀ z := by
  induction J with
  | zero => simp [characterBandPolynomial, character_band_kernel_zero]
  | succ J ih =>
    simp [characterBandPolynomial, ih, character_band_kernel_horner]

theorem character_band_polynomial_degree {K : Type*} [Field K]
    (J : ℕ) (z₀ : K) : (characterBandPolynomial z₀ J).natDegree ≤ J := by
  induction J with
  | zero => simp [characterBandPolynomial]
  | succ J ih =>
    rw [characterBandPolynomial]
    apply le_trans natDegree_mul_le
    simp only [natDegree_C, zero_add]
    apply le_trans (natDegree_add_le _ _)
    simp only [natDegree_one]
    apply max_le (Nat.zero_le _)
    apply le_trans natDegree_mul_le
    rw [natDegree_X_sub_C]
    omega

/-- Summing the kernel is exactly a finite linear combination of power sums.
All labels and their weights are kept; no independence is asserted. -/
theorem character_band_weighted_power_sums {K I : Type*} [Field K] [Fintype I]
    (J : ℕ) (z₀ : K) (z w : I → K) :
    (∑ i : I, w i * characterBandKernel J z₀ (z i)) =
      (characterBandPolynomial z₀ J).sum
        (fun k a => a * ∑ i : I, w i * z i ^ k) := by
  classical
  simp_rw [← character_band_polynomial_eval, Polynomial.eval_eq_sum,
    Polynomial.sum_def, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro k _
  apply Finset.sum_congr rfl
  intro i _
  ring

#print axioms character_band_kernel_zero
#print axioms character_band_kernel_horner
#print axioms character_band_kernel_telescope
#print axioms character_band_kernel_residual
#print axioms character_band_polynomial_eval
#print axioms character_band_polynomial_degree
#print axioms character_band_weighted_power_sums

end SemiprimeDiscussion
