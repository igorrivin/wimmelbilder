import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite arithmetic for the square-root-sized coordinate schedule in the
one-point planted source. Analytic supply, expected work and any composition
into a complete factorer are separate ordinary mathematical obligations. -/

/-- The literal endpoint constants, including the margin for raw values.
These are rational identities and inequalities, not asymptotic estimates. -/
theorem planted_point_parameter_margins :
    (1801600 : ℕ) = 4 * 4504 * 100 ∧
    (1801600 : ℚ) / (2 * 4504 * 100) = 2 ∧
    (8 : ℚ) / 1801600 < 1 ∧
    (12 : ℚ) / 1801600 + 3 / 4504 = 303 / 450400 ∧
    (303 : ℚ) / 450400 < 1 / 1471 := by
  norm_num

/-- The source's literal ceiling and maximum collapse to the bottom cutoff
under an acquired two-to-one exponent bound. The strict lower guard also
proves that this is a decreasing, single-level cutoff. -/
theorem planted_point_single_cutoff (d m old : ℕ)
    (hlower : 100 * (d * m) < old)
    (hupper : old ≤ 2 * (100 * (d * m))) :
    max (100 * (d * m)) ((old + 2 * (d * m) + 4096) / 4097) =
        100 * (d * m) ∧
      100 * (d * m) < old := by
  have hceil : (old + 2 * (d * m) + 4096) / 4097 ≤ 100 * (d * m) := by
    omega
  exact ⟨max_eq_left hceil, hlower⟩

/-- The actual floor quotient has square-root size once the degree guard
has been acquired. No bound on that quotient is supplied as a premise. -/
theorem planted_point_coordinate_square_bound (n d K m : ℕ)
    (hd : 0 < d) (hdegree : n ≤ K * d ^ 2 * m) :
    (n / d) ^ 2 ≤ K * n * m := by
  have hfloor : (n / d) * d ≤ n := Nat.div_mul_le_self n d
  have hsquare : ((n / d) * d) ^ 2 ≤ n ^ 2 :=
    Nat.pow_le_pow_left hfloor 2
  have hlarge : n * n ≤ (K * d ^ 2 * m) * n :=
    Nat.mul_le_mul_right n hdegree
  have hscaled : (n / d) ^ 2 * d ^ 2 ≤ (K * n * m) * d ^ 2 := by
    calc
      (n / d) ^ 2 * d ^ 2 = ((n / d) * d) ^ 2 := by ring
      _ ≤ n ^ 2 := hsquare
      _ = n * n := by ring
      _ ≤ (K * d ^ 2 * m) * n := hlarge
      _ = (K * n * m) * d ^ 2 := by ring
  exact Nat.le_of_mul_le_mul_right hscaled (Nat.pow_pos hd)

/-- A formal scalar iteration only: this definition does not assert that
the planted source can be substituted for a complete factorer. -/
def plantedPointHalfExponent (alpha : ℚ) : ℕ → ℚ
  | 0 => alpha
  | j + 1 => plantedPointHalfExponent alpha j / 2

/-- Iterating the literal halving recurrence divides by the corresponding
power of two. Source composition and its cost are not premises or claims. -/
theorem planted_point_half_exponent (alpha : ℚ) (j : ℕ) :
    plantedPointHalfExponent alpha j = alpha / (2 : ℚ) ^ j := by
  induction j with
  | zero => simp [plantedPointHalfExponent]
  | succ j ih =>
      simp only [plantedPointHalfExponent, ih, div_div, pow_succ]

#print axioms planted_point_parameter_margins
#print axioms planted_point_single_cutoff
#print axioms planted_point_coordinate_square_bound
#print axioms planted_point_half_exponent

end SemiprimeDiscussion
