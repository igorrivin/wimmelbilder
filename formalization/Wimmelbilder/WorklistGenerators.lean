import Wimmelbilder.QuadraticWorklist
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Changing the affine basis of the multiplication operators does not
    change the complete prolongation space. This concerns exact spaces,
    not the cost or partial output of a capped matrix computation. -/

section Generators

variable {K V I J : Type*} [Semiring K] [AddCommMonoid V] [Module K V]

/-- Every affine combination of the supplied operator images is already
    in the prolongation, with the identity contribution supplied by R. -/
theorem worklist_affine_operator_mem [Fintype I]
    (f : I → V →ₗ[K] V) (R : Submodule K V) (x : V) (hx : x ∈ R)
    (constant : K) (coefficient : I → K) :
    constant • x + ∑ i, coefficient i • f i x ∈ worklistProlong f R := by
  apply (worklistProlong f R).add_mem
  · exact (worklistProlong f R).smul_mem constant
      ((show R ≤ worklistProlong f R from le_sup_left) hx)
  · apply (worklistProlong f R).sum_mem
    intro i _
    apply (worklistProlong f R).smul_mem
    have hle : R.map (f i) ≤ worklistProlong f R :=
      (le_iSup (fun j => R.map (f j)) i).trans le_sup_right
    exact hle ⟨x, hx, rfl⟩

/-- Replacing operators by affine combinations cannot enlarge the
    complete prolongation. Coefficients are fixed per operator. -/
theorem worklist_prolong_le_of_affine_forms [Fintype I]
    (f : I → V →ₗ[K] V) (g : J → V →ₗ[K] V) (R : Submodule K V)
    (forms : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, g j x = constant • x + ∑ i, coefficient i • f i x) :
    worklistProlong g R ≤ worklistProlong f R := by
  refine sup_le le_sup_left (iSup_le fun j => ?_)
  rintro y ⟨x, hx, rfl⟩
  obtain ⟨constant, coefficient, form⟩ := forms j
  rw [form x]
  exact worklist_affine_operator_mem f R x hx constant coefficient

/-- Mutually spanning affine operator families give exactly the same
    prolonged row space on every supplied R. -/
theorem worklist_prolong_eq_of_affine_forms [Fintype I] [Fintype J]
    (f : I → V →ₗ[K] V) (g : J → V →ₗ[K] V) (R : Submodule K V)
    (forward : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, g j x = constant • x + ∑ i, coefficient i • f i x)
    (backward : ∀ i, ∃ constant : K, ∃ coefficient : J → K,
      ∀ x, f i x = constant • x + ∑ j, coefficient j • g j x) :
    worklistProlong f R = worklistProlong g R := by
  exact le_antisymm (worklist_prolong_le_of_affine_forms g f R backward)
    (worklist_prolong_le_of_affine_forms f g R forward)

/-- Intersecting with the same low-degree space preserves that equality.
    Thus the entire exact iteration has an unchanged step operator. -/
theorem worklist_low_step_eq_of_affine_forms [Fintype I] [Fintype J]
    (low R : Submodule K V) (f : I → V →ₗ[K] V) (g : J → V →ₗ[K] V)
    (forward : ∀ j, ∃ constant : K, ∃ coefficient : I → K,
      ∀ x, g j x = constant • x + ∑ i, coefficient i • f i x)
    (backward : ∀ i, ∃ constant : K, ∃ coefficient : J → K,
      ∀ x, f i x = constant • x + ∑ j, coefficient j • g j x) :
    worklistLowStep low f R = worklistLowStep low g R := by
  unfold worklistLowStep
  rw [worklist_prolong_eq_of_affine_forms f g R forward backward]

#print axioms worklist_affine_operator_mem
#print axioms worklist_prolong_le_of_affine_forms
#print axioms worklist_prolong_eq_of_affine_forms
#print axioms worklist_low_step_eq_of_affine_forms

end Generators
end SemiprimeDiscussion
