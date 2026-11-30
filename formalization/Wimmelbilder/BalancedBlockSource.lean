import Wimmelbilder.DeterminantLocalSquare

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite balanced-block source identities. These prove the actual
two presentations, their root and ideal consequences, the pointwise
real sign, and the affine correction formula. Polynomial acquisition,
irreducibility, norm-adjugate computation and all source laws remain
ordinary. -/

section RingIdentities
variable {R : Type*} [CommRing R]

def balancedBlockForm (A B a H : R) : R :=
  a ^ 2 - A + A * B ^ 2 * H

/-- The same literal form has both balanced source presentations. -/
theorem balanced_block_presentations (A B a b c H : R)
    (hB : B = A + c) (hab : b ^ 2 = a ^ 2 + c) :
    balancedBlockForm A B a H = a ^ 2 + A * (-1 + B ^ 2 * H) ∧
    balancedBlockForm A B a H = b ^ 2 + B * (-1 + A * B * H) := by
  constructor
  · unfold balancedBlockForm
    ring
  · unfold balancedBlockForm
    rw [hB, hab]
    ring

/-- The acquired H prescription and an actual root derive both
square equations and the minus-one congruence for the first block. -/
theorem balanced_block_root_prescription (A B a b c H T M V : R)
    (hB : B = A + c) (hab : b ^ 2 = a ^ 2 + c)
    (hH : H = A * T + M * V) (hroot : balancedBlockForm A B a H = 0) :
    a ^ 2 = -A * (-1 + B ^ 2 * H) ∧
    b ^ 2 = -B * (-1 + A * B * H) ∧
    -1 + B ^ 2 * H = -1 + A * (B ^ 2 * T) + M * (B ^ 2 * V) := by
  have hp := balanced_block_presentations A B a b c H hB hab
  have hA : a ^ 2 + A * (-1 + B ^ 2 * H) = 0 := hp.1.symm.trans hroot
  have hBb : b ^ 2 + B * (-1 + A * B * H) = 0 := hp.2.symm.trans hroot
  refine ⟨?_, ?_, ?_⟩
  · calc
      a ^ 2 = (a ^ 2 + A * (-1 + B ^ 2 * H)) - A * (-1 + B ^ 2 * H) := by ring
      _ = _ := by rw [hA]; ring
  · calc
      b ^ 2 = (b ^ 2 + B * (-1 + A * B * H)) - B * (-1 + A * B * H) := by ring
      _ = _ := by rw [hBb]; ring
  · rw [hH]
    ring

/-- A fourth-power divisibility certificate for A and the actual
root give both square ideals. For B the minus-one prescription is
already modulo B, so no second norm certificate is needed. -/
theorem balanced_block_square_ideals (A B a b c H T M V W : R)
    (hB : B = A + c) (hab : b ^ 2 = a ^ 2 + c)
    (hH : H = A * T + M * V) (hM : M ^ 4 = A * W)
    (hroot : balancedBlockForm A B a H = 0) :
    (Ideal.span ({A, a} : Set R)) ^ 2 = Ideal.span ({A} : Set R) ∧
    (Ideal.span ({B, b} : Set R)) ^ 2 = Ideal.span ({B} : Set R) := by
  obtain ⟨hA, hBb, hJ⟩ := balanced_block_root_prescription A B a b c H T M V
    hB hab hH hroot
  constructor
  · exact determinant_negative_square_ideal A a (-1 + B ^ 2 * H)
      M (B ^ 2 * T) (B ^ 2 * V) W hJ hM hA
  · apply determinant_negative_square_ideal B b (-1 + A * B * H)
      0 (A * H) 0 0
    · ring
    · ring
    · exact hBb

/-- The affine correction in H has the literal kernel factor AB².
The variable x may itself be a polynomial. -/
theorem balanced_block_affine_correction (A B a H t u x : R) :
    balancedBlockForm A B a (H + t + u * x) - balancedBlockForm A B a H =
      A * B ^ 2 * (t + u * x) := by
  unfold balancedBlockForm
  ring

end RingIdentities

section RealSign
variable {R : Type*} [CommRing R] [LinearOrder R] [IsStrictOrderedRing R]

/-- The source form cannot vanish at A≤0 under the actual sign
condition on H. Its root therefore has both blocks positive. -/
theorem balanced_block_real_positive (A B a c H : R)
    (hB : B = A + c) (hc : 0 < c) (ha : a ≠ 0)
    (hH : A < 0 → H ≤ 0) (hroot : balancedBlockForm A B a H = 0) :
    0 < A ∧ 0 < B := by
  have hs : 0 < a ^ 2 := sq_pos_of_ne_zero ha
  have hA : 0 < A := by
    by_contra hnot
    have hle : A ≤ 0 := le_of_not_gt hnot
    by_cases hz : A = 0
    · simp only [balancedBlockForm, hz, sub_zero, zero_mul, add_zero] at hroot
      linarith
    · have hlt : A < 0 := lt_of_le_of_ne hle hz
      have hAH : 0 ≤ A * H := mul_nonneg_of_nonpos_of_nonpos hle (hH hlt)
      have hterm : 0 ≤ A * B ^ 2 * H := by
        have hh := mul_nonneg hAH (sq_nonneg B)
        convert hh using 1
        ring
      unfold balancedBlockForm at hroot
      linarith
  refine ⟨hA, ?_⟩
  rw [hB]
  exact add_pos hA hc

end RealSign

#print axioms balanced_block_presentations
#print axioms balanced_block_root_prescription
#print axioms balanced_block_square_ideals
#print axioms balanced_block_affine_correction
#print axioms balanced_block_real_positive

end SemiprimeDiscussion
