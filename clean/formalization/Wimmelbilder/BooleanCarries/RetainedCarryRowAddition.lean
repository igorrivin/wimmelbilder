import Wimmelbilder.BooleanCarries.CarryPrefixComparator
import Wimmelbilder.BooleanCarries.CarryStateTelescope
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual addition cofactor of a retained carry row. The finite
small-output solution sets have odd cardinality for both incoming bits.
The ANF coefficient interpretation and affine-profile lower bound are
ordinary deductions, not assumptions or conclusions of this module. -/

/-- The two high output bits are (1-h,h), an affine binary encoding. -/
theorem retained_carry_output_encoding (H z h : ℕ) (hh : h ≤ 1) :
    H + z + H * h = z + H * (1 - h) + 2 * H * h := by
  have hb : h = 0 ∨ h = 1 := by omega
  rcases hb with rfl | rfl <;> simp <;> omega

/-- With selector one, low incoming bit c and public digit 1-c, the
actual natural carry equation is exactly the full addition equation. -/
theorem retained_carry_addition_cofactor_iff (H u v z h c : ℕ)
    (hc : c ≤ 1) :
    2 * (H + z + H * h) + (1 - c) =
        (2 * v + c) + (2 * H + 2 * u + 1) ↔
      z + H * h = u + v + c := by
  omega

/-- This cofactor retains both endpoint states and obeys their guards.
No private incoming state was dropped to obtain the addition graph. -/
theorem retained_carry_addition_cofactor_ranges (H u v z h c : ℕ)
    (hu : u < H) (hv : v < H) (hz : z < H)
    (hh : h ≤ 1) (hc : c ≤ 1)
    (hadd : z + H * h = u + v + c) :
    2 * H < 2 * H + 2 * u + 1 ∧
      2 * H + 2 * u + 1 < 4 * H ∧
      2 * v + c < 2 * H ∧
      2 * v + c < 2 * H + 2 * u + 1 ∧
      H + z + H * h < 2 * H + 2 * u + 1 ∧
      H + z + H * h < 4 * H := by
  have hb : h = 0 ∨ h = 1 := by omega
  rcases hb with rfl | rfl <;> simp at hadd ⊢ <;> omega

/-- The affine cofactor really selects the addition branch of the row. -/
theorem retained_carry_cofactor_low_bit (v c : ℕ) (hc : c ≤ 1) :
    (2 * v + c) % 2 = c ∧ (1 - c) + c = 1 := by
  omega

/-- The concrete cube used by the high-degree coefficient: both operand
words are retained, while only the low output bit is allowed to vary. -/
def lowOutputAdditionSolutions (M c : ℕ) : Finset ((ℕ × ℕ) × ℕ) :=
  (((Finset.range M).product (Finset.range M)).product (Finset.range 2)).filter
    fun p => p.1.1 + p.1.2 + c = p.2

/-- For zero incoming bit, all solutions are the three actual additions. -/
theorem low_output_addition_zero_set (M : ℕ) (hM : 2 ≤ M) :
    lowOutputAdditionSolutions M 0 =
      {((0, 0), 0), ((1, 0), 1), ((0, 1), 1)} := by
  apply Finset.ext
  intro p
  rcases p with ⟨⟨u, v⟩, z⟩
  simp [lowOutputAdditionSolutions]
  omega

/-- For incoming bit one, there is exactly the zero-plus-zero addition. -/
theorem low_output_addition_one_set (M : ℕ) (hM : 2 ≤ M) :
    lowOutputAdditionSolutions M 1 = {((0, 0), 1)} := by
  apply Finset.ext
  intro p
  rcases p with ⟨⟨u, v⟩, z⟩
  simp [lowOutputAdditionSolutions]
  omega

/-- The two counts are derived from the finite sets, not supplied as
coefficient assumptions. M=2^k is valid whenever k is positive. -/
theorem low_output_addition_card (M c : ℕ) (hM : 2 ≤ M) (hc : c ≤ 1) :
    (lowOutputAdditionSolutions M c).card = if c = 0 then 3 else 1 := by
  have hb : c = 0 ∨ c = 1 := by omega
  rcases hb with rfl | rfl
  · rw [low_output_addition_zero_set M hM]
    simp
  · rw [low_output_addition_one_set M hM]
    simp

/-- Both actual addition slices have odd cardinality. -/
theorem low_output_addition_parity (M c : ℕ) (hM : 2 ≤ M) (hc : c ≤ 1) :
    (lowOutputAdditionSolutions M c).card % 2 = 1 := by
  rw [low_output_addition_card M c hM hc]
  split <;> decide

/-- The positive two-row alternative uses the actual quotient/remainder
transition for multiplication by three, with three possible carry states. -/
theorem triple_digit_carry_step (bit carry : ℕ)
    (hbit : bit ≤ 1) (hcarry : carry ≤ 2) :
    (3 * bit + carry) % 2 < 2 ∧
      (3 * bit + carry) / 2 ≤ 2 ∧
      (3 * bit + carry) % 2 + 2 * ((3 * bit + carry) / 2) =
        3 * bit + carry := by
  omega

/-- The digit recurrence telescopes through any supplied finite word.
Output bits and carry states are actual quotient/remainder values. -/
theorem triple_digit_carry_telescope (bits output carry : ℕ → ℕ) (n : ℕ)
    (hout : ∀ i < n, output i = (3 * bits i + carry i) % 2)
    (hcarry : ∀ i < n, carry (i + 1) = (3 * bits i + carry i) / 2) :
    prefixWord output n + 2 ^ n * carry n =
      3 * prefixWord bits n + carry 0 := by
  have hr : ∀ i < n,
      2 * carry (i + 1) + output i = carry i + 3 * bits i := by
    intro i hi
    rw [hout i hi, hcarry i hi]
    omega
  have ht := carry_state_telescope carry output bits 3 n hr
  omega

#print axioms retained_carry_output_encoding
#print axioms retained_carry_addition_cofactor_iff
#print axioms retained_carry_addition_cofactor_ranges
#print axioms retained_carry_cofactor_low_bit
#print axioms low_output_addition_zero_set
#print axioms low_output_addition_one_set
#print axioms low_output_addition_card
#print axioms low_output_addition_parity
#print axioms triple_digit_carry_step
#print axioms triple_digit_carry_telescope

end SemiprimeDiscussion
