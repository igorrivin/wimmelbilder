import Wimmelbilder.GuardedCarryMask

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual quarter-threshold carry identities and the one-residue compact-mask
compiler. The cyclic base-five family, its root readout, and operation costs
are ordinary applications, not assumptions hidden in these statements. -/

theorem four_residue_carry_quotient (H c v d : ℕ) :
    c * (4 * v + d) / (4 * H) = (c * v + c * d / 4) / H := by
  have hsplit : c * (4 * v + d) / 4 = c * v + c * d / 4 := by
    rw [show c * (4 * v + d) = c * d + 4 * (c * v) by ring,
      Nat.add_mul_div_left _ _ (by decide : 0 < 4)]
    omega
  calc
    c * (4 * v + d) / (4 * H) = (c * (4 * v + d) / 4) / H := by
      rw [Nat.div_div_eq_div_mul]
    _ = (c * v + c * d / 4) / H := by rw [hsplit]

theorem four_residue_carry_mask_bit (H c v d : ℕ) (hH : 0 < H) :
    (c * (4 * v + d) / (4 * H)) % 2 =
      if H ≤ (c * v + c * d / 4) % (2 * H) then 1 else 0 := by
  rw [four_residue_carry_quotient]
  have he := quotient_parity_upper_half (c * v + c * d / 4) H hH
  have hb := Nat.mod_lt ((c * v + c * d / 4) / H) (by decide : 0 < 2)
  split_ifs with h
  · exact he.mpr h
  · omega

theorem quarter_prefix_residue_three (Q v : ℕ) (hQ : 0 < Q)
    (hx : 4 * v + 3 < 4 * Q) :
    (if 4 * v + 3 < Q then 1 else 0) =
      (((1 + Q) * (4 * v + 3) / (4 * Q)) % 2 + (1 + v) % 2) % 2 := by
  have hsplit : (1 + Q) * (4 * v + 3) / (4 * Q) =
      (4 * v + 3 + 3 * Q) / (4 * Q) + v := by
    rw [show (1 + Q) * (4 * v + 3) =
        (4 * v + 3 + 3 * Q) + (4 * Q) * v by ring,
      Nat.add_mul_div_left _ _ (by omega)]
  rw [hsplit]
  by_cases h : 4 * v + 3 < Q
  · have hzero : (4 * v + 3 + 3 * Q) / (4 * Q) = 0 :=
      Nat.div_eq_of_lt (by omega)
    rw [hzero]
    simp only [ite_eq_left h]
    omega
  · have hone : (4 * v + 3 + 3 * Q) / (4 * Q) = 1 :=
      Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [hone]
    simp only [ite_eq_right h]
    omega

theorem quarter_prefix_residue_one (Q v : ℕ) (hQ : 0 < Q)
    (hx : 4 * v + 1 < 4 * Q) :
    (if 4 * v + 1 < Q then 1 else 0) =
      (((1 + 3 * Q) * (4 * v + 1) / (4 * Q)) % 2 + (1 + v) % 2) % 2 := by
  have hsplit : (1 + 3 * Q) * (4 * v + 1) / (4 * Q) =
      (4 * v + 1 + 3 * Q) / (4 * Q) + 3 * v := by
    rw [show (1 + 3 * Q) * (4 * v + 1) =
        (4 * v + 1 + 3 * Q) + (4 * Q) * (3 * v) by ring,
      Nat.add_mul_div_left _ _ (by omega)]
  rw [hsplit]
  by_cases h : 4 * v + 1 < Q
  · have hzero : (4 * v + 1 + 3 * Q) / (4 * Q) = 0 :=
      Nat.div_eq_of_lt (by omega)
    rw [hzero]
    simp only [ite_eq_left h]
    omega
  · have hone : (4 * v + 1 + 3 * Q) / (4 * Q) = 1 :=
      Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [hone]
    simp only [ite_eq_right h]
    omega

/-- Exact physical quarter-prefix on odd canonical arguments. The selected
carry is at scale 1+3Q on residue one, and at scale 1+Q on residue three. -/
theorem physical_quarter_prefix_carry (Q x : ℕ) (hQ : 0 < Q)
    (hodd : x % 2 = 1) (hx : x < 4 * Q) :
    (if x < Q then 1 else 0) =
      ((if x % 4 = 1 then ((1 + 3 * Q) * x / (4 * Q)) % 2
        else ((1 + Q) * x / (4 * Q)) % 2) +
        (if x % 8 < 4 then 1 else 0)) % 2 := by
  have hr : x % 4 = 1 ∨ x % 4 = 3 := by omega
  rcases hr with hr | hr
  · have he : x = 4 * (x / 4) + 1 := by omega
    have hcoarse : (if x % 8 < 4 then 1 else 0) = (1 + x / 4) % 2 := by
      split_ifs <;> omega
    rw [ite_eq_left hr, hcoarse]
    simpa only [← he] using quarter_prefix_residue_one Q (x / 4) hQ (by omega)
  · have he : x = 4 * (x / 4) + 3 := by omega
    have hcoarse : (if x % 8 < 4 then 1 else 0) = (1 + x / 4) % 2 := by
      split_ifs <;> omega
    rw [ite_eq_right (by omega : ¬x % 4 = 1), hcoarse]
    simpa only [← he] using quarter_prefix_residue_three Q (x / 4) hQ (by omega)

theorem four_residue_index_power {R : Type*} [CommMonoid R]
    (z : R) (v rho : ℕ) :
    z ^ (2 * v + rho) = z ^ rho * (z ^ 2) ^ v := by
  rw [pow_add, pow_mul, mul_comm]

theorem binary_square_bijective {F : Type*} [Field F] [CharP F 2] [Fintype F] :
    Function.Bijective (fun z : F => z ^ 2) := by
  apply (Fintype.bijective_iff_injective_and_card _).mpr
  refine ⟨?_, rfl⟩
  intro x y h
  change x ^ 2 = y ^ 2 at h
  apply binary_fourth_power_injective
  calc
    x ^ 4 = (x ^ 2) ^ 2 := by ring
    _ = (y ^ 2) ^ 2 := congrArg (fun z : F => z ^ 2) h
    _ = y ^ 4 := by ring

/-- Shared square sampling preserves the finite sum of all supplied call
costs. No normalization or independence assumption is used. -/
theorem square_power_shared_cost {F I : Type*} [Field F] [CharP F 2] [Fintype F]
    (queries : Finset I) (C : I → F → ℚ) :
    (∑ z, ∑ i ∈ queries, C i (z ^ 2)) = ∑ i ∈ queries, ∑ z, C i z := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  exact Fintype.sum_bijective (fun z : F => z ^ 2)
    binary_square_bijective _ (C i) (fun _ => rfl)

#print axioms four_residue_carry_quotient
#print axioms four_residue_carry_mask_bit
#print axioms quarter_prefix_residue_three
#print axioms quarter_prefix_residue_one
#print axioms physical_quarter_prefix_carry
#print axioms four_residue_index_power
#print axioms binary_square_bijective
#print axioms square_power_shared_cost

end SemiprimeDiscussion
