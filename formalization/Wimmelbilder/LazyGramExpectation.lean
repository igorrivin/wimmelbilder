import Wimmelbilder.CostTruncation
import Mathlib.Data.Finset.Card
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Exact finite accounting of actually used cache keys and their count tails.
The weights need not be normalized. No random execution, independence,
infinite expectation or cost of an arithmetic cache entry is constructed. -/

theorem finite_count_as_tail_sum (p bound : ℕ) (hp : p ≤ bound) :
    (p : ℚ) = ∑ j ∈ Finset.range bound, if j < p then (1 : ℚ) else 0 := by
  have hf : (Finset.range bound).filter (fun j => j < p) = Finset.range p := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [← Finset.sum_filter, hf]
  simp

theorem finite_weighted_count_tails
    {Ω : Type*} (pool : Finset Ω) (w : Ω → ℚ) (P : Ω → ℕ)
    (bound : ℕ) (hP : ∀ ω ∈ pool, P ω ≤ bound) :
    finiteWeightedCost pool w (fun ω => (P ω : ℚ)) =
      ∑ j ∈ Finset.range bound, finiteSuccessMass pool w (fun ω => j < P ω) := by
  unfold finiteWeightedCost finiteSuccessMass
  calc
    (∑ ω ∈ pool, w ω * (P ω : ℚ)) =
        ∑ ω ∈ pool, ∑ j ∈ Finset.range bound, if j < P ω then w ω else 0 := by
      apply Finset.sum_congr rfl
      intro ω hω
      rw [finite_count_as_tail_sum (P ω) bound (hP ω hω), Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      split_ifs <;> simp
    _ = _ := Finset.sum_comm

theorem cache_card_as_indicator_sum
    {K : Type*} [DecidableEq K] (used catalog : Finset K)
    (hused : used ⊆ catalog) :
    (used.card : ℚ) = ∑ key ∈ catalog, if key ∈ used then (1 : ℚ) else 0 := by
  have hf : catalog.filter (fun key => key ∈ used) = used := by
    ext key
    simp only [Finset.mem_filter]
    constructor
    · exact fun h => h.2
    · exact fun h => ⟨hused h, h⟩
  rw [← Finset.sum_filter, hf]
  simp

/-- The same seed may choose all cache keys adaptively. The identity only
uses the resulting finite used sets, and counts a retained key once. -/
theorem finite_weighted_cache_incidences
    {Ω K : Type*} [DecidableEq K] (pool : Finset Ω) (w : Ω → ℚ)
    (used : Ω → Finset K) (catalog : Finset K)
    (hused : ∀ ω ∈ pool, used ω ⊆ catalog) :
    finiteWeightedCost pool w (fun ω => ((used ω).card : ℚ)) =
      ∑ key ∈ catalog, finiteSuccessMass pool w (fun ω => key ∈ used ω) := by
  unfold finiteWeightedCost finiteSuccessMass
  calc
    (∑ ω ∈ pool, w ω * ((used ω).card : ℚ)) =
        ∑ ω ∈ pool, ∑ key ∈ catalog, if key ∈ used ω then w ω else 0 := by
      apply Finset.sum_congr rfl
      intro ω hω
      rw [cache_card_as_indicator_sum (used ω) catalog (hused ω hω), Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro key _
      split_ifs <;> simp
    _ = _ := Finset.sum_comm

/-- All other work is supplied separately as A. In particular, cache hits,
failed entries, reacquisition, helper calls and coefficient processing are
not silently paid for by the number of distinct completed pair entries. -/
theorem finite_lazy_gram_cost_bound
    {Ω : Type*} (pool : Finset Ω) (w C A : Ω → ℚ) (P : Ω → ℕ)
    (B meanA meanP : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hB : 0 ≤ B)
    (hcost : ∀ ω ∈ pool, C ω ≤ A ω + B * (P ω : ℚ))
    (hA : finiteWeightedCost pool w A ≤ meanA)
    (hP : finiteWeightedCost pool w (fun ω => (P ω : ℚ)) ≤ meanP) :
    finiteWeightedCost pool w C ≤ meanA + B * meanP := by
  have hpoint := Finset.sum_le_sum (fun ω hω =>
    mul_le_mul_of_nonneg_left (hcost ω hω) (hw ω hω))
  have hsum : finiteWeightedCost pool w C ≤
      finiteWeightedCost pool w A +
        B * finiteWeightedCost pool w (fun ω => (P ω : ℚ)) := by
    unfold finiteWeightedCost at *
    simpa only [mul_add, Finset.sum_add_distrib, Finset.mul_sum,
      mul_left_comm (w _) B] using hpoint
  exact hsum.trans (add_le_add hA (mul_le_mul_of_nonneg_left hP hB))

/-- A finite tail-sum estimate can directly supply the pair moment. There
is no product of two marginal means and no independence premise. -/
theorem finite_lazy_gram_tail_cost_bound
    {Ω : Type*} (pool : Finset Ω) (w C A : Ω → ℚ) (P : Ω → ℕ)
    (bound : ℕ) (B meanA meanP : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hB : 0 ≤ B)
    (hcount : ∀ ω ∈ pool, P ω ≤ bound)
    (hcost : ∀ ω ∈ pool, C ω ≤ A ω + B * (P ω : ℚ))
    (hA : finiteWeightedCost pool w A ≤ meanA)
    (htail : (∑ j ∈ Finset.range bound,
      finiteSuccessMass pool w (fun ω => j < P ω)) ≤ meanP) :
    finiteWeightedCost pool w C ≤ meanA + B * meanP := by
  apply finite_lazy_gram_cost_bound pool w C A P B meanA meanP hw hB hcost hA
  rwa [finite_weighted_count_tails pool w P bound hcount]

#print axioms finite_count_as_tail_sum
#print axioms finite_weighted_count_tails
#print axioms cache_card_as_indicator_sum
#print axioms finite_weighted_cache_incidences
#print axioms finite_lazy_gram_cost_bound
#print axioms finite_lazy_gram_tail_cost_bound

end SemiprimeDiscussion
