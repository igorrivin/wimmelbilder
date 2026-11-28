import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact algebra for a supplied two-lift equation over F₂.  This module
does not acquire an arithmetic lift equation, classify geometric blocks,
or establish a cost or probability bound for their readout. -/

/-- Eliminate the second variable using the supplied lower-lift value. -/
theorem lift_orbit_eliminate (α β a b L : ZMod 2) (h : a + b = L) :
    α * a + β * b = (α + β) * a + β * L := by
  have hf : ∀ α β a b : ZMod 2,
      α * a + β * b = (α + β) * a + β * (a + b) := by decide
  simpa only [h] using hf α β a b

/-- Equal query weights remove the free lift coordinate. -/
theorem lift_orbit_equal_weights (α β a b L : ZMod 2)
    (h : a + b = L) (hEqual : α = β) :
    α * a + β * b = β * L := by
  rw [hEqual, ← mul_add, h]

/-- A known zero in the first coordinate leaves just the second weight. -/
theorem lift_orbit_left_zero (α β a b L : ZMod 2)
    (h : a + b = L) (hZero : a = 0) :
    α * a + β * b = β * L := by
  have hb : b = L := by simpa only [hZero, zero_add] using h
  simp only [hZero, hb, mul_zero, zero_add]

/-- The symmetric zero-coordinate readout. -/
theorem lift_orbit_right_zero (α β a b L : ZMod 2)
    (h : a + b = L) (hZero : b = 0) :
    α * a + β * b = α * L := by
  have ha : a = L := by simpa only [hZero, add_zero] using h
  simp only [hZero, ha, mul_zero, add_zero]

/-- Two zero coordinates require a zero lower-lift value. -/
theorem lift_orbit_both_zero (a b L : ZMod 2)
    (h : a + b = L) (ha : a = 0) (hb : b = 0) : L = 0 := by
  simpa only [ha, hb, zero_add] using h.symm

/-- Toggling both lift coordinates preserves their sum. -/
theorem lift_orbit_toggle_sum (a b : ZMod 2) :
    (a + 1) + (b + 1) = a + b := by
  have hTwo : (1 : ZMod 2) + 1 = 0 := by decide
  calc
    (a + 1) + (b + 1) = (a + b) + (1 + 1) := add_add_add_comm a 1 b 1
    _ = a + b := by rw [hTwo, add_zero]

/-- The query changes under the toggle by precisely the coefficient sum. -/
theorem lift_orbit_toggle_query (α β a b : ZMod 2) :
    α * (a + 1) + β * (b + 1) = (α * a + β * b) + (α + β) := by
  simp only [mul_add, mul_one]
  exact add_add_add_comm (α * a) α (β * b) β

/-- Every solution is either a supplied solution or its simultaneous toggle. -/
theorem lift_orbit_two_solutions (a b L x y : ZMod 2) (h : a + b = L) :
    x + y = L ↔ (x = a ∧ y = b) ∨ (x = a + 1 ∧ y = b + 1) := by
  have hf : ∀ a b L x y : ZMod 2, a + b = L →
      (x + y = L ↔ (x = a ∧ y = b) ∨ (x = a + 1 ∧ y = b + 1)) := by decide
  exact hf a b L x y h

/-- Constancy on the entire two-solution fiber is equivalent to equal
query weights.  A supplied extra constraint may select only one point;
that narrower situation does not satisfy the converse's premise. -/
theorem lift_orbit_query_constant_iff (α β a b L : ZMod 2) (h : a + b = L) :
    (∀ x y : ZMod 2, x + y = L → α * x + β * y = α * a + β * b) ↔ α = β := by
  constructor
  · intro hConstant
    have hToggled : (a + 1) + (b + 1) = L :=
      (lift_orbit_toggle_sum a b).trans h
    have hQuery := hConstant (a + 1) (b + 1) hToggled
    rw [lift_orbit_toggle_query] at hQuery
    have hZero : α + β = 0 :=
      add_left_cancel (hQuery.trans (add_zero (α * a + β * b)).symm)
    have hf : ∀ x y : ZMod 2, x + y = 0 ↔ x = y := by decide
    exact (hf α β).mp hZero
  · intro hEqual x y hxy
    rw [hEqual, ← mul_add, hxy, ← mul_add, h]

#print axioms lift_orbit_eliminate
#print axioms lift_orbit_equal_weights
#print axioms lift_orbit_left_zero
#print axioms lift_orbit_right_zero
#print axioms lift_orbit_both_zero
#print axioms lift_orbit_toggle_sum
#print axioms lift_orbit_toggle_query
#print axioms lift_orbit_two_solutions
#print axioms lift_orbit_query_constant_iff

end SemiprimeDiscussion
