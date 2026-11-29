import Wimmelbilder.Collars.EndpointTangentCollars

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- The actual line and product equations yield the candidate quadratic,
including all degenerate coefficient cases. -/
theorem collar_line_product_quadratic {R : Type*} [CommRing R]
    (A B C P Q N : R) (hline : A * P + B * Q = C) (hprod : P * Q = N) :
    A * P ^ 2 - C * P + B * N = 0 := by
  calc
    A * P ^ 2 - C * P + B * N =
        P * (A * P + B * Q - C) + B * (N - P * Q) := by ring
    _ = 0 := by rw [hline, hprod]; ring

/-- Every product point on the line supplies an actual square discriminant. -/
theorem collar_line_product_discriminant {R : Type*} [CommRing R]
    (A B C P Q N : R) (hline : A * P + B * Q = C) (hprod : P * Q = N) :
    (2 * A * P - C) ^ 2 = C ^ 2 - 4 * A * B * N := by
  have hquad := collar_line_product_quadratic A B C P Q N hline hprod
  calc
    (2 * A * P - C) ^ 2 =
        C ^ 2 - 4 * A * B * N + 4 * A * (A * P ^ 2 - C * P + B * N) := by ring
    _ = C ^ 2 - 4 * A * B * N := by rw [hquad]; ring

/-- With a nonzero Q coefficient, the quadratic is also sufficient on the
given line. No such converse is asserted for B=0. -/
theorem collar_line_product_iff_quadratic {R : Type*} [CommRing R] [NoZeroDivisors R]
    (A B C P Q N : R) (hB : B ≠ 0) (hline : A * P + B * Q = C) :
    P * Q = N ↔ A * P ^ 2 - C * P + B * N = 0 := by
  constructor
  · exact collar_line_product_quadratic A B C P Q N hline
  · intro hquad
    have he : A * P ^ 2 - C * P + B * N = B * (N - P * Q) := by
      calc
        A * P ^ 2 - C * P + B * N =
            P * (A * P + B * Q - C) + B * (N - P * Q) := by ring
        _ = B * (N - P * Q) := by rw [hline]; ring
    have hz : B * (N - P * Q) = 0 := he.symm.trans hquad
    exact (sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hB)).symm

def collarContact (N a : ℚ) : ℚ × ℚ := (a, N / a)

def collarTangentIntersection (N a b : ℚ) : ℚ × ℚ :=
  (2 * a * b / (a + b), 2 * N / (a + b))

def collarSignedDoubleArea (u v w : ℚ × ℚ) : ℚ :=
  (v.1 - u.1) * (w.2 - u.2) - (v.2 - u.2) * (w.1 - u.1)

/-- The contact and tangent-intersection coordinates satisfy the actual
boundary equations defining the endpoint collar. -/
theorem collar_triangle_boundary_values (N a b : ℚ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hs : a + b ≠ 0) :
    endpointTangent N a a = (collarContact N a).2 ∧
    endpointTangent N b b = (collarContact N b).2 ∧
    endpointSecant N a b a = (collarContact N a).2 ∧
    endpointSecant N a b b = (collarContact N b).2 ∧
    endpointTangent N a (collarTangentIntersection N a b).1 =
      (collarTangentIntersection N a b).2 ∧
    endpointTangent N b (collarTangentIntersection N a b).1 =
      (collarTangentIntersection N a b).2 := by
  unfold endpointTangent endpointSecant collarContact collarTangentIntersection
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> field_simp <;> ring

/-- With vertices ordered contact-a, intersection, contact-b, the signed
double area is this exact rational expression. -/
theorem collar_triangle_signed_double_area (N a b : ℚ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hs : a + b ≠ 0) :
    collarSignedDoubleArea (collarContact N a) (collarTangentIntersection N a b)
      (collarContact N b) = N * (b - a) ^ 3 / (a * b * (a + b)) := by
  unfold collarSignedDoubleArea collarContact collarTangentIntersection
  field_simp
  ring

/-- Positive endpoints put the tangent intersection inside the source interval;
the two contact vertices are retained exact product points. -/
theorem collar_triangle_vertex_geometry (N a b : ℚ)
    (hN : 0 ≤ N) (ha : 0 < a) (hab : a ≤ b) :
    a ≤ (collarTangentIntersection N a b).1 ∧
    (collarTangentIntersection N a b).1 ≤ b ∧
    endpointTangentCollar N a b (collarContact N a).1 (collarContact N a).2 ∧
    endpointTangentCollar N a b (collarContact N b).1 (collarContact N b).2 := by
  have hb : 0 < b := ha.trans_le hab
  have hs : 0 < a + b := add_pos ha hb
  have hmulA := mul_le_mul_of_nonneg_left hab (le_of_lt ha)
  have hmulB := mul_le_mul_of_nonneg_left hab (le_of_lt hb)
  refine ⟨?_, ?_, ?_, ?_⟩
  · change a ≤ 2 * a * b / (a + b)
    exact (le_div_iff₀ hs).mpr (by nlinarith)
  · change 2 * a * b / (a + b) ≤ b
    exact (div_le_iff₀ hs).mpr (by nlinarith)
  · apply endpoint_collar_contains_product N a b a (N / a) hN ha le_rfl hab
    field_simp
  · apply endpoint_collar_contains_product N a b b (N / b) hN ha hab le_rfl
    field_simp

/-- The ordinary triangle area (absolute signed double area divided by two)
has the stated nonnegative rational value. -/
theorem collar_triangle_area (N a b : ℚ)
    (hN : 0 ≤ N) (ha : 0 < a) (hab : a ≤ b) :
    |collarSignedDoubleArea (collarContact N a) (collarTangentIntersection N a b)
      (collarContact N b)| / 2 = N * (b - a) ^ 3 / (2 * a * b * (a + b)) := by
  have hb : 0 < b := ha.trans_le hab
  have hs : 0 < a + b := add_pos ha hb
  rw [collar_triangle_signed_double_area N a b (ne_of_gt ha) (ne_of_gt hb) (ne_of_gt hs)]
  have hn : 0 ≤ N * (b - a) ^ 3 / (a * b * (a + b)) :=
    div_nonneg (mul_nonneg hN (pow_nonneg (sub_nonneg.mpr hab) 3))
      (le_of_lt (mul_pos (mul_pos ha hb) hs))
  rw [abs_of_nonneg hn]
  field_simp

#print axioms collar_line_product_quadratic
#print axioms collar_line_product_discriminant
#print axioms collar_line_product_iff_quadratic
#print axioms collar_triangle_boundary_values
#print axioms collar_triangle_signed_double_area
#print axioms collar_triangle_vertex_geometry
#print axioms collar_triangle_area

end SemiprimeDiscussion
