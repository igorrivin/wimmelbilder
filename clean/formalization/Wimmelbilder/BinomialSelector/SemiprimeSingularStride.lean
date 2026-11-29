import Wimmelbilder.BinomialSelector.SemiprimeThinBinomialBand

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An actual modulus-stride binomial sequence is affine on the thin
band. The hidden affine slope is derived, not supplied as a premise. -/

theorem semiprime_multiple_first_binomial_residue {p q t : ℕ}
    (hp : p.Prime) (hodd : Odd p) (hq : 0 < q) (ht : 0 < t) :
    ((p * q * t).choose p : ZMod (p * q)) = (q * t : ℕ) := by
  have h := semiprime_first_binomial_residue hp hodd (Nat.mul_pos hq ht)
  have hm : (p * q * t).choose p ≡ q * t [MOD p * q * t] := by
    simpa only [Nat.mul_assoc] using
      (ZMod.natCast_eq_natCast_iff _ _ _).mp h
  exact (ZMod.natCast_eq_natCast_iff _ _ _).mpr
    (hm.of_dvd (dvd_mul_right (p * q) t))

theorem semiprime_multiple_thin_off_index_zero {p q t k : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hk : 0 < k) (hk2p : k < 2 * p) (hkq : k < q) (hkp : k ≠ p) :
    ((p * q * t).choose k : ZMod (p * q)) = 0 := by
  have hpk : ¬ p ∣ k := by
    rintro ⟨a, ha⟩
    have ha0 : 0 < a := by nlinarith
    have ha1 : a = 1 := by nlinarith [hp.pos]
    simp [ha1] at ha
    exact hkp ha
  apply (ZMod.natCast_eq_zero_iff _ _).mpr
  apply Nat.Prime.dvd_mul_of_dvd_ne (Nat.ne_of_lt hpq) hp hq
  · exact prime_dvd_binomial_of_not_dvd_index hp
      (dvd_mul_of_dvd_left (dvd_mul_right p q) t) hk hpk
  · exact prime_dvd_low_binomial hq
      (dvd_mul_of_dvd_left (dvd_mul_left q p) t) hk hkq

theorem alternating_binomial_boundary_in_ring {R : Type*} [CommRing R]
    (n B : ℕ) :
    (∑ k ∈ Finset.range (B + 1), (-1 : R) ^ k * ((n + 1).choose k : R)) =
      (-1 : R) ^ B * (n.choose B : R) := by
  have h := congrArg (Int.castRingHom R)
    (Int.alternating_sum_range_choose_eq_choose (n := n) (m := B))
  simpa using h

theorem semiprime_multiple_alternating_thin_sum {p q t B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (ht : 0 < t) (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q) :
    (∑ k ∈ Finset.range (B + 1), (-1 : ZMod (p * q)) ^ k *
      ((p * q * t).choose k : ZMod (p * q))) = 1 - (q * t : ℕ) := by
  classical
  have hsign : (-1 : ZMod (p * q)) ^ p = -1 := hodd.neg_one_pow
  have hterm (k : ℕ) (hk : k ∈ Finset.range (B + 1)) :
      (-1 : ZMod (p * q)) ^ k * ((p * q * t).choose k : ZMod (p * q)) =
        (if k = 0 then 1 else 0) - (if k = p then (q * t : ℕ) else 0) := by
    have hkB : k ≤ B := by simpa using Finset.mem_range.mp hk
    by_cases hk0 : k = 0
    · simp [hk0, hp.ne_zero.symm]
    · by_cases hkp : k = p
      · simp [hkp, hp.ne_zero, hsign,
          semiprime_multiple_first_binomial_residue hp hodd hq.pos ht]
      · rw [semiprime_multiple_thin_off_index_zero hp hq hpq
          (Nat.pos_of_ne_zero hk0) (by omega) (by omega) hkp]
        simp [hk0, hkp]
  calc
    _ = ∑ k ∈ Finset.range (B + 1),
        ((if k = 0 then 1 else 0) -
          (if k = p then (q * t : ℕ) else 0) : ZMod (p * q)) := by
      exact Finset.sum_congr rfl hterm
    _ = 1 - (q * t : ℕ) := by
      rw [Finset.sum_sub_distrib]
      simp [Finset.sum_ite_eq', hpB]

theorem semiprime_singular_stride_affine {p q t B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (ht : 0 < t) (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q) :
    (-1 : ZMod (p * q)) ^ B * ((p * q * t - 1).choose B : ZMod (p * q)) =
      1 - (q * t : ℕ) := by
  have hpos : 0 < p * q * t := Nat.mul_pos (Nat.mul_pos hp.pos hq.pos) ht
  have htel := alternating_binomial_boundary_in_ring (R := ZMod (p * q))
    (p * q * t - 1) B
  rw [Nat.sub_add_cancel hpos] at htel
  rw [← htel]
  exact semiprime_multiple_alternating_thin_sum hp hq hpq hodd ht hpB hBp hBq

def normalizedSingularStride (p q B j : ℕ) : ZMod (p * q) :=
  (-1) ^ B * ((p * q * (j + 1) - 1).choose B : ZMod (p * q))

theorem normalized_singular_stride_first_difference {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q) (j : ℕ) :
    normalizedSingularStride p q B (j + 1) - normalizedSingularStride p q B j =
      -(q : ZMod (p * q)) := by
  unfold normalizedSingularStride
  rw [semiprime_singular_stride_affine hp hq hpq hodd (by omega) hpB hBp hBq,
    semiprime_singular_stride_affine hp hq hpq hodd (by omega) hpB hBp hBq]
  push_cast
  ring

theorem normalized_singular_stride_second_difference {p q B : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q) (hodd : Odd p)
    (hpB : p ≤ B) (hBp : B < 2 * p) (hBq : B < q) (j : ℕ) :
    normalizedSingularStride p q B (j + 2) -
      2 * normalizedSingularStride p q B (j + 1) +
      normalizedSingularStride p q B j = 0 := by
  have h0 := normalized_singular_stride_first_difference hp hq hpq hodd hpB hBp hBq j
  have h1 := normalized_singular_stride_first_difference hp hq hpq hodd hpB hBp hBq (j + 1)
  have heq : normalizedSingularStride p q B (j + 2) -
      normalizedSingularStride p q B (j + 1) =
      normalizedSingularStride p q B (j + 1) - normalizedSingularStride p q B j :=
    h1.trans h0.symm
  calc
    _ = (normalizedSingularStride p q B (j + 2) -
        normalizedSingularStride p q B (j + 1)) -
        (normalizedSingularStride p q B (j + 1) - normalizedSingularStride p q B j) := by ring
    _ = 0 := sub_eq_zero.mpr heq

#print axioms semiprime_multiple_first_binomial_residue
#print axioms semiprime_multiple_thin_off_index_zero
#print axioms alternating_binomial_boundary_in_ring
#print axioms semiprime_multiple_alternating_thin_sum
#print axioms semiprime_singular_stride_affine
#print axioms normalized_singular_stride_first_difference
#print axioms normalized_singular_stride_second_difference

end SemiprimeDiscussion
