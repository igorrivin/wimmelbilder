import Wimmelbilder.OrderAndCost.SupportSaturation

namespace SemiprimeDiscussion

/-- Covering all primes of the residual order, followed by saturation,
    produces an actual annihilating multiple.  The pre-existing exponent `E`
    is arbitrary, including zero. -/
theorem residual_support_annihilator {a E S n : ℕ}
    (ha : 0 < a) (hS : 0 < S) (hbound : a < 2 ^ n)
    (hsupport : ∀ r : ℕ, Nat.Prime r → r ∣ a / Nat.gcd a E → r ∣ S) :
    a ∣ E * S ^ n := by
  have hrespos : 0 < a / Nat.gcd a E := Nat.div_gcd_pos_of_pos_left E ha
  have hresbound : a / Nat.gcd a E < 2 ^ n :=
    (Nat.div_le_self a (Nat.gcd a E)).trans_lt hbound
  have hres : a / Nat.gcd a E ∣ S ^ n :=
    prime_support_saturation hrespos hS hresbound hsupport
  have hprod : Nat.gcd a E * (a / Nat.gcd a E) ∣ E * S ^ n :=
    Nat.mul_dvd_mul (Nat.gcd_dvd_right a E) hres
  simpa only [Nat.mul_div_cancel' (Nat.gcd_dvd_left a E)] using hprod

/-- The divisibility bridge applies to any monoid element whose power `a`
    is the identity; commutativity and exactness of the order are unnecessary. -/
theorem pow_eq_one_of_residual_support {G : Type*} [Monoid G]
    (x : G) {a E S n : ℕ}
    (ha : 0 < a) (hS : 0 < S) (hbound : a < 2 ^ n)
    (hx : x ^ a = 1)
    (hsupport : ∀ r : ℕ, Nat.Prime r → r ∣ a / Nat.gcd a E → r ∣ S) :
    x ^ (E * S ^ n) = 1 := by
  obtain ⟨t, ht⟩ := residual_support_annihilator ha hS hbound hsupport
  rw [ht, pow_mul, hx, one_pow]

#print axioms residual_support_annihilator
#print axioms pow_eq_one_of_residual_support

end SemiprimeDiscussion
