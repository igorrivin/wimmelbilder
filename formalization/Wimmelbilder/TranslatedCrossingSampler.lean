import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Int.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

/-! The actual three-bit translated crossing, over the integers.
Finite Boolean identities are proved by kernel reduction. The average is
stated without division: its eight summands equal eight times the crossing.
No external tensor evaluator or complexity premise is imported. -/

abbrev CrossingBits := Bool × Bool × Bool

def crossingZero : CrossingBits := (false, false, false)

def crossingXor (x y : CrossingBits) : CrossingBits :=
  (Bool.xor x.1 y.1, Bool.xor x.2.1 y.2.1, Bool.xor x.2.2 y.2.2)

def crossingDot (x y : CrossingBits) : Bool :=
  Bool.xor (x.1 && y.1)
    (Bool.xor (x.2.1 && y.2.1) (x.2.2 && y.2.2))

def crossingSign (b : Bool) : ℤ := if b then -1 else 1

def crossingCharacter (x y : CrossingBits) : ℤ := crossingSign (crossingDot x y)

/-- The concrete nonlinear permutation used by the source crossing. -/
def crossingPermutation (p : CrossingBits) : CrossingBits :=
  (Bool.xor p.1 (p.2.1 && p.2.2),
    Bool.xor (Bool.xor p.1 p.2.1) (p.1 && p.2.2),
    Bool.xor (Bool.xor (Bool.xor p.1 p.2.1) p.2.2) (p.1 && p.2.1))

theorem crossing_permutation_bijective : Function.Bijective crossingPermutation := by
  constructor
  · exact (by decide : ∀ x y : CrossingBits,
      crossingPermutation x = crossingPermutation y → x = y)
  · exact (by decide : ∀ y : CrossingBits, ∃ x : CrossingBits,
      crossingPermutation x = y)

private theorem crossing_xor_assoc (a b c : CrossingBits) :
    crossingXor a (crossingXor b c) = crossingXor (crossingXor a b) c := by
  exact (by decide : ∀ a b c : CrossingBits,
    crossingXor a (crossingXor b c) = crossingXor (crossingXor a b) c) a b c

private theorem crossing_xor_comm (a b : CrossingBits) :
    crossingXor a b = crossingXor b a := by
  exact (by decide : ∀ a b : CrossingBits, crossingXor a b = crossingXor b a) a b

private theorem crossing_xor_cancel (a h : CrossingBits) :
    crossingXor (crossingXor a h) h = a := by
  exact (by decide : ∀ a h : CrossingBits,
    crossingXor (crossingXor a h) h = a) a h

private theorem crossing_xor_zero_iff (a b : CrossingBits) :
    crossingXor a b = crossingZero ↔ a = b := by
  exact (by decide : ∀ a b : CrossingBits,
    crossingXor a b = crossingZero ↔ a = b) a b

private theorem crossing_character_right (x y h : CrossingBits) :
    crossingCharacter x (crossingXor y h) =
      crossingCharacter x y * crossingCharacter x h := by
  exact (by decide : ∀ x y h : CrossingBits,
    crossingCharacter x (crossingXor y h) =
      crossingCharacter x y * crossingCharacter x h) x y h

private theorem crossing_character_left (x v h : CrossingBits) :
    crossingCharacter (crossingXor x v) h =
      crossingCharacter x h * crossingCharacter v h := by
  exact (by decide : ∀ x v h : CrossingBits,
    crossingCharacter (crossingXor x v) h =
      crossingCharacter x h * crossingCharacter v h) x v h

/-- Actual Fourier cancellation on the eight Boolean triples. -/
theorem crossing_character_sum (x : CrossingBits) :
    (∑ h : CrossingBits, crossingCharacter x h) =
      if x = crossingZero then 8 else 0 := by
  exact (by decide : ∀ x : CrossingBits,
    (∑ h : CrossingBits, crossingCharacter x h) =
      if x = crossingZero then 8 else 0) x

def crossingRx (x y u v : CrossingBits) : ℤ :=
  if crossingXor x y = crossingXor u v then
    crossingCharacter (crossingPermutation x) y *
      crossingCharacter (crossingPermutation v) u
  else 0

def crossingDelta (x y u v : CrossingBits) : ℤ :=
  if x = v ∧ y = u then 1 else 0

private theorem crossing_shift_balance (x y u v h : CrossingBits) :
    crossingXor x (crossingXor y h) = crossingXor (crossingXor u h) v ↔
      crossingXor x y = crossingXor u v := by
  have he : crossingXor (crossingXor u h) v =
      crossingXor (crossingXor u v) h := by
    rw [← crossing_xor_assoc, crossing_xor_comm h v, crossing_xor_assoc]
  rw [crossing_xor_assoc, he]
  constructor
  · intro hh
    have hc := congrArg (fun z => crossingXor z h) hh
    simpa only [crossing_xor_cancel] using hc
  · intro hh
    exact congrArg (fun z => crossingXor z h) hh

/-- Translating both middle legs preserves the balance constraint and
introduces the explicit character of F(x)+F(v). -/
theorem translated_crossing_fourier (x y u v h : CrossingBits) :
    crossingRx x (crossingXor y h) (crossingXor u h) v =
      crossingRx x y u v *
        crossingCharacter (crossingXor (crossingPermutation x) (crossingPermutation v)) h := by
  unfold crossingRx
  simp only [crossing_shift_balance]
  by_cases hb : crossingXor x y = crossingXor u v
  · simp only [hb, ite_true, crossing_character_right, crossing_character_left]
    ring
  · simp [hb]

private theorem crossing_rx_diagonal (x y u : CrossingBits) :
    crossingRx x y u x = if y = u then 1 else 0 := by
  exact (by decide : ∀ x y u : CrossingBits,
    crossingRx x y u x = if y = u then 1 else 0) x y u

/-- The exact translation sum, with no inverse of eight or other unit
assumption. The crossing on the right is derived from the actual F. -/
theorem translated_crossing_sum (x y u v : CrossingBits) :
    (∑ h : CrossingBits, crossingRx x (crossingXor y h) (crossingXor u h) v) =
      8 * crossingDelta x y u v := by
  simp_rw [translated_crossing_fourier]
  rw [← Finset.mul_sum, crossing_character_sum]
  simp only [crossing_xor_zero_iff]
  by_cases hv : x = v
  · subst v
    rw [crossing_rx_diagonal]
    by_cases hy : y = u <;> simp [crossingDelta, hy]
  · have hf : crossingPermutation x ≠ crossingPermutation v :=
      fun h => hv (crossing_permutation_bijective.1 h)
    simp [hf, crossingDelta, hv]

/-- Each sample factors through an actual three-bit index. -/
def translatedCrossingLeft (h x y s : CrossingBits) : ℤ :=
  if crossingXor x (crossingXor y h) = s then
    crossingCharacter (crossingPermutation x) (crossingXor y h) else 0

def translatedCrossingRight (h u v s : CrossingBits) : ℤ :=
  if crossingXor (crossingXor u h) v = s then
    crossingCharacter (crossingPermutation v) (crossingXor u h) else 0

theorem translated_crossing_row_factor (h x y u v : CrossingBits) :
    (∑ s : CrossingBits, translatedCrossingLeft h x y s * translatedCrossingRight h u v s) =
      crossingRx x (crossingXor y h) (crossingXor u h) v := by
  classical
  rw [Finset.sum_eq_single (crossingXor x (crossingXor y h))]
  · unfold translatedCrossingLeft translatedCrossingRight crossingRx
    by_cases he : crossingXor x (crossingXor y h) = crossingXor (crossingXor u h) v
    · simp [he]
    · simp [he, Ne.symm he]
  · intro s _ hs
    simp [translatedCrossingLeft, Ne.symm hs]
  · intro ha
    exact False.elim (ha (Finset.mem_univ _))

/-- Exact linearity for any finite, integer-weighted environment. It does
not require positivity, independent coordinates, or a scalar decoder. -/
theorem translated_crossing_weighted_sum {ι : Type*} (s : Finset ι)
    (w : ι → ℤ) (x y u v : ι → CrossingBits) :
    (∑ h : CrossingBits, ∑ i ∈ s,
      w i * crossingRx (x i) (crossingXor (y i) h) (crossingXor (u i) h) (v i)) =
      8 * ∑ i ∈ s, w i * crossingDelta (x i) (y i) (u i) (v i) := by
  rw [Finset.sum_comm]
  calc
    (∑ i ∈ s, ∑ h : CrossingBits,
        w i * crossingRx (x i) (crossingXor (y i) h) (crossingXor (u i) h) (v i)) =
        ∑ i ∈ s, w i * (8 * crossingDelta (x i) (y i) (u i) (v i)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [← Finset.mul_sum, translated_crossing_sum]
    _ = 8 * ∑ i ∈ s, w i * crossingDelta (x i) (y i) (u i) (v i) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      ring

/-- The exact finite correction product for squaring group sizes. This
is division-free; specializing x to an inverse needs its own unit guard. -/
theorem dyadic_width_correction_product {R : Type*} [CommRing R] (x : R) (n : ℕ) :
    (1 - x) * (∏ j ∈ Finset.range n, (1 + x ^ (2 ^ j))) =
      1 - x ^ (2 ^ n) := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.prod_range_succ, ← mul_assoc, ih, pow_succ 2 n, pow_mul]
      ring

#print axioms crossing_permutation_bijective
#print axioms crossing_character_sum
#print axioms translated_crossing_fourier
#print axioms translated_crossing_sum
#print axioms translated_crossing_row_factor
#print axioms translated_crossing_weighted_sum
#print axioms dyadic_width_correction_product

end SemiprimeDiscussion
