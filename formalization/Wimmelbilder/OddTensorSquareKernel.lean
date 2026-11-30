import Wimmelbilder.OddNormSquareDescent
import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.Tactic.FieldSimp

/-!
The square criterion for a pure tensor in the full tensor algebra of two
odd-degree fields.  Partial norms are derived from the actual multiplication
matrix in a base-changed basis, including when the tensor algebra is not a field.
No chosen compositum component, arithmetic source, or complexity claim is used.
-/

namespace SemiprimeDiscussion

open scoped TensorProduct

variable {F K₁ K₂ : Type*} [Field F] [Field K₁] [Field K₂]
  [Algebra F K₁] [Algebra F K₂]
  [FiniteDimensional F K₁] [FiniteDimensional F K₂]

omit [FiniteDimensional F K₁] in
private theorem norm_one_tmul (x₂ : K₂) :
    Algebra.norm K₁ ((1 : K₁) ⊗ₜ[F] x₂) =
      algebraMap F K₁ (Algebra.norm F x₂) := by
  classical
  let b := Module.finBasis F K₂
  rw [Algebra.norm_eq_matrix_det (b.baseChange K₁),
    Algebra.norm_eq_matrix_det b, RingHom.map_det]
  congr 1
  ext i j
  simp [Algebra.leftMulMatrix_eq_repr_mul, Matrix.map_apply,
    Algebra.TensorProduct.tmul_mul_tmul, Algebra.algebraMap_eq_smul_one]

omit [FiniteDimensional F K₁] in
/-- The actual determinant norm of a pure tensor down to its left field. -/
theorem odd_tensor_partial_norm (x₁ : K₁) (x₂ : K₂) :
    Algebra.norm K₁ (x₁ ⊗ₜ[F] x₂) =
      x₁ ^ Module.finrank F K₂ * algebraMap F K₁ (Algebra.norm F x₂) := by
  classical
  have hmul : x₁ ⊗ₜ[F] x₂ =
      algebraMap K₁ (K₁ ⊗[F] K₂) x₁ * ((1 : K₁) ⊗ₜ[F] x₂) := by
    simp [Algebra.TensorProduct.algebraMap_apply,
      Algebra.TensorProduct.tmul_mul_tmul]
  rw [hmul, map_mul,
    Algebra.norm_algebraMap_of_basis ((Module.finBasis F K₂).baseChange K₁),
    norm_one_tmul]
  simp

private theorem norm_nonzero_of_nonzero {K : Type*} [Field K] [Algebra F K]
    (x : K) (hx : x ≠ 0) : Algebra.norm F x ≠ 0 :=
  ((isUnit_iff_ne_zero.mpr hx).map (Algebra.norm F)).ne_zero

private theorem peel_even_square_power {K : Type*} [Field K]
    (r : ℕ) (x y z : K) (hx : x ≠ 0)
    (hz : z ^ 2 = x ^ (2 * r + 1) * y) :
    (z / x ^ r) ^ 2 = x * y := by
  rw [div_pow]
  apply (div_eq_iff (pow_ne_zero 2 (pow_ne_zero r hx))).mpr
  calc
    z ^ 2 = x ^ (2 * r + 1) * y := hz
    _ = x * y * (x ^ r) ^ 2 := by
      rw [pow_succ, Nat.mul_comm 2 r, pow_mul]
      ring

omit [FiniteDimensional F K₁] in
private theorem tensor_cross_square
    (r₂ : ℕ) (hd₂ : Module.finrank F K₂ = 2 * r₂ + 1)
    (x₁ : K₁) (x₂ : K₂) (hx₁ : x₁ ≠ 0)
    (z : K₁ ⊗[F] K₂) (hz : z ^ 2 = x₁ ⊗ₜ[F] x₂) :
    ∃ y : K₁, y ^ 2 = x₁ * algebraMap F K₁ (Algebra.norm F x₂) := by
  refine ⟨Algebra.norm K₁ z / x₁ ^ r₂, ?_⟩
  apply peel_even_square_power r₂ x₁ _ _ hx₁
  rw [← map_pow, hz, odd_tensor_partial_norm, hd₂]

omit [FiniteDimensional F K₁] [FiniteDimensional F K₂] in
private theorem tensor_scalar_product (x₁ : K₁) (x₂ : K₂) (n₁ n₂ : F) :
    (x₁ * algebraMap F K₁ n₁) ⊗ₜ[F] (x₂ * algebraMap F K₂ n₂) =
      (n₁ * n₂) • (x₁ ⊗ₜ[F] x₂) := by
  calc
    _ = (n₁ • x₁) ⊗ₜ[F] (n₂ • x₂) := by
      simp [Algebra.smul_def, mul_comm]
    _ = _ := TensorProduct.smul_tmul_smul n₁ n₂ x₁ x₂

omit [FiniteDimensional F K₁] [FiniteDimensional F K₂] in
/-- Explicit reconstruction in the full tensor algebra from the two local
roots and the one base-field norm-product root. -/
theorem odd_tensor_square_root_reconstruction
    (x₁ y₁ : K₁) (x₂ y₂ : K₂) (t : F) (ht : t ≠ 0)
    (hy₁ : y₁ ^ 2 = x₁ * algebraMap F K₁ (Algebra.norm F x₁))
    (hy₂ : y₂ ^ 2 = x₂ * algebraMap F K₂ (Algebra.norm F x₂))
    (hnt : t ^ 2 = Algebra.norm F x₁ * Algebra.norm F x₂) :
    ((t⁻¹ : F) • (y₁ ⊗ₜ[F] y₂)) ^ 2 = x₁ ⊗ₜ[F] x₂ := by
  rw [smul_pow, Algebra.TensorProduct.tmul_pow, hy₁, hy₂,
    tensor_scalar_product, smul_smul, ← hnt, ← mul_pow, inv_mul_cancel₀ ht,
    one_pow, one_smul]

private theorem switch_scalar_square
    {K : Type*} [Field K] [Algebra F K]
    (x y : K) (n₁ n₂ t : F) (hn₂ : n₂ ≠ 0)
    (hy : y ^ 2 = x * algebraMap F K n₂) (ht : t ^ 2 = n₁ * n₂) :
    (y * algebraMap F K t / algebraMap F K n₂) ^ 2 =
      x * algebraMap F K n₁ := by
  have hn₂' : algebraMap F K n₂ ≠ 0 := (map_ne_zero (algebraMap F K)).mpr hn₂
  rw [div_pow, mul_pow, hy, ← map_pow, ht, map_mul]
  field_simp [hn₂']

/-- Full two-field criterion.  The tensor product need not be a field and is
not replaced by one selected compositum component. -/
theorem odd_tensor_square_kernel_iff
    (r₁ r₂ : ℕ)
    (hd₁ : Module.finrank F K₁ = 2 * r₁ + 1)
    (hd₂ : Module.finrank F K₂ = 2 * r₂ + 1)
    (x₁ : K₁) (x₂ : K₂) (hx₁ : x₁ ≠ 0) (hx₂ : x₂ ≠ 0) :
    (∃ z : K₁ ⊗[F] K₂, z ^ 2 = x₁ ⊗ₜ[F] x₂) ↔
      (∃ y₁ : K₁, y₁ ^ 2 = x₁ * algebraMap F K₁ (Algebra.norm F x₁)) ∧
      (∃ y₂ : K₂, y₂ ^ 2 = x₂ * algebraMap F K₂ (Algebra.norm F x₂)) ∧
      (∃ t : F, t ^ 2 = Algebra.norm F x₁ * Algebra.norm F x₂) := by
  have hn₁ := norm_nonzero_of_nonzero (F := F) x₁ hx₁
  have hn₂ := norm_nonzero_of_nonzero (F := F) x₂ hx₂
  constructor
  · rintro ⟨z, hz⟩
    obtain ⟨y₁, hy₁⟩ := tensor_cross_square r₂ hd₂ x₁ x₂ hx₁ z hz
    have hswap : (Algebra.TensorProduct.comm F K₁ K₂ z) ^ 2 = x₂ ⊗ₜ[F] x₁ := by
      rw [← map_pow, hz, Algebra.TensorProduct.comm_tmul]
    obtain ⟨y₂, hy₂⟩ := tensor_cross_square r₁ hd₁ x₂ x₁ hx₂ _ hswap
    have hn : (Algebra.norm F y₁) ^ 2 =
        (Algebra.norm F x₂) ^ (2 * r₁ + 1) * Algebra.norm F x₁ := by
      rw [← map_pow, hy₁, map_mul, Algebra.norm_algebraMap, hd₁]
      ring
    let t := Algebra.norm F y₁ / Algebra.norm F x₂ ^ r₁
    have ht : t ^ 2 = Algebra.norm F x₁ * Algebra.norm F x₂ := by
      simpa [t, mul_comm] using
        peel_even_square_power r₁ (Algebra.norm F x₂) (Algebra.norm F x₁)
          (Algebra.norm F y₁) hn₂ hn
    refine ⟨⟨_, switch_scalar_square x₁ y₁ _ _ t hn₂ hy₁ ht⟩,
      ⟨_, switch_scalar_square x₂ y₂ _ _ t hn₁ hy₂ ?_⟩, ⟨t, ht⟩⟩
    simpa [mul_comm] using ht
  · rintro ⟨⟨y₁, hy₁⟩, ⟨y₂, hy₂⟩, ⟨t, ht⟩⟩
    have ht0 : t ≠ 0 := by
      intro hz
      have := mul_ne_zero hn₁ hn₂
      apply this
      simpa [hz] using ht.symm
    exact ⟨t⁻¹ • (y₁ ⊗ₜ[F] y₂),
      odd_tensor_square_root_reconstruction x₁ y₁ x₂ y₂ t ht0 hy₁ hy₂ ht⟩

private theorem remove_square_factor {K : Type*} [Field K]
    (x y t : K) (ht : t ≠ 0) (hy : y ^ 2 = x * t ^ 2) :
    (y / t) ^ 2 = x := by
  rw [div_pow, hy]
  exact mul_div_cancel_right₀ x (pow_ne_zero 2 ht)

/-- In particular, square-norm lists in separate odd fields acquire no new
cross-field square parity in the full tensor algebra. -/
theorem odd_tensor_square_norm_kernel_iff
    (r₁ r₂ : ℕ)
    (hd₁ : Module.finrank F K₁ = 2 * r₁ + 1)
    (hd₂ : Module.finrank F K₂ = 2 * r₂ + 1)
    (x₁ : K₁) (x₂ : K₂) (hx₁ : x₁ ≠ 0) (hx₂ : x₂ ≠ 0)
    (n₁ n₂ : F) (hn₁ : n₁ ^ 2 = Algebra.norm F x₁)
    (hn₂ : n₂ ^ 2 = Algebra.norm F x₂) :
    (∃ z : K₁ ⊗[F] K₂, z ^ 2 = x₁ ⊗ₜ[F] x₂) ↔
      (∃ y₁ : K₁, y₁ ^ 2 = x₁) ∧ (∃ y₂ : K₂, y₂ ^ 2 = x₂) := by
  constructor
  · intro hz
    obtain ⟨⟨y₁, hy₁⟩, ⟨y₂, hy₂⟩, _⟩ :=
      (odd_tensor_square_kernel_iff r₁ r₂ hd₁ hd₂ x₁ x₂ hx₁ hx₂).mp hz
    have hn₁0 : n₁ ≠ 0 := by
      intro h
      exact norm_nonzero_of_nonzero (F := F) x₁ hx₁ (by simpa [h] using hn₁.symm)
    have hn₂0 : n₂ ≠ 0 := by
      intro h
      exact norm_nonzero_of_nonzero (F := F) x₂ hx₂ (by simpa [h] using hn₂.symm)
    refine ⟨⟨_, remove_square_factor x₁ y₁ (algebraMap F K₁ n₁)
      ((map_ne_zero (algebraMap F K₁)).mpr hn₁0) ?_⟩,
      ⟨_, remove_square_factor x₂ y₂ (algebraMap F K₂ n₂)
      ((map_ne_zero (algebraMap F K₂)).mpr hn₂0) ?_⟩⟩
    · simpa only [← map_pow, hn₁] using hy₁
    · simpa only [← map_pow, hn₂] using hy₂
  · rintro ⟨⟨y₁, hy₁⟩, ⟨y₂, hy₂⟩⟩
    exact ⟨y₁ ⊗ₜ[F] y₂, by rw [Algebra.TensorProduct.tmul_pow, hy₁, hy₂]⟩

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.odd_tensor_partial_norm
#print axioms SemiprimeDiscussion.odd_tensor_square_root_reconstruction
#print axioms SemiprimeDiscussion.odd_tensor_square_kernel_iff
#print axioms SemiprimeDiscussion.odd_tensor_square_norm_kernel_iff
