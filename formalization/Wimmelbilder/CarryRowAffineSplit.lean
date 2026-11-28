import Wimmelbilder.RankTwoAffineSplit
import Wimmelbilder.QuadraticParitySource

namespace SemiprimeDiscussion

/-! Four-piece sources from a supplied two-slice product decomposition.
    The decomposition of q is an explicit hypothesis, not a theorem about
    arbitrary cubic polynomials. If the supplied expressions are affine,
    each displayed piece is an affine system. The identities are pointwise
    and therefore remain valid after any supplied assignment substitution.
    No decomposition acquisition or compiler cost is formalized here. -/

/-- Two selector slices, each with a supplied product-plus-affine form,
    give four disjoint pieces counted exactly in the natural numbers. -/
theorem carry_row_affine_indicator_split
    (L u0 v0 ell0 u1 v1 ell1 q : ZMod 2)
    (hq : q = (1 + L) * (u0 * v0 + ell0) + L * (u1 * v1 + ell1)) :
    (if q = 0 then (1 : ℕ) else 0) =
      (if L = 0 ∧ u0 = 0 ∧ ell0 = 0 then (1 : ℕ) else 0) +
      (if L = 0 ∧ u0 = 1 ∧ v0 + ell0 = 0 then (1 : ℕ) else 0) +
      (if L = 1 ∧ u1 = 0 ∧ ell1 = 0 then (1 : ℕ) else 0) +
      (if L = 1 ∧ u1 = 1 ∧ v1 + ell1 = 0 then (1 : ℕ) else 0) := by
  have hbit : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  have htwo : (1 : ZMod 2) + 1 = 0 := by decide
  rcases hbit L with hL | hL
  · have hq0 : q = u0 * v0 + ell0 := by simpa [hL] using hq
    simpa [hq0, hL] using rank_two_affine_indicator_split u0 v0 ell0
  · have hq1 : q = u1 * v1 + ell1 := by simpa [hL, htwo] using hq
    simpa [hq1, hL] using rank_two_affine_indicator_split u1 v1 ell1

/-- The selector and the selected product factor identify at most one
    branch label. Adding the remaining affine equation cannot introduce
    an intersection between distinct labels among (0,0),(0,1),(1,0),(1,1). -/
theorem carry_row_branch_labels_unique
    (L u0 u1 s0 t0 s1 t1 : ZMod 2)
    (h0 : L = s0 ∧ (if s0 = 0 then u0 else u1) = t0)
    (h1 : L = s1 ∧ (if s1 = 0 then u0 else u1) = t1) :
    (s0, t0) = (s1, t1) := by
  have hs : s0 = s1 := h0.1.symm.trans h1.1
  apply Prod.ext hs
  have ht := h0.2
  rw [hs] at ht
  exact ht.symm.trans h1.2

/-- In particular, different natural-count branch labels are disjoint. -/
theorem carry_row_different_branches_disjoint
    (L u0 u1 s0 t0 s1 t1 : ZMod 2) (hne : (s0, t0) ≠ (s1, t1)) :
    ¬ ((L = s0 ∧ (if s0 = 0 then u0 else u1) = t0) ∧
      (L = s1 ∧ (if s1 = 0 then u0 else u1) = t1)) := by
  rintro ⟨h0, h1⟩
  exact hne (carry_row_branch_labels_unique L u0 u1 s0 t0 s1 t1 h0 h1)

/-- The parity source has two possibly overlapping pieces per selector
    slice. It is an equality in F₂, not a natural-count identity. -/
theorem carry_row_parity_overlapping_split
    (L u0 v0 ell0 u1 v1 ell1 q : ZMod 2)
    (hq : q = (1 + L) * (u0 * v0 + ell0) + L * (u1 * v1 + ell1)) :
    (if q = 0 then (1 : ZMod 2) else 0) =
      (if L = 0 ∧ ell0 = 0 then (1 : ZMod 2) else 0) +
      (if L = 0 ∧ u0 = 1 ∧ v0 = 1 then (1 : ZMod 2) else 0) +
      (if L = 1 ∧ ell1 = 0 then (1 : ZMod 2) else 0) +
      (if L = 1 ∧ u1 = 1 ∧ v1 = 1 then (1 : ZMod 2) else 0) := by
  have hbit : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  have htwo : (1 : ZMod 2) + 1 = 0 := by decide
  rcases hbit L with hL | hL
  · have hq0 : q = u0 * v0 + ell0 := by simpa [hL] using hq
    simpa [hq0, hL] using quadratic_parity_overlapping_source u0 v0 ell0
  · have hq1 : q = u1 * v1 + ell1 := by simpa [hL, htwo] using hq
    simpa [hq1, hL] using quadratic_parity_overlapping_source u1 v1 ell1

#print axioms carry_row_affine_indicator_split
#print axioms carry_row_branch_labels_unique
#print axioms carry_row_different_branches_disjoint
#print axioms carry_row_parity_overlapping_split

end SemiprimeDiscussion
