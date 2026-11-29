import Wimmelbilder.PaddedCoefficientFiber
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Support

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-! The coefficient polynomial uses Z = Y/X. Its literal kernel is
(b₁-a₁Z)(b₂-a₂Z). The homogeneous values below retain every place value;
no sampling or equal-mass statement is assumed. -/

noncomputable def twoPointCoefficientKernel {R : Type*} [CommRing R]
    (a₁ b₁ a₂ b₂ : R) : R[X] :=
  (C b₁ - C a₁ * X) * (C b₂ - C a₂ * X)

private theorem two_point_kernel_expansion {R : Type*} [CommRing R]
    (a₁ b₁ a₂ b₂ : R) (p : R[X]) :
    twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p =
      C (b₁ * b₂) * p - C (b₁ * a₂ + a₁ * b₂) * (p * X) +
        C (a₁ * a₂) * (p * X ^ 2) := by
  simp only [twoPointCoefficientKernel, map_mul, map_add]
  ring

/-- The actual quadratic product yields the two initial coefficients
and every later convolution coefficient, including the zero boundary. -/
theorem two_point_kernel_coefficients {R : Type*} [CommRing R]
    (a₁ b₁ a₂ b₂ : R) (p : R[X]) :
    (twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).coeff 0 =
        (b₁ * b₂) * p.coeff 0 ∧
      (twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).coeff 1 =
        (b₁ * b₂) * p.coeff 1 - (b₁ * a₂ + a₁ * b₂) * p.coeff 0 ∧
      ∀ j : ℕ,
        (twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).coeff (j + 2) =
          (b₁ * b₂) * p.coeff (j + 2) -
            (b₁ * a₂ + a₁ * b₂) * p.coeff (j + 1) +
              (a₁ * a₂) * p.coeff j := by
  rw [two_point_kernel_expansion]
  refine ⟨?_, ?_, ?_⟩
  · simp
  · simp only [coeff_add, coeff_sub, coeff_C_mul, coeff_mul_X,
      Polynomial.coeff_mul_X_pow', show ¬ (2 : ℕ) ≤ 1 by omega,
      ite_false, mul_zero, add_zero]
  · intro j
    simp only [coeff_add, coeff_sub, coeff_C_mul,
      coeff_mul_X_pow, show j + 2 = (j + 1) + 1 by omega, coeff_mul_X]

noncomputable def coefficientHomogeneousValue {R : Type*} [CommRing R]
    (p : R[X]) (n : ℕ) (a b : R) : R :=
  ∑ j ∈ Finset.range (n + 1), p.coeff j * a ^ (n - j) * b ^ j

private theorem coefficient_homogeneous_normalization {F : Type*} [Field F]
    (p : F[X]) (n : ℕ) (a b : F) (ha : a ≠ 0) (hp : p.natDegree ≤ n) :
    coefficientHomogeneousValue p n a b = a ^ n * p.eval (b / a) := by
  have he : p.eval (b / a) =
      ∑ j ∈ Finset.range (n + 1), p.coeff j * (b / a) ^ j := by
    rw [eval_eq_sum, p.sum_over_range' (by intro j; simp) (n + 1) (by omega)]
  rw [he, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j hj
  have hjn : j ≤ n := by
    have hmem := Finset.mem_range.mp hj
    omega
  have hpow : a ^ n = a ^ (n - j) * a ^ j := by
    rw [← pow_add, Nat.sub_add_cancel hjn]
  have hc : a ^ j * (b / a) ^ j = b ^ j := by
    rw [← mul_pow]
    congr 1
    exact (mul_comm a (b / a)).trans (div_mul_cancel₀ b ha)
  change p.coeff j * a ^ (n - j) * b ^ j =
    a ^ n * (p.coeff j * (b / a) ^ j)
  rw [hpow]
  calc
    _ = (p.coeff j * a ^ (n - j)) * (a ^ j * (b / a) ^ j) := by rw [hc]
    _ = _ := by ring

private theorem two_point_kernel_degree {R : Type*} [CommRing R]
    (a₁ b₁ a₂ b₂ : R) :
    (twoPointCoefficientKernel a₁ b₁ a₂ b₂).natDegree ≤ 2 := by
  have hlin (a b : R) : (C b - C a * X).natDegree ≤ 1 := by
    apply (natDegree_sub_le _ _).trans
    apply max_le
    · simp
    · exact natDegree_mul_le.trans (by simpa using (natDegree_X_le : (X : R[X]).natDegree ≤ 1))
  exact natDegree_mul_le.trans (Nat.add_le_add (hlin a₁ b₁) (hlin a₂ b₂))

/-- Multiplication by the actual two-root kernel preserves both literal
homogeneous evaluations. The output degree bound is also derived. -/
theorem two_point_kernel_preserves_values {F : Type*} [Field F]
    (a₁ b₁ a₂ b₂ : F) (r p : F[X]) (m : ℕ)
    (ha₁ : a₁ ≠ 0) (ha₂ : a₂ ≠ 0)
    (hr : r.natDegree ≤ m + 2) (hp : p.natDegree ≤ m) :
    (r + twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).natDegree ≤ m + 2 ∧
      coefficientHomogeneousValue (r + twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p)
        (m + 2) a₁ b₁ = coefficientHomogeneousValue r (m + 2) a₁ b₁ ∧
      coefficientHomogeneousValue (r + twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p)
        (m + 2) a₂ b₂ = coefficientHomogeneousValue r (m + 2) a₂ b₂ := by
  have hprod : (twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).natDegree ≤ m + 2 := by
    exact natDegree_mul_le.trans
      ((Nat.add_le_add (two_point_kernel_degree a₁ b₁ a₂ b₂) hp).trans (by omega))
  have hout := natDegree_add_le_of_degree_le hr hprod
  have hz₁ : a₁ * (b₁ / a₁) = b₁ :=
    (mul_comm a₁ (b₁ / a₁)).trans (div_mul_cancel₀ b₁ ha₁)
  have hz₂ : a₂ * (b₂ / a₂) = b₂ :=
    (mul_comm a₂ (b₂ / a₂)).trans (div_mul_cancel₀ b₂ ha₂)
  refine ⟨hout, ?_, ?_⟩
  · rw [coefficient_homogeneous_normalization _ _ _ _ ha₁ hout,
      coefficient_homogeneous_normalization _ _ _ _ ha₁ hr]
    simp only [twoPointCoefficientKernel, eval_add, eval_mul, eval_sub, eval_C,
      eval_X, hz₁, sub_self, zero_mul, add_zero]
  · rw [coefficient_homogeneous_normalization _ _ _ _ ha₂ hout,
      coefficient_homogeneous_normalization _ _ _ _ ha₂ hr]
    simp only [twoPointCoefficientKernel, eval_add, eval_mul, eval_sub, eval_C,
      eval_X, hz₂, sub_self, zero_mul, mul_zero, add_zero]

/-- The last two coefficients are forced by the literal polynomial
product and quotient-degree bound, including a constant quotient. -/
theorem two_point_kernel_terminal_coefficients {R : Type*} [CommRing R]
    (a₁ b₁ a₂ b₂ : R) (r p : R[X]) (m : ℕ) (hp : p.natDegree ≤ m) :
    (r + twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).coeff (m + 1) =
        r.coeff (m + 1) - (b₁ * a₂ + a₁ * b₂) * p.coeff m +
          (a₁ * a₂) * (if m = 0 then 0 else p.coeff (m - 1)) ∧
      (r + twoPointCoefficientKernel a₁ b₁ a₂ b₂ * p).coeff (m + 2) =
        r.coeff (m + 2) + (a₁ * a₂) * p.coeff m := by
  have h₁ : p.coeff (m + 1) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
  have h₂ : p.coeff (m + 2) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
  obtain ⟨_hzero, hone, hmore⟩ := two_point_kernel_coefficients a₁ b₁ a₂ b₂ p
  constructor
  · cases m with
    | zero => simp [coeff_add, hone, h₁, sub_eq_add_neg]
    | succ m =>
      rw [coeff_add, show m + 1 + 1 = m + 2 by omega, hmore m]
      simp only [Nat.succ_ne_zero, ite_false, Nat.add_sub_cancel]
      have hz : p.coeff (m + 2) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
      rw [hz]
      ring
  · rw [coeff_add, hmore m, h₁, h₂]
    ring

/-- Equal coefficient tuples force the complete second-order integer
kernel path and all padded indices. The padding uses the actual
triangular residue determined by the two preceding quotient states. -/
theorem two_point_coefficient_path_unique (B S T : ℤ) (hB : B ≠ 0)
    (c r u v L i i' : ℕ → ℤ) (n : ℕ)
    (hzero : u 0 = v 0) (hone : u 1 = v 1)
    (hstep : ∀ j < n, c j = r j + B * u (j + 2) - S * u (j + 1) + T * u j)
    (hstep' : ∀ j < n, c j = r j + B * v (j + 2) - S * v (j + 1) + T * v j)
    (hcode : ∀ j < n,
      c j = paddedCoefficient (L j) B (r j - S * u (j + 1) + T * u j) (i j))
    (hcode' : ∀ j < n,
      c j = paddedCoefficient (L j) B (r j - S * v (j + 1) + T * v j) (i' j)) :
    (∀ j ≤ n + 1, u j = v j) ∧ ∀ j < n, i j = i' j := by
  have hu : ∀ j ≤ n + 1, u j = v j := by
    intro j
    induction j using Nat.strong_induction_on with
    | h j ih =>
      intro hj
      cases j with
      | zero => exact hzero
      | succ j =>
        cases j with
        | zero => exact hone
        | succ j =>
          have hjn : j < n := by omega
          have hprev := ih j (by omega) (by omega)
          have hprev' := ih (j + 1) (by omega) (by omega)
          have h₁ := hstep j hjn
          have h₂ := hstep' j hjn
          rw [hprev, hprev'] at h₁
          apply mul_left_cancel₀ hB
          change B * u (j + 2) = B * v (j + 2)
          linarith [h₁, h₂]
  refine ⟨hu, ?_⟩
  intro j hj
  have h₁ := hcode j hj
  have h₂ := hcode' j hj
  rw [hu j (by omega), hu (j + 1) (by omega)] at h₁
  dsimp [paddedCoefficient] at h₁ h₂
  apply mul_left_cancel₀ hB
  nlinarith [h₁, h₂]

#print axioms two_point_kernel_coefficients
#print axioms two_point_kernel_preserves_values
#print axioms two_point_kernel_terminal_coefficients
#print axioms two_point_coefficient_path_unique

end SemiprimeDiscussion
