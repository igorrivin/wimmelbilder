import Wimmelbilder.StreamPowers
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat

namespace SemiprimeDiscussion

/-- A collision in a filtered power table gives an annihilating exponent.
Only left cancellation is required; the relation is not assumed beforehand. -/
theorem filtered_collision_annihilates {G : Type*} [Monoid G] [IsLeftCancelMul G]
    (u : G) (E i j : ℕ) (hij : i ≤ j)
    (hcollision : (u ^ E) ^ j = (u ^ E) ^ i) :
    u ^ (E * (j - i)) = 1 := by
  have hindex : j = i + (j - i) := by omega
  rw [hindex, pow_add] at hcollision
  have hcancel : (u ^ E) ^ (j - i) = 1 := by
    apply mul_left_cancel (a := (u ^ E) ^ i)
    simpa only [mul_one] using hcollision
  simpa only [pow_mul] using hcancel

/-- Distinct increasing table indices and a positive initial filter give
    a positive relation exponent, excluding the vacuous exponent zero. -/
theorem filtered_collision_positive (E i j : ℕ)
    (hE : 0 < E) (hij : i < j) : 0 < E * (j - i) := by
  exact Nat.mul_pos hE (Nat.sub_pos_of_lt hij)

/-- Finite output-concentration transfer. The arithmetic justification for
`readout i ≥ c * weight i` remains an explicit premise. -/
theorem relation_collision_mass_bound {I : Type*}
    (catalog : Finset I) (weight readout : I → ℚ) (c : ℚ)
    (hweight : ∀ i ∈ catalog, 0 ≤ weight i)
    (hreadout : ∀ i ∈ catalog, c * weight i ≤ readout i) :
    c * (catalog.sum fun i => weight i ^ 2) ≤
      catalog.sum (fun i => weight i * readout i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  calc
    c * weight i ^ 2 = weight i * (c * weight i) := by
      simp only [pow_two, mul_left_comm]
    _ ≤ weight i * readout i := mul_le_mul_of_nonneg_left (hreadout i hi) (hweight i hi)

/-- A public finite catalog gives the rational lower bound c*tau^2/card.
The denominator-free statement also handles the empty catalog. -/
theorem relation_catalog_transfer {I : Type*}
    (catalog : Finset I) (weight readout : I → ℚ) (c : ℚ) (hc : 0 ≤ c)
    (hweight : ∀ i ∈ catalog, 0 ≤ weight i)
    (hreadout : ∀ i ∈ catalog, c * weight i ≤ readout i) :
    c * (catalog.sum weight) ^ 2 ≤
      (catalog.card : ℚ) * catalog.sum (fun i => weight i * readout i) := by
  have hcauchy : (catalog.sum weight) ^ 2 ≤
      (catalog.card : ℚ) * catalog.sum (fun i => weight i ^ 2) := by
    simpa only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] using
      (Finset.sum_mul_sq_le_sq_mul_sq catalog (fun _ => (1 : ℚ)) weight)
  have hmass := relation_collision_mass_bound catalog weight readout c hweight hreadout
  calc
    c * (catalog.sum weight) ^ 2 ≤
        c * ((catalog.card : ℚ) * catalog.sum (fun i => weight i ^ 2)) :=
      mul_le_mul_of_nonneg_left hcauchy hc
    _ = (catalog.card : ℚ) * (c * catalog.sum (fun i => weight i ^ 2)) := by
      simp only [mul_left_comm]
    _ ≤ (catalog.card : ℚ) * catalog.sum (fun i => weight i * readout i) :=
      mul_le_mul_of_nonneg_left hmass (Nat.cast_nonneg _)

#print axioms filtered_collision_annihilates
#print axioms filtered_collision_positive
#print axioms relation_collision_mass_bound
#print axioms relation_catalog_transfer

end SemiprimeDiscussion
