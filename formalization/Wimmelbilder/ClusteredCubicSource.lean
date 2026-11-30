import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Finite algebra for the clustered cubic source. The polynomials and
their formal derivatives are actual expressions. Every cancellation uses
an explicit inverse certificate, so the identities apply in a composite
residue ring. Prime supply, conic cardinalities, sampling laws, valuations,
local splitting and complete expected costs remain ordinary arguments. -/

variable {R : Type*} [CommRing R]

noncomputable def clusteredCubicNode (s1 s2 : R) : Polynomial R :=
  X ^ 3 - C s1 * X ^ 2 + C s2 * X

noncomputable def clusteredCubicDefining (a b s1 s2 : R) : Polynomial R :=
  C (b ^ 2) + C a * clusteredCubicNode s1 s2

noncomputable def clusteredCubicReciprocal (a b s1 s2 : R) : Polynomial R :=
  X ^ 3 + C (a * s2) * X ^ 2 - C (a * s1 * b ^ 2) * X + C (a * b ^ 4)

/-- Distinct points with the same cubic value lie on the literal collision
conic; the identity itself needs no cancellation or field hypothesis. -/
theorem clustered_cubic_collision_identity (s1 s2 x y : R) :
    (clusteredCubicNode s1 s2).eval x - (clusteredCubicNode s1 s2).eval y =
      (x - y) * (x ^ 2 + x * y + y ^ 2 - s1 * (x + y) + s2) := by
  simp only [clusteredCubicNode, eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_C]
  ring

/-- The two actual fiber-count balances imply the missing-value count and
its collision lower bound. No finite-field cardinality is assumed here. -/
theorem clustered_cubic_fiber_count (n0 n1 n2 n3 q : ℕ)
    (hclasses : n0 + n1 + n2 + n3 = q)
    (hpoints : n1 + 2 * n2 + 3 * n3 = q) :
    n0 = n2 + 2 * n3 ∧ 2 * n2 + 6 * n3 ≤ 3 * n0 := by
  omega

/-- The reciprocal model really vanishes. The actual inverse of alpha
replaces integral-domain cancellation; an inverse of b is unnecessary. -/
theorem clustered_cubic_reciprocal_root (a b s1 s2 α w αinv : R)
    (hrel : α * w = b ^ 2) (hα : α * αinv = 1)
    (hF : (clusteredCubicDefining a b s1 s2).eval α = 0) :
    (clusteredCubicReciprocal a b s1 s2).eval w = 0 := by
  have hid : α ^ 3 * (clusteredCubicReciprocal a b s1 s2).eval w =
      b ^ 4 * (clusteredCubicDefining a b s1 s2).eval α := by
    simp only [clusteredCubicReciprocal, clusteredCubicDefining, clusteredCubicNode,
      eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_C]
    calc
      _ = (α * w) ^ 3 + a * s2 * α * (α * w) ^ 2 -
          a * s1 * b ^ 2 * α ^ 2 * (α * w) + a * b ^ 4 * α ^ 3 := by ring
      _ = _ := by simp only [hrel]; ring
  have hz : α ^ 3 * (clusteredCubicReciprocal a b s1 s2).eval w = 0 := by
    rw [hid, hF, mul_zero]
  calc
    _ = (α * αinv) ^ 3 * (clusteredCubicReciprocal a b s1 s2).eval w := by
      rw [hα, one_pow, one_mul]
    _ = αinv ^ 3 * (α ^ 3 * (clusteredCubicReciprocal a b s1 s2).eval w) := by ring
    _ = 0 := by rw [hz, mul_zero]

/-- The reciprocal derivative relation uses the actual formal derivatives
of the written polynomials. It holds before imposing either root equation. -/
theorem clustered_cubic_reciprocal_derivative (a b s1 s2 α w : R)
    (hrel : α * w = b ^ 2) :
    w * (clusteredCubicReciprocal a b s1 s2).derivative.eval w =
      3 * (clusteredCubicReciprocal a b s1 s2).eval w -
        a * w ^ 2 * (clusteredCubicNode s1 s2).derivative.eval α := by
  simp only [clusteredCubicReciprocal, clusteredCubicNode,
    derivative_add, derivative_sub, derivative_mul, derivative_pow,
    derivative_X, derivative_C, eval_add, eval_sub, eval_mul, eval_pow,
    eval_X, eval_C, eval_zero, eval_one]
  calc
    _ = 3 * w ^ 3 + 2 * a * s2 * w ^ 2 - a * s1 * b ^ 2 * w := by ring
    _ = _ := by
      have hsq : α ^ 2 * w ^ 2 = b ^ 4 := by
        calc
          _ = (α * w) ^ 2 := by ring
          _ = _ := by rw [hrel]; ring
      calc
        _ = 3 * (w ^ 3 + a * s2 * w ^ 2 - a * s1 * b ^ 2 * w + a * b ^ 4) -
            a * (3 * (α ^ 2 * w ^ 2) - 2 * s1 * w * (α * w) + s2 * w ^ 2) := by
              rw [hsq, hrel]; ring
        _ = _ := by ring

/-- At a reciprocal root, the source's unit gates yield both the derivative
formula and an actual derivative inverse for the legal trace-dual readout. -/
theorem clustered_cubic_derivative_inverse (a b s1 s2 α w wi ai li : R)
    (hrel : α * w = b ^ 2)
    (hG : (clusteredCubicReciprocal a b s1 s2).eval w = 0)
    (hw : w * wi = 1) (ha : a * ai = 1)
    (hL : (clusteredCubicNode s1 s2).derivative.eval α * li = 1) :
    (clusteredCubicReciprocal a b s1 s2).derivative.eval w =
        -w * a * (clusteredCubicNode s1 s2).derivative.eval α ∧
      (clusteredCubicReciprocal a b s1 s2).derivative.eval w * (-wi * ai * li) = 1 := by
  have hid := clustered_cubic_reciprocal_derivative a b s1 s2 α w hrel
  rw [hG, mul_zero, zero_sub] at hid
  have hd : (clusteredCubicReciprocal a b s1 s2).derivative.eval w =
      -w * a * (clusteredCubicNode s1 s2).derivative.eval α := by
    calc
      _ = wi * (w * (clusteredCubicReciprocal a b s1 s2).derivative.eval w) := by
        rw [← mul_assoc, mul_comm wi w, hw, one_mul]
      _ = wi * (-(a * w ^ 2 * (clusteredCubicNode s1 s2).derivative.eval α)) := by
        rw [hid]
      _ = (-w * a * (clusteredCubicNode s1 s2).derivative.eval α) * (w * wi) := by ring
      _ = _ := by rw [hw, mul_one]
  refine ⟨hd, ?_⟩
  rw [hd]
  calc
    _ = (w * wi) * (a * ai) * ((clusteredCubicNode s1 s2).derivative.eval α * li) := by ring
    _ = 1 := by rw [hw, ha, hL]; ring

/-- The literal reciprocal atom has its claimed integral numerator after
clearing b squared; the division uses a certified inverse of b. -/
theorem clustered_cubic_atom_clear_denominator (b bi δ w : R)
    (hb : b * bi = 1) :
    b ^ 2 * (1 - δ * w * bi ^ 2) = b ^ 2 - δ * w := by
  calc
    _ = b ^ 2 - δ * w * (b * bi) ^ 2 := by ring
    _ = _ := by rw [hb]; ring

#print axioms clustered_cubic_collision_identity
#print axioms clustered_cubic_fiber_count
#print axioms clustered_cubic_reciprocal_root
#print axioms clustered_cubic_reciprocal_derivative
#print axioms clustered_cubic_derivative_inverse
#print axioms clustered_cubic_atom_clear_denominator

end SemiprimeDiscussion
