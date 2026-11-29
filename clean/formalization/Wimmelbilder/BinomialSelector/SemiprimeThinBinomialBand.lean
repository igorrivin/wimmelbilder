import Wimmelbilder.BinomialSelector.SemiprimeBinomialThreshold
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual coefficient tensor of (1+X)^(pq)-1 is a single delta
on a thin prefix band. This is an identity, not an algorithm for finding
its hidden index or acquiring its boundary value. -/

theorem prime_dvd_binomial_of_not_dvd_index {p N k : ℕ}
    (hp : p.Prime) (hpN : p ∣ N) (hk : 0 < k) (hpk : ¬ p ∣ k) :
    p ∣ N.choose k := by
  cases N with
  | zero => simp [Nat.choose_eq_zero_of_lt hk]
  | succ N =>
    cases k with
    | zero => omega
    | succ k =>
      have hprod : p ∣ (N + 1).choose (k + 1) * (k + 1) := by
        rw [← Nat.add_one_mul_choose_eq]
        exact dvd_mul_of_dvd_left hpN _
      exact (hp.dvd_mul.mp hprod).resolve_right hpk

theorem prime_predecessor_binomial_residue {p N k : ℕ}
    (hp : p.Prime) (hpN : p ∣ N) (hN : 0 < N) (hk : k < p) :
    ((N - 1).choose k : ZMod p) = (-1) ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hi := ih (by omega)
    have hz : (N.choose (k + 1) : ZMod p) = 0 :=
      (ZMod.natCast_eq_zero_iff _ _).mpr
        (prime_dvd_low_binomial hp hpN (by omega) hk)
    have hpas : ((N - 1).choose k : ZMod p) +
        ((N - 1).choose (k + 1) : ZMod p) = 0 := by
      rw [← Nat.cast_add, ← Nat.choose_succ_succ, Nat.succ_eq_add_one,
        Nat.sub_add_cancel hN]
      exact hz
    rw [hi] at hpas
    rw [pow_succ]
    simpa using (eq_neg_of_add_eq_zero_right hpas)

theorem binomial_at_prime_exact_quotient {p q : ℕ} (hp : 0 < p) (hq : 0 < q) :
    (p * q).choose p = q * (p * q - 1).choose (p - 1) := by
  have hid := Nat.add_one_mul_choose_eq (p * q - 1) (p - 1)
  rw [Nat.sub_add_cancel (Nat.mul_pos hp hq), Nat.sub_add_cancel hp] at hid
  apply Nat.eq_of_mul_eq_mul_left hp
  nlinarith [hid]

theorem semiprime_first_binomial_residue {p q : ℕ}
    (hp : p.Prime) (hodd : Odd p) (hq : 0 < q) :
    ((p * q).choose p : ZMod (p * q)) = (q : ZMod (p * q)) := by
  have hr := prime_predecessor_binomial_residue hp (dvd_mul_right p q)
    (Nat.mul_pos hp.pos hq) (Nat.sub_lt hp.pos (by omega) : p - 1 < p)
  have heven : (-1 : ZMod p) ^ (p - 1) = 1 := by
    obtain ⟨a, ha⟩ := hodd
    rw [ha, show 2 * a + 1 - 1 = 2 * a by omega, pow_mul]
    simp
  rw [heven] at hr
  have hmod : (p * q - 1).choose (p - 1) ≡ 1 [MOD p] :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mp (by simpa using hr)
  have hmul := hmod.mul_left' q
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mpr
  simpa [binomial_at_prime_exact_quotient hp.pos hq, Nat.mul_comm] using hmul

theorem semiprime_thin_band_off_index_zero {p q k : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hk : 0 < k) (hk2p : k < 2 * p) (hkq : k < q) (hkp : k ≠ p) :
    ((p * q).choose k : ZMod (p * q)) = 0 := by
  have hpk : ¬ p ∣ k := by
    rintro ⟨a, ha⟩
    have ha0 : 0 < a := by nlinarith
    have ha1 : a = 1 := by nlinarith [hp.pos]
    simp [ha1] at ha
    exact hkp ha
  apply (ZMod.natCast_eq_zero_iff _ _).mpr
  apply Nat.Prime.dvd_mul_of_dvd_ne (Nat.ne_of_lt hpq) hp hq
  · exact prime_dvd_binomial_of_not_dvd_index hp (dvd_mul_right p q) hk hpk
  · exact prime_dvd_low_binomial hq (dvd_mul_left q p) hk hkq

theorem semiprime_thin_binomial_jet {p q d : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hdp : d ≤ 2 * p) (hdq : d ≤ q) :
    binomialDefectJet (p * q) d =
      fun i => if i.val = p then (q : ZMod (p * q)) else 0 := by
  funext i
  unfold binomialDefectJet
  by_cases hi : i.val = 0
  · simp [hi, hp.ne_zero.symm]
  · rw [ite_eq_right hi]
    by_cases hip : i.val = p
    · simp [hip, semiprime_first_binomial_residue hp hodd hq.pos]
    · rw [ite_eq_right hip]
      exact semiprime_thin_band_off_index_zero hp hq hpq
        (Nat.pos_of_ne_zero hi) (lt_of_lt_of_le i.isLt hdp)
        (lt_of_lt_of_le i.isLt hdq) hip

theorem semiprime_weighted_thin_prefix {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q)
    (w : Fin (B + 1) → ZMod (p * q)) :
    (∑ i : Fin (B + 1), w i * binomialDefectJet (p * q) (B + 1) i) =
      w ⟨p, by omega⟩ * (q : ZMod (p * q)) := by
  rw [semiprime_thin_binomial_jet hp hq hpq hodd (by omega) (by omega)]
  classical
  rw [Finset.sum_eq_single (⟨p, by omega⟩ : Fin (B + 1))]
  · simp
  · intro b _ hb
    have hbp : b.val ≠ p := by
      intro h
      exact hb (Fin.ext h)
    simp [hbp]
  · simp

#print axioms prime_dvd_binomial_of_not_dvd_index
#print axioms prime_predecessor_binomial_residue
#print axioms binomial_at_prime_exact_quotient
#print axioms semiprime_first_binomial_residue
#print axioms semiprime_thin_band_off_index_zero
#print axioms semiprime_thin_binomial_jet
#print axioms semiprime_weighted_thin_prefix

end SemiprimeDiscussion
