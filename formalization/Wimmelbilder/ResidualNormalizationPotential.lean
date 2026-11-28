import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A numerical potential for a supplied residual-normalization trace.
P is width-weighted output incidence mass and R is active object count.
Their interpretation, mask acquisition, administrative passes and terminal
query evaluation are not formalized by these natural-number inequalities. -/

/-- Twice the incidence mass pays for a possible one-object increase. -/
def residualNormalizationPotential (P R : ℕ) : ℕ := 2 * P + R

/-- A strict mass drop remains progress even if a fusion creates one
additional active descriptor. -/
theorem residual_potential_mass_drop
    (P P' R R' : ℕ) (hP : P' < P) (hR : R' ≤ R + 1) :
    residualNormalizationPotential P' R' <
      residualNormalizationPotential P R := by
  unfold residualNormalizationPotential
  omega

/-- A duplicate merge may preserve incidence mass, but a strict object
drop still decreases the combined potential. -/
theorem residual_potential_object_drop
    (P P' R R' : ℕ) (hP : P' ≤ P) (hR : R' < R) :
    residualNormalizationPotential P' R' <
      residualNormalizationPotential P R := by
  unfold residualNormalizationPotential
  omega

/-- Either supplied structural transition suffices; no strict decrease
is asserted for a width-preserving administrative pass. -/
theorem residual_potential_structural_step
    (P P' R R' : ℕ)
    (h : (P' < P ∧ R' ≤ R + 1) ∨ (P' ≤ P ∧ R' < R)) :
    residualNormalizationPotential P' R' <
      residualNormalizationPotential P R := by
  rcases h with ⟨hP, hR⟩ | ⟨hP, hR⟩
  · exact residual_potential_mass_drop P P' R R' hP hR
  · exact residual_potential_object_drop P P' R R' hP hR

/-- Exact fusion mass accounting without truncated subtraction. The two
parents have width t+1 and output counts rA+g and rB+g; their disjoint
remainders retain that width and common outputs move to width t. -/
theorem complementary_fusion_mass_balance (t rA rB g : ℕ) :
    (t + 1) * ((rA + g) + (rB + g)) =
      ((t + 1) * (rA + rB) + t * g) + (t + 2) * g := by
  ring

/-- Nonempty common output support makes this mass loss strictly positive.
The theorem also includes an arbitrary unchanged external mass. -/
theorem complementary_fusion_mass_strict (outside t rA rB g : ℕ)
    (hg : 0 < g) :
    outside + ((t + 1) * (rA + rB) + t * g) <
      outside + (t + 1) * ((rA + g) + (rB + g)) := by
  rw [complementary_fusion_mass_balance]
  have hLoss : 0 < (t + 2) * g := Nat.mul_pos (by omega) hg
  omega

/-- The concrete partial-vector fusion decreases combined potential when
its at-most-three children replace two parents. -/
theorem complementary_fusion_potential_drop
    (outside t rA rB g R R' : ℕ) (hg : 0 < g) (hR : R' ≤ R + 1) :
    residualNormalizationPotential
        (outside + ((t + 1) * (rA + rB) + t * g)) R' <
      residualNormalizationPotential
        (outside + (t + 1) * ((rA + g) + (rB + g))) R := by
  exact residual_potential_mass_drop _ _ _ _
    (complementary_fusion_mass_strict outside t rA rB g hg) hR

/-- A finite strictly decreasing natural-valued trace pays at least one
unit per step, retaining the final nonnegative potential in the bound. -/
theorem strict_nat_trace_budget (value : ℕ → ℕ) (n : ℕ)
    (hStep : ∀ i < n, value (i + 1) < value i) :
    n + value n ≤ value 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hPrefix : ∀ i < n, value (i + 1) < value i :=
      fun i hi => hStep i (by omega)
    have hPrevious := ih hPrefix
    have hLast := hStep n (by omega)
    omega

/-- Finite structural trace bound for the supplied P/R transition rules. -/
theorem residual_structural_trace_budget (P R : ℕ → ℕ) (n : ℕ)
    (hStep : ∀ i < n,
      (P (i + 1) < P i ∧ R (i + 1) ≤ R i + 1) ∨
      (P (i + 1) ≤ P i ∧ R (i + 1) < R i)) :
    n + residualNormalizationPotential (P n) (R n) ≤
      residualNormalizationPotential (P 0) (R 0) := by
  apply strict_nat_trace_budget
  intro i hi
  exact residual_potential_structural_step _ _ _ _ (hStep i hi)

/-- Administrative events can be interspersed if the potential never
increases. Only the marked, strictly decreasing events are counted. -/
theorem marked_nat_trace_budget
    (value : ℕ → ℕ) (marked : ℕ → Prop) [DecidablePred marked] (n : ℕ)
    (hMono : ∀ i < n, value (i + 1) ≤ value i)
    (hStrict : ∀ i < n, marked i → value (i + 1) < value i) :
    (∑ i ∈ Finset.range n, if marked i then 1 else 0) + value n ≤ value 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hPrevious := ih
      (fun i hi => hMono i (by omega))
      (fun i hi hm => hStrict i (by omega) hm)
    rw [Finset.sum_range_succ]
    by_cases hMarked : marked n
    · rw [if_pos hMarked]
      have hLast := hStrict n (by omega) hMarked
      omega
    · rw [if_neg hMarked]
      have hLast := hMono n (by omega)
      omega

/-- The supplied initial family bound P0≤R0*q*m gives an explicit
polynomial structural-step ceiling. This does not count administrative
work, bit operations, or terminal query evaluation. -/
theorem residual_structural_step_bound (P R : ℕ → ℕ) (n q m : ℕ)
    (hStep : ∀ i < n,
      (P (i + 1) < P i ∧ R (i + 1) ≤ R i + 1) ∨
      (P (i + 1) ≤ P i ∧ R (i + 1) < R i))
    (hInitial : P 0 ≤ R 0 * q * m) :
    n ≤ 2 * (R 0 * q * m) + R 0 := by
  have hBudget := residual_structural_trace_budget P R n hStep
  have hMass := Nat.mul_le_mul_left 2 hInitial
  unfold residualNormalizationPotential at hBudget
  omega

#print axioms residual_potential_mass_drop
#print axioms residual_potential_object_drop
#print axioms residual_potential_structural_step
#print axioms complementary_fusion_mass_balance
#print axioms complementary_fusion_mass_strict
#print axioms complementary_fusion_potential_drop
#print axioms strict_nat_trace_budget
#print axioms residual_structural_trace_budget
#print axioms marked_nat_trace_budget
#print axioms residual_structural_step_bound

end SemiprimeDiscussion
