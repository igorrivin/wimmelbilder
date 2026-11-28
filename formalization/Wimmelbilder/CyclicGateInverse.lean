import Wimmelbilder.RepeatedTripleCarry
import Mathlib.Algebra.CharP.Two

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual scale-three quotient fold, and the ring algebra used to lift
an inverse through a two-sheet cyclic quotient. Group-algebra identification,
cyclic generator coordinates and contraction costs remain ordinary proofs. -/

theorem odd_shift_floor_sum (y H : ℕ) (hH : 0 < H) :
    y / (2 * H) + (y + 3 * H) / (2 * H) = y / H + 1 := by
  have hd (z : ℕ) : z / (2 * H) = (z / H) / 2 := by
    rw [Nat.div_div_eq_div_mul, Nat.mul_comm H 2]
  rw [hd y, hd (y + 3 * H)]
  have hs : (y + 3 * H) / H = y / H + 3 := by
    simpa only [Nat.mul_comm 3 H] using Nat.add_mul_div_left y 3 hH
  rw [hs]
  omega

theorem triple_carry_two_lift_quotient (x H : ℕ) (hH : 0 < H) :
    3 * x / (2 * H) + 3 * (x + H) / (2 * H) = 3 * x / H + 1 := by
  simpa only [Nat.mul_add] using odd_shift_floor_sum (3 * x) H hH

/-- The two actual upper carry bits sum to the complement of the lower
carry bit. This arithmetic identity does not require a canonical x. -/
theorem triple_carry_two_lift_parity (x H : ℕ) (hH : 0 < H) :
    ((3 * x / (2 * H)) % 2 + (3 * (x + H) / (2 * H)) % 2) % 2 =
      (1 + (3 * x / H) % 2) % 2 := by
  have hs := triple_carry_two_lift_quotient x H hH
  omega

section Ring

variable {R S : Type*} [CommRing R] [CharP R 2]
  [CommRing S] [CharP S 2]

theorem inverse_preserves_absorbed_norm (a b omega : R)
    (hab : a * b = 1) (hao : a * omega = omega) :
    b * omega = omega := by
  calc
    b * omega = b * (a * omega) := by rw [hao]
    _ = (a * b) * omega := by ring
    _ = omega := by rw [hab, one_mul]

/-- omega is the all-ones cyclic norm, not the scalar identity. -/
theorem norm_complement_inverse (a b omega : R)
    (hab : a * b = 1) (hao : a * omega = omega)
    (hoo : omega * omega = 0) :
    (a + omega) * (b + omega) = 1 := by
  have hbo := inverse_preserves_absorbed_norm a b omega hab hao
  calc
    (a + omega) * (b + omega) =
        a * b + (a * omega + b * omega) + omega * omega := by ring
    _ = 1 := by rw [hab, hao, hbo, hoo, CharTwo.add_self_eq_zero]; simp

/-- Actual inverse-lift recurrence. The supplied map is a ring homomorphism;
its arithmetic realization as even-index inflation is a separate statement. -/
theorem cyclic_gate_inverse_lift (phi : R →+* S) (a b omega : R) (e : S)
    (hab : a * b = 1) (hao : a * omega = omega)
    (hsquare : e * e = phi (a + omega))
    (heomega : e * phi omega = phi omega) :
    e * (e * phi b + phi omega) = 1 := by
  have hbo := inverse_preserves_absorbed_norm a b omega hab hao
  calc
    e * (e * phi b + phi omega) = (e * e) * phi b + e * phi omega := by ring
    _ = phi (a + omega) * phi b + phi omega := by rw [hsquare, heomega]
    _ = phi (a * b) + phi (b * omega) + phi omega := by
      simp only [map_add, map_mul]
      ring
    _ = 1 := by rw [hab, hbo, map_one, add_assoc, CharTwo.add_self_eq_zero, add_zero]

end Ring

#print axioms odd_shift_floor_sum
#print axioms triple_carry_two_lift_quotient
#print axioms triple_carry_two_lift_parity
#print axioms inverse_preserves_absorbed_norm
#print axioms norm_complement_inverse
#print axioms cyclic_gate_inverse_lift

end SemiprimeDiscussion
