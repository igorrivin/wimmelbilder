import Wimmelbilder.PublicPointKernelProjection
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual component-label functions and coordinate projection. Equal
labels off the public set force every projected alignment row into the
ordinary symmetric span. Fixed-endpoint edge duals annihilate the same
rows. Completeness/acquisition of component labels remains separate. -/

def componentMask {I C : Type*} (label : I → C) (weight : C → ZMod 2) : I → ZMod 2 :=
  fun i => weight (label i)

def outerCoefficientRow {I : Type*} (f g : I → ZMod 2) : I → I → ZMod 2 :=
  fun i j => f i * g j

def componentAlignmentDiagonal {I C : Type*}
    (left right : I → C) (weight : C → ZMod 2) : I → I → ZMod 2 :=
  outerCoefficientRow (componentMask left weight) (componentMask right weight)

def componentAlignmentPolar {I C : Type*}
    (left right : I → C) (a b : C → ZMod 2) : I → I → ZMod 2 :=
  outerCoefficientRow (componentMask left a) (componentMask right b) +
    outerCoefficientRow (componentMask left b) (componentMask right a)

def componentAlignmentRows {I C : Type*} (left right : I → C) : Set (I → I → ZMod 2) :=
  Set.range (componentAlignmentDiagonal left right) ∪
    {Q | ∃ a b, Q = componentAlignmentPolar left right a b}

def ordinarySymmetricCoefficientRows {I : Type*} : Set (I → I → ZMod 2) :=
  Set.range (fun f : I → ZMod 2 => outerCoefficientRow f f) ∪
    {Q | ∃ f g, Q = outerCoefficientRow f g + outerCoefficientRow g f}

def publicMaskProjection {I : Type*} [DecidableEq I] (P : Finset I)
    (f : I → ZMod 2) : I → ZMod 2 :=
  fun i => if i ∈ P then 0 else f i

def publicCoefficientProjection {I : Type*} [DecidableEq I] (P : Finset I) :
    (I → I → ZMod 2) →ₗ[ZMod 2] (I → I → ZMod 2) where
  toFun := pointProjectedRow P
  map_add' Q R := by
    funext i j
    by_cases h : i ∈ P ∨ j ∈ P
    · simp [pointProjectedRow, h]
    · simp [pointProjectedRow, h]
  map_smul' c Q := by
    funext i j
    by_cases h : i ∈ P ∨ j ∈ P
    · simp [pointProjectedRow, h]
    · simp [pointProjectedRow, h]

/-- Equal actual component labels off `P` imply equal projected functions
for every coefficient vector, rather than assuming equality of functions. -/
theorem projected_component_masks_eq
    {I C : Type*} [DecidableEq I] (P : Finset I) (left right : I → C)
    (hfixed : ∀ i, i ∉ P → left i = right i) (weight : C → ZMod 2) :
    publicMaskProjection P (componentMask right weight) =
      publicMaskProjection P (componentMask left weight) := by
  funext i
  by_cases hi : i ∈ P
  · simp [publicMaskProjection, hi]
  · simp [publicMaskProjection, componentMask, hi, hfixed i hi]

/-- Coordinate-line projection acts on both actual separable operands. -/
theorem public_projection_outer_row
    {I : Type*} [DecidableEq I] (P : Finset I) (f g : I → ZMod 2) :
    publicCoefficientProjection P (outerCoefficientRow f g) =
      outerCoefficientRow (publicMaskProjection P f) (publicMaskProjection P g) := by
  funext i j
  exact point_projected_separable P f g i j

/-- A fixed-outside-public-points aligned diagonal becomes an ordinary
diagonal, as an exact coefficient row. -/
theorem fixed_component_projected_diagonal
    {I C : Type*} [DecidableEq I] (P : Finset I) (left right : I → C)
    (hfixed : ∀ i, i ∉ P → left i = right i) (weight : C → ZMod 2) :
    publicCoefficientProjection P (componentAlignmentDiagonal left right weight) =
      outerCoefficientRow (publicMaskProjection P (componentMask left weight))
        (publicMaskProjection P (componentMask left weight)) := by
  unfold componentAlignmentDiagonal
  rw [public_projection_outer_row, projected_component_masks_eq P left right hfixed]

/-- The corresponding two-component polar becomes an ordinary polar. -/
theorem fixed_component_projected_polar
    {I C : Type*} [DecidableEq I] (P : Finset I) (left right : I → C)
    (hfixed : ∀ i, i ∉ P → left i = right i) (a b : C → ZMod 2) :
    publicCoefficientProjection P (componentAlignmentPolar left right a b) =
      outerCoefficientRow (publicMaskProjection P (componentMask left a))
        (publicMaskProjection P (componentMask left b)) +
      outerCoefficientRow (publicMaskProjection P (componentMask left b))
        (publicMaskProjection P (componentMask left a)) := by
  unfold componentAlignmentPolar
  rw [map_add, public_projection_outer_row, public_projection_outer_row,
    projected_component_masks_eq P left right hfixed,
    projected_component_masks_eq P left right hfixed]

/-- Every acquired linear combination of this scale's alignment rows is
redundant in the ordinary symmetric span after the public-point quotient. -/
theorem fixed_component_projected_span
    {I C : Type*} [DecidableEq I] (P : Finset I) (left right : I → C)
    (hfixed : ∀ i, i ∉ P → left i = right i)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentAlignmentRows left right)) :
    publicCoefficientProjection P Q ∈
      Submodule.span (ZMod 2) (ordinarySymmetricCoefficientRows (I := I)) := by
  induction hQ using Submodule.span_induction with
  | mem Q hQ =>
    rcases hQ with ⟨weight, rfl⟩ | ⟨a, b, rfl⟩
    · rw [fixed_component_projected_diagonal P left right hfixed]
      exact Submodule.subset_span (Or.inl ⟨_, rfl⟩)
    · rw [fixed_component_projected_polar P left right hfixed]
      exact Submodule.subset_span (Or.inr ⟨_, _, rfl⟩)
  | zero => simp
  | add Q R hQ hR ihQ ihR => simpa only [map_add] using Submodule.add_mem _ ihQ ihR
  | smul c Q hQ ih => simpa only [map_smul] using Submodule.smul_mem _ c ih

/-- On two individually fixed coordinates, an aligned diagonal has no
alternating coefficient. No condition is imposed at other coordinates. -/
theorem fixed_endpoints_diagonal_alternating_zero
    {I C : Type*} (left right : I → C) (weight : C → ZMod 2)
    (i j : I) (hi : left i = right i) (hj : left j = right j) :
    componentAlignmentDiagonal left right weight i j +
      componentAlignmentDiagonal left right weight j i = 0 := by
  simp only [componentAlignmentDiagonal, outerCoefficientRow, componentMask, ← hi, ← hj]
  rw [mul_comm (weight (left j)) (weight (left i)), CharTwo.add_self_eq_zero]

/-- The same fixed-endpoint support exclusion holds for each alignment polar. -/
theorem fixed_endpoints_polar_alternating_zero
    {I C : Type*} (left right : I → C) (a b : C → ZMod 2)
    (i j : I) (hi : left i = right i) (hj : left j = right j) :
    componentAlignmentPolar left right a b i j +
      componentAlignmentPolar left right a b j i = 0 := by
  simp only [componentAlignmentPolar, outerCoefficientRow, componentMask,
    Pi.add_apply, ← hi, ← hj]
  rw [mul_comm (a (left j)) (b (left i)), mul_comm (b (left j)) (a (left i))]
  rw [add_comm (b (left i) * a (left j)) (a (left i) * b (left j)),
    CharTwo.add_self_eq_zero]

/-- Edge pairings use the actual alternating entries of a coefficient row. -/
def alternatingEdgePairing {I E : Type*} [Fintype E] (src dst : E → I)
    (dual : E → ZMod 2) : (I → I → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun Q := ∑ e : E, dual e * (Q (src e) (dst e) + Q (dst e) (src e))
  map_add' Q R := by
    simp only [Pi.add_apply, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro e _
    simp only [mul_add]
    ac_rfl
  map_smul' c Q := by
    simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro e _
    simp only [mul_add]
    rw [mul_left_comm (dual e) c]
    rw [mul_left_comm (dual e) c]
    rfl

/-- Every dual supported on edges with two fixed atom labels annihilates
the full alignment row span. Graph circulations are a special case. -/
theorem fixed_edge_dual_annihilates_alignment_span
    {I C E : Type*} [Fintype E] (left right : I → C) (src dst : E → I)
    (hsrc : ∀ e, left (src e) = right (src e))
    (hdst : ∀ e, left (dst e) = right (dst e)) (dual : E → ZMod 2)
    (Q : I → I → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentAlignmentRows left right)) :
    alternatingEdgePairing src dst dual Q = 0 := by
  induction hQ using Submodule.span_induction with
  | mem Q hQ =>
    rcases hQ with ⟨weight, rfl⟩ | ⟨a, b, rfl⟩
    · change (∑ e : E, dual e * _) = 0
      apply Finset.sum_eq_zero
      intro e _
      rw [fixed_endpoints_diagonal_alternating_zero left right weight _ _ (hsrc e) (hdst e), mul_zero]
    · change (∑ e : E, dual e * _) = 0
      apply Finset.sum_eq_zero
      intro e _
      rw [fixed_endpoints_polar_alternating_zero left right a b _ _ (hsrc e) (hdst e), mul_zero]
  | zero => simp
  | add Q R hQ hR ihQ ihR => simp only [map_add, ihQ, ihR, zero_add]
  | smul c Q hQ ih => simp only [map_smul, ih, smul_zero]

#print axioms projected_component_masks_eq
#print axioms public_projection_outer_row
#print axioms fixed_component_projected_diagonal
#print axioms fixed_component_projected_polar
#print axioms fixed_component_projected_span
#print axioms fixed_endpoints_diagonal_alternating_zero
#print axioms fixed_endpoints_polar_alternating_zero
#print axioms fixed_edge_dual_annihilates_alignment_span

end SemiprimeDiscussion
