import Mathlib.Data.Nat.Factorization.Basic

namespace SemiprimeDiscussion

/-- A positive integer below `2^n` has no prime exponent larger than `n`.
    Prime-support inclusion therefore becomes actual divisibility after the
    single public exponent `n`. -/
theorem prime_support_saturation {a S n : ℕ}
    (ha : 0 < a) (hS : 0 < S) (hbound : a < 2 ^ n)
    (hsupport : ∀ r : ℕ, Nat.Prime r → r ∣ a → r ∣ S) :
    a ∣ S ^ n := by
  apply (Nat.factorization_prime_le_iff_dvd (Nat.ne_of_gt ha)
    (pow_ne_zero _ (Nat.ne_of_gt hS))).mp
  intro r hr
  by_cases hra : r ∣ a
  · have hrs : r ∣ S := hsupport r hr hra
    have hexp : a.factorization r ≤ n :=
      Nat.factorization_le_of_le_pow
        (hbound.le.trans (Nat.pow_le_pow_left hr.two_le n))
    have hSexp : 1 ≤ S.factorization r :=
      (hr.dvd_iff_one_le_factorization (Nat.ne_of_gt hS)).mp hrs
    have hmul : n ≤ n * S.factorization r := by
      simpa using Nat.mul_le_mul_left n hSexp
    simpa [Nat.factorization_pow] using hexp.trans hmul
  · simp [Nat.factorization_eq_zero_of_not_dvd hra]

#print axioms prime_support_saturation

end SemiprimeDiscussion
