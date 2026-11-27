import Wimmelbilder.VariablePowerCycle

namespace SemiprimeDiscussion

/-- A length-k closed chain lifting a constant-label loop acquires the
    length-k difference, not merely the base loop's exponent a-b. -/
theorem constant_label_cover_relation {G : Type*} [Group G]
    (x : ℕ → G) (a b k : ℕ) (hab : b < a)
    (hedges : ∀ j < k, x j ^ a = x (j + 1) ^ b)
    (hclose : x k = x 0) :
    x 0 ^ (a ^ k - b ^ k) = 1 := by
  have hchain := variable_power_cycle_identity x (fun _ => a) (fun _ => b)
    k hedges hclose
  have heq : x 0 ^ (a ^ k) = x 0 ^ (b ^ k) := by
    simpa [powerEdgeProduct] using hchain
  rw [pow_sub (x 0) (Nat.pow_le_pow_left hab.le k), heq]
  exact mul_inv_cancel _

/-- When the total lifted cycle length is at most R, its relation divides
    the common public product over all lengths 1,...,R. -/
theorem bounded_constant_cover_relation {G : Type*} [Group G]
    (x : ℕ → G) (a b k R : ℕ) (hab : b < a)
    (hk : 1 ≤ k ∧ k ≤ R)
    (hedges : ∀ j < k, x j ^ a = x (j + 1) ^ b)
    (hclose : x k = x 0) :
    0 < powerDifferenceProduct a b R ∧
      x 0 ^ powerDifferenceProduct a b R = 1 := by
  refine ⟨powerDifferenceProduct_pos a b R hab, ?_⟩
  have hdvd : a ^ k - b ^ k ∣ powerDifferenceProduct a b R := by
    exact Finset.dvd_prod_of_mem (fun j : ℕ => a ^ j - b ^ j)
      (Finset.mem_Icc.mpr hk)
  obtain ⟨t, ht⟩ := hdvd
  rw [ht, pow_mul, constant_label_cover_relation x a b k hab hedges hclose,
    one_pow]

/-- The canonical squaring-transport labels close exactly when the root
    satisfies the lifted relation. The k=0 equality is intentionally trivial. -/
theorem squaring_cover_closure_iff {G : Type*} [Group G] (u : G) (k : ℕ) :
    u ^ (2 ^ k) = u ↔ u ^ (2 ^ k - 1) = 1 := by
  have hone : 1 ≤ 2 ^ k := Nat.one_le_pow k 2 (by omega)
  rw [pow_sub u hone, pow_one, mul_inv_eq_one]

/-- Multiplication transport has a different exponent cost: a closed
    length-k orbit certifies u^k=1, rather than u^(2^k-1)=1. -/
theorem multiplication_cover_closure_iff {G : Type*} [Group G]
    (u z : G) (k : ℕ) :
    u ^ k * z = z ↔ u ^ k = 1 := by
  constructor
  · intro h
    apply mul_right_cancel (b := z)
    simpa using h
  · intro h
    simp [h]

/-- Canonical multiplication-transport labels are cheaply described by
    one ordinary power, even when the numerical cover length is large. -/
theorem multiplication_cover_step {G : Type*} [Group G]
    (u z : G) (j : ℕ) :
    u ^ (j + 1) * z = u * (u ^ j * z) := by
  rw [pow_succ']
  simp only [mul_assoc]

#print axioms constant_label_cover_relation
#print axioms bounded_constant_cover_relation
#print axioms squaring_cover_closure_iff
#print axioms multiplication_cover_closure_iff
#print axioms multiplication_cover_step

end SemiprimeDiscussion
