import Wimmelbilder.QuadraticNormCoordinates
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Int.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual norm coordinates for represented values of a binary quadratic
form. An odd product that is a scalar square yields an explicit integral
square representation. The multiplication move has an actual four-value
square correction, including the anchor value. Kernel acquisition, gcd
normalization, primitive conic readout, source laws and bit costs remain
ordinary; no conic point is assumed in the decoder. -/

def quadraticFormValue {R : Type*} [CommRing R]
    (a b c : R) (P : R × R) : R :=
  a * P.1 ^ 2 + b * P.1 * P.2 + c * P.2 ^ 2

def quadraticFormCoordinates {R : Type*} [CommRing R]
    (a b : R) (P : R × R) : R × R :=
  (2 * a * P.1 + b * P.2, P.2)

def quadraticFormPointMul {R : Type*} [CommRing R]
    (a b c : R) (P Q : R × R) : R × R :=
  (a * P.1 * Q.1 - c * P.2 * Q.2,
    a * (P.1 * Q.2 + P.2 * Q.1) + b * P.2 * Q.2)

def quadraticFormCoordinateProduct {R : Type*} [CommRing R]
    (a b c : R) : List (R × R) → R × R
  | [] => (1, 0)
  | P :: Ps => quadraticPairMul (b ^ 2 - 4 * a * c)
      (quadraticFormCoordinates a b P) (quadraticFormCoordinateProduct a b c Ps)

/-- The integral coordinate embedding has norm `4*a*Q(P)`, including
forms whose middle coefficient is odd. -/
theorem quadratic_form_coordinates_norm
    {R : Type*} [CommRing R] (a b c : R) (P : R × R) :
    quadraticNorm (b ^ 2 - 4 * a * c) (quadraticFormCoordinates a b P) =
      4 * a * quadraticFormValue a b c P := by
  simp only [quadraticNorm, quadraticFormCoordinates, quadraticFormValue]
  ring

/-- The literal multiplication move produces a represented value with
the anchor factor `Q(1,0)`. Its four actual values have square product. -/
theorem quadratic_form_product_move
    {R : Type*} [CommRing R] (a b c : R) (P Q : R × R) :
    quadraticPairMul (b ^ 2 - 4 * a * c)
        (quadraticFormCoordinates a b P) (quadraticFormCoordinates a b Q) =
      (2 * (quadraticFormCoordinates a b (quadraticFormPointMul a b c P Q)).1,
       2 * (quadraticFormCoordinates a b (quadraticFormPointMul a b c P Q)).2) ∧
      quadraticFormValue a b c (quadraticFormPointMul a b c P Q) =
        a * quadraticFormValue a b c P * quadraticFormValue a b c Q ∧
      quadraticFormValue a b c (quadraticFormPointMul a b c P Q) *
          quadraticFormValue a b c (1, 0) *
          quadraticFormValue a b c P * quadraticFormValue a b c Q =
        (a * quadraticFormValue a b c P * quadraticFormValue a b c Q) ^ 2 := by
  have hvalue : quadraticFormValue a b c (quadraticFormPointMul a b c P Q) =
      a * quadraticFormValue a b c P * quadraticFormValue a b c Q := by
    simp only [quadraticFormValue, quadraticFormPointMul]
    ring
  refine ⟨?_, hvalue, ?_⟩
  · apply Prod.ext <;>
      simp only [quadraticFormCoordinates, quadraticFormPointMul, quadraticPairMul] <;>
      ring
  · rw [hvalue]
    simp only [quadraticFormValue, one_pow, mul_one, mul_zero, zero_pow (by decide : 2 ≠ 0),
      add_zero]
    ring

/-- The norm of the actual recursive coordinate product is derived
from the list's represented values. -/
theorem quadratic_form_list_norm
    {R : Type*} [CommRing R] (a b c : R) (Ps : List (R × R)) :
    quadraticNorm (b ^ 2 - 4 * a * c) (quadraticFormCoordinateProduct a b c Ps) =
      (4 * a) ^ Ps.length * (Ps.map (quadraticFormValue a b c)).prod := by
  induction Ps with
  | nil => simp [quadraticFormCoordinateProduct, quadraticNorm]
  | cons P Ps ih =>
    rw [quadraticFormCoordinateProduct, quadratic_norm_mul,
      quadratic_form_coordinates_norm, ih]
    simp only [List.length_cons, List.map_cons, List.prod_cons, pow_succ]
    ring

/-- An actual odd scalar-square product of represented values gives
the explicit nonzero integral square representation. No primitive
point, class half or modular root is supplied as a premise. -/
theorem quadratic_form_odd_norm_relation
    (a b c z : ℤ) (r : ℕ) (Ps : List (ℤ × ℤ))
    (ha : a ≠ 0) (hz : z ≠ 0) (hodd : Ps.length = 2 * r + 1)
    (hsquare : (Ps.map (quadraticFormValue a b c)).prod = z ^ 2) :
    let W := quadraticFormCoordinateProduct a b c Ps
    quadraticFormValue a b c (W.1 - b * W.2, 2 * a * W.2) =
        (2 ^ Ps.length * a ^ (r + 1) * z) ^ 2 ∧
      2 ^ Ps.length * a ^ (r + 1) * z ≠ 0 := by
  dsimp only
  have hnorm := quadratic_form_list_norm a b c Ps
  rw [hodd, hsquare] at hnorm
  refine ⟨?_, mul_ne_zero
    (mul_ne_zero (pow_ne_zero _ (by decide : (2 : ℤ) ≠ 0)) (pow_ne_zero _ ha)) hz⟩
  calc
    quadraticFormValue a b c
        ((quadraticFormCoordinateProduct a b c Ps).1 -
          b * (quadraticFormCoordinateProduct a b c Ps).2,
          2 * a * (quadraticFormCoordinateProduct a b c Ps).2) =
        a * quadraticNorm (b ^ 2 - 4 * a * c) (quadraticFormCoordinateProduct a b c Ps) := by
      simp only [quadraticFormValue, quadraticNorm]
      ring
    _ = a * ((4 * a) ^ (2 * r + 1) * z ^ 2) := by rw [hnorm]
    _ = (2 ^ Ps.length * a ^ (r + 1) * z) ^ 2 := by
      have hfour : (4 : ℤ) ^ r = (2 ^ r) ^ 2 := by
        rw [show (4 : ℤ) = 2 ^ 2 by norm_num, ← pow_mul, Nat.mul_comm 2 r, pow_mul]
      rw [hodd, show 2 * r + 1 = r + r + 1 by omega]
      simp only [pow_add, pow_one, mul_pow, hfour]
      ring

#print axioms quadratic_form_coordinates_norm
#print axioms quadratic_form_product_move
#print axioms quadratic_form_list_norm
#print axioms quadratic_form_odd_norm_relation

end SemiprimeDiscussion
