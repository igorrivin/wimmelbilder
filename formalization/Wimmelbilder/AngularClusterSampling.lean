import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Finite counting for the angular-cell sampler. Cell occupancies and
eligible occupancies are literal natural numbers; the low-density and
small-cell masses are derived from their actual filtered sums.
The optional point instantiation uses actual Finset fibers.
No probability, prime-supply or runtime claim is an assumption or
conclusion of this module. -/

section Counts

variable {C : Type*} [Fintype C]

def angularEligibleTotal (a : C → ℕ) : ℕ := ∑ c, a c

def angularPointTotal (M : C → ℕ) : ℕ := ∑ c, M c

def angularCellMass (a : C → ℕ) (S : Finset C) : ℕ := ∑ c ∈ S, a c

def angularLowCells (a M : C → ℕ) : Finset C :=
  Finset.univ.filter fun c =>
    2 * a c * angularPointTotal M < angularEligibleTotal a * M c

def angularSmallCells (a : C → ℕ) (m : ℕ) : Finset C :=
  Finset.univ.filter fun c => a c < 2 * m

def angularGoodCells (a M : C → ℕ) (m : ℕ) : Finset C :=
  Finset.univ.filter fun c =>
    angularEligibleTotal a * M c ≤ 2 * a c * angularPointTotal M ∧
      2 * m ≤ a c

/-- An actual filtered partition accounts for the whole eligible mass. -/
theorem angular_mass_partition (a : C → ℕ) (p : C → Prop)
    [DecidablePred p] :
    angularCellMass a (Finset.univ.filter p) +
        angularCellMass a (Finset.univ.filter fun c => ¬p c) =
      angularEligibleTotal a := by
  classical
  exact Finset.sum_filter_add_sum_filter_not Finset.univ p a

/-- Restricting the cells cannot increase their actual natural mass. -/
theorem angular_cell_mass_le_total (a : C → ℕ) (S : Finset C) :
    angularCellMass a S ≤ angularEligibleTotal a := by
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S)
    (fun _ _ _ => Nat.zero_le _)

/-- Eligible occupancies below total occupancies also give the total bound. -/
theorem angular_eligible_total_le (a M : C → ℕ) (h : ∀ c, a c ≤ M c) :
    angularEligibleTotal a ≤ angularPointTotal M :=
  Finset.sum_le_sum fun c _ => h c

/-- Low-density cells consume at most half of the eligible mass.
The conclusion is proved from the literal inequalities in their filter. -/
theorem angular_low_density_mass (a M : C → ℕ) (h : ∀ c, a c ≤ M c) :
    2 * angularCellMass a (angularLowCells a M) ≤ angularEligibleTotal a := by
  have hET := angular_eligible_total_le a M h
  by_cases hT : angularPointTotal M = 0
  · have hE : angularEligibleTotal a = 0 := by omega
    have hmass := angular_cell_mass_le_total a (angularLowCells a M)
    omega
  · have hTp : 0 < angularPointTotal M := Nat.pos_of_ne_zero hT
    have hsum :
        (2 * angularCellMass a (angularLowCells a M)) * angularPointTotal M ≤
          angularEligibleTotal a *
            angularCellMass M (angularLowCells a M) := by
      have hi :
          (∑ c ∈ angularLowCells a M, 2 * a c * angularPointTotal M) ≤
            ∑ c ∈ angularLowCells a M, angularEligibleTotal a * M c := by
        apply Finset.sum_le_sum
        intro c hc
        exact Nat.le_of_lt (Finset.mem_filter.mp hc).2
      simpa only [angularCellMass, Finset.sum_mul, Finset.mul_sum, mul_assoc] using hi
    have hM := angular_cell_mass_le_total M (angularLowCells a M)
    have hbound :
        (2 * angularCellMass a (angularLowCells a M)) * angularPointTotal M ≤
          angularEligibleTotal a * angularPointTotal M :=
      hsum.trans (Nat.mul_le_mul_left _ hM)
    exact Nat.le_of_mul_le_mul_right hbound hTp

/-- Small cells have a mass bound derived from their actual occupancies. -/
theorem angular_small_cell_mass (a : C → ℕ) (m : ℕ) :
    angularCellMass a (angularSmallCells a m) ≤ 2 * m * Fintype.card C := by
  calc
    angularCellMass a (angularSmallCells a m) ≤
        ∑ _c ∈ angularSmallCells a m, 2 * m := by
      apply Finset.sum_le_sum
      intro c hc
      exact Nat.le_of_lt (Finset.mem_filter.mp hc).2
    _ = (angularSmallCells a m).card * (2 * m) := by simp
    _ ≤ Fintype.card C * (2 * m) :=
      Nat.mul_le_mul_right _ (Finset.card_le_card (Finset.subset_univ _))
    _ = 2 * m * Fintype.card C := Nat.mul_comm _ _

/-- Every cell is accounted for by good, low-density or small cells.
Overlap in the two bad filters is harmless and is not treated as disjoint. -/
theorem angular_mass_cover (a M : C → ℕ) (m : ℕ) :
    angularEligibleTotal a ≤
      angularCellMass a (angularGoodCells a M m) +
        angularCellMass a (angularLowCells a M) +
        angularCellMass a (angularSmallCells a m) := by
  simp only [angularCellMass, angularGoodCells,
    angularLowCells, angularSmallCells, Finset.sum_filter]
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  change (∑ c, a c) ≤ _
  apply Finset.sum_le_sum
  intro c _
  split_ifs <;> omega

/-- The actual good-cell eligible mass is at least one quarter of the total. -/
theorem angular_good_quarter_mass (a M : C → ℕ) (m : ℕ)
    (h : ∀ c, a c ≤ M c)
    (hsize : 8 * m * Fintype.card C ≤ angularEligibleTotal a) :
    angularEligibleTotal a ≤ 4 * angularCellMass a (angularGoodCells a M m) := by
  have hlow := angular_low_density_mass a M h
  have hsmall := angular_small_cell_mass a m
  have hcover := angular_mass_cover a M m
  nlinarith

/-- Removing at most m previous selections leaves at least half of a
cell having at least 2m eligible points. -/
theorem angular_remaining_half (a m r : ℕ) (hr : r ≤ m) (ha : 2 * m ≤ a) :
    a / 2 ≤ a - r ∧ a ≤ 2 * (a - r) := by
  omega

/-- The remaining-point density bound is literal cross multiplication. -/
theorem angular_remaining_density (E T a M m r : ℕ)
    (hdensity : E * M ≤ 2 * a * T)
    (hr : r ≤ m) (ha : 2 * m ≤ a) :
    E * M ≤ 4 * T * (a - r) := by
  have hhalf := (angular_remaining_half a m r hr ha).2
  have hmul := Nat.mul_le_mul_left (2 * T) hhalf
  nlinarith

/-- A membership proof in the actual good-cell filter supplies the
remaining-point inequality without an assumed density oracle. -/
theorem angular_good_cell_remaining (a M : C → ℕ) (m r : ℕ) (c : C)
    (hc : c ∈ angularGoodCells a M m) (hr : r ≤ m) :
    angularEligibleTotal a * M c ≤
      4 * angularPointTotal M * (a c - r) := by
  obtain ⟨hd, hs⟩ := (Finset.mem_filter.mp hc).2
  exact angular_remaining_density _ _ _ _ _ _ hd hr hs

end Counts

section ActualFibers

variable {X C : Type*} [DecidableEq C]

def angularFiberCount (Ω : Finset X) (cell : X → C) (c : C) : ℕ :=
  (Ω.filter fun x => cell x = c).card

/-- The total is derived from actual finite point fibers of the cell map. -/
theorem angular_fiber_total [Fintype C] (Ω : Finset X) (cell : X → C) :
    angularEligibleTotal (angularFiberCount Ω cell) = Ω.card := by
  exact (Finset.card_eq_sum_card_fiberwise
    (s := Ω) (t := Finset.univ) (f := cell) (by intro x hx; simp)).symm

/-- An actual eligible subset gives each required occupancy inequality. -/
theorem angular_fiber_mono (Ω A : Finset X) (cell : X → C) (hA : A ⊆ Ω) :
    ∀ c, angularFiberCount A cell c ≤ angularFiberCount Ω cell c := by
  intro c
  exact Finset.card_le_card (Finset.filter_subset_filter _ hA)

/-- The quarter-mass theorem instantiated with actual points and an
actual eligible subset, including the derived total and cell bounds. -/
theorem angular_fiber_good_quarter_mass [Fintype C] (Ω A : Finset X) (cell : X → C)
    (m : ℕ) (hA : A ⊆ Ω) (hsize : 8 * m * Fintype.card C ≤ A.card) :
    A.card ≤ 4 * angularCellMass (angularFiberCount A cell)
      (angularGoodCells (angularFiberCount A cell) (angularFiberCount Ω cell) m) := by
  have hs : 8 * m * Fintype.card C ≤ angularEligibleTotal (angularFiberCount A cell) := by
    simpa only [angular_fiber_total] using hsize
  have ht := angular_good_quarter_mass (angularFiberCount A cell)
    (angularFiberCount Ω cell) m (angular_fiber_mono Ω A cell hA) hs
  simpa only [angular_fiber_total] using ht

end ActualFibers

#print axioms angular_mass_partition
#print axioms angular_cell_mass_le_total
#print axioms angular_eligible_total_le
#print axioms angular_low_density_mass
#print axioms angular_small_cell_mass
#print axioms angular_mass_cover
#print axioms angular_good_quarter_mass
#print axioms angular_remaining_half
#print axioms angular_remaining_density
#print axioms angular_good_cell_remaining
#print axioms angular_fiber_total
#print axioms angular_fiber_mono
#print axioms angular_fiber_good_quarter_mass

end SemiprimeDiscussion
