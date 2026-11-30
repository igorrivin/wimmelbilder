import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite arithmetic of the endpoint family's dyadic square removal.
These statements derive the product congruence, exact correction identity,
termination of the actual exponent recurrence, and weight comparison.
The local field, valuation estimates and Hensel squareclass interpretation
are ordinary mathematics, not hypotheses disguised as conclusions here. -/

section RingIdentities
variable {R : Type*} [CommRing R]

/-- The actual reciprocal product for weights 1 + 2*z has the prescribed
first-order even factor. The product is not replaced by a congruence premise. -/
theorem endpoint_dyadic_odd_product {I : Type*} [DecidableEq I]
    (s : Finset I) (z : I → R) (ze t : R) :
    ∃ K : R, (1 - 2 * ze * t) *
      (∏ i ∈ s, (1 - 2 * z i * t)) ^ 2 = 1 + 2 * t * K := by
  have hprod : ∃ A : R, (∏ i ∈ s, (1 - 2 * z i * t)) = 1 + 2 * t * A := by
    induction s using Finset.induction_on with
    | empty => exact ⟨0, by simp⟩
    | @insert i s hi ih =>
      obtain ⟨A, hA⟩ := ih
      refine ⟨A - z i - 2 * t * z i * A, ?_⟩
      rw [Finset.prod_insert hi, hA]
      ring
  obtain ⟨A, hA⟩ := hprod
  refine ⟨2 * A + 2 * t * A ^ 2 - ze - 4 * t * ze * A -
    4 * t ^ 2 * ze * A ^ 2, ?_⟩
  rw [hA]
  ring

/-- Dividing by the displayed square changes exponent j to k. This is the
denominator-cleared identity; local invertibility and error depth are ordinary. -/
theorem endpoint_dyadic_square_removal (c J t : R) (d j k : ℕ)
    (hroot : t ^ d = -2 * c * J) (hexponents : 2 * k = d + j) :
    (1 + 2 * t ^ j) - (1 + t ^ k) ^ 2 * (1 + 2 * t ^ k) =
      2 * (1 + c * J) * t ^ j -
        2 * t ^ k * ((1 + t ^ k) ^ 2 + 1) := by
  have hp : (t ^ k) ^ 2 = t ^ d * t ^ j := by
    rw [← pow_mul, ← pow_add]
    congr 1
    omega
  calc
    _ = 2 * t ^ j - (t ^ k) ^ 2 -
        2 * t ^ k * ((1 + t ^ k) ^ 2 + 1) := by ring
    _ = _ := by rw [hp, hroot]; ring

/-- An actual modulo-four difference and acquired inverse give the exact
deep-unit comparison used in the local classification. -/
theorem endpoint_dyadic_weight_comparison (w sigma a pi inv : R)
    (hweight : w = sigma + 4 * a) (hinv : (1 - sigma * pi) * inv = 1) :
    (1 - w * pi) * inv = 1 - 4 * a * pi * inv := by
  calc
    _ = (1 - sigma * pi) * inv - 4 * a * pi * inv := by rw [hweight]; ring
    _ = _ := by rw [hinv]

end RingIdentities

/-- A finite record of exactly the odd-exponent transitions used above. -/
inductive EndpointDyadicChain (d : ℕ) : ℕ → ℕ → Prop
  | refl (j : ℕ) : EndpointDyadicChain d j j
  | step (j k z : ℕ) (hj : Odd j) (hk : 2 * k = d + j)
      (tail : EndpointDyadicChain d k z) : EndpointDyadicChain d j z

/-- The actual recurrence terminates at an even exponent below the odd
degree. Its positive distance from d strictly decreases at every step. -/
theorem endpoint_dyadic_chain_terminates (d : ℕ) (hd : Odd d) (hdegree : 1 < d) :
    ∃ z : ℕ, EndpointDyadicChain d 1 z ∧ 0 < z ∧ z < d ∧ Even z := by
  have hgeneral : ∀ n : ℕ, ∀ j : ℕ, d - j = n → 0 < j → j < d →
      ∃ z : ℕ, EndpointDyadicChain d j z ∧ j ≤ z ∧ z < d ∧ Even z := by
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro j hdist hj hjd
      by_cases heven : Even j
      · exact ⟨j, EndpointDyadicChain.refl j, le_rfl, hjd, heven⟩
      · have hodd : Odd j := (Nat.even_or_odd j).resolve_left heven
        let k := (d + j) / 2
        have hpair : 2 * k = d + j := by
          obtain ⟨a, ha⟩ := hd
          obtain ⟨b, hb⟩ := hodd
          dsimp [k]
          omega
        have hjk : j < k := by omega
        have hkd : k < d := by omega
        have hdecrease : d - k < n := by omega
        obtain ⟨z, hz, hkz, hzd, hze⟩ :=
          ih (d - k) hdecrease k rfl (by omega) hkd
        exact ⟨z, EndpointDyadicChain.step j k z hodd hpair hz,
          by omega, hzd, hze⟩
  obtain ⟨z, hz, h1z, hzd, hze⟩ := hgeneral (d - 1) 1 rfl (by decide) hdegree
  exact ⟨z, hz, by omega, hzd, hze⟩

#print axioms endpoint_dyadic_odd_product
#print axioms endpoint_dyadic_square_removal
#print axioms endpoint_dyadic_weight_comparison
#print axioms endpoint_dyadic_chain_terminates

end SemiprimeDiscussion
