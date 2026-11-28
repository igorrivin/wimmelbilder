import Mathlib.Algebra.Algebra.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-! An exact identity for the cubic acquired from one arithmetic boundary.
    The generic identities use only characteristic two and the two stated
    idempotence hypotheses. The final finite lemmas describe its zero set
    over F₂. Acquisition, matrix certificates and cost are not formalized. -/

/-- The acquired cubic, with the two unused boundary coordinates omitted. -/
def arithmeticCubicWitness {R : Type*} [Semiring R] (x y z w : R) : R :=
  x*y+x*z+y*z+x*w+y*w+x*y*z

private theorem zmod_two_algebra_two_eq_zero
    {R : Type*} [CommRing R] [Algebra (ZMod 2) R] : (2 : R) = 0 := by
  calc
    (2 : R) = (1 : R)+1 := by ring
    _ = (algebraMap (ZMod 2) R) ((1 : ZMod 2)+1) := by rw [map_add, map_one]
    _ = 0 := by rw [show (1 : ZMod 2)+1=0 by decide, map_zero]

/-- Multiplication by x stays cubic; no fourth-degree term is needed. -/
theorem arithmetic_cubic_x_product
    {R : Type*} [CommRing R] [Algebra (ZMod 2) R]
    (x y z w : R) (hx : x^2=x) :
    x*arithmeticCubicWitness x y z w = x*y+x*z+x*w+x*y*w := by
  have htwo : (2 : R) = 0 := zmod_two_algebra_two_eq_zero
  calc
    _ = x^2*y+x^2*z+x*y*z+x^2*w+x*y*w+x^2*y*z := by
      unfold arithmeticCubicWitness
      ring
    _ = (x*y+x*z+x*w+x*y*w)+2*x*y*z := by rw [hx]; ring
    _ = _ := by rw [htwo]; simp

/-- Multiplication by y also stays cubic. -/
theorem arithmetic_cubic_y_product
    {R : Type*} [CommRing R] [Algebra (ZMod 2) R]
    (x y z w : R) (hy : y^2=y) :
    y*arithmeticCubicWitness x y z w = x*y+y*z+y*w+x*y*w := by
  have htwo : (2 : R) = 0 := zmod_two_algebra_two_eq_zero
  calc
    _ = x*y^2+x*y*z+y^2*z+x*y*w+y^2*w+x*y^2*z := by
      unfold arithmeticCubicWitness
      ring
    _ = (x*y+y*z+y*w+x*y*w)+2*x*y*z := by rw [hy]; ring
    _ = _ := by rw [htwo]; simp

/-- Adding the two eligible cubic products gives a quadratic consequence. -/
theorem arithmetic_cubic_quadratic_identity
    {R : Type*} [CommRing R] [Algebra (ZMod 2) R]
    (x y z w : R) (hx : x^2=x) (hy : y^2=y) :
    (x+y)*arithmeticCubicWitness x y z w = (x+y)*(z+w) := by
  have htwo : (2 : R) = 0 := zmod_two_algebra_two_eq_zero
  rw [add_mul, arithmetic_cubic_x_product x y z w hx,
    arithmetic_cubic_y_product x y z w hy]
  calc
    _ = (x+y)*(z+w)+2*(x*y+x*y*w) := by ring
    _ = _ := by rw [htwo]; simp

/-- Vanishing of the acquired cubic forces the displayed quadratic to vanish. -/
theorem arithmetic_cubic_quadratic_consequence
    {R : Type*} [CommRing R] [Algebra (ZMod 2) R]
    (x y z w : R) (hx : x^2=x) (hy : y^2=y)
    (hg : arithmeticCubicWitness x y z w=0) : (x+y)*(z+w)=0 := by
  rw [← arithmetic_cubic_quadratic_identity x y z w hx hy, hg, mul_zero]

/-- Over F₂ the zero set is exactly the union of three affine pieces. -/
theorem arithmetic_cubic_zero_set : ∀ x y z w : ZMod 2,
    arithmeticCubicWitness x y z w=0 ↔
      (x=0 ∧ y=0) ∨ (x=1 ∧ y=1 ∧ z=1) ∨ (x+y=1 ∧ z+w=0) := by
  decide

/-- The three pieces in the exact zero-set description are pairwise disjoint. -/
theorem arithmetic_cubic_pieces_disjoint : ∀ x y z w : ZMod 2,
    ¬ ((x=0 ∧ y=0) ∧ (x=1 ∧ y=1 ∧ z=1)) ∧
    ¬ ((x=0 ∧ y=0) ∧ (x+y=1 ∧ z+w=0)) ∧
    ¬ ((x=1 ∧ y=1 ∧ z=1) ∧ (x+y=1 ∧ z+w=0)) := by
  decide

#print axioms arithmetic_cubic_x_product
#print axioms arithmetic_cubic_y_product
#print axioms arithmetic_cubic_quadratic_identity
#print axioms arithmetic_cubic_quadratic_consequence
#print axioms arithmetic_cubic_zero_set
#print axioms arithmetic_cubic_pieces_disjoint

end SemiprimeDiscussion
