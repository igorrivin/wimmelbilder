import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Algebra.GroupWithZero.Associated
import Mathlib.Data.Int.ModEq
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
Actual integer arithmetic of deterministic points with `Q*a-r*b=-p`.
Prime/environment acquisition, source laws, bit costs and common-field
compatibility remain ordinary.  No point or determinant-unit conclusion
is supplied as a premise of the corresponding construction theorem.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false

private theorem parent_coprime_of_prime_not_dvd
    (p b : ℤ) (hp : Prime p) (hnb : ¬p ∣ b) : IsCoprime p b := by
  have hrel : IsRelPrime p b := hp.irreducible.isRelPrime_iff_not_dvd.mpr hnb
  have hu : IsUnit (Int.gcd p b : ℤ) :=
    hrel (Int.gcd_dvd_left p b) (Int.gcd_dvd_right p b)
  apply Int.isCoprime_iff_gcd_eq_one.mpr
  simpa using Int.isUnit_iff_natAbs_eq.mp hu

/-- An acquired inverse certificate gives the actual nonzero least residue
and the divisibility needed by the point quotient. -/
theorem deterministic_parent_residue
    (Q r p ri v : ℤ) (hQ : 0 < Q) (hp : 0 < p) (hpQ : p < Q)
    (hi : r * ri + Q * v = 1) :
    let b0 := (ri * p) % Q
    0 < b0 ∧ b0 < Q ∧ Q ∣ r * b0 - p := by
  dsimp only
  have hrem := Int.emod_add_mul_ediv (ri * p) Q
  have hd : Q ∣ r * ((ri * p) % Q) - p := by
    refine ⟨-(r * ((ri * p) / Q) + v * p), ?_⟩
    linear_combination r * hrem + p * hi
  have hlo : 0 ≤ (ri * p) % Q := Int.emod_nonneg _ (ne_of_gt hQ)
  have hhi : (ri * p) % Q < Q := Int.emod_lt_of_pos _ hQ
  refine ⟨?_, hhi, hd⟩
  by_contra hn
  have hz : (ri * p) % Q = 0 := by omega
  have hdiv : Q ∣ p := by simpa [hz] using hd
  have hle := Int.le_of_dvd hp hdiv
  omega

/-- The two literal shifts preserve the requested parity and one is
necessarily coprime to the prime parent.  No accepted shift is assumed. -/
theorem deterministic_parent_parity_shift
    (Q p b0 k0 : ℤ) (_hQ : 0 < Q) (hp : Prime p) (hp2 : 2 < p)
    (hnQ : ¬p ∣ Q) (hb0 : 0 < b0) (hbQ : b0 < Q)
    (hk0 : k0 = 1 ∨ k0 = 2) :
    let k := if p ∣ b0 + k0 * Q then k0 + 2 else k0
    (k = k0 ∨ k = k0 + 2) ∧ Q < b0 + k * Q ∧
      b0 + k * Q < 5 * Q ∧ ¬p ∣ b0 + k * Q ∧
      (b0 + k * Q) % 2 = (b0 + k0 * Q) % 2 := by
  dsimp only
  by_cases hfirst : p ∣ b0 + k0 * Q
  · simp only [ite_eq_left hfirst]
    have hnext : ¬p ∣ b0 + (k0 + 2) * Q := by
      intro hh
      have hd : p ∣ 2 * Q := by
        convert dvd_sub hh hfirst using 1; ring
      rcases hp.dvd_mul.mp hd with htwo | hq
      · have hle := Int.le_of_dvd (by norm_num : (0 : ℤ) < 2) htwo
        omega
      · exact hnQ hq
    have hpar : (b0 + (k0 + 2) * Q) % 2 = (b0 + k0 * Q) % 2 := by
      apply Int.modEq_iff_dvd.mpr
      exact ⟨-Q, by ring⟩
    refine ⟨Or.inr trivial, ?_, ?_, hnext, hpar⟩ <;>
      rcases hk0 with rfl | rfl <;> nlinarith
  · simp only [ite_eq_right hfirst]
    refine ⟨Or.inl trivial, ?_, ?_, hfirst, trivial⟩ <;>
      rcases hk0 with rfl | rfl <;> nlinarith

/-- Exact division constructs the point, its height bounds and its actual
primitive Bezout certificate from the prime-parent nondivisibility gate. -/
theorem deterministic_parent_quotient
    (Q r p b : ℤ) (hQ : 0 < Q) (hr : 0 < r) (hrQ : r < Q)
    (hp : Prime p) (hpp : 0 < p) (hpQ : p < Q)
    (hb : Q < b) (hbu : b < 5 * Q) (hnb : ¬p ∣ b)
    (hd : Q ∣ r * b - p) :
    let a := (r * b - p) / Q
    Q * a - r * b = -p ∧ 0 < a ∧ a < b ∧ a < 5 * r ∧
      Int.gcd a b = 1 := by
  dsimp only
  have hmul : Q * ((r * b - p) / Q) = r * b - p :=
    Int.mul_ediv_cancel' hd
  have hv : Q * ((r * b - p) / Q) - r * b = -p := by omega
  have hbpos : 0 < b := hQ.trans hb
  have hrr : 1 ≤ r := by omega
  have hrb := mul_le_mul_of_nonneg_right hrr hbpos.le
  have hap : 0 < (r * b - p) / Q := by
    have hx : 0 < Q * ((r * b - p) / Q) := by nlinarith
    exact (mul_pos_iff_of_pos_left hQ).mp hx
  have hab : (r * b - p) / Q < b := by
    have hx : Q * ((r * b - p) / Q) < Q * b := by
      nlinarith [mul_lt_mul_of_pos_right hrQ hbpos]
    exact (mul_lt_mul_iff_right₀ hQ).mp hx
  have hau : (r * b - p) / Q < 5 * r := by
    have hx : Q * ((r * b - p) / Q) < Q * (5 * r) := by
      nlinarith [mul_lt_mul_of_pos_left hbu hr]
    exact (mul_lt_mul_iff_right₀ hQ).mp hx
  have hcop := parent_coprime_of_prime_not_dvd p b hp hnb
  obtain ⟨s, t, hst⟩ := hcop
  have habcop : IsCoprime ((r * b - p) / Q) b := by
    refine ⟨-s * Q, s * r + t, ?_⟩
    linear_combination hst - s * hv
  exact ⟨hv, hap, hab, hau, Int.isCoprime_iff_gcd_eq_one.mp habcop⟩

/-- The actual value equations derive the determinant bound and exclusion
of both parent factors.  Coprimality of the supplied parents is checked
input arithmetic, not a determinant-coprimality premise. -/
theorem deterministic_parent_pair
    (Q r P p1 p2 a1 b1 a2 b2 : ℤ)
    (hQ : 0 < Q) (hp1 : 1 < p1) (hp2 : 0 < p2)
    (hp1P : p1 ≤ P) (hp2P : p2 ≤ P)
    (hb1 : 0 < b1) (hb2 : 0 < b2)
    (hb1u : b1 < 5 * Q) (hb2u : b2 < 5 * Q)
    (hparents : IsCoprime p1 p2)
    (hparent1 : IsCoprime p1 b1) (hparent2 : IsCoprime p2 b2)
    (hv1 : Q * a1 - r * b1 = -p1)
    (hv2 : Q * a2 - r * b2 = -p2) :
    Q * (a1 * b2 - a2 * b1) = p2 * b1 - p1 * b2 ∧
      |a1 * b2 - a2 * b1| < 5 * P ∧
      a1 * b2 - a2 * b1 ≠ 0 ∧
      Int.gcd (a1 * b2 - a2 * b1) (p1 * p2) = 1 := by
  let D := a1 * b2 - a2 * b1
  have hid : Q * D = p2 * b1 - p1 * b2 := by
    dsimp [D]
    linear_combination b2 * hv1 - b1 * hv2
  have hc1 : IsCoprime p1 D := by
    have hh := hparents.mul_right hparent1
    have he : p2 * b1 = Q * D + p1 * b2 := by linarith [hid]
    rw [he] at hh
    exact hh.of_add_mul_left_right.of_mul_right_right
  have hc2 : IsCoprime p2 D := by
    have hh := hparents.symm.mul_right hparent2
    have he : p1 * b2 = (-Q) * D + p2 * b1 := by linarith [hid]
    rw [he] at hh
    exact hh.of_add_mul_left_right.of_mul_right_right
  have hnonzero : D ≠ 0 := by
    intro hz
    have hu : IsUnit p1 := hc1.isUnit_of_dvd (by simp [hz])
    rcases Int.isUnit_iff.mp hu with hu | hu <;> omega
  have hp1p : 0 < p1 := by omega
  have ht1 : p1 * b2 < 5 * Q * P := by
    have h := mul_lt_mul_of_pos_left hb2u hp1p
    have hh := mul_le_mul_of_nonneg_left hp1P (by omega : 0 ≤ 5 * Q)
    nlinarith only [h, hh]
  have ht2 : p2 * b1 < 5 * Q * P := by
    have h := mul_lt_mul_of_pos_left hb1u hp2
    have hh := mul_le_mul_of_nonneg_left hp2P (by omega : 0 ≤ 5 * Q)
    nlinarith only [h, hh]
  have hhi : Q * D < Q * (5 * P) := by
    nlinarith [mul_pos hp1p hb2, hid]
  have hlo : Q * (-(5 * P)) < Q * D := by
    nlinarith [mul_pos hp2 hb1, hid]
  have habs : |D| < 5 * P := abs_lt.mpr
    ⟨(mul_lt_mul_iff_right₀ hQ).mp hlo, (mul_lt_mul_iff_right₀ hQ).mp hhi⟩
  exact ⟨hid, habs, hnonzero,
    Int.isCoprime_iff_gcd_eq_one.mp (hc1.mul_left hc2).symm⟩

/-- Odd setup and parent values force this exact determinant parity.
It permits an odd anchor determinant without asserting all pairs odd. -/
theorem deterministic_parent_determinant_parity
    (Q r p1 p2 a1 b1 a2 b2 : ℤ)
    (hQ : Odd Q) (hp1 : Odd p1) (hp2 : Odd p2)
    (hv1 : Q * a1 - r * b1 = -p1)
    (hv2 : Q * a2 - r * b2 = -p2) :
    (a1 * b2 - a2 * b1) % 2 = (b1 - b2) % 2 := by
  have hid : Q * (a1 * b2 - a2 * b1) = p2 * b1 - p1 * b2 := by
    linear_combination b2 * hv1 - b1 * hv2
  have hh := congrArg (fun z : ℤ => z % 2) hid
  simpa only [Int.mul_emod, Int.sub_emod, Int.odd_iff.mp hQ,
    Int.odd_iff.mp hp1, Int.odd_iff.mp hp2, one_mul, Int.emod_emod] using hh

#print axioms deterministic_parent_residue
#print axioms deterministic_parent_parity_shift
#print axioms deterministic_parent_quotient
#print axioms deterministic_parent_pair
#print axioms deterministic_parent_determinant_parity

end SemiprimeDiscussion
