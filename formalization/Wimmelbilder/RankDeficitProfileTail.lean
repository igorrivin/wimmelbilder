import Wimmelbilder.AffineProfilePotential
import Wimmelbilder.CostTruncation
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact deficit histograms of the supplied affine terms. Finite weighted
identities retain all correlations between term count, ranks and visits.
Arithmetic tail estimates and an implementation's work domination are not
assumed to follow from this accounting. -/

/-- The actual number of supplied labels with deficit at least d. -/
def affineDeficitTail {I : Type*} (terms : Finset I) (rank : I → ℕ)
    (R d : ℕ) : ℕ := (terms.filter fun i => d ≤ R - rank i).card

/-- Each unit increase in an exponent contributes the previous power of two. -/
theorem two_pow_eq_one_add_tail (a : ℕ) :
    2 ^ a = 1 + ∑ j ∈ Finset.range a, 2 ^ j := by
  induction a with
  | zero => simp
  | succ a ih =>
      rw [pow_succ, Finset.sum_range_succ]
      omega

/-- A common finite deficit cap extends the scalar sum by actual zero terms. -/
theorem two_pow_eq_bounded_tail (a D : ℕ) (ha : a ≤ D) :
    2 ^ a = 1 + ∑ j ∈ Finset.range D, if j < a then 2 ^ j else 0 := by
  have hf : (Finset.range D).filter (fun j => j < a) = Finset.range a := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [← Finset.sum_filter, hf]
  exact two_pow_eq_one_add_tail a

/-- The finite histogram identity uses every term's own deficit, rather
than replacing all terms by the largest deficit. -/
theorem affine_profile_deficit_tail {I : Type*}
    (terms : Finset I) (rank : I → ℕ) (R D : ℕ)
    (hD : ∀ i ∈ terms, R - rank i ≤ D) :
    affineRankProfile terms rank R = terms.card +
      ∑ j ∈ Finset.range D, 2 ^ j * affineDeficitTail terms rank R (j + 1) := by
  unfold affineRankProfile
  calc
    (∑ i ∈ terms, 2 ^ (R - rank i)) =
        ∑ i ∈ terms, (1 + ∑ j ∈ Finset.range D,
          if j < R - rank i then 2 ^ j else 0) := by
      apply Finset.sum_congr rfl
      intro i hi
      exact two_pow_eq_bounded_tail _ D (hD i hi)
    _ = terms.card + ∑ j ∈ Finset.range D,
        ∑ i ∈ terms, if j < R - rank i then 2 ^ j else 0 := by
      rw [Finset.sum_add_distrib, Finset.sum_comm]
      simp
    _ = _ := by
      congr 1
      apply Finset.sum_congr rfl
      intro j _
      simp only [affineDeficitTail, ← Finset.sum_filter]
      have hf : terms.filter (fun i => j < R - rank i) =
          terms.filter (fun i => j + 1 ≤ R - rank i) := by
        ext i
        simp only [Finset.mem_filter, Nat.lt_iff_add_one_le]
      rw [hf]
      simp [mul_comm]

/-- Exact rational averaging. Weights may include an extra cost weight;
normalization and independence are unnecessary for the identity. -/
theorem finite_weighted_affine_profile_tail {Ω I : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (terms : Ω → Finset I)
    (rank : Ω → I → ℕ) (R : Ω → ℕ) (D : ℕ)
    (hD : ∀ ω ∈ pool, ∀ i ∈ terms ω, R ω - rank ω i ≤ D) :
    finiteWeightedCost pool w (fun ω => (affineRankProfile (terms ω) (rank ω) (R ω) : ℚ)) =
      finiteWeightedCost pool w (fun ω => ((terms ω).card : ℚ)) +
      ∑ j ∈ Finset.range D, (2 : ℚ) ^ j *
        finiteWeightedCost pool w (fun ω =>
          (affineDeficitTail (terms ω) (rank ω) (R ω) (j + 1) : ℚ)) := by
  unfold finiteWeightedCost
  calc
    _ = ∑ ω ∈ pool, w ω * (((terms ω).card : ℚ) +
        ∑ j ∈ Finset.range D, (2 : ℚ) ^ j *
          (affineDeficitTail (terms ω) (rank ω) (R ω) (j + 1) : ℚ)) := by
      apply Finset.sum_congr rfl
      intro ω hω
      dsimp only
      rw [affine_profile_deficit_tail _ _ _ D (hD ω hω)]
      push_cast
      rfl
    _ = _ := by
      simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro j _
      apply Finset.sum_congr rfl
      intro ω _
      ac_rfl

/-- Critical exponent-one tails suffice at finite width. The hypothesis
and conclusion avoid division, and allow an unnormalized weighted pool. -/
theorem finite_weighted_affine_profile_critical_tail {Ω I : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (terms : Ω → Finset I)
    (rank : Ω → I → ℕ) (R : Ω → ℕ) (D : ℕ) (B : ℚ)
    (hD : ∀ ω ∈ pool, ∀ i ∈ terms ω, R ω - rank ω i ≤ D)
    (htail : ∀ j < D, (2 : ℚ) ^ (j + 1) *
      finiteWeightedCost pool w (fun ω =>
        (affineDeficitTail (terms ω) (rank ω) (R ω) (j + 1) : ℚ)) ≤ B) :
    2 * finiteWeightedCost pool w
        (fun ω => (affineRankProfile (terms ω) (rank ω) (R ω) : ℚ)) ≤
      2 * finiteWeightedCost pool w (fun ω => ((terms ω).card : ℚ)) + D * B := by
  rw [finite_weighted_affine_profile_tail pool w terms rank R D hD, mul_add,
    Finset.mul_sum]
  apply add_le_add_right
  calc
    _ ≤ ∑ _j ∈ Finset.range D, B := by
      apply Finset.sum_le_sum
      intro j hj
      simpa [pow_succ, mul_assoc, mul_left_comm, mul_comm] using
        htail j (Finset.mem_range.mp hj)
    _ = _ := by simp

/-- A finite set of visited occurrence labels includes its own node charge.
Repeated acquisitions use distinct labels even when the prefix is the same. -/
theorem visited_affine_profile_deficit_tail {V I : Type*}
    (visits : Finset V) (terms : V → Finset I) (rank : V → I → ℕ)
    (R : V → ℕ) (D : ℕ)
    (hD : ∀ v ∈ visits, ∀ i ∈ terms v, R v - rank v i ≤ D) :
    (∑ v ∈ visits, (1 + affineRankProfile (terms v) (rank v) (R v))) =
      visits.card + (∑ v ∈ visits, (terms v).card) +
      ∑ j ∈ Finset.range D, 2 ^ j *
        ∑ v ∈ visits, affineDeficitTail (terms v) (rank v) (R v) (j + 1) := by
  calc
    _ = ∑ v ∈ visits, (1 + (terms v).card +
        ∑ j ∈ Finset.range D, 2 ^ j *
          affineDeficitTail (terms v) (rank v) (R v) (j + 1)) := by
      apply Finset.sum_congr rfl
      intro v hv
      rw [affine_profile_deficit_tail _ _ _ D (hD v hv)]
      omega
    _ = _ := by
      simp only [Finset.sum_add_distrib]
      rw [Finset.sum_comm]
      simp [Finset.mul_sum]

/-- One histogram for each actual visited path, with seed-dependent
occurrence sets and term lists. Correlated visitation stays inside the sum. -/
theorem finite_weighted_visited_affine_profile_tail {Ω V I : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (visits : Ω → Finset V)
    (terms : Ω → V → Finset I) (rank : Ω → V → I → ℕ)
    (R : Ω → V → ℕ) (D : ℕ)
    (hD : ∀ ω ∈ pool, ∀ v ∈ visits ω, ∀ i ∈ terms ω v,
      R ω v - rank ω v i ≤ D) :
    finiteWeightedCost pool w (fun ω =>
      ((∑ v ∈ visits ω, (1 + affineRankProfile (terms ω v) (rank ω v) (R ω v))) : ℕ)) =
      finiteWeightedCost pool w (fun ω =>
        (((visits ω).card + ∑ v ∈ visits ω, (terms ω v).card : ℕ) : ℚ)) +
      ∑ j ∈ Finset.range D, (2 : ℚ) ^ j *
        finiteWeightedCost pool w (fun ω =>
          ((∑ v ∈ visits ω,
            affineDeficitTail (terms ω v) (rank ω v) (R ω v) (j + 1) : ℕ) : ℚ)) := by
  unfold finiteWeightedCost
  calc
    _ = ∑ ω ∈ pool, w ω *
        ((((visits ω).card + ∑ v ∈ visits ω, (terms ω v).card : ℕ) : ℚ) +
          ∑ j ∈ Finset.range D, (2 : ℚ) ^ j *
            ((∑ v ∈ visits ω,
              affineDeficitTail (terms ω v) (rank ω v) (R ω v) (j + 1) : ℕ) : ℚ)) := by
      apply Finset.sum_congr rfl
      intro ω hω
      dsimp only
      rw [visited_affine_profile_deficit_tail _ _ _ _ D (hD ω hω)]
      push_cast
      rfl
    _ = _ := by
      simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro j _
      apply Finset.sum_congr rfl
      intro ω _
      ac_rfl

/-- The whole-path critical tail pays occurrence count and all retained
terms once; it does not multiply a whole-path bound by a visit count again. -/
theorem finite_weighted_visited_affine_profile_critical_tail {Ω V I : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (visits : Ω → Finset V)
    (terms : Ω → V → Finset I) (rank : Ω → V → I → ℕ)
    (R : Ω → V → ℕ) (D : ℕ) (B : ℚ)
    (hD : ∀ ω ∈ pool, ∀ v ∈ visits ω, ∀ i ∈ terms ω v,
      R ω v - rank ω v i ≤ D)
    (htail : ∀ j < D, (2 : ℚ) ^ (j + 1) *
      finiteWeightedCost pool w (fun ω =>
        ((∑ v ∈ visits ω,
          affineDeficitTail (terms ω v) (rank ω v) (R ω v) (j + 1) : ℕ) : ℚ)) ≤ B) :
    2 * finiteWeightedCost pool w (fun ω =>
      ((∑ v ∈ visits ω, (1 + affineRankProfile (terms ω v) (rank ω v) (R ω v))) : ℕ)) ≤
      2 * finiteWeightedCost pool w (fun ω =>
        (((visits ω).card + ∑ v ∈ visits ω, (terms ω v).card : ℕ) : ℚ)) + D * B := by
  rw [finite_weighted_visited_affine_profile_tail pool w visits terms rank R D hD,
    mul_add, Finset.mul_sum]
  apply add_le_add_right
  calc
    _ ≤ ∑ _j ∈ Finset.range D, B := by
      apply Finset.sum_le_sum
      intro j hj
      simpa [pow_succ, mul_assoc, mul_left_comm, mul_comm] using
        htail j (Finset.mem_range.mp hj)
    _ = _ := by simp

#print axioms two_pow_eq_one_add_tail
#print axioms two_pow_eq_bounded_tail
#print axioms affine_profile_deficit_tail
#print axioms finite_weighted_affine_profile_tail
#print axioms finite_weighted_affine_profile_critical_tail
#print axioms visited_affine_profile_deficit_tail
#print axioms finite_weighted_visited_affine_profile_tail
#print axioms finite_weighted_visited_affine_profile_critical_tail

end SemiprimeDiscussion
