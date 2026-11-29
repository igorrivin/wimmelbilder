import Wimmelbilder.ReferencePowerGate
import Wimmelbilder.SupportedExponentInterpolation
import Wimmelbilder.GridPolynomialCover

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! The actual pair-rescaling step for a prescribed residue-character
source. All unchanged factors belong to the literal polynomial R.
The proof acquires a nonzero derivative from a finite candidate pool;
CRT, field cardinalities, source laws and ranks remain ordinary. -/

noncomputable def prescribedPairCompletion {K : Type*} [CommRing K]
    (R : K[X]) (a b : K) : K[X] :=
  C 2 + R * supportedQuadratic a * supportedQuadratic b

noncomputable def prescribedDerivativeFilter {K : Type*} [CommRing K]
    (R : K[X]) (a b : K) : K[X] :=
  C (2 * R.eval 1 * a) * X ^ 2 +
    C (a * b * (R.derivative.eval 1 + 2 * R.eval 1)) * X +
    C (2 * R.eval 1 * b)

private theorem prescribed_pair_eval {K : Type*} [CommRing K]
    (R : K[X]) (a b : K) :
    (prescribedPairCompletion R a b).eval 1 = 2 + R.eval 1 * a * b := by
  simp only [prescribedPairCompletion, supportedQuadratic, eval_add, eval_C,
    eval_mul, eval_sub, eval_pow, eval_X, eval_one]
  ring

private theorem prescribed_pair_derivative_eval {K : Type*} [CommRing K]
    (R : K[X]) (a b : K) :
    (prescribedPairCompletion R a b).derivative.eval 1 =
      R.derivative.eval 1 * a * b +
        R.eval 1 * ((a + 2) * b + a * (b + 2)) := by
  simp only [prescribedPairCompletion, supportedQuadratic, derivative_add,
    derivative_C, derivative_mul, derivative_sub, derivative_pow,
    derivative_X, derivative_one, eval_add, eval_C, eval_mul, eval_sub,
    eval_pow, eval_X, eval_one, eval_zero]
  norm_num only
  ring

/-- An actual reciprocal rescaling preserves both the selected pair
product and the full completion value at the public residue point. -/
theorem prescribed_pair_rescaling {K : Type*} [CommRing K]
    (R : K[X]) (a b z zi : K) (hz : z * zi = 1) :
    (z * a) * (zi * b) = a * b ∧
      (prescribedPairCompletion R (z * a) (zi * b)).eval 1 =
        (prescribedPairCompletion R a b).eval 1 := by
  have hprod : (z * a) * (zi * b) = a * b := by
    calc
      (z * a) * (zi * b) = (z * zi) * (a * b) := by ring
      _ = a * b := by rw [hz, one_mul]
  refine ⟨hprod, ?_⟩
  rw [prescribed_pair_eval, prescribed_pair_eval]
  calc
    2 + R.eval 1 * (z * a) * (zi * b) =
        2 + R.eval 1 * ((z * a) * (zi * b)) := by ring
    _ = 2 + R.eval 1 * a * b := by rw [hprod]; ring

/-- Differentiating the literal rescaled polynomial and clearing the
one reciprocal coordinate gives this actual quadratic in z. -/
theorem prescribed_pair_derivative_identity {K : Type*} [CommRing K]
    (R : K[X]) (a b z zi : K) (hz : z * zi = 1) :
    z * (prescribedPairCompletion R (z * a) (zi * b)).derivative.eval 1 =
      (prescribedDerivativeFilter R a b).eval z := by
  rw [prescribed_pair_derivative_eval]
  simp only [prescribedDerivativeFilter, eval_add, eval_mul, eval_C,
    eval_pow, eval_X]
  calc
    z * (R.derivative.eval 1 * (z * a) * (zi * b) +
        R.eval 1 * ((z * a + 2) * (zi * b) + (z * a) * (zi * b + 2))) =
      2 * R.eval 1 * a * z ^ 2 +
        a * b * (R.derivative.eval 1 + 2 * R.eval 1) * z * (z * zi) +
        2 * R.eval 1 * b * (z * zi) := by ring
    _ = _ := by rw [hz]; ring

/-- The leading coefficient is derived from the actual derivative;
in odd characteristic with nonzero fixed factor and a it has degree two. -/
theorem prescribed_derivative_filter_degree {K : Type*} [Field K]
    (R : K[X]) (a b : K) (h2 : (2 : K) ≠ 0)
    (hR : R.eval 1 ≠ 0) (ha : a ≠ 0) :
    (prescribedDerivativeFilter R a b).natDegree = 2 := by
  apply Polynomial.natDegree_eq_of_le_of_coeff_ne_zero
  · unfold prescribedDerivativeFilter
    apply Polynomial.natDegree_add_le_of_degree_le
    · apply Polynomial.natDegree_add_le_of_degree_le
      · exact Polynomial.natDegree_C_mul_X_pow_le _ 2
      · have h := Polynomial.natDegree_mul_le
          (p := (C (a * b * (R.derivative.eval 1 + 2 * R.eval 1)) : K[X]))
          (q := X)
        simp only [Polynomial.natDegree_C, Polynomial.natDegree_X] at h
        omega
    · simp only [Polynomial.natDegree_C]
      omega
  · have hc : (prescribedDerivativeFilter R a b).coeff 2 = 2 * R.eval 1 * a := by
      simp only [prescribedDerivativeFilter, Polynomial.coeff_add,
        Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, Polynomial.coeff_X,
        Polynomial.coeff_C]
      norm_num
    rw [hc]
    exact mul_ne_zero (mul_ne_zero h2 hR) ha

/-- In any actual finite pool, at most two nonzero rescalings have a
zero derivative. The polynomial root bound is proved, not assumed. -/
theorem prescribed_bad_rescaling_card {K : Type*} [Field K] [DecidableEq K]
    (R : K[X]) (a b : K) (h2 : (2 : K) ≠ 0)
    (hR : R.eval 1 ≠ 0) (ha : a ≠ 0) (pool : Finset K) :
    (pool.filter fun z => z ≠ 0 ∧
      (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 = 0).card ≤ 2 := by
  classical
  let bad := pool.filter fun z => z ≠ 0 ∧
    (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 = 0
  have hd := prescribed_derivative_filter_degree R a b h2 hR ha
  have hn : prescribedDerivativeFilter R a b ≠ 0 := by
    intro hz
    rw [hz, Polynomial.natDegree_zero] at hd
    omega
  have heval : ∀ z ∈ bad, (prescribedDerivativeFilter R a b).eval z = 0 := by
    intro z hz
    have hz' := (Finset.mem_filter.mp hz).2
    have he := prescribed_pair_derivative_identity R a b z z⁻¹ (mul_inv_cancel₀ hz'.1)
    simpa only [hz'.2, mul_zero] using he.symm
  by_contra hbad
  have hlt : 2 < bad.card := Nat.lt_of_not_ge hbad
  have hg : gridSeparateDegreeBound (C (prescribedDerivativeFilter R a b)) 2 := by
    constructor
    · simp
    · intro i
      by_cases hi : i = 0
      · simpa [hi] using hd.le
      · simp [Polynomial.coeff_C, hi]
  have he := grid_polynomial_eq_zero bad bad (C (prescribedDerivativeFilter R a b))
    2 hg hlt hlt (by
      intro x hx y _hy
      simpa [gridPolynomialEval] using heval x hx)
  have hc := congrArg (fun p : K[X][X] => p.coeff 0) he
  exact hn (by simpa using hc)

/-- More than two nonzero candidates acquire an actual good rescaling,
with both preservation identities and a nonzero full derivative. -/
theorem prescribed_good_rescaling {K : Type*} [Field K] [DecidableEq K]
    (R : K[X]) (a b : K) (h2 : (2 : K) ≠ 0)
    (hR : R.eval 1 ≠ 0) (ha : a ≠ 0) (pool : Finset K)
    (hpool : 2 < pool.card) (hnonzero : ∀ z ∈ pool, z ≠ 0) :
    ∃ z ∈ pool, (z * a) * (z⁻¹ * b) = a * b ∧
      (prescribedPairCompletion R (z * a) (z⁻¹ * b)).eval 1 =
        (prescribedPairCompletion R a b).eval 1 ∧
      (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 ≠ 0 := by
  have hex : ∃ z ∈ pool,
      (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 ≠ 0 := by
    by_contra hnone
    have hall : ∀ z ∈ pool,
        (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 = 0 := by
      intro z hz
      by_contra hne
      exact hnone ⟨z, hz, hne⟩
    have hfilter : (pool.filter fun z => z ≠ 0 ∧
        (prescribedPairCompletion R (z * a) (z⁻¹ * b)).derivative.eval 1 = 0) = pool :=
      Finset.filter_eq_self.mpr (fun z hz => ⟨hnonzero z hz, hall z hz⟩)
    have hcard := prescribed_bad_rescaling_card R a b h2 hR ha pool
    rw [hfilter] at hcard
    omega
  obtain ⟨z, hz, hderivative⟩ := hex
  obtain ⟨hprod, heval⟩ := prescribed_pair_rescaling R a b z z⁻¹
    (mul_inv_cancel₀ (hnonzero z hz))
  exact ⟨z, hz, hprod, heval, hderivative⟩

#print axioms prescribed_pair_rescaling
#print axioms prescribed_pair_derivative_identity
#print axioms prescribed_derivative_filter_degree
#print axioms prescribed_bad_rescaling_card
#print axioms prescribed_good_rescaling

end SemiprimeDiscussion
