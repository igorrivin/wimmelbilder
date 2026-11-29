import Wimmelbilder.CostTruncation
import Mathlib.Tactic.SplitIfs
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual four-sign fiber potential. Unequal local dimensions
give a factor and potential zero. A common zero dimension discards
the candidate and keeps the old positive fiber; a common positive
dimension replaces it. Arithmetic acquisition and probability laws
remain ordinary. -/

def orderFiberFailurePotential (a x y : ℕ) : ℕ :=
  if x = y then (if x = 0 then a else x) else 0

def orderFiberFourPotential (a b c : ℕ) : ℕ :=
  orderFiberFailurePotential a b c +
  orderFiberFailurePotential a b (a - c) +
  orderFiberFailurePotential a (a - b) c +
  orderFiberFailurePotential a (a - b) (a - c)

def orderFiberFailureMean (a b c : ℕ) : ℚ :=
  (orderFiberFourPotential a b c : ℚ) / 4

/-- The literal fallback rule never increases the old dimension.
For a positive old fiber, exactly unequal counts have zero potential;
every matched-count branch retains a positive integer dimension. -/
theorem order_fiber_failure_bounds (a x y : ℕ)
    (ha : 0 < a) (hx : x ≤ a) :
    orderFiberFailurePotential a x y ≤ a ∧
      (orderFiberFailurePotential a x y = 0 ↔ x ≠ y) ∧
      (x = y → 1 ≤ orderFiberFailurePotential a x y) := by
  unfold orderFiberFailurePotential
  split_ifs <;> omega

/-- The four independently chosen signs have these actual local
dimensions. Matched zero counts retain a, rather than being treated
as a factor or a spurious dimension drop. -/
theorem order_fiber_four_potential_bound (a b c : ℕ)
    (hb : b ≤ a) (hc : c ≤ a) :
    orderFiberFourPotential a b c ≤ 2 * a := by
  unfold orderFiberFourPotential orderFiberFailurePotential
  split_ifs <;> omega

/-- Normalizing the literal four-case sum gives the half-potential
bound. Uniformity of the four sign pairs is not assumed or proved here. -/
theorem order_fiber_failure_mean_bound (a b c : ℕ)
    (hb : b ≤ a) (hc : c ≤ a) :
    orderFiberFailureMean a b c ≤ (a : ℚ) / 2 := by
  have h : (orderFiberFourPotential a b c : ℚ) ≤ 2 * (a : ℚ) := by
    exact_mod_cast order_fiber_four_potential_bound a b c hb hc
  unfold orderFiberFailureMean
  linarith

#print axioms order_fiber_failure_bounds
#print axioms order_fiber_four_potential_bound
#print axioms order_fiber_failure_mean_bound

end SemiprimeDiscussion
