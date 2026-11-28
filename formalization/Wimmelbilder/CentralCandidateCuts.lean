import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Candidate ranks are grouped into the actual retained source cells.
Every supplied block has at least two candidate integers.  This module
counts cuts which split a block, not merely new physical integer endpoints.
Arithmetic point cleanup, sampling costs and useful readout remain separate. -/

def candidateBlockPrefix (size : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | i + 1 => candidateBlockPrefix size i + size i

def candidateBlockBoundary (size : ℕ → ℕ) (blocks rank : ℕ) : Prop :=
  ∃ i ≤ blocks, candidateBlockPrefix size i = rank

def centralCutLow (mass : ℕ) : ℕ := (mass + 2) / 3
def centralCutHigh (mass : ℕ) : ℕ := 2 * mass / 3
def centralCutCount (mass : ℕ) : ℕ :=
  centralCutHigh mass + 1 - centralCutLow mass

noncomputable def newCentralCutOffsets (size : ℕ → ℕ) (blocks : ℕ) : Finset ℕ := by
  classical
  let mass := candidateBlockPrefix size blocks
  exact (Finset.range (centralCutCount mass)).filter
    (fun i => ¬ candidateBlockBoundary size blocks (centralCutLow mass + i))

/-- Distinct cumulative boundaries of non-singleton blocks are separated
by at least two ranks. This follows from the actual prefix recurrence. -/
theorem candidate_block_prefix_gap
    (size : ℕ → ℕ) (blocks : ℕ) (hsize : ∀ i < blocks, 2 ≤ size i)
    {i j : ℕ} (hij : i < j) (hj : j ≤ blocks) :
    candidateBlockPrefix size i + 2 ≤ candidateBlockPrefix size j := by
  induction j with
  | zero => omega
  | succ j ih =>
      rw [candidateBlockPrefix]
      have hs := hsize j (by omega)
      by_cases heq : i = j
      · subst i
        omega
      · have hp := ih (by omega) (by omega)
        omega

/-- No two consecutive ranks are both existing source boundaries. -/
theorem candidate_block_boundaries_not_adjacent
    (size : ℕ → ℕ) (blocks : ℕ) (hsize : ∀ i < blocks, 2 ≤ size i)
    (rank : ℕ) :
    ¬ (candidateBlockBoundary size blocks rank ∧
      candidateBlockBoundary size blocks (rank + 1)) := by
  rintro ⟨⟨i, hi, heqi⟩, ⟨j, hj, heqj⟩⟩
  rcases lt_trichotomy i j with hij | hij | hij
  · have hg := candidate_block_prefix_gap size blocks hsize hij hj
    omega
  · subst j
    omega
  · have hg := candidate_block_prefix_gap size blocks hsize hij hi
    omega

/-- An internal rank which is not a cumulative boundary lies strictly
inside one actual source block. No probabilistic premise is used. -/
theorem candidate_rank_splits_block
    (size : ℕ → ℕ) (blocks rank : ℕ) (hpos : 0 < rank)
    (hlt : rank < candidateBlockPrefix size blocks)
    (hnew : ¬ candidateBlockBoundary size blocks rank) :
    ∃ i < blocks, candidateBlockPrefix size i < rank ∧
      rank < candidateBlockPrefix size (i + 1) := by
  induction blocks with
  | zero => simp [candidateBlockPrefix] at hlt
  | succ blocks ih =>
      by_cases hpre : rank < candidateBlockPrefix size blocks
      · obtain ⟨i, hi, hleft, hright⟩ := ih hpre (by
          rintro ⟨j, hj, heq⟩
          exact hnew ⟨j, by omega, heq⟩)
        exact ⟨i, by omega, hleft, hright⟩
      · have hne : candidateBlockPrefix size blocks ≠ rank := by
          intro heq
          exact hnew ⟨blocks, by omega, heq⟩
        exact ⟨blocks, by omega, by omega, hlt⟩

/-- A split rank gives two positive child masses whose sum is exactly
the mass of the source block it splits. -/
theorem candidate_block_split_masses
    (size : ℕ → ℕ) (i rank : ℕ)
    (hl : candidateBlockPrefix size i < rank)
    (hr : rank < candidateBlockPrefix size (i + 1)) :
    0 < rank - candidateBlockPrefix size i ∧
      0 < candidateBlockPrefix size (i + 1) - rank ∧
      (rank - candidateBlockPrefix size i) +
        (candidateBlockPrefix size (i + 1) - rank) = size i := by
  rw [candidateBlockPrefix] at hr ⊢
  omega

/-- A nonconsecutive predicate occupies at most half, rounded up, of any
initial rank range. The statement counts an actual filtered finite set. -/
theorem nonadjacent_rank_card_le
    (forbidden : ℕ → Prop) [DecidablePred forbidden] (length : ℕ)
    (hgap : ∀ i, ¬ (forbidden i ∧ forbidden (i + 1))) :
    ((Finset.range length).filter forbidden).card ≤ (length + 1) / 2 := by
  have hsum : ∀ n : ℕ, (∑ i ∈ Finset.range n, if forbidden i then 1 else 0) ≤
      (n + 1) / 2 := by
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
        rcases n with _ | n
        · simp
        rcases n with _ | n
        · by_cases hzero : forbidden 0 <;> simp [hzero]
        have hp := ih n (by omega)
        have hpair : (if forbidden n then (1 : ℕ) else 0) +
            (if forbidden (n + 1) then 1 else 0) ≤ 1 := by
          by_cases hfirst : forbidden n
          · have hsecond : ¬ forbidden (n + 1) := fun hs => hgap n ⟨hfirst, hs⟩
            simp [hfirst, hsecond]
          · by_cases hsecond : forbidden (n + 1) <;> simp [hfirst, hsecond]
        rw [Finset.sum_range_succ, Finset.sum_range_succ]
        omega
  simpa only [Finset.card_eq_sum_ones, Finset.sum_filter] using hsum length

theorem nonadjacent_rank_complement_card_ge
    (forbidden : ℕ → Prop) [DecidablePred forbidden] (length : ℕ)
    (hgap : ∀ i, ¬ (forbidden i ∧ forbidden (i + 1))) :
    length / 2 ≤ ((Finset.range length).filter (fun i => ¬ forbidden i)).card := by
  have hu := nonadjacent_rank_card_le forbidden length hgap
  have ht := Finset.card_filter_add_card_filter_not (s := Finset.range length) forbidden
  rw [Finset.card_range] at ht
  omega

/-- Both sides of every central cut have between one third and two
thirds of the exact integer candidate mass, with integral rounding. -/
theorem central_candidate_cut_balance
    (mass rank : ℕ) (hm : 2 ≤ mass)
    (hl : centralCutLow mass ≤ rank) (hu : rank ≤ centralCutHigh mass) :
    1 ≤ rank ∧ rank < mass ∧ mass ≤ 3 * rank ∧ 3 * rank ≤ 2 * mass ∧
      mass ≤ 3 * (mass - rank) ∧ 3 * (mass - rank) ≤ 2 * mass := by
  unfold centralCutLow at hl
  unfold centralCutHigh at hu
  omega

theorem central_candidate_pool_nonempty (mass : ℕ) (hm : 4 ≤ mass) :
    1 ≤ centralCutCount mass := by
  unfold centralCutCount centralCutHigh centralCutLow
  omega

theorem central_candidate_pool_two (mass : ℕ) (hm : 5 ≤ mass) :
    2 ≤ centralCutCount mass := by
  unfold centralCutCount centralCutHigh centralCutLow
  omega

/-- Offset representation of the central rank interval has no extra
or missing ranks. -/
theorem central_candidate_offset_iff
    (mass rank : ℕ) (_hm : 4 ≤ mass) :
    centralCutLow mass ≤ rank ∧ rank ≤ centralCutHigh mass ↔
      ∃ i < centralCutCount mass, rank = centralCutLow mass + i := by
  unfold centralCutCount centralCutLow centralCutHigh
  constructor
  · intro h
    refine ⟨rank - (mass + 2) / 3, ?_, ?_⟩ <;> omega
  · rintro ⟨i, hi, heq⟩
    omega

/-- At least half, rounded down, of the central rank pool splits a
retained source block. -/
theorem new_central_cut_card_ge_half
    (size : ℕ → ℕ) (blocks : ℕ) (hsize : ∀ i < blocks, 2 ≤ size i) :
    centralCutCount (candidateBlockPrefix size blocks) / 2 ≤
      (newCentralCutOffsets size blocks).card := by
  classical
  unfold newCentralCutOffsets
  apply nonadjacent_rank_complement_card_ge
  intro i
  simpa only [Nat.add_assoc] using candidate_block_boundaries_not_adjacent
    size blocks hsize (centralCutLow (candidateBlockPrefix size blocks) + i)

/-- The exact finite cardinal inequality behind the at-least-one-third
new-cut probability. Mass four is deliberately excluded. -/
theorem new_central_cut_card_one_third
    (size : ℕ → ℕ) (blocks : ℕ) (hsize : ∀ i < blocks, 2 ≤ size i)
    (hm : 5 ≤ candidateBlockPrefix size blocks) :
    centralCutCount (candidateBlockPrefix size blocks) ≤
      3 * (newCentralCutOffsets size blocks).card := by
  have hp := new_central_cut_card_ge_half size blocks hsize
  have ht := central_candidate_pool_two (candidateBlockPrefix size blocks) hm
  omega

theorem new_central_cut_exists
    (size : ℕ → ℕ) (blocks : ℕ) (hsize : ∀ i < blocks, 2 ≤ size i)
    (hm : 5 ≤ candidateBlockPrefix size blocks) :
    ∃ rank, centralCutLow (candidateBlockPrefix size blocks) ≤ rank ∧
      rank ≤ centralCutHigh (candidateBlockPrefix size blocks) ∧
      ¬ candidateBlockBoundary size blocks rank := by
  classical
  have hc := new_central_cut_card_one_third size blocks hsize hm
  have ht := central_candidate_pool_two (candidateBlockPrefix size blocks) hm
  have hne : (newCentralCutOffsets size blocks).Nonempty := by
    apply Finset.card_pos.mp
    omega
  obtain ⟨i, hi⟩ := hne
  have hh := Finset.mem_filter.mp hi
  have hi' : i < centralCutCount (candidateBlockPrefix size blocks) :=
    Finset.mem_range.mp hh.1
  have hr := (central_candidate_offset_iff (candidateBlockPrefix size blocks)
    (centralCutLow (candidateBlockPrefix size blocks) + i) (by omega)).mpr
    ⟨i, hi', rfl⟩
  exact ⟨_, hr.1, hr.2, hh.2⟩

#print axioms candidate_block_prefix_gap
#print axioms candidate_block_boundaries_not_adjacent
#print axioms candidate_rank_splits_block
#print axioms candidate_block_split_masses
#print axioms nonadjacent_rank_card_le
#print axioms nonadjacent_rank_complement_card_ge
#print axioms central_candidate_cut_balance
#print axioms central_candidate_pool_nonempty
#print axioms central_candidate_pool_two
#print axioms central_candidate_offset_iff
#print axioms new_central_cut_card_ge_half
#print axioms new_central_cut_card_one_third
#print axioms new_central_cut_exists

end SemiprimeDiscussion
