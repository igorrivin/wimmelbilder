import Wimmelbilder.BooleanCarries.TwoPointIsolation
import Mathlib.Data.Finset.Lattice.Lemmas

namespace SemiprimeDiscussion

/-! Finite-set cores of prefix-parity isolation. A block family, its
    disjointness/coverage, and the support/count assumptions are supplied.
    These statements do not construct dyadic blocks, evaluate arithmetic
    prefix counts, or formalize a complete factoring algorithm. -/

/-- A disjoint indexed cover of a count-one support has exactly one block
    with odd support count. Blocks may contain points outside the support. -/
theorem count_one_support_unique_odd_block
    {A I : Type*} [DecidableEq A] [DecidableEq I]
    (support : Finset A) (indices : Finset I) (blocks : I → Finset A)
    (hone : support.card = 1)
    (hcover : ∀ x ∈ support, ∃ i ∈ indices, x ∈ blocks i)
    (hdisjoint : ∀ i ∈ indices, ∀ j ∈ indices,
      i ≠ j → Disjoint (blocks i) (blocks j)) :
    ∃! i, i ∈ indices ∧ ((support ∩ blocks i).card : ZMod 2) = 1 := by
  obtain ⟨p, rfl⟩ := Finset.card_eq_one.mp hone
  obtain ⟨i, hi, hpi⟩ := hcover p (by simp)
  have hparity : ∀ j,
      ((({p} : Finset A) ∩ blocks j).card : ZMod 2) = 1 ↔ p ∈ blocks j := by
    intro j
    by_cases hp : p ∈ blocks j <;> simp [hp]
  refine ⟨i, ⟨hi, (hparity i).mpr hpi⟩, ?_⟩
  intro j hj
  have hpj := (hparity j).mp hj.2
  by_contra hji
  exact (Finset.disjoint_left.mp (hdisjoint j hj.1 i hi hji)) hpj hpi

/-- A public side containing exactly one of two distinguished support
    points has a unique odd block in any supplied disjoint cover. No
    algorithm is assumed to know which of the two points it contains. -/
theorem two_point_side_unique_odd_block
    {A I : Type*} [DecidableEq A] [DecidableEq I]
    (p q : A) (indices : Finset I) (blocks : I → Finset A)
    (side : A → Prop) [DecidablePred side]
    (hside : (side p ∧ ¬ side q) ∨ (¬ side p ∧ side q))
    (hcover : ∀ x ∈ ({p, q} : Finset A), side x →
      ∃ i ∈ indices, x ∈ blocks i)
    (hdisjoint : ∀ i ∈ indices, ∀ j ∈ indices,
      i ≠ j → Disjoint (blocks i) (blocks j)) :
    ∃! i, i ∈ indices ∧
      (((({p, q} : Finset A).filter side) ∩ blocks i).card : ZMod 2) = 1 := by
  have hone : (({p, q} : Finset A).filter side).card = 1 := by
    rcases hside with ⟨hp, hq⟩ | ⟨hp, hq⟩ <;>
      simp [Finset.filter_insert, Finset.filter_singleton, hp, hq]
  apply count_one_support_unique_odd_block _ indices blocks hone
  · intro x hx
    exact hcover x (Finset.mem_filter.mp hx).1 (Finset.mem_filter.mp hx).2
  · exact hdisjoint

/-- Inside a count-one prefix block, parity of the zero child chooses the
    child containing the unique support point. The other child is empty.
    Thus the next prefix retains count one, not merely an odd count. -/
theorem count_one_prefix_choose_branch
    {A : Type*} [DecidableEq A]
    (support : Finset A) (bit : A → Bool) (hone : support.card = 1) :
    let choice : Bool :=
      if ((support.filter (fun x => bit x = false)).card : ZMod 2) = 1
      then false else true
    support.filter (fun x => bit x = choice) = support ∧
      support.filter (fun x => bit x ≠ choice) = ∅ := by
  obtain ⟨p, rfl⟩ := Finset.card_eq_one.mp hone
  cases h : bit p <;> simp [Finset.filter_singleton, h]

#print axioms count_one_support_unique_odd_block
#print axioms two_point_side_unique_odd_block
#print axioms count_one_prefix_choose_branch

end SemiprimeDiscussion
