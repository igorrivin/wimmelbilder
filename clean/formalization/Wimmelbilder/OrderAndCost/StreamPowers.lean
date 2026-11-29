import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-- Apply the small exponent repeatedly, without storing its iterated product. -/
def streamPower {M : Type*} [Monoid M] (x : M) (S : ℕ) : ℕ → M
  | 0 => x
  | k + 1 => (streamPower x S k) ^ S

theorem streamPower_eq_pow {M : Type*} [Monoid M]
    (x : M) (S k : ℕ) : streamPower x S k = x ^ (S ^ k) := by
  induction k with
  | zero => simp [streamPower]
  | succ k ih => simp [streamPower, ih, pow_succ, pow_mul]

/-- Exact filtered-power identity; no prime or unit assumption is needed. -/
theorem filtered_stream_eq {M : Type*} [Monoid M]
    (u : M) (E S k : ℕ) :
    streamPower (u ^ E) S k = u ^ (E * S ^ k) := by
  rw [streamPower_eq_pow, pow_mul]

/-- The same identity in the quotient ring used by the numerical experiment. -/
theorem modular_filtered_stream_eq (N u E S k : ℕ) :
    streamPower ((u : ZMod N) ^ E) S k =
      (u : ZMod N) ^ (E * S ^ k) :=
  filtered_stream_eq (u : ZMod N) E S k

/-- Canonical natural-number residues, stated independently of implementation. -/
def residueStream (N u E S : ℕ) : ℕ → ℕ
  | 0 => u ^ E % N
  | k + 1 => (residueStream N u E S k) ^ S % N

theorem residueStream_eq (N u E S k : ℕ) :
    residueStream N u E S k = u ^ (E * S ^ k) % N := by
  induction k with
  | zero => simp [residueStream]
  | succ k ih =>
    simp only [residueStream, ih]
    rw [← Nat.pow_mod, ← Nat.pow_mul]
    simp only [pow_succ, Nat.mul_assoc]

#print axioms streamPower_eq_pow
#print axioms filtered_stream_eq
#print axioms modular_filtered_stream_eq
#print axioms residueStream_eq

end SemiprimeDiscussion

namespace SemiprimeDiscussion

/-- Executable modular powering: each step reduces modulo N. -/
def fastResidueStream (N u E S : ℕ) : ℕ → ℕ
  | 0 => Nat.powMod u E N
  | k + 1 => Nat.powMod (fastResidueStream N u E S k) S N

theorem fastResidueStream_eq (N u E S k : ℕ) :
    fastResidueStream N u E S k = Nat.powMod u (E * S ^ k) N := by
  induction k with
  | zero => simp [fastResidueStream]
  | succ k ih =>
    simp only [fastResidueStream, ih, Nat.powMod_def]
    rw [← Nat.pow_mod, ← Nat.pow_mul]
    simp only [pow_succ, Nat.mul_assoc]

#print axioms fastResidueStream_eq

end SemiprimeDiscussion
