import Wimmelbilder.WeightedSumCertificate

namespace SemiprimeDiscussion

/-! Root-free integer certificates relating a factor gap to a sum-search
    offset. Ceiling-square-root interpretation, input-bit estimates, and
    algorithmic running times are separate ordinary consequences. -/

/-- Factor sum and factor gap have the standard discriminant identity. -/
theorem factor_sum_gap_identity (p q : ℤ) :
    (p + q) ^ 2 - 4 * (p * q) = (q - p) ^ 2 := by
  ring

/-- A sufficiently narrow gap brackets 4N between the consecutive squares
    (S-1)^2 and S^2. With S positive, this certifies S=ceil(sqrt(4N)). -/
theorem narrow_gap_consecutive_square_bracket
    (p q : ℤ) (hp : 0 < p) (hq : 0 < q)
    (hgap : (q - p) ^ 2 < 2 * (p + q) - 1) :
    0 < p + q ∧ (p + q - 1) ^ 2 < 4 * (p * q) ∧
      4 * (p * q) ≤ (p + q) ^ 2 := by
  have hid := factor_sum_gap_identity p q
  have hnonneg := sq_nonneg (q - p)
  constructor
  · linarith
  · constructor <;> nlinarith

/-- Exact offset factorization for a proposed public square-root upper bound. -/
theorem gap_window_identity
    (N S D L : ℤ) (hdisc : S ^ 2 - 4 * N = D ^ 2) :
    (S - L) * (S + L) = D ^ 2 - (L ^ 2 - 4 * N) := by
  calc
    (S - L) * (S + L) = S ^ 2 - L ^ 2 := by ring
    _ = D ^ 2 - (L ^ 2 - 4 * N) := by linarith

/-- If L squared is at least 4N and S is at least L, the nonnegative
    offset Y=S-L satisfies 2L*Y at most D squared. -/
theorem gap_window_multiplicative_bound
    (N S D L : ℤ) (hdisc : S ^ 2 - 4 * N = D ^ 2)
    (hceil : 4 * N ≤ L ^ 2) (hSL : L ≤ S) :
    0 ≤ S - L ∧ 2 * L * (S - L) ≤ D ^ 2 := by
  constructor
  · exact sub_nonneg.mpr hSL
  · nlinarith [sq_nonneg (S - L)]

/-- Positive L makes the exact integer-division offset bound available.
    This statement computes neither L nor the unknown sum S. -/
theorem gap_window_integer_bound
    (N S D L : ℤ) (hdisc : S ^ 2 - 4 * N = D ^ 2)
    (hceil : 4 * N ≤ L ^ 2) (hSL : L ≤ S) (hL : 0 < L) :
    0 ≤ S - L ∧ S - L ≤ D ^ 2 / (2 * L) := by
  obtain ⟨hnonneg, hbound⟩ := gap_window_multiplicative_bound N S D L hdisc hceil hSL
  refine ⟨hnonneg, (Int.le_ediv_iff_mul_le (by linarith : 0 < 2 * L)).mpr ?_⟩
  simpa only [mul_comm] using hbound

#print axioms factor_sum_gap_identity
#print axioms narrow_gap_consecutive_square_bracket
#print axioms gap_window_identity
#print axioms gap_window_multiplicative_bound
#print axioms gap_window_integer_bound

end SemiprimeDiscussion
