import Wimmelbilder.QuadraticFormNormRelations
import Mathlib.Tactic.LinearCombination

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Concrete root transport for a binary quadratic form whose
discriminant vanishes in the coefficient ring. All inverses are supplied
as literal multiplication certificates. No source law or useful-relation
rate is asserted. -/

/-- An acquired unit root of the anchor coefficient transports to the
displayed root of every represented value. -/
theorem class_root_transport_square
    {R : Type*} [CommRing R] (a b c u v d di ti : R)
    (hdisc : b ^ 2 = 4 * a * c) (hroot : d ^ 2 = a)
    (hdi : d * di = 1) (htwo : 2 * ti = 1) :
    ((2 * a * u + b * v) * ti * di) ^ 2 = quadraticFormValue a b c (u, v) := by
  have hcoord : (2 * a * u + b * v) ^ 2 =
      4 * a * quadraticFormValue a b c (u, v) := by
    unfold quadraticFormValue
    dsimp only
    linear_combination v ^ 2 * hdisc
  have hadi : a * di ^ 2 = 1 := by
    calc
      a * di ^ 2 = (d * di) ^ 2 := by rw [← hroot]; ring
      _ = 1 := by rw [hdi]; ring
  have hti : 4 * ti ^ 2 = 1 := by
    calc
      4 * ti ^ 2 = (2 * ti) ^ 2 := by ring
      _ = 1 := by rw [htwo]; ring
  calc
    ((2 * a * u + b * v) * ti * di) ^ 2 =
        quadraticFormValue a b c (u, v) * (4 * ti ^ 2) * (a * di ^ 2) := by
      rw [mul_pow, mul_pow, hcoord]
      ring
    _ = quadraticFormValue a b c (u, v) := by rw [hti, hadi]; ring

/-- When the represented value has an acquired inverse, the transported
root has the explicit inverse obtained by multiplying by that inverse. -/
theorem class_root_transport_inverse
    {R : Type*} [CommRing R] (a b c u v d di ti ri : R)
    (hdisc : b ^ 2 = 4 * a * c) (hroot : d ^ 2 = a)
    (hdi : d * di = 1) (htwo : 2 * ti = 1)
    (hri : quadraticFormValue a b c (u, v) * ri = 1) :
    ((2 * a * u + b * v) * ti * di) *
      (((2 * a * u + b * v) * ti * di) * ri) = 1 := by
  calc
    ((2 * a * u + b * v) * ti * di) *
        (((2 * a * u + b * v) * ti * di) * ri) =
          ((2 * a * u + b * v) * ti * di) ^ 2 * ri := by ring
    _ = 1 := by
      rw [class_root_transport_square a b c u v d di ti hdisc hroot hdi htwo]
      exact hri

#print axioms class_root_transport_square
#print axioms class_root_transport_inverse

end SemiprimeDiscussion
