import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Installing a supplied common support of every term in a finite sum.
    The identities are pointwise and preserve arbitrary other factors,
    pins and observables. In the intended F₂ application, an affine row
    core is contained in every term's equation space. Acquiring that
    common core and its Gaussian/chart certificates is not formalized
    here. No pair merge, noncancellation premise, or cost claim is needed. -/

/-- A finite sum vanishes outside a support on which every summand lives.
    The sum may also vanish at points inside that support. -/
theorem common_support_sum_zero
    {I X R : Type*} [AddCommMonoid R]
    (terms : Finset I) (f : I → X → R) (H : X → Prop)
    (hSupport : ∀ i ∈ terms, ∀ x, ¬ H x → f i x = 0)
    (x : X) (hx : ¬ H x) :
    (∑ i ∈ terms, f i x) = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  exact hSupport i hi x hx

/-- Restricting the complete sum to the common support is exact before
    any variables are summed or any observable is chosen. -/
theorem common_support_sum_restrict
    {I X R : Type*} [AddCommMonoid R]
    (terms : Finset I) (f : I → X → R) (H : X → Prop)
    [DecidablePred H]
    (hSupport : ∀ i ∈ terms, ∀ x, ¬ H x → f i x = 0)
    (x : X) :
    (∑ i ∈ terms, f i x) = if H x then (∑ i ∈ terms, f i x) else 0 := by
  by_cases hx : H x
  · simp [hx]
  · simpa only [hx, ↓reduceIte] using common_support_sum_zero terms f H hSupport x hx

/-- Multiplication by the common-support indicator leaves the sum fixed.
    This applies to parity/XOR sums by taking R = ZMod 2, and also to
    ordinary semiring weights. -/
theorem common_support_factorization
    {I X R : Type*} [Semiring R]
    (terms : Finset I) (f : I → X → R) (H : X → Prop)
    [DecidablePred H]
    (hSupport : ∀ i ∈ terms, ∀ x, ¬ H x → f i x = 0)
    (x : X) :
    (∑ i ∈ terms, f i x) =
      (if H x then (1 : R) else 0) * (∑ i ∈ terms, f i x) := by
  rw [ite_mul, one_mul, zero_mul]
  exact common_support_sum_restrict terms f H hSupport x

/-- The rest of the network, query pins and any requested observable can
    all be included in weight. Installing the supplied common support
    therefore preserves their complete weighted contraction. -/
theorem common_support_observable
    {I X R : Type*} [Semiring R]
    (terms : Finset I) (assignments : Finset X)
    (f : I → X → R) (H : X → Prop) [DecidablePred H]
    (hSupport : ∀ i ∈ terms, ∀ x, ¬ H x → f i x = 0)
    (weight : X → R) :
    (∑ x ∈ assignments, (∑ i ∈ terms, f i x) * weight x) =
      ∑ x ∈ assignments,
        if H x then (∑ i ∈ terms, f i x) * weight x else 0 := by
  apply Finset.sum_congr rfl
  intro x _
  by_cases hx : H x
  · simp [hx]
  · simp [hx, common_support_sum_zero terms f H hSupport x hx]

/-- Concrete indicator interface: each supplied term predicate implies
    the common predicate. Equal or unequal term weights are allowed. -/
theorem common_indicator_core
    {I X R : Type*} [Semiring R]
    (terms : Finset I) (A : I → X → Prop)
    [∀ i, DecidablePred (A i)] (H : X → Prop) [DecidablePred H]
    (weight : I → X → R)
    (hCore : ∀ i ∈ terms, ∀ x, A i x → H x) (x : X) :
    (∑ i ∈ terms, if A i x then weight i x else 0) =
      (if H x then (1 : R) else 0) *
        (∑ i ∈ terms, if A i x then weight i x else 0) := by
  apply common_support_factorization terms (fun i x => if A i x then weight i x else 0) H
  intro i hi y hy
  have hnot : ¬ A i y := fun hA => hy (hCore i hi y hA)
  simp [hnot]

#print axioms common_support_sum_zero
#print axioms common_support_sum_restrict
#print axioms common_support_factorization
#print axioms common_support_observable
#print axioms common_indicator_core

end SemiprimeDiscussion
