import Wimmelbilder.ValuationFrobenius

namespace SemiprimeDiscussion

/-! An exact finite parity packet for a supplied divided-Frobenius chain.
    Constructing or expanding the polynomial chain is not assumed cheap. -/

/-- Divisibility by 2^e is equivalent to all e successive parity tests.
    The statement permits any starting index in a certified chain. -/
theorem valuation_packet_iff (q : Nat → ℤ)
    (certificate : ∀ j, 2*q (j+1)=q j*(q j-1))
    (e start : Nat) :
    (2 : ℤ)^e ∣ q start ↔
      ∀ j, j < e → (2 : ℤ) ∣ q (start+j) := by
  induction e generalizing start with
  | zero => simp
  | succ e ih =>
    rw [valuation_frobenius_iff e (q start) (q (start+1)) (certificate start)]
    rw [ih (start+1)]
    constructor
    · rintro ⟨hfirst, hrest⟩ j hj
      cases j with
      | zero => simpa using hfirst
      | succ j =>
        have hje : j < e := Nat.lt_of_succ_lt_succ hj
        simpa only [Nat.succ_eq_add_one, Nat.add_assoc, Nat.add_comm 1 j] using hrest j hje
    · intro h
      constructor
      · simpa using h 0 (Nat.zero_lt_succ e)
      · intro j hj
        have hjs : j+1 < e+1 := Nat.succ_lt_succ hj
        simpa only [Nat.add_assoc, Nat.add_comm 1 j] using h (j+1) hjs

/-- Every initial subpacket certifies its own precise power of two. -/
theorem valuation_packet_prefix (q : Nat → ℤ)
    (certificate : ∀ j, 2*q (j+1)=q j*(q j-1))
    (e k start : Nat) (hk : k ≤ e)
    (packet : ∀ j, j < e → (2 : ℤ) ∣ q (start+j)) :
    (2 : ℤ)^k ∣ q start := by
  apply (valuation_packet_iff q certificate k start).mpr
  intro j hj
  exact packet j (Nat.lt_of_lt_of_le hj hk)

#print axioms valuation_packet_iff
#print axioms valuation_packet_prefix

end SemiprimeDiscussion
