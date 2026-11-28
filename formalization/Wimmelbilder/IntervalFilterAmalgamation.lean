import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Fin

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual pointwise Boolean pooling on a finite ordered domain.
The domain and boundary sets are mathematical objects, not an instruction
to enumerate an exponentially long arithmetic interval. -/

/-- The actual conjunction of the selected filters at one common point. -/
noncomputable def pooledIntervalFilter {I X : Type*}
    (filters : Finset I) (mask : I → X → Bool) (x : X) : Bool := by
  classical
  exact decide (∀ i ∈ filters, mask i x = true)

/-- Internal adjacent boundaries of a Boolean mask on the ordered points
0,...,n. The common external endpoints are not counted by this set. -/
def intervalFilterBoundary {n : ℕ} (mask : Fin (n + 1) → Bool) : Finset (Fin n) :=
  Finset.univ.filter (fun i => mask i.castSucc ≠ mask i.succ)

theorem pooled_interval_filter_true_iff
    {I X : Type*} (filters : Finset I) (mask : I → X → Bool) (x : X) :
    pooledIntervalFilter filters mask x = true ↔
      ∀ i ∈ filters, mask i x = true := by
  classical
  simp [pooledIntervalFilter]

/-- A retained point survives the actual conjunction. -/
theorem pooled_interval_filter_preserves_point
    {I X : Type*} (filters : Finset I) (mask : I → X → Bool) (x : X)
    (hx : ∀ i ∈ filters, mask i x = true) :
    pooledIntervalFilter filters mask x = true :=
  (pooled_interval_filter_true_iff filters mask x).mpr hx

/-- Pooling can only remove points from each selected filter. -/
theorem pooled_interval_filter_retained_in_each
    {I X : Type*} (filters : Finset I) (mask : I → X → Bool) (x : X)
    (hx : pooledIntervalFilter filters mask x = true)
    (i : I) (hi : i ∈ filters) : mask i x = true :=
  (pooled_interval_filter_true_iff filters mask x).mp hx i hi

/-- Equal input bits at two points force equal pooled bits there. -/
theorem pooled_interval_filter_eq_of_component_eq
    {I X : Type*} (filters : Finset I) (mask : I → X → Bool) (x y : X)
    (hxy : ∀ i ∈ filters, mask i x = mask i y) :
    pooledIntervalFilter filters mask x = pooledIntervalFilter filters mask y := by
  apply Bool.eq_iff_iff.mpr
  rw [pooled_interval_filter_true_iff, pooled_interval_filter_true_iff]
  constructor
  · intro hx i hi
    rw [← hxy i hi]
    exact hx i hi
  · intro hy i hi
    rw [hxy i hi]
    exact hy i hi

/-- Every change of the actual conjunction comes from a change in a
selected input mask. No boundary-inclusion premise is supplied. -/
theorem pooled_interval_filter_boundary_witness
    {I : Type*} {n : ℕ} (filters : Finset I)
    (mask : I → Fin (n + 1) → Bool) (edge : Fin n)
    (hedge : edge ∈ intervalFilterBoundary (pooledIntervalFilter filters mask)) :
    ∃ i ∈ filters, edge ∈ intervalFilterBoundary (mask i) := by
  classical
  have hneq : pooledIntervalFilter filters mask edge.castSucc ≠
      pooledIntervalFilter filters mask edge.succ :=
    (Finset.mem_filter.mp hedge).2
  by_contra hnone
  apply hneq
  apply pooled_interval_filter_eq_of_component_eq
  intro i hi
  by_contra hchange
  exact hnone ⟨i, hi, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hchange⟩⟩

theorem pooled_interval_filter_boundary_subset
    {I : Type*} {n : ℕ} (filters : Finset I)
    (mask : I → Fin (n + 1) → Bool) :
    intervalFilterBoundary (pooledIntervalFilter filters mask) ⊆
      filters.biUnion (fun i => intervalFilterBoundary (mask i)) := by
  classical
  intro edge hedge
  obtain ⟨i, hi, he⟩ := pooled_interval_filter_boundary_witness filters mask edge hedge
  exact Finset.mem_biUnion.mpr ⟨i, hi, he⟩

/-- Additive, rather than multiplicative, internal boundary count. -/
theorem pooled_interval_filter_boundary_card_le
    {I : Type*} {n : ℕ} (filters : Finset I)
    (mask : I → Fin (n + 1) → Bool) :
    (intervalFilterBoundary (pooledIntervalFilter filters mask)).card ≤
      ∑ i ∈ filters, (intervalFilterBoundary (mask i)).card := by
  classical
  exact (Finset.card_le_card (pooled_interval_filter_boundary_subset filters mask)).trans
    Finset.card_biUnion_le

/-- The pooled support is the exact intersection, not merely a subset. -/
theorem pooled_interval_filter_support
    {I X : Type*} [DecidableEq I] [Fintype X]
    (filters : Finset I) (mask : I → X → Bool) :
    Finset.univ.filter (fun x => pooledIntervalFilter filters mask x = true) =
      Finset.univ.filter (fun x => ∀ i ∈ filters, mask i x = true) := by
  classical
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and,
    pooled_interval_filter_true_iff]

#print axioms pooled_interval_filter_true_iff
#print axioms pooled_interval_filter_preserves_point
#print axioms pooled_interval_filter_retained_in_each
#print axioms pooled_interval_filter_eq_of_component_eq
#print axioms pooled_interval_filter_boundary_witness
#print axioms pooled_interval_filter_boundary_subset
#print axioms pooled_interval_filter_boundary_card_le
#print axioms pooled_interval_filter_support

end SemiprimeDiscussion
