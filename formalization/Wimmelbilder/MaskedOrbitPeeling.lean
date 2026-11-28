import Wimmelbilder.InverseInvolutionParity
import Mathlib.Data.Finset.SymmDiff

namespace SemiprimeDiscussion

open scoped symmDiff

set_option autoImplicit false

/-! Exact finite orbit peeling. The unmatched set selects one endpoint
    from each boundary orbit, but need not be smaller than the original
    mask. No cost of finding or representing these sets is supplied. -/

def orbitUnmatched {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X) : Finset X :=
  S.filter (fun x => g x ∉ S)

/-- The matched part cancels except for retained fixed points. -/
theorem masked_orbit_peeling_parity
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    (S.card : ZMod 2) = ((S.filter (fun x => g x = x)).card : ZMod 2) +
      ((orbitUnmatched S g).card : ZMod 2) := by
  have hcard := Finset.card_filter_add_card_filter_not (s := S) (fun x => g x ∈ S)
  have hcast := congrArg (fun n : ℕ => (n : ZMod 2)) hcard
  rw [Nat.cast_add] at hcast
  change ((S.filter (fun x => g x ∈ S)).card : ZMod 2) +
    ((orbitUnmatched S g).card : ZMod 2) = (S.card : ZMod 2) at hcast
  rw [involution_intersection_parity S g hinv] at hcast
  exact hcast.symm

/-- Image membership is pulled back by the same involution. -/
theorem involution_image_membership
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) (x : X) :
    x ∈ S.image g ↔ g x ∈ S := by
  constructor
  · intro hx
    obtain ⟨y, hy, heq⟩ := Finset.mem_image.mp hx
    rw [← heq, hinv y]
    exact hy
  · intro hx
    exact Finset.mem_image.mpr ⟨g x, hx, hinv x⟩

theorem orbit_unmatched_partner_not_mem
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    {x : X} (hx : x ∈ orbitUnmatched S g) :
    g x ∉ orbitUnmatched S g := by
  intro hpartner
  exact (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hpartner).1

theorem orbit_unmatched_image_disjoint
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    Disjoint (orbitUnmatched S g) ((orbitUnmatched S g).image g) := by
  apply Finset.disjoint_left.mpr
  intro x hx himage
  have hgx := (involution_image_membership (orbitUnmatched S g) g hinv x).mp himage
  exact orbit_unmatched_partner_not_mem S g hx hgx

/-- The entire symmetric-difference boundary is the disjoint union of
    the selected unmatched endpoints and their partners. -/
theorem orbit_boundary_eq
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    S ∆ S.image g = orbitUnmatched S g ∪ (orbitUnmatched S g).image g := by
  ext x
  rw [Finset.mem_symmDiff, Finset.mem_union, involution_image_membership S g hinv x,
    involution_image_membership (orbitUnmatched S g) g hinv x]
  simp only [orbitUnmatched, Finset.mem_filter, hinv x]

/-- Exactly half of the symmetric-difference boundary survives as
    unmatched representatives. This is not a half-size bound on S. -/
theorem orbit_boundary_card
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    (S ∆ S.image g).card = 2 * (orbitUnmatched S g).card := by
  have hg : Function.Injective g := by
    intro x y hxy
    have h := congrArg g hxy
    simpa only [hinv x, hinv y] using h
  rw [orbit_boundary_eq S g hinv,
    Finset.card_union_of_disjoint (orbit_unmatched_image_disjoint S g hinv),
    Finset.card_image_of_injective _ hg, two_mul]

/-- Every boundary orbit has exactly one representative in the
    unmatched set. Its partner is never a second representative. -/
theorem orbit_boundary_unique_representative
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) (x : X) (hx : x ∈ S ∆ S.image g) :
    ∃! y, y ∈ orbitUnmatched S g ∧ (y = x ∨ y = g x) := by
  rw [orbit_boundary_eq S g hinv, Finset.mem_union,
    involution_image_membership (orbitUnmatched S g) g hinv x] at hx
  rcases hx with hleft | hright
  · refine ⟨x, ⟨hleft, Or.inl rfl⟩, ?_⟩
    intro y hy
    rcases hy.2 with hyx | hyg
    · exact hyx
    · subst y
      exact False.elim (orbit_unmatched_partner_not_mem S g hleft hy.1)
  · refine ⟨g x, ⟨hright, Or.inr rfl⟩, ?_⟩
    intro y hy
    rcases hy.2 with hyx | hyg
    · subst y
      have hnot := orbit_unmatched_partner_not_mem S g hright
      rw [hinv x] at hnot
      exact False.elim (hnot hy.1)
    · exact hyg

/-- Rectangle masks under one involution: matched endpoints lie in
    I∩J, and the unmatched part retains both original mask conditions. -/
theorem involution_rectangle_peeling_parity
    {X : Type*} [DecidableEq X] (I J : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    ((I.filter (fun x => g x ∈ J)).card : ZMod 2) =
      (((I ∩ J).filter (fun x => g x = x)).card : ZMod 2) +
      ((I.filter (fun x => g x ∈ J ∧ (g x ∉ I ∨ x ∉ J))).card : ZMod 2) := by
  have h := masked_orbit_peeling_parity (I.filter (fun x => g x ∈ J)) g hinv
  have hfixed : (I.filter (fun x => g x ∈ J)).filter (fun x => g x = x) =
      (I ∩ J).filter (fun x => g x = x) := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_inter]
    constructor
    · intro hx
      exact ⟨⟨hx.1.1, by simpa only [hx.2] using hx.1.2⟩, hx.2⟩
    · intro hx
      exact ⟨⟨hx.1.1, by simpa only [hx.2] using hx.1.2⟩, hx.2⟩
  have hunmatched : orbitUnmatched (I.filter (fun x => g x ∈ J)) g =
      I.filter (fun x => g x ∈ J ∧ (g x ∉ I ∨ x ∉ J)) := by
    ext x
    simp only [orbitUnmatched, Finset.mem_filter, hinv x, not_and_or]
    tauto
  rw [hfixed, hunmatched] at h
  exact h

/-- An unmatched rectangle endpoint can be injected into the mismatch
    of the two masks. Near-alignment can therefore bound residual size,
    although acquiring that mismatch is a separate operation. -/
theorem involution_rectangle_unmatched_card_le
    {X : Type*} [DecidableEq X] (I J : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    (I.filter (fun x => g x ∈ J ∧ (g x ∉ I ∨ x ∉ J))).card ≤ (I ∆ J).card := by
  let U := I.filter (fun x => g x ∈ J ∧ (g x ∉ I ∨ x ∉ J))
  let pick : X → X := fun x => if x ∈ J then g x else x
  have hmap : Set.MapsTo pick (U : Set X) ((I ∆ J : Finset X) : Set X) := by
    intro x hx
    have hparts := Finset.mem_filter.mp hx
    by_cases hxJ : x ∈ J
    · have hgI : g x ∉ I := hparts.2.2.resolve_right (fun h => h hxJ)
      change pick x ∈ I ∆ J
      simp only [pick, ite_eq_left hxJ]
      exact Finset.mem_symmDiff.mpr (Or.inr ⟨hparts.2.1, hgI⟩)
    · change pick x ∈ I ∆ J
      simp only [pick, ite_eq_right hxJ]
      exact Finset.mem_symmDiff.mpr (Or.inl ⟨hparts.1, hxJ⟩)
  have hinj : Set.InjOn pick (U : Set X) := by
    intro x hx y hy hxy
    have hxparts := Finset.mem_filter.mp hx
    have hyparts := Finset.mem_filter.mp hy
    by_cases hxJ : x ∈ J <;> by_cases hyJ : y ∈ J
    · simp only [pick, ite_eq_left hxJ, ite_eq_left hyJ] at hxy
      have h := congrArg g hxy
      simpa only [hinv x, hinv y] using h
    · simp only [pick, ite_eq_left hxJ, ite_eq_right hyJ] at hxy
      exact False.elim (hyJ (hxy ▸ hxparts.2.1))
    · simp only [pick, ite_eq_right hxJ, ite_eq_left hyJ] at hxy
      exact False.elim (hxJ (hxy.symm ▸ hyparts.2.1))
    · simpa only [pick, ite_eq_right hxJ, ite_eq_right hyJ] using hxy
  exact Finset.card_le_card_of_injOn pick hmap hinj

#print axioms masked_orbit_peeling_parity
#print axioms involution_image_membership
#print axioms orbit_unmatched_partner_not_mem
#print axioms orbit_unmatched_image_disjoint
#print axioms orbit_boundary_eq
#print axioms orbit_boundary_card
#print axioms orbit_boundary_unique_representative
#print axioms involution_rectangle_peeling_parity
#print axioms involution_rectangle_unmatched_card_le

end SemiprimeDiscussion
