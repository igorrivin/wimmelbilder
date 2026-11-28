import Wimmelbilder.KnownRowTransport
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual finite one-hot observations, their exact semantic readout, and
the linear-map identity that prevents a repeated local closure from adding
more relations. The arithmetic identification of the unique source event
with the smaller prime remains an explicit separate obligation. -/

def oneHotVector {I : Type*} [DecidableEq I] (i : I) : I → ZMod 2 :=
  fun j => if j = i then 1 else 0

def oneHotPairing {I : Type*} [Fintype I]
    (w z : I → ZMod 2) : ZMod 2 := ∑ i, w i * z i

noncomputable def oneHotCandidates {I R : Type*} [Fintype I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) : Finset I := by
  classical
  exact Finset.univ.filter (fun i => ∀ r, rows r i = values r)

def oneHotObservations {I R : Type*} [Fintype I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2)
    (z : I → ZMod 2) : Prop :=
  ∀ r, oneHotPairing (rows r) z = values r

/-- A unique actual event in a finite source, assigned to cells by a
label map, gives one-hot cell counts. This is a cardinality computation,
not a premise that the count vector is already one-hot. -/
theorem unique_event_cell_count_onehot
    {X I : Type*} [Fintype X] [DecidableEq I]
    (event : X → Prop) [DecidablePred event] (label : X → I) (point : X)
    (hunique : ∀ x, event x ↔ x = point) (i : I) :
    ((Finset.univ.filter (fun x => event x ∧ label x = i)).card : ZMod 2) =
      oneHotVector (label point) i := by
  classical
  by_cases hi : label point = i
  · have hs : Finset.univ.filter (fun x => event x ∧ label x = i) = {point} := by
      ext x
      simp only [Finset.mem_filter, Finset.mem_univ, true_and,
        hunique, Finset.mem_singleton]
      exact ⟨And.left, fun hx => ⟨hx, hx ▸ hi⟩⟩
    rw [hs]
    simp [oneHotVector, hi]
  · have hs : Finset.univ.filter (fun x => event x ∧ label x = i) = ∅ := by
      ext x
      simp only [Finset.mem_filter, Finset.mem_univ, true_and,
        hunique, Finset.notMem_empty, iff_false, not_and]
      intro hx
      exact hx ▸ hi
    rw [hs]
    simp [oneHotVector, Ne.symm hi]

theorem onehot_pairing_unit
    {I : Type*} [Fintype I] [DecidableEq I]
    (w : I → ZMod 2) (i : I) :
    oneHotPairing w (oneHotVector i) = w i := by
  simp [oneHotPairing, oneHotVector]

/-- Candidate signatures characterize all feasible actual one-hot
vectors; no other binary vector is silently assumed to be one-hot. -/
theorem onehot_observations_iff_candidate
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) (i : I) :
    oneHotObservations rows values (oneHotVector i) ↔
      i ∈ oneHotCandidates rows values := by
  classical
  simp [oneHotObservations, onehot_pairing_unit, oneHotCandidates]

theorem onehot_feasible_vectors_exact
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) (z : I → ZMod 2) :
    ((∃ i, z = oneHotVector i) ∧ oneHotObservations rows values z) ↔
      ∃ i ∈ oneHotCandidates rows values, z = oneHotVector i := by
  constructor
  · rintro ⟨⟨i, rfl⟩, hz⟩
    exact ⟨i, (onehot_observations_iff_candidate rows values i).mp hz, rfl⟩
  · rintro ⟨i, hi, rfl⟩
    exact ⟨⟨i, rfl⟩, (onehot_observations_iff_candidate rows values i).mpr hi⟩

theorem onehot_consistency_nonempty
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) (i : I)
    (hi : oneHotObservations rows values (oneHotVector i)) :
    (oneHotCandidates rows values).Nonempty :=
  ⟨i, (onehot_observations_iff_candidate rows values i).mp hi⟩

/-- Exact semantic readability is constancy on the candidate set. The
left side quantifies the actual finite dot product on all feasible
one-hot vectors, rather than assuming the requested value. -/
theorem onehot_readout_iff_constant
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2)
    (w : I → ZMod 2) (answer : ZMod 2) :
    (∀ z, (∃ i, z = oneHotVector i) → oneHotObservations rows values z →
      oneHotPairing w z = answer) ↔
    (∀ i ∈ oneHotCandidates rows values, w i = answer) := by
  constructor
  · intro hall i hi
    have hz := hall (oneHotVector i) ⟨i, rfl⟩
      ((onehot_observations_iff_candidate rows values i).mpr hi)
    simpa only [onehot_pairing_unit] using hz
  · rintro hconst z ⟨i, rfl⟩ hz
    rw [onehot_pairing_unit]
    exact hconst i ((onehot_observations_iff_candidate rows values i).mp hz)

/-- An excluded coordinate is zero for every feasible one-hot vector. -/
theorem onehot_excluded_coordinate_zero
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2)
    (z : I → ZMod 2) (hz : ∃ i, z = oneHotVector i)
    (hobs : oneHotObservations rows values z) (j : I)
    (hj : j ∉ oneHotCandidates rows values) : z j = 0 := by
  rcases hz with ⟨i, rfl⟩
  have hi := (onehot_observations_iff_candidate rows values i).mp hobs
  have hji : j ≠ i := by
    intro heq
    exact hj (heq ▸ hi)
  simp [oneHotVector, hji]

/-- Adding every excluded-coordinate zero leaves exactly the same
candidate set. This equality concerns feasible one-hot observations. -/
theorem onehot_excluded_zeros_preserve_candidates
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) (i : I) :
    (oneHotObservations rows values (oneHotVector i) ∧
      ∀ j ∉ oneHotCandidates rows values,
        oneHotPairing (oneHotVector j) (oneHotVector i) = 0) ↔
      i ∈ oneHotCandidates rows values := by
  constructor
  · intro h
    exact (onehot_observations_iff_candidate rows values i).mp h.1
  · intro hi
    have hobs := (onehot_observations_iff_candidate rows values i).mpr hi
    refine ⟨hobs, ?_⟩
    intro j hj
    rw [onehot_pairing_unit]
    have hij : i ≠ j := by
      intro heq
      exact hj (heq ▸ hi)
    simp [oneHotVector, hij]

/-- Two surviving unequal query values are explicit formal alternatives.
No claim is made that both vectors are realized by inverse graphs. -/
theorem onehot_distinct_candidates_witness_ambiguity
    {I R : Type*} [Fintype I] [DecidableEq I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) (w : I → ZMod 2)
    (i j : I) (hi : i ∈ oneHotCandidates rows values)
    (hj : j ∈ oneHotCandidates rows values) (hij : w i ≠ w j) :
    ∃ z z', oneHotObservations rows values z ∧
      oneHotObservations rows values z' ∧
      (∃ k, z = oneHotVector k) ∧ (∃ k, z' = oneHotVector k) ∧
      oneHotPairing w z ≠ oneHotPairing w z' := by
  refine ⟨oneHotVector i, oneHotVector j,
    (onehot_observations_iff_candidate rows values i).mpr hi,
    (onehot_observations_iff_candidate rows values j).mpr hj,
    ⟨i, rfl⟩, ⟨j, rfl⟩, ?_⟩
  simpa only [onehot_pairing_unit] using hij

def oneHotZeroOn {I : Type*} (J : Set I) : Submodule (ZMod 2) (I → ZMod 2) where
  carrier := {w | ∀ i ∈ J, w i = 0}
  zero_mem' := by simp
  add_mem' := by
    intro a b ha hb i hi
    simp [ha i hi, hb i hi]
  smul_mem' := by
    intro c a ha i hi
    simp [ha i hi]

def oneHotConstantOn {I : Type*} (J : Set I) :
    Submodule (ZMod 2) (I → ZMod 2) where
  carrier := {w | ∀ i ∈ J, ∀ j ∈ J, w i = w j}
  zero_mem' := by simp
  add_mem' := by
    intro a b ha hb i hi j hj
    simp [ha i hi j hj, hb i hi j hj]
  smul_mem' := by
    intro c a ha i hi j hj
    simp [ha i hi j hj]

/-- The zero-on-candidates space is exactly the span of excluded unit
coordinates; the reverse inclusion expands the actual finite vector. -/
theorem onehot_excluded_units_span
    {I : Type*} [Fintype I] [DecidableEq I] (J : Set I) :
    Submodule.span (ZMod 2) {w | ∃ i ∉ J, w = oneHotVector i} =
      oneHotZeroOn J := by
  classical
  apply le_antisymm
  · apply Submodule.span_le.mpr
    rintro w ⟨i, hi, rfl⟩ j hj
    have hji : j ≠ i := by
      intro heq
      exact hi (heq ▸ hj)
    simp [oneHotVector, hji]
  · intro w hw
    have hsum : w = ∑ i : I, w i • oneHotVector i := by
      funext j
      simp [oneHotVector, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [hsum]
    apply Submodule.sum_mem
    intro i _
    by_cases hi : i ∈ J
    · have hzero : w i = 0 := hw i hi
      simp [hzero]
    · exact Submodule.smul_mem _ (w i) (Submodule.subset_span ⟨i, hi, rfl⟩)

/-- All semantically readable vectors are a constant vector plus an
excluded-coordinate vector. The construction uses a candidate point;
the empty-set case is handled separately, not as a numerical answer. -/
theorem onehot_constant_space_eq
    {I : Type*} (J : Set I) :
    oneHotConstantOn J =
      Submodule.span (ZMod 2) {fun _ : I => (1 : ZMod 2)} ⊔ oneHotZeroOn J := by
  classical
  apply le_antisymm
  · intro w hw
    by_cases hJ : J.Nonempty
    · obtain ⟨i, hi⟩ := hJ
      refine Submodule.mem_sup.mpr ⟨w i • (fun _ : I => (1 : ZMod 2)),
        Submodule.smul_mem _ (w i) (Submodule.subset_span (Set.mem_singleton _)),
        w - w i • (fun _ : I => (1 : ZMod 2)), ?_, ?_⟩
      · intro j hj
        change w j - w i * 1 = 0
        rw [mul_one, hw j hj i hi, sub_self]
      · rw [← add_sub_assoc, add_comm, add_sub_cancel_right]
    · apply Submodule.mem_sup_right
      intro i hi
      exact False.elim (hJ ⟨i, hi⟩)
  · apply sup_le
    · apply Submodule.span_le.mpr
      rintro w rfl i hi j hj
      rfl
    · intro w hw i hi j hj
      rw [hw i hi, hw j hj]

/-- The common value is unique only when an actual candidate remains. -/
theorem onehot_constant_value_unique
    {I : Type*} (J : Set I) (hJ : J.Nonempty) (w : I → ZMod 2)
    (a b : ZMod 2) (ha : ∀ i ∈ J, w i = a) (hb : ∀ i ∈ J, w i = b) : a = b := by
  obtain ⟨i, hi⟩ := hJ
  exact (ha i hi).symm.trans (hb i hi)

/-- The observed signature equations themselves put every acquired
linear combination in the constant-on-candidates space. -/
theorem onehot_relation_span_constant
    {I R : Type*} [Fintype I]
    (rows : R → I → ZMod 2) (values : R → ZMod 2) :
    Submodule.span (ZMod 2) (Set.range rows) ≤
      oneHotConstantOn (↑(oneHotCandidates rows values) : Set I) := by
  classical
  apply Submodule.span_le.mpr
  rintro w ⟨r, rfl⟩ i hi j hj
  change i ∈ oneHotCandidates rows values at hi
  change j ∈ oneHotCandidates rows values at hj
  have hi' : ∀ s, rows s i = values s := by
    simpa only [oneHotCandidates, Finset.mem_filter, Finset.mem_univ, true_and] using hi
  have hj' : ∀ s, rows s j = values s := by
    simpa only [oneHotCandidates, Finset.mem_filter, Finset.mem_univ, true_and] using hj
  exact (hi' r).trans (hj' r).symm

/-- Once the original complete local relation space contains the promise
vector and is constant on candidates, adjoining excluded coordinates
already gives every semantic query. No repeated closure is needed. -/
theorem onehot_complete_relation_closure
    {I : Type*} (J : Set I) (L : Submodule (ZMod 2) (I → ZMod 2))
    (hL : L ≤ oneHotConstantOn J)
    (hOne : (fun _ : I => (1 : ZMod 2)) ∈ L) :
    L ⊔ oneHotZeroOn J = oneHotConstantOn J := by
  apply le_antisymm
  · apply sup_le hL
    intro w hw i hi j hj
    rw [hw i hi, hw j hj]
  · rw [onehot_constant_space_eq]
    apply sup_le
    · apply le_trans (Submodule.span_le.mpr ?_) le_sup_left
      rintro w rfl
      exact hOne
    · exact le_sup_right

/-- Exact preimage identity, with no injectivity hypothesis. The proof
constructs x-e in the old preimage from an actual image decomposition. -/
theorem linear_preimage_adjoin_image
    {R X Y : Type*} [CommRing R] [AddCommGroup X] [Module R X]
    [AddCommGroup Y] [Module R Y]
    (D : X →ₗ[R] Y) (A : Submodule R Y) (E : Submodule R X) :
    Submodule.comap D (A ⊔ Submodule.map D E) = Submodule.comap D A ⊔ E := by
  ext x
  constructor
  · intro hx
    obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp hx
    obtain ⟨e, he, rfl⟩ := Submodule.mem_map.mp hb
    refine Submodule.mem_sup.mpr ⟨x - e, ?_, e, he, sub_add_cancel x e⟩
    change D (x - e) ∈ A
    rw [map_sub, ← hab, add_sub_cancel_right]
    exact ha
  · intro hx
    obtain ⟨a, ha, e, he, rfl⟩ := Submodule.mem_sup.mp hx
    change D (a + e) ∈ A ⊔ Submodule.map D E
    rw [map_add]
    exact Submodule.add_mem_sup ha (Submodule.mem_map_of_mem he)

/-- Combining the preimage identity with the actual semantic space
proves saturation on the unchanged local coefficient family. -/
theorem onehot_preimage_closure_saturated
    {I Y : Type*} [AddCommGroup Y] [Module (ZMod 2) Y]
    (D : (I → ZMod 2) →ₗ[ZMod 2] Y) (A : Submodule (ZMod 2) Y)
    (J : Set I) (hL : Submodule.comap D A ≤ oneHotConstantOn J)
    (hOne : D (fun _ : I => (1 : ZMod 2)) ∈ A) :
    Submodule.comap D (A ⊔ Submodule.map D (oneHotZeroOn J)) =
      oneHotConstantOn J := by
  rw [linear_preimage_adjoin_image]
  exact onehot_complete_relation_closure J _ hL hOne

#print axioms unique_event_cell_count_onehot
#print axioms onehot_pairing_unit
#print axioms onehot_observations_iff_candidate
#print axioms onehot_feasible_vectors_exact
#print axioms onehot_consistency_nonempty
#print axioms onehot_readout_iff_constant
#print axioms onehot_excluded_coordinate_zero
#print axioms onehot_excluded_zeros_preserve_candidates
#print axioms onehot_distinct_candidates_witness_ambiguity
#print axioms onehot_excluded_units_span
#print axioms onehot_constant_space_eq
#print axioms onehot_constant_value_unique
#print axioms onehot_relation_span_constant
#print axioms onehot_complete_relation_closure
#print axioms linear_preimage_adjoin_image
#print axioms onehot_preimage_closure_saturated

end SemiprimeDiscussion
