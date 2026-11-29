import Wimmelbilder.Collars.CollarGramVolume

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-- The actual Euclidean integer quotient defining a fixed affine slab. -/
def fixedSlabSlot (C B D P : ℤ) : ℤ := (C * P + B) / D

abbrev fixedSlabBounds (C B D j P : ℤ) : Prop :=
  D * j ≤ C * P + B ∧ C * P + B < D * (j + 1)

/-- Negative coordinates and negative slot indices are included. -/
theorem fixed_slab_slot_iff (C B D j P : ℤ) (hD : 0 < D) :
    fixedSlabSlot C B D P = j ↔ fixedSlabBounds C B D j P := by
  unfold fixedSlabSlot fixedSlabBounds
  rw [Int.ediv_eq_iff_of_pos hD]
  simp only [mul_add, mul_one, mul_comm]

/-- Gram volume of the actual fiber, using its actual coordinate maps. -/
def fixedSlabGram {I : Type*} [Fintype I] (P Q : I → ℤ) (C B D j : ℤ) : ℤ :=
  collarGramVolume
    (fun i : {i : I // fixedSlabSlot C B D (P i) = j} => P i.1)
    (fun i : {i : I // fixedSlabSlot C B D (P i) = j} => Q i.1)

private theorem fixed_slab_fiber_sum {I : Type*} [Fintype I]
    (P f : I → ℤ) (C B D j : ℤ) :
    (∑ i : {i : I // fixedSlabSlot C B D (P i) = j}, f i.1) =
      ∑ i, if fixedSlabSlot C B D (P i) = j then f i else 0 := by
  classical
  rw [← Finset.sum_filter]
  exact (Finset.sum_subtype _ (by simp) f).symm

/-- The actual fiber Gram is an ordered triple sum on the original labels. -/
theorem fixed_slab_gram_ordered_triples {I : Type*} [Fintype I]
    (P Q : I → ℤ) (C B D j : ℤ) :
    6 * fixedSlabGram P Q C B D j =
      collarTripleSum (fun a b c =>
        if fixedSlabSlot C B D (P a) = j ∧
           fixedSlabSlot C B D (P b) = j ∧
           fixedSlabSlot C B D (P c) = j
        then collarTriangleDet P Q a b c ^ 2 else 0) := by
  classical
  unfold fixedSlabGram
  rw [collar_gram_ordered_triples]
  change (∑ a : {i : I // fixedSlabSlot C B D (P i) = j},
    ∑ b : {i : I // fixedSlabSlot C B D (P i) = j},
    ∑ c : {i : I // fixedSlabSlot C B D (P i) = j},
      collarTriangleDet P Q a.1 b.1 c.1 ^ 2) = _
  have hc (a b : I) := fixed_slab_fiber_sum P
    (fun c => collarTriangleDet P Q a b c ^ 2) C B D j
  simp_rw [hc]
  have hb (a : I) := fixed_slab_fiber_sum P
    (fun b => ∑ c, if fixedSlabSlot C B D (P c) = j
      then collarTriangleDet P Q a b c ^ 2 else 0) C B D j
  simp_rw [hb]
  rw [fixed_slab_fiber_sum P (fun a => ∑ b,
    if fixedSlabSlot C B D (P b) = j then
      ∑ c, if fixedSlabSlot C B D (P c) = j
        then collarTriangleDet P Q a b c ^ 2 else 0 else 0) C B D j]
  unfold collarTripleSum
  apply Finset.sum_congr rfl
  intro a _ha
  by_cases ha : fixedSlabSlot C B D (P a) = j
  · simp only [ha, ↓reduceIte, true_and]
    apply Finset.sum_congr rfl
    intro b _hb
    by_cases hb : fixedSlabSlot C B D (P b) = j <;> simp [hb]
  · simp [ha]

/-- Aggregation preserves all ordered triples, with the true common-slot
and selected-slot tests. The number of slots is not a premise. -/
theorem fixed_slab_gram_aggregate {I : Type*} [Fintype I]
    (P Q : I → ℤ) (C B D : ℤ) (J : Finset ℤ) :
    6 * (∑ j ∈ J, fixedSlabGram P Q C B D j) =
      collarTripleSum (fun a b c =>
        if fixedSlabSlot C B D (P a) ∈ J ∧
           fixedSlabSlot C B D (P b) = fixedSlabSlot C B D (P a) ∧
           fixedSlabSlot C B D (P c) = fixedSlabSlot C B D (P a)
        then collarTriangleDet P Q a b c ^ 2 else 0) := by
  classical
  rw [Finset.mul_sum]
  simp_rw [fixed_slab_gram_ordered_triples]
  unfold collarTripleSum
  calc
    _ = ∑ a, ∑ b, ∑ c, ∑ j ∈ J,
        if fixedSlabSlot C B D (P a) = j ∧
           fixedSlabSlot C B D (P b) = j ∧
           fixedSlabSlot C B D (P c) = j
        then collarTriangleDet P Q a b c ^ 2 else 0 := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro a _ha
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro b _hb
      exact Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro a _ha
      apply Finset.sum_congr rfl
      intro b _hb
      apply Finset.sum_congr rfl
      intro c _hc
      have he : (fun j => if fixedSlabSlot C B D (P a) = j ∧
          fixedSlabSlot C B D (P b) = j ∧ fixedSlabSlot C B D (P c) = j
          then collarTriangleDet P Q a b c ^ 2 else 0) =
          (fun j => if j = fixedSlabSlot C B D (P a) then
            if fixedSlabSlot C B D (P b) = fixedSlabSlot C B D (P a) ∧
               fixedSlabSlot C B D (P c) = fixedSlabSlot C B D (P a)
            then collarTriangleDet P Q a b c ^ 2 else 0 else 0) := by
        funext j
        by_cases hj : j = fixedSlabSlot C B D (P a)
        · subst j
          simp
        · have hj' : fixedSlabSlot C B D (P a) ≠ j := Ne.symm hj
          simp [hj, hj']
      rw [he]
      by_cases ha : fixedSlabSlot C B D (P a) ∈ J <;> simp [ha]

/-- The same acquired statistic has an exact sum over one shared integer
slab label and six actual point coordinates, with only linear slab tests. -/
theorem fixed_slab_gram_linear_encoding {I : Type*} [Fintype I]
    (P Q : I → ℤ) (C B D : ℤ) (hD : 0 < D) (J : Finset ℤ) :
    6 * (∑ j ∈ J, fixedSlabGram P Q C B D j) =
      ∑ j ∈ J, collarTripleSum (fun a b c =>
        if fixedSlabBounds C B D j (P a) ∧
           fixedSlabBounds C B D j (P b) ∧
           fixedSlabBounds C B D j (P c)
        then collarTriangleDet P Q a b c ^ 2 else 0) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _hj
  rw [fixed_slab_gram_ordered_triples]
  simp only [← fixed_slab_slot_iff C B D j _ hD]

#print axioms fixed_slab_slot_iff
#print axioms fixed_slab_gram_ordered_triples
#print axioms fixed_slab_gram_aggregate
#print axioms fixed_slab_gram_linear_encoding

end SemiprimeDiscussion
