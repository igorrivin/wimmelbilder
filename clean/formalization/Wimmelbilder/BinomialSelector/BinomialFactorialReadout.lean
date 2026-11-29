import Wimmelbilder.BinomialSelector.SemiprimeThinBinomialBand

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual factorial denominator gives a factor or the boundary
binomial value below the larger prime. Acquiring the factorial residue
and its bit complexity are separate from this readout theorem. -/

theorem prime_not_dvd_short_factorial {p B : ℕ}
    (hp : p.Prime) (hB : B < p) : ¬ p ∣ B.factorial := by
  induction B with
  | zero => simpa using hp.not_dvd_one
  | succ B ih =>
    rw [Nat.factorial_succ, hp.dvd_mul]
    rintro (h | h)
    · exact (not_le_of_gt hB) (Nat.le_of_dvd (Nat.succ_pos B) h)
    · exact ih (by omega) h

theorem semiprime_factorial_gcd {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hBq : B < q) :
    Nat.gcd B.factorial (p * q) = if B < p then 1 else p := by
  have hqcop : Nat.gcd B.factorial q = 1 :=
    ((hq.coprime_iff_not_dvd.mpr
      (prime_not_dvd_short_factorial hq hBq)).symm)
  rw [Nat.gcd_mul_left_right_of_gcd_eq_one hqcop]
  split_ifs with hBp
  · exact (hp.coprime_iff_not_dvd.mpr
      (prime_not_dvd_short_factorial hp hBp)).symm
  · exact Nat.gcd_eq_right (Nat.dvd_factorial hp.pos (Nat.le_of_not_gt hBp))

theorem factorial_residue_gcd {N B D : ℕ}
    (hD : D % N = B.factorial % N) :
    Nat.gcd D N = Nat.gcd B.factorial N := by
  rw [Nat.gcd_comm D N, Nat.gcd_rec, hD, ← Nat.gcd_rec, Nat.gcd_comm]

theorem semiprime_predecessor_below_factor {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hBp : B < p) :
    ((p * q - 1).choose B : ZMod (p * q)) = (-1) ^ B := by
  have hN : 0 < p * q := Nat.mul_pos hp.pos hq.pos
  induction B with
  | zero => simp
  | succ B ih =>
    have hi := ih (by omega)
    have hz : ((p * q).choose (B + 1) : ZMod (p * q)) = 0 :=
      (ZMod.natCast_eq_zero_iff _ _).mpr
        (semiprime_dvd_low_binomial hp hq hpq (by omega) hBp)
    have hpas : ((p * q - 1).choose B : ZMod (p * q)) +
        ((p * q - 1).choose (B + 1) : ZMod (p * q)) = 0 := by
      rw [← Nat.cast_add, ← Nat.choose_succ_succ, Nat.succ_eq_add_one,
        Nat.sub_add_cancel hN]
      exact hz
    rw [hi] at hpas
    rw [pow_succ]
    simpa using eq_neg_of_add_eq_zero_right hpas

def factorialDenominatorReadout (N B D : ℕ) : ℕ ⊕ ZMod N :=
  if Nat.gcd D N = 1 then Sum.inr ((-1) ^ B)
  else Sum.inl (Nat.gcd D N)

theorem factorial_denominator_readout_exact {p q B D : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hBq : B < q)
    (hD : D % (p * q) = B.factorial % (p * q)) :
    factorialDenominatorReadout (p * q) B D =
      if B < p then Sum.inr ((-1 : ZMod (p * q)) ^ B) else Sum.inl p := by
  have hg := (factorial_residue_gcd hD).trans (semiprime_factorial_gcd hp hq hBq)
  by_cases hBp : B < p
  · simp [factorialDenominatorReadout, hg, hBp]
  · simp [factorialDenominatorReadout, hg, hBp, hp.ne_one]

theorem factorial_denominator_readout_sound {p q B D : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hBq : B < q)
    (hD : D % (p * q) = B.factorial % (p * q)) :
    (factorialDenominatorReadout (p * q) B D = Sum.inl p ∧
      1 < p ∧ p < p * q ∧ p ∣ p * q) ∨
    factorialDenominatorReadout (p * q) B D =
      Sum.inr (((p * q - 1).choose B : ZMod (p * q))) := by
  rw [factorial_denominator_readout_exact hp hq hBq hD]
  by_cases hBp : B < p
  · right
    simp [hBp, semiprime_predecessor_below_factor hp hq hpq hBp]
  · left
    refine ⟨by simp [hBp], hp.one_lt, ?_, dvd_mul_right p q⟩
    nlinarith [hp.pos, hq.two_le]

#print axioms prime_not_dvd_short_factorial
#print axioms semiprime_factorial_gcd
#print axioms factorial_residue_gcd
#print axioms semiprime_predecessor_below_factor
#print axioms factorial_denominator_readout_exact
#print axioms factorial_denominator_readout_sound

end SemiprimeDiscussion
