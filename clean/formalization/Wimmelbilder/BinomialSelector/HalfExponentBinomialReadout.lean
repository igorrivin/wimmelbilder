import Wimmelbilder.BinomialSelector.BinomialFactorialReadout

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual numerator-only factor readout for the first even signed child.
The products and binomial coefficient are ordinary finite arithmetic;
their acquisition cost is not asserted here. -/

def oddFactorialProduct (b : ℕ) : ℕ :=
  ∏ j ∈ Finset.range b, (2 * j + 1)

def halfExponentNumerator (N b : ℕ) : ℕ :=
  ((N - 1) / 2).descFactorial b

private theorem scaled_descFactorial_odd_product {R : Type*} [CommRing R]
    {e b : ℕ} (he : (2 * (e : R) + 1) = 0) (hb : b ≤ e) :
    (2 : R) ^ b * (e.descFactorial b : R) =
      (-1 : R) ^ b * (oddFactorialProduct b : R) := by
  induction b with
  | zero => simp [oddFactorialProduct]
  | succ b ih =>
    have hi := ih (by omega)
    have hstep : (2 : R) * ((e - b : ℕ) : R) = -((2 * b + 1 : ℕ) : R) := by
      rw [Nat.cast_sub (by omega : b ≤ e)]
      push_cast
      calc
        2 * ((e : R) - b) = (2 * e + 1) - (2 * b + 1) := by ring
        _ = -(2 * b + 1) := by rw [he]; ring
    have hprod : oddFactorialProduct (b + 1) = oddFactorialProduct b * (2 * b + 1) := by
      simp [oddFactorialProduct, Finset.prod_range_succ]
    rw [Nat.descFactorial_succ, Nat.cast_mul, pow_succ, hprod, Nat.cast_mul,
      pow_succ]
    calc
      2 ^ b * 2 * (((e - b : ℕ) : R) * (e.descFactorial b : R)) =
          (2 ^ b * (e.descFactorial b : R)) *
            (2 * ((e - b : ℕ) : R)) := by ring
      _ = ((-1 : R) ^ b * (oddFactorialProduct b : R)) *
            (-((2 * b + 1 : ℕ) : R)) := by rw [hi, hstep]
      _ = _ := by ring

theorem halfExponentNumerator_odd_product {N b : ℕ}
    (hN : Odd N) (hb : b ≤ (N - 1) / 2) :
    (2 : ZMod N) ^ b * (halfExponentNumerator N b : ZMod N) =
      (-1 : ZMod N) ^ b * (oddFactorialProduct b : ZMod N) := by
  have he : 2 * ((N - 1) / 2) + 1 = N := by
    obtain ⟨a, ha⟩ := hN
    omega
  apply scaled_descFactorial_odd_product (hb := hb)
  have hc := congrArg (fun x : ℕ => (x : ZMod N)) he
  simpa using hc

theorem halfExponentNumerator_divisor_iff {N b l : ℕ}
    (hN : Odd N) (hl : Odd l) (hlN : l ∣ N)
    (hb : b ≤ (N - 1) / 2) :
    l ∣ halfExponentNumerator N b ↔ l ∣ oddFactorialProduct b := by
  have he : 2 * ((N - 1) / 2) + 1 = N := by
    obtain ⟨a, ha⟩ := hN
    omega
  have hc : 2 * (((N - 1) / 2 : ℕ) : ZMod l) + 1 = 0 := by
    have hn : (N : ZMod l) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr hlN
    have hh := congrArg (fun x : ℕ => (x : ZMod l)) he
    simpa [hn] using hh
  have hid := scaled_descFactorial_odd_product hc hb
  have hu : IsUnit ((2 : ZMod l) ^ b) :=
    ((ZMod.isUnit_iff_coprime 2 l).mpr hl.coprime_two_left).pow b
  have hv : IsUnit ((-1 : ZMod l) ^ b) := (isUnit_neg_one).pow b
  rw [← ZMod.natCast_eq_zero_iff (halfExponentNumerator N b) l,
    ← ZMod.natCast_eq_zero_iff (oddFactorialProduct b) l]
  change (((N - 1) / 2).descFactorial b : ZMod l) = 0 ↔ _
  rw [← hu.mul_right_eq_zero, hid, hv.mul_right_eq_zero]

theorem oddFactorialProduct_gcd {p q b : ℕ}
    (hq : q.Prime) (hodd : Odd p)
    (hpb : p ≤ 2 * b) (hbq : 2 * b < q) :
    Nat.gcd (oddFactorialProduct b) (p * q) = p := by
  have hpD : p ∣ oddFactorialProduct b := by
    obtain ⟨a, ha⟩ := hodd
    have haB : a ∈ Finset.range b := Finset.mem_range.mpr (by omega)
    have h := Finset.dvd_prod_of_mem (fun j : ℕ => 2 * j + 1) haB
    simpa [oddFactorialProduct, ha] using h
  have hqD : ¬ q ∣ oddFactorialProduct b := by
    clear hpD hpb
    induction b with
    | zero => simpa [oddFactorialProduct] using hq.not_dvd_one
    | succ b ih =>
      have hz : ¬ q ∣ 2 * b + 1 := by
        intro h
        have := Nat.le_of_dvd (by omega : 0 < 2 * b + 1) h
        omega
      simp only [oddFactorialProduct, Finset.prod_range_succ, hq.dvd_mul] at *
      exact not_or.mpr ⟨ih (by omega), hz⟩
  have hcop : Nat.gcd (oddFactorialProduct b) q = 1 :=
    (hq.coprime_iff_not_dvd.mpr hqD).symm
  rw [Nat.gcd_mul_left_right_of_gcd_eq_one hcop]
  exact Nat.gcd_eq_right hpD

theorem semiprime_halfExponentNumerator_gcd {p q b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpb : p ≤ 2 * b) (hbp : 2 * b < 2 * p) (hbq : 2 * b < q) :
    Nat.gcd (halfExponentNumerator (p * q) b) (p * q) = p := by
  have hp2 := hp.two_le
  have hqodd : Odd q := hq.odd_of_ne_two (by omega)
  have hNodd : Odd (p * q) := hodd.mul hqodd
  have hb : b ≤ (p * q - 1) / 2 := by
    have hn : q ≤ p * q := by nlinarith [hp.two_le, hq.pos]
    omega
  have hDp := halfExponentNumerator_divisor_iff hNodd hodd (dvd_mul_right p q) hb
  have hDq := halfExponentNumerator_divisor_iff hNodd hqodd (dvd_mul_left q p) hb
  have hg := oddFactorialProduct_gcd hq hodd hpb hbq
  have hpD : p ∣ oddFactorialProduct b := by
    rw [← hg]
    exact Nat.gcd_dvd_left _ _
  have hqD : ¬ q ∣ oddFactorialProduct b := by
    intro h
    have hqg := Nat.dvd_gcd h (dvd_mul_left q p)
    rw [hg] at hqg
    exact (not_le_of_gt hpq) (Nat.le_of_dvd hp.pos hqg)
  have hcop : Nat.gcd (halfExponentNumerator (p * q) b) q = 1 :=
    (hq.coprime_iff_not_dvd.mpr (fun h => hqD (hDq.mp h))).symm
  rw [Nat.gcd_mul_left_right_of_gcd_eq_one hcop]
  exact Nat.gcd_eq_right (hDp.mpr hpD)

theorem semiprime_halfExponent_factorial_unit {p q b : ℕ}
    (hp : p.Prime) (hq : q.Prime)
    (hbp : 2 * b < 2 * p) (hbq : 2 * b < q) :
    IsUnit (b.factorial : ZMod (p * q)) := by
  apply (ZMod.isUnit_iff_coprime _ _).mpr
  change Nat.gcd b.factorial (p * q) = 1
  rw [semiprime_factorial_gcd hp hq (by omega), ite_eq_left (by omega)]

theorem semiprime_halfExponent_binomial_gcd {p q b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpb : p ≤ 2 * b) (hbp : 2 * b < 2 * p) (hbq : 2 * b < q) :
    Nat.gcd (((p * q - 1) / 2).choose b) (p * q) = p := by
  have hg := semiprime_halfExponentNumerator_gcd hp hq hpq hodd hpb hbp hbq
  have hcop : Nat.Coprime b.factorial (p * q) := by
    change Nat.gcd b.factorial (p * q) = 1
    rw [semiprime_factorial_gcd hp hq (by omega), ite_eq_left (by omega)]
  simpa [halfExponentNumerator, Nat.descFactorial_eq_factorial_mul_choose,
    hcop.gcd_mul_left_cancel] using hg

theorem semiprime_halfExponent_residue_gcd {p q b D : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpb : p ≤ 2 * b) (hbp : 2 * b < 2 * p) (hbq : 2 * b < q)
    (hD : D % (p * q) = halfExponentNumerator (p * q) b % (p * q)) :
    Nat.gcd D (p * q) = p := by
  rw [Nat.gcd_comm D, Nat.gcd_rec, hD, ← Nat.gcd_rec, Nat.gcd_comm]
  exact semiprime_halfExponentNumerator_gcd hp hq hpq hodd hpb hbp hbq

#print axioms halfExponentNumerator_odd_product
#print axioms halfExponentNumerator_divisor_iff
#print axioms oddFactorialProduct_gcd
#print axioms semiprime_halfExponentNumerator_gcd
#print axioms semiprime_halfExponent_factorial_unit
#print axioms semiprime_halfExponent_binomial_gcd
#print axioms semiprime_halfExponent_residue_gcd

end SemiprimeDiscussion
