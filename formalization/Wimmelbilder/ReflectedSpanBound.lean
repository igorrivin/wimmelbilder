import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The integer geometric core for reflected product spans.  Exclusion
of an odd residue class is not formalized here: its two resulting width
bounds are supplied.  Endpoint ordering, oddness and the whole sparse
readout theorem remain ordinary applications of these identities. -/

/-- The widths of a product rectangle and its reflected rectangle sum
to H times the sum of the two axis diameters.  No ordering assumptions
are needed for this polynomial identity over ℤ. -/
theorem reflected_product_span_width_sum
    (H a₀ a₁ b₀ b₁ : ℤ) :
    (a₁ * b₁ - a₀ * b₀) +
        ((H - a₀) * (H - b₀) - (H - a₁) * (H - b₁)) =
      H * ((a₁ - a₀) + (b₁ - b₀)) := by
  ring

/-- Supplied exclusions and the even-diameter identity force the sum of
the half-diameters to be at most one.  Individual nonnegativity is not
needed for this inequality, but is used in the geometric corollary below. -/
theorem reflected_span_half_diameter_bound
    (H W W' dA dB : ℤ) (hH : 0 < H)
    (hSum : W + W' = 2 * H * (dA + dB))
    (hW : W ≤ 2 * H - 4) (hW' : W' ≤ 2 * H - 4) :
    dA + dB ≤ 1 := by
  by_contra hNot
  have hD : 0 ≤ dA + dB - 2 := by omega
  have hProduct := mul_nonneg (le_of_lt hH) hD
  nlinarith [hProduct]

/-- With nonnegative integral half-diameters, only three possibilities
remain: two singletons or a singleton paired with one two-step axis.
The total actual diameter is at most two. -/
theorem reflected_span_small_rectangle
    (H a₀ a₁ b₀ b₁ dA dB : ℤ) (hH : 0 < H)
    (hA : a₁ - a₀ = 2 * dA) (hB : b₁ - b₀ = 2 * dB)
    (hANonnegative : 0 ≤ dA) (hBNonnegative : 0 ≤ dB)
    (hW : a₁ * b₁ - a₀ * b₀ ≤ 2 * H - 4)
    (hW' : (H - a₀) * (H - b₀) - (H - a₁) * (H - b₁) ≤ 2 * H - 4) :
    dA + dB ≤ 1 ∧
      ((dA = 0 ∧ dB = 0) ∨ (dA = 0 ∧ dB = 1) ∨ (dA = 1 ∧ dB = 0)) ∧
      (a₁ - a₀) + (b₁ - b₀) ≤ 2 := by
  have hSum : (a₁ * b₁ - a₀ * b₀) +
      ((H - a₀) * (H - b₀) - (H - a₁) * (H - b₁)) =
        2 * H * (dA + dB) := by
    rw [reflected_product_span_width_sum, hA, hB]
    ring
  have hBound := reflected_span_half_diameter_bound H
    (a₁ * b₁ - a₀ * b₀)
    ((H - a₀) * (H - b₀) - (H - a₁) * (H - b₁)) dA dB hH hSum hW hW'
  refine ⟨hBound, ?_, ?_⟩
  · omega
  · omega

#print axioms reflected_product_span_width_sum
#print axioms reflected_span_half_diameter_bound
#print axioms reflected_span_small_rectangle

end SemiprimeDiscussion
