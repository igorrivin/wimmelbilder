import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-- All prime divisors of w occur in the integer Y. No factorization of
either integer is supplied as data. -/
def primeSupportWithin (Y w : ℕ) : Prop :=
  ∀ p : ℕ, Nat.Prime p → p ∣ w → p ∣ Y

private theorem bounded_support_dvd_power {K w Y : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ K)
    (hsupport : primeSupportWithin Y w) : w ∣ Y ^ K := by
  induction K generalizing w with
  | zero => simp only [pow_zero] at hbound; omega
  | succ K ih =>
    by_cases hunit : w = 1
    · simp [hunit]
    obtain ⟨p, hp, hpw⟩ := Nat.exists_prime_and_dvd hunit
    obtain ⟨v, hv⟩ := hpw
    have hvpos : 0 < v := by
      by_contra hz
      have : v = 0 := by omega
      simp only [this, Nat.mul_zero] at hv
      omega
    have hvlt : v < 2 ^ K := by
      by_contra hn
      have hmul : 2 * 2 ^ K ≤ p * v :=
        Nat.mul_le_mul hp.two_le (Nat.le_of_not_gt hn)
      have hpow : 2 ^ (K + 1) ≤ w := by
        simpa only [pow_succ, Nat.mul_comm, hv] using hmul
      omega
    have hvw : v ∣ w := ⟨p, by rw [hv, Nat.mul_comm]⟩
    have hvY : v ∣ Y ^ K := ih hvpos hvlt
      (fun r hr hrv => hsupport r hr (hrv.trans hvw))
    have hpY : p ∣ Y := hsupport p hp ⟨v, hv⟩
    rw [hv, pow_succ]
    simpa only [Nat.mul_comm] using Nat.mul_dvd_mul hpY hvY

/-- The numerical exponent K suffices whenever w is less than 2^K:
the proof peels actual prime factors rather than
assuming their multiplicities. -/
theorem bounded_power_dvd_iff_prime_support {K w Y : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ K) :
    w ∣ Y ^ K ↔ primeSupportWithin Y w := by
  constructor
  · intro hd p hp hpw
    exact hp.dvd_of_dvd_pow (hpw.trans hd)
  · exact bounded_support_dvd_power hw hbound

def baseSmoothPart (Y K w : ℕ) : ℕ := Nat.gcd w (Y ^ K)

/-- The actual gcd is positive, divides w, has only base-supported
primes, and contains every other base-supported divisor of w. -/
theorem base_smooth_part_spec {Y K w : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ K) :
    0 < baseSmoothPart Y K w ∧ baseSmoothPart Y K w ∣ w ∧
      primeSupportWithin Y (baseSmoothPart Y K w) ∧
      ∀ d : ℕ, d ∣ w → primeSupportWithin Y d → d ∣ baseSmoothPart Y K w := by
  refine ⟨Nat.gcd_pos_of_pos_left _ hw, Nat.gcd_dvd_left _ _, ?_, ?_⟩
  · intro p hp hpg
    exact hp.dvd_of_dvd_pow (hpg.trans (Nat.gcd_dvd_right _ _))
  · intro d hd hs
    have hdpos := Nat.pos_of_dvd_of_pos hd hw
    have hdlt := (Nat.le_of_dvd hw hd).trans_lt hbound
    exact Nat.dvd_gcd hd (bounded_support_dvd_power hdpos hdlt hs)

/-- Removing the computed smooth part leaves no prime of Y. -/
theorem base_smooth_part_quotient_coprime {Y K w : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ K) :
    Nat.Coprime (w / baseSmoothPart Y K w) Y := by
  obtain ⟨hgpos, hgw, hgs, hmax⟩ := base_smooth_part_spec hw hbound (Y := Y)
  apply Nat.coprime_of_dvd
  intro p hp hpq hpY
  have hprod : baseSmoothPart Y K w * p ∣ w := by
    have hh := Nat.mul_dvd_mul_left (baseSmoothPart Y K w) hpq
    rwa [Nat.mul_div_cancel' hgw] at hh
  have hs : primeSupportWithin Y (baseSmoothPart Y K w * p) := by
    intro r hr hrprod
    rcases hr.dvd_mul.mp hrprod with hrg | hrp
    · exact hgs r hr hrg
    · have : r = p := (Nat.prime_dvd_prime_iff_eq hr hp).mp hrp
      simpa only [this] using hpY
  have hd := hmax _ hprod hs
  have hpone : p ∣ 1 := by
    apply (Nat.mul_dvd_mul_iff_left hgpos).mp
    simpa only [Nat.mul_one] using hd
  have := Nat.le_of_dvd Nat.one_pos hpone
  have := hp.two_le
  omega

/-- Exact recognition of a fully smooth candidate by the computed gcd. -/
theorem base_smooth_part_eq_self_iff {Y K w : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ K) :
    baseSmoothPart Y K w = w ↔ primeSupportWithin Y w := by
  rw [baseSmoothPart, Nat.gcd_eq_left_iff_dvd,
    bounded_power_dvd_iff_prime_support hw hbound]

/-- A finite set of actual primes has exactly the prime support of its
product, including the empty factor base. -/
theorem prime_dvd_base_product_iff {F : Finset ℕ}
    (hF : ∀ p ∈ F, Nat.Prime p) {p : ℕ} (hp : Nat.Prime p) :
    p ∣ ∏ q ∈ F, q ↔ p ∈ F := by
  classical
  induction F using Finset.induction_on with
  | empty => simp [hp.not_dvd_one]
  | @insert a F ha ih =>
    have hpa := hF a (Finset.mem_insert_self _ _)
    have hrest : ∀ q ∈ F, Nat.Prime q :=
      fun q hq => hF q (Finset.mem_insert_of_mem hq)
    rw [Finset.prod_insert ha, hp.dvd_mul,
      Nat.prime_dvd_prime_iff_eq hp hpa, ih hrest]
    simp only [Finset.mem_insert]

/-- The recurrence squares the current residue once at every step;
it does not materialize the integer Y^(2^k). -/
def smoothPowerResidue (Y M : ℕ) : ℕ → ℕ
  | 0 => Y % M
  | k + 1 => (smoothPowerResidue Y M k * smoothPowerResidue Y M k) % M

theorem smooth_power_residue_eq (Y M k : ℕ) :
    smoothPowerResidue Y M k = Y ^ (2 ^ k) % M := by
  induction k with
  | zero => simp [smoothPowerResidue]
  | succ k ih =>
    calc
      _ = (Y ^ (2 ^ k) % M * (Y ^ (2 ^ k) % M)) % M := by
        rw [smoothPowerResidue, ih]
      _ = (Y ^ (2 ^ k) * Y ^ (2 ^ k)) % M := (Nat.mul_mod _ _ _).symm
      _ = Y ^ (2 ^ (k + 1)) % M := by rw [pow_succ 2 k, pow_mul, pow_two]

/-- One residue modulo a common multiple gives the correct gcd at every
leaf, without inverses or a coprimality assumption. -/
theorem batched_leaf_gcd_eq {Y M k w : ℕ} (hwM : w ∣ M) :
    Nat.gcd w (smoothPowerResidue Y M k) = baseSmoothPart Y (2 ^ k) w := by
  rw [Nat.gcd_rec, smooth_power_residue_eq, Nat.mod_mod_of_dvd _ hwM]
  exact (Nat.gcd_rec _ _).symm

/-- With n<=2^k, the computed shared-residue gcd contains exactly the
divisors of w whose prime factors lie in the supplied finite base. -/
theorem batched_smooth_part_divisor_iff {F : Finset ℕ}
    (hF : ∀ p ∈ F, Nat.Prime p) {M k n w d : ℕ}
    (hw : 0 < w) (hbound : w < 2 ^ n) (hn : n ≤ 2 ^ k) (hwM : w ∣ M) :
    d ∣ Nat.gcd w (smoothPowerResidue (∏ p ∈ F, p) M k) ↔
      d ∣ w ∧ ∀ p : ℕ, Nat.Prime p → p ∣ d → p ∈ F := by
  rw [batched_leaf_gcd_eq hwM]
  have hb : w < 2 ^ (2 ^ k) :=
    hbound.trans_le (Nat.pow_le_pow_right (by omega : 0 < 2) hn)
  obtain ⟨_, hgw, hgs, hmax⟩ := base_smooth_part_spec hw hb (Y := ∏ p ∈ F, p)
  constructor
  · intro hd
    refine ⟨hd.trans hgw, ?_⟩
    intro p hp hpd
    exact (prime_dvd_base_product_iff hF hp).mp (hgs p hp (hpd.trans hd))
  · rintro ⟨hdw, hs⟩
    apply hmax d hdw
    intro p hp hpd
    exact (prime_dvd_base_product_iff hF hp).mpr (hs p hp hpd)

#print axioms bounded_power_dvd_iff_prime_support
#print axioms base_smooth_part_spec
#print axioms base_smooth_part_quotient_coprime
#print axioms base_smooth_part_eq_self_iff
#print axioms prime_dvd_base_product_iff
#print axioms smooth_power_residue_eq
#print axioms batched_leaf_gcd_eq
#print axioms batched_smooth_part_divisor_iff

end SemiprimeDiscussion
