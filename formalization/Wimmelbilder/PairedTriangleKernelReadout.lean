import Wimmelbilder.ComponentFixedAlignment
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual alternating row functional of a triangle and its two-sheet
copy. The cancellation identities apply to entire row families. Arithmetic
existence of distinct unknown edges and their query memberships is separate. -/

def triangleRowFunctional {X : Type*} (a b c : X) :
    (X → X → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun Q := Q a b + Q b a + Q b c + Q c b + Q c a + Q a c
  map_add' Q R := by simp only [Pi.add_apply]; ring
  map_smul' t Q := by simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

def pairedTriangleRowFunctional {X : Type*} (tau : X → X) (a b c : X) :
    (X → X → ZMod 2) →ₗ[ZMod 2] ZMod 2 :=
  triangleRowFunctional a b c + triangleRowFunctional (tau a) (tau b) (tau c)

/-- Actual ordinary diagonals and symmetric polars vanish on the
alternating triangle, rather than being assumed annihilated. -/
theorem triangle_outer_self_zero {X : Type*} (a b c : X) (f : X → ZMod 2) :
    triangleRowFunctional a b c (outerCoefficientRow f f) = 0 := by
  simp only [triangleRowFunctional, LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

theorem triangle_symmetric_polar_zero {X : Type*} (a b c : X) (f g : X → ZMod 2) :
    triangleRowFunctional a b c
      (outerCoefficientRow f g + outerCoefficientRow g f) = 0 := by
  simp only [triangleRowFunctional, LinearMap.coe_mk, AddHom.coe_mk,
    outerCoefficientRow, Pi.add_apply]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

/-- Closing the three actual edges also kills every marginal row. -/
theorem triangle_margin_zero {X : Type*} (a b c : X) (f : X → ZMod 2) :
    triangleRowFunctional a b c (outerCoefficientRow f (fun _ => 1)) = 0 := by
  simp only [triangleRowFunctional, LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

/-- Pairing a triangle with its actual involutive copy kills every
half-turn diagonal, even for an arbitrary operand f. -/
theorem paired_triangle_halfturn_diagonal_zero {X : Type*}
    (tau : X → X) (hinv : ∀ x, tau (tau x) = x) (a b c : X) (f : X → ZMod 2) :
    pairedTriangleRowFunctional tau a b c
      (outerCoefficientRow f (fun x => f (tau x))) = 0 := by
  simp only [pairedTriangleRowFunctional, LinearMap.add_apply, triangleRowFunctional,
    LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow, hinv]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

theorem paired_triangle_halfturn_polar_zero {X : Type*}
    (tau : X → X) (hinv : ∀ x, tau (tau x) = x) (a b c : X) (f g : X → ZMod 2) :
    pairedTriangleRowFunctional tau a b c
      (outerCoefficientRow f (fun x => g (tau x)) +
        outerCoefficientRow g (fun x => f (tau x))) = 0 := by
  simp only [pairedTriangleRowFunctional, LinearMap.add_apply, triangleRowFunctional,
    LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow, Pi.add_apply, hinv]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

theorem paired_triangle_periodic_outer_zero {X : Type*}
    (tau : X → X) (a b c : X) (w h : X → ZMod 2)
    (hw : ∀ x, w (tau x) = w x) (hh : ∀ x, h (tau x) = h x) :
    pairedTriangleRowFunctional tau a b c (outerCoefficientRow w h) = 0 := by
  simp only [pairedTriangleRowFunctional, LinearMap.add_apply, triangleRowFunctional,
    LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow, hw, hh]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

/-- The mixed periodic/selector term cancels by the closed triangle's
incidence, not by assuming that the selector is periodic. -/
theorem paired_triangle_periodic_selector_zero {X : Type*}
    (tau : X → X) (a b c : X) (w F : X → ZMod 2)
    (hw : ∀ x, w (tau x) = w x) (hF : ∀ x, F (tau x) = F x + 1) :
    pairedTriangleRowFunctional tau a b c (outerCoefficientRow w F) = 0 := by
  simp only [pairedTriangleRowFunctional, LinearMap.add_apply, triangleRowFunctional,
    LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow, hw, hF]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, mul_zero, add_zero]

/-- The entire square of W+<F> is annihilated, for actual periodic
functions w,h and actual binary coefficients alpha,beta. -/
theorem paired_triangle_kernel_square_zero {X : Type*}
    (tau : X → X) (a b c : X) (w h F : X → ZMod 2) (alpha beta : ZMod 2)
    (hw : ∀ x, w (tau x) = w x) (hh : ∀ x, h (tau x) = h x)
    (hF : ∀ x, F (tau x) = F x + 1) :
    pairedTriangleRowFunctional tau a b c
      (outerCoefficientRow (fun x => w x + alpha * F x)
        (fun x => h x + beta * F x)) = 0 := by
  simp only [pairedTriangleRowFunctional, LinearMap.add_apply, triangleRowFunctional,
    LinearMap.coe_mk, AddHom.coe_mk, outerCoefficientRow, hw, hh, hF]
  ring_nf
  simp only [show (2 : ZMod 2) = 0 by decide, show (4 : ZMod 2) = 0 by decide,
    show (6 : ZMod 2) = 0 by decide, mul_zero, add_zero]

def pairedHalfturnRows {X : Type*} (tau : X → X) : Set (X → X → ZMod 2) :=
  Set.range (fun f : X → ZMod 2 => outerCoefficientRow f (fun x => f (tau x))) ∪
    {Q | ∃ f g : X → ZMod 2,
      Q = outerCoefficientRow f (fun x => g (tau x)) +
        outerCoefficientRow g (fun x => f (tau x))}

def pairedPeriodicSelectorRows {X : Type*} (tau : X → X) (F : X → ZMod 2) :
    Set (X → X → ZMod 2) :=
  {Q | ∃ (w h : X → ZMod 2) (alpha beta : ZMod 2),
    (∀ x, w (tau x) = w x) ∧ (∀ x, h (tau x) = h x) ∧
      Q = outerCoefficientRow (fun x => w x + alpha * F x)
        (fun x => h x + beta * F x)}

def pairedTriangleBaselineRows {X : Type*} (tau : X → X) (F : X → ZMod 2) :
    Set (X → X → ZMod 2) :=
  ordinarySymmetricCoefficientRows ∪
    Set.range (fun f : X → ZMod 2 => outerCoefficientRow f (fun _ => 1)) ∪
    pairedHalfturnRows tau ∪ pairedPeriodicSelectorRows tau F

/-- The actual complete generator families above, and all their finite
linear combinations, are annihilated by the constructed paired triangle.
No vanishing of a whole family is supplied as a premise. -/
theorem paired_triangle_baseline_span_zero {X : Type*}
    (tau : X → X) (hinv : ∀ x, tau (tau x) = x) (a b c : X) (F : X → ZMod 2)
    (hF : ∀ x, F (tau x) = F x + 1) (Q : X → X → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (pairedTriangleBaselineRows tau F)) :
    pairedTriangleRowFunctional tau a b c Q = 0 := by
  induction hQ using Submodule.span_induction with
  | mem Q hQ =>
    rcases hQ with ((hOrd | hMargin) | hTurn) | hKernel
    · rcases hOrd with ⟨f, rfl⟩ | ⟨f, g, rfl⟩
      · simp only [pairedTriangleRowFunctional, LinearMap.add_apply,
          triangle_outer_self_zero, add_zero]
      · simp only [pairedTriangleRowFunctional, LinearMap.add_apply,
          triangle_symmetric_polar_zero, add_zero]
    · obtain ⟨f, rfl⟩ := hMargin
      simp only [pairedTriangleRowFunctional, LinearMap.add_apply,
        triangle_margin_zero, add_zero]
    · rcases hTurn with ⟨f, rfl⟩ | ⟨f, g, rfl⟩
      · exact paired_triangle_halfturn_diagonal_zero tau hinv a b c f
      · exact paired_triangle_halfturn_polar_zero tau hinv a b c f g
    · obtain ⟨w, h, alpha, beta, hw, hh, rfl⟩ := hKernel
      exact paired_triangle_kernel_square_zero tau a b c w h F alpha beta hw hh hF
  | zero => exact map_zero _
  | add Q R hQ hR ihQ ihR => rw [map_add, ihQ, ihR, add_zero]
  | smul t Q hQ ih => rw [map_smul, ih, smul_zero]

/-- An actual low source/target rectangle has signature one when its
source and target vertices belong to disjoint masks, the hub is outside,
and all three copied vertices are outside. These are point memberships,
not a supplied final pairing or target signature. -/
theorem paired_triangle_rectangle_signature {X : Type*} [DecidableEq X]
    (tau : X → X) (a b c : X) (A B : Finset X)
    (ha : a ∈ A) (hb : b ∈ B) (hab : Disjoint A B)
    (hc : c ∉ A ∪ B)
    (hcopy : ∀ x ∈ ({a, b, c} : Finset X), tau x ∉ A ∪ B) :
    pairedTriangleRowFunctional tau a b c
      (outerCoefficientRow (fun x => if x ∈ A then 1 else 0)
        (fun x => if x ∈ B then 1 else 0)) = 1 := by
  have han : a ∉ B := fun h => Finset.disjoint_left.mp hab ha h
  have hbn : b ∉ A := fun h => Finset.disjoint_left.mp hab h hb
  have hca : c ∉ A := fun h => hc (Finset.mem_union_left B h)
  have hcb : c ∉ B := fun h => hc (Finset.mem_union_right A h)
  have hta := hcopy a (by simp)
  have htb := hcopy b (by simp)
  have htc := hcopy c (by simp)
  have htaa : tau a ∉ A := fun h => hta (Finset.mem_union_left B h)
  have htab : tau a ∉ B := fun h => hta (Finset.mem_union_right A h)
  have htba : tau b ∉ A := fun h => htb (Finset.mem_union_left B h)
  have htbb : tau b ∉ B := fun h => htb (Finset.mem_union_right A h)
  have htca : tau c ∉ A := fun h => htc (Finset.mem_union_left B h)
  have htcb : tau c ∉ B := fun h => htc (Finset.mem_union_right A h)
  simp [pairedTriangleRowFunctional, triangleRowFunctional, outerCoefficientRow,
    ha, hb, han, hbn, hca, hcb, htaa, htab, htba, htbb, htca, htcb]

#print axioms triangle_outer_self_zero
#print axioms triangle_symmetric_polar_zero
#print axioms triangle_margin_zero
#print axioms paired_triangle_halfturn_diagonal_zero
#print axioms paired_triangle_halfturn_polar_zero
#print axioms paired_triangle_periodic_outer_zero
#print axioms paired_triangle_periodic_selector_zero
#print axioms paired_triangle_kernel_square_zero
#print axioms paired_triangle_baseline_span_zero
#print axioms paired_triangle_rectangle_signature

end SemiprimeDiscussion
