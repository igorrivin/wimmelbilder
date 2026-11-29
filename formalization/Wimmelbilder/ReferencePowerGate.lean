import Wimmelbilder.CollisionDerivative
import Wimmelbilder.GcdRepairMultiplier

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section Ring
variable {R : Type*} [CommRing R]

/-- The literal numerator and inverse certificate for any reference
power, after the remaining reference powers have been absorbed in A. -/
theorem reference_power_unit_identity (l q A D : R)
    (hq : q = l ^ 2 + 2 * D) :
    (1 - D * q * A) * (1 + D * l ^ 2 * A) =
        1 - D ^ 2 * A * (2 + l ^ 2 * q * A) ∧
      (1 - D * q * A) * l ^ 2 = q - D * (2 + l ^ 2 * q * A) := by
  rw [hq]
  constructor <;> ring

/-- At an actual completion root the displayed polynomial is an
integral-ring unit and satisfies the normalized numerator equation. -/
theorem reference_power_unit_at_zero (l q A D : R)
    (hq : q = l ^ 2 + 2 * D) (hF : 2 + l ^ 2 * q * A = 0) :
    IsUnit (1 - D * q * A) ∧ (1 - D * q * A) * l ^ 2 = q := by
  have hi := reference_power_unit_identity l q A D hq
  have huv : (1 - D * q * A) * (1 + D * l ^ 2 * A) = 1 := by
    simpa only [hF, mul_zero, sub_zero] using hi.1
  constructor
  · exact ⟨⟨1 - D * q * A, 1 + D * l ^ 2 * A, huv,
      by simpa only [mul_comm] using huv⟩, rfl⟩
  · simpa only [hF, mul_zero, sub_zero] using hi.2

/-- Raising the reference power from two to four changes the actual
formal derivative by minus four at the shared public root. -/
theorem reference_power_derivative_shift (L H G : R[X]) (x : R)
    (hL : L.eval x = 1) (hL' : L.derivative.eval x = 1)
    (hHG : H.eval x * G.eval x = -2) :
    (C 2 + L ^ 4 * H * G).derivative.eval x -
        (C 2 + L ^ 2 * H * G).derivative.eval x = -4 := by
  simp only [derivative_add, derivative_C, derivative_mul, derivative_pow,
    eval_add, eval_mul, eval_C, eval_pow, eval_zero, hL, hL']
  norm_num only
  calc
    _ = 2 * (H.eval x * G.eval x) := by ring
    _ = -4 := by rw [hHG]; ring

end Ring

/-- For an odd modulus, if the first derivative vanishes modulo N and
the second differs by minus four modulo N, the second is coprime to N.
The displayed Bezout combination needs no factorization of N. -/
theorem reference_power_gcd_gate (N a b : ℤ) (hN : Odd N)
    (ha : N ∣ a) (hshift : N ∣ b - a + 4) : Int.gcd b N = 1 := by
  obtain ⟨k, hk⟩ := hN
  obtain ⟨u, hu⟩ := ha
  obtain ⟨v, hv⟩ := hshift
  have hb : b = N * (u + v) - 4 := by
    calc
      b = (b - a + 4) + a - 4 := by ring
      _ = N * v + N * u - 4 := by rw [hv, hu]
      _ = N * (u + v) - 4 := by ring
  apply Nat.dvd_one.mp
  apply Int.gcd_dvd_iff.mpr
  refine ⟨-k ^ 2, N - 4 * k + k ^ 2 * (u + v), ?_⟩
  rw [hb, hk]
  ring

#print axioms reference_power_unit_identity
#print axioms reference_power_unit_at_zero
#print axioms reference_power_derivative_shift
#print axioms reference_power_gcd_gate

end SemiprimeDiscussion
