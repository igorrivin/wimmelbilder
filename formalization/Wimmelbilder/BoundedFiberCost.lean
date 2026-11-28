import Wimmelbilder.SharedPushforward
import Wimmelbilder.CostTruncation

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite cost distortion by a map with bounded fibers. These statements
reuse the exact shared-pushforward contraction. They neither assert that a
transformed uniform sample is uniform nor formalize an execution expectation.
All family members below use the same source state. -/

theorem finite_fiber_cost_identity
    {S U : Type*} [Fintype U] [DecidableEq U]
    (states : Finset S) (f : S → U) (C : U → ℚ) :
    (∑ x ∈ states, C (f x)) =
      ∑ y, ((states.filter (fun x => f x = y)).card : ℚ) * C y := by
  simpa [sharedPushforward] using
    (shared_pushforward_contraction states f (fun _ => (1 : ℚ)) C)

/-- A retained source pool may have empty or unequal fibers. The target
cost is nonnegative on every target, including targets outside the image. -/
theorem bounded_fiber_cost
    {S U : Type*} [Fintype U] [DecidableEq U]
    (states : Finset S) (f : S → U) (C : U → ℚ) (r : ℕ)
    (hC : ∀ y, 0 ≤ C y)
    (hfiber : ∀ y, (states.filter (fun x => f x = y)).card ≤ r) :
    (∑ x ∈ states, C (f x)) ≤ (r : ℚ) * ∑ y, C y := by
  rw [finite_fiber_cost_identity, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro y _
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hfiber y) (hC y)

/-- Several supplied maps reuse one source state. Their transformed costs
can be summed without independence between those transformed states. -/
theorem bounded_fiber_family_cost
    {S U I : Type*} [Fintype U] [DecidableEq U]
    (states : Finset S) (queries : Finset I)
    (f : I → S → U) (C : I → U → ℚ) (r : I → ℕ)
    (hC : ∀ i ∈ queries, ∀ y, 0 ≤ C i y)
    (hfiber : ∀ i ∈ queries, ∀ y,
      (states.filter (fun x => f i x = y)).card ≤ r i) :
    (∑ x ∈ states, ∑ i ∈ queries, C i (f i x)) ≤
      ∑ i ∈ queries, (r i : ℚ) * ∑ y, C i y := by
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro i hi
  exact bounded_fiber_cost states (f i) (C i) (r i) (hC i hi) (hfiber i hi)

/-- Explicit cardinality-ratio version on one finite state space. The
empty-space case also holds algebraically; a uniform-law interpretation
requires that the space be nonempty. -/
theorem bounded_fiber_mean_cost
    {X : Type*} [Fintype X] [DecidableEq X]
    (f : X → X) (C : X → ℚ) (r : ℕ)
    (hC : ∀ y, 0 ≤ C y)
    (hfiber : ∀ y, (Finset.univ.filter (fun x => f x = y)).card ≤ r) :
    (∑ x, C (f x)) / (Fintype.card X : ℚ) ≤
      (r : ℚ) * ((∑ y, C y) / (Fintype.card X : ℚ)) := by
  have hsum := bounded_fiber_cost Finset.univ f C r hC hfiber
  have hcard : (0 : ℚ) ≤ (Fintype.card X : ℚ) := Nat.cast_nonneg _
  simpa only [mul_div_assoc] using div_le_div_of_nonneg_right hsum hcard

/-- A separate supplied nonnegative cost bound at each target can be
used after the fiber estimate; this does not identify cost with profile. -/
theorem bounded_fiber_cost_of_majorant
    {S U : Type*} [Fintype U] [DecidableEq U]
    (states : Finset S) (f : S → U) (C B : U → ℚ) (r : ℕ)
    (hB : ∀ y, 0 ≤ B y) (hCB : ∀ y, C y ≤ B y)
    (hfiber : ∀ y, (states.filter (fun x => f x = y)).card ≤ r) :
    (∑ x ∈ states, C (f x)) ≤ (r : ℚ) * ∑ y, B y := by
  apply le_trans _ (bounded_fiber_cost states f B r hB hfiber)
  exact Finset.sum_le_sum (fun x _ => hCB (f x))

#print axioms finite_fiber_cost_identity
#print axioms bounded_fiber_cost
#print axioms bounded_fiber_family_cost
#print axioms bounded_fiber_mean_cost
#print axioms bounded_fiber_cost_of_majorant

end SemiprimeDiscussion
