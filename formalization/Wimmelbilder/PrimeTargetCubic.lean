import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
Literal binary-cubic transformations, common target values, modular root
transport and an integer trace obstruction.  Coefficient acquisition,
irreducibility, real signature, integrality of a hypothetical field root,
private fibers and running time are ordinary source obligations.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false

def primeTargetCubicValue {R : Type*} [CommRing R]
    (ell u A B X Y : R) : R :=
  A * X ^ 3 + B * X ^ 2 * Y - 3 * u * X * Y ^ 2 + ell * Y ^ 3

/-- The displayed coefficient equations derive the actual binary change
of variables, without a transformation identity as a premise. -/
theorem prime_target_cubic_transform {R : Type*} [CommRing R]
    (ell u k A B X Y : R)
    (hB : ell * B = 3 * u ^ 2 + k)
    (hA : ell ^ 2 * A = 1 - u ^ 3 - k * u) :
    primeTargetCubicValue ell u A B (ell * Y) (X + u * Y) =
      ell * (X ^ 3 + k * X * Y ^ 2 + Y ^ 3) := by
  dsimp [primeTargetCubicValue]
  linear_combination ell * Y ^ 3 * hA + ell * Y ^ 2 * (X + u * Y) * hB

/-- Three literal integer-coordinate values follow from the acquired
coefficient equations.  No common-value premise is supplied. -/
theorem prime_target_cubic_three_values {R : Type*} [CommRing R]
    (ell u k A B : R)
    (hB : ell * B = 3 * u ^ 2 + k)
    (hA : ell ^ 2 * A = 1 - u ^ 3 - k * u) :
    primeTargetCubicValue ell u A B 0 1 = ell ∧
      primeTargetCubicValue ell u A B ell u = ell ∧
      primeTargetCubicValue ell u A B (-k * ell) (1 - k * u) = ell := by
  constructor
  · simp [primeTargetCubicValue]
  constructor
  · simpa using prime_target_cubic_transform ell u k A B 0 1 hB hA
  · calc
      primeTargetCubicValue ell u A B (-k * ell) (1 - k * u) =
          primeTargetCubicValue ell u A B (ell * (-k)) (1 + u * (-k)) := by
        congr 1 <;> ring
      _ = ell * (1 ^ 3 + k * 1 * (-k) ^ 2 + (-k) ^ 3) :=
        prime_target_cubic_transform ell u k A B 1 (-k) hB hA
      _ = ell := by ring

/-- The actual cleared specialization identity and the resulting root
equivalence use explicit inverse witnesses for the two modular units. -/
theorem prime_target_cubic_calibration {R : Type*} [CommRing R]
    (ell u k A B g gi li : R)
    (hB : ell * B = 3 * u ^ 2 + k)
    (hA : ell ^ 2 * A = 1 - u ^ 3 - k * u)
    (hg : g * gi = 1) (hl : ell * li = 1) :
    ell ^ 2 * primeTargetCubicValue ell u A B g 1 =
        -((u * g - ell) ^ 3 + k * (u * g - ell) * g ^ 2 - g ^ 3) ∧
      (primeTargetCubicValue ell u A B g 1 = 0 ↔
        (u - ell * gi) ^ 3 + k * (u - ell * gi) - 1 = 0) := by
  have hclear : ell ^ 2 * primeTargetCubicValue ell u A B g 1 =
      -((u * g - ell) ^ 3 + k * (u * g - ell) * g ^ 2 - g ^ 3) := by
    dsimp [primeTargetCubicValue]
    linear_combination g ^ 3 * hA + ell * g ^ 2 * hB
  have hgr : g * (u - ell * gi) = u * g - ell := by
    calc
      g * (u - ell * gi) = u * g - ell * (g * gi) := by ring
      _ = u * g - ell := by rw [hg]; ring
  have hnorm : g ^ 3 * ((u - ell * gi) ^ 3 + k * (u - ell * gi) - 1) =
      (u * g - ell) ^ 3 + k * (u * g - ell) * g ^ 2 - g ^ 3 := by
    rw [← hgr]
    ring
  have hgi : gi ^ 3 * g ^ 3 = 1 := by
    calc
      gi ^ 3 * g ^ 3 = (g * gi) ^ 3 := by ring
      _ = 1 := by rw [hg, one_pow]
  have hli : li ^ 2 * ell ^ 2 = 1 := by
    calc
      li ^ 2 * ell ^ 2 = (ell * li) ^ 2 := by ring
      _ = 1 := by rw [hl, one_pow]
  refine ⟨hclear, ?_⟩
  constructor
  · intro hf
    have hp : (u * g - ell) ^ 3 + k * (u * g - ell) * g ^ 2 - g ^ 3 = 0 := by
      rw [hf, mul_zero] at hclear
      exact neg_eq_zero.mp hclear.symm
    have hz : g ^ 3 * ((u - ell * gi) ^ 3 + k * (u - ell * gi) - 1) = 0 :=
      hnorm.trans hp
    have hc := congrArg (fun z : R => gi ^ 3 * z) hz
    simpa only [← mul_assoc, hgi, one_mul, mul_zero] using hc
  · intro hc
    have hp : (u * g - ell) ^ 3 + k * (u * g - ell) * g ^ 2 - g ^ 3 = 0 := by
      rw [← hnorm, hc, mul_zero]
    have hz : ell ^ 2 * primeTargetCubicValue ell u A B g 1 = 0 := by
      rw [hclear, hp, neg_zero]
    have hf := congrArg (fun z : R => li ^ 2 * z) hz
    simpa only [← mul_assoc, hli, one_mul, mul_zero] using hf

/-- The source cubic equation supplies an explicit inverse and identifies
the second atom as the literal cube of the first. -/
theorem prime_target_cubic_unit_relation {R : Type*} [CommRing R]
    (k eta : R) (hroot : eta ^ 3 + k * eta = 1) :
    eta * (eta ^ 2 + k) = 1 ∧ 1 - k * eta = eta ^ 3 := by
  constructor
  · linear_combination hroot
  · linear_combination -hroot

/-- Actual integer trace equations of a hypothetical square force four
to divide the parameter; no field-square conclusion is a premise. -/
theorem prime_target_cubic_trace_four (k t s : ℤ)
    (hfirst : t ^ 2 = 2 * s) (hsecond : k = s ^ 2 - 2 * t) :
    (4 : ℤ) ∣ k := by
  have htmod : t % 2 = 0 := by
    have ht := Int.sq_emod_four t
    omega
  obtain ⟨q, ht⟩ : ∃ q : ℤ, t = 2 * q := ⟨t / 2, by omega⟩
  have hs : s = 2 * q ^ 2 := by
    rw [ht] at hfirst
    nlinarith [hfirst]
  refine ⟨q ^ 4 - q, ?_⟩
  rw [hsecond, hs, ht]
  ring

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.prime_target_cubic_transform
#print axioms SemiprimeDiscussion.prime_target_cubic_three_values
#print axioms SemiprimeDiscussion.prime_target_cubic_calibration
#print axioms SemiprimeDiscussion.prime_target_cubic_unit_relation
#print axioms SemiprimeDiscussion.prime_target_cubic_trace_four
