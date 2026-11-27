import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Additive normal forms for a fixed matrix row space. These identities
    assume an additive idempotent normal-form map. They do not construct
    Gaussian elimination, verify the Python implementation, or prove a
    useful-refutation rate. Over F₂, Boolean row sums enumerate the full
    finite row span. -/

/-- The sum selected by a Boolean coefficient vector. -/
def binaryRowSum {I V : Type*} [Fintype I] [AddCommMonoid V]
    (rows : I → V) (weights : I → Bool) : V :=
  ∑ i, if weights i then rows i else 0

/-- An additive normal form commutes with every Boolean row combination. -/
theorem normal_form_binary_sum {I V : Type*} [Fintype I] [AddCommMonoid V]
    (π : V →+ V) (rows : I → V) (weights : I → Bool) :
    π (binaryRowSum rows weights) =
      binaryRowSum (fun i => π (rows i)) weights := by
  simp [binaryRowSum, map_sum, apply_ite]

/-- Two vectors differ by a kernel element exactly when their normal
    forms agree. No multiplicativity of the normal form is assumed. -/
theorem normal_form_base_shift_iff {V : Type*} [AddCommGroup V]
    (π : V →+ V) (x s : V) :
    (∃ b, π b = 0 ∧ x = b + s) ↔ π x = π s := by
  constructor
  · rintro ⟨b, hb, rfl⟩
    simp [map_add, hb]
  · intro h
    exact ⟨x - s, by simp [map_sub, h], by simp⟩

/-- All finite Boolean row combinations, with arbitrary rows from the
    fixed base kernel retained. -/
def baseAugmentedRows {I V : Type*} [Fintype I] [AddCommGroup V]
    (π : V →+ V) (rows : I → V) (x : V) : Prop :=
  ∃ weights : I → Bool, ∃ b, π b = 0 ∧ x = b + binaryRowSum rows weights

/-- Replacing every extension row by its normal form leaves the complete
    base-augmented row space unchanged. The fixed base must be retained. -/
theorem normal_form_augmented_rows {I V : Type*} [Fintype I] [AddCommGroup V]
    (π : V →+ V) (idempotent : ∀ v, π (π v) = π v)
    (rows : I → V) (x : V) :
    baseAugmentedRows π rows x ↔
      baseAugmentedRows π (fun i => π (rows i)) x := by
  unfold baseAugmentedRows
  simp_rw [normal_form_base_shift_iff, ← normal_form_binary_sum, idempotent]

/-- Consequently, intersection with the affine-column subspace (or any
    other fixed predicate) is also preserved. -/
theorem normal_form_restricted_rows {I V : Type*} [Fintype I] [AddCommGroup V]
    (π : V →+ V) (idempotent : ∀ v, π (π v) = π v)
    (rows : I → V) (A : V → Prop) (x : V) :
    (A x ∧ baseAugmentedRows π rows x) ↔
      (A x ∧ baseAugmentedRows π (fun i => π (rows i)) x) := by
  exact and_congr Iff.rfl (normal_form_augmented_rows π idempotent rows x)

/-- Sparse affine pins use three cached normal forms. Products are formed
    before applying π; π need not respect multiplication. -/
theorem normal_form_pin_template {R : Type*} [Semiring R]
    (π : R →+ R) (left right multiplier : R) (constant : Bool) :
    π ((left + right + if constant then 1 else 0) * multiplier) =
      π (left * multiplier) + π (right * multiplier) +
        if constant then π multiplier else 0 := by
  cases constant <;> simp [add_mul, map_add]

#print axioms normal_form_binary_sum
#print axioms normal_form_base_shift_iff
#print axioms normal_form_augmented_rows
#print axioms normal_form_restricted_rows
#print axioms normal_form_pin_template

end SemiprimeDiscussion
