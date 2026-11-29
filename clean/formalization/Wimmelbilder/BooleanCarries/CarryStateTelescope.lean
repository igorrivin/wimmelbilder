import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-! A natural-number carry-state certificate for a multiplication source.
    The supplied digits need not be bits for this algebraic theorem.
    Digit bounds, state encodings, endpoint acquisition and uniqueness
    belong to the separate arithmetic construction. -/

/-- The little-endian weighted prefix of supplied natural digits. -/
def prefixWord (digits : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => prefixWord digits n + 2 ^ n * digits n

/-- Multiplying each row by its binary place value makes consecutive
    states telescope. All arithmetic is in ℕ, with no subtraction,
    division, or modular-to-integer inference. -/
theorem carry_state_telescope (C digitsN b : ℕ → ℕ) (a n : ℕ)
    (hrows : ∀ j < n, 2 * C (j + 1) + digitsN j = C j + a * b j) :
    2 ^ n * C n + prefixWord digitsN n = C 0 + a * prefixWord b n := by
  induction n with
  | zero => simp [prefixWord]
  | succ n ih =>
    have hprev : ∀ j < n, 2 * C (j + 1) + digitsN j = C j + a * b j :=
      fun j hj => hrows j (Nat.lt_trans hj (Nat.lt_succ_self n))
    have hlast := hrows n (Nat.lt_succ_self n)
    calc
      2 ^ (n + 1) * C (n + 1) + prefixWord digitsN (n + 1) =
          2 ^ n * (2 * C (n + 1) + digitsN n) + prefixWord digitsN n := by
        simp only [prefixWord, pow_succ]
        ring
      _ = 2 ^ n * (C n + a * b n) + prefixWord digitsN n := by rw [hlast]
      _ = (2 ^ n * C n + prefixWord digitsN n) + a * (2 ^ n * b n) := by
        ring
      _ = (C 0 + a * prefixWord b n) + a * (2 ^ n * b n) := by rw [ih hprev]
      _ = C 0 + a * prefixWord b (n + 1) := by
        simp only [prefixWord]
        ring

/-- With zero initial state and the supplied target endpoint/prefix
    identity, the verified carry rows certify an actual natural product. -/
theorem carry_state_product_certificate (C digitsN b : ℕ → ℕ) (a n N : ℕ)
    (hrows : ∀ j < n, 2 * C (j + 1) + digitsN j = C j + a * b j)
    (hzero : C 0 = 0)
    (htarget : N = 2 ^ n * C n + prefixWord digitsN n) :
    N = a * prefixWord b n := by
  rw [htarget, carry_state_telescope C digitsN b a n hrows, hzero, zero_add]

#print axioms carry_state_telescope
#print axioms carry_state_product_certificate

end SemiprimeDiscussion
