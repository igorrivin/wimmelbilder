import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

/-! Unary parity queries on a two-point solution set. Coordinates may be
    only the externally meaningful first-factor bits; internal assignment
    wires need not be queried. Distinct coordinate images are an explicit
    premise. No efficient parity evaluator, semiprime classification, or
    query-cost model is supplied by these finite identities. -/

variable {Assignment I : Type*} [DecidableEq Assignment]

omit [DecidableEq Assignment] in
/-- The two branches of any Boolean query partition a finite solution set. -/
theorem boolean_pin_card_partition (solutions : Finset Assignment)
    (bit : Assignment → Bool) :
    (solutions.filter (fun x => bit x = false)).card +
      (solutions.filter (fun x => bit x = true)).card = solutions.card := by
  simpa only [Bool.not_eq_false] using
    Finset.card_filter_add_card_filter_not (s := solutions) (fun x => bit x = false)

omit [DecidableEq Assignment] in
/-- The same partition identity for parity counts, for any number of
    solutions and without a uniqueness premise. -/
theorem boolean_pin_parity_partition (solutions : Finset Assignment)
    (bit : Assignment → Bool) :
    ((solutions.filter (fun x => bit x = false)).card : ZMod 2) +
      ((solutions.filter (fun x => bit x = true)).card : ZMod 2) =
      (solutions.card : ZMod 2) := by
  rw [← Nat.cast_add, boolean_pin_card_partition]

omit [DecidableEq Assignment] in
/-- If a solution set has odd count, query its zero branch. Choose zero
    when that answer is odd and otherwise choose one. The retained set
    still has odd count, even if it contains many solutions. -/
theorem odd_solution_choose_branch (solutions : Finset Assignment)
    (bit : Assignment → Bool) (hodd : (solutions.card : ZMod 2) = 1) :
    let choice : Bool :=
      if ((solutions.filter (fun x => bit x = false)).card : ZMod 2) = 1
      then false else true
    ((solutions.filter (fun x => bit x = choice)).card : ZMod 2) = 1 := by
  dsimp only
  by_cases hzeroBranch : ((solutions.filter (fun x => bit x = false)).card : ZMod 2) = 1
  · rw [ite_eq_left hzeroBranch]
    exact hzeroBranch
  · rw [ite_eq_right hzeroBranch]
    have hbinary : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
    have hzero : ((solutions.filter (fun x => bit x = false)).card : ZMod 2) = 0 :=
      (hbinary _).resolve_right hzeroBranch
    simpa [hzero, hodd] using boolean_pin_parity_partition solutions bit

/-- The parity of the one-pin count on two distinct assignments is the sum
    of their two coordinate bits. -/
theorem two_point_pin_parity (p q : Assignment) (hpq : p ≠ q)
    (coordinate : Assignment → I → Bool) (i : I) :
    ((({p, q} : Finset Assignment).filter (fun x => coordinate x i = true)).card : ZMod 2) =
      (Bool.toNat (coordinate p i) : ZMod 2) +
      (Bool.toNat (coordinate q i) : ZMod 2) := by
  cases hp : coordinate p i <;> cases hq : coordinate q i <;>
    simp [Finset.filter_insert, Finset.filter_singleton, hp, hq, hpq]
  decide

/-- A differing Boolean coordinate makes the one-pin solution set exactly
    one of the original points, not merely a set of odd cardinality. -/
theorem differing_coordinate_isolates (p q : Assignment) (hpq : p ≠ q)
    (coordinate : Assignment → I → Bool) (i : I)
    (hdiff : coordinate p i ≠ coordinate q i) :
    (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {p}) ∨
      (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {q}) := by
  cases hp : coordinate p i <;> cases hq : coordinate q i <;>
    simp_all [Finset.filter_insert, Finset.filter_singleton]

/-- Any pin observed to have odd count isolates one of the two points.
    Thus a search may stop at its first odd answer without knowing a
    differing coordinate in advance. -/
theorem two_point_odd_pin_isolates (p q : Assignment) (hpq : p ≠ q)
    (coordinate : Assignment → I → Bool) (i : I)
    (hodd : ((({p, q} : Finset Assignment).filter
      (fun x => coordinate x i = true)).card : ZMod 2) = 1) :
    (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {p}) ∨
      (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {q}) := by
  have htwo : (2 : ZMod 2) = 0 := by decide
  cases hp : coordinate p i <;> cases hq : coordinate q i <;>
    simp_all [Finset.filter_insert, Finset.filter_singleton]

/-- Distinct coordinate vectors have a coordinate that isolates one point
    by a single pin to one. The index type need not be finite for this
    existence theorem; finiteness is needed for bounded exhaustive search. -/
theorem two_point_isolating_coordinate (p q : Assignment) (hpq : p ≠ q)
    (coordinate : Assignment → I → Bool)
    (himages : coordinate p ≠ coordinate q) :
    ∃ i : I,
      (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {p}) ∨
      (({p, q} : Finset Assignment).filter (fun x => coordinate x i = true) = {q}) := by
  classical
  have hdiff : ∃ i : I, coordinate p i ≠ coordinate q i := by
    by_contra h
    apply himages
    funext i
    by_contra hi
    exact h ⟨i, hi⟩
  obtain ⟨i, hi⟩ := hdiff
  exact ⟨i, differing_coordinate_isolates p q hpq coordinate i hi⟩

/-- In particular, some unary pin has parity one on the two-point set. -/
theorem two_point_exists_odd_pin (p q : Assignment) (hpq : p ≠ q)
    (coordinate : Assignment → I → Bool)
    (himages : coordinate p ≠ coordinate q) :
    ∃ i : I,
      ((({p, q} : Finset Assignment).filter (fun x => coordinate x i = true)).card : ZMod 2) = 1 := by
  obtain ⟨i, hi | hi⟩ := two_point_isolating_coordinate p q hpq coordinate himages
  · exact ⟨i, by rw [hi]; simp⟩
  · exact ⟨i, by rw [hi]; simp⟩

omit [DecidableEq Assignment] in
/-- After isolation, the parity of a second unary pin reads its coordinate
    bit exactly. No further prefix or comparison constraint is needed. -/
theorem singleton_pin_parity (x : Assignment)
    (coordinate : Assignment → I → Bool) (i : I) :
    ((({x} : Finset Assignment).filter (fun y => coordinate y i = true)).card : ZMod 2) =
      (Bool.toNat (coordinate x i) : ZMod 2) := by
  cases h : coordinate x i <;> simp [Finset.filter_singleton, h]

omit [DecidableEq Assignment] in
/-- The same exact bit readout with an already acquired isolating pin on
    an arbitrary supplied finite solution set. -/
theorem isolated_solution_bit_parity (solutions : Finset Assignment)
    (pin : Assignment → Prop) [DecidablePred pin]
    (x : Assignment) (hisolate : solutions.filter pin = {x})
    (coordinate : Assignment → I → Bool) (i : I) :
    (((solutions.filter pin).filter (fun y => coordinate y i = true)).card : ZMod 2) =
      (Bool.toNat (coordinate x i) : ZMod 2) := by
  rw [hisolate]
  exact singleton_pin_parity x coordinate i

#print axioms boolean_pin_card_partition
#print axioms boolean_pin_parity_partition
#print axioms odd_solution_choose_branch
#print axioms two_point_pin_parity
#print axioms differing_coordinate_isolates
#print axioms two_point_odd_pin_isolates
#print axioms two_point_isolating_coordinate
#print axioms two_point_exists_odd_pin
#print axioms singleton_pin_parity
#print axioms isolated_solution_bit_parity

end SemiprimeDiscussion
