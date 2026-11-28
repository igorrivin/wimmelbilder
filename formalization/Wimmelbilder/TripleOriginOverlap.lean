import Wimmelbilder.PartialMaskFusion
import Mathlib.Algebra.BigOperators.Fin

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Three-category coefficient pooling at one FIXED cell/point.
Category0 carries only phase0, category1 only phase1, category2 neither.
The finite product weights express independent categorical draws; their
probabilistic acquisition, normalization and work consequences are separate. -/

def originPhaseZero (a : Fin 3) : Bool := decide (a = 0)
def originPhaseOne (a : Fin 3) : Bool := decide (a = 1)

def tripleOriginCommon (a b c : Fin 3) : Bool :=
  Bool.xor (Bool.xor (originPhaseZero a) (originPhaseZero b)) (originPhaseZero c) &&
  Bool.xor (Bool.xor (originPhaseOne a) (originPhaseOne b)) (originPhaseOne c)

def originCategoryWeight (p₀ p₁ pEmpty : ℚ) (a : Fin 3) : ℚ :=
  if a = 0 then p₀ else if a = 1 then p₁ else pEmpty

/-- A pooled common phase occurs exactly when the three categories are
all distinct: one phase0, one phase1 and one empty contribution. -/
theorem triple_origin_common_iff (a b c : Fin 3) :
    tripleOriginCommon a b c = true ↔ a ≠ b ∧ a ≠ c ∧ b ≠ c := by
  have h : ∀ a b c : Fin 3,
      tripleOriginCommon a b c = true ↔ a ≠ b ∧ a ≠ c ∧ b ≠ c := by decide
  exact h a b c

/-- Exact independent three-draw product mass. Positivity and unit total
mass are unnecessary for this rational polynomial equality. -/
theorem triple_origin_overlap_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3, ∑ c : Fin 3,
      originCategoryWeight p₀ p₁ pEmpty a *
      originCategoryWeight p₀ p₁ pEmpty b *
      originCategoryWeight p₀ p₁ pEmpty c *
      boolChargeIndicator (tripleOriginCommon a b c)) =
      6 * p₀ * p₁ * pEmpty := by
  simp [Fin.sum_univ_three, originCategoryWeight, tripleOriginCommon,
    originPhaseZero, originPhaseOne, boolChargeIndicator]
  ring

/-- With a fixed phase0 baseline and two independent draws, one draw must
be phase1 and the other empty. -/
theorem baseline_zero_overlap_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3,
      originCategoryWeight p₀ p₁ pEmpty a *
      originCategoryWeight p₀ p₁ pEmpty b *
      boolChargeIndicator (tripleOriginCommon 0 a b)) =
      2 * p₁ * pEmpty := by
  simp [Fin.sum_univ_three, originCategoryWeight, tripleOriginCommon,
    originPhaseZero, originPhaseOne, boolChargeIndicator]
  ring

/-- With a fixed phase1 baseline the roles of the two phases reverse. -/
theorem baseline_one_overlap_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3,
      originCategoryWeight p₀ p₁ pEmpty a *
      originCategoryWeight p₀ p₁ pEmpty b *
      boolChargeIndicator (tripleOriginCommon 1 a b)) =
      2 * p₀ * pEmpty := by
  simp [Fin.sum_univ_three, originCategoryWeight, tripleOriginCommon,
    originPhaseZero, originPhaseOne, boolChargeIndicator]
  ring

/-- With an empty fixed baseline the two draws must have opposite phases. -/
theorem baseline_empty_overlap_mass (p₀ p₁ pEmpty : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3,
      originCategoryWeight p₀ p₁ pEmpty a *
      originCategoryWeight p₀ p₁ pEmpty b *
      boolChargeIndicator (tripleOriginCommon 2 a b)) =
      2 * p₀ * p₁ := by
  simp [Fin.sum_univ_three, originCategoryWeight, tripleOriginCommon,
    originPhaseZero, originPhaseOne, boolChargeIndicator]
  ring

/-- If each draw is occupied at this fixed point, the three-draw common
mass is zero, regardless of the relative phase frequencies. -/
theorem triple_origin_no_empty_mass (p₀ p₁ : ℚ) :
    (∑ a : Fin 3, ∑ b : Fin 3, ∑ c : Fin 3,
      originCategoryWeight p₀ p₁ 0 a * originCategoryWeight p₀ p₁ 0 b *
      originCategoryWeight p₀ p₁ 0 c *
      boolChargeIndicator (tripleOriginCommon a b c)) = 0 := by
  rw [triple_origin_overlap_mass]
  simp

#print axioms triple_origin_common_iff
#print axioms triple_origin_overlap_mass
#print axioms baseline_zero_overlap_mass
#print axioms baseline_one_overlap_mass
#print axioms baseline_empty_overlap_mass
#print axioms triple_origin_no_empty_mass

end SemiprimeDiscussion
