import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual low binomial coefficients vanish modulo a distinct-prime
semiprime. This checks a nilpotent coefficient truncation, not the cost
of acquiring an exponentially long coefficient vector or its rank. -/

theorem prime_dvd_low_binomial {p N k : ℕ} (hp : p.Prime)
    (hpN : p ∣ N) (hk : 0 < k) (hkp : k < p) : p ∣ N.choose k := by
  cases N with
  | zero => simp [Nat.choose_eq_zero_of_lt hk]
  | succ N =>
    cases k with
    | zero => omega
    | succ k =>
      have hprod : p ∣ (N + 1).choose (k + 1) * (k + 1) := by
        rw [← Nat.add_one_mul_choose_eq]
        exact dvd_mul_of_dvd_left hpN _
      rcases hp.dvd_mul.mp hprod with hc | hkdiv
      · exact hc
      · exact False.elim ((not_le_of_gt hkp) (Nat.le_of_dvd (by omega) hkdiv))

theorem semiprime_dvd_low_binomial {p q k : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hk : 0 < k) (hkp : k < p) : p * q ∣ (p * q).choose k := by
  apply Nat.Prime.dvd_mul_of_dvd_ne (Nat.ne_of_lt hpq) hp hq
  · exact prime_dvd_low_binomial hp (dvd_mul_right p q) hk hkp
  · exact prime_dvd_low_binomial hq (dvd_mul_left q p) hk (lt_trans hkp hpq)

def binomialDefectJet (N d : ℕ) : Fin d → ZMod N :=
  fun i => if i.val = 0 then 0 else (N.choose i.val : ZMod N)

theorem semiprime_low_binomial_jet_zero {p q d : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hd : d ≤ p) :
    binomialDefectJet (p * q) d = 0 := by
  funext i
  change (if i.val = 0 then 0 else ((p * q).choose i.val : ZMod (p * q))) = 0
  split_ifs with hi
  · rfl
  · apply (ZMod.natCast_eq_zero_iff _ _).mpr
    exact semiprime_dvd_low_binomial hp hq hpq (Nat.pos_of_ne_zero hi)
      (lt_of_lt_of_le i.isLt hd)

/-- Any small nilpotent perturbation is killed by the actual N-th power,
in every commutative algebra where N is zero. No prime characteristic
or field structure is assumed for that algebra. -/
theorem semiprime_nilpotent_perturbation_power {R : Type*} [CommSemiring R]
    {p q d : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hd : d ≤ p) (hN : ((p * q : ℕ) : R) = 0) (x z : R) (hz : z ^ d = 0) :
    (x + z) ^ (p * q) = x ^ (p * q) := by
  rw [add_comm x z, add_pow, Finset.sum_eq_single 0]
  · simp
  · intro i _ hi
    by_cases hid : i < d
    · have hdiv := semiprime_dvd_low_binomial hp hq hpq
        (Nat.pos_of_ne_zero hi) (lt_of_lt_of_le hid hd)
      obtain ⟨a, ha⟩ := hdiv
      have hc : ((p * q).choose i : R) = 0 := by
        rw [ha, Nat.cast_mul, hN, zero_mul]
      simp [hc]
    · have hzi : z ^ i = 0 := pow_eq_zero_of_le (Nat.le_of_not_gt hid) hz
      simp [hzi]
  · simp

theorem semiprime_nilpotent_unit_power {R : Type*} [CommSemiring R]
    {p q d : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hd : d ≤ p) (hN : ((p * q : ℕ) : R) = 0) (z : R) (hz : z ^ d = 0) :
    (1 + z) ^ (p * q) = 1 := by
  simpa using semiprime_nilpotent_perturbation_power hp hq hpq hd hN 1 z hz

#print axioms prime_dvd_low_binomial
#print axioms semiprime_dvd_low_binomial
#print axioms semiprime_low_binomial_jet_zero
#print axioms semiprime_nilpotent_perturbation_power
#print axioms semiprime_nilpotent_unit_power

end SemiprimeDiscussion
