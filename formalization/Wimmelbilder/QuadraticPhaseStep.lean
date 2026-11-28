import Wimmelbilder.QuadraticPhaseElimination

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact one-variable cases used by an affine-supported phase step.
    The coefficient, remainder phase and pinned value are supplied.
    These local identities do not formalize their acquisition from an
    affine system, the compiler implementation, or its complexity. -/

/-- For an unconstrained Boolean variable, its phase coefficient must
    vanish. The remaining phase is retained with an exact factor two. -/
theorem quadratic_phase_one_variable_sum (a b : ZMod 2) :
    (∑ z : ZMod 2, quadraticPhaseSign (z * a + b)) =
      if a = 0 then 2 * quadraticPhaseSign b else 0 := by
  simp_rw [quadratic_phase_sign_add]
  rw [← Finset.sum_mul, quadratic_phase_linear_sum]
  by_cases ha : a = 0 <;> simp [ha]

/-- A supplied affine pivot fixing z=t substitutes t exactly into any
    integer-valued remaining expression, without a multiplicity factor. -/
theorem affine_phase_pinned_sum (t : ZMod 2) (f : ZMod 2 → ℤ) :
    (∑ z : ZMod 2, if z = t then f z else 0) = f t := by
  simp

/-- Indicator-product form of the same substitution rule. -/
theorem affine_phase_pinned_indicator_sum (t : ZMod 2) (f : ZMod 2 → ℤ) :
    (∑ z : ZMod 2, (if z = t then (1 : ℤ) else 0) * f z) = f t := by
  simp

/-- The constrained phase case permits an arbitrary supplied phase q;
    no expansion or quadratic-degree hypothesis is needed for substitution. -/
theorem quadratic_phase_pinned_sum (t : ZMod 2) (q : ZMod 2 → ZMod 2) :
    (∑ z : ZMod 2, if z = t then quadraticPhaseSign (q z) else 0) =
      quadraticPhaseSign (q t) :=
  affine_phase_pinned_sum t (fun z => quadraticPhaseSign (q z))

#print axioms quadratic_phase_one_variable_sum
#print axioms affine_phase_pinned_sum
#print axioms affine_phase_pinned_indicator_sum
#print axioms quadratic_phase_pinned_sum

end SemiprimeDiscussion
