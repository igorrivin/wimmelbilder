import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-- The actual factor theorem needs no field or domain assumption. -/
theorem unit_grid_linear_factor {R : Type*} [CommRing R]
    (p : R[X]) (a : R) : X - C a ∣ p - C (p.eval a) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    convert dvd_add hp hq using 1
    simp [Polynomial.eval_add, map_add]
    ring
  | monomial n b =>
    rw [← C_mul_X_pow_eq_monomial]
    have hpow (n : ℕ) : X - C a ∣ (X : R[X]) ^ n - (C a) ^ n := by
      induction n with
      | zero => simp
      | succ n ih =>
        obtain ⟨q, hq⟩ := ih
        refine ⟨X * q + (C a) ^ n, ?_⟩
        calc
          (X : R[X]) ^ (n + 1) - (C a) ^ (n + 1) =
              X * (X ^ n - (C a) ^ n) + (X - C a) * (C a) ^ n := by ring
          _ = _ := by rw [hq]; ring
    obtain ⟨q, hq⟩ := hpow n
    refine ⟨C b * q, ?_⟩
    simp only [Polynomial.eval_mul, Polynomial.eval_pow,
      Polynomial.eval_C, Polynomial.eval_X, map_mul, map_pow]
    calc
      C b * X ^ n - C b * (C a) ^ n = C b * (X ^ n - (C a) ^ n) := by ring
      _ = _ := by rw [hq]; ring

/-- Distinct labels whose node differences are units give an actual root
bound even over a ring with zero divisors. -/
theorem unit_difference_root_count {I R : Type*}
    [DecidableEq I] [CommRing R] [Nontrivial R]
    (s : Finset I) (v : I → R)
    (hv : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → IsUnit (v i - v j))
    (p : R[X]) (hp : p ≠ 0) (hz : ∀ i ∈ s, p.eval (v i) = 0) :
    s.card ≤ p.natDegree := by
  induction s using Finset.induction_on generalizing p with
  | empty => simp
  | @insert i s hi ih =>
    have hroot := unit_grid_linear_factor p (v i)
    rw [hz i (Finset.mem_insert_self _ _), map_zero, sub_zero] at hroot
    obtain ⟨q, hq⟩ := hroot
    have hq0 : q ≠ 0 := by intro h; apply hp; simp [hq, h]
    have hqs : ∀ j ∈ s, q.eval (v j) = 0 := by
      intro j hj
      have h := hz j (Finset.mem_insert_of_mem hj)
      rw [hq, Polynomial.eval_mul, Polynomial.eval_sub,
        Polynomial.eval_X, Polynomial.eval_C] at h
      have hji : j ≠ i := by intro he; exact hi (he ▸ hj)
      apply (hv j (Finset.mem_insert_of_mem hj) i (Finset.mem_insert_self _ _) hji).mul_left_cancel
      simpa only [mul_zero] using h
    have hvs : ∀ j ∈ s, ∀ k ∈ s, j ≠ k → IsUnit (v j - v k) := by
      intro j hj k hk hjk
      exact hv j (Finset.mem_insert_of_mem hj) k (Finset.mem_insert_of_mem hk) hjk
    have hb := ih hvs q hq0 hqs
    have hlc : (X - C (v i) : R[X]).leadingCoeff * q.leadingCoeff ≠ 0 := by
      simpa using (Polynomial.leadingCoeff_ne_zero.mpr hq0)
    rw [Finset.card_insert_of_notMem hi, hq, Polynomial.natDegree_mul' hlc,
      Polynomial.natDegree_X_sub_C]
    omega

/-- Values at the actual unit-separated nodes determine every polynomial
of degree below the number of nodes, without passing to prime fields. -/
theorem unit_difference_interpolation_unique {I R : Type*}
    [DecidableEq I] [CommRing R] [Nontrivial R]
    (s : Finset I) (v : I → R)
    (hv : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → IsUnit (v i - v j))
    (p q : R[X]) (hp : p.natDegree < s.card) (hq : q.natDegree < s.card)
    (he : ∀ i ∈ s, p.eval (v i) = q.eval (v i)) : p = q := by
  apply sub_eq_zero.mp
  by_contra hn
  have hb := unit_difference_root_count s v hv (p - q) hn
    (fun i hi => by rw [Polynomial.eval_sub, he i hi, sub_self])
  have hd := Polynomial.natDegree_sub_le p q
  omega

/-- A geometric sum supplies an explicit inverse certificate for y-1
when a power of y is -1 and 2 is a unit. -/
theorem unit_sub_one_of_power_eq_neg_one {R : Type*} [CommRing R]
    (y : R) (k : ℕ) (hy : y ^ k = -1) (h2 : IsUnit (2 : R)) :
    IsUnit (y - 1) := by
  obtain ⟨u, hu⟩ := h2
  apply IsUnit.of_mul_eq_one (-(∑ i ∈ Finset.range k, y ^ i) * (↑(u⁻¹) : R))
  calc
    _ = -((∑ i ∈ Finset.range k, y ^ i) * (y - 1)) * (↑(u⁻¹) : R) := by ring
    _ = -(y ^ k - 1) * (↑(u⁻¹) : R) := by rw [geom_sum_mul]
    _ = (2 : R) * (↑(u⁻¹) : R) := by rw [hy]; ring
    _ = 1 := by rw [← hu]; simp

/-- Multiplying the preceding certificate by an actual unit gives the
corresponding difference of two evaluation nodes. -/
theorem unit_scaled_difference_of_power_eq_neg_one {R : Type*} [CommRing R]
    (v y : R) (k : ℕ) (hv : IsUnit v) (hy : y ^ k = -1)
    (h2 : IsUnit (2 : R)) : IsUnit (v * y - v) := by
  have h := hv.mul (unit_sub_one_of_power_eq_neg_one y k hy h2)
  simpa only [mul_sub, mul_one] using h

#print axioms unit_grid_linear_factor
#print axioms unit_difference_root_count
#print axioms unit_difference_interpolation_unique
#print axioms unit_sub_one_of_power_eq_neg_one
#print axioms unit_scaled_difference_of_power_eq_neg_one

end SemiprimeDiscussion
