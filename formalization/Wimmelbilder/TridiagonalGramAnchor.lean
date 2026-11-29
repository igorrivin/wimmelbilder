import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

section Continuant
variable {R : Type*} [CommRing R]

/-- The initialized diagonal produced by literal unit pivots. -/
def gramAnchorDiagonal (r : ℕ → Rˣ) : ℕ → R
  | 0 => r 0
  | n + 1 => (r (n + 1) : R) + ↑((r n)⁻¹)

/-- The actual monic Jacobi continuant, with off-diagonal entries one. -/
noncomputable def gramAnchorContinuant (d : ℕ → R) : ℕ → R[X]
  | 0 => 1
  | 1 => X + C (d 0)
  | n + 2 => (X + C (d (n + 1))) * gramAnchorContinuant d (n + 1) -
      gramAnchorContinuant d n

/-- The public diagonal determines the entire sequence of unit pivots. -/
theorem gram_anchor_diagonal_injective :
    Function.Injective (gramAnchorDiagonal (R := R)) := by
  intro r s h
  funext n
  induction n with
  | zero =>
    apply Units.ext
    exact congrFun h 0
  | succ n ih =>
    apply Units.ext
    have hn := congrFun h (n + 1)
    simp only [gramAnchorDiagonal, ih] at hn
    exact add_right_cancel hn

/-- Constant terms are the actual pivot products, derived by cancellation
in the initialized recurrence rather than an assumed determinant formula. -/
theorem gram_anchor_constant (r : ℕ → Rˣ) (n : ℕ) :
    (gramAnchorContinuant (gramAnchorDiagonal r) n).eval 0 =
      ∏ i ∈ Finset.range n, (r i : R) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [gramAnchorContinuant]
  | one => simp [gramAnchorContinuant, gramAnchorDiagonal]
  | more n ih₀ ih₁ =>
    simp only [gramAnchorContinuant, eval_sub, eval_mul, eval_add,
      eval_X, eval_C, zero_add, ih₀, ih₁, gramAnchorDiagonal]
    simp only [Finset.prod_range_succ]
    have hu : (↑((r n)⁻¹) : R) * (r n : R) = 1 := Units.inv_mul (r n)
    calc
      _ = (r (n + 1) : R) * ((∏ i ∈ Finset.range n, (r i : R)) * r n) +
          (∏ i ∈ Finset.range n, (r i : R)) * (↑((r n)⁻¹) * (r n : R)) -
          (∏ i ∈ Finset.range n, (r i : R)) := by ring
      _ = _ := by rw [hu]; ring

/-- Consecutive continuants have an explicitly propagated Bezout identity. -/
theorem gram_anchor_bezout (d : ℕ → R) (n : ℕ) :
    ∃ a b : R[X], a * gramAnchorContinuant d (n + 1) +
      b * gramAnchorContinuant d n = 1 := by
  induction n with
  | zero => exact ⟨0, 1, by simp [gramAnchorContinuant]⟩
  | succ n ih =>
    obtain ⟨a, b, hab⟩ := ih
    refine ⟨-b, a + b * (X + C (d (n + 1))), ?_⟩
    change -b * gramAnchorContinuant d (n + 2) +
      (a + b * (X + C (d (n + 1)))) * gramAnchorContinuant d (n + 1) = 1
    rw [gramAnchorContinuant]
    calc
      _ = a * gramAnchorContinuant d (n + 1) +
          b * gramAnchorContinuant d n := by ring
      _ = 1 := hab

/-- At a root of the new continuant, the preceding one has an actual
polynomially described inverse. No other prefix is asserted to be a unit. -/
theorem gram_anchor_previous_inverse (d : ℕ → R) (n : ℕ) (z : R)
    (hz : (gramAnchorContinuant d (n + 1)).eval z = 0) :
    ∃ b : R[X], b.eval z * (gramAnchorContinuant d n).eval z = 1 := by
  obtain ⟨a, b, hab⟩ := gram_anchor_bezout d n
  refine ⟨b, ?_⟩
  have he := congrArg (fun p : R[X] => p.eval z) hab
  simpa only [eval_add, eval_mul, eval_one, hz, mul_zero, zero_add] using he

end Continuant

section Prefix
variable {G : Type*} [CommGroup G] {n : ℕ}

/-- Cumulative products, with their initialized coordinate, are bijective.
The inverse uses successive ratios of the actual prefix coordinates. -/
def gramPrefixEquiv (n : ℕ) : (Fin n → G) ≃
    {p : Fin (n + 1) → G // p 0 = 1} where
  toFun x := ⟨Fin.partialProd x, Fin.partialProd_zero x⟩
  invFun p i := (p.val i.castSucc)⁻¹ * p.val i.succ
  left_inv x := by
    funext i
    exact Fin.partialProd_right_inv x i
  right_inv p := by
    apply Subtype.ext
    have hp := Fin.partialProd_left_inv p.val
    simpa only [p.property, one_smul] using hp

/-- Squaring commutes with the literal cumulative product. -/
theorem gram_prefix_square (x : Fin n → G) (i : Fin (n + 1)) :
    (Fin.partialProd x i) ^ 2 = Fin.partialProd (fun j => x j ^ 2) i := by
  induction i using Fin.inductionOn with
  | zero => simp
  | succ i ih => rw [Fin.partialProd_succ, Fin.partialProd_succ, mul_pow, ih]

/-- The cumulative-product bijection restricts to the full prescribed
square fibers, not merely to selected or known roots in those fibers. -/
def gramPrefixSquareEquiv (r : Fin n → G) :
    {x : Fin n → G // ∀ i, x i ^ 2 = r i} ≃
      {p : Fin (n + 1) → G // p 0 = 1 ∧
        ∀ i, p i ^ 2 = Fin.partialProd r i} where
  toFun x := ⟨Fin.partialProd x.val, Fin.partialProd_zero x.val, by
    intro i
    rw [gram_prefix_square]
    have hx : (fun j => x.val j ^ 2) = r := funext x.property
    rw [hx]⟩
  invFun p := ⟨fun i => (p.val i.castSucc)⁻¹ * p.val i.succ, by
    intro i
    rw [mul_pow, inv_pow, p.property.2, p.property.2]
    exact Fin.partialProd_right_inv r i⟩
  left_inv x := by
    apply Subtype.ext
    funext i
    exact Fin.partialProd_right_inv x.val i
  right_inv p := by
    apply Subtype.ext
    have hp := Fin.partialProd_left_inv p.val
    simpa only [p.property.1, one_smul] using hp

/-- The actual restricted equivalence gives exact finite-fiber cardinality.
No equal-size or uniform-distribution conclusion is supplied as a premise. -/
theorem gram_prefix_square_card (r : Fin n → G) :
    Nat.card {x : Fin n → G // ∀ i, x i ^ 2 = r i} =
      Nat.card {p : Fin (n + 1) → G // p 0 = 1 ∧
        ∀ i, p i ^ 2 = Fin.partialProd r i} :=
  Nat.card_congr (gramPrefixSquareEquiv r)

end Prefix

#print axioms gram_anchor_diagonal_injective
#print axioms gram_anchor_constant
#print axioms gram_anchor_bezout
#print axioms gram_anchor_previous_inverse
#print axioms gramPrefixEquiv
#print axioms gram_prefix_square
#print axioms gramPrefixSquareEquiv
#print axioms gram_prefix_square_card

end SemiprimeDiscussion
