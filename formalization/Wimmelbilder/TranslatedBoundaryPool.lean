import Wimmelbilder.BoundaryCarryPool

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual quotient arithmetic behind outside-row reproduction after a
bounded family of multiplicative translations. The matched lift phase and
outside point acquisition remain explicit ordinary hypotheses. -/

theorem translated_carry_quotient (K d c x j : ℕ) (hK : 0 < K)
    (hDiv : d ∣ x + j * K) :
    c * ((x + j * K) / d) / K = (c * x / K + c * j) / d := by
  calc
    c * ((x + j * K) / d) / K = (c * (x + j * K) / d) / K := by
      rw [Nat.mul_div_assoc c hDiv]
    _ = (c * (x + j * K) / K) / d := by
      rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm d K]
    _ = (c * x / K + c * j) / d := by
      congr 1
      rw [show c * (x + j * K) = c * x + K * (c * j) by ring,
        Nat.add_mul_div_left _ _ hK]

/-- A supplied divisible lift with 0≤j<d gives an actual canonical
multiplicative preimage. No inverse oracle is an assumption of the result. -/
theorem divisible_lift_canonical (K d x j : ℕ) (hd : 0 < d)
    (hx : x < K) (hj : j < d) (hDiv : d ∣ x + j * K) :
    (x + j * K) / d < K ∧ d * ((x + j * K) / d) % K = x := by
  have he : d * ((x + j * K) / d) = x + j * K := by
    simpa only [Nat.mul_comm] using Nat.div_mul_cancel hDiv
  constructor
  · apply (Nat.div_lt_iff_lt_mul hd).mpr
    have hm := Nat.mul_le_mul_right K (show j + 1 ≤ d by omega)
    nlinarith
  · rw [he]
    simp [Nat.add_mod, Nat.mod_eq_of_lt hx]

/-- A shift by 2L in the original quotient becomes the even shift 2(L/d)
in a translated quotient when d divides L and the same lift phase is used. -/
theorem translated_carry_quotient_shift (K d c x y j L : ℕ)
    (hK : 0 < K) (hd : 0 < d)
    (hxDiv : d ∣ x + j * K) (hyDiv : d ∣ y + j * K) (hLDiv : d ∣ L)
    (hShift : c * y / K = c * x / K + 2 * L) :
    c * ((y + j * K) / d) / K =
      c * ((x + j * K) / d) / K + 2 * (L / d) := by
  rw [translated_carry_quotient K d c y j hK hyDiv,
    translated_carry_quotient K d c x j hK hxDiv, hShift]
  have hL : d * (2 * (L / d)) = 2 * L := by
    calc
      d * (2 * (L / d)) = 2 * ((L / d) * d) := by ring
      _ = 2 * L := by rw [Nat.div_mul_cancel hLDiv]
  have hArrange : c * x / K + 2 * L + c * j =
      (c * x / K + c * j) + d * (2 * (L / d)) := by
    rw [hL]
    omega
  rw [hArrange, Nat.add_mul_div_left _ _ hd]

theorem translated_carry_parity_shift (K d c x y j L : ℕ)
    (hK : 0 < K) (hd : 0 < d)
    (hxDiv : d ∣ x + j * K) (hyDiv : d ∣ y + j * K) (hLDiv : d ∣ L)
    (hShift : c * y / K = c * x / K + 2 * L) :
    (c * ((y + j * K) / d) / K) % 2 =
      (c * ((x + j * K) / d) / K) % 2 := by
  rw [translated_carry_quotient_shift K d c x y j L
    hK hd hxDiv hyDiv hLDiv hShift]
  omega

/-- The actual common quotient band for any index q. The q=2L and q=2L+1
instances supply the two outside patterns for a translation family. -/
theorem boundary_pool_quotient_band (K a r c q x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (hLo : q * a ≤ x) (hHi : 2 * x ≤ (q + 1) * r) :
    c * x / K = q := by
  rcases hc with ⟨_, _, _, hAt, hAfter⟩
  have hMulLo := Nat.mul_le_mul_left c hLo
  have hMulHi := Nat.mul_le_mul_left c hHi
  have hLower := Nat.mul_le_mul_left q hAt
  have hUpper := Nat.mul_lt_mul_of_pos_left hAfter (Nat.succ_pos q)
  apply Nat.div_eq_of_lt_le <;> nlinarith

#print axioms translated_carry_quotient
#print axioms divisible_lift_canonical
#print axioms translated_carry_quotient_shift
#print axioms translated_carry_parity_shift
#print axioms boundary_pool_quotient_band

end SemiprimeDiscussion
