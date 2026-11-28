import Wimmelbilder.ComponentFixedAlignment
import Mathlib.Data.Finset.Prod

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Movement support for an actual family of component alignment rows.
The coefficient statement holds for its entire span after public-point
projection. An independent finite injection counts unordered incident edges.
Forest elimination, arithmetic RHS corrections and runtime are not assumed
to follow merely from this support theorem. -/

noncomputable def componentFamilyMovement
    {I Scale C : Type*} [Fintype I] [DecidableEq I]
    (scales : Finset Scale) (P : Finset I) (left right : Scale → I → C) : Finset I := by
  classical
  exact Finset.univ.filter (fun i => i ∉ P ∧ ∃ s ∈ scales, left s i ≠ right s i)

def componentFamilyAlignmentRows
    {I Scale C : Type*} (scales : Finset Scale) (left right : Scale → I → C) :
    Set (I → I → ZMod 2) :=
  {Q | ∃ s ∈ scales, Q ∈ componentAlignmentRows (left s) (right s)}

def projectedAlternatingCoefficient
    {I : Type*} [DecidableEq I] (P : Finset I) (Q : I → I → ZMod 2)
    (edge : I × I) : ZMod 2 :=
  pointProjectedRow P Q edge.1 edge.2 + pointProjectedRow P Q edge.2 edge.1

def movementIncidentEdges {I : Type*} [DecidableEq I]
    (moved : Finset I) (edges : Finset (I × I)) : Finset (I × I) :=
  edges.filter (fun edge => edge.1 ∈ moved ∨ edge.2 ∈ moved)

/-- Absence from the acquired movement union forces actual label
equality at every supplied scale, away from the removed public points. -/
theorem outside_family_movement_fixed
    {I Scale C : Type*} [Fintype I] [DecidableEq I]
    (scales : Finset Scale) (P : Finset I) (left right : Scale → I → C)
    (i : I) (hip : i ∉ P)
    (hi : i ∉ componentFamilyMovement scales P left right) :
    ∀ s ∈ scales, left s i = right s i := by
  classical
  intro s hs
  by_contra hne
  apply hi
  exact Finset.mem_filter.mpr ⟨Finset.mem_univ i, hip, s, hs, hne⟩

/-- The actual full family span has zero alternating coefficient on
two endpoints fixed at every supplied scale. -/
theorem family_fixed_endpoints_alternating_zero
    {I Scale C : Type*} (scales : Finset Scale) (left right : Scale → I → C)
    (i j : I)
    (hi : ∀ s ∈ scales, left s i = right s i)
    (hj : ∀ s ∈ scales, left s j = right s j)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right)) :
    Q i j + Q j i = 0 := by
  induction hQ using Submodule.span_induction with
  | mem Q hQ =>
      obtain ⟨s, hs, hrow⟩ := hQ
      rcases hrow with ⟨weight, rfl⟩ | ⟨a, b, rfl⟩
      · exact fixed_endpoints_diagonal_alternating_zero
          (left s) (right s) weight i j (hi s hs) (hj s hs)
      · exact fixed_endpoints_polar_alternating_zero
          (left s) (right s) a b i j (hi s hs) (hj s hs)
  | zero => simp
  | add Q R hQ hR ihQ ihR =>
      change (Q i j + R i j) + (Q j i + R j i) = 0
      calc
        _ = (Q i j + Q j i) + (R i j + R j i) := by ac_rfl
        _ = 0 := by rw [ihQ, ihR, zero_add]
  | smul c Q hQ ih =>
      change c * Q i j + c * Q j i = 0
      rw [← mul_add, ih, mul_zero]

/-- The actual public-point projection of any full-family row is
supported, in alternating coordinates, only on incident movement edges. -/
theorem projected_family_alternating_zero_off_movement
    {I Scale C : Type*} [Fintype I] [DecidableEq I]
    (scales : Finset Scale) (P : Finset I) (left right : Scale → I → C)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right))
    (edge : I × I)
    (hi : edge.1 ∉ componentFamilyMovement scales P left right)
    (hj : edge.2 ∉ componentFamilyMovement scales P left right) :
    projectedAlternatingCoefficient P Q edge = 0 := by
  by_cases hip : edge.1 ∈ P
  · simp [projectedAlternatingCoefficient, pointProjectedRow, hip]
  by_cases hjp : edge.2 ∈ P
  · simp [projectedAlternatingCoefficient, pointProjectedRow, hjp]
  have hfixedi := outside_family_movement_fixed scales P left right edge.1 hip hi
  have hfixedj := outside_family_movement_fixed scales P left right edge.2 hjp hj
  simpa [projectedAlternatingCoefficient, pointProjectedRow, hip, hjp] using
    family_fixed_endpoints_alternating_zero scales left right edge.1 edge.2 hfixedi hfixedj Q hQ

/-- Orient each incident unordered edge toward a moved endpoint, taking
the first endpoint when both moved. Canonical original orientation makes
this map injective; no extra factor two is needed in the count. -/
theorem movement_incident_edges_card_le
    {I : Type*} [Fintype I] [LinearOrder I]
    (moved : Finset I) (edges : Finset (I × I))
    (horient : ∀ e ∈ edges, e.1 < e.2) :
    (movementIncidentEdges moved edges).card ≤ moved.card * Fintype.card I := by
  classical
  let orient : I × I → I × I := fun e => if e.1 ∈ moved then e else (e.2, e.1)
  have hmaps : Set.MapsTo orient (movementIncidentEdges moved edges)
      (↑(moved.product (Finset.univ : Finset I)) : Set (I × I)) := by
    intro e he
    have he' := (Finset.mem_filter.mp he).2
    by_cases hi : e.1 ∈ moved
    · simp [orient, hi]
    · have hj : e.2 ∈ moved := he'.resolve_left hi
      simp [orient, hi, hj]
  have hinj : Set.InjOn orient (movementIncidentEdges moved edges) := by
    intro e he f hf heq
    have heord := horient e (Finset.mem_filter.mp he).1
    have hford := horient f (Finset.mem_filter.mp hf).1
    by_cases hei : e.1 ∈ moved <;> by_cases hfi : f.1 ∈ moved
    · simpa [orient, hei, hfi] using heq
    · have hswap : e = (f.2, f.1) := by simpa [orient, hei, hfi] using heq
      have hrev : f.2 < f.1 := by simpa [hswap] using heord
      exact False.elim (lt_asymm hford hrev)
    · have hswap : (e.2, e.1) = f := by simpa [orient, hei, hfi] using heq
      have hrev : e.2 < e.1 := by simpa [← hswap] using hford
      exact False.elim (lt_asymm heord hrev)
    · have hswap : (e.2, e.1) = (f.2, f.1) := by simpa [orient, hei, hfi] using heq
      exact Prod.ext (congrArg Prod.snd hswap) (congrArg Prod.fst hswap)
  have hc := Finset.card_le_card_of_injOn orient hmaps hinj
  simpa only [Finset.product_eq_sprod, Finset.card_product, Finset.card_univ] using hc

/-- Cardinality of the actual nonzero alternating coefficient support is
bounded by u*E for every row in the complete supplied family span. -/
theorem projected_family_support_card_le
    {I Scale C : Type*} [Fintype I] [LinearOrder I]
    (scales : Finset Scale) (P : Finset I) (left right : Scale → I → C)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right))
    (edges : Finset (I × I)) (horient : ∀ e ∈ edges, e.1 < e.2) :
    (edges.filter (fun e => projectedAlternatingCoefficient P Q e ≠ 0)).card ≤
      (componentFamilyMovement scales P left right).card * Fintype.card I := by
  classical
  have hsub : edges.filter (fun e => projectedAlternatingCoefficient P Q e ≠ 0) ⊆
      movementIncidentEdges (componentFamilyMovement scales P left right) edges := by
    intro e he
    obtain ⟨he, hne⟩ := Finset.mem_filter.mp he
    apply Finset.mem_filter.mpr
    refine ⟨he, ?_⟩
    by_contra hn
    have hi : e.1 ∉ componentFamilyMovement scales P left right := fun h => hn (Or.inl h)
    have hj : e.2 ∉ componentFamilyMovement scales P left right := fun h => hn (Or.inr h)
    exact hne (projected_family_alternating_zero_off_movement scales P left right Q hQ e hi hj)
  exact (Finset.card_le_card hsub).trans
    (movement_incident_edges_card_le (componentFamilyMovement scales P left right) edges horient)

/-- Exact finite dual pairing uses only incident edges, for the whole
alignment family. The coefficients come from actual projected rows. -/
theorem projected_family_pairing_restrict_incident
    {I Scale C : Type*} [Fintype I] [DecidableEq I]
    (scales : Finset Scale) (P : Finset I) (left right : Scale → I → C)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right))
    (edges : Finset (I × I)) (dual : I × I → ZMod 2) :
    (∑ e ∈ edges, dual e * projectedAlternatingCoefficient P Q e) =
      ∑ e ∈ movementIncidentEdges (componentFamilyMovement scales P left right) edges,
        dual e * projectedAlternatingCoefficient P Q e := by
  classical
  rw [movementIncidentEdges, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hm : e.1 ∈ componentFamilyMovement scales P left right ∨
      e.2 ∈ componentFamilyMovement scales P left right
  · simp [hm]
  · have hi : e.1 ∉ componentFamilyMovement scales P left right := fun h => hm (Or.inl h)
    have hj : e.2 ∉ componentFamilyMovement scales P left right := fun h => hm (Or.inr h)
    rw [projected_family_alternating_zero_off_movement scales P left right Q hQ e hi hj]
    simp [hm]

#print axioms outside_family_movement_fixed
#print axioms family_fixed_endpoints_alternating_zero
#print axioms projected_family_alternating_zero_off_movement
#print axioms movement_incident_edges_card_le
#print axioms projected_family_support_card_le
#print axioms projected_family_pairing_restrict_incident

end SemiprimeDiscussion
