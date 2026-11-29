import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual carries and digit removal for principal units. The power and
finite-product expansions are derived by induction. Concrete prime-power
residue rings supply nilpotence and an explicit geometric inverse. The
identities also hold for composite natural bases; no group presentation,
conductor, integer-kernel algorithm or sampling bound is assumed here. -/

section Ring
variable {R : Type*} [CommRing R]

/-- The full power has an actual second-order remainder. -/
theorem principal_power_second_order (q z : R) (n : ℕ) :
    ∃ w : R, (1 + q * z) ^ n = 1 + (n : R) * q * z + q ^ 2 * w := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨w, hw⟩ := ih
    refine ⟨w + (n : R) * z ^ 2 + q * w * z, ?_⟩
    rw [pow_succ, hw, Nat.cast_add, Nat.cast_one]
    ring

/-- A finite product of actual powered generators retains the sum of
its first-order digits, with all higher terms in the squared scalar. -/
theorem principal_product_powers_second_order {I : Type*} [DecidableEq I]
    (s : Finset I) (q : R) (z : I → R) (n : I → ℕ) :
    ∃ w : R, (∏ i ∈ s, (1 + q * z i) ^ n i) =
      1 + q * (∑ i ∈ s, (n i : R) * z i) + q ^ 2 * w := by
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨v, hv⟩ := principal_power_second_order q (z i) (n i)
    obtain ⟨w, hw⟩ := ih
    let t : R := ∑ j ∈ s, (n j : R) * z j
    refine ⟨v + w + (n i : R) * z i * t +
      q * ((n i : R) * z i * w + v * t) + q ^ 2 * v * w, ?_⟩
    rw [Finset.prod_insert hi, Finset.sum_insert hi, hv, hw]
    dsimp [t]
    ring

/-- Squaring a level-k scalar moves it into the next level for k≥1. -/
theorem principal_level_square (p k : ℕ) (hk : 1 ≤ k) :
    ((p : R) ^ k) ^ 2 = (p : R) ^ (k + 1) * (p : R) ^ (k - 1) := by
  rw [← pow_mul, ← pow_add]
  congr 1
  omega

/-- The next base power removes one principal-unit digit. This is true
for every natural base, so it includes the prime two without exception. -/
theorem principal_power_raises_level (p k : ℕ) (hk : 1 ≤ k) (z : R) :
    ∃ w : R, (1 + (p : R) ^ k * z) ^ p = 1 + (p : R) ^ (k + 1) * w := by
  obtain ⟨w, hw⟩ := principal_power_second_order ((p : R) ^ k) z p
  refine ⟨z + (p : R) ^ (k - 1) * w, ?_⟩
  rw [hw, principal_level_square p k hk, pow_succ]
  ring

/-- Repeated powering gives an explicit deeper-level carry; the desired
annihilation is not supplied as a nilpotence or group-order premise. -/
theorem principal_iterated_power (p : ℕ) (z : R) (t : ℕ) :
    ∃ w : R, (1 + (p : R) * z) ^ (p ^ t) =
      1 + (p : R) ^ (t + 1) * w := by
  induction t with
  | zero => exact ⟨z, by simp⟩
  | succ t ih =>
    obtain ⟨v, hv⟩ := ih
    obtain ⟨w, hw⟩ := principal_power_raises_level p (t + 1) (by omega) v
    refine ⟨w, ?_⟩
    rw [pow_succ p t, pow_mul, hv]
    exact hw

/-- The finite powered-generator product has the required next-level
carry from its literal digits and scalar powers. -/
theorem principal_product_layer {I : Type*} [DecidableEq I]
    (s : Finset I) (p k : ℕ) (hk : 1 ≤ k) (z : I → R) (n : I → ℕ) :
    ∃ w : R, (∏ i ∈ s, (1 + (p : R) ^ k * z i) ^ n i) =
      1 + (p : R) ^ k * (∑ i ∈ s, (n i : R) * z i) +
        (p : R) ^ (k + 1) * w := by
  obtain ⟨w, hw⟩ := principal_product_powers_second_order s ((p : R) ^ k) z n
  refine ⟨(p : R) ^ (k - 1) * w, ?_⟩
  rw [hw, principal_level_square p k hk]
  ring

/-- A verified generator product with the acquired leading digits
actually removes that layer when its inverse is applied. -/
theorem principal_layer_peeling {I : Type*} [DecidableEq I]
    (s : Finset I) (p k : ℕ) (hk : 1 ≤ k) (z : I → R) (n : I → ℕ)
    (x t : R) (v : Rˣ)
    (hv : (v : R) = ∏ i ∈ s, (1 + (p : R) ^ k * z i) ^ n i)
    (hx : x = 1 + (p : R) ^ k * (∑ i ∈ s, (n i : R) * z i) +
      (p : R) ^ (k + 1) * t) :
    ∃ w : R, x * (↑v⁻¹ : R) = 1 + (p : R) ^ (k + 1) * w := by
  obtain ⟨u, hu⟩ := principal_product_layer s p k hk z n
  have he : x = (v : R) + (p : R) ^ (k + 1) * (t - u) := by
    rw [hx, hv, hu]
    ring
  refine ⟨(t - u) * (↑v⁻¹ : R), ?_⟩
  rw [he, add_mul, Units.mul_inv]
  ring

/-- The finite geometric sum is the explicit inverse certificate. -/
theorem principal_geometric_inverse (z : R) (b : ℕ) (hz : z ^ b = 0) :
    (∑ i ∈ Finset.range b, (-z) ^ i) * (1 + z) = 1 := by
  have hn : (-z) ^ b = 0 := by rw [neg_pow, hz, mul_zero]
  simpa only [sub_neg_eq_add, hn, sub_zero] using geom_sum_mul_neg (-z) b

def principalGeometricUnit (z : R) (b : ℕ) (hz : z ^ b = 0) : Rˣ where
  val := 1 + z
  inv := ∑ i ∈ Finset.range b, (-z) ^ i
  val_inv := by
    rw [mul_comm]
    exact principal_geometric_inverse z b hz
  inv_val := principal_geometric_inverse z b hz

end Ring

/-- The numerical modulus itself proves nilpotence and supplies the
actual principal unit and its inverse, including zero/trivial cases. -/
def principalZModUnit (p b : ℕ) (z : ZMod (p ^ b)) : (ZMod (p ^ b))ˣ :=
  principalGeometricUnit ((p : ZMod (p ^ b)) * z) b (by
    rw [mul_pow]
    have hp : (p : ZMod (p ^ b)) ^ b = 0 := by
      rw [← Nat.cast_pow]
      exact ZMod.natCast_self (p ^ b)
    rw [hp, zero_mul])

/-- A concrete principal residue is killed by the displayed base power.
No primality, order oracle, or finite-ring presentation is assumed. -/
theorem principal_zmod_power_killed (p b : ℕ) (hb : 1 ≤ b)
    (z : ZMod (p ^ b)) :
    (principalZModUnit p b z : ZMod (p ^ b)) ^ (p ^ (b - 1)) = 1 := by
  obtain ⟨w, hw⟩ := principal_iterated_power p z (b - 1)
  have he : b - 1 + 1 = b := by omega
  have hp : (p : ZMod (p ^ b)) ^ b = 0 := by
    rw [← Nat.cast_pow]
    exact ZMod.natCast_self (p ^ b)
  change (1 + (p : ZMod (p ^ b)) * z) ^ (p ^ (b - 1)) = 1
  simpa only [he, hp, zero_mul, add_zero] using hw

#print axioms principal_power_second_order
#print axioms principal_product_powers_second_order
#print axioms principal_level_square
#print axioms principal_power_raises_level
#print axioms principal_iterated_power
#print axioms principal_product_layer
#print axioms principal_layer_peeling
#print axioms principal_geometric_inverse
#print axioms principalZModUnit
#print axioms principal_zmod_power_killed

end SemiprimeDiscussion
