import Wimmelbilder.SemiprimeThinBinomialBand

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual scalar evaluation of the thin binomial jet.  These identities
distinguish evaluation of the retained jet from evaluation of its untruncated
power circuit; they do not supply an algorithm for acquiring the former. -/

def sparseJetEvaluation (N B : ℕ) (u : ZMod N) : ZMod N :=
  ∑ i : Fin (B + 1), u ^ i.val * binomialDefectJet N (B + 1) i

theorem semiprime_nilpotent_scalar_zero {p q d : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (u : ZMod (p * q)) (hu : u ^ d = 0) : u = 0 := by
  have : NeZero (p * q) := ⟨Nat.ne_of_gt (Nat.mul_pos hp.pos hq.pos)⟩
  have hcast : ((u.val ^ d : ℕ) : ZMod (p * q)) = 0 := by
    simpa using hu
  have hN : p * q ∣ u.val ^ d :=
    (ZMod.natCast_eq_zero_iff _ _).mp hcast
  have hpv : p ∣ u.val :=
    hp.dvd_of_dvd_pow (dvd_trans (dvd_mul_right p q) hN)
  have hqv : q ∣ u.val :=
    hq.dvd_of_dvd_pow (dvd_trans (dvd_mul_left q p) hN)
  have hv : p * q ∣ u.val :=
    Nat.Prime.dvd_mul_of_dvd_ne (Nat.ne_of_lt hpq) hp hq hpv hqv
  simpa using (ZMod.natCast_eq_zero_iff u.val (p * q)).mpr hv

theorem sparseJetEvaluation_thin {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q)
    (u : ZMod (p * q)) :
    sparseJetEvaluation (p * q) B u = (q : ZMod (p * q)) * u ^ p := by
  simpa [sparseJetEvaluation, mul_comm] using
    semiprime_weighted_thin_prefix hp hq hpq hodd hpB hBp hBq
      (fun i => u ^ i.val)

theorem sparseJetEvaluation_nilpotent {p q B d : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q)
    (u : ZMod (p * q)) (hu : u ^ d = 0) :
    sparseJetEvaluation (p * q) B u = 0 := by
  rw [sparseJetEvaluation_thin hp hq hpq hodd hpB hBp hBq,
    semiprime_nilpotent_scalar_zero hp hq hpq u hu]
  simp [hp.ne_zero]

theorem unit_monomial_residue_gcd {p q U : ℕ}
    (hU : Nat.Coprime U (p * q)) :
    Nat.gcd ((q * U ^ p) % (p * q)) (p * q) = q := by
  have hUp : Nat.Coprime U p := hU.of_dvd_right (dvd_mul_right p q)
  have hpow : Nat.Coprime (U ^ p) p := hUp.pow_left p
  rw [← Nat.gcd_rec, Nat.gcd_comm]
  calc
    Nat.gcd (q * U ^ p) (p * q) = Nat.gcd (U ^ p * q) (p * q) := by
      rw [Nat.mul_comm q]
    _ = Nat.gcd (U ^ p) p * q := Nat.gcd_mul_right _ _ _
    _ = q := by rw [hpow.gcd_eq_one, one_mul]

theorem sparseJetEvaluation_unit_value_gcd {p q B U : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q)
    (hU : Nat.Coprime U (p * q)) :
    Nat.gcd (sparseJetEvaluation (p * q) B (U : ZMod (p * q))).val
      (p * q) = q := by
  have : NeZero (p * q) := ⟨Nat.ne_of_gt (Nat.mul_pos hp.pos hq.pos)⟩
  rw [sparseJetEvaluation_thin hp hq hpq hodd hpB hBp hBq]
  rw [← Nat.cast_pow, ← Nat.cast_mul, ZMod.val_natCast]
  exact unit_monomial_residue_gcd hU

theorem ordinary_binomial_defect_at_neg_one {R : Type*} [Ring R]
    {N : ℕ} (hN : 0 < N) :
    (1 + (-1 : R)) ^ N - 1 = -1 := by
  simp [Nat.ne_of_gt hN]

theorem sparseJetEvaluation_neg_one {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q) :
    sparseJetEvaluation (p * q) B (-1) = -(q : ZMod (p * q)) := by
  rw [sparseJetEvaluation_thin hp hq hpq hodd hpB hBp hBq,
    hodd.neg_one_pow]
  simp

#print axioms semiprime_nilpotent_scalar_zero
#print axioms sparseJetEvaluation_thin
#print axioms sparseJetEvaluation_nilpotent
#print axioms unit_monomial_residue_gcd
#print axioms sparseJetEvaluation_unit_value_gcd
#print axioms ordinary_binomial_defect_at_neg_one
#print axioms sparseJetEvaluation_neg_one

end SemiprimeDiscussion
