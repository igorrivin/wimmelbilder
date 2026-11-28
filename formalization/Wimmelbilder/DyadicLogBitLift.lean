import Wimmelbilder.TranslatedBoundaryPool

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual next-bit arithmetic for the base-nine dyadic logarithm lift.
The complete loop, bounded implementation and base-three endpoint compiler
remain ordinary algorithms. -/

theorem nine_pow_two_odd_coefficient (j : ℕ) :
    ∃ u : ℕ, u % 2 = 1 ∧ 9 ^ (2 ^ j) = 1 + 2 ^ (j + 3) * u := by
  induction j with
  | zero => exact ⟨1, by decide, by norm_num⟩
  | succ j ih =>
    obtain ⟨u, hu, he⟩ := ih
    refine ⟨u + 2 ^ (j + 2) * u ^ 2, ?_, ?_⟩
    · have hEven : 2 ^ (j + 2) % 2 = 0 := by
        norm_num [pow_add, Nat.mul_mod]
      simp [Nat.add_mod, Nat.mul_mod, hEven, hu]
    · have hPower : 9 ^ (2 ^ (j + 1)) = (9 ^ (2 ^ j)) ^ 2 := by
        rw [pow_succ, pow_mul]
      change 9 ^ (2 ^ (j + 1)) = _
      rw [hPower, he]
      norm_num [pow_add]
      ring

theorem nine_pow_two_next_bit (j : ℕ) :
    9 ^ (2 ^ j) % (2 ^ (j + 4)) = 1 + 2 ^ (j + 3) := by
  obtain ⟨u, hu, he⟩ := nine_pow_two_odd_coefficient j
  have hU : u = 2 * (u / 2) + 1 := by omega
  have hPeriod : 2 ^ (j + 4) = 2 * 2 ^ (j + 3) := by
    rw [show j + 4 = (j + 3) + 1 by omega, pow_succ]
    ring
  have hFactor : 1 < 2 ^ (j + 3) := by
    have hp : 0 < (2 : ℕ) ^ j := by positivity
    norm_num [pow_add]
    omega
  have hLt : 1 + 2 ^ (j + 3) < 2 * 2 ^ (j + 3) := by omega
  rw [he, hU, hPeriod,
    show 1 + 2 ^ (j + 3) * (2 * (u / 2) + 1) =
      (1 + 2 ^ (j + 3)) + (2 * 2 ^ (j + 3)) * (u / 2) by ring]
  simp [Nat.add_mod, Nat.mod_eq_of_lt hLt]

/-- Multiplying any odd current value by the j-th lifting power preserves
the lower bits and toggles exactly the next bit at this precision. -/
theorem odd_mul_nine_pow_two_next_bit (j v : ℕ) (hv : v % 2 = 1) :
    (v * 9 ^ (2 ^ j)) % (2 ^ (j + 4)) =
      (v + 2 ^ (j + 3)) % (2 ^ (j + 4)) := by
  obtain ⟨u, hu, he⟩ := nine_pow_two_odd_coefficient j
  have hVU : (v * u) % 2 = 1 := by simp [Nat.mul_mod, hv, hu]
  have hVU' : v * u = 2 * ((v * u) / 2) + 1 := by omega
  have hPeriod : 2 ^ (j + 4) = 2 * 2 ^ (j + 3) := by
    rw [show j + 4 = (j + 3) + 1 by omega, pow_succ]
    ring
  have hProduct : v * 9 ^ (2 ^ j) =
      (v + 2 ^ (j + 3)) + (2 * 2 ^ (j + 3)) * ((v * u) / 2) := by
    rw [he]
    calc
      v * (1 + 2 ^ (j + 3) * u) = v + 2 ^ (j + 3) * (v * u) := by ring
      _ = _ := by
        conv_lhs => rw [hVU']
        ring
  rw [hProduct, hPeriod]
  simp [Nat.add_mod]

#print axioms nine_pow_two_odd_coefficient
#print axioms nine_pow_two_next_bit
#print axioms odd_mul_nine_pow_two_next_bit

end SemiprimeDiscussion
