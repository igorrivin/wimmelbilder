import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual half-endpoint arithmetic and unit-power reuse. The group may be
instantiated with modular units. No helper runtime or dyadic-order assertion
is assumed to be formalized by these identities. -/

theorem half_sum_parity_carry (r s : ℕ) :
    (r + s) / 2 = r / 2 + s / 2 + (r % 2) * (s % 2) := by
  have hr : r % 2 = 0 ∨ r % 2 = 1 := by omega
  have hs : s % 2 = 0 ∨ s % 2 = 1 := by omega
  rcases hr with hr | hr <;> rcases hs with hs | hs <;>
    simp only [hr, hs, Nat.zero_mul, Nat.mul_zero, Nat.one_mul] <;> omega

def cachedHalfPrefixLift {G : Type*} [Group G] (g : G) (r : ℕ) : G :=
  g ^ (1 - (↑(r / 2) : ℤ))

theorem cached_half_lift_product
    {G : Type*} [Group G] (g : G) (r s : ℕ) :
    cachedHalfPrefixLift g (r + s) =
      cachedHalfPrefixLift g r * cachedHalfPrefixLift g s *
        g ^ (-1 - (↑((r % 2) * (s % 2)) : ℤ)) := by
  have hh : (↑((r + s) / 2) : ℤ) =
      (↑(r / 2) : ℤ) + (↑(s / 2) : ℤ) + (↑((r % 2) * (s % 2)) : ℤ) := by
    exact_mod_cast half_sum_parity_carry r s
  unfold cachedHalfPrefixLift
  rw [← zpow_add, ← zpow_add]
  congr 1
  omega

theorem cached_half_lift_product_cases
    {G : Type*} [Group G] (g : G) (r s : ℕ) :
    cachedHalfPrefixLift g (r + s) =
      cachedHalfPrefixLift g r * cachedHalfPrefixLift g s *
        (if r % 2 = 1 ∧ s % 2 = 1 then g ^ (-2 : ℤ) else g ^ (-1 : ℤ)) := by
  rw [cached_half_lift_product]
  have hr : r % 2 = 0 ∨ r % 2 = 1 := by omega
  have hs : s % 2 = 0 ∨ s % 2 = 1 := by omega
  rcases hr with hr | hr <;> rcases hs with hs | hs <;> simp [hr, hs]

/-- The original full-prefix lift is also recovered from the one cached
half-prefix lift, without another exponentiation. -/
theorem cached_half_lift_recovers_full
    {G : Type*} [Group G] (g : G) (r : ℕ) :
    g ^ (1 - (r : ℤ)) =
      cachedHalfPrefixLift g r * cachedHalfPrefixLift g r *
        g ^ (-1 - (↑(r % 2) : ℤ)) := by
  have hr : (r : ℤ) = 2 * (↑(r / 2) : ℤ) + (↑(r % 2) : ℤ) := by
    exact_mod_cast (show r = 2 * (r / 2) + r % 2 by omega)
  unfold cachedHalfPrefixLift
  rw [← zpow_add, ← zpow_add]
  congr 1
  omega

/-- Shifting an endpoint by twice m changes its cached half-prefix lift by
g^(-m). Thus reducing that endpoint can discard a nontrivial phase. -/
theorem cached_half_lift_add_twice
    {G : Type*} [Group G] (g : G) (r m : ℕ) :
    cachedHalfPrefixLift g (r + 2 * m) =
      cachedHalfPrefixLift g r * g ^ (-(m : ℤ)) := by
  have hh : (↑((r + 2 * m) / 2) : ℤ) = (↑(r / 2) : ℤ) + (m : ℤ) := by
    exact_mod_cast (show (r + 2 * m) / 2 = r / 2 + m by omega)
  unfold cachedHalfPrefixLift
  rw [← zpow_add]
  congr 1
  omega

theorem cached_half_lift_phase_shift
    {G : Type*} [Group G] (g phase : G) (r m : ℕ)
    (hphase : g ^ m = phase) :
    cachedHalfPrefixLift g (r + 2 * m) =
      cachedHalfPrefixLift g r * phase⁻¹ := by
  rw [cached_half_lift_add_twice, zpow_neg, zpow_natCast, hphase]

/-- A supplied order bound gives the doubled endpoint period. It does not
justify reducing the endpoint modulo half that period. -/
theorem cached_half_lift_period
    {G : Type*} [Group G] (g : G) (r m : ℕ)
    (hperiod : g ^ (2 * m) = 1) :
    cachedHalfPrefixLift g (r + 4 * m) = cachedHalfPrefixLift g r := by
  rw [show r + 4 * m = r + 2 * (2 * m) by omega,
    cached_half_lift_add_twice, zpow_neg, zpow_natCast, hperiod, inv_one, mul_one]

#print axioms half_sum_parity_carry
#print axioms cached_half_lift_product
#print axioms cached_half_lift_product_cases
#print axioms cached_half_lift_recovers_full
#print axioms cached_half_lift_add_twice
#print axioms cached_half_lift_phase_shift
#print axioms cached_half_lift_period

end SemiprimeDiscussion
