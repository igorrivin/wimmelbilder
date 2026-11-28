import Wimmelbilder.AffineParityStep

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Cancellation of moments on a supplied three-free-bit chart. Any affine
    support with dimension greater than two admits such a chart, with its
    remaining parameters carried by the arbitrary rest index below. The
    construction/bijection of that chart and its dimension are not proved
    here. These are final-message identities, not permission to discard a
    term before additional factors or requested pins have been included. -/

/-- A supplied affine Boolean function of three designated free bits. -/
def affineThreeBits (constant a b c u v w : ZMod 2) : ZMod 2 :=
  constant + a * u + b * v + c * w

/-- A summand that ignores one free bit cancels, even with an arbitrary
    dependence on the rest index and the other two designated bits. -/
theorem affine_moment_unused_bit
    {R : Type*} (rest : Finset R) (f : R → ZMod 2 → ZMod 2 → ZMod 2) :
    (∑ r ∈ rest, ∑ u : ZMod 2, ∑ v : ZMod 2, ∑ _w : ZMod 2,
      f r u v) = 0 := by
  simp only [affine_parity_unforced_cancellation, Finset.sum_const_zero]

/-- The total parity of the three-free-bit cube is zero. -/
theorem affine_three_total_zero :
    (∑ _u : ZMod 2, ∑ _v : ZMod 2, ∑ _w : ZMod 2, (1 : ZMod 2)) = 0 := by
  decide

/-- Every supplied affine first moment vanishes over three free bits. -/
theorem affine_three_first_zero (constant a b c : ZMod 2) :
    (∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
      affineThreeBits constant a b c u v w) = 0 := by
  have h : ∀ constant a b c : ZMod 2,
      (∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
        affineThreeBits constant a b c u v w) = 0 := by decide
  exact h constant a b c

/-- Every supplied product of two affine bits has zero parity over three
    free bits, even when both affine bits depend on all three coordinates. -/
theorem affine_three_second_zero
    (constant0 a0 b0 c0 constant1 a1 b1 c1 : ZMod 2) :
    (∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
      affineThreeBits constant0 a0 b0 c0 u v w *
      affineThreeBits constant1 a1 b1 c1 u v w) = 0 := by
  have h : ∀ constant0 a0 b0 c0 constant1 a1 b1 c1 : ZMod 2,
      (∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
        affineThreeBits constant0 a0 b0 c0 u v w *
        affineThreeBits constant1 a1 b1 c1 u v w) = 0 := by decide
  exact h constant0 a0 b0 c0 constant1 a1 b1 c1

/-- Summing over any remaining parameters preserves the cancellation of
    all first moments. Coefficients may depend on those parameters. -/
theorem affine_chart_first_zero {R : Type*} (rest : Finset R)
    (constant a b c : R → ZMod 2) :
    (∑ r ∈ rest, ∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
      affineThreeBits (constant r) (a r) (b r) (c r) u v w) = 0 := by
  simp only [affine_three_first_zero, Finset.sum_const_zero]

/-- The same chart gives every second moment, with independently supplied
    affine observables, including the diagonal case. -/
theorem affine_chart_second_zero {R : Type*} (rest : Finset R)
    (constant0 a0 b0 c0 constant1 a1 b1 c1 : R → ZMod 2) :
    (∑ r ∈ rest, ∑ u : ZMod 2, ∑ v : ZMod 2, ∑ w : ZMod 2,
      affineThreeBits (constant0 r) (a0 r) (b0 r) (c0 r) u v w *
      affineThreeBits (constant1 r) (a1 r) (b1 r) (c1 r) u v w) = 0 := by
  simp only [affine_three_second_zero, Finset.sum_const_zero]

#print axioms affine_moment_unused_bit
#print axioms affine_three_total_zero
#print axioms affine_three_first_zero
#print axioms affine_three_second_zero
#print axioms affine_chart_first_zero
#print axioms affine_chart_second_zero

end SemiprimeDiscussion
