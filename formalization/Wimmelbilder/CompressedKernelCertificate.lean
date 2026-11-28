import Mathlib.LinearAlgebra.Span.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact acceptance of a supplied linear compression. Kernel generators
    and their spanning property are inputs. No random-matrix probability,
    Gaussian algorithm, finite-dimensional duality, or cost is formalized. -/

section KernelCertificate

variable {K V W U : Type*} [Semiring K]
  [AddCommMonoid V] [Module K V]
  [AddCommMonoid W] [Module K W]
  [AddCommMonoid U] [Module K U]

/-- Composing on the output side cannot remove an original kernel vector. -/
theorem compressed_kernel_contains_original
    (A : V →ₗ[K] W) (S : W →ₗ[K] U) :
    LinearMap.ker A ≤ LinearMap.ker (S.comp A) := by
  intro x hx
  change S (A x) = 0
  rw [show A x = 0 from hx, map_zero]

/-- If supplied checked generators span the compressed kernel, then
the compression has introduced no new kernel vector. Even covering
the kernel by their span is sufficient for this certificate. -/
theorem compressed_kernel_certificate
    (A : V →ₗ[K] W) (S : W →ₗ[K] U) (Z : Set V)
    (hSpan : LinearMap.ker (S.comp A) ≤ Submodule.span K Z)
    (hCheck : ∀ z ∈ Z, A z = 0) :
    LinearMap.ker (S.comp A) = LinearMap.ker A := by
  have hZero : Submodule.span K Z ≤ LinearMap.ker A := by
    apply Submodule.span_le.mpr
    intro z hz
    exact hCheck z hz
  exact le_antisymm (hSpan.trans hZero) (compressed_kernel_contains_original A S)

/-- For columns spanning the entire compressed right kernel, checking
all their images under A is equivalent to exact kernel preservation. -/
theorem compressed_kernel_columns_iff
    {I : Type*} (A : V →ₗ[K] W) (S : W →ₗ[K] U) (Z : I → V)
    (hSpan : Submodule.span K (Set.range Z) = LinearMap.ker (S.comp A)) :
    (∀ i, A (Z i) = 0) ↔ LinearMap.ker (S.comp A) = LinearMap.ker A := by
  constructor
  · intro hCheck
    apply compressed_kernel_certificate A S (Set.range Z) (le_of_eq hSpan.symm)
    rintro z ⟨i, rfl⟩
    exact hCheck i
  · intro hEqual i
    have hz : Z i ∈ Submodule.span K (Set.range Z) :=
      Submodule.subset_span ⟨i, rfl⟩
    rw [hSpan, hEqual] at hz
    exact hz

/-- A failed checked column supplies an actual new kernel vector of
the compressed map. It is a rejection witness, not a probabilistic test. -/
theorem compressed_kernel_failed_column
    {I : Type*} (A : V →ₗ[K] W) (S : W →ₗ[K] U) (Z : I → V)
    (hSpan : Submodule.span K (Set.range Z) = LinearMap.ker (S.comp A))
    (i : I) (hFail : A (Z i) ≠ 0) :
    (S.comp A) (Z i) = 0 ∧ A (Z i) ≠ 0 := by
  have hz : Z i ∈ Submodule.span K (Set.range Z) :=
    Submodule.subset_span ⟨i, rfl⟩
  rw [hSpan] at hz
  exact ⟨hz, hFail⟩

end KernelCertificate

#print axioms compressed_kernel_contains_original
#print axioms compressed_kernel_certificate
#print axioms compressed_kernel_columns_iff
#print axioms compressed_kernel_failed_column

end SemiprimeDiscussion
