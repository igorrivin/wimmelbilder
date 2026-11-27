import Wimmelbilder.PowerPermutationCertificate
import Mathlib.Data.Nat.Size

namespace SemiprimeDiscussion

/-- Product of the first k edge exponents; the empty product is one. -/
def powerEdgeProduct (e : ℕ → ℕ) (k : ℕ) : ℕ :=
  (Finset.range k).prod e

/-- Absolute difference of the two accumulated natural-number exponents. -/
def powerCycleDifference (a b : ℕ → ℕ) (k : ℕ) : ℕ :=
  (powerEdgeProduct a k - powerEdgeProduct b k) +
    (powerEdgeProduct b k - powerEdgeProduct a k)

theorem powerEdgeProduct_succ (e : ℕ → ℕ) (k : ℕ) :
    powerEdgeProduct e (k + 1) = powerEdgeProduct e k * e k := by
  exact Finset.prod_range_succ e k

/-- Variable edge relations propagate without commutativity or invertibility.
    The two products are derived from the supplied edge equations. -/
theorem variable_power_chain {G : Type*} [Monoid G]
    (x : ℕ → G) (a b : ℕ → ℕ) (k : ℕ)
    (hedges : ∀ j < k, x j ^ a j = x (j + 1) ^ b j) :
    x 0 ^ powerEdgeProduct a k = x k ^ powerEdgeProduct b k := by
  induction k with
  | zero => simp [powerEdgeProduct]
  | succ k ih =>
    have hprevious := ih (fun j hj => hedges j (Nat.lt_succ_of_lt hj))
    rw [powerEdgeProduct_succ, powerEdgeProduct_succ]
    calc
      x 0 ^ (powerEdgeProduct a k * a k) =
          (x 0 ^ powerEdgeProduct a k) ^ a k := by rw [pow_mul]
      _ = (x k ^ powerEdgeProduct b k) ^ a k := by rw [hprevious]
      _ = (x k ^ a k) ^ powerEdgeProduct b k := by
        simp only [← pow_mul, Nat.mul_comm]
      _ = (x (k + 1) ^ b k) ^ powerEdgeProduct b k := by
        rw [hedges k (Nat.lt_succ_self k)]
      _ = x (k + 1) ^ (powerEdgeProduct b k * b k) := by
        rw [← pow_mul, Nat.mul_comm (b k)]

/-- Closing the chain produces equality of the two product powers. -/
theorem variable_power_cycle_identity {G : Type*} [Monoid G]
    (x : ℕ → G) (a b : ℕ → ℕ) (k : ℕ)
    (hedges : ∀ j < k, x j ^ a j = x (j + 1) ^ b j)
    (hcycle : x k = x 0) :
    x 0 ^ powerEdgeProduct a k = x 0 ^ powerEdgeProduct b k := by
  simpa only [hcycle] using variable_power_chain x a b k hedges

/-- The positive-direction difference annihilates the first label.
    Strictness is used for positivity, not assumed as a power identity. -/
theorem variable_power_cycle_positive_difference {G : Type*} [Group G]
    (x : ℕ → G) (a b : ℕ → ℕ) (k : ℕ)
    (hedges : ∀ j < k, x j ^ a j = x (j + 1) ^ b j)
    (hcycle : x k = x 0)
    (hgreater : powerEdgeProduct b k < powerEdgeProduct a k) :
    0 < powerEdgeProduct a k - powerEdgeProduct b k ∧
      x 0 ^ (powerEdgeProduct a k - powerEdgeProduct b k) = 1 := by
  refine ⟨Nat.sub_pos_of_lt hgreater, ?_⟩
  rw [pow_sub (x 0) hgreater.le,
    variable_power_cycle_identity x a b k hedges hcycle]
  exact mul_inv_cancel _

/-- Either orientation of a cycle gives the absolute-difference relation.
    If the accumulated products are equal this correctly gives exponent zero. -/
theorem variable_power_cycle_annihilates {G : Type*} [Group G]
    (x : ℕ → G) (a b : ℕ → ℕ) (k : ℕ)
    (hedges : ∀ j < k, x j ^ a j = x (j + 1) ^ b j)
    (hcycle : x k = x 0) :
    x 0 ^ powerCycleDifference a b k = 1 := by
  have heq := variable_power_cycle_identity x a b k hedges hcycle
  unfold powerCycleDifference
  by_cases hba : powerEdgeProduct b k ≤ powerEdgeProduct a k
  · rw [Nat.sub_eq_zero_of_le hba, Nat.add_zero, pow_sub (x 0) hba, heq]
    exact mul_inv_cancel _
  · have hab : powerEdgeProduct a k ≤ powerEdgeProduct b k :=
      (Nat.lt_of_not_ge hba).le
    rw [Nat.sub_eq_zero_of_le hab, Nat.zero_add, pow_sub (x 0) hab, ← heq]
    exact mul_inv_cancel _

/-- Unequal accumulated products exclude the vacuous zero certificate. -/
theorem powerCycleDifference_pos (a b : ℕ → ℕ) (k : ℕ)
    (hne : powerEdgeProduct a k ≠ powerEdgeProduct b k) :
    0 < powerCycleDifference a b k := by
  unfold powerCycleDifference
  omega

/-- A nonuniform sum of edge-width budgets bounds the product exponent. -/
theorem powerEdgeProduct_le_two_pow_sum (e width : ℕ → ℕ) (k : ℕ)
    (hwidth : ∀ j < k, e j ≤ 2 ^ width j) :
    powerEdgeProduct e k ≤ 2 ^ ((Finset.range k).sum width) := by
  induction k with
  | zero => simp [powerEdgeProduct]
  | succ k ih =>
    have hprevious := ih (fun j hj => hwidth j (Nat.lt_succ_of_lt hj))
    rw [powerEdgeProduct_succ, Finset.sum_range_succ, pow_add]
    exact Nat.mul_le_mul hprevious (hwidth k (Nat.lt_succ_self k))

/-- The absolute difference has at most the sum of the common edge-width
    budgets plus one bits. Natural size uses size 0 = 0. -/
theorem powerCycleDifference_size_le (a b width : ℕ → ℕ) (k : ℕ)
    (ha : ∀ j < k, a j ≤ 2 ^ width j)
    (hb : ∀ j < k, b j ≤ 2 ^ width j) :
    (powerCycleDifference a b k).size ≤ (Finset.range k).sum width + 1 := by
  have hA := powerEdgeProduct_le_two_pow_sum a width k ha
  have hB := powerEdgeProduct_le_two_pow_sum b width k hb
  have hdiff : powerCycleDifference a b k ≤ 2 ^ ((Finset.range k).sum width) := by
    unfold powerCycleDifference
    omega
  have hsize := Nat.size_le_size hdiff
  simpa only [Nat.size_pow] using hsize

/-- A uniform L-bit budget for each edge gives a k*L+1-bit certificate. -/
theorem variable_power_cycle_bounded_certificate {G : Type*} [Group G]
    (x : ℕ → G) (a b : ℕ → ℕ) (k L : ℕ)
    (hedges : ∀ j < k, x j ^ a j = x (j + 1) ^ b j)
    (hcycle : x k = x 0)
    (hne : powerEdgeProduct a k ≠ powerEdgeProduct b k)
    (ha : ∀ j < k, a j < 2 ^ L)
    (hb : ∀ j < k, b j < 2 ^ L) :
    ∃ M : ℕ, 0 < M ∧ M.size ≤ k * L + 1 ∧ x 0 ^ M = 1 := by
  refine ⟨powerCycleDifference a b k, powerCycleDifference_pos a b k hne, ?_,
    variable_power_cycle_annihilates x a b k hedges hcycle⟩
  have hsize := powerCycleDifference_size_le a b (fun _ => L) k
    (fun j hj => (ha j hj).le) (fun j hj => (hb j hj).le)
  simpa [Finset.sum_const, Finset.card_range, nsmul_eq_mul] using hsize

#print axioms variable_power_chain
#print axioms variable_power_cycle_identity
#print axioms variable_power_cycle_positive_difference
#print axioms variable_power_cycle_annihilates
#print axioms powerCycleDifference_pos
#print axioms powerEdgeProduct_le_two_pow_sum
#print axioms powerCycleDifference_size_le
#print axioms variable_power_cycle_bounded_certificate

end SemiprimeDiscussion
