import Mathlib.LinearAlgebra.Finsupp.LinearCombination

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact restriction of a projected kernel to allowed pivot rows.
    The delta-coordinate hypothesis means globally reduced pivot rows,
    not merely distinct leading pivots. The projection may retain further
    forbidden coordinates; they must still be tested on the allowed rows.
    Dynamic row updates and complexity bounds are not formalized here. -/

section RestrictedKernel

variable {K V W I : Type*} [Semiring K]
  [AddCommMonoid V] [Module K V] [AddCommMonoid W] [Module K W]
  [Fintype I] [DecidableEq I]

/-- If a projection retains a reduced pivot coordinate, a vector in its
    kernel has zero coefficient on that pivot row. The coordinate selectors
    are linear maps and their factorization through the projection is an
    explicit premise, required only at the forbidden pivots. -/
theorem forbidden_pivot_coefficients_zero
    (rows : I → V) (pivot : I → V →ₗ[K] K)
    (projection : V →ₗ[K] W) (read : I → W →ₗ[K] K)
    (forbidden : Finset I)
    (reduced : ∀ i j, pivot i (rows j) = if i=j then 1 else 0)
    (retained : ∀ i ∈ forbidden, ∀ x, read i (projection x) = pivot i x)
    (coefficient : I → K)
    (in_kernel : projection (∑ j, coefficient j • rows j) = 0) :
    ∀ i ∈ forbidden, coefficient i = 0 := by
  intro i hi
  have hcoordinate : pivot i (∑ j, coefficient j • rows j) = 0 := by
    rw [← retained i hi, in_kernel, map_zero]
  simpa [map_sum, map_smul, reduced, smul_eq_mul, mul_ite] using hcoordinate

/-- The complete kernel inside the row span equals the kernel inside the
    span of allowed-pivot rows. This does not say every allowed row is in
    the kernel: the remaining projection equations still have to be solved. -/
theorem restricted_pivot_kernel_eq
    (rows : I → V) (pivot : I → V →ₗ[K] K)
    (projection : V →ₗ[K] W) (read : I → W →ₗ[K] K)
    (forbidden : Finset I)
    (reduced : ∀ i j, pivot i (rows j) = if i=j then 1 else 0)
    (retained : ∀ i ∈ forbidden, ∀ x, read i (projection x) = pivot i x) :
    LinearMap.ker projection ⊓ Submodule.span K (Set.range rows) =
      LinearMap.ker projection ⊓
        Submodule.span K (rows '' {i | i ∉ forbidden}) := by
  apply le_antisymm
  · intro x hx
    obtain ⟨coefficient, hsum⟩ :=
      (Submodule.mem_span_range_iff_exists_fun (R := K)).mp hx.2
    have hzero : projection (∑ j, coefficient j • rows j) = 0 := by
      rw [hsum]
      exact hx.1
    have hc := forbidden_pivot_coefficients_zero rows pivot projection read
      forbidden reduced retained coefficient hzero
    refine ⟨hx.1, ?_⟩
    rw [← hsum]
    apply Submodule.sum_mem
    intro i _
    by_cases hi : i ∈ forbidden
    · rw [hc i hi, zero_smul]
      exact Submodule.zero_mem _
    · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, hi, rfl⟩)
  · intro x hx
    refine ⟨hx.1, ?_⟩
    apply (Submodule.span_mono ?_) hx.2
    rintro y ⟨i, hi, rfl⟩
    exact Set.mem_range_self i

#print axioms forbidden_pivot_coefficients_zero
#print axioms restricted_pivot_kernel_eq

end RestrictedKernel
end SemiprimeDiscussion
