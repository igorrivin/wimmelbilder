import Mathlib.Algebra.Group.AddChar
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Finite quadratic identities on the actual nonnegative triangle.
The character is on integers and the target is any commutative ring.
Opposite frequencies replace complex conjugation in the algebraic core. -/

section
variable {R : Type*} [CommRing R]

/-- Total-degree layer coordinates give precisely the nonnegative triangle. -/
def triangleLayerIndexEquiv (C : ℕ) :
    {up : ℕ × ℕ // up.2 ≤ up.1 ∧ up.1 ≤ C} ≃
      {pq : ℕ × ℕ // pq.1 + pq.2 ≤ C} where
  toFun up := ⟨(up.1.2, up.1.1 - up.1.2), by
    have h := up.2
    simp only
    omega⟩
  invFun pq := ⟨(pq.1.1 + pq.1.2, pq.1.1), by
    have h := pq.2
    simp only
    omega⟩
  left_inv up := by
    apply Subtype.ext
    apply Prod.ext
    · have h := up.2
      simp only
      omega
    · rfl
  right_inv pq := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · simp

def triangleCharacterLayer (χ : AddChar ℤ R) (u : ℕ) : R :=
  ∑ p ∈ Finset.range (u + 1), χ (4 * (p : ℤ) * ((u : ℤ) - p))

/-- The indices are the actual pairs `(p,u-p)` with `p+q=u≤C`. -/
def quadraticTriangle (χ : AddChar ℤ R) (C : ℕ) : R :=
  ∑ u ∈ Finset.range (C + 1), triangleCharacterLayer χ u

def evenSquarePrefix (χ : AddChar ℤ R) (n : ℕ) : R :=
  ∑ k ∈ Finset.range n, χ (4 * (k : ℤ) ^ 2)

def oddSquarePrefix (χ : AddChar ℤ R) (n : ℕ) : R :=
  ∑ k ∈ Finset.range n, χ ((2 * (k : ℤ) + 1) ^ 2)

/-- The layer phase is the product of the two actual natural coordinates. -/
theorem triangleCharacterLayer_nat_product (χ : AddChar ℤ R) (u : ℕ) :
    triangleCharacterLayer χ u =
      ∑ p ∈ Finset.range (u + 1), χ ((4 * p * (u - p) : ℕ) : ℤ) := by
  apply Finset.sum_congr rfl
  intro p hp
  have hp' : p ≤ u := by simpa using Finset.mem_range.mp hp
  simp only [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_sub hp']

private theorem character_opposite_mul (χ : AddChar ℤ R) (x : ℤ) :
    χ x * χ (-x) = 1 := by
  rw [← χ.map_add_eq_mul]
  simp

private theorem range_even_odd (f : ℕ → R) (m : ℕ) :
    (∑ u ∈ Finset.range (2 * m), f u) =
      (∑ j ∈ Finset.range m, f (2 * j)) +
        ∑ j ∈ Finset.range m, f (2 * j + 1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have he : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
    rw [he, Finset.sum_range_succ, Finset.sum_range_succ, ih]
    simp only [Finset.sum_range_succ]
    ring

/-- Reindexing an even total-degree slice by the two possible differences. -/
theorem triangleCharacterLayer_even (χ : AddChar ℤ R) (m : ℕ) :
    triangleCharacterLayer χ (2 * m) =
      2 * χ (4 * (m : ℤ) ^ 2) *
        (∑ k ∈ Finset.range (m + 1), χ (-(4 * (k : ℤ) ^ 2))) -
          χ (4 * (m : ℤ) ^ 2) := by
  let f : ℕ → R := fun k => χ (4 * (m : ℤ) ^ 2 - 4 * (k : ℤ) ^ 2)
  have hleft :
      (∑ p ∈ Finset.range (m + 1),
        χ (4 * (p : ℤ) * ((2 * m : ℕ) - (p : ℤ)))) =
        ∑ k ∈ Finset.range (m + 1), f k := by
    rw [← Finset.sum_range_reflect]
    apply Finset.sum_congr rfl
    intro k hk
    have hk' : k ≤ m := by simpa using (Finset.mem_range.mp hk)
    simp only [Nat.add_sub_cancel, Nat.cast_sub hk', Nat.cast_mul, Nat.cast_ofNat]
    unfold f
    congr 1
    ring
  have hright :
      (∑ j ∈ Finset.range m,
        χ (4 * ((m + 1 + j : ℕ) : ℤ) *
          (((2 * m : ℕ) : ℤ) - ((m + 1 + j : ℕ) : ℤ)))) =
        ∑ j ∈ Finset.range m, f (j + 1) := by
    apply Finset.sum_congr rfl
    intro j _
    unfold f
    push_cast
    congr 1
    ring
  have hf : (∑ k ∈ Finset.range (m + 1), f k) =
      χ (4 * (m : ℤ) ^ 2) *
        ∑ k ∈ Finset.range (m + 1), χ (-(4 * (k : ℤ) ^ 2)) := by
    simp only [f, sub_eq_add_neg, χ.map_add_eq_mul, Finset.mul_sum]
  have hshift := Finset.sum_range_succ' f m
  unfold triangleCharacterLayer
  rw [show 2 * m + 1 = (m + 1) + m by omega, Finset.sum_range_add]
  rw [hleft, hright]
  have hzero : f 0 = χ (4 * (m : ℤ) ^ 2) := by simp [f]
  rw [hzero] at hshift
  linear_combination 2 * hf - hshift

/-- Reindexing an odd total-degree slice by the two odd differences. -/
theorem triangleCharacterLayer_odd (χ : AddChar ℤ R) (m : ℕ) :
    triangleCharacterLayer χ (2 * m + 1) =
      2 * χ ((2 * (m : ℤ) + 1) ^ 2) *
        (∑ k ∈ Finset.range (m + 1), χ (-((2 * (k : ℤ) + 1) ^ 2))) := by
  let f : ℕ → R := fun k =>
    χ ((2 * (m : ℤ) + 1) ^ 2 - (2 * (k : ℤ) + 1) ^ 2)
  have hleft :
      (∑ p ∈ Finset.range (m + 1),
        χ (4 * (p : ℤ) * (((2 * m + 1 : ℕ) : ℤ) - p))) =
        ∑ k ∈ Finset.range (m + 1), f k := by
    rw [← Finset.sum_range_reflect]
    apply Finset.sum_congr rfl
    intro k hk
    have hk' : k ≤ m := by simpa using (Finset.mem_range.mp hk)
    simp only [Nat.add_sub_cancel, Nat.cast_sub hk', Nat.cast_mul,
      Nat.cast_add, Nat.cast_ofNat]
    unfold f
    congr 1
    ring
  have hright :
      (∑ j ∈ Finset.range (m + 1),
        χ (4 * ((m + 1 + j : ℕ) : ℤ) *
          (((2 * m + 1 : ℕ) : ℤ) - ((m + 1 + j : ℕ) : ℤ)))) =
        ∑ k ∈ Finset.range (m + 1), f k := by
    apply Finset.sum_congr rfl
    intro j _
    unfold f
    push_cast
    congr 1
    ring
  have hf : (∑ k ∈ Finset.range (m + 1), f k) =
      χ ((2 * (m : ℤ) + 1) ^ 2) *
        ∑ k ∈ Finset.range (m + 1), χ (-((2 * (k : ℤ) + 1) ^ 2)) := by
    simp only [f, sub_eq_add_neg, χ.map_add_eq_mul, Finset.mul_sum]
  unfold triangleCharacterLayer
  rw [show 2 * m + 1 + 1 = (m + 1) + (m + 1) by omega,
    Finset.sum_range_add, hleft, hright, hf]
  ring

def lowerCharacterPair (χ : AddChar ℤ R) (v : ℕ → ℤ) (n : ℕ) : R :=
  ∑ j ∈ Finset.range n, χ (v j) *
    (∑ k ∈ Finset.range (j + 1), χ (-(v k)))

/-- The actual two triangular sums fill a square, counting its diagonal twice. -/
theorem character_lower_pair (χ : AddChar ℤ R) (v : ℕ → ℤ) (n : ℕ) :
    lowerCharacterPair χ v n + lowerCharacterPair (χ.mulShift (-1)) v n =
      (∑ k ∈ Finset.range n, χ (v k)) *
        (∑ k ∈ Finset.range n, χ (-(v k))) + (n : R) := by
  induction n with
  | zero => simp [lowerCharacterPair]
  | succ n ih =>
    simp only [lowerCharacterPair, Finset.sum_range_succ] at ih ⊢
    simp only [AddChar.mulShift_apply, neg_one_mul, neg_neg] at ih ⊢
    push_cast
    have hu := character_opposite_mul χ (v n)
    linear_combination ih + hu

private theorem quadraticTriangle_split (χ : AddChar ℤ R) (C : ℕ) :
    quadraticTriangle χ C =
      2 * lowerCharacterPair χ (fun k => 4 * (k : ℤ) ^ 2) (C / 2 + 1) -
        evenSquarePrefix χ (C / 2 + 1) +
          2 * lowerCharacterPair χ (fun k => (2 * (k : ℤ) + 1) ^ 2) ((C + 1) / 2) := by
  have hs (n : ℕ) :
      (∑ u ∈ Finset.range (2 * n), triangleCharacterLayer χ u) =
        2 * lowerCharacterPair χ (fun k => 4 * (k : ℤ) ^ 2) n -
          evenSquarePrefix χ n +
            2 * lowerCharacterPair χ (fun k => (2 * (k : ℤ) + 1) ^ 2) n := by
    rw [range_even_odd]
    simp_rw [triangleCharacterLayer_even, triangleCharacterLayer_odd]
    simp only [lowerCharacterPair, evenSquarePrefix, Finset.sum_sub_distrib,
      ← Finset.mul_sum, mul_assoc]
  have hmod : C % 2 = 0 ∨ C % 2 = 1 := by omega
  rcases hmod with hmod | hmod
  · have he : C = 2 * (C / 2) := by omega
    have ho : (C + 1) / 2 = C / 2 := by omega
    unfold quadraticTriangle
    rw [he, Finset.sum_range_succ, hs, triangleCharacterLayer_even]
    rw [show (2 * (C / 2)) / 2 = C / 2 by omega]
    rw [show (2 * (C / 2) + 1) / 2 = C / 2 by omega]
    simp only [lowerCharacterPair, evenSquarePrefix, Finset.sum_range_succ]
    ring
  · have he : C + 1 = 2 * ((C + 1) / 2) := by omega
    have ho : C / 2 + 1 = (C + 1) / 2 := by omega
    unfold quadraticTriangle
    rw [he, hs, ho]
    simp

/-- The full actual triangle reduces to two quadratic prefixes after adding
the opposite-frequency triangle. This is division-free, including `C=0`. -/
theorem quadraticTriangle_opposite (χ : AddChar ℤ R) (C : ℕ) :
    quadraticTriangle χ C + quadraticTriangle (χ.mulShift (-1)) C =
      2 * (evenSquarePrefix χ (C / 2 + 1) *
        evenSquarePrefix (χ.mulShift (-1)) (C / 2 + 1) +
        oddSquarePrefix χ ((C + 1) / 2) *
        oddSquarePrefix (χ.mulShift (-1)) ((C + 1) / 2) + (C + 1 : ℕ)) -
      evenSquarePrefix χ (C / 2 + 1) -
        evenSquarePrefix (χ.mulShift (-1)) (C / 2 + 1) := by
  rw [quadraticTriangle_split, quadraticTriangle_split]
  have he := character_lower_pair χ (fun k => 4 * (k : ℤ) ^ 2) (C / 2 + 1)
  have ho := character_lower_pair χ (fun k => (2 * (k : ℤ) + 1) ^ 2) ((C + 1) / 2)
  simp only [evenSquarePrefix, oddSquarePrefix, AddChar.mulShift_apply,
    neg_one_mul] at he ho ⊢
  have hc : ((C / 2 + 1 : ℕ) : R) + (((C + 1) / 2 : ℕ) : R) = (C + 1 : ℕ) := by
    rw [← Nat.cast_add]
    congr 1
    omega
  linear_combination 2 * he + 2 * ho + 2 * hc

end

#print axioms triangleLayerIndexEquiv
#print axioms triangleCharacterLayer_nat_product
#print axioms triangleCharacterLayer_even
#print axioms triangleCharacterLayer_odd
#print axioms character_lower_pair
#print axioms quadraticTriangle_opposite

end SemiprimeDiscussion
