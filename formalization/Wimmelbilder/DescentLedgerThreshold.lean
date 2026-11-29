import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact finite comparisons for the supplied retuned descent ledger.
The nonnegative algebraic number theta satisfies 2 * theta^3 = 1.
No real-power notation, analytic recurrence, source law, asymptotic
estimate or expected-work conclusion is formalized here. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The three literal strict comparisons of the retuned ledger. -/
def descentLedgerFits (theta C : K) : Prop :=
  82244 < C ∧ 32880 + theta * C < C ∧ 82042 + C / 16 < C

/-- Exact cubing places the nonnegative inverse cube root of two
between the rational values associated with the adjacent candidates.
All arithmetic is exact; no decimal approximation is supplied. -/
theorem descent_ledger_cube_bracket (theta : K)
    (htheta : 0 ≤ theta) (hcube : 2 * theta ^ 3 = 1) :
    126499 / 159379 < theta ∧ theta < 126500 / 159380 := by
  constructor
  · by_contra h
    have hle : theta ≤ 126499 / 159379 := le_of_not_gt h
    have hp := pow_le_pow_left₀ htheta hle 3
    norm_num at hp
    nlinarith [hcube]
  · by_contra h
    have hle : (126500 / 159380 : K) ≤ theta := le_of_not_gt h
    have hp := pow_le_pow_left₀
      (by norm_num : (0 : K) ≤ 126500 / 159380) hle 3
    norm_num at hp
    nlinarith [hcube]

/-- A natural comparison constant satisfies all three actual ledger
inequalities exactly when it is at least 159380. This proves least
integer optimality for these comparisons, not for an algorithm. -/
theorem descent_ledger_integer_iff (theta : K)
    (htheta : 0 ≤ theta) (hcube : 2 * theta ^ 3 = 1) (C : ℕ) :
    descentLedgerFits theta (C : K) ↔ 159380 ≤ C := by
  obtain ⟨hlo, hhi⟩ := descent_ledger_cube_bracket theta htheta hcube
  have htheta_one : theta < 1 :=
    hhi.trans (by norm_num : (126500 / 159380 : K) < 1)
  have hpos : 0 ≤ 1 - theta := le_of_lt (sub_pos.mpr htheta_one)
  have hupper : 32880 + theta * 159380 < (159380 : K) := by
    linarith
  have hlower : (159379 : K) < 32880 + theta * 159379 := by
    linarith
  constructor
  · rintro ⟨hzero, hone, htwo⟩
    by_contra h
    have hC : C ≤ 159379 := by omega
    have hcast : (C : K) ≤ 159379 := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    nlinarith
  · intro hC
    have hcast : (159380 : K) ≤ (C : K) := by exact_mod_cast hC
    have hmono := mul_le_mul_of_nonneg_left hcast hpos
    refine ⟨?_, ?_, ?_⟩
    · linarith
    · nlinarith
    · linarith

end OrderedField

#print axioms descent_ledger_cube_bracket
#print axioms descent_ledger_integer_iff

end SemiprimeDiscussion
