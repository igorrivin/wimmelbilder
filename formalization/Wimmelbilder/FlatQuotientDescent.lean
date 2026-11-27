import Mathlib.LinearAlgebra.Span.Basic

namespace SemiprimeDiscussion

/-! The operator descent used in flat-quotient completion. The quotient
    map, descended operators and annihilation of their defects are explicit
    premises. Boolean normal forms, least defect closure and bit costs are
    constructed in the separate ordinary proof, not assumed formalized here. -/

section Descent

variable {K U Q I : Type*} [Semiring K]
  [AddCommMonoid U] [Module K U] [AddCommMonoid Q] [Module K Q]

/-- Killing the idempotence defects gives idempotent descended operators. -/
theorem flat_quotient_idempotent
    (projection : U →ₗ[K] Q) (onto : Function.Surjective projection)
    (operators : I → U →ₗ[K] U) (descended : I → Q →ₗ[K] Q)
    (intertwines : ∀ i u, projection (operators i u) = descended i (projection u))
    (defects : ∀ i u, projection (operators i (operators i u)) =
      projection (operators i u)) :
    ∀ i q, descended i (descended i q) = descended i q := by
  intro i q
  obtain ⟨u, rfl⟩ := onto q
  have h := defects i u
  simpa only [intertwines] using h

/-- Killing every commutator image gives commuting descended operators. -/
theorem flat_quotient_commutes
    (projection : U →ₗ[K] Q) (onto : Function.Surjective projection)
    (operators : I → U →ₗ[K] U) (descended : I → Q →ₗ[K] Q)
    (intertwines : ∀ i u, projection (operators i u) = descended i (projection u))
    (defects : ∀ i j u, projection (operators i (operators j u)) =
      projection (operators j (operators i u))) :
    ∀ i j q, descended i (descended j q) = descended j (descended i q) := by
  intro i j q
  obtain ⟨u, rfl⟩ := onto q
  have h := defects i j u
  simpa only [intertwines] using h

/-- An intertwined projection has an operator-invariant kernel. -/
theorem intertwined_kernel_invariant
    (projection : U →ₗ[K] Q)
    (operators : I → U →ₗ[K] U) (descended : I → Q →ₗ[K] Q)
    (intertwines : ∀ i u, projection (operators i u) = descended i (projection u)) :
    ∀ i, (LinearMap.ker projection).map (operators i) ≤ LinearMap.ker projection := by
  intro i y hy
  obtain ⟨u, hu, rfl⟩ := hy
  change projection (operators i u) = 0
  change projection u = 0 at hu
  rw [intertwines, hu, map_zero]

#print axioms flat_quotient_idempotent
#print axioms flat_quotient_commutes
#print axioms intertwined_kernel_invariant

end Descent
end SemiprimeDiscussion
