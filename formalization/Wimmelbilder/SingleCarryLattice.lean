import Wimmelbilder.SuccessWeightedProfileCap
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Integer coordinates for the single-scale carry polytope. These lemmas
check the affine output index, its range, and uniqueness of the quotient
coordinates. They do not formalize a lattice generating-function algorithm
or its characteristic-two specialization. -/

def oddCarryRemainder (a P u v : ℤ) : ℤ :=
  (2 * a + 1) * (2 * u + 1) - 2 * P * (2 * v + 1)

def oddCarryIndex (a P u v : ℤ) : ℤ :=
  (2 * a + 1) * u + a - 2 * P * v - P

theorem odd_carry_remainder_index (a P u v : ℤ) :
    oddCarryRemainder a P u v = 2 * oddCarryIndex a P u v + 1 := by
  unfold oddCarryRemainder oddCarryIndex
  ring

theorem odd_carry_index_range (a P u v : ℤ) :
    (1 ≤ oddCarryRemainder a P u v ∧
      oddCarryRemainder a P u v ≤ 2 * P - 1) ↔
    (0 ≤ oddCarryIndex a P u v ∧ oddCarryIndex a P u v < P) := by
  rw [odd_carry_remainder_index]
  omega

/-- A modular interval of width at most its positive period has at most
one quotient for a fixed numerator. Endpoints are half open. -/
theorem band_quotient_unique (p x lo hi q₁ q₂ : ℤ)
    (hp : 0 < p) (hwidth : hi ≤ lo + p)
    (h₁lo : lo ≤ x - p * q₁) (h₁hi : x - p * q₁ < hi)
    (h₂lo : lo ≤ x - p * q₂) (h₂hi : x - p * q₂ < hi) : q₁ = q₂ := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hq : q₁ + 1 ≤ q₂ := by omega
    have hm := mul_le_mul_of_nonneg_left hq (le_of_lt hp)
    nlinarith
  · have hq : q₂ + 1 ≤ q₁ := by omega
    have hm := mul_le_mul_of_nonneg_left hq (le_of_lt hp)
    nlinarith

theorem raw_mask_quotient_unique (p alpha beta u L U t₁ t₂ : ℤ)
    (hp : 0 < p) (hL : 0 ≤ L) (hU : U ≤ p)
    (h₁ : L ≤ alpha * u + beta - p * t₁ ∧
      alpha * u + beta - p * t₁ ≤ U - 1)
    (h₂ : L ≤ alpha * u + beta - p * t₂ ∧
      alpha * u + beta - p * t₂ ≤ U - 1) : t₁ = t₂ := by
  exact band_quotient_unique p (alpha * u + beta) L U t₁ t₂
    hp (by omega) h₁.1 (by omega) h₂.1 (by omega)

/-- A canonical modular interval is exactly its quotient band. -/
theorem modular_interval_iff_band (x p L U : ℤ)
    (hL : 0 ≤ L) (hU : U ≤ p) :
    (L ≤ x % p ∧ x % p < U) ↔
      ∃ t : ℤ, L ≤ x - p * t ∧ x - p * t < U := by
  constructor
  · intro h
    refine ⟨x / p, ?_⟩
    have he := Int.emod_add_mul_ediv x p
    omega
  · rintro ⟨t, ht⟩
    have hr : (x - p * t) % p = x - p * t :=
      Int.emod_eq_of_lt (by omega) (by omega)
    have hx : x = p * t + (x - p * t) := by ring
    have hm : x % p = x - p * t := by
      conv_lhs => rw [hx]
      simpa using hr
    simpa [hm] using ht

/-- The odd-quotient carry band is precisely the open upper half of
the doubled-modulus residue interval. Odd products with even K cannot
occupy the excluded midpoint. -/
theorem upper_carry_band_iff (x K : ℤ) (hK : 0 < K) :
    (∃ v : ℤ, 1 ≤ x - K * (2 * v + 1) ∧
      x - K * (2 * v + 1) ≤ K - 1) ↔
    (K + 1 ≤ x % (2 * K) ∧ x % (2 * K) ≤ 2 * K - 1) := by
  constructor
  · rintro ⟨v, hv⟩
    let y := x - K * (2 * v + 1)
    have hy : 1 ≤ y ∧ y ≤ K - 1 := hv
    have hx : x = (2 * K) * v + (K + y) := by dsimp [y]; ring
    have hr : (K + y) % (2 * K) = K + y :=
      Int.emod_eq_of_lt (by omega) (by omega)
    have hm : x % (2 * K) = K + y := by
      conv_lhs => rw [hx]
      simpa using hr
    omega
  · intro h
    refine ⟨x / (2 * K), ?_⟩
    have he := Int.emod_add_mul_ediv x (2 * K)
    have hy : x - K * (2 * (x / (2 * K)) + 1) = x % (2 * K) - K := by
      nlinarith
    rw [hy]
    omega

theorem odd_carry_quotient_unique (a P u v₁ v₂ : ℤ)
    (hP : 0 < P)
    (h₁ : 1 ≤ oddCarryRemainder a P u v₁ ∧
      oddCarryRemainder a P u v₁ ≤ 2 * P - 1)
    (h₂ : 1 ≤ oddCarryRemainder a P u v₂ ∧
      oddCarryRemainder a P u v₂ ≤ 2 * P - 1) : v₁ = v₂ := by
  have e₁ : oddCarryRemainder a P u v₁ =
      ((2 * a + 1) * (2 * u + 1) - 2 * P) - (4 * P) * v₁ := by
    unfold oddCarryRemainder
    ring
  have e₂ : oddCarryRemainder a P u v₂ =
      ((2 * a + 1) * (2 * u + 1) - 2 * P) - (4 * P) * v₂ := by
    unfold oddCarryRemainder
    ring
  rw [e₁] at h₁
  rw [e₂] at h₂
  exact band_quotient_unique (4 * P)
    ((2 * a + 1) * (2 * u + 1) - 2 * P) 1 (2 * P) v₁ v₂
    (by omega) (by omega) h₁.1 (by omega) h₂.1 (by omega)

/-- The same source coordinate cannot acquire multiplicity through the
two quotient coordinates in the three-dimensional lattice encoding. -/
theorem single_carry_auxiliary_unique
    (a P p alpha beta u L U t₁ t₂ v₁ v₂ : ℤ)
    (hP : 0 < P) (hp : 0 < p) (hL : 0 ≤ L) (hU : U ≤ p)
    (ht₁ : L ≤ alpha * u + beta - p * t₁ ∧
      alpha * u + beta - p * t₁ ≤ U - 1)
    (ht₂ : L ≤ alpha * u + beta - p * t₂ ∧
      alpha * u + beta - p * t₂ ≤ U - 1)
    (hv₁ : 1 ≤ oddCarryRemainder a P u v₁ ∧
      oddCarryRemainder a P u v₁ ≤ 2 * P - 1)
    (hv₂ : 1 ≤ oddCarryRemainder a P u v₂ ∧
      oddCarryRemainder a P u v₂ ≤ 2 * P - 1) :
    t₁ = t₂ ∧ v₁ = v₂ := by
  exact ⟨raw_mask_quotient_unique p alpha beta u L U t₁ t₂ hp hL hU ht₁ ht₂,
    odd_carry_quotient_unique a P u v₁ v₂ hP hv₁ hv₂⟩

#print axioms odd_carry_remainder_index
#print axioms odd_carry_index_range
#print axioms band_quotient_unique
#print axioms raw_mask_quotient_unique
#print axioms modular_interval_iff_band
#print axioms upper_carry_band_iff
#print axioms odd_carry_quotient_unique
#print axioms single_carry_auxiliary_unique

end SemiprimeDiscussion
