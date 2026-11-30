import Wimmelbilder.DeterministicParentPoints

/-!
The actual deterministic point construction for parent values `p * l^(2*e)`.
The three tested shifts preserve denominator parity and acquire coprimality
with both known prime factors.  Field compatibility, source laws and costs
are not conclusions of this finite arithmetic module.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false

private theorem known_square_coprime_prime
    (p b : ℤ) (hp : Prime p) (hnb : ¬p ∣ b) : IsCoprime p b := by
  have hrel : IsRelPrime p b := hp.irreducible.isRelPrime_iff_not_dvd.mpr hnb
  have hu : IsUnit (Int.gcd p b : ℤ) :=
    hrel (Int.gcd_dvd_left p b) (Int.gcd_dvd_right p b)
  apply Int.isCoprime_iff_gcd_eq_one.mpr
  simpa using Int.isUnit_iff_natAbs_eq.mp hu

private theorem known_square_small_coprime
    (Q p : ℤ) (hQ : Prime Q) (hp : 0 < p) (hpQ : p < Q) :
    IsCoprime p Q := by
  apply IsCoprime.symm
  apply known_square_coprime_prime Q p hQ
  intro hd
  have hle := Int.le_of_dvd hp hd
  omega

private theorem known_square_no_two
    (p Q b k t : ℤ) (hp : Prime p) (hp2 : 2 < p)
    (hnQ : ¬p ∣ Q) (ht : t = 2 ∨ t = 4)
    (hfirst : p ∣ b + k * Q) : ¬p ∣ b + (k + t) * Q := by
  intro hnext
  have hd : p ∣ t * Q := by
    convert dvd_sub hnext hfirst using 1; ring
  have htdiv : p ∣ t := (hp.dvd_mul.mp hd).resolve_right hnQ
  have hn2 : ¬p ∣ 2 := by
    intro htwo
    have hle := Int.le_of_dvd (by norm_num : (0 : ℤ) < 2) htwo
    omega
  rcases ht with rfl | rfl
  · exact hn2 htdiv
  · have hh : p ∣ (2 : ℤ) * 2 := by simpa using htdiv
    rcases hp.dvd_mul.mp hh with h | h <;> exact hn2 h

private theorem known_square_three_candidates
    (Q p l b k : ℤ) (hp : Prime p) (hl : Prime l)
    (hp2 : 2 < p) (hl2 : 2 < l)
    (hnpQ : ¬p ∣ Q) (hnlQ : ¬l ∣ Q) :
    (¬p ∣ b + k * Q ∧ ¬l ∣ b + k * Q) ∨
    (¬p ∣ b + (k + 2) * Q ∧ ¬l ∣ b + (k + 2) * Q) ∨
    (¬p ∣ b + (k + 4) * Q ∧ ¬l ∣ b + (k + 4) * Q) := by
  have hp01 := known_square_no_two p Q b k 2 hp (by omega) hnpQ (Or.inl rfl)
  have hp02 := known_square_no_two p Q b k 4 hp (by omega) hnpQ (Or.inr rfl)
  have hp12 := known_square_no_two p Q b (k + 2) 2 hp (by omega) hnpQ (Or.inl rfl)
  have hl01 := known_square_no_two l Q b k 2 hl hl2 hnlQ (Or.inl rfl)
  have hl02 := known_square_no_two l Q b k 4 hl hl2 hnlQ (Or.inr rfl)
  have hl12 := known_square_no_two l Q b (k + 2) 2 hl hl2 hnlQ (Or.inl rfl)
  have he : k + 2 + 2 = k + 4 := by ring
  rw [he] at hp12 hl12
  by_cases h0p : p ∣ b + k * Q
  · by_cases h2l : l ∣ b + (k + 2) * Q
    · exact Or.inr (Or.inr ⟨hp02 h0p, hl12 h2l⟩)
    · exact Or.inr (Or.inl ⟨hp01 h0p, h2l⟩)
  · by_cases h0l : l ∣ b + k * Q
    · by_cases h2p : p ∣ b + (k + 2) * Q
      · exact Or.inr (Or.inr ⟨hp12 h2p, hl02 h0l⟩)
      · exact Or.inr (Or.inl ⟨h2p, hl01 h0l⟩)
    · exact Or.inl ⟨h0p, h0l⟩

def knownSquareParentShift (Q p l b k : ℤ) : ℤ :=
  if ¬p ∣ b + k * Q ∧ ¬l ∣ b + k * Q then k
  else if ¬p ∣ b + (k + 2) * Q ∧ ¬l ∣ b + (k + 2) * Q
    then k + 2 else k + 4

/-- The actual residue and first acceptable one of three literal shifts.
No coprime denominator or accepted-candidate existence is assumed. -/
theorem known_square_parent_shift
    (Q r p l ri v k0 : ℤ) (e : ℕ)
    (hQ : Prime Q) (hp : Prime p) (hl : Prime l)
    (hp2 : 2 < p) (hl2 : 2 < l) (hnlQ : ¬l ∣ Q)
    (hpQ : p * l ^ (2 * e) < Q)
    (hi : r * ri + Q * v = 1) (hk0 : k0 = 1 ∨ k0 = 2) :
    let w := p * l ^ (2 * e)
    let b0 := (ri * w) % Q
    let k := knownSquareParentShift Q p l b0 k0
    (k = k0 ∨ k = k0 + 2 ∨ k = k0 + 4) ∧
      Q < b0 + k * Q ∧ b0 + k * Q < 7 * Q ∧
      IsCoprime w (b0 + k * Q) ∧
      (b0 + k * Q) % 2 = (b0 + k0 * Q) % 2 ∧
      Q ∣ r * (b0 + k * Q) - w := by
  let w := p * l ^ (2 * e)
  have hpow : 0 < l ^ (2 * e) := pow_pos (by omega) _
  have hp0 : 0 < p := by omega
  have hw : 0 < w := mul_pos hp0 hpow
  have hpw : p ≤ w := by
    have hh : (1 : ℤ) ≤ l ^ (2 * e) := by omega
    dsimp [w]
    nlinarith
  have hQ0 : 0 < Q := hw.trans hpQ
  have hpcQ := known_square_small_coprime Q p hQ hp0 (lt_of_le_of_lt hpw hpQ)
  have hnpQ : ¬p ∣ Q := fun h => hp.not_isUnit (hpcQ.isUnit_of_dvd h)
  obtain ⟨hb0, hbQ, hdiv⟩ := deterministic_parent_residue Q r w ri v hQ0 hw hpQ hi
  let b0 := (ri * w) % Q
  have hc := known_square_three_candidates Q p l b0 k0 hp hl hp2 hl2 hnpQ hnlQ
  have hsel :
      (knownSquareParentShift Q p l b0 k0 = k0 ∨
        knownSquareParentShift Q p l b0 k0 = k0 + 2 ∨
        knownSquareParentShift Q p l b0 k0 = k0 + 4) ∧
      (¬p ∣ b0 + knownSquareParentShift Q p l b0 k0 * Q ∧
        ¬l ∣ b0 + knownSquareParentShift Q p l b0 k0 * Q) := by
    unfold knownSquareParentShift
    split_ifs with h0 h2
    · exact ⟨Or.inl rfl, h0⟩
    · exact ⟨Or.inr (Or.inl rfl), h2⟩
    · exact ⟨Or.inr (Or.inr rfl), (hc.resolve_left h0).resolve_left h2⟩
  have hcop : IsCoprime w (b0 + knownSquareParentShift Q p l b0 k0 * Q) := by
    exact (known_square_coprime_prime p _ hp hsel.2.1).mul_left
      ((known_square_coprime_prime l _ hl hsel.2.2).pow_left)
  have hpar : (b0 + knownSquareParentShift Q p l b0 k0 * Q) % 2 =
      (b0 + k0 * Q) % 2 := by
    rcases hsel.1 with h | h | h
    · simp only [h]
    · rw [h]
      apply Int.modEq_iff_dvd.mpr
      exact ⟨-Q, by ring⟩
    · rw [h]
      apply Int.modEq_iff_dvd.mpr
      exact ⟨-2 * Q, by ring⟩
  have hdiv' : Q ∣ r * (b0 + knownSquareParentShift Q p l b0 k0 * Q) - w := by
    convert dvd_add hdiv (dvd_mul_left Q (r * knownSquareParentShift Q p l b0 k0)) using 1
    ring
  refine ⟨hsel.1, ?_, ?_, hcop, hpar, hdiv'⟩ <;>
    rcases hsel.1 with h | h | h <;> rw [h] <;>
    rcases hk0 with rfl | rfl <;> dsimp [b0] at * <;> nlinarith

/-- Exact division works for a positive coprime composite target as well
as for a prime, and supplies the actual primitive Bezout relation. -/
theorem coprime_target_quotient
    (Q r w b : ℤ) (hQ : 0 < Q) (hr : 0 < r) (hrQ : r < Q)
    (hw : 0 < w) (hwQ : w < Q) (hb : Q < b) (hbu : b < 7 * Q)
    (hcop : IsCoprime w b) (hd : Q ∣ r * b - w) :
    let a := (r * b - w) / Q
    Q * a - r * b = -w ∧ 0 < a ∧ a < b ∧ a < 7 * r ∧
      Int.gcd a b = 1 := by
  dsimp only
  have hmul : Q * ((r * b - w) / Q) = r * b - w := Int.mul_ediv_cancel' hd
  have hv : Q * ((r * b - w) / Q) - r * b = -w := by omega
  have hbpos : 0 < b := hQ.trans hb
  have hrr : 1 ≤ r := by omega
  have hrb := mul_le_mul_of_nonneg_right hrr hbpos.le
  have hap : 0 < (r * b - w) / Q := by
    have hx : 0 < Q * ((r * b - w) / Q) := by nlinarith
    exact (mul_pos_iff_of_pos_left hQ).mp hx
  have hab : (r * b - w) / Q < b := by
    have hx : Q * ((r * b - w) / Q) < Q * b := by
      nlinarith [mul_lt_mul_of_pos_right hrQ hbpos]
    exact (mul_lt_mul_iff_right₀ hQ).mp hx
  have hau : (r * b - w) / Q < 7 * r := by
    have hx : Q * ((r * b - w) / Q) < Q * (7 * r) := by
      nlinarith [mul_lt_mul_of_pos_left hbu hr]
    exact (mul_lt_mul_iff_right₀ hQ).mp hx
  obtain ⟨s, t, hst⟩ := hcop
  have habcop : IsCoprime ((r * b - w) / Q) b := by
    refine ⟨-s * Q, s * r + t, ?_⟩
    linear_combination hst - s * hv
  exact ⟨hv, hap, hab, hau, Int.isCoprime_iff_gcd_eq_one.mp habcop⟩

/-- The literal known-square target compiler, including its residue,
three-way shift, exact quotient, height bounds and primitive output. -/
theorem known_square_parent_point
    (Q r p l ri v k0 : ℤ) (e : ℕ)
    (hQ : Prime Q) (hp : Prime p) (hl : Prime l)
    (hp2 : 2 < p) (hl2 : 2 < l) (hnlQ : ¬l ∣ Q)
    (hpQ : p * l ^ (2 * e) < Q) (hr : 0 < r) (hrQ : r < Q)
    (hi : r * ri + Q * v = 1) (hk0 : k0 = 1 ∨ k0 = 2) :
    let w := p * l ^ (2 * e)
    let b0 := (ri * w) % Q
    let k := knownSquareParentShift Q p l b0 k0
    let b := b0 + k * Q
    let a := (r * b - w) / Q
    Q * a - r * b = -w ∧ 0 < a ∧ a < b ∧ a < 7 * r ∧
      Q < b ∧ b < 7 * Q ∧ Int.gcd a b = 1 ∧ IsCoprime w b ∧
      b % 2 = (b0 + k0 * Q) % 2 := by
  have hh := known_square_parent_shift Q r p l ri v k0 e
    hQ hp hl hp2 hl2 hnlQ hpQ hi hk0
  dsimp only at hh ⊢
  have hw : 0 < p * l ^ (2 * e) :=
    mul_pos (by omega) (pow_pos (by omega) _)
  have hq := coprime_target_quotient Q r (p * l ^ (2 * e)) _
    (hw.trans hpQ) hr hrQ hw hpQ hh.2.1 hh.2.2.1 hh.2.2.2.1 hh.2.2.2.2.2
  exact ⟨hq.1, hq.2.1, hq.2.2.1, hq.2.2.2.1, hh.2.1, hh.2.2.1,
    hq.2.2.2.2, hh.2.2.2.1, hh.2.2.2.2.1⟩

/-- Checked cross-base coprimalities derive whole-target coprimality.
The actual value equations then exclude every target factor from the
determinant, and derive distinctness and the determinant height bound. -/
theorem known_square_parent_pair
    (Q r W p1 l1 p2 l2 a1 b1 a2 b2 : ℤ) (e1 e2 : ℕ)
    (hQ : 0 < Q) (hp1 : 1 < p1) (hp2 : 0 < p2)
    (hl1 : 0 < l1) (hl2 : 0 < l2)
    (hw1 : p1 * l1 ^ (2 * e1) ≤ W) (hw2 : p2 * l2 ^ (2 * e2) ≤ W)
    (hb1 : 0 < b1) (hb2 : 0 < b2)
    (hb1u : b1 < 7 * Q) (hb2u : b2 < 7 * Q)
    (hparents : IsCoprime p1 p2)
    (hpl : IsCoprime p1 l2) (hlp : IsCoprime l1 p2)
    (hll : IsCoprime l1 l2)
    (hc1 : IsCoprime (p1 * l1 ^ (2 * e1)) b1)
    (hc2 : IsCoprime (p2 * l2 ^ (2 * e2)) b2)
    (hv1 : Q * a1 - r * b1 = -(p1 * l1 ^ (2 * e1)))
    (hv2 : Q * a2 - r * b2 = -(p2 * l2 ^ (2 * e2))) :
    IsCoprime (p1 * l1 ^ (2 * e1)) (p2 * l2 ^ (2 * e2)) ∧
      Q * (a1 * b2 - a2 * b1) =
        (p2 * l2 ^ (2 * e2)) * b1 - (p1 * l1 ^ (2 * e1)) * b2 ∧
      |a1 * b2 - a2 * b1| < 7 * W ∧
      a1 * b2 - a2 * b1 ≠ 0 ∧
      Int.gcd (a1 * b2 - a2 * b1)
        ((p1 * l1 ^ (2 * e1)) * (p2 * l2 ^ (2 * e2))) = 1 := by
  let D := a1 * b2 - a2 * b1
  have htargets : IsCoprime (p1 * l1 ^ (2 * e1)) (p2 * l2 ^ (2 * e2)) :=
    (hparents.mul_right hpl.pow_right).mul_left
      ((hlp.mul_right hll.pow_right).pow_left)
  have hid : Q * D = (p2 * l2 ^ (2 * e2)) * b1 -
      (p1 * l1 ^ (2 * e1)) * b2 := by
    dsimp [D]
    linear_combination b2 * hv1 - b1 * hv2
  have hd1 : IsCoprime (p1 * l1 ^ (2 * e1)) D := by
    have hh := htargets.mul_right hc1
    have he : (p2 * l2 ^ (2 * e2)) * b1 = Q * D +
        (p1 * l1 ^ (2 * e1)) * b2 := by linarith [hid]
    rw [he] at hh
    exact hh.of_add_mul_left_right.of_mul_right_right
  have hd2 : IsCoprime (p2 * l2 ^ (2 * e2)) D := by
    have hh := htargets.symm.mul_right hc2
    have he : (p1 * l1 ^ (2 * e1)) * b2 = (-Q) * D +
        (p2 * l2 ^ (2 * e2)) * b1 := by linarith [hid]
    rw [he] at hh
    exact hh.of_add_mul_left_right.of_mul_right_right
  have hn : D ≠ 0 := by
    intro hz
    have hu : IsUnit p1 :=
      hd1.of_mul_left_left.isUnit_of_dvd (by simp [hz])
    rcases Int.isUnit_iff.mp hu with h | h <;> omega
  have hpos1 : 0 < p1 * l1 ^ (2 * e1) :=
    mul_pos (by omega) (pow_pos hl1 _)
  have hpos2 : 0 < p2 * l2 ^ (2 * e2) := mul_pos hp2 (pow_pos hl2 _)
  have ht1 : (p1 * l1 ^ (2 * e1)) * b2 < 7 * Q * W := by
    have h := mul_lt_mul_of_pos_left hb2u hpos1
    have hh := mul_le_mul_of_nonneg_left hw1 (by omega : 0 ≤ 7 * Q)
    nlinarith only [h, hh]
  have ht2 : (p2 * l2 ^ (2 * e2)) * b1 < 7 * Q * W := by
    have h := mul_lt_mul_of_pos_left hb1u hpos2
    have hh := mul_le_mul_of_nonneg_left hw2 (by omega : 0 ≤ 7 * Q)
    nlinarith only [h, hh]
  have hhi : Q * D < Q * (7 * W) := by
    nlinarith [mul_pos hpos1 hb2, hid]
  have hlo : Q * (-(7 * W)) < Q * D := by
    nlinarith [mul_pos hpos2 hb1, hid]
  have habs : |D| < 7 * W := abs_lt.mpr
    ⟨(mul_lt_mul_iff_right₀ hQ).mp hlo, (mul_lt_mul_iff_right₀ hQ).mp hhi⟩
  exact ⟨htargets, hid, habs, hn,
    Int.isCoprime_iff_gcd_eq_one.mp (hd1.mul_left hd2).symm⟩

/-- The known squares preserve each parent's residue modulo 8, and odd
targets give the exact original determinant-parity formula. -/
theorem known_square_parent_parity
    (Q r p1 l1 p2 l2 a1 b1 a2 b2 : ℤ) (e1 e2 : ℕ)
    (hQ : Odd Q) (hp1 : Odd p1) (hl1 : Odd l1) (hp2 : Odd p2) (hl2 : Odd l2)
    (hv1 : Q * a1 - r * b1 = -(p1 * l1 ^ (2 * e1)))
    (hv2 : Q * a2 - r * b2 = -(p2 * l2 ^ (2 * e2))) :
    (p1 * l1 ^ (2 * e1)) % 8 = p1 % 8 ∧
      (p2 * l2 ^ (2 * e2)) % 8 = p2 % 8 ∧
      (a1 * b2 - a2 * b1) % 2 = (b1 - b2) % 2 := by
  have hpow : ∀ (l : ℤ), Odd l → ∀ e : ℕ, (l ^ (2 * e)) % 8 = 1 := by
    intro l hl e
    have hs : Int.ModEq 8 (l ^ 2) 1 := by
      have hh := Int.modEq_iff_dvd.mpr (Int.eight_dvd_sq_sub_one_of_odd hl)
      exact hh.symm
    simpa [Int.ModEq, ← pow_mul] using Int.ModEq.pow e hs
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.mul_emod, hpow l1 hl1]
    simp
  · rw [Int.mul_emod, hpow l2 hl2]
    simp
  · exact deterministic_parent_determinant_parity Q r _ _ a1 b1 a2 b2 hQ
      (hp1.mul hl1.pow) (hp2.mul hl2.pow) hv1 hv2

#print axioms known_square_parent_shift
#print axioms coprime_target_quotient
#print axioms known_square_parent_point
#print axioms known_square_parent_pair
#print axioms known_square_parent_parity

end SemiprimeDiscussion
