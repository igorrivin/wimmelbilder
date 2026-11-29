import Wimmelbilder.OrderAndCost.KernelDimensionDescent
import Wimmelbilder.OrderAndCost.CostTruncation

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Finite weighted acquisition-credit accounting. The weights need not
be independent or normalized. A probabilistic interpretation, a uniform
bound over all horizons, and the actual runtime domination are separate
premises; no infinite stochastic execution is constructed here. -/

def dimensionAcquisitionCredit (d a : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, (2 * d i * a i + (a i) ^ 2)

def dimensionDescentDebit (d r : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, (2 * r i * d (i+1) + (r i) ^ 2)

/-- The checked dimension trace gives an exact debit/terminal/credit
balance, including all squared rank drops. -/
theorem dimension_debit_credit_balance (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i) :
    dimensionDescentDebit d r n + (d n) ^ 2 =
      (d 0) ^ 2 + dimensionAcquisitionCredit d a n := by
  have ht := kernel_dimension_square_telescope d r a n h
  unfold dimensionDescentDebit dimensionAcquisitionCredit
  rw [Finset.sum_add_distrib]
  have hm : (∑ i ∈ Finset.range n, 2 * r i * d (i+1)) =
      2 * (∑ i ∈ Finset.range n, r i * d (i+1)) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [hm]
  exact ht

/-- Linear averaging of a supplied exact potential balance. -/
theorem finite_weighted_dimension_balance {Ω : Type*}
    (pool : Finset Ω) (w initial credit debit terminal : Ω → ℚ)
    (h : ∀ ω ∈ pool, debit ω + terminal ω = initial ω + credit ω) :
    finiteWeightedCost pool w debit + finiteWeightedCost pool w terminal =
      finiteWeightedCost pool w initial + finiteWeightedCost pool w credit := by
  unfold finiteWeightedCost
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω hω
  simpa only [mul_add] using congrArg (fun z => w ω * z) (h ω hω)

/-- The natural dimension traces may have different finite horizons
for different seeds; the same exact weighted balance still holds. -/
theorem finite_weighted_trace_balance {Ω : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (d r a : Ω → ℕ → ℕ) (n : Ω → ℕ)
    (h : ∀ ω ∈ pool, ∀ i < n ω, d ω (i+1) + r ω i = d ω i + a ω i) :
    finiteWeightedCost pool w (fun ω => (dimensionDescentDebit (d ω) (r ω) (n ω) : ℚ)) +
        finiteWeightedCost pool w (fun ω => ((d ω (n ω)) ^ 2 : ℕ)) =
      finiteWeightedCost pool w (fun ω => ((d ω 0) ^ 2 : ℕ)) +
        finiteWeightedCost pool w (fun ω => (dimensionAcquisitionCredit (d ω) (a ω) (n ω) : ℚ)) := by
  apply finite_weighted_dimension_balance
  intro ω hω
  exact_mod_cast dimension_debit_credit_balance (d ω) (r ω) (a ω) (n ω) (h ω hω)

/-- A strict mean acquisition-credit factor absorbs the debit term.
No pointwise upper bound on acquisition credit is required. -/
theorem dimension_credit_absorption
    (initial credit debit terminal θ budget : ℚ)
    (hbalance : debit + terminal = initial + credit)
    (hterminal : 0 ≤ terminal) (hθ : θ < 1)
    (hcredit : credit ≤ θ * debit + budget) :
    debit ≤ (initial + budget) / (1 - θ) := by
  have hden : 0 < 1 - θ := by linarith
  apply (le_div_iff₀ hden).mpr
  nlinarith

/-- Cost is a separate supplied quantity. All acquisition, failed
attempts, evaluation, readout and bookkeeping must be covered by this
domination premise or its additive term. -/
theorem finite_expected_dimension_cost_bound {Ω : Type*}
    (pool : Finset Ω) (w initial credit debit terminal cost : Ω → ℚ)
    (θ budget unit other : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hterminal : ∀ ω ∈ pool, 0 ≤ terminal ω)
    (hbalance : ∀ ω ∈ pool, debit ω + terminal ω = initial ω + credit ω)
    (hθ : θ < 1) (hunit : 0 ≤ unit)
    (hcredit : finiteWeightedCost pool w credit ≤
      θ * finiteWeightedCost pool w debit + budget)
    (hcost : finiteWeightedCost pool w cost ≤
      unit * finiteWeightedCost pool w debit + other) :
    finiteWeightedCost pool w cost ≤
      unit * ((finiteWeightedCost pool w initial + budget) / (1 - θ)) + other := by
  have ht : 0 ≤ finiteWeightedCost pool w terminal := by
    exact Finset.sum_nonneg (fun ω hω => mul_nonneg (hw ω hω) (hterminal ω hω))
  have hd := dimension_credit_absorption _ _ _ _ θ budget
    (finite_weighted_dimension_balance pool w initial credit debit terminal hbalance)
    ht hθ hcredit
  have hu := mul_le_mul_of_nonneg_left hd hunit
  linarith

/-- Direct application to actual natural dimension traces; there is
no independence premise between any of the quantities on a seed. -/
theorem finite_expected_trace_cost_bound {Ω : Type*}
    (pool : Finset Ω) (w cost : Ω → ℚ) (d r a : Ω → ℕ → ℕ) (n : Ω → ℕ)
    (θ budget unit other : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (h : ∀ ω ∈ pool, ∀ i < n ω, d ω (i+1) + r ω i = d ω i + a ω i)
    (hθ : θ < 1) (hunit : 0 ≤ unit)
    (hcredit : finiteWeightedCost pool w
        (fun ω => (dimensionAcquisitionCredit (d ω) (a ω) (n ω) : ℚ)) ≤
      θ * finiteWeightedCost pool w
        (fun ω => (dimensionDescentDebit (d ω) (r ω) (n ω) : ℚ)) + budget)
    (hcost : finiteWeightedCost pool w cost ≤
      unit * finiteWeightedCost pool w
        (fun ω => (dimensionDescentDebit (d ω) (r ω) (n ω) : ℚ)) + other) :
    finiteWeightedCost pool w cost ≤
      unit * ((finiteWeightedCost pool w (fun ω => ((d ω 0) ^ 2 : ℕ)) + budget) /
        (1 - θ)) + other := by
  apply finite_expected_dimension_cost_bound pool w
    (fun ω => ((d ω 0) ^ 2 : ℕ))
    (fun ω => (dimensionAcquisitionCredit (d ω) (a ω) (n ω) : ℚ))
    (fun ω => (dimensionDescentDebit (d ω) (r ω) (n ω) : ℚ))
    (fun ω => ((d ω (n ω)) ^ 2 : ℕ)) cost θ budget unit other hw
  · intro ω _
    exact Nat.cast_nonneg _
  · intro ω hω
    exact_mod_cast dimension_debit_credit_balance (d ω) (r ω) (a ω) (n ω) (h ω hω)
  · exact hθ
  · exact hunit
  · exact hcredit
  · exact hcost

/-- Interchange of two finite sums, with the weights retained. -/
theorem finite_weighted_stage_sum {Ω : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (v : Ω → ℕ → ℚ) (n : ℕ) :
    finiteWeightedCost pool w (fun ω => ∑ i ∈ Finset.range n, v ω i) =
      ∑ i ∈ Finset.range n, finiteWeightedCost pool w (fun ω => v ω i) := by
  unfold finiteWeightedCost
  simp only [Finset.mul_sum]
  exact Finset.sum_comm

/-- A mean credit inequality at each entered finite stage adds to a
mean total-credit inequality. No per-seed credit bound is assumed. -/
theorem finite_stage_credit_bound {Ω : Type*}
    (pool : Finset Ω) (w : Ω → ℚ) (credit debit : Ω → ℕ → ℚ)
    (n : ℕ) (θ : ℚ) (budget : ℕ → ℚ)
    (hcredit : ∀ i < n,
      finiteWeightedCost pool w (fun ω => credit ω i) ≤
        θ * finiteWeightedCost pool w (fun ω => debit ω i) + budget i) :
    finiteWeightedCost pool w (fun ω => ∑ i ∈ Finset.range n, credit ω i) ≤
      θ * finiteWeightedCost pool w (fun ω => ∑ i ∈ Finset.range n, debit ω i) +
        ∑ i ∈ Finset.range n, budget i := by
  rw [finite_weighted_stage_sum, finite_weighted_stage_sum]
  have hs := Finset.sum_le_sum (fun i (hi : i ∈ Finset.range n) =>
    hcredit i (Finset.mem_range.mp hi))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at hs
  exact hs

/-- A finite supplied potential trace telescopes over any chosen
horizon. No stopping-time or infinite-expectation assertion is used. -/
theorem finite_credit_potential_telescope (potential credit debit : ℕ → ℚ) (n : ℕ)
    (h : ∀ i < n, debit i + potential (i+1) = potential i + credit i) :
    (∑ i ∈ Finset.range n, debit i) + potential n =
      potential 0 + ∑ i ∈ Finset.range n, credit i := by
  induction n with
  | zero => simp
  | succ n ih =>
      have hp := ih (fun i hi => h i (by omega))
      have hs := h n (by omega)
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      linarith

/-- The stagewise mean criterion yields a cost bound at an arbitrary
finite horizon, with the entire sum of additive credit allowances. -/
theorem finite_horizon_expected_cost_bound {Ω : Type*}
    (pool : Finset Ω) (w cost : Ω → ℚ)
    (potential credit debit : Ω → ℕ → ℚ) (n : ℕ)
    (θ unit other : ℚ) (budget : ℕ → ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hterminal : ∀ ω ∈ pool, 0 ≤ potential ω n)
    (hbalance : ∀ ω ∈ pool, ∀ i < n,
      debit ω i + potential ω (i+1) = potential ω i + credit ω i)
    (hθ : θ < 1) (hunit : 0 ≤ unit)
    (hcredit : ∀ i < n,
      finiteWeightedCost pool w (fun ω => credit ω i) ≤
        θ * finiteWeightedCost pool w (fun ω => debit ω i) + budget i)
    (hcost : finiteWeightedCost pool w cost ≤
      unit * finiteWeightedCost pool w (fun ω => ∑ i ∈ Finset.range n, debit ω i) + other) :
    finiteWeightedCost pool w cost ≤
      unit * ((finiteWeightedCost pool w (fun ω => potential ω 0) +
        ∑ i ∈ Finset.range n, budget i) / (1 - θ)) + other := by
  apply finite_expected_dimension_cost_bound pool w
    (fun ω => potential ω 0) (fun ω => ∑ i ∈ Finset.range n, credit ω i)
    (fun ω => ∑ i ∈ Finset.range n, debit ω i) (fun ω => potential ω n)
    cost θ (∑ i ∈ Finset.range n, budget i) unit other hw hterminal
  · intro ω hω
    exact finite_credit_potential_telescope (potential ω) (credit ω) (debit ω) n (hbalance ω hω)
  · exact hθ
  · exact hunit
  · exact finite_stage_credit_bound pool w credit debit n θ budget hcredit
  · exact hcost

#print axioms dimension_debit_credit_balance
#print axioms finite_weighted_dimension_balance
#print axioms finite_weighted_trace_balance
#print axioms dimension_credit_absorption
#print axioms finite_expected_dimension_cost_bound
#print axioms finite_expected_trace_cost_bound
#print axioms finite_weighted_stage_sum
#print axioms finite_stage_credit_bound
#print axioms finite_credit_potential_telescope
#print axioms finite_horizon_expected_cost_bound

end SemiprimeDiscussion
