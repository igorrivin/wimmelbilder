import Wimmelbilder.TripleOriginOverlap

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Exact finite charges at one fixed point.  The upper coefficient is
the XOR of the two pooled phase bits.  Product weights encode three
independent categorical draws.  No geometric acquisition, random-cell
conditioning, or terminal-runtime assertion is formalized here. -/

def tripleOriginUpper (a b c : Fin 3) : Bool :=
  Bool.xor
    (Bool.xor (Bool.xor (originPhaseZero a) (originPhaseZero b)) (originPhaseZero c))
    (Bool.xor (Bool.xor (originPhaseOne a) (originPhaseOne b)) (originPhaseOne c))

def tripleOriginChargeMass (C D p₀ p₁ pEmpty : ℚ) : ℚ :=
  ∑ a : Fin 3, ∑ b : Fin 3, ∑ c : Fin 3,
    originCategoryWeight p₀ p₁ pEmpty a *
    originCategoryWeight p₀ p₁ pEmpty b *
    originCategoryWeight p₀ p₁ pEmpty c *
    (C * boolChargeIndicator (tripleOriginUpper a b c) +
     D * boolChargeIndicator (tripleOriginCommon a b c))

/-- A single separated draw is occupied precisely in its two phase categories. -/
theorem single_origin_upper_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, originCategoryWeight p₀ p₁ pEmpty a *
      boolChargeIndicator (Bool.xor (originPhaseZero a) (originPhaseOne a))) =
      p₀ + p₁ := by
  simp [Fin.sum_univ_three, originCategoryWeight, originPhaseZero,
    originPhaseOne, boolChargeIndicator]

/-- The actual upper XOR event has odd occupied-category count.  The
polynomial equality does not require normalization or nonnegative weights. -/
theorem triple_origin_upper_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3, ∑ c : Fin 3,
      originCategoryWeight p₀ p₁ pEmpty a *
      originCategoryWeight p₀ p₁ pEmpty b *
      originCategoryWeight p₀ p₁ pEmpty c *
      boolChargeIndicator (tripleOriginUpper a b c)) =
      (p₀ + p₁)^3 + 3 * (p₀ + p₁) * pEmpty^2 := by
  simp [Fin.sum_univ_three, originCategoryWeight, tripleOriginUpper,
    originPhaseZero, originPhaseOne, boolChargeIndicator]
  ring

/-- Supplied upper charge C and entire common/lower charge D combine
without any within-draw independence assumption between the phase bits. -/
theorem triple_origin_combined_charge (C D p₀ p₁ pEmpty : ℚ) :
    tripleOriginChargeMass C D p₀ p₁ pEmpty =
      C * ((p₀ + p₁)^3 + 3 * (p₀ + p₁) * pEmpty^2) +
      6 * D * p₀ * p₁ * pEmpty := by
  simp [tripleOriginChargeMass, Fin.sum_univ_three, originCategoryWeight,
    tripleOriginUpper, tripleOriginCommon, originPhaseZero, originPhaseOne,
    boolChargeIndicator]
  ring

/-- At half occupancy, the upper part retains exactly the single-draw
mass C/2.  The lower charge is an additional explicit nonnegative term
when the supplied weights and D are nonnegative. -/
theorem triple_origin_half_density_charge (C D p₀ p₁ : ℚ)
    (hHalf : p₀ + p₁ = 1 / 2) :
    tripleOriginChargeMass C D p₀ p₁ (1 / 2) = C / 2 + 3 * D * p₀ * p₁ := by
  rw [triple_origin_combined_charge, hHalf]
  ring

/-- This comparison concerns the supplied fixed-point charge model only.
It is not an obstruction to targeted origins or other evaluation policies. -/
theorem triple_origin_half_density_nondecrease (C D p₀ p₁ : ℚ)
    (hHalf : p₀ + p₁ = 1 / 2) (hD : 0 ≤ D) (h₀ : 0 ≤ p₀) (h₁ : 0 ≤ p₁) :
    C / 2 ≤ tripleOriginChargeMass C D p₀ p₁ (1 / 2) := by
  rw [triple_origin_half_density_charge C D p₀ p₁ hHalf]
  have hTerm : 0 ≤ 3 * D * p₀ * p₁ :=
    mul_nonneg (mul_nonneg (mul_nonneg (by decide) hD) h₀) h₁
  exact le_add_of_nonneg_right hTerm

#print axioms single_origin_upper_mass
#print axioms triple_origin_upper_mass
#print axioms triple_origin_combined_charge
#print axioms triple_origin_half_density_charge
#print axioms triple_origin_half_density_nondecrease

end SemiprimeDiscussion
