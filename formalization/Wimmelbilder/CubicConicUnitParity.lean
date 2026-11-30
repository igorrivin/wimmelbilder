import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite identities for the conic cubic X³ + aX² + 2X + a.
The integer trace equations below are supplied as actual equations; their
number-field acquisition, integrality and norm interpretation remain ordinary.
No field-square, source-probability or factoring-rate theorem is asserted. -/

/-- The literal polynomial identity provides the proposed inverse at any
root of the cubic, without assuming that the displayed element is a unit. -/
theorem cubic_conic_unit_inverse_identity {R : Type*} [CommRing R] (a x : R) :
    (x ^ 2 + 1) * (x ^ 2 + a * x + 1) -
      x * (x ^ 3 + a * x ^ 2 + 2 * x + a) = 1 := by
  ring

/-- The cubic equation for the actual element eta = x² + 1 follows from
the original cubic root equation by a literal polynomial factorization. -/
theorem cubic_conic_eta_equation {R : Type*} [CommRing R] (a x : R)
    (hroot : x ^ 3 + a * x ^ 2 + 2 * x + a = 0) :
    (x ^ 2 + 1) ^ 3 + (1 - a ^ 2) * (x ^ 2 + 1) ^ 2 -
      (x ^ 2 + 1) - 1 = 0 := by
  calc
    (x ^ 2 + 1) ^ 3 + (1 - a ^ 2) * (x ^ 2 + 1) ^ 2 -
        (x ^ 2 + 1) - 1 =
        (x ^ 3 + a * x ^ 2 + 2 * x + a) *
          (x ^ 3 - a * x ^ 2 + 2 * x - a) := by ring
    _ = 0 := by rw [hroot, zero_mul]

/-- Squaring three actual roots gives the two symmetric trace identities.
No trace formula or desired coefficient comparison is assumed. -/
theorem cubic_conic_squared_root_traces {R : Type*} [CommRing R] (x y z : R) :
    x ^ 2 + y ^ 2 + z ^ 2 =
        (x + y + z) ^ 2 - 2 * (x * y + x * z + y * z) ∧
      x ^ 2 * y ^ 2 + x ^ 2 * z ^ 2 + y ^ 2 * z ^ 2 =
        (x * y + x * z + y * z) ^ 2 - 2 * (x * y * z) * (x + y + z) := by
  constructor <;> ring

/-- The actual pair of integral trace equations forces an even cubic
parameter. This is an integer parity conclusion, not a field-square theorem. -/
theorem cubic_conic_trace_pair_even (a t s : ℤ)
    (hfirst : t ^ 2 - 2 * s = a ^ 2 - 1)
    (hsecond : s ^ 2 - 2 * t = -1) : Even a := by
  have ha := Int.sq_emod_four a
  have ht := Int.sq_emod_four t
  have hs := Int.sq_emod_four s
  have hmod : a % 2 = 0 := by omega
  refine ⟨a / 2, ?_⟩
  omega

/-- A fraction-free sum-of-squares identity proves the sign of the literal
quartic expression. Interpreting it as a cubic discriminant is ordinary. -/
theorem cubic_conic_discriminant_negative {R : Type*}
    [CommRing R] [LinearOrder R] [IsStrictOrderedRing R] (a : R) :
    16 * (-4 * a ^ 4 + 13 * a ^ 2 - 32) + (8 * a ^ 2 - 13) ^ 2 = -343 ∧
      -4 * a ^ 4 + 13 * a ^ 2 - 32 < 0 := by
  have hid : 16 * (-4 * a ^ 4 + 13 * a ^ 2 - 32) +
      (8 * a ^ 2 - 13) ^ 2 = -343 := by ring
  exact ⟨hid, by nlinarith [sq_nonneg (8 * a ^ 2 - 13)]⟩

#print axioms cubic_conic_unit_inverse_identity
#print axioms cubic_conic_eta_equation
#print axioms cubic_conic_squared_root_traces
#print axioms cubic_conic_trace_pair_even
#print axioms cubic_conic_discriminant_negative

end SemiprimeDiscussion
