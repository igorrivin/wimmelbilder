import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

def endpointTangent (N c x : ℚ) : ℚ := N * (2 * c - x) / c ^ 2

def endpointSecant (N a b x : ℚ) : ℚ := N * (a + b - x) / (a * b)

def endpointTangentCollar (N a b x y : ℚ) : Prop :=
  a ≤ x ∧ x ≤ b ∧ max (endpointTangent N a x) (endpointTangent N b x) ≤ y ∧
    y ≤ endpointSecant N a b x

theorem endpoint_tangent_product_defect (N c x : ℚ) (hc : c ≠ 0) :
    x * endpointTangent N c x - N = -N * ((x - c) / c) ^ 2 := by
  unfold endpointTangent
  field_simp
  ring

theorem endpoint_secant_product_defect (N a b x : ℚ) (ha : a ≠ 0) (hb : b ≠ 0) :
    x * endpointSecant N a b x - N = N * (x - a) * (b - x) / (a * b) := by
  unfold endpointSecant
  field_simp
  ring

private theorem tangent_difference (N c d x : ℚ) (hc : c ≠ 0) (hd : d ≠ 0) :
    endpointTangent N c x - endpointTangent N d x =
      N * (d - c) * (2 * c * d - x * (c + d)) / (c ^ 2 * d ^ 2) := by
  unfold endpointTangent
  field_simp
  ring

/-- Left of the earlier contact point, its tangent dominates the later tangent. -/
theorem endpoint_tangent_left (N c d x : ℚ) (hN : 0 ≤ N)
    (hc : 0 < c) (hcd : c ≤ d) (hx : x ≤ c) :
    endpointTangent N d x ≤ endpointTangent N c x := by
  have hd : 0 < d := hc.trans_le hcd
  have hxc := mul_le_mul_of_nonneg_right hx (le_of_lt (add_pos hc hd))
  have hcc := mul_le_mul_of_nonneg_left hcd (le_of_lt hc)
  have hh : 0 ≤ 2 * c * d - x * (c + d) := by nlinarith
  have hdiff := tangent_difference N c d x (ne_of_gt hc) (ne_of_gt hd)
  have hp : 0 ≤ N * (d - c) * (2 * c * d - x * (c + d)) / (c ^ 2 * d ^ 2) :=
    div_nonneg (mul_nonneg (mul_nonneg hN (sub_nonneg.mpr hcd)) hh)
      (mul_nonneg (sq_nonneg c) (sq_nonneg d))
  linarith

/-- Right of the later contact point, its tangent dominates the earlier tangent. -/
theorem endpoint_tangent_right (N c d x : ℚ) (hN : 0 ≤ N)
    (hc : 0 < c) (hcd : c ≤ d) (hx : d ≤ x) :
    endpointTangent N c x ≤ endpointTangent N d x := by
  have hd : 0 < d := hc.trans_le hcd
  have hxd := mul_le_mul_of_nonneg_right hx (le_of_lt (add_pos hc hd))
  have hdd := mul_le_mul_of_nonneg_left hcd (le_of_lt hd)
  have hh : 2 * c * d - x * (c + d) ≤ 0 := by nlinarith
  have hdiff := tangent_difference N c d x (ne_of_gt hc) (ne_of_gt hd)
  have hp : N * (d - c) * (2 * c * d - x * (c + d)) / (c ^ 2 * d ^ 2) ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hN (sub_nonneg.mpr hcd)) hh)
      (mul_nonneg (sq_nonneg c) (sq_nonneg d))
  linarith

theorem endpoint_secant_left_subdivision (N a m b x : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (ham : a < m) (hmb : m < b) (hx : a ≤ x) :
    endpointSecant N a m x ≤ endpointSecant N a b x := by
  have hm : 0 < m := ha.trans ham
  have hb : 0 < b := hm.trans hmb
  have he : endpointSecant N a b x - endpointSecant N a m x =
      N * (b - m) * (x - a) / (a * m * b) := by
    unfold endpointSecant
    field_simp
    ring
  have hh : 0 ≤ N * (b - m) * (x - a) / (a * m * b) :=
    div_nonneg (mul_nonneg (mul_nonneg hN (sub_nonneg.mpr (le_of_lt hmb)))
      (sub_nonneg.mpr hx)) (le_of_lt (mul_pos (mul_pos ha hm) hb))
  linarith

theorem endpoint_secant_right_subdivision (N a m b x : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (ham : a < m) (hmb : m < b) (hx : x ≤ b) :
    endpointSecant N m b x ≤ endpointSecant N a b x := by
  have hm : 0 < m := ha.trans ham
  have hb : 0 < b := hm.trans hmb
  have he : endpointSecant N a b x - endpointSecant N m b x =
      N * (m - a) * (b - x) / (a * m * b) := by
    unfold endpointSecant
    field_simp
    ring
  have hh : 0 ≤ N * (m - a) * (b - x) / (a * m * b) :=
    div_nonneg (mul_nonneg (mul_nonneg hN (sub_nonneg.mpr (le_of_lt ham)))
      (sub_nonneg.mpr hx)) (le_of_lt (mul_pos (mul_pos ha hm) hb))
  linarith

theorem endpoint_collar_left_subset (N a m b x y : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (ham : a < m) (hmb : m < b)
    (hchild : endpointTangentCollar N a m x y) :
    endpointTangentCollar N a b x y := by
  rcases hchild with ⟨hax, hxm, hlo, hhi⟩
  refine ⟨hax, hxm.trans (le_of_lt hmb), max_le ?_ ?_, ?_⟩
  · exact (le_max_left _ _).trans hlo
  · exact (endpoint_tangent_left N m b x hN (ha.trans ham) (le_of_lt hmb) hxm).trans
      ((le_max_right _ _).trans hlo)
  · exact hhi.trans (endpoint_secant_left_subdivision N a m b x hN ha ham hmb hax)

theorem endpoint_collar_right_subset (N a m b x y : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (ham : a < m) (hmb : m < b)
    (hchild : endpointTangentCollar N m b x y) :
    endpointTangentCollar N a b x y := by
  rcases hchild with ⟨hmx, hxb, hlo, hhi⟩
  refine ⟨(le_of_lt ham).trans hmx, hxb, max_le ?_ ?_, ?_⟩
  · exact (endpoint_tangent_right N a m x hN ha (le_of_lt ham) hmx).trans
      ((le_max_left _ _).trans hlo)
  · exact (le_max_right _ _).trans hlo
  · exact hhi.trans (endpoint_secant_right_subdivision N a m b x hN ha ham hmb hxb)

/-- Every exact product point in the source interval is retained by both boundaries. -/
theorem endpoint_collar_contains_product (N a b x y : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (hax : a ≤ x) (hxb : x ≤ b) (hprod : x * y = N) :
    endpointTangentCollar N a b x y := by
  have hx : 0 < x := ha.trans_le hax
  have hb : 0 < b := hx.trans_le hxb
  have hlo : ∀ c : ℚ, 0 < c → endpointTangent N c x ≤ y := by
    intro c hc
    apply (mul_le_mul_iff_right₀ hx).mp
    have he := endpoint_tangent_product_defect N c x (ne_of_gt hc)
    have hh : -N * ((x - c) / c) ^ 2 ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hN) (sq_nonneg _)
    linarith
  refine ⟨hax, hxb, max_le (hlo a ha) (hlo b hb), ?_⟩
  apply (mul_le_mul_iff_right₀ hx).mp
  have he := endpoint_secant_product_defect N a b x (ne_of_gt ha) (ne_of_gt hb)
  have hh : 0 ≤ N * (x - a) * (b - x) / (a * b) :=
    div_nonneg (mul_nonneg (mul_nonneg hN (sub_nonneg.mpr hax)) (sub_nonneg.mpr hxb))
      (le_of_lt (mul_pos ha hb))
  linarith

private theorem collar_lower_defect (N a b x y : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (hcollar : endpointTangentCollar N a b x y) :
    -(N * (b - a) ^ 2 / (a + b) ^ 2) ≤ x * y - N := by
  rcases hcollar with ⟨hax, hxb, hlo, _hhi⟩
  have hx : 0 < x := ha.trans_le hax
  have hb : 0 < b := hx.trans_le hxb
  have hs : 0 < a + b := add_pos ha hb
  have hw : 0 ≤ (b - a) / (a + b) :=
    div_nonneg (sub_nonneg.mpr (hax.trans hxb)) (le_of_lt hs)
  have hscale : -(N * (b - a) ^ 2 / (a + b) ^ 2) = -N * ((b - a) / (a + b)) ^ 2 := by
    rw [div_pow]
    ring
  rw [hscale]
  by_cases hmid : x * (a + b) ≤ 2 * a * b
  · have hr : (x - a) / a ≤ (b - a) / (a + b) :=
      (div_le_div_iff₀ ha hs).mpr (by nlinarith)
    have hsq := (sq_le_sq₀ (div_nonneg (sub_nonneg.mpr hax) (le_of_lt ha)) hw).mpr hr
    have hneg := mul_le_mul_of_nonpos_left hsq (neg_nonpos.mpr hN)
    have hy := mul_le_mul_of_nonneg_left ((le_max_left _ _).trans hlo) (le_of_lt hx)
    have he := endpoint_tangent_product_defect N a x (ne_of_gt ha)
    linarith
  · have hr : (b - x) / b ≤ (b - a) / (a + b) :=
      (div_le_div_iff₀ hb hs).mpr (by nlinarith)
    have hsq := (sq_le_sq₀ (div_nonneg (sub_nonneg.mpr hxb) (le_of_lt hb)) hw).mpr hr
    have hneg := mul_le_mul_of_nonpos_left hsq (neg_nonpos.mpr hN)
    have hy := mul_le_mul_of_nonneg_left ((le_max_right _ _).trans hlo) (le_of_lt hx)
    have he := endpoint_tangent_product_defect N b x (ne_of_gt hb)
    have heq : ((x - b) / b) ^ 2 = ((b - x) / b) ^ 2 := by ring
    rw [heq] at he
    linarith

/-- The actual two-boundary collar has a uniform product-defect width. -/
theorem endpoint_collar_defect_bound (N a b x y : ℚ) (hN : 0 ≤ N)
    (ha : 0 < a) (hcollar : endpointTangentCollar N a b x y) :
    |x * y - N| ≤ N * (b - a) ^ 2 / (4 * a * b) := by
  have hax := hcollar.1
  have hxb := hcollar.2.1
  have hx : 0 < x := ha.trans_le hax
  have hb : 0 < b := hx.trans_le hxb
  have hab : 0 < a * b := mul_pos ha hb
  have hfour : 0 < 4 * a * b := by positivity
  apply abs_le.mpr
  constructor
  · have hden : 4 * a * b ≤ (a + b) ^ 2 := by nlinarith [sq_nonneg (a - b)]
    have hwidth := div_le_div_of_nonneg_left (mul_nonneg hN (sq_nonneg (b - a))) hfour hden
    exact (neg_le_neg hwidth).trans (collar_lower_defect N a b x y hN ha hcollar)
  · have hquad : (x - a) * (b - x) ≤ (b - a) ^ 2 / 4 := by
      nlinarith [sq_nonneg (2 * x - a - b)]
    have hnum := mul_le_mul_of_nonneg_left hquad hN
    have hquot := div_le_div_of_nonneg_right hnum (le_of_lt hab)
    have heq : N * ((b - a) ^ 2 / 4) / (a * b) =
        N * (b - a) ^ 2 / (4 * a * b) := by ring
    rw [heq] at hquot
    have hy := mul_le_mul_of_nonneg_left hcollar.2.2.2 (le_of_lt hx)
    have he := endpoint_secant_product_defect N a b x (ne_of_gt ha) (ne_of_gt hb)
    have hnumEq : N * ((x - a) * (b - x)) = N * (x - a) * (b - x) := by ring
    rw [hnumEq] at hquot
    linarith

#print axioms endpoint_tangent_product_defect
#print axioms endpoint_secant_product_defect
#print axioms endpoint_tangent_left
#print axioms endpoint_tangent_right
#print axioms endpoint_secant_left_subdivision
#print axioms endpoint_secant_right_subdivision
#print axioms endpoint_collar_left_subset
#print axioms endpoint_collar_right_subset
#print axioms endpoint_collar_contains_product
#print axioms endpoint_collar_defect_bound

end SemiprimeDiscussion
