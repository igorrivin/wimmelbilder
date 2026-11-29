import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite dimension-potential accounting for a supplied descent trace.
A stage first acquires a(i) new independent dimensions, then removes r(i),
so d(i+1)+r(i)=d(i)+a(i). The rank interpretation, actual kernel bases,
root certificates, descriptors and runtime are not acquired here. -/

/-- Exact one-step square balance, including newly acquired dimensions. -/
theorem kernel_dimension_step_square (d next r a : ℕ)
    (h : next + r = d + a) :
    2 * r * next + r ^ 2 + next ^ 2 = d ^ 2 + 2 * d * a + a ^ 2 := by
  calc
    2 * r * next + r ^ 2 + next ^ 2 = (next + r) ^ 2 := by ring
    _ = (d + a) ^ 2 := by rw [h]
    _ = d ^ 2 + 2 * d * a + a ^ 2 := by ring

/-- Total removed dimensions plus the retained dimension equal all
initial and newly acquired independent dimensions. -/
theorem kernel_dimension_mass_telescope
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i) :
    (∑ i ∈ Finset.range n, r i) + d n =
      d 0 + ∑ i ∈ Finset.range n, a i := by
  induction n with
  | zero => simp
  | succ n ih =>
      have hp := ih (fun i hi => h i (by omega))
      have hs := h n (by omega)
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      omega

theorem kernel_dimension_le_acquired
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i) :
    d n ≤ d 0 + ∑ i ∈ Finset.range n, a i := by
  have hm := kernel_dimension_mass_telescope d r a n h
  omega

/-- The exact square telescope retains the additional sum of squared
rank drops. No strictly-positive-drop premise is required. -/
theorem kernel_dimension_square_telescope
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i) :
    2 * (∑ i ∈ Finset.range n, r i * d (i+1)) +
      (∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2 =
      (d 0) ^ 2 +
        ∑ i ∈ Finset.range n, (2 * d i * a i + (a i) ^ 2) := by
  induction n with
  | zero => simp
  | succ n ih =>
      have hp := ih (fun i hi => h i (by omega))
      have hs := kernel_dimension_step_square (d n) (d (n+1)) (r n) (a n)
        (h n (by omega))
      simp only [Nat.mul_assoc] at hs
      rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ]
      simp only [Nat.mul_assoc] at hp ⊢
      omega

/-- Acquisition credits are bounded by the square of the cumulative
acquired dimension, not merely by the last retained dimension. -/
theorem kernel_dimension_credit_bound
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i) :
    (d 0) ^ 2 +
        (∑ i ∈ Finset.range n, (2 * d i * a i + (a i) ^ 2)) ≤
      (d 0 + ∑ i ∈ Finset.range n, a i) ^ 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
      have hpre : ∀ i < n, d (i+1) + r i = d i + a i :=
        fun i hi => h i (by omega)
      have hp := ih hpre
      have hd := kernel_dimension_le_acquired d r a n hpre
      have hm := Nat.mul_le_mul_right (a n) (Nat.mul_le_mul_left 2 hd)
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      have hs :
          (d 0 + ((∑ i ∈ Finset.range n, a i) + a n)) ^ 2 =
            (d 0 + ∑ i ∈ Finset.range n, a i) ^ 2 +
            2 * (d 0 + ∑ i ∈ Finset.range n, a i) * a n + (a n) ^ 2 := by
        ring
      rw [hs]
      omega

/-- A supplied mixed-incidence count bounded at each stage by r*d_next
has a quadratic total budget in all acquired independent dimensions. -/
theorem kernel_mixed_incidence_budget
    (d r a incidence : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (hi : ∀ i < n, incidence i ≤ r i * d (i+1)) :
    2 * (∑ i ∈ Finset.range n, incidence i) +
      (∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2 ≤
      (d 0 + ∑ i ∈ Finset.range n, a i) ^ 2 := by
  have ht := kernel_dimension_square_telescope d r a n h
  have hc := kernel_dimension_credit_bound d r a n h
  have hs : (∑ i ∈ Finset.range n, incidence i) ≤
      ∑ i ∈ Finset.range n, r i * d (i+1) :=
    Finset.sum_le_sum (fun i hin => hi i (Finset.mem_range.mp hin))
  omega

/-- Other stage work remains a separate sum. Only the supplied per-
incidence charge is paid by this dimension potential. -/
theorem kernel_mixed_cost_budget
    (d r a incidence cost other : ℕ → ℕ) (unit n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (hi : ∀ i < n, incidence i ≤ r i * d (i+1))
    (hc : ∀ i < n, cost i ≤ other i + unit * incidence i) :
    2 * (∑ i ∈ Finset.range n, cost i) +
      unit * ((∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2) ≤
      2 * (∑ i ∈ Finset.range n, other i) +
        unit * (d 0 + ∑ i ∈ Finset.range n, a i) ^ 2 := by
  have hb := kernel_mixed_incidence_budget d r a incidence n h hi
  have hs := Finset.sum_le_sum (fun i (hin : i ∈ Finset.range n) =>
    hc i (Finset.mem_range.mp hin))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at hs
  calc
    2 * (∑ i ∈ Finset.range n, cost i) +
        unit * ((∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2) ≤
      2 * ((∑ i ∈ Finset.range n, other i) +
          unit * (∑ i ∈ Finset.range n, incidence i)) +
        unit * ((∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2) :=
      Nat.add_le_add_right (Nat.mul_le_mul_left 2 hs) _
    _ = 2 * (∑ i ∈ Finset.range n, other i) +
        unit * (2 * (∑ i ∈ Finset.range n, incidence i) +
          (∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2) := by ring
    _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_left unit hb) _

/-- Without acquisition, the removed dimensions telescope exactly. -/
theorem kernel_dimension_no_acquisition_mass
    (d r : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i) :
    (∑ i ∈ Finset.range n, r i) + d n = d 0 := by
  simpa using kernel_dimension_mass_telescope d r (fun _ => 0) n
    (fun i hi => by simpa using h i hi)

/-- Without acquisition, twice the mixed mass plus the squared-drop
remainder and final square equal the initial square exactly. -/
theorem kernel_dimension_no_acquisition_square
    (d r : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i) :
    2 * (∑ i ∈ Finset.range n, r i * d (i+1)) +
      (∑ i ∈ Finset.range n, (r i) ^ 2) + (d n) ^ 2 = (d 0) ^ 2 := by
  simpa using kernel_dimension_square_telescope d r (fun _ => 0) n
    (fun i hi => by simpa using h i hi)

/-- Positive-rank steps are also bounded by cumulative acquired
dimensions. Arbitrarily many zero-drop administrative steps are excluded. -/
theorem kernel_positive_descent_steps
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (hr : ∀ i < n, 0 < r i) :
    n + d n ≤ d 0 + ∑ i ∈ Finset.range n, a i := by
  have hm := kernel_dimension_mass_telescope d r a n h
  have hs : n ≤ ∑ i ∈ Finset.range n, r i := by
    calc
      n = ∑ _i ∈ Finset.range n, (1 : ℕ) := by simp
      _ ≤ _ := Finset.sum_le_sum (fun i hin =>
        hr i (Finset.mem_range.mp hin))
  omega

/-- Half-turn closure adds at most the rank subsequently removed. -/
theorem kernel_closure_dimension_nonincrease (d next r a : ℕ)
    (h : next + r = d + a) (ha : a ≤ r) : next ≤ d := by
  omega

theorem kernel_closure_trace_dimension_le
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (ha : ∀ i < n, a i ≤ r i) : d n ≤ d 0 := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
      have hp := ih (fun i hi => h i (by omega)) (fun i hi => ha i (by omega))
      have hs := kernel_closure_dimension_nonincrease _ _ _ _
        (h n (by omega)) (ha n (by omega))
      omega

/-- With rank at most the pre-closure dimension, gross acquisitions over
n closure-only levels cost at most n additional copies of d(0). -/
theorem kernel_closure_gross_dimension_bound
    (d r a : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (ha : ∀ i < n, a i ≤ r i) (hr : ∀ i < n, r i ≤ d i) :
    d 0 + (∑ i ∈ Finset.range n, a i) ≤ (n+1) * d 0 := by
  have hs : (∑ i ∈ Finset.range n, a i) ≤ n * d 0 := by
    calc
      (∑ i ∈ Finset.range n, a i) ≤ ∑ _i ∈ Finset.range n, d 0 := by
        apply Finset.sum_le_sum
        intro i hin
        have hi := Finset.mem_range.mp hin
        have hd := kernel_closure_trace_dimension_le d r a i
          (fun j hj => h j (by omega)) (fun j hj => ha j (by omega))
        exact Nat.le_trans (ha i hi) (Nat.le_trans (hr i hi) hd)
      _ = n * d 0 := by simp
  simpa only [Nat.add_mul, Nat.one_mul, Nat.add_comm] using
    Nat.add_le_add_left hs (d 0)

/-- Closure-only stages have at most d(0)^2 mixed incidences per level.
Neither the number of levels nor other work is supplied for free. -/
theorem kernel_closure_mixed_incidence_bound
    (d r a incidence : ℕ → ℕ) (n : ℕ)
    (h : ∀ i < n, d (i+1) + r i = d i + a i)
    (ha : ∀ i < n, a i ≤ r i) (hr : ∀ i < n, r i ≤ d i)
    (hi : ∀ i < n, incidence i ≤ r i * d (i+1)) :
    (∑ i ∈ Finset.range n, incidence i) ≤ n * (d 0) ^ 2 := by
  calc
    (∑ i ∈ Finset.range n, incidence i) ≤ ∑ _i ∈ Finset.range n, (d 0) ^ 2 := by
      apply Finset.sum_le_sum
      intro i hin
      have hit := Finset.mem_range.mp hin
      have hd := kernel_closure_trace_dimension_le d r a i
        (fun j hj => h j (by omega)) (fun j hj => ha j (by omega))
      have hn := kernel_closure_trace_dimension_le d r a (i+1)
        (fun j hj => h j (by omega)) (fun j hj => ha j (by omega))
      have hm := Nat.mul_le_mul (Nat.le_trans (hr i hit) hd) hn
      simpa only [pow_two] using Nat.le_trans (hi i hit) hm
    _ = n * (d 0) ^ 2 := by simp

#print axioms kernel_dimension_step_square
#print axioms kernel_dimension_mass_telescope
#print axioms kernel_dimension_le_acquired
#print axioms kernel_dimension_square_telescope
#print axioms kernel_dimension_credit_bound
#print axioms kernel_mixed_incidence_budget
#print axioms kernel_mixed_cost_budget
#print axioms kernel_dimension_no_acquisition_mass
#print axioms kernel_dimension_no_acquisition_square
#print axioms kernel_positive_descent_steps
#print axioms kernel_closure_dimension_nonincrease
#print axioms kernel_closure_trace_dimension_le
#print axioms kernel_closure_gross_dimension_bound
#print axioms kernel_closure_mixed_incidence_bound

end SemiprimeDiscussion
