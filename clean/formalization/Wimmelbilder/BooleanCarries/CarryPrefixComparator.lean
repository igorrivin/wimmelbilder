import Mathlib.Data.Nat.Basic
import Mathlib.Basic.ExistsUnique
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The natural-number interface of a specified carry cofactor.
    For Q = 2^k, a = 2Q + 2u + 1 is the odd leading-one word and
    D = Q + v is the retained carry output. Width hypotheses are explicit.
    No Boolean-degree lower bound, prefix sampler, or general contraction
    schedule is formalized here. -/

/-- The public digit-one, selector-one carry equation is exactly the
    comparator u <= v, with its unique reconstructed private carry. -/
theorem carry_prefix_fixed_digit_iff (Q u v c : ℕ) :
    2 * (Q + v) + 1 = c + (2 * Q + 2 * u + 1) ↔
      u ≤ v ∧ c = 2 * (v - u) := by
  omega

/-- The reconstructed private carry satisfies the promised state range;
    it is not obtained by discarding a range condition. -/
theorem carry_prefix_fixed_digit_range (Q u v c : ℕ)
    (hv : v < Q)
    (hRow : 2 * (Q + v) + 1 = c + (2 * Q + 2 * u + 1)) :
    c < 2 * Q ∧ c < 2 * Q + 2 * u + 1 := by
  omega

/-- Summing the private carry of this isolated row yields precisely the
    comparator. The interval has exactly one witness when it is feasible. -/
theorem carry_prefix_fixed_digit_unique (Q u v : ℕ) (hv : v < Q) :
    (∃! c : ℕ, c < 2 * Q ∧
      2 * (Q + v) + 1 = c + (2 * Q + 2 * u + 1)) ↔ u ≤ v := by
  constructor
  · rintro ⟨c, hc, _⟩
    exact ((carry_prefix_fixed_digit_iff Q u v c).mp hc.2).1
  · intro huv
    refine ⟨2 * (v - u), ?_, ?_⟩
    · have hRow := (carry_prefix_fixed_digit_iff Q u v (2 * (v - u))).mpr
        ⟨huv, rfl⟩
      exact ⟨(carry_prefix_fixed_digit_range Q u v _ hv hRow).1, hRow⟩
    · intro c hc
      exact ((carry_prefix_fixed_digit_iff Q u v c).mp hc.2).2

/-- With a free low output bit t, the overflow-zero addition marginal
    has the two disjoint cases: strict word inequality, or equality with
    t=1. The private width is retained in the existential predicate. -/
theorem carry_prefix_free_bit_iff (Q u v t : ℕ)
    (hv : v < Q) (ht : t ≤ 1) :
    (∃ c : ℕ, c < 2 * Q ∧
      c + (2 * Q + 2 * u + 1) = 2 * Q + 2 * v + t) ↔
      u < v ∨ (u = v ∧ t = 1) := by
  constructor
  · rintro ⟨c, hc, hRow⟩
    omega
  · intro h
    refine ⟨2 * v + t - (2 * u + 1), ?_, ?_⟩ <;> omega

#print axioms carry_prefix_fixed_digit_iff
#print axioms carry_prefix_fixed_digit_range
#print axioms carry_prefix_fixed_digit_unique
#print axioms carry_prefix_free_bit_iff

end SemiprimeDiscussion
