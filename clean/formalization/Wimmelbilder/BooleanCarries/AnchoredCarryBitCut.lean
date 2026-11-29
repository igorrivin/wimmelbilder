import Wimmelbilder.BooleanCarries.AnchoredCarryIntervalOrder
import Mathlib.Data.Nat.Prime.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual crossed low/high words for the anchored carry block. The hidden
selector is recovered from the modular equation; the crossed matrix entry
is proved diagonal. Rank and tensor-network consequences remain ordinary. -/

def crossedAnchoredEndpoint (q z a₀ b b' : ℕ) : ℕ :=
  z * b' + a₀ * b / q

/-- The low public product fixes the entire hidden canonical selector. -/
theorem anchored_hidden_selector_unique (q v z a₀ b C selector : ℕ)
    (hunit : Nat.Coprime a₀ q) (hb : b < q) (hs : selector < q)
    (hmod : Nat.ModEq q (a₀ * b) v)
    (heq : q * C + v = (q * z + a₀) * selector) : selector = b := by
  have hsmod : Nat.ModEq q (a₀ * selector) v := by
    have h := congrArg (fun x : ℕ => x % q) heq
    change (a₀ * selector) % q = v % q
    simpa [Nat.add_mod, Nat.mul_mod] using h.symm
  have hcancel := Nat.ModEq.cancel_left_of_coprime hunit.symm
    (hsmod.trans hmod.symm)
  exact hcancel.eq_of_lt_of_lt hs hb

/-- Every crossed assignment is genuinely guarded, including the
off-diagonal ones that the actual product equation rejects. -/
theorem crossed_anchored_endpoint_guard (q z a₀ b b' : ℕ)
    (hq : 0 < q) (hqz : q ≤ z) (ha : a₀ < q)
    (hb : 0 < b) (hbq : b < q) (hb' : b' < q) :
    crossedAnchoredEndpoint q z a₀ b b' < q * z + a₀ := by
  have hd := anchored_low_quotient_lt q a₀ b hq ha hb
  have hdz : a₀ * b / q < z := (hd.trans hbq).trans_le hqz
  unfold crossedAnchoredEndpoint
  calc
    z * b' + a₀ * b / q < z * b' + z := Nat.add_lt_add_left hdz _
    _ = z * (b' + 1) := by ring
    _ ≤ z * q := Nat.mul_le_mul_left z (by omega)
    _ = q * z := Nat.mul_comm _ _
    _ ≤ q * z + a₀ := Nat.le_add_right _ _

/-- A finite mixed low/high assignment satisfies the actual anchored
equation exactly on the diagonal. No final equality of matrix entries is
assumed; the existential selector is first forced by the low congruence. -/
theorem crossed_anchored_endpoint_iff (q v z a₀ b b' : ℕ)
    (hq : 0 < q) (hz : 0 < z) (hv : v < q)
    (hunit : Nat.Coprime a₀ q) (hb : b < q)
    (hmod : Nat.ModEq q (a₀ * b) v) :
    (∃ selector < q,
      q * crossedAnchoredEndpoint q z a₀ b b' + v =
        (q * z + a₀) * selector) ↔ b' = b := by
  constructor
  · rintro ⟨selector, hs, heq⟩
    have hsel := anchored_hidden_selector_unique q v z a₀ b
      (crossedAnchoredEndpoint q z a₀ b b') selector hunit hb hs hmod heq
    rw [hsel] at heq
    have hC := (anchored_block_endpoint_iff q v z a₀ b
      (crossedAnchoredEndpoint q z a₀ b b') hq hv hmod).mp heq
    have hmul : z * b' = z * b := Nat.add_right_cancel hC
    exact Nat.eq_of_mul_eq_mul_left hz hmul
  · intro h
    subst b'
    exact ⟨b, hb, anchored_block_endpoint_equation q v z a₀ b hv hmod⟩

/-- The retained multiplicand has exactly the stated low and high words. -/
theorem anchored_bit_cut_multiplicand_words (q z a₀ : ℕ)
    (hz : 0 < z) (ha : a₀ < z) :
    (q * z + a₀) % z = a₀ ∧ (q * z + a₀) / z = q := by
  have hr : (q * z + a₀) % z = a₀ := by
    simp [Nat.add_mod, Nat.mod_eq_of_lt ha]
  refine ⟨hr, ?_⟩
  have hd := Nat.mod_add_div (q * z + a₀) z
  rw [hr] at hd
  apply Nat.eq_of_mul_eq_mul_left hz
  nlinarith

/-- The genuine product quotient lies entirely in the low endpoint word;
the column selector is exactly its retained high word. -/
theorem crossed_anchored_endpoint_words (q z a₀ b b' : ℕ)
    (hq : 0 < q) (hqz : q ≤ z) (ha : a₀ < q)
    (hb : 0 < b) (hbq : b < q) :
    crossedAnchoredEndpoint q z a₀ b b' % z = a₀ * b / q ∧
      crossedAnchoredEndpoint q z a₀ b b' / z = b' := by
  have hd := anchored_low_quotient_lt q a₀ b hq ha hb
  have hdz : a₀ * b / q < z := (hd.trans hbq).trans_le hqz
  have hz : 0 < z := lt_of_lt_of_le hq hqz
  simpa [crossedAnchoredEndpoint, Nat.mul_comm z b'] using
    anchored_bit_cut_multiplicand_words b' z (a₀ * b / q) hz hdz

/-- Positive odd dyadic low words supply coprimality; it is not an
additional hidden inverse certificate. -/
theorem odd_dyadic_crossed_anchored_endpoint_iff (t v z a₀ b b' : ℕ)
    (hz : 0 < z) (hv : v < 2 ^ t) (ha : Odd a₀) (hb : b < 2 ^ t)
    (hmod : Nat.ModEq (2 ^ t) (a₀ * b) v) :
    (∃ selector < 2 ^ t,
      2 ^ t * crossedAnchoredEndpoint (2 ^ t) z a₀ b b' + v =
        (2 ^ t * z + a₀) * selector) ↔ b' = b := by
  exact crossed_anchored_endpoint_iff (2 ^ t) v z a₀ b b'
    (by positivity) hz hv (ha.coprime_two_right.pow_right t) hb hmod

/-- The stated horizontal cut exists in every m≥2t+1 regime and its
fixed high multiplicand word supplies the actual leading bit. -/
theorem anchored_interleaved_cut_parameters (m t : ℕ)
    (hm : 2 * t + 1 ≤ m) :
    t ≤ m - t - 1 ∧
      2 ^ t ≤ 2 ^ (m - t - 1) ∧
      2 ^ t * 2 ^ (m - t - 1) = 2 ^ (m - 1) := by
  have hj : t ≤ m - t - 1 := by omega
  refine ⟨hj, Nat.pow_le_pow_right (by omega) hj, ?_⟩
  rw [← pow_add]
  congr 1
  omega

/-- Every crossed multiplicand is a leading-one word of the declared
width, using the actual canonical low residue. -/
theorem anchored_interleaved_multiplicand_width (m t a₀ : ℕ)
    (hm : 2 * t + 1 ≤ m) (ha : a₀ < 2 ^ t) :
    2 ^ (m - 1) ≤ 2 ^ t * 2 ^ (m - t - 1) + a₀ ∧
      2 ^ t * 2 ^ (m - t - 1) + a₀ < 2 ^ m := by
  have hp := (anchored_interleaved_cut_parameters m t hm).2.2
  rw [hp]
  refine ⟨Nat.le_add_right _ _, ?_⟩
  have ht : t ≤ m - 1 := by omega
  have hlow : a₀ < 2 ^ (m - 1) :=
    ha.trans_le (Nat.pow_le_pow_right (by omega) ht)
  have he : m = (m - 1) + 1 := by omega
  calc
    2 ^ (m - 1) + a₀ < 2 ^ (m - 1) + 2 ^ (m - 1) :=
      Nat.add_lt_add_left hlow _
    _ = 2 ^ ((m - 1) + 1) := by rw [pow_succ]; ring
    _ = 2 ^ m := congrArg (fun x : ℕ => 2 ^ x) he.symm

#print axioms anchored_hidden_selector_unique
#print axioms crossed_anchored_endpoint_guard
#print axioms crossed_anchored_endpoint_iff
#print axioms anchored_bit_cut_multiplicand_words
#print axioms crossed_anchored_endpoint_words
#print axioms odd_dyadic_crossed_anchored_endpoint_iff
#print axioms anchored_interleaved_cut_parameters
#print axioms anchored_interleaved_multiplicand_width

end SemiprimeDiscussion
