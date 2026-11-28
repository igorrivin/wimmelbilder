import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite arithmetic for the supplied balanced-cut distribution.
    Cuts are the integers from ceil(m/3) to floor(2m/3). Crossing uses
    supplied LOCAL first/last occurrences. Exact cardinalities and finite
    double counting are checked; random sampling, conditional probability,
    tree-incidence acquisition and representation-size bounds are not. -/

/-- For m >= 2 this is the nonempty public set of admissible cuts. -/
def balancedCuts (m : ℕ) : Finset ℕ :=
  Finset.Icc ((m + 2) / 3) ((2 * m) / 3)

/-- The subtraction is taken after adding one to the upper endpoint,
    retaining the exact empty-interval convention for natural numbers. -/
theorem balanced_cut_card (m : ℕ) :
    (balancedCuts m).card = (2 * m) / 3 + 1 - (m + 2) / 3 := by
  simp [balancedCuts, Nat.card_Icc]

theorem balanced_cut_card_three (q : ℕ) :
    (balancedCuts (3 * q)).card = q + 1 := by
  rw [balanced_cut_card]
  omega

theorem balanced_cut_card_three_add_one (q : ℕ) :
    (balancedCuts (3 * q + 1)).card = q := by
  rw [balanced_cut_card]
  omega

theorem balanced_cut_card_three_add_two (q : ℕ) :
    (balancedCuts (3 * q + 2)).card = q + 1 := by
  rw [balanced_cut_card]
  omega

/-- Exact rounded lower bound, stronger than merely using natural m/4. -/
theorem balanced_cut_card_quarter (m : ℕ) (hm : 2 ≤ m) :
    m ≤ 4 * (balancedCuts m).card := by
  rw [balanced_cut_card]
  omega

theorem balanced_cut_nonempty (m : ℕ) (hm : 2 ≤ m) :
    (balancedCuts m).Nonempty := by
  have h := balanced_cut_card_quarter m hm
  apply Finset.card_pos.mp
  omega

/-- Both children are nonempty, strictly smaller, and have at most the
    rounded two-thirds size. This supplies the local height premise. -/
theorem balanced_cut_child_bounds (m c : ℕ) (hm : 2 ≤ m)
    (hc : c ∈ balancedCuts m) :
    1 ≤ c ∧ 1 ≤ m - c ∧ c < m ∧ m - c < m ∧
      c ≤ (2 * m) / 3 ∧ m - c ≤ (2 * m) / 3 := by
  have h := Finset.mem_Icc.mp hc
  omega

/-- Cuts that separate the supplied first and last local occurrences. -/
def crossingCuts (m first last : ℕ) : Finset ℕ :=
  (balancedCuts m).filter (fun c => first < c ∧ c ≤ last)

/-- Intersection of the cut interval with the exact crossing interval. -/
theorem crossing_cuts_eq_interval (m first last : ℕ) :
    crossingCuts m first last =
      Finset.Icc (max ((m + 2) / 3) (first + 1)) (min ((2 * m) / 3) last) := by
  ext c
  simp only [crossingCuts, balancedCuts, Finset.mem_filter, Finset.mem_Icc,
    max_le_iff, le_min_iff]
  omega

/-- Exact numerator of the uniform-cut crossing probability. No
    independence or probability-space construction is used. -/
theorem crossing_cut_card (m first last : ℕ) :
    (crossingCuts m first last).card =
      min ((2 * m) / 3) last + 1 - max ((m + 2) / 3) (first + 1) := by
  rw [crossing_cuts_eq_interval]
  simp [Nat.card_Icc]

theorem crossing_cut_card_le_total (m first last : ℕ) :
    (crossingCuts m first last).card ≤ (balancedCuts m).card := by
  exact Finset.card_le_card (Finset.filter_subset _ _)

/-- A local span of length last-first meets at most that many cut points. -/
theorem crossing_cut_card_le_span (m first last : ℕ) :
    (crossingCuts m first last).card ≤ last - first := by
  have hSubset : crossingCuts m first last ⊆ Finset.Icc (first + 1) last := by
    intro c hc
    have h := (Finset.mem_filter.mp hc).2
    apply Finset.mem_Icc.mpr
    omega
  have h := Finset.card_le_card hSubset
  rw [Nat.card_Icc] at h
  simpa only [Nat.add_sub_add_right] using h

/-- Division-free version of the span-over-number-of-cuts probability
    bound: crossing/K <= 4(last-first)/m for m >= 2. -/
theorem crossing_cut_scaled_bound (m first last : ℕ) (hm : 2 ≤ m) :
    m * (crossingCuts m first last).card ≤
      4 * (last - first) * (balancedCuts m).card := by
  have hCut := balanced_cut_card_quarter m hm
  have hSpan := crossing_cut_card_le_span m first last
  calc
    m * (crossingCuts m first last).card ≤
        (4 * (balancedCuts m).card) * (crossingCuts m first last).card :=
      Nat.mul_le_mul_right _ hCut
    _ ≤ (4 * (balancedCuts m).card) * (last - first) :=
      Nat.mul_le_mul_left _ hSpan
    _ = _ := by ac_rfl

/-- Exact weighted incidence double count. Dividing this equality by the
    positive cut count gives the uniform finite average formula, without
    any independence assumption about different variables' crossings. -/
theorem balanced_cut_weighted_double_count
    {I : Type*} (labels : Finset I) (first last weight : I → ℕ) (m : ℕ) :
    (∑ c ∈ balancedCuts m, ∑ i ∈ labels,
      if first i < c ∧ c ≤ last i then weight i else 0) =
      ∑ i ∈ labels, (crossingCuts m (first i) (last i)).card * weight i := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_filter]
  simp [crossingCuts]

#print axioms balanced_cut_card
#print axioms balanced_cut_card_three
#print axioms balanced_cut_card_three_add_one
#print axioms balanced_cut_card_three_add_two
#print axioms balanced_cut_card_quarter
#print axioms balanced_cut_nonempty
#print axioms balanced_cut_child_bounds
#print axioms crossing_cuts_eq_interval
#print axioms crossing_cut_card
#print axioms crossing_cut_card_le_span
#print axioms crossing_cut_scaled_bound
#print axioms balanced_cut_weighted_double_count

end SemiprimeDiscussion
