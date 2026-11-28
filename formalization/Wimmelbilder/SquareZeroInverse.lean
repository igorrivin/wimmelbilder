import Mathlib.Algebra.Group.Units.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact inverse linearization over a commutative ring. The square-zero
    increment is a supplied algebraic hypothesis; no numerical size or
    number of residue charts is inferred from it. -/

/-- The finite geometric inverse expansion is exact when d²=0. -/
theorem square_zero_inverse_product
    {R : Type*} [CommRing R] (x : Rˣ) (d : R) (hd : d ^ 2 = 0) :
    ((x : R) + d) * ((↑x⁻¹ : R) - (↑x⁻¹ : R) ^ 2 * d) = 1 := by
  calc
    ((x : R) + d) * ((↑x⁻¹ : R) - (↑x⁻¹ : R) ^ 2 * d) =
        ((x : R) * (↑x⁻¹ : R)) +
        (1 - (x : R) * (↑x⁻¹ : R)) * (↑x⁻¹ : R) * d -
        (↑x⁻¹ : R) ^ 2 * d ^ 2 := by ring
    _ = 1 := by rw [Units.mul_inv, hd]; ring

/-- Explicitly constructing the perturbed unit makes the inverse
    statement meaningful without assuming that x+d was already a unit. -/
def squareZeroPerturbationUnit
    {R : Type*} [CommRing R] (x : Rˣ) (d : R) (hd : d ^ 2 = 0) : Rˣ where
  val := (x : R) + d
  inv := (↑x⁻¹ : R) - (↑x⁻¹ : R) ^ 2 * d
  val_inv := square_zero_inverse_product x d hd
  inv_val := by
    rw [mul_comm]
    exact square_zero_inverse_product x d hd

@[simp] theorem square_zero_perturbation_val
    {R : Type*} [CommRing R] (x : Rˣ) (d : R) (hd : d ^ 2 = 0) :
    (squareZeroPerturbationUnit x d hd : R) = (x : R) + d := rfl

@[simp] theorem square_zero_perturbation_inverse
    {R : Type*} [CommRing R] (x : Rˣ) (d : R) (hd : d ^ 2 = 0) :
    (↑(squareZeroPerturbationUnit x d hd)⁻¹ : R) =
      (↑x⁻¹ : R) - (↑x⁻¹ : R) ^ 2 * d := rfl

/-- The formula also holds for any independently supplied unit with
    the same perturbed value, by uniqueness of a two-sided inverse. -/
theorem square_zero_inverse_of_unit
    {R : Type*} [CommRing R] (x y : Rˣ) (d : R) (hd : d ^ 2 = 0)
    (hy : (y : R) = (x : R) + d) :
    (↑y⁻¹ : R) = (↑x⁻¹ : R) - (↑x⁻¹ : R) ^ 2 * d := by
  apply Units.inv_eq_of_mul_eq_one_right
  rw [hy]
  exact square_zero_inverse_product x d hd

theorem square_zero_scaled_increment
    {R : Type*} [CommRing R] (q t : R) (hq : q ^ 2 = 0) :
    (q * t) ^ 2 = 0 := by
  rw [mul_pow, hq, zero_mul]

/-- On a supplied square-zero scalar chart x+q*t, the inverse image
    multiplied by N is an affine function of the same retained t. -/
theorem square_zero_inverse_chart
    {R : Type*} [CommRing R] (x : Rˣ) (q t N : R) (hq : q ^ 2 = 0) :
    N * (↑(squareZeroPerturbationUnit x (q * t)
      (square_zero_scaled_increment q t hq))⁻¹ : R) =
        N * (↑x⁻¹ : R) - (N * q * (↑x⁻¹ : R) ^ 2) * t := by
  rw [square_zero_perturbation_inverse]
  ring

#print axioms square_zero_inverse_product
#print axioms squareZeroPerturbationUnit
#print axioms square_zero_perturbation_val
#print axioms square_zero_perturbation_inverse
#print axioms square_zero_inverse_of_unit
#print axioms square_zero_scaled_increment
#print axioms square_zero_inverse_chart

end SemiprimeDiscussion
