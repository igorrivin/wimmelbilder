import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false

open scoped BigOperators

/-! Exact parity moments of supplied affine lines and planes. The sums
    count all parameter values, including their multiplicities when the
    directions are dependent. No acquisition of affine supports, choice
    of a basis, or implementation-cost theorem is asserted here. -/

/-- Both the two-point line total and four-point plane total
    vanish in parity. -/
theorem affine_small_total_parities :
    (∑ _t : ZMod 2, (1 : ZMod 2)) = 0 ∧
      (∑ _s : ZMod 2, ∑ _t : ZMod 2, (1 : ZMod 2)) = 0 := by
  decide

/-- Coordinatewise, the first moment of v+t*u is its direction u. -/
theorem affine_line_first_moment (v u : ZMod 2) :
    (∑ t : ZMod 2, (v + t * u)) = u := by
  revert v u
  decide

/-- Coordinate j of the mixed row selected by h on an affine line. -/
theorem affine_line_second_row (vh uh vj uj : ZMod 2) :
    (∑ t : ZMod 2, (vh + t * uh) * (vj + t * uj)) =
      uh * vj + (vh + uh) * uj := by
  have h : ∀ vh uh vj uj : ZMod 2,
      (∑ t : ZMod 2, (vh + t * uh) * (vj + t * uj)) =
        uh * vj + (vh + uh) * uj := by decide
  exact h vh uh vj uj

/-- Every first coordinate moment of v+s*u+t*w is zero. -/
theorem affine_plane_first_moment (v u w : ZMod 2) :
    (∑ s : ZMod 2, ∑ t : ZMod 2, (v + s * u + t * w)) = 0 := by
  revert v u w
  decide

/-- A plane's selected mixed row depends only on its two directions,
    with formula u_h*w+w_h*u; the offset cancels exactly. -/
theorem affine_plane_second_row (vh uh wh vj uj wj : ZMod 2) :
    (∑ s : ZMod 2, ∑ t : ZMod 2,
      (vh + s * uh + t * wh) * (vj + s * uj + t * wj)) =
      uh * wj + wh * uj := by
  have h : ∀ vh uh wh vj uj wj : ZMod 2,
      (∑ s : ZMod 2, ∑ t : ZMod 2,
        (vh + s * uh + t * wh) * (vj + s * uj + t * wj)) =
        uh * wj + wh * uj := by decide
  exact h vh uh wh vj uj wj

#print axioms affine_small_total_parities
#print axioms affine_line_first_moment
#print axioms affine_line_second_row
#print axioms affine_plane_first_moment
#print axioms affine_plane_second_row

end SemiprimeDiscussion
