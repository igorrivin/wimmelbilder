import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Group.Prod
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section Polynomial
variable {R : Type*} [CommRing R]

def rectangleA (t z : R) : R := (t + 1) * (z + 1)
def rectangleB (t z : R) : R := t * z
def rectangleC (t z : R) : R := (t + 1) * z
def rectangleD (t z : R) : R := t * (z + 1)

noncomputable def rectangleQuadratic (c : R) : R[X] :=
  X ^ 2 + C c * X - 1

noncomputable def rectangleLeftProduct (t z : R) : R[X] :=
  rectangleQuadratic (rectangleA t z) * rectangleQuadratic (rectangleB t z)

noncomputable def rectangleRightProduct (t z : R) : R[X] :=
  rectangleQuadratic (rectangleC t z) * rectangleQuadratic (rectangleD t z)

/-- The literal quotient (k_a k_b - 1)/X, without a division operation. -/
noncomputable def rectangleCubicQuotient (a b : R) : R[X] :=
  X ^ 3 + C (a + b) * X ^ 2 + C (a * b - 2) * X - C (a + b)

noncomputable def rectangleBlockPolynomial (t z : R) : R[X] :=
  1 + rectangleCubicQuotient (rectangleA t z) (rectangleB t z) *
    rectangleRightProduct t z

/-- Both coefficient constraints are derived from the actual rectangle. -/
theorem rectangle_coefficient_identities (t z : R) :
    rectangleA t z * rectangleB t z = rectangleC t z * rectangleD t z ∧
    rectangleA t z + rectangleB t z - rectangleC t z - rectangleD t z = 1 := by
  simp only [rectangleA, rectangleB, rectangleC, rectangleD]
  constructor <;> ring

/-- The actual four quadratic factors have this polynomial difference. -/
theorem rectangle_quadratic_difference (t z : R) :
    rectangleLeftProduct t z - rectangleRightProduct t z = X * (X ^ 2 - 1) := by
  obtain ⟨hp, hs⟩ := rectangle_coefficient_identities t z
  calc
    _ = C (rectangleA t z + rectangleB t z - rectangleC t z - rectangleD t z) *
          (X ^ 3 - X) +
        C (rectangleA t z * rectangleB t z - rectangleC t z * rectangleD t z) *
          X ^ 2 := by
      simp only [rectangleLeftProduct, rectangleRightProduct, rectangleQuadratic,
        map_add, map_sub, map_mul]
      ring
    _ = X * (X ^ 2 - 1) := by
      rw [hs, hp, sub_self, map_one, map_zero]
      ring

/-- Both integral quotient witnesses for the literal block interpolant are
explicit cubics. Neither desired remainder is an input premise. -/
theorem rectangle_block_quotients (t z : R) :
    rectangleBlockPolynomial t z - 1 =
      rectangleRightProduct t z *
        rectangleCubicQuotient (rectangleA t z) (rectangleB t z) ∧
    rectangleBlockPolynomial t z - X ^ 2 =
      rectangleLeftProduct t z *
        rectangleCubicQuotient (rectangleC t z) (rectangleD t z) := by
  have hdiv (a b : R) :
      rectangleQuadratic a * rectangleQuadratic b =
        1 + X * rectangleCubicQuotient a b := by
    simp only [rectangleQuadratic, rectangleCubicQuotient, map_add, map_sub, map_mul,
      map_ofNat]
    ring
  have hq : rectangleCubicQuotient (rectangleA t z) (rectangleB t z) -
      rectangleCubicQuotient (rectangleC t z) (rectangleD t z) = X ^ 2 - 1 := by
    obtain ⟨hp, hs⟩ := rectangle_coefficient_identities t z
    calc
      _ = C (rectangleA t z + rectangleB t z - rectangleC t z - rectangleD t z) *
            (X ^ 2 - 1) +
          C (rectangleA t z * rectangleB t z - rectangleC t z * rectangleD t z) *
            X := by
        simp only [rectangleCubicQuotient, map_add, map_sub, map_mul]
        ring
      _ = X ^ 2 - 1 := by
        rw [hs, hp, sub_self, map_one, map_zero]
        ring
  constructor
  · simp only [rectangleBlockPolynomial]
    ring
  · have hleft : rectangleLeftProduct t z = 1 + X *
        rectangleCubicQuotient (rectangleA t z) (rectangleB t z) :=
      hdiv _ _
    have hright : rectangleRightProduct t z = 1 + X *
        rectangleCubicQuotient (rectangleC t z) (rectangleD t z) :=
      hdiv _ _
    simp only [rectangleBlockPolynomial]
    rw [hleft, hright]
    calc
      _ = (1 + X * rectangleCubicQuotient (rectangleA t z) (rectangleB t z)) *
          rectangleCubicQuotient (rectangleC t z) (rectangleD t z) +
          (rectangleCubicQuotient (rectangleA t z) (rectangleB t z) -
            rectangleCubicQuotient (rectangleC t z) (rectangleD t z) -
              (X ^ 2 - 1)) := by ring
      _ = _ := by rw [hq]; ring

end Polynomial

section Group
variable {G : Type*} [CommGroup G]

abbrev RectangleTuple (G : Type*) := (G × G) × (G × G)

/-- Input coordinates are ((u,v),(r,w)); outputs are ((vw,ur),(vr,uw)). -/
def rectangleRootHom : RectangleTuple G →* RectangleTuple G where
  toFun x := ((x.1.2 * x.2.2, x.1.1 * x.2.1),
    (x.1.2 * x.2.1, x.1.1 * x.2.2))
  map_one' := by simp
  map_mul' x y := by
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [Prod.fst_mul, Prod.snd_mul] <;> ac_rfl

def rectangleRootRecover (o : RectangleTuple G) (r : G) : RectangleTuple G :=
  ((o.1.2 / r, o.2.1 / r), (r, o.1.1 * r / o.2.1))

private theorem rectangle_cancel (a b c : G) : a * b * c / (a * c) = b := by
  rw [mul_right_comm a b c, mul_div_cancel_left]

private theorem rectangle_cross_cancel (a b c r : G) :
    (b / r) * (a * r / c) = a * b / c := by
  calc
    _ = b * (a * r) / (r * c) := div_mul_div_comm _ _ _ _
    _ = (a * b) * r / (c * r) := by ac_rfl
    _ = a * b / c := mul_div_mul_right_eq_div _ _ _

private theorem rectangle_recover_map (x : RectangleTuple G) :
    rectangleRootRecover (rectangleRootHom x) x.2.1 = x := by
  apply Prod.ext <;> apply Prod.ext
  · simp [rectangleRootRecover, rectangleRootHom]
  · simp [rectangleRootRecover, rectangleRootHom]
  · rfl
  · change x.1.2 * x.2.2 * x.2.1 / (x.1.2 * x.2.1) = x.2.2
    exact rectangle_cancel _ _ _

private theorem rectangle_map_recover (o : RectangleTuple G) (r : G)
    (ho : o.1.1 * o.1.2 = o.2.1 * o.2.2) :
    rectangleRootHom (rectangleRootRecover o r) = o := by
  have hd : o.1.1 * o.1.2 / o.2.1 = o.2.2 :=
    div_eq_iff_eq_mul'.mpr ho
  apply Prod.ext <;> apply Prod.ext
  · change (o.2.1 / r) * (o.1.1 * r / o.2.1) = o.1.1
    rw [rectangle_cross_cancel]
    simp
  · simp [rectangleRootRecover, rectangleRootHom]
  · simp [rectangleRootRecover, rectangleRootHom]
  · change (o.1.2 / r) * (o.1.1 * r / o.2.1) = o.2.2
    calc
      _ = o.1.1 * o.1.2 / o.2.1 := rectangle_cross_cancel _ _ _ _
      _ = o.2.2 := hd

/-- The actual map has one product constraint, so three outputs determine
the fourth. Its full kernel is explicitly parametrized by the third input. -/
theorem rectangle_root_map_and_kernel (x : RectangleTuple G) :
    (rectangleRootHom x).1.1 * (rectangleRootHom x).1.2 =
        (rectangleRootHom x).2.1 * (rectangleRootHom x).2.2 ∧
    (rectangleRootHom x).2.2 =
        (rectangleRootHom x).1.1 * (rectangleRootHom x).1.2 /
          (rectangleRootHom x).2.1 ∧
    (rectangleRootHom x = 1 ↔
      x = (((x.2.1)⁻¹, (x.2.1)⁻¹), (x.2.1, x.2.1))) := by
  have hproduct : (rectangleRootHom x).1.1 * (rectangleRootHom x).1.2 =
      (rectangleRootHom x).2.1 * (rectangleRootHom x).2.2 := by
    change (x.1.2 * x.2.2) * (x.1.1 * x.2.1) =
      (x.1.2 * x.2.1) * (x.1.1 * x.2.2)
    ac_rfl
  refine ⟨hproduct, ?_, ?_⟩
  · exact (div_eq_iff_eq_mul'.mpr hproduct).symm
  · constructor
    · intro hx
      have hr := rectangle_recover_map x
      rw [hx] at hr
      simpa [rectangleRootRecover] using hr.symm
    · intro hx
      rw [hx]
      simp [rectangleRootHom]

private theorem rectangle_recover_square (R o : RectangleTuple G) (r : G)
    (ho : o ^ 2 = rectangleRootHom R) (hr : r ^ 2 = R.2.1) :
    rectangleRootRecover o r ^ 2 = R := by
  have ha : o.1.1 ^ 2 = R.1.2 * R.2.2 :=
    congrArg (fun x : RectangleTuple G => x.1.1) ho
  have hb : o.1.2 ^ 2 = R.1.1 * R.2.1 :=
    congrArg (fun x : RectangleTuple G => x.1.2) ho
  have hc : o.2.1 ^ 2 = R.1.2 * R.2.1 :=
    congrArg (fun x : RectangleTuple G => x.2.1) ho
  apply Prod.ext <;> apply Prod.ext
  · change (o.1.2 / r) ^ 2 = R.1.1
    rw [div_pow, hb, hr]
    simp
  · change (o.2.1 / r) ^ 2 = R.1.2
    rw [div_pow, hc, hr]
    simp
  · exact hr
  · change (o.1.1 * r / o.2.1) ^ 2 = R.2.2
    rw [div_pow, mul_pow, ha, hr, hc]
    exact rectangle_cancel _ _ _

/-- Every prescribed-square preimage is acquired from exactly one choice
of the third latent root. The inverse uses the actual output coordinates. -/
def rectangleSquareFiberEquiv (R o : RectangleTuple G)
    (hsquare : o ^ 2 = rectangleRootHom R)
    (hproduct : o.1.1 * o.1.2 = o.2.1 * o.2.2) :
    {x : RectangleTuple G // x ^ 2 = R ∧ rectangleRootHom x = o} ≃
      {r : G // r ^ 2 = R.2.1} where
  toFun x := ⟨x.val.2.1,
    congrArg (fun p : RectangleTuple G => p.2.1) x.property.1⟩
  invFun r := ⟨rectangleRootRecover o r.val,
    rectangle_recover_square R o r.val hsquare r.property,
    rectangle_map_recover o r.val hproduct⟩
  left_inv x := by
    apply Subtype.ext
    change rectangleRootRecover o x.val.2.1 = x.val
    simpa only [x.property.2] using rectangle_recover_map x.val
  right_inv r := by
    apply Subtype.ext
    rfl

/-- Exact cardinality follows from the full restricted equivalence, not
from a supplied uniform-fiber or independent-output premise. -/
theorem rectangle_square_fiber_card (R o : RectangleTuple G)
    (hsquare : o ^ 2 = rectangleRootHom R)
    (hproduct : o.1.1 * o.1.2 = o.2.1 * o.2.2) :
    Nat.card {x : RectangleTuple G // x ^ 2 = R ∧ rectangleRootHom x = o} =
      Nat.card {r : G // r ^ 2 = R.2.1} :=
  Nat.card_congr (rectangleSquareFiberEquiv R o hsquare hproduct)

end Group

#print axioms rectangle_coefficient_identities
#print axioms rectangle_quadratic_difference
#print axioms rectangle_block_quotients
#print axioms rectangle_root_map_and_kernel
#print axioms rectangleSquareFiberEquiv
#print axioms rectangle_square_fiber_card

end SemiprimeDiscussion
