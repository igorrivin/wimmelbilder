import Mathlib.Order.Interval.Finset.Nat
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact half-open intervals for a selector quotient. The endpoint
    formula uses only natural arithmetic and has no signed underflow
    when v<M. Counting over an unknown multiplicand is not performed. -/

def selectorPrefixEndpoint (a M v b : ℕ) : ℕ :=
  (a * b + (M - 1 - v)) / M

/-- The endpoint is the least nonnegative D satisfying the lower
    selector-quotient inequality, including the b=0 boundary. -/
theorem selector_endpoint_le_iff (a M v b D : ℕ)
    (hM : 0 < M) (hv : v < M) :
    selectorPrefixEndpoint a M v b ≤ D ↔ a * b ≤ M * D + v := by
  unfold selectorPrefixEndpoint
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hM]
  simp only [Nat.succ_mul]
  rw [Nat.mul_comm D M]
  omega

theorem selector_lt_endpoint_iff (a M v b D : ℕ)
    (hM : 0 < M) (hv : v < M) :
    D < selectorPrefixEndpoint a M v b ↔ M * D + v < a * b := by
  have h := selector_endpoint_le_iff a M v b D hM hv
  omega

theorem selector_endpoint_zero (a M v : ℕ) (hM : 0 < M) (hv : v < M) :
    selectorPrefixEndpoint a M v 0 = 0 := by
  have h := (selector_endpoint_le_iff a M v 0 0 hM hv).mpr (by simp)
  omega

theorem selector_endpoint_upper (a M v b : ℕ)
    (hM : 0 < M) (hv : v < M) (hb : b ≤ M) :
    selectorPrefixEndpoint a M v b ≤ a := by
  apply (selector_endpoint_le_iff a M v b a hM hv).mpr
  have h := Nat.mul_le_mul_left a hb
  rw [Nat.mul_comm a M] at h
  omega

theorem selector_endpoint_full (a M v : ℕ) (hM : 0 < M) (hv : v < M) :
    selectorPrefixEndpoint a M v M = a := by
  apply Nat.le_antisymm (selector_endpoint_upper a M v M hM hv (by rfl))
  unfold selectorPrefixEndpoint
  apply (Nat.le_div_iff_mul_le hM).mpr
  exact Nat.le_add_right _ _

theorem selector_endpoint_monotone (a M v L U : ℕ)
    (hM : 0 < M) (hv : v < M) (hLU : L ≤ U) :
    selectorPrefixEndpoint a M v L ≤ selectorPrefixEndpoint a M v U := by
  apply (selector_endpoint_le_iff a M v L _ hM hv).mpr
  have hU := (selector_endpoint_le_iff a M v U
    (selectorPrefixEndpoint a M v U) hM hv).mp (by rfl)
  exact (Nat.mul_le_mul_left a hLU).trans hU

/-- A guarded natural carry row identifies its actual selector with
    the quotient used in the interval formula. -/
theorem selector_guarded_row_quotient (a M v C D b : ℕ)
    (ha : 0 < a) (hC : C < a) (hrow : M * D + v = C + a * b) :
    (M * D + v) / a = b := by
  rw [hrow, Nat.add_mul_div_left C b ha, Nat.div_eq_of_lt hC, Nat.zero_add]

/-- Exact quotient mask, with no truncation of the selector domain.
    Range bounds are needed only when restricting D to [0,a). -/
theorem selector_quotient_interval_iff (a M v L U D : ℕ)
    (ha : 0 < a) (hM : 0 < M) (hv : v < M) :
    (L ≤ (M * D + v) / a ∧ (M * D + v) / a < U) ↔
      (selectorPrefixEndpoint a M v L ≤ D ∧
        D < selectorPrefixEndpoint a M v U) := by
  rw [Nat.le_div_iff_mul_le ha, Nat.div_lt_iff_lt_mul ha,
    selector_endpoint_le_iff a M v L D hM hv,
    selector_lt_endpoint_iff a M v U D hM hv]
  simp only [Nat.mul_comm L a, Nat.mul_comm U a]

/-- The guarded outgoing states are exactly one integer interval. -/
theorem selector_prefix_states_eq (a M v L U : ℕ)
    (ha : 0 < a) (hM : 0 < M) (hv : v < M) (hU : U ≤ M) :
    ((Finset.range a).filter (fun D =>
      L ≤ (M * D + v) / a ∧ (M * D + v) / a < U)) =
      Finset.Ico (selectorPrefixEndpoint a M v L)
        (selectorPrefixEndpoint a M v U) := by
  ext D
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico,
    selector_quotient_interval_iff a M v L U D ha hM hv]
  have hu := selector_endpoint_upper a M v U hM hv hU
  omega

/-- Exact natural count, with truncated subtraction also covering an
    empty selector interval. In particular no state enumeration is
    needed in the resulting formula. -/
theorem selector_prefix_states_card (a M v L U : ℕ)
    (ha : 0 < a) (hM : 0 < M) (hv : v < M) (hU : U ≤ M) :
    ((Finset.range a).filter (fun D =>
      L ≤ (M * D + v) / a ∧ (M * D + v) / a < U)).card =
      selectorPrefixEndpoint a M v U - selectorPrefixEndpoint a M v L := by
  rw [selector_prefix_states_eq a M v L U ha hM hv hU, Nat.card_Ico]

#print axioms selector_endpoint_le_iff
#print axioms selector_lt_endpoint_iff
#print axioms selector_endpoint_zero
#print axioms selector_endpoint_upper
#print axioms selector_endpoint_full
#print axioms selector_endpoint_monotone
#print axioms selector_guarded_row_quotient
#print axioms selector_quotient_interval_iff
#print axioms selector_prefix_states_eq
#print axioms selector_prefix_states_card

end SemiprimeDiscussion
