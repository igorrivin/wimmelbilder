import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual finite importance samples. The ordered-field formulation covers
real-valued Fourier readouts without importing analytic Fourier machinery.
No lower bound on an arithmetic coefficient or algorithmic cost is assumed. -/

section
variable {I K : Type*} [Fintype I] [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def fourierUniformMean (X : I → K) : K :=
  (∑ i : I, X i) / (Fintype.card I : K)

def fourierImportanceSample (q X : I → K) (i : I) : K :=
  X i / ((Fintype.card I : K) * q i)

/-- The actual normalized sample has the desired uniform mean. -/
theorem fourier_importance_mean (q X : I → K)
    (hI : 0 < Fintype.card I) (hq : ∀ i : I, 0 < q i) :
    (∑ i : I, q i * fourierImportanceSample q X i) = fourierUniformMean X := by
  have hm : (Fintype.card I : K) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr hI)
  have hi (i : I) : q i * fourierImportanceSample q X i =
      X i / (Fintype.card I : K) := by
    unfold fourierImportanceSample
    field_simp [hm, ne_of_gt (hq i)]
  simp_rw [hi]
  simp only [fourierUniformMean, div_eq_mul_inv, Finset.sum_mul]

/-- Expand the actual second moment, retaining its importance denominators. -/
theorem fourier_importance_second_moment (q X : I → K)
    (hI : 0 < Fintype.card I) (hq : ∀ i : I, 0 < q i) :
    (∑ i : I, q i * (fourierImportanceSample q X i) ^ 2) =
      (∑ i : I, X i ^ 2 / q i) / (Fintype.card I : K) ^ 2 := by
  have hm : (Fintype.card I : K) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr hI)
  have hi (i : I) : q i * (fourierImportanceSample q X i) ^ 2 =
      (X i ^ 2 / q i) / (Fintype.card I : K) ^ 2 := by
    unfold fourierImportanceSample
    field_simp [hm, ne_of_gt (hq i)]
  simp_rw [hi]
  simp only [div_eq_mul_inv, Finset.sum_mul]

/-- Finite Cauchy gives the uniform L1 squared lower bound for every positive proposal. -/
theorem fourier_importance_second_moment_lower (q X : I → K)
    (hI : 0 < Fintype.card I) (hq : ∀ i : I, 0 < q i)
    (hs : ∑ i : I, q i = 1) :
    ((∑ i : I, |X i|) / (Fintype.card I : K)) ^ 2 ≤
      ∑ i : I, q i * (fourierImportanceSample q X i) ^ 2 := by
  have hc : (∑ i : I, |X i|) ^ 2 ≤ ∑ i : I, X i ^ 2 / q i := by
    simpa only [hs, div_one, sq_abs] using
      (Finset.sq_sum_div_le_sum_sq_div Finset.univ (fun i : I => |X i|)
        (g := q) (fun i _ => hq i))
  rw [fourier_importance_second_moment q X hI hq, div_pow]
  exact div_le_div_of_nonneg_right hc (sq_nonneg _)

/-- The centered second moment is derived from the actual sample mean. -/
theorem fourier_importance_variance_identity (q X : I → K)
    (hI : 0 < Fintype.card I) (hq : ∀ i : I, 0 < q i)
    (hs : ∑ i : I, q i = 1) :
    (∑ i : I, q i * (fourierImportanceSample q X i - fourierUniformMean X) ^ 2) =
      (∑ i : I, q i * (fourierImportanceSample q X i) ^ 2) -
        (fourierUniformMean X) ^ 2 := by
  have hi (i : I) :
      q i * (fourierImportanceSample q X i - fourierUniformMean X) ^ 2 =
      q i * (fourierImportanceSample q X i) ^ 2 -
        2 * fourierUniformMean X * (q i * fourierImportanceSample q X i) +
        (fourierUniformMean X) ^ 2 * q i := by ring
  simp_rw [hi]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum, fourier_importance_mean q X hI hq, hs]
  ring

/-- The variance lower bound applies to this explicit unbiased estimator class. -/
theorem fourier_importance_variance_lower (q X : I → K)
    (hI : 0 < Fintype.card I) (hq : ∀ i : I, 0 < q i)
    (hs : ∑ i : I, q i = 1) :
    ((∑ i : I, |X i|) / (Fintype.card I : K)) ^ 2 -
        (fourierUniformMean X) ^ 2 ≤
      ∑ i : I, q i * (fourierImportanceSample q X i - fourierUniformMean X) ^ 2 := by
  rw [fourier_importance_variance_identity q X hI hq hs]
  exact sub_le_sub_right (fourier_importance_second_moment_lower q X hI hq hs) _

end

#print axioms fourier_importance_mean
#print axioms fourier_importance_second_moment
#print axioms fourier_importance_second_moment_lower
#print axioms fourier_importance_variance_identity
#print axioms fourier_importance_variance_lower

end SemiprimeDiscussion
