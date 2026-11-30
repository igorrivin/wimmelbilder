import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.Ring.Defs

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A weighted support bound from an injective pivot projection.

The hypotheses are finite-set injectivity and nonnegative weights, with
nonpivot weights at most one. The proof does not assume a probability
law, a squareclass rank, or an arithmetic acquisition event. It applies
to rational or real weights through the ordered-semiring interface. -/

section

variable {I R : Type*} [DecidableEq I]
  [CommSemiring R] [PartialOrder R] [IsOrderedRing R]

/-- Discarding factors of size at most one outside the pivot set can
only increase a nonnegative support weight. Pivot weights need not be
bounded above by one. -/
theorem squareclass_support_weight_le_pivot
    (A P : Finset I) (w : I → R)
    (h0 : ∀ i, 0 ≤ w i) (h1 : ∀ i, i ∉ P → w i ≤ 1) :
    (∏ i ∈ A, w i) ≤ ∏ i ∈ A ∩ P, w i := by
  apply Finset.prod_le_prod_of_subset_of_le_one₀ Finset.inter_subset_left
  · intro i _
    exact h0 i
  · intro i hi hnot
    apply h1 i
    intro hip
    exact hnot (Finset.mem_inter.mpr ⟨hi, hip⟩)

/-- If intersection with P is injective on the actual support family,
its total weight is at most the full powerset weight of P. -/
theorem squareclass_pivot_weight_bound
    (C : Finset (Finset I)) (P : Finset I) (w : I → R)
    (h0 : ∀ i, 0 ≤ w i) (h1 : ∀ i, i ∉ P → w i ≤ 1)
    (hinj : Set.InjOn (fun A : Finset I => A ∩ P) (C : Set (Finset I))) :
    (∑ A ∈ C, ∏ i ∈ A, w i) ≤ ∏ i ∈ P, (1 + w i) := by
  calc
    (∑ A ∈ C, ∏ i ∈ A, w i) ≤ ∑ A ∈ C, ∏ i ∈ A ∩ P, w i :=
      Finset.sum_le_sum fun A _ => squareclass_support_weight_le_pivot A P w h0 h1
    _ = ∑ B ∈ C.image (fun A => A ∩ P), ∏ i ∈ B, w i :=
      (Finset.sum_image (f := fun B : Finset I => ∏ i ∈ B, w i) hinj).symm
    _ ≤ ∑ B ∈ P.powerset, ∏ i ∈ B, w i := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro B hB
        obtain ⟨A, _, rfl⟩ := Finset.mem_image.mp hB
        exact Finset.mem_powerset.mpr Finset.inter_subset_right
      · intro B _ _
        exact Finset.prod_nonneg fun i _ => h0 i
    _ = ∏ i ∈ P, (1 + w i) := (Finset.prod_one_add P).symm

/-- The usual [0,1]-weight version of the pivot bound. -/
theorem squareclass_pivot_weight_bound_unit_interval
    (C : Finset (Finset I)) (P : Finset I) (w : I → R)
    (h0 : ∀ i, 0 ≤ w i) (h1 : ∀ i, w i ≤ 1)
    (hinj : Set.InjOn (fun A : Finset I => A ∩ P) (C : Set (Finset I))) :
    (∑ A ∈ C, ∏ i ∈ A, w i) ≤ ∏ i ∈ P, (1 + w i) :=
  squareclass_pivot_weight_bound C P w h0 (fun i _ => h1 i) hinj

end

#print axioms squareclass_support_weight_le_pivot
#print axioms squareclass_pivot_weight_bound
#print axioms squareclass_pivot_weight_bound_unit_interval

end SemiprimeDiscussion
