import Mathlib.Algebra.Ring.Commute
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-! Elementary quadratic norm coordinates. The algebra is valid in every
    field, including characteristic two; no finite-field torus order,
    distribution, computational cost, or factorization claim is formalized. -/

/-- The split or nonsplit quadratic norm form. -/
def quadraticNorm {R : Type*} [CommRing R] (D : R) (z : R × R) : R :=
  z.1 ^ 2 - D * z.2 ^ 2

/-- Multiplication of quadratic-coordinate pairs. -/
def quadraticPairMul {R : Type*} [CommRing R] (D : R) (z w : R × R) : R × R :=
  (z.1 * w.1 + D * z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- The quadratic norm is multiplicative, even over rings with zero divisors. -/
theorem quadratic_norm_mul {R : Type*} [CommRing R]
    (D : R) (z w : R × R) :
    quadraticNorm D (quadraticPairMul D z w) = quadraticNorm D z * quadraticNorm D w := by
  simp only [quadraticNorm, quadraticPairMul]
  ring

/-- Public rational coordinates obtained by dividing the square of a
    quadratic pair by its scalar norm. -/
def normSquareCoordinates {F : Type*} [Field F] (D : F) (z : F × F) : F × F :=
  ((z.1 ^ 2 + D * z.2 ^ 2) / quadraticNorm D z,
    (2 * z.1 * z.2) / quadraticNorm D z)

/-- The actual scalar-inverse construction works over a commutative ring
    with zero divisors, when the supplied scalar is an inverse of the norm. -/
theorem norm_scaled_square_coordinates_norm_one {R : Type*} [CommRing R]
    (D : R) (z : R × R) (t : R) (hinv : t * quadraticNorm D z = 1) :
    quadraticNorm D ((z.1 ^ 2 + D * z.2 ^ 2) * t,
      (2 * z.1 * z.2) * t) = 1 := by
  calc
    _ = (t * quadraticNorm D z) ^ 2 := by
      simp only [quadraticNorm]
      ring
    _ = 1 := by rw [hinv]; simp

/-- A nonzero input norm suffices for the rational coordinates to have norm one. -/
theorem norm_square_coordinates_norm_one {F : Type*} [Field F]
    (D : F) (z : F × F) (hnorm : quadraticNorm D z ≠ 0) :
    quadraticNorm D (normSquareCoordinates D z) = 1 := by
  unfold quadraticNorm at hnorm
  simp only [quadraticNorm, normSquareCoordinates]
  field_simp [hnorm]
  ring

/-- Equal first coordinates of norm-one pairs force equality or sign reversal
    of the second coordinate. Nonzero D is necessary for this implication. -/
theorem norm_one_first_coordinate_collision {F : Type*} [Field F]
    (D : F) (hD : D ≠ 0) (z w : F × F)
    (hz : quadraticNorm D z = 1) (hw : quadraticNorm D w = 1)
    (hfirst : z.1 = w.1) : z.2 = w.2 ∨ z.2 = -w.2 := by
  have hnormeq := hz.trans hw.symm
  change z.1 ^ 2 - D * z.2 ^ 2 = w.1 ^ 2 - D * w.2 ^ 2 at hnormeq
  rw [hfirst] at hnormeq
  have hprod : D * z.2 ^ 2 = D * w.2 ^ 2 := sub_right_inj.mp hnormeq
  have hsquares : z.2 ^ 2 = w.2 ^ 2 := mul_left_cancel₀ hD hprod
  exact sq_eq_sq_iff_eq_or_eq_neg.mp hsquares

/-- Equal second coordinates of norm-one pairs force equality or sign reversal
    of the first coordinate. This direction does not require nonzero D. -/
theorem norm_one_second_coordinate_collision {F : Type*} [Field F]
    (D : F) (z w : F × F)
    (hz : quadraticNorm D z = 1) (hw : quadraticNorm D w = 1)
    (hsecond : z.2 = w.2) : z.1 = w.1 ∨ z.1 = -w.1 := by
  have hnormeq := hz.trans hw.symm
  change z.1 ^ 2 - D * z.2 ^ 2 = w.1 ^ 2 - D * w.2 ^ 2 at hnormeq
  rw [hsecond] at hnormeq
  have hsquares : z.1 ^ 2 = w.1 ^ 2 := sub_left_inj.mp hnormeq
  exact sq_eq_sq_iff_eq_or_eq_neg.mp hsquares

#print axioms quadratic_norm_mul
#print axioms norm_square_coordinates_norm_one
#print axioms norm_scaled_square_coordinates_norm_one
#print axioms norm_one_first_coordinate_collision
#print axioms norm_one_second_coordinate_collision

end SemiprimeDiscussion
