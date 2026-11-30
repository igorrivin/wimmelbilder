import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite conductor Euler-factor arithmetic. Distinct integers at least
two already give the product bound; primality is unnecessary. The second
claim derives positivity and the rational Euler lower bound from the
actual factors. Class numbers, conductors, analytic estimates, sampling
laws and complexity are not conclusions of this module. -/

/-- The actual products of a finite set of distinct integers at least
two satisfy the stated cardinality bound. -/
theorem conductor_finite_product_bound (S : Finset ℕ)
    (hS : ∀ p ∈ S, 2 ≤ p) :
    (∏ p ∈ S, p) ≤ (S.card + 1) * ∏ p ∈ S, (p - 1) := by
  classical
  revert hS
  refine Finset.strongInductionOn S ?_
  intro S ih hS
  by_cases hz : S = ∅
  · simp [hz]
  have hne : S.Nonempty := Finset.nonempty_iff_ne_empty.mpr hz
  let m := S.max' hne
  have hm : m ∈ S := S.max'_mem hne
  have hm2 : 2 ≤ m := hS m hm
  have hsubset : S ⊆ Finset.Icc 2 m := by
    intro p hp
    exact Finset.mem_Icc.mpr ⟨hS p hp, S.le_max' p hp⟩
  have hcard : S.card + 1 ≤ m := by
    have h := Finset.card_le_card hsubset
    rw [Nat.card_Icc] at h
    omega
  have hrec := ih (S.erase m) (Finset.erase_ssubset hm)
    (fun p hp => hS p (Finset.mem_of_mem_erase hp))
  rw [Finset.card_erase_add_one hm] at hrec
  have hm_pred : m - 1 + 1 = m := by omega
  have hscale : m * S.card ≤ (S.card + 1) * (m - 1) := by
    nlinarith
  calc
    (∏ p ∈ S, p) = m * ∏ p ∈ S.erase m, p :=
      (Finset.mul_prod_erase S (fun p => p) hm).symm
    _ ≤ m * (S.card * ∏ p ∈ S.erase m, (p - 1)) :=
      Nat.mul_le_mul_left m hrec
    _ = (m * S.card) * ∏ p ∈ S.erase m, (p - 1) := by ring
    _ ≤ ((S.card + 1) * (m - 1)) * ∏ p ∈ S.erase m, (p - 1) :=
      Nat.mul_le_mul_right _ hscale
    _ = (S.card + 1) * ∏ p ∈ S, (p - 1) := by
      rw [← Finset.mul_prod_erase S (fun p => p - 1) hm]
      ring

/-- Actual rational Euler factors are positive and their product has
the finite cardinality lower bound. No product inequality is assumed. -/
theorem conductor_euler_product_lower_bound (S : Finset ℕ) (χ : ℕ → ℚ)
    (hS : ∀ p ∈ S, 2 ≤ p) (hχ : ∀ p ∈ S, χ p ≤ 1) :
    (∀ p ∈ S, 0 < 1 - χ p / (p : ℚ)) ∧
      1 / ((S.card : ℚ) + 1) ≤ ∏ p ∈ S, (1 - χ p / (p : ℚ)) := by
  have hp : ∀ p ∈ S, (0 : ℚ) < p := by
    intro p hmem
    have h := hS p hmem
    exact_mod_cast (show 0 < p by omega)
  have hbase : ∀ p ∈ S, (0 : ℚ) < 1 - 1 / (p : ℚ) := by
    intro p hmem
    apply sub_pos.mpr
    apply (div_lt_one (hp p hmem)).mpr
    exact_mod_cast (show 1 < p by have h := hS p hmem; omega)
  have hfactor : ∀ p ∈ S,
      (1 - 1 / (p : ℚ)) ≤ 1 - χ p / (p : ℚ) := by
    intro p hmem
    exact sub_le_sub_left ((div_le_div_iff_of_pos_right (hp p hmem)).mpr
      (hχ p hmem)) 1
  refine ⟨fun p hmem => lt_of_lt_of_le (hbase p hmem) (hfactor p hmem), ?_⟩
  have hnat := conductor_finite_product_bound S hS
  have hcast : (∏ p ∈ S, (p : ℚ)) ≤
      ((S.card : ℚ) + 1) * ∏ p ∈ S, ((p - 1 : ℕ) : ℚ) := by
    have hn : ((∏ p ∈ S, p : ℕ) : ℚ) ≤
        (((S.card + 1) * ∏ p ∈ S, (p - 1) : ℕ) : ℚ) :=
      Nat.cast_le.mpr hnat
    simpa only [Nat.cast_prod, Nat.cast_mul, Nat.cast_add, Nat.cast_one] using hn
  have hsubcast : (∏ p ∈ S, ((p - 1 : ℕ) : ℚ)) =
      ∏ p ∈ S, ((p : ℚ) - 1) := by
    apply Finset.prod_congr rfl
    intro p hmem
    exact Nat.cast_sub (by have h := hS p hmem; omega)
  rw [hsubcast] at hcast
  have hprodpos : (0 : ℚ) < ∏ p ∈ S, (p : ℚ) := Finset.prod_pos hp
  have hcardpos : (0 : ℚ) < (S.card : ℚ) + 1 := by positivity
  have hquot : 1 / ((S.card : ℚ) + 1) ≤
      (∏ p ∈ S, ((p : ℚ) - 1)) / (∏ p ∈ S, (p : ℚ)) := by
    apply (div_le_div_iff₀ hcardpos hprodpos).mpr
    simpa only [one_mul, mul_one, mul_comm] using hcast
  have hprod : (∏ p ∈ S, (1 - 1 / (p : ℚ))) =
      (∏ p ∈ S, ((p : ℚ) - 1)) / (∏ p ∈ S, (p : ℚ)) := by
    rw [← Finset.prod_div_distrib]
    apply Finset.prod_congr rfl
    intro p hmem
    field_simp [(hp p hmem).ne']
  rw [← hprod] at hquot
  exact hquot.trans (Finset.prod_le_prod₀
    (fun p hmem => (hbase p hmem).le) hfactor)

#print axioms conductor_finite_product_bound
#print axioms conductor_euler_product_lower_bound

end SemiprimeDiscussion
