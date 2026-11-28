import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

open scoped BigOperators

/-! Exact finite identities for a supplied prefix-cost recurrence.
    Acquiring the increment cost pieces and bounding the number of recursive
    requests are separate from these counting identities. -/

/-- Nonnegative increment costs partition an exact budget count by their
value. The outer bound t≤budget is essential with natural subtraction. -/
theorem finite_budget_cost_partition
    {X : Type*} (pool : Finset X) (prior increment : X → ℕ) (budget : ℕ) :
    (pool.filter (fun x => prior x + increment x ≤ budget)).card =
      ∑ t ∈ Finset.range (budget + 1),
        (pool.filter (fun x => increment x = t ∧ prior x ≤ budget - t)).card := by
  classical
  have hMap : Set.MapsTo increment
      (↑(pool.filter (fun x => prior x + increment x ≤ budget)))
      (↑(Finset.range (budget + 1))) := by
    intro x hx
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_range] at *
    omega
  rw [Finset.card_eq_sum_card_fiberwise hMap]
  apply Finset.sum_congr rfl
  intro t ht
  have ht' : t ≤ budget := by
    have := Finset.mem_range.mp ht
    omega
  congr 1
  ext x
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨⟨hx, hBound⟩, hCost⟩
    exact ⟨hx, hCost, by omega⟩
  · rintro ⟨hx, hCost, hBound⟩
    exact ⟨⟨hx, by omega⟩, hCost⟩

/-- A supplied disjoint partition may group many assignments into one
constant-cost piece. It still counts all assignments with multiplicity
one and drops pieces whose increment cost already exceeds the budget. -/
theorem finite_piece_budget_partition
    {X J : Type*} [DecidableEq X]
    (pool : Finset X) (pieces : Finset J) (block : J → Finset X)
    (prior increment : X → ℕ) (cost : J → ℕ) (budget : ℕ)
    (hCover : pieces.biUnion block = pool)
    (hDisjoint : (pieces : Set J).PairwiseDisjoint block)
    (hCost : ∀ j ∈ pieces, ∀ x ∈ block j, increment x = cost j) :
    (pool.filter (fun x => prior x + increment x ≤ budget)).card =
      ∑ j ∈ pieces, if cost j ≤ budget then
        ((block j).filter (fun x => prior x ≤ budget - cost j)).card else 0 := by
  classical
  rw [← hCover, Finset.filter_biUnion]
  have hFiltered : (pieces : Set J).PairwiseDisjoint
      (fun j => (block j).filter (fun x => prior x + increment x ≤ budget)) := by
    intro i hi j hj hij
    exact (hDisjoint hi hj hij).mono (Finset.filter_subset _ _)
      (Finset.filter_subset _ _)
  rw [Finset.card_biUnion hFiltered]
  apply Finset.sum_congr rfl
  intro j hj
  by_cases hBudget : cost j ≤ budget
  · rw [ite_eq_left hBudget]
    congr 1
    ext x
    simp only [Finset.mem_filter]
    by_cases hx : x ∈ block j
    · have hLocal := hCost j hj x hx
      simp only [hx, true_and, hLocal]
      omega
    · simp [hx]
  · rw [ite_eq_right hBudget]
    apply Finset.card_eq_zero.mpr
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro x hx
    obtain ⟨hx, hBound⟩ := Finset.mem_filter.mp hx
    have hLocal := hCost j hj x hx
    omega

/-- Exact prefix cardinality for a supplied predicate. -/
def prefixPredicateCount (P : ℕ → Prop) [DecidablePred P] (x : ℕ) : ℕ :=
  ((Finset.range x).filter P).card

/-- Counting a clipped half-open interval is subtraction of nested
prefix counts; no assignment enumeration is asserted by the identity. -/
theorem clipped_interval_prefix_count
    (P : ℕ → Prop) [DecidablePred P] (x l r : ℕ) (hlr : l ≤ r) :
    ((Finset.Ico l r).filter (fun v => v < x ∧ P v)).card =
      prefixPredicateCount P (min x r) - prefixPredicateCount P (min x l) := by
  have hSubset : (Finset.range (min x l)).filter P ⊆
      (Finset.range (min x r)).filter P := by
    intro v hv
    simp only [Finset.mem_filter, Finset.mem_range] at *
    exact ⟨lt_of_lt_of_le hv.1 (min_le_min_left x hlr), hv.2⟩
  have hSet : (Finset.Ico l r).filter (fun v => v < x ∧ P v) =
      ((Finset.range (min x r)).filter P) \
        ((Finset.range (min x l)).filter P) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_sdiff,
      Finset.mem_range, lt_min_iff]
    constructor
    · rintro ⟨⟨hl, hr⟩, hx, hp⟩
      refine ⟨⟨⟨hx, hr⟩, hp⟩, ?_⟩
      rintro ⟨⟨_, hv⟩, _⟩
      omega
    · rintro ⟨⟨⟨hx, hr⟩, hp⟩, hn⟩
      refine ⟨⟨?_, hr⟩, hx, hp⟩
      by_contra hl
      apply hn
      exact ⟨⟨hx, by omega⟩, hp⟩
  rw [hSet, Finset.card_sdiff_of_subset hSubset]
  rfl

/-- One complete budget-recurrence step for supplied disjoint interval
pieces. The coverage and constant-cost certificates are hypotheses;
their construction and the recursive evaluation cost are not hidden. -/
theorem interval_piece_budget_recurrence
    {J : Type*} (pieces : Finset J) (lower upper cost : J → ℕ)
    (pool : Finset ℕ) (prior increment : ℕ → ℕ) (x budget : ℕ)
    (hBounds : ∀ j ∈ pieces, lower j ≤ upper j)
    (hCover : pieces.biUnion (fun j =>
      (Finset.Ico (lower j) (upper j)).filter (fun v => v < x)) = pool)
    (hDisjoint : (pieces : Set J).PairwiseDisjoint
      (fun j => Finset.Ico (lower j) (upper j)))
    (hCost : ∀ j ∈ pieces, ∀ v ∈ Finset.Ico (lower j) (upper j),
      increment v = cost j) :
    (pool.filter (fun v => prior v + increment v ≤ budget)).card =
      ∑ j ∈ pieces, if cost j ≤ budget then
        prefixPredicateCount (fun v => prior v ≤ budget - cost j) (min x (upper j)) -
        prefixPredicateCount (fun v => prior v ≤ budget - cost j) (min x (lower j))
        else 0 := by
  classical
  have hClipped : (pieces : Set J).PairwiseDisjoint
      (fun j => (Finset.Ico (lower j) (upper j)).filter (fun v => v < x)) := by
    intro i hi j hj hij
    exact (hDisjoint hi hj hij).mono (Finset.filter_subset _ _)
      (Finset.filter_subset _ _)
  have hLocal : ∀ j ∈ pieces, ∀ v ∈
      (Finset.Ico (lower j) (upper j)).filter (fun v => v < x),
      increment v = cost j := by
    intro j hj v hv
    exact hCost j hj v (Finset.mem_filter.mp hv).1
  rw [finite_piece_budget_partition pool pieces
    (fun j => (Finset.Ico (lower j) (upper j)).filter (fun v => v < x))
    prior increment cost budget hCover hClipped hLocal]
  apply Finset.sum_congr rfl
  intro j hj
  by_cases hBudget : cost j ≤ budget
  · rw [ite_eq_left hBudget, ite_eq_left hBudget,
      ← clipped_interval_prefix_count (fun v => prior v ≤ budget - cost j)
        x (lower j) (upper j) (hBounds j hj)]
    congr 1
    ext v
    simp only [Finset.mem_filter, and_assoc]
  · rw [ite_eq_right hBudget, ite_eq_right hBudget]

/-- Before the first period ends, residue reduction leaves every
prefix argument unchanged. -/
theorem periodic_prefix_first_copy
    (P : ℕ → Prop) [DecidablePred P] (H y : ℕ) (hy : y ≤ H) :
    prefixPredicateCount (fun v => P (v % H)) y = prefixPredicateCount P y := by
  unfold prefixPredicateCount
  congr 1
  ext v
  simp only [Finset.mem_filter, Finset.mem_range]
  by_cases hv : v < y
  · simp only [hv, true_and, Nat.mod_eq_of_lt (lt_of_lt_of_le hv hy)]
  · simp [hv]

/-- The second copy contributes precisely another prefix of the same
predicate. This is the shared low-bit state, not an independent state. -/
theorem periodic_prefix_second_copy
    (P : ℕ → Prop) [DecidablePred P] (H z : ℕ) (hz : z ≤ H) :
    prefixPredicateCount (fun v => P (v % H)) (H + z) =
      prefixPredicateCount P H + prefixPredicateCount P z := by
  simp only [prefixPredicateCount, Finset.card_eq_sum_ones, Finset.sum_filter]
  rw [Finset.sum_range_add]
  congr 1
  · apply Finset.sum_congr rfl
    intro v hv
    rw [Nat.mod_eq_of_lt (Finset.mem_range.mp hv)]
  · apply Finset.sum_congr rfl
    intro v hv
    have hvH : v < H := lt_of_lt_of_le (Finset.mem_range.mp hv) hz
    rw [Nat.add_mod_left, Nat.mod_eq_of_lt hvH]

/-- Exact two-copy lift including y=0,H,2H. Natural quotient and
remainder make the endpoint y=2H contribute two complete copies. -/
theorem two_copy_prefix_lift
    (P : ℕ → Prop) [DecidablePred P] (H y : ℕ)
    (hH : 0 < H) (hy : y ≤ 2 * H) :
    prefixPredicateCount (fun v => P (v % H)) y =
      (y / H) * prefixPredicateCount P H + prefixPredicateCount P (y % H) := by
  by_cases hyH : y < H
  · rw [periodic_prefix_first_copy P H y (Nat.le_of_lt hyH),
      Nat.div_eq_of_lt hyH, Nat.mod_eq_of_lt hyH]
    simp
  · by_cases hy2 : y = 2 * H
    · subst y
      have hTwo : 2 * H = H + H := by omega
      have hCount := periodic_prefix_second_copy P H H (by rfl)
      rw [← hTwo] at hCount
      rw [hCount, Nat.mul_div_cancel 2 hH, Nat.mul_mod_left]
      simp [prefixPredicateCount, two_mul]
    · have hz : y - H ≤ H := by omega
      have hRem : y % H = y - H := by
        rw [Nat.mod_eq_sub_mod (by omega : H ≤ y)]
        exact Nat.mod_eq_of_lt (by omega)
      have hDiv : y / H = 1 := by
        apply Nat.div_eq_of_lt_le
        · omega
        · omega
      rw [← Nat.add_sub_of_le (by omega : H ≤ y),
        periodic_prefix_second_copy P H (y - H) hz]
      rw [Nat.add_sub_of_le (by omega : H ≤ y), hDiv, hRem, one_mul]

#print axioms finite_budget_cost_partition
#print axioms finite_piece_budget_partition
#print axioms clipped_interval_prefix_count
#print axioms interval_piece_budget_recurrence
#print axioms periodic_prefix_first_copy
#print axioms periodic_prefix_second_copy
#print axioms two_copy_prefix_lift

end SemiprimeDiscussion
