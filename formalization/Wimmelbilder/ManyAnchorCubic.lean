import Wimmelbilder.ThreeAnchorCubic

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! An indexed family of actual common cubic values acquires one
normalized coefficient and all the monic value-one equations.
The finite Bezout certificate includes a multiple of q, so the
statement applies to the odd part of a determinant gcd. -/

/-- Actual cubic values and their acquired inverse certificates
derive the missing linear-coefficient divisibility. The resulting
coefficient B simultaneously normalizes every supplied anchor. -/
theorem many_anchor_cubic_normalization
    {ι : Type*} [Fintype ι]
    (h : ℕ → ℤ) (q c : ℤ) (u d a r s : ι → ℤ)
    (hq : q ≠ 0) (hzero : h 0 = q ^ 2)
    (hunit : ∀ i, u i * r i + q ^ 2 * s i = 1)
    (hbezout : (∑ i, a i * d i) + q * c = 1)
    (hvalue : ∀ i, commonBinaryValue h 3 (u i) (q * d i) = q ^ 2) :
    ∃ B : ℤ, h 1 = q * B ∧
      ∀ i, (u i) ^ 3 + B * (u i) ^ 2 * d i +
        h 2 * u i * (d i) ^ 2 + (q * h 3) * (d i) ^ 3 = 1 := by
  classical
  have hrow : ∀ i, ∃ w : ℤ, d i * h 1 = q * w := by
    intro i
    have hdiv : q ^ 2 ∣ (q * d i) ^ 2 := ⟨(d i) ^ 2, by ring⟩
    have hz : h 0 = 1 * q ^ 2 := by simpa using hzero
    have hv : commonBinaryValue h 3 (u i) (q * d i) = 1 * q ^ 2 := by
      simpa using hvalue i
    obtain ⟨w, hw⟩ := common_value_linear_divisibility
      h 3 (by decide) (u i) (q * d i) (q ^ 2) 1 1 (r i) (s i)
      (hunit i) hdiv hz hv
    refine ⟨w, ?_⟩
    apply mul_left_cancel₀ hq
    calc
      q * (d i * h 1) = (q * d i) * h 1 := by ring
      _ = q ^ 2 * w := hw
      _ = q * (q * w) := by ring
  choose w hw using hrow
  let B : ℤ := (∑ i, a i * w i) + c * h 1
  have hlinear : h 1 = q * B := by
    calc
      h 1 = ((∑ i, a i * d i) + q * c) * h 1 := by
        rw [hbezout, one_mul]
      _ = (∑ i, a i * (d i * h 1)) + q * c * h 1 := by
        rw [add_mul, Finset.sum_mul]
        congr 1
        apply Finset.sum_congr rfl
        intro i _hi
        ring
      _ = (∑ i, q * (a i * w i)) + q * c * h 1 := by
        congr 1
        apply Finset.sum_congr rfl
        intro i _hi
        rw [hw i]
        ring
      _ = q * B := by
        rw [← Finset.mul_sum]
        dsimp [B]
        ring
  refine ⟨B, hlinear, ?_⟩
  intro i
  apply three_anchor_normalized_value q (u i) (d i) B (h 2) (h 3) hq
  simpa [commonBinaryValue, Finset.sum_range_succ, hzero, hlinear] using hvalue i

#print axioms many_anchor_cubic_normalization

end SemiprimeDiscussion
