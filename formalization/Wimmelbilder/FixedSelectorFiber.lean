import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! A fixed selector prefix turns every earlier carry state into an
    affine function of one integer progression parameter. Congruence
    solving that supplies a0 and the natural baseline is separate. -/

/-- Supplied prefix divisibility transports through a whole power-two
    progression of multiplicands without enumerating its members. -/
theorem fixed_selector_affine_state
    (a0 c v base t j k : ℕ) (hj : j ≤ t)
    (hbase : a0 * c = v + 2 ^ j * base) :
    (a0 + 2 ^ t * k) * c =
      v + 2 ^ j * (base + 2 ^ (t - j) * c * k) := by
  have hpow : (2 : ℕ) ^ t = 2 ^ j * 2 ^ (t - j) := by
    rw [← pow_add, Nat.add_sub_of_le hj]
  rw [Nat.add_mul, hbase, hpow]
  ring

/-- Any carry state satisfying the public prefix row must be this affine
    expression; positivity of 2^j makes the state unique. -/
theorem fixed_selector_state_unique
    (a0 c v base t j k C : ℕ) (hj : j ≤ t)
    (hbase : a0 * c = v + 2 ^ j * base)
    (hstate : (a0 + 2 ^ t * k) * c = v + 2 ^ j * C) :
    C = base + 2 ^ (t - j) * c * k := by
  have h := fixed_selector_affine_state a0 c v base t j k hj hbase
  have hmul : 2 ^ j * C = 2 ^ j * (base + 2 ^ (t - j) * c * k) := by omega
  exact Nat.eq_of_mul_eq_mul_left (pow_pos (by decide : 0 < (2 : ℕ)) j) hmul

/-- Exact quotient evaluation is another form of the same supplied
    divisibility certificate, with no truncated-subtraction ambiguity. -/
theorem fixed_selector_state_quotient
    (a0 c v base t j k : ℕ) (hj : j ≤ t)
    (hbase : a0 * c = v + 2 ^ j * base) :
    ((a0 + 2 ^ t * k) * c - v) / 2 ^ j =
      base + 2 ^ (t - j) * c * k := by
  rw [fixed_selector_affine_state a0 c v base t j k hj hbase]
  simp

/-- At the end of the fixed prefix the progression slope is simply c. -/
theorem fixed_selector_terminal_state
    (a0 c v base t k : ℕ)
    (hbase : a0 * c = v + 2 ^ t * base) :
    (a0 + 2 ^ t * k) * c = v + 2 ^ t * (base + c * k) := by
  simpa using fixed_selector_affine_state a0 c v base t t k (by rfl) hbase

/-- Under explicit no-wrap bounds, modular multiplication is exact
    natural multiplication. This does not count modular inverse images. -/
theorem fixed_selector_no_wrap_product (a b N M : ℕ)
    (hProduct : a * b < M) (hTarget : N < M) :
    (a * b) % M = N % M ↔ a * b = N := by
  simp only [Nat.mod_eq_of_lt hProduct, Nat.mod_eq_of_lt hTarget]

#print axioms fixed_selector_affine_state
#print axioms fixed_selector_state_unique
#print axioms fixed_selector_state_quotient
#print axioms fixed_selector_terminal_state
#print axioms fixed_selector_no_wrap_product

end SemiprimeDiscussion
