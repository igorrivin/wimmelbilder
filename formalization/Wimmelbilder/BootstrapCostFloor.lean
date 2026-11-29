import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A complete natural-number cost majorant for square-root-sized children.
The finite child set is defined by the literal inequality m² ≤ n. Its
maximum is derived from smaller-input bounds by strong induction; neither
the desired polynomial bound nor a recursion-tree budget is a premise.
Probability, conditional expected work and an arithmetic constructor are
outside this finite recurrence theorem. -/

/-- All positive integer child sizes allowed by the square-root rule. -/
def squareSizeChildren (n : ℕ) : Finset ℕ :=
  (Finset.range (n + 1)).filter fun m => 0 < m ∧ m ^ 2 ≤ n

/-- The actual finite maximum, with value zero if there are no children. -/
def squareSizeChildMax (T : ℕ → ℕ) (n : ℕ) : ℕ :=
  (squareSizeChildren n).sup T

theorem mem_squareSizeChildren (m n : ℕ) :
    m ∈ squareSizeChildren n ↔ 0 < m ∧ m ^ 2 ≤ n := by
  simp only [squareSizeChildren, Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    have hm : m ≤ n := by nlinarith [h.1, h.2]
    exact ⟨by omega, h⟩

/-- Every actual recursive child is strictly smaller once n ≥ 2. -/
theorem squareSizeChild_lt {m n : ℕ} (hn : 2 ≤ n)
    (hm : m ∈ squareSizeChildren n) : m < n := by
  obtain ⟨hmpos, hsq⟩ := (mem_squareSizeChildren m n).mp hm
  nlinarith

/-- The square-size condition halves an even polynomial exponent. -/
theorem squareSizeChildMax_le (T : ℕ → ℕ) (K c n : ℕ)
    (hchild : ∀ m ∈ squareSizeChildren n, T m ≤ K * m ^ (2 * c)) :
    squareSizeChildMax T n ≤ K * n ^ c := by
  apply Finset.sup_le
  intro m hm
  have hsq := ((mem_squareSizeChildren m n).mp hm).2
  have hp : m ^ (2 * c) ≤ n ^ c := by
    simpa only [pow_mul] using Nat.pow_le_pow_left hsq c
  exact (hchild m hm).trans (Nat.mul_le_mul_left K hp)

/-- Repeated calls retain their multiplicities. This bounds the actual
finite child-cost sum, rather than replacing it by the number of distinct
child sizes. The weights may be zero. -/
theorem squareSize_weighted_child_cost_le {I : Type*} (calls : Finset I)
    (size multiplicity : I → ℕ) (T : ℕ → ℕ) (n W : ℕ)
    (hsize : ∀ i ∈ calls, size i ∈ squareSizeChildren n)
    (hmass : ∑ i ∈ calls, multiplicity i ≤ W) :
    (∑ i ∈ calls, multiplicity i * T (size i)) ≤
      W * squareSizeChildMax T n := by
  calc
    (∑ i ∈ calls, multiplicity i * T (size i)) ≤
        ∑ i ∈ calls, multiplicity i * squareSizeChildMax T n := by
      apply Finset.sum_le_sum
      intro i hi
      exact Nat.mul_le_mul_left (multiplicity i) (Finset.le_sup (hsize i hi))
    _ = (∑ i ∈ calls, multiplicity i) * squareSizeChildMax T n := by
      rw [Finset.sum_mul]
    _ ≤ W * squareSizeChildMax T n :=
      Nat.mul_le_mul_right _ hmass

/-- Both the paid local term and all child calls fit with one power of
slack. K is an arbitrary fixed nonnegative ambient-work multiplier. -/
theorem squareSize_cost_step (K a b c n : ℕ) (hn : 2 ≤ n)
    (ha : a + 1 ≤ c) (hb : b + 1 ≤ 2 * c) :
    K * n ^ b + n ^ a * (K * n ^ c) ≤ K * n ^ (2 * c) := by
  have hnpos : 0 < n := by omega
  have hb' : b ≤ 2 * c - 1 := by omega
  have hac : a + c ≤ 2 * c - 1 := by omega
  have he : (2 * c - 1) + 1 = 2 * c := by omega
  have hp1 := Nat.pow_le_pow_right hnpos hb'
  have hp2 := Nat.pow_le_pow_right hnpos hac
  calc
    K * n ^ b + n ^ a * (K * n ^ c) =
        K * n ^ b + K * n ^ (a + c) := by rw [pow_add]; ring
    _ ≤ K * n ^ (2 * c - 1) + K * n ^ (2 * c - 1) :=
      Nat.add_le_add (Nat.mul_le_mul_left K hp1) (Nat.mul_le_mul_left K hp2)
    _ = 2 * (K * n ^ (2 * c - 1)) := by ring
    _ ≤ n * (K * n ^ (2 * c - 1)) := Nat.mul_le_mul_right _ hn
    _ = K * (n ^ (2 * c - 1) * n) := by ring
    _ = K * n ^ ((2 * c - 1) + 1) := by rw [pow_succ]
    _ = K * n ^ (2 * c) := by rw [he]

/-- A polynomial bound for the complete recurrence, not just one level.
The exponent conditions are explicit and independent of recursion depth.
The parameter K may pay a polynomial overhead in a fixed ambient input. -/
theorem squareSize_recursion_polynomial_bound
    (T : ℕ → ℕ) (K a b c : ℕ)
    (ha : a + 1 ≤ c) (hb : b + 1 ≤ 2 * c)
    (hbase : ∀ n, 0 < n → n < 4 → T n ≤ K * n ^ (2 * c))
    (hstep : ∀ n, 4 ≤ n →
      T n ≤ K * n ^ b + n ^ a * squareSizeChildMax T n) :
    ∀ n, 0 < n → T n ≤ K * n ^ (2 * c) := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
      intro hnpos
      by_cases hnsmall : n < 4
      · exact hbase n hnpos hnsmall
      · have hn : 4 ≤ n := by omega
        have hmax : squareSizeChildMax T n ≤ K * n ^ c := by
          apply squareSizeChildMax_le
          intro m hm
          exact ih m (squareSizeChild_lt (by omega) hm)
            ((mem_squareSizeChildren m n).mp hm).1
        calc
          T n ≤ K * n ^ b + n ^ a * squareSizeChildMax T n := hstep n hn
          _ ≤ K * n ^ b + n ^ a * (K * n ^ c) :=
            Nat.add_le_add_left (Nat.mul_le_mul_left _ hmax) _
          _ ≤ K * n ^ (2 * c) := squareSize_cost_step K a b c n (by omega) ha hb

/-- The constant local-cost variant makes the ambient multiplier explicit.
Only the number of child calls grows polynomially in the current size. -/
theorem squareSize_ambient_cost_bound
    (T : ℕ → ℕ) (K a c : ℕ) (ha : a + 1 ≤ c)
    (hbase : ∀ n, 0 < n → n < 4 → T n ≤ K)
    (hstep : ∀ n, 4 ≤ n → T n ≤ K + n ^ a * squareSizeChildMax T n) :
    ∀ n, 0 < n → T n ≤ K * n ^ (2 * c) := by
  apply squareSize_recursion_polynomial_bound T K a 0 c ha (by omega)
  · intro n hn hsmall
    have hp : 1 ≤ n ^ (2 * c) := Nat.one_le_pow _ _ hn
    exact (hbase n hn hsmall).trans (by simpa using Nat.mul_le_mul_left K hp)
  · simpa using hstep

/-- A variable exponent budget retains the exact power inequality and
strict decrease; no real powers or asymptotic rounding are used. -/
def exponentBudgetChildren (g : ℕ → ℕ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun m => 0 < m ∧ m ^ g n ≤ n ^ (g n - 1)

def exponentBudgetChildMax (T g : ℕ → ℕ) (n : ℕ) : ℕ :=
  (exponentBudgetChildren g n).sup T

theorem mem_exponentBudgetChildren (g : ℕ → ℕ) (m n : ℕ) :
    m ∈ exponentBudgetChildren g n ↔
      m < n ∧ 0 < m ∧ m ^ g n ≤ n ^ (g n - 1) := by
  simp only [exponentBudgetChildren, Finset.mem_filter, Finset.mem_range]

/-- Monotonicity transports the child's exponent to the parent budget;
the literal child inequality then supplies the full saved power C. -/
theorem exponentBudgetChildMax_le (T g : ℕ → ℕ) (K C n : ℕ)
    (hg : Monotone g)
    (hchild : ∀ m ∈ exponentBudgetChildren g n, T m ≤ K * m ^ (C * g m)) :
    exponentBudgetChildMax T g n ≤ K * n ^ (C * (g n - 1)) := by
  apply Finset.sup_le
  intro m hm
  obtain ⟨hmn, hmpos, hpow⟩ := (mem_exponentBudgetChildren g m n).mp hm
  have he := Nat.mul_le_mul_left C (hg (Nat.le_of_lt hmn))
  have hfirst := Nat.pow_le_pow_right hmpos he
  have hsecond : m ^ (C * g n) ≤ n ^ (C * (g n - 1)) := by
    simpa only [← pow_mul, Nat.mul_comm] using Nat.pow_le_pow_left hpow C
  exact (hchild m hm).trans (Nat.mul_le_mul_left K (hfirst.trans hsecond))

/-- The branching term consumes at most C-1 of the C saved powers. -/
theorem exponentBudget_cost_step (K a b C n G : ℕ)
    (hn : 2 ≤ n) (hG : 1 ≤ G) (ha : a + 1 ≤ C) (hb : b + 1 ≤ C) :
    K * n ^ b + n ^ a * (K * n ^ (C * (G - 1))) ≤ K * n ^ (C * G) := by
  have hnpos : 0 < n := by omega
  have hsplit : C * G = C * (G - 1) + C := by
    calc
      C * G = C * ((G - 1) + 1) := by congr 1; omega
      _ = _ := by ring
  have hCG : C ≤ C * G := by simpa using Nat.mul_le_mul_left C hG
  have hb' : b ≤ C * G - 1 := by omega
  have hac : a + C * (G - 1) ≤ C * G - 1 := by omega
  have he : (C * G - 1) + 1 = C * G := by omega
  calc
    K * n ^ b + n ^ a * (K * n ^ (C * (G - 1))) =
        K * n ^ b + K * n ^ (a + C * (G - 1)) := by rw [pow_add]; ring
    _ ≤ K * n ^ (C * G - 1) + K * n ^ (C * G - 1) :=
      Nat.add_le_add
        (Nat.mul_le_mul_left K (Nat.pow_le_pow_right hnpos hb'))
        (Nat.mul_le_mul_left K (Nat.pow_le_pow_right hnpos hac))
    _ = 2 * (K * n ^ (C * G - 1)) := by ring
    _ ≤ n * (K * n ^ (C * G - 1)) := Nat.mul_le_mul_right _ hn
    _ = K * (n ^ (C * G - 1) * n) := by ring
    _ = K * n ^ ((C * G - 1) + 1) := by rw [pow_succ]
    _ = K * n ^ (C * G) := by rw [he]

/-- A complete slowly growing exponent bound, uniform in recursion depth.
The child law is an arithmetic inequality, not an assumed cost estimate. -/
theorem exponentBudget_recursion_bound
    (T g : ℕ → ℕ) (K a b C : ℕ)
    (hg : Monotone g) (hgpos : ∀ n, 0 < n → 1 ≤ g n)
    (ha : a + 1 ≤ C) (hb : b + 1 ≤ C)
    (hbase : ∀ n, 0 < n → n < 4 → T n ≤ K * n ^ (C * g n))
    (hstep : ∀ n, 4 ≤ n →
      T n ≤ K * n ^ b + n ^ a * exponentBudgetChildMax T g n) :
    ∀ n, 0 < n → T n ≤ K * n ^ (C * g n) := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
      intro hnpos
      by_cases hnsmall : n < 4
      · exact hbase n hnpos hnsmall
      · have hn : 4 ≤ n := by omega
        have hmax : exponentBudgetChildMax T g n ≤ K * n ^ (C * (g n - 1)) := by
          apply exponentBudgetChildMax_le T g K C n hg
          intro m hm
          obtain ⟨hmn, hmpos, _⟩ := (mem_exponentBudgetChildren g m n).mp hm
          exact ih m hmn hmpos
        calc
          T n ≤ K * n ^ b + n ^ a * exponentBudgetChildMax T g n := hstep n hn
          _ ≤ K * n ^ b + n ^ a * (K * n ^ (C * (g n - 1))) :=
            Nat.add_le_add_left (Nat.mul_le_mul_left _ hmax) _
          _ ≤ K * n ^ (C * g n) :=
            exponentBudget_cost_step K a b C n (g n) (by omega) (hgpos n hnpos) ha hb

#print axioms mem_squareSizeChildren
#print axioms squareSizeChild_lt
#print axioms squareSizeChildMax_le
#print axioms squareSize_weighted_child_cost_le
#print axioms squareSize_cost_step
#print axioms squareSize_recursion_polynomial_bound
#print axioms squareSize_ambient_cost_bound
#print axioms mem_exponentBudgetChildren
#print axioms exponentBudgetChildMax_le
#print axioms exponentBudget_cost_step
#print axioms exponentBudget_recursion_bound

end SemiprimeDiscussion
