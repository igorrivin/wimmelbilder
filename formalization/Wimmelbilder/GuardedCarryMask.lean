import Wimmelbilder.CyclicGateInverse
import Wimmelbilder.BoundedFiberCost

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual quotient arithmetic for the two-residue compact-mask compiler,
the physical half-prefix carry identity, and exact finite cost preservation
by the shared fourth-power sample. The compiler and execution costs remain
separate from these identities. -/

theorem guarded_carry_quotient (H c v d : ℕ) :
    c * (8 * v + d) / (8 * H) = (c * v + c * d / 8) / H := by
  have hsplit : c * (8 * v + d) / 8 = c * v + c * d / 8 := by
    rw [show c * (8 * v + d) = c * d + 8 * (c * v) by ring,
      Nat.add_mul_div_left _ _ (by decide : 0 < 8)]
    omega
  calc
    c * (8 * v + d) / (8 * H) = (c * (8 * v + d) / 8) / H := by
      rw [Nat.div_div_eq_div_mul]
    _ = (c * v + c * d / 8) / H := by rw [hsplit]

theorem quotient_parity_upper_half (a H : ℕ) (hH : 0 < H) :
    (a / H) % 2 = 1 ↔ H ≤ a % (2 * H) := by
  rw [← Nat.mod_mul_left_div_self a H 2]
  have hr : a % (2 * H) < 2 * H := Nat.mod_lt _ (by omega)
  have hq : a % (2 * H) / H < 2 := by
    apply (Nat.div_lt_iff_lt_mul hH).mpr
    simpa only [Nat.mul_comm] using hr
  have he : H ≤ a % (2 * H) ↔ 1 ≤ a % (2 * H) / H := by
    have hx : 1 ≤ a % (2 * H) / H ↔ 1 * H ≤ a % (2 * H) :=
      Nat.le_div_iff_mul_le hH
    simpa only [Nat.one_mul] using hx.symm
  omega

theorem guarded_carry_upper_half (H c v d : ℕ) (hH : 0 < H) :
    (c * (8 * v + d) / (8 * H)) % 2 = 1 ↔
      H ≤ (c * v + c * d / 8) % (2 * H) := by
  rw [guarded_carry_quotient]
  exact quotient_parity_upper_half _ H hH

theorem guarded_carry_mask_bit (H c v d : ℕ) (hH : 0 < H) :
    (c * (8 * v + d) / (8 * H)) % 2 =
      if H ≤ (c * v + c * d / 8) % (2 * H) then 1 else 0 := by
  have hb := Nat.mod_lt (c * (8 * v + d) / (8 * H)) (by decide : 0 < 2)
  have he := guarded_carry_upper_half H c v d hH
  split_ifs with h
  · exact he.mpr h
  · omega

theorem odd_coset_index (v rho : ℕ) :
    (8 * v + (2 * rho + 1) - 1) / 2 = 4 * v + rho := by
  omega

theorem odd_coset_range (H v rho : ℕ) (hrho : rho < 4) :
    8 * v + (2 * rho + 1) < 8 * H ↔ v < H := by
  omega

theorem odd_coset_remainder (v rho : ℕ) (hrho : rho < 4) :
    (8 * v + (2 * rho + 1)) % 8 = 2 * rho + 1 := by
  omega

theorem guarded_carry_parameter_reduction (H c v d : ℕ) :
    (c * v + c * d / 8) % (2 * H) =
      ((c % (2 * H)) * v + (c * d / 8) % (2 * H)) % (2 * H) := by
  simp only [Nat.add_mod, Nat.mul_mod, Nat.mod_mod]

/-- The physical half-prefix is one actual carry and one residue-mod-four
mask. The argument uses the odd coordinate x = 2u+1, with K = 4H. -/
theorem physical_half_prefix_carry (H u : ℕ) (hH : 0 < H)
    (hu : 2 * u + 1 < 4 * H) :
    (if 2 * u + 1 < 2 * H then 1 else 0) =
      (((1 + 2 * H) * (2 * u + 1) / (4 * H)) % 2 +
        (if (2 * u + 1) % 4 = 1 then 1 else 0)) % 2 := by
  have hsplit : (1 + 2 * H) * (2 * u + 1) / (4 * H) =
      (2 * u + 1 + 2 * H) / (4 * H) + u := by
    rw [show (1 + 2 * H) * (2 * u + 1) =
        (2 * u + 1 + 2 * H) + (4 * H) * u by ring,
      Nat.add_mul_div_left _ _ (by omega)]
  rw [hsplit]
  by_cases h : 2 * u + 1 < 2 * H
  · have hq : (2 * u + 1 + 2 * H) / (4 * H) = 0 :=
      Nat.div_eq_of_lt (by omega)
    rw [hq]
    split_ifs <;> omega
  · have hq : (2 * u + 1 + 2 * H) / (4 * H) = 1 :=
      Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [hq]
    split_ifs <;> omega

theorem odd_coset_power {R : Type*} [CommMonoid R] (z : R) (v rho : ℕ) :
    z ^ (4 * v + rho) = z ^ rho * (z ^ 4) ^ v := by
  rw [pow_add, pow_mul, mul_comm]

section FiniteField

variable {F : Type*} [Field F] [CharP F 2]

theorem binary_fourth_power_injective : Function.Injective (fun z : F => z ^ 4) := by
  have hsquare : Function.Injective (fun z : F => z ^ 2) := by
    intro x y h
    change x ^ 2 = y ^ 2 at h
    have hz : (x + y) ^ 2 = 0 := by
      rw [CharTwo.add_sq, h, CharTwo.add_self_eq_zero]
    have hz' : (x + y) * (x + y) = 0 := by simpa only [pow_two] using hz
    exact CharTwo.add_eq_zero.mp (mul_self_eq_zero.mp hz')
  intro x y h
  apply hsquare
  apply hsquare
  simpa only [← pow_mul] using h

variable [Fintype F]

theorem binary_fourth_power_bijective : Function.Bijective (fun z : F => z ^ 4) :=
  (Fintype.bijective_iff_injective_and_card _).mpr
    ⟨binary_fourth_power_injective, rfl⟩

/-- Exact unnormalised uniform-mean identity; dividing by the field's
cardinality gives equality of mean costs, including the sample zero. -/
theorem fourth_power_sum_cost (C : F → ℚ) :
    (∑ z, C (z ^ 4)) = ∑ z, C z := by
  exact Fintype.sum_bijective (fun z : F => z ^ 4)
    binary_fourth_power_bijective _ C (fun _ => rfl)

/-- All calls use the same sample; no independence premise is needed. -/
theorem fourth_power_shared_cost {I : Type*} (queries : Finset I) (C : I → F → ℚ) :
    (∑ z, ∑ i ∈ queries, C i (z ^ 4)) = ∑ i ∈ queries, ∑ z, C i z := by
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl (fun i _ => fourth_power_sum_cost (C i))

end FiniteField

#print axioms guarded_carry_quotient
#print axioms quotient_parity_upper_half
#print axioms guarded_carry_upper_half
#print axioms guarded_carry_mask_bit
#print axioms odd_coset_index
#print axioms odd_coset_range
#print axioms odd_coset_remainder
#print axioms guarded_carry_parameter_reduction
#print axioms physical_half_prefix_carry
#print axioms odd_coset_power
#print axioms binary_fourth_power_injective
#print axioms binary_fourth_power_bijective
#print axioms fourth_power_sum_cost
#print axioms fourth_power_shared_cost

end SemiprimeDiscussion
