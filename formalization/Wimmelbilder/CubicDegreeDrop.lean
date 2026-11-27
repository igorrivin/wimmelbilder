import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! A four-variable strictness certificate for a stronger filtered rule.
    These are pointwise F₂ normal-form identities, a finite coefficient
    matrix kernel calculation, and a strict span test. They do not verify
    a saturation implementation or an arithmetic acquisition theorem. -/

/-- The single quadratic generator in the strictness example. -/
def degreeDropGenerator (x y z w : ZMod 2) : ZMod 2 :=
  y+z+w+y*z+x*w+y*w+z*w

/-- The new quadratic, absent from the original one-row space. -/
def degreeDropQuadratic (x y z : ZMod 2) : ZMod 2 :=
  y+z+x*y+x*z

/-- Squarefree normal forms of all four coordinate multiples. -/
theorem degree_drop_product_forms : ∀ x y z w : ZMod 2,
    x*degreeDropGenerator x y z w = x*y+x*z+x*y*z+x*y*w+x*z*w ∧
    y*degreeDropGenerator x y z w = y+x*y*w+y*z*w ∧
    z*degreeDropGenerator x y z w = z+x*z*w+y*z*w ∧
    w*degreeDropGenerator x y z w = w+x*w+y*z*w := by
  decide

/-- Cubic coefficients in order xyz,xyw,xzw,yzw. -/
def degreeDropCubicCoefficients (a b c d : ZMod 2) :
    ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2 :=
  (a, a+b, a+c, b+c+d)

/-- The explicit four-by-four cubic coefficient matrix has zero kernel.
    Hence a linear combination of the four multiples loses every cubic
    coefficient only when all four multipliers have zero coefficient. -/
theorem degree_drop_cubic_kernel (a b c d : ZMod 2) :
    degreeDropCubicCoefficients a b c d = (0,0,0,0) ↔
      a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  change (a, a+b, a+c, b+c+d) = (0,0,0,0) ↔ _
  simp only [Prod.mk.injEq]
  constructor
  · rintro ⟨ha, hab, hac, hbcd⟩
    subst a
    simp only [zero_add] at hab hac
    subst b
    subst c
    simpa using hbcd
  · rintro ⟨rfl,rfl,rfl,rfl⟩
    simp

/-- The first cubic row is already a linear combination of ordinary
    variable multiples of the quadratic generator. -/
theorem degree_drop_intermediate : ∀ x y z w : ZMod 2,
    (x+y+z)*degreeDropGenerator x y z w =
      y+z+x*y+x*z+x*y*z := by
  decide

/-- Multiplication of that cubic by x Boolean-reduces to a cubic.
    Adding the two rows then yields the strictly new quadratic. -/
theorem degree_drop_second_multiply : ∀ x y z : ZMod 2,
    x*(y+z+x*y+x*z+x*y*z)=x*y*z ∧
    (y+z+x*y+x*z+x*y*z)+x*y*z=degreeDropQuadratic x y z := by
  decide

/-- The new row is sound on every genuine assignment. -/
theorem degree_drop_quadratic_sound : ∀ x y z w : ZMod 2,
    degreeDropGenerator x y z w=0 → degreeDropQuadratic x y z=0 := by
  decide

/-- Over F₂ the old one-generator row span has only two rows; neither
    equals the new quadratic as a Boolean function. -/
theorem degree_drop_quadratic_not_original_span :
    ¬ ∃ c : ZMod 2, ∀ x y z w : ZMod 2,
      degreeDropQuadratic x y z = c*degreeDropGenerator x y z w := by
  decide

#print axioms degree_drop_product_forms
#print axioms degree_drop_cubic_kernel
#print axioms degree_drop_intermediate
#print axioms degree_drop_second_multiply
#print axioms degree_drop_quadratic_sound
#print axioms degree_drop_quadratic_not_original_span

end SemiprimeDiscussion
