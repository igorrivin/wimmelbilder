import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite representation reuse: actual fibers induce size-biased weights,
which cancel reciprocal waiting costs. Source acquisition, random retries,
prime populations and retained-root laws are separate ordinary arguments. -/

section FiniteFibers
variable {X Y : Type*} [DecidableEq Y] [Fintype Y]

def representationFiber (P : Finset X) (label : X → Y) (y : Y) : Finset X :=
  P.filter (fun x => label x = y)

def representationCount (P : Finset X) (label : X → Y) (y : Y) : ℕ :=
  (representationFiber P label y).card

def representationWeight (P : Finset X) (label : X → Y) (y : Y) : ℚ :=
  (representationCount P label y : ℚ) / (P.card : ℚ)

def representationSupport (P : Finset X) (label : X → Y) : Finset Y :=
  Finset.univ.filter (fun y => representationCount P label y ≠ 0)

private theorem representation_count_sum (P : Finset X) (label : X → Y) :
    (∑ y, representationCount P label y) = P.card := by
  simpa [representationCount, representationFiber] using
    Finset.sum_card_fiberwise_eq_card_filter P Finset.univ label

/-- The uniform accepted-point measure has the actual fiber-size weights,
and those derived weights sum to one. -/
theorem representation_uniform_pushforward (P : Finset X) (label : X → Y)
    (hP : P.Nonempty) :
    (∀ y, (∑ _x ∈ representationFiber P label y, (1 : ℚ) / (P.card : ℚ)) =
      representationWeight P label y) ∧
    (∑ y, representationWeight P label y) = 1 := by
  have hZ : (P.card : ℚ) ≠ 0 := by
    exact_mod_cast (Finset.card_ne_zero.mpr hP)
  constructor
  · intro y
    simp [representationWeight, representationCount, Finset.sum_const,
      nsmul_eq_mul, div_eq_mul_inv]
  · have hsum : (∑ y, (representationCount P label y : ℚ)) = (P.card : ℚ) := by
      exact_mod_cast representation_count_sum P label
    simp only [representationWeight]
    simp_rw [div_eq_mul_inv]
    rw [← Finset.sum_mul, hsum, mul_inv_cancel₀ hZ]

/-- Reciprocal retry costs cancel against the derived size bias on every
nonempty fiber. A lower bound on total accepted points then gives an
explicit bound without a minimum-size assumption on each fiber. -/
theorem representation_reciprocal_wait_bound (P : Finset X) (label : X → Y)
    (proposalCost lower : ℚ) (hcost : 0 ≤ proposalCost)
    (hlower : 0 < lower) (hZ : lower ≤ (P.card : ℚ)) :
    (∑ y, representationWeight P label y *
        (proposalCost / (representationCount P label y : ℚ))) =
      proposalCost * (representationSupport P label).card / (P.card : ℚ) ∧
    (∑ y, representationWeight P label y *
        (proposalCost / (representationCount P label y : ℚ))) ≤
      proposalCost * Fintype.card Y / lower := by
  have hpoint (y : Y) :
      representationWeight P label y *
          (proposalCost / (representationCount P label y : ℚ)) =
        if representationCount P label y ≠ 0 then proposalCost / (P.card : ℚ)
          else 0 := by
    by_cases hy : representationCount P label y = 0
    · simp [representationWeight, hy]
    · have hyq : (representationCount P label y : ℚ) ≠ 0 := by exact_mod_cast hy
      simp only [representationWeight, ite_eq_left hy]
      exact div_mul_div_cancel₀' hyq _ _
  have heq :
      (∑ y, representationWeight P label y *
          (proposalCost / (representationCount P label y : ℚ))) =
        proposalCost * (representationSupport P label).card / (P.card : ℚ) := by
    simp_rw [hpoint]
    rw [← Finset.sum_filter]
    simp only [representationSupport, Finset.sum_const, nsmul_eq_mul,
      div_eq_mul_inv, mul_assoc, mul_comm, mul_left_comm]
  refine ⟨heq, ?_⟩
  rw [heq]
  have hcard : ((representationSupport P label).card : ℚ) ≤ Fintype.card Y := by
    exact_mod_cast Finset.card_le_card
      (Finset.filter_subset (fun y => representationCount P label y ≠ 0) Finset.univ)
  have hnum : proposalCost * (representationSupport P label).card ≤
      proposalCost * Fintype.card Y := mul_le_mul_of_nonneg_left hcard hcost
  have hpos : (0 : ℚ) < P.card := hlower.trans_le hZ
  calc
    proposalCost * (representationSupport P label).card / (P.card : ℚ) ≤
        (proposalCost * Fintype.card Y) / (P.card : ℚ) :=
      (div_le_div_iff_of_pos_right hpos).mpr hnum
    _ ≤ proposalCost * Fintype.card Y / lower :=
      div_le_div_of_nonneg_left (mul_nonneg hcost (Nat.cast_nonneg _)) hlower hZ

/-- At least half the induced mass lies on fibers at least half their
average size over the complete finite label type. -/
theorem representation_good_mass_half (P : Finset X) (label : X → Y)
    (hP : P.Nonempty) :
    (1 / 2 : ℚ) ≤
      ∑ y ∈ Finset.univ.filter (fun y =>
        (P.card : ℚ) / (2 * Fintype.card Y) ≤ representationCount P label y),
        representationWeight P label y := by
  obtain ⟨x, hx⟩ := hP
  have hYnat : 0 < Fintype.card Y := Fintype.card_pos_iff.mpr ⟨label x⟩
  have hY : (0 : ℚ) < Fintype.card Y := by exact_mod_cast hYnat
  have hZ : (0 : ℚ) < P.card := by exact_mod_cast Finset.card_pos.mpr ⟨x, hx⟩
  let good : Y → Prop := fun y =>
    (P.card : ℚ) / (2 * Fintype.card Y) ≤ representationCount P label y
  have hbound (y : Y) (hy : ¬ good y) :
      representationWeight P label y ≤ 1 / (2 * Fintype.card Y) := by
    have hy' : (representationCount P label y : ℚ) ≤
        (P.card : ℚ) / (2 * Fintype.card Y) := le_of_lt (lt_of_not_ge hy)
    unfold representationWeight
    calc
      (representationCount P label y : ℚ) / (P.card : ℚ) ≤
          ((P.card : ℚ) / (2 * Fintype.card Y)) / (P.card : ℚ) :=
        (div_le_div_iff_of_pos_right hZ).mpr hy'
      _ = 1 / (2 * Fintype.card Y) := by
        rw [div_right_comm, div_self (ne_of_gt hZ)]
  have hbad : (∑ y ∈ Finset.univ.filter (fun y => ¬ good y),
      representationWeight P label y) ≤ 1 / 2 := by
    calc
      (∑ y ∈ Finset.univ.filter (fun y => ¬ good y),
          representationWeight P label y) ≤
          ∑ _y ∈ Finset.univ.filter (fun y => ¬ good y),
            (1 : ℚ) / (2 * Fintype.card Y) :=
        Finset.sum_le_sum (fun y hy => hbound y (Finset.mem_filter.mp hy).2)
      _ ≤ (Fintype.card Y : ℚ) * (1 / (2 * Fintype.card Y)) := by
        rw [Finset.sum_const, nsmul_eq_mul]
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact_mod_cast Finset.card_le_card
          (Finset.filter_subset (fun y => ¬ good y) Finset.univ)
      _ = 1 / 2 := by
        rw [mul_one_div, mul_comm (2 : ℚ) (Fintype.card Y),
          div_mul_eq_div_div, div_self (ne_of_gt hY)]
  have htotal := (representation_uniform_pushforward P label ⟨x, hx⟩).2
  have hsplit := Finset.sum_filter_add_sum_filter_not Finset.univ good
    (representationWeight P label)
  rw [htotal] at hsplit
  change (1 / 2 : ℚ) ≤ ∑ y ∈ Finset.univ.filter good, representationWeight P label y
  linarith

omit [Fintype Y] in
/-- A uniform proposal pool loses exactly the previously used elements
of the actual fiber. The supplied population/depletion inequalities then
derive its residual success-mass bound. -/
theorem representation_distinct_success_bound [DecidableEq X]
    (P : Finset X) (label : X → Y) (y : Y)
    (proposal used : Finset X) (threshold : ℚ)
    (hproposal : proposal.Nonempty)
    (hpool : representationFiber P label y ⊆ proposal)
    (hused : used ⊆ representationFiber P label y)
    (hthreshold : threshold ≤ (representationCount P label y : ℚ))
    (hdepletion : 2 * (used.card : ℚ) ≤ threshold) :
    (proposal.filter (fun x => x ∈ P ∧ label x = y ∧ x ∉ used)).card =
        representationCount P label y - used.card ∧
      threshold / (2 * (proposal.card : ℚ)) ≤
        ((proposal.filter (fun x => x ∈ P ∧ label x = y ∧ x ∉ used)).card : ℚ) /
          (proposal.card : ℚ) := by
  have hset : proposal.filter (fun x => x ∈ P ∧ label x = y ∧ x ∉ used) =
      representationFiber P label y \ used := by
    ext x
    constructor
    · intro hx
      obtain ⟨_, hxP, hxy, hxU⟩ := Finset.mem_filter.mp hx
      exact Finset.mem_sdiff.mpr ⟨Finset.mem_filter.mpr ⟨hxP, hxy⟩, hxU⟩
    · intro hx
      obtain ⟨hxf, hxU⟩ := Finset.mem_sdiff.mp hx
      obtain ⟨hxP, hxy⟩ := Finset.mem_filter.mp hxf
      exact Finset.mem_filter.mpr ⟨hpool hxf, hxP, hxy, hxU⟩
  have hcard := Finset.card_sdiff_of_subset hused
  have hle : used.card ≤ representationCount P label y := Finset.card_le_card hused
  have hpos : (0 : ℚ) < proposal.card := by exact_mod_cast Finset.card_pos.mpr hproposal
  rw [hset, hcard]
  refine ⟨rfl, ?_⟩
  change threshold / (2 * (proposal.card : ℚ)) ≤
    ((representationCount P label y - used.card : ℕ) : ℚ) / (proposal.card : ℚ)
  rw [Nat.cast_sub hle, ← div_div]
  apply (div_le_div_iff_of_pos_right hpos).mpr
  linarith

end FiniteFibers

#print axioms representation_uniform_pushforward
#print axioms representation_reciprocal_wait_bound
#print axioms representation_good_mass_half
#print axioms representation_distinct_success_bound

end SemiprimeDiscussion
