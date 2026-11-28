import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! An actual function constant on source-label fibers cannot be supported
on a candidate set without vanishing on every fiber that reaches outside
that set. The counting statements use finite disjoint atoms or genuine
label fibers. No rank, arithmetic readout or complexity premise is hidden
in these finite support identities. -/

def sourceAtomCovered {X I : Type*} (label : X → I) (C : Set X) (i : I) : Prop :=
  ∀ x, label x = i → x ∈ C

section Rows

variable {X Y I J V : Type*} [Zero V]

/-- A concrete outside point in the same source atom forces the entire
target row to vanish. No target partition or finiteness is required. -/
theorem atom_row_zero_of_outside_witness
    (label : X → I) (C : Set X) (Q : X → Y → V)
    (hAtom : ∀ x z y, label x = label z → Q x y = Q z y)
    (hOutside : ∀ z, z ∉ C → ∀ y, Q z y = 0)
    (x z : X) (hLabel : label x = label z) (hz : z ∉ C) :
    ∀ y, Q x y = 0 := by
  intro y
  rw [hAtom x z y hLabel]
  exact hOutside z hz y

theorem nonzero_row_atom_is_covered
    (label : X → I) (C : Set X) (Q : X → Y → V)
    (hAtom : ∀ x z y, label x = label z → Q x y = Q z y)
    (hOutside : ∀ z, z ∉ C → ∀ y, Q z y = 0)
    (x : X) (y : Y) (hNonzero : Q x y ≠ 0) :
    sourceAtomCovered label C (label x) := by
  intro z hz
  by_contra hzC
  exact hNonzero (atom_row_zero_of_outside_witness label C Q hAtom hOutside
    x z hz.symm hzC y)

theorem atom_row_zero_of_not_covered
    (label : X → I) (C : Set X) (Q : X → Y → V)
    (hAtom : ∀ x z y, label x = label z → Q x y = Q z y)
    (hOutside : ∀ z, z ∉ C → ∀ y, Q z y = 0)
    (x : X) (hx : ¬ sourceAtomCovered label C (label x)) :
    ∀ y, Q x y = 0 := by
  intro y
  by_contra hNonzero
  exact hx (nonzero_row_atom_is_covered label C Q hAtom hOutside x y hNonzero)

/-- An exact function identity, not merely a cardinality assertion. -/
theorem atom_row_eq_covered_restriction
    (label : X → I) (C : Set X) [DecidablePred (sourceAtomCovered label C)]
    (Q : X → Y → V)
    (hAtom : ∀ x z y, label x = label z → Q x y = Q z y)
    (hOutside : ∀ z, z ∉ C → ∀ y, Q z y = 0) :
    ∀ x y, Q x y =
      if sourceAtomCovered label C (label x) then Q x y else 0 := by
  classical
  intro x y
  by_cases hx : sourceAtomCovered label C (label x)
  · simp [hx]
  · simpa [hx] using atom_row_zero_of_not_covered label C Q hAtom hOutside x hx y

/-- Actual source and target label maps instantiate atom constancy directly. -/
theorem labelled_matrix_zero_of_not_covered
    (source : X → I) (target : Y → J) (C : Set X) (matrix : I → J → V)
    (hOutside : ∀ x, x ∉ C → ∀ y, matrix (source x) (target y) = 0)
    (x : X) (hx : ¬ sourceAtomCovered source C (source x)) :
    ∀ y, matrix (source x) (target y) = 0 := by
  apply atom_row_zero_of_not_covered source C
    (fun x y => matrix (source x) (target y)) ?_ hOutside x hx
  intro u v y huv
  rw [huv]

end Rows

section Differences

variable {X Y I V : Type*} [AddCommGroup V]

/-- If a local relation's readable remainder has candidate support, then
outside covered atoms the original row already equals its zero/premise
part. The names do not assume those latter parts have known values. -/
theorem atom_relation_reduces_on_uncovered
    (label : X → I) (C : Set X) (D Z P : X → Y → V)
    (hD : ∀ x z y, label x = label z → D x y = D z y)
    (hZ : ∀ x z y, label x = label z → Z x y = Z z y)
    (hP : ∀ x z y, label x = label z → P x y = P z y)
    (hOutside : ∀ x, x ∉ C → ∀ y, D x y - Z x y - P x y = 0)
    (x : X) (hx : ¬ sourceAtomCovered label C (label x)) :
    ∀ y, D x y = Z x y + P x y := by
  have hAtom : ∀ u v y, label u = label v →
      D u y - Z u y - P u y = D v y - Z v y - P v y := by
    intro u v y huv
    rw [hD u v y huv, hZ u v y huv, hP u v y huv]
  intro y
  have hZero := atom_row_zero_of_not_covered label C
    (fun u y => D u y - Z u y - P u y) hAtom hOutside x hx y
  have hDP : D x y - Z x y = P x y := sub_eq_zero.mp hZero
  exact (sub_eq_iff_eq_add.mp hDP).trans (add_comm _ _)

end Differences

section FiniteCounts

variable {X I : Type*}

/-- Label fibers are disjoint by construction, so their cardinalities
sum to the cardinality of their actual union inside the supplied pool. -/
theorem covered_label_fiber_card_sum_le
    [DecidableEq I]
    (points : Finset X) (labels : Finset I) (label : X → I) (C : Finset X)
    (hCovered : ∀ i ∈ labels, ∀ x ∈ points, label x = i → x ∈ C) :
    (∑ i ∈ labels, (points.filter (fun x => label x = i)).card) ≤ C.card := by
  rw [Finset.sum_card_fiberwise_eq_card_filter points labels label]
  apply Finset.card_le_card
  intro x hx
  obtain ⟨hxp, hxl⟩ := Finset.mem_filter.mp hx
  exact hCovered (label x) hxl x hxp rfl

/-- The same count for an explicitly supplied pairwise disjoint atom
family. A duplicated point cannot be charged once for each atom. -/
theorem disjoint_covered_atoms_card_sum_le
    [DecidableEq X]
    (labels : Finset I) (atoms : I → Finset X) (C : Finset X)
    (hDisjoint : (labels : Set I).PairwiseDisjoint atoms)
    (hCovered : ∀ i ∈ labels, atoms i ⊆ C) :
    (∑ i ∈ labels, (atoms i).card) ≤ C.card := by
  rw [← Finset.card_biUnion hDisjoint]
  apply Finset.card_le_card
  intro x hx
  obtain ⟨i, hi, hxi⟩ := Finset.mem_biUnion.mp hx
  exact hCovered i hi hxi

variable [Fintype X]

noncomputable def coveredAtomPoints (label : X → I) (C : Finset X) : Finset X := by
  classical
  exact Finset.univ.filter (fun x => sourceAtomCovered label (C : Set X) (label x))

theorem covered_atom_points_subset (label : X → I) (C : Finset X) :
    coveredAtomPoints label C ⊆ C := by
  classical
  intro x hx
  have hCovered := (Finset.mem_filter.mp hx).2
  exact hCovered x rfl

theorem covered_atom_points_card_le (label : X → I) (C : Finset X) :
    (coveredAtomPoints label C).card ≤ C.card :=
  Finset.card_le_card (covered_atom_points_subset label C)

/-- A supplied finite candidate bound transfers to the entire collection
of covered source points, without an assumed rank or probability bound. -/
theorem covered_atom_points_card_le_bound
    (label : X → I) (C : Finset X) (B : ℕ) (hC : C.card ≤ B) :
    (coveredAtomPoints label C).card ≤ B :=
  (covered_atom_points_card_le label C).trans hC

end FiniteCounts

#print axioms atom_row_zero_of_outside_witness
#print axioms nonzero_row_atom_is_covered
#print axioms atom_row_zero_of_not_covered
#print axioms atom_row_eq_covered_restriction
#print axioms labelled_matrix_zero_of_not_covered
#print axioms atom_relation_reduces_on_uncovered
#print axioms covered_label_fiber_card_sum_le
#print axioms disjoint_covered_atoms_card_sum_le
#print axioms covered_atom_points_subset
#print axioms covered_atom_points_card_le
#print axioms covered_atom_points_card_le_bound

end SemiprimeDiscussion
