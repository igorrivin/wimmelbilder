import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Algebra.GroupWithZero.Units.Basic

namespace SemiprimeDiscussion

/-- Trace of the diagonal matrix with entries `u^a` and its inverse. -/
def reciprocalPowerTrace {K : Type*} [Field K] (u : K) (a : ℕ) : K :=
  u ^ a + (u ^ a)⁻¹

/-- A reciprocal trace difference factors into the two scalar power channels. -/
theorem reciprocal_trace_difference {K : Type*} [Field K]
    (z w : K) (hz : z ≠ 0) (hw : w ≠ 0) :
    (z + z⁻¹) - (w + w⁻¹) =
      z⁻¹ * (z * w⁻¹ - 1) * (z * w - 1) := by
  field_simp
  ring

/-- Exact factorization for the characteristic-polynomial gate of
    `diag(u,u⁻¹)`. Natural exponent subtraction requires `b ≤ a`. -/
theorem reciprocal_power_trace_difference {K : Type*} [Field K]
    (u : K) (hu : u ≠ 0) (a b : ℕ) (hba : b ≤ a) :
    reciprocalPowerTrace u a - reciprocalPowerTrace u b =
      (u ^ a)⁻¹ * (u ^ (a - b) - 1) * (u ^ (a + b) - 1) := by
  unfold reciprocalPowerTrace
  rw [pow_sub₀ u hu hba, pow_add]
  exact reciprocal_trace_difference (u ^ a) (u ^ b)
    (pow_ne_zero a hu) (pow_ne_zero b hu)

/-- Over a local field, equality of reciprocal traces is exactly the union
    of the two root-of-unity conditions. This theorem does not assert any
    distribution for a sample-dependent integer exponent. -/
theorem reciprocal_power_trace_eq_iff {K : Type*} [Field K]
    (u : K) (hu : u ≠ 0) (a b : ℕ) (hba : b ≤ a) :
    reciprocalPowerTrace u a = reciprocalPowerTrace u b ↔
      u ^ (a - b) = 1 ∨ u ^ (a + b) = 1 := by
  calc
    reciprocalPowerTrace u a = reciprocalPowerTrace u b ↔
        reciprocalPowerTrace u a - reciprocalPowerTrace u b = 0 := sub_eq_zero.symm
    _ ↔ u ^ (a - b) = 1 ∨ u ^ (a + b) = 1 := by
      rw [reciprocal_power_trace_difference u hu a b hba]
      simp only [mul_eq_zero, inv_eq_zero, pow_ne_zero a hu, false_or, sub_eq_zero]

#print axioms reciprocal_trace_difference
#print axioms reciprocal_power_trace_difference
#print axioms reciprocal_power_trace_eq_iff

end SemiprimeDiscussion
