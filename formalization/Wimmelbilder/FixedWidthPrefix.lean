import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual upper-child, cofactor and modular uniqueness identities.
    The complete adaptive query schedule, its semiprime promise and the
    acquisition cost of a parity answer remain ordinary constructions. -/

/-- The queried upper half always has endpoint ratio strictly below two,
even when its parent interval does not. -/
theorem upper_child_ratio (ell r : ℕ) :
    r < 2 * ((ell + r) / 2 + 1) := by
  omega

/-- Every positive product in the ratio-two cofactor box lies below 2N. -/
theorem ratio_two_product_lt (N ell r a b : ℕ)
    (har : a ≤ r) (hratio : r < 2 * ell) (hb : 0 < b)
    (hwindow : ell * b ≤ N) : a * b < 2 * N := by
  have hfirst : a * b ≤ r * b := Nat.mul_le_mul_right b har
  have hstrict : r * b < (2 * ell) * b := Nat.mul_lt_mul_of_pos_right hratio hb
  have hlast : 2 * (ell * b) ≤ 2 * N := Nat.mul_le_mul_left 2 hwindow
  have hstrict' : r * b < 2 * (ell * b) := by
    simpa only [Nat.mul_assoc] using hstrict
  exact lt_of_le_of_lt hfirst (lt_of_lt_of_le hstrict' hlast)

/-- There is only one representative congruent to N between zero and
N+M when N<M. Products need not be less than M. -/
theorem positive_nonwrap_unique (N M x : ℕ)
    (hNM : N < M) (hx : 0 < x) (hupper : x < N + M)
    (hmod : x % M = N % M) : x = N := by
  by_cases hsmall : x < M
  · simpa only [Nat.mod_eq_of_lt hsmall, Nat.mod_eq_of_lt hNM] using hmod
  · have hM : M ≤ x := by omega
    have hsub : x - M < M := by omega
    rw [Nat.mod_eq_sub_mod hM, Nat.mod_eq_of_lt hsub,
      Nat.mod_eq_of_lt hNM] at hmod
    omega

/-- Exact multiplication supplies both cofactor product inequalities. -/
theorem factor_cofactor_product_bounds (N ell r a b : ℕ)
    (hella : ell ≤ a) (har : a ≤ r) (hfactor : a * b = N) :
    N ≤ r * b ∧ ell * b ≤ N := by
  constructor
  · rw [← hfactor]
    exact Nat.mul_le_mul_right b har
  · rw [← hfactor]
    exact Nat.mul_le_mul_right b hella

/-- The explicit natural ceiling/floor cofactor window is forced by an
actual factor pair; no count-preservation premise is assumed. -/
theorem factor_cofactor_quotient_bounds (N ell r a b : ℕ)
    (hell : 0 < ell) (hella : ell ≤ a) (har : a ≤ r)
    (hfactor : a * b = N) :
    (N + r - 1) / r ≤ b ∧ b ≤ N / ell := by
  have hr : 0 < r := by omega
  have bounds := factor_cofactor_product_bounds N ell r a b hella har hfactor
  constructor
  · apply (Nat.div_le_iff_le_mul hr).2
    have hbr : N ≤ b * r := by simpa only [Nat.mul_comm] using bounds.1
    omega
  · apply (Nat.le_div_iff_mul_le hell).2
    simpa only [Nat.mul_comm] using bounds.2

/-- A modular point in the upper-bounded ratio-two box is an actual
integer factor pair at every modulus M>N. -/
theorem ratio_two_box_mod_implies_factor (N M ell r a b : ℕ)
    (hNM : N < M) (hell : 0 < ell) (hella : ell ≤ a) (har : a ≤ r)
    (hratio : r < 2 * ell) (hb : 0 < b) (hupper : b ≤ N / ell)
    (hmod : (a * b) % M = N % M) : a * b = N := by
  have hwindow : ell * b ≤ N := by
    have h := (Nat.le_div_iff_mul_le hell).1 hupper
    simpa only [Nat.mul_comm] using h
  have hproduct := ratio_two_product_lt N ell r a b har hratio hb hwindow
  have hpos : 0 < a * b := Nat.mul_pos (lt_of_lt_of_le hell hella) hb
  apply positive_nonwrap_unique N M (a * b) hNM hpos _ hmod
  omega

/-- The whole tightened modular predicate is equivalent to exact
multiplication, with the displayed actual floor and ceiling endpoints. -/
theorem ratio_two_box_mod_iff_factor (N M ell r a b : ℕ)
    (hNM : N < M) (hell : 0 < ell) (hella : ell ≤ a) (har : a ≤ r)
    (hratio : r < 2 * ell) (hb : 0 < b) :
    ((N + r - 1) / r ≤ b ∧ b ≤ N / ell ∧
      (a * b) % M = N % M) ↔ a * b = N := by
  constructor
  · rintro ⟨_, hupper, hmod⟩
    exact ratio_two_box_mod_implies_factor N M ell r a b
      hNM hell hella har hratio hb hupper hmod
  · intro hfactor
    have bounds := factor_cofactor_quotient_bounds N ell r a b hell hella har hfactor
    exact ⟨bounds.1, bounds.2, by rw [hfactor]⟩

#print axioms upper_child_ratio
#print axioms ratio_two_product_lt
#print axioms positive_nonwrap_unique
#print axioms factor_cofactor_product_bounds
#print axioms factor_cofactor_quotient_bounds
#print axioms ratio_two_box_mod_implies_factor
#print axioms ratio_two_box_mod_iff_factor

end SemiprimeDiscussion
