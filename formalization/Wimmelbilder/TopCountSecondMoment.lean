import Wimmelbilder.FourierImportance
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section Algebra
variable {K : Type*} [CommRing K]

def topBooleanValue (b : Bool) : K := if b then 1 else 0

theorem top_boolean_idempotent (b : Bool) :
    (topBooleanValue b : K) ^ 2 = topBooleanValue b := by
  cases b <;> simp [topBooleanValue]

variable {Ω P : Type*} [Fintype Ω] [Fintype P]

def topCountValue (X : P → Bool) : K := ∑ p, topBooleanValue (X p)

def topPointMean (w : Ω → K) (X : Ω → P → Bool) (p : P) : K :=
  ∑ ω, w ω * topBooleanValue (X ω p)

def topCountMean (w : Ω → K) (X : Ω → P → Bool) : K :=
  ∑ ω, w ω * topCountValue (X ω)

def topPairMean (w : Ω → K) (X : Ω → P → Bool) (p q : P) : K :=
  ∑ ω, w ω * topBooleanValue (X ω p) * topBooleanValue (X ω q)

def topCountSecondMoment (w : Ω → K) (X : Ω → P → Bool) : K :=
  ∑ ω, w ω * topCountValue (X ω) ^ 2

noncomputable def topOffDiagonalMean (w : Ω → K) (X : Ω → P → Bool) : K := by
  classical
  exact ∑ p, ∑ q, if p = q then 0 else topPairMean w X p q

/-- The actual count mean is the sum of the actual point means. -/
theorem top_count_mean_expansion (w : Ω → K) (X : Ω → P → Bool) :
    topCountMean w X = ∑ p, topPointMean w X p := by
  simp only [topCountMean, topCountValue, topPointMean, Finset.mul_sum]
  exact Finset.sum_comm

/-- Expanding the square retains every ordered pair of point indicators. -/
theorem top_count_second_moment_expansion (w : Ω → K) (X : Ω → P → Bool) :
    topCountSecondMoment w X = ∑ p, ∑ q, topPairMean w X p q := by
  have hi (ω : Ω) : w ω * (topCountValue (X ω) : K) ^ 2 =
      ∑ p, ∑ q, w ω * topBooleanValue (X ω p) * topBooleanValue (X ω q) := by
    simp only [topCountValue, pow_two, Finset.sum_mul, Finset.mul_sum, mul_assoc]
    exact Finset.sum_comm
  unfold topCountSecondMoment topPairMean
  simp_rw [hi]
  calc
    _ = ∑ p, ∑ ω, ∑ q,
        w ω * topBooleanValue (X ω p) * topBooleanValue (X ω q) := Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro p _
      exact Finset.sum_comm

omit [Fintype P] in
private theorem top_pair_diagonal (w : Ω → K) (X : Ω → P → Bool) (p : P) :
    topPairMean w X p p = topPointMean w X p := by
  unfold topPairMean topPointMean
  apply Finset.sum_congr rfl
  intro ω _
  rw [mul_assoc, ← pow_two, top_boolean_idempotent]

/-- Boolean idempotence gives the actual diagonal term, rather than a supplied bound. -/
theorem top_count_second_moment_diagonal (w : Ω → K) (X : Ω → P → Bool) :
    topCountSecondMoment w X = topCountMean w X + topOffDiagonalMean w X := by
  classical
  rw [top_count_second_moment_expansion, top_count_mean_expansion]
  unfold topOffDiagonalMean
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro p _
  calc
    (∑ q, topPairMean w X p q) =
        ∑ q, ((if p = q then topPointMean w X p else 0) +
          (if p = q then 0 else topPairMean w X p q)) := by
      apply Finset.sum_congr rfl
      intro q _
      by_cases hpq : p = q
      · subst q
        simp [top_pair_diagonal]
      · simp [hpq]
    _ = _ := by rw [Finset.sum_add_distrib]; simp

/-- Normalized finite weights give the actual centered second moment. -/
theorem top_count_variance_identity (w : Ω → K) (X : Ω → P → Bool)
    (hw : ∑ ω, w ω = 1) :
    (∑ ω, w ω * (topCountValue (X ω) - topCountMean w X) ^ 2) =
      topCountSecondMoment w X - topCountMean w X ^ 2 := by
  have hi (ω : Ω) :
      w ω * (topCountValue (X ω) - topCountMean w X) ^ 2 =
        w ω * topCountValue (X ω) ^ 2 -
          2 * topCountMean w X * (w ω * topCountValue (X ω)) +
          topCountMean w X ^ 2 * w ω := by ring
  simp_rw [hi]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum, hw]
  change topCountSecondMoment w X - 2 * topCountMean w X * topCountMean w X +
    topCountMean w X ^ 2 * 1 = _
  ring

end Algebra

section Order
variable {Ω P K : Type*} [Fintype Ω] [Fintype P]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K]

omit [Fintype P] in
private theorem top_point_mean_nonneg (w : Ω → K) (X : Ω → P → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (p : P) : 0 ≤ topPointMean w X p := by
  apply Finset.sum_nonneg
  intro ω _
  apply mul_nonneg (hw ω)
  cases X ω p <;> simp [topBooleanValue]

/-- Actual off-diagonal pair estimates imply the finite count second-moment bound. -/
theorem top_count_second_moment_le (w : Ω → K) (X : Ω → P → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (k : K) (hk : 0 ≤ k)
    (hpair : ∀ p q, p ≠ q →
      topPairMean w X p q ≤ k * topPointMean w X p * topPointMean w X q) :
    topCountSecondMoment w X ≤ topCountMean w X + k * topCountMean w X ^ 2 := by
  classical
  rw [top_count_second_moment_diagonal]
  apply add_le_add_right
  calc
    topOffDiagonalMean w X ≤
        ∑ p, ∑ q, k * topPointMean w X p * topPointMean w X q := by
      apply Finset.sum_le_sum
      intro p _
      apply Finset.sum_le_sum
      intro q _
      by_cases hpq : p = q
      · subst q
        simp only [ite_true]
        exact mul_nonneg (mul_nonneg hk (top_point_mean_nonneg w X hw p))
          (top_point_mean_nonneg w X hw p)
      · simpa [hpq] using hpair p q hpq
    _ = k * topCountMean w X ^ 2 := by
      rw [top_count_mean_expansion]
      simp only [pow_two, Finset.mul_sum, Finset.sum_mul, mul_assoc]
      exact Finset.sum_comm

/-- For a probability law, subtracting the squared actual mean gives the variance bound. -/
theorem top_count_variance_le (w : Ω → K) (X : Ω → P → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hs : ∑ ω, w ω = 1) (k : K) (hk : 0 ≤ k)
    (hpair : ∀ p q, p ≠ q →
      topPairMean w X p q ≤ k * topPointMean w X p * topPointMean w X q) :
    (∑ ω, w ω * (topCountValue (X ω) - topCountMean w X) ^ 2) ≤
      topCountMean w X + (k - 1) * topCountMean w X ^ 2 := by
  rw [top_count_variance_identity w X hs]
  have h := sub_le_sub_right (top_count_second_moment_le w X hw k hk hpair)
    (topCountMean w X ^ 2)
  convert h using 1; ring

/-- The finite deviation mass is controlled by the derived variance, without dividing by a threshold. -/
theorem top_count_deviation_mass_le (w : Ω → K) (X : Ω → P → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hs : ∑ ω, w ω = 1) (k : K) (hk : 0 ≤ k)
    (hpair : ∀ p q, p ≠ q →
      topPairMean w X p q ≤ k * topPointMean w X p * topPointMean w X q)
    (ε : K) (hε : 0 ≤ ε) :
    ε ^ 2 * (∑ ω, if ε ≤ |topCountValue (X ω) - topCountMean w X| then w ω else 0) ≤
      topCountMean w X + (k - 1) * topCountMean w X ^ 2 := by
  have htail : ε ^ 2 *
      (∑ ω, if ε ≤ |topCountValue (X ω) - topCountMean w X| then w ω else 0) ≤
      ∑ ω, w ω * (topCountValue (X ω) - topCountMean w X) ^ 2 := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro ω _
    by_cases h : ε ≤ |topCountValue (X ω) - topCountMean w X|
    · rw [ite_eq_left h, mul_comm]
      apply mul_le_mul_of_nonneg_left _ (hw ω)
      nlinarith [sq_abs (topCountValue (X ω) - topCountMean w X),
        abs_nonneg (topCountValue (X ω) - topCountMean w X)]
    · rw [ite_eq_right h, mul_zero]
      exact mul_nonneg (hw ω) (sq_nonneg _)
  exact htail.trans (top_count_variance_le w X hw hs k hk hpair)

end Order

#print axioms top_boolean_idempotent
#print axioms top_count_mean_expansion
#print axioms top_count_second_moment_expansion
#print axioms top_count_second_moment_diagonal
#print axioms top_count_variance_identity
#print axioms top_count_second_moment_le
#print axioms top_count_variance_le
#print axioms top_count_deviation_mass_le

end SemiprimeDiscussion
