import Wimmelbilder.ResidualAnnihilator
import Mathlib.Data.Nat.Factorial.Basic

namespace SemiprimeDiscussion

/-- A public factorial completes an exponent once every prime in the
    residual order is below the public cutoff. -/
theorem factorial_completes_small_residual {a M B n : ℕ}
    (ha : 0 < a) (hbound : a < 2 ^ n)
    (hsmall : ∀ r : ℕ, Nat.Prime r → r ∣ a / Nat.gcd a M → r ≤ B) :
    a ∣ M * (Nat.factorial B) ^ n := by
  apply residual_support_annihilator ha (Nat.factorial_pos B) hbound
  intro r hr hres
  exact Nat.dvd_factorial hr.pos (hsmall r hr hres)

/-- If all prime powers above B are already present in M, no prime above B
    can divide a/gcd(a,M). This keeps the required multiplicities explicit. -/
theorem small_residual_of_large_prime_powers {a M B : ℕ}
    (ha : 0 < a) (hM : 0 < M)
    (hlarge : ∀ r : ℕ, Nat.Prime r → B < r → r ^ (a.factorization r) ∣ M) :
    ∀ r : ℕ, Nat.Prime r → r ∣ a / Nat.gcd a M → r ≤ B := by
  intro r hr hres
  by_contra hnot
  have hlargeval : a.factorization r ≤ M.factorization r :=
    (hr.pow_dvd_iff_le_factorization (Nat.ne_of_gt hM)).mp
      (hlarge r hr (Nat.lt_of_not_ge hnot))
  have hrespos : 0 < a / Nat.gcd a M := Nat.div_gcd_pos_of_pos_left M ha
  have hpos : 1 ≤ (a / Nat.gcd a M).factorization r :=
    (hr.dvd_iff_one_le_factorization (Nat.ne_of_gt hrespos)).mp hres
  have hzero : (a / Nat.gcd a M).factorization r = 0 := by
    rw [Nat.factorization_div (Nat.gcd_dvd_left a M),
      Nat.factorization_gcd (Nat.ne_of_gt ha) (Nat.ne_of_gt hM)]
    simp only [Finsupp.tsub_apply, Finsupp.inf_apply, min_eq_left hlargeval, Nat.sub_self]
  rw [hzero] at hpos
  omega

/-- Deterministic completion bridge used by the random-element argument.
    The probability of the large-prime premise is a separate theorem. -/
theorem factorial_completes_large_prime_powers {a M B n : ℕ}
    (ha : 0 < a) (hM : 0 < M) (hbound : a < 2 ^ n)
    (hlarge : ∀ r : ℕ, Nat.Prime r → B < r → r ^ (a.factorization r) ∣ M) :
    a ∣ M * (Nat.factorial B) ^ n := by
  exact factorial_completes_small_residual ha hbound
    (small_residual_of_large_prime_powers ha hM hlarge)

/-- A cyclic coordinate z certifies a | z*M. If z avoids all large prime
    divisors of a, cancellation forces their full primary powers into M.
    No prime-power divisibility of M is assumed in this theorem. -/
theorem factorial_completes_cyclic_certificate {a M z B n : ℕ}
    (ha : 0 < a) (hM : 0 < M) (hbound : a < 2 ^ n)
    (hcertificate : a ∣ z * M)
    (hgood : ∀ r : ℕ, Nat.Prime r → r ∣ a → B < r → ¬ r ∣ z) :
    a ∣ M * (Nat.factorial B) ^ n := by
  apply factorial_completes_large_prime_powers ha hM hbound
  intro r hr hBr
  by_cases hra : r ∣ a
  · have hcoprime : Nat.Coprime r z :=
      hr.coprime_iff_not_dvd.mpr (hgood r hr hra hBr)
    have hpower : r ^ (a.factorization r) ∣ a :=
      (hr.pow_dvd_iff_le_factorization (Nat.ne_of_gt ha)).mpr le_rfl
    exact (hcoprime.pow_left (a.factorization r)).dvd_of_dvd_mul_left
      (hpower.trans hcertificate)
  · simp only [Nat.factorization_eq_zero_of_not_dvd hra, pow_zero, one_dvd]

#print axioms factorial_completes_small_residual
#print axioms small_residual_of_large_prime_powers
#print axioms factorial_completes_large_prime_powers
#print axioms factorial_completes_cyclic_certificate

end SemiprimeDiscussion
