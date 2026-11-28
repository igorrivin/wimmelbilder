import Wimmelbilder.RankTwoAffineSplit

namespace SemiprimeDiscussion

/-! Three exact orientations of a supplied Boolean product plane.
    A nonzero difference distinguishes exactly two of their three first
    coordinates. These are local finite identities, not a probability,
    compiler-work, or arithmetic-acquisition theorem. -/

/-- Swapping the two supplied factors leaves the phase unchanged. -/
theorem rank_two_swapped_orientation (u v l : ZMod 2) :
    u * v + l = v * u + l := by
  rw [mul_comm u v]

/-- The sum coordinate provides the third orientation, with the affine
    correction u included in the remainder. -/
theorem rank_two_sum_orientation (u v l : ZMod 2) :
    u * v + l = (u + v) * u + (l + u) := by
  have h : ∀ u v l : ZMod 2,
      u * v + l = (u + v) * u + (l + u) := by decide
  exact h u v l

/-- The existing exact split applied with v as its first coordinate. -/
theorem rank_two_swapped_indicator_split (u v l : ZMod 2) :
    (if u * v + l = 0 then (1 : ℕ) else 0) =
      (if v = 0 ∧ l = 0 then (1 : ℕ) else 0) +
      (if v = 1 ∧ u + l = 0 then (1 : ℕ) else 0) := by
  rw [rank_two_swapped_orientation]
  exact rank_two_affine_indicator_split v u l

/-- The exact split in the sum coordinate. In its one branch the corrected
    remainder simplifies to l, while its zero branch retains l+u. -/
theorem rank_two_sum_indicator_split (u v l : ZMod 2) :
    (if u * v + l = 0 then (1 : ℕ) else 0) =
      (if u + v = 0 ∧ l + u = 0 then (1 : ℕ) else 0) +
      (if u + v = 1 ∧ l = 0 then (1 : ℕ) else 0) := by
  have hcancel : u + (l + u) = l := by
    have h : ∀ u l : ZMod 2, u + (l + u) = l := by decide
    exact h u l
  rw [rank_two_sum_orientation]
  simpa only [hcancel] using rank_two_affine_indicator_split (u + v) u (l + u)

/-- A nonzero plane difference has exactly two nonzero values among the
    coordinates u, v and u+v. The count is an exact natural number. -/
theorem rank_two_difference_distinguishes_two (du dv : ZMod 2)
    (hne : du ≠ 0 ∨ dv ≠ 0) :
    (if du = 1 then (1 : ℕ) else 0) +
      (if dv = 1 then (1 : ℕ) else 0) +
      (if du + dv = 1 then (1 : ℕ) else 0) = 2 := by
  have h : ∀ du dv : ZMod 2, (du ≠ 0 ∨ dv ≠ 0) →
      (if du = 1 then (1 : ℕ) else 0) +
        (if dv = 1 then (1 : ℕ) else 0) +
        (if du + dv = 1 then (1 : ℕ) else 0) = 2 := by decide
  exact h du dv hne

#print axioms rank_two_swapped_orientation
#print axioms rank_two_sum_orientation
#print axioms rank_two_swapped_indicator_split
#print axioms rank_two_sum_indicator_split
#print axioms rank_two_difference_distinguishes_two

end SemiprimeDiscussion
