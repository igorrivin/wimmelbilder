import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

/-- Literal quadratic margins on the positive and bounded negative arguments. -/
theorem paired_helper_quadratic_margins (a C : ℤ) (ha : 2 ≤ a) :
    (2 ≤ C → a ^ 2 < a ^ 2 + C * a - 1) ∧
      (2 * a ≤ C → a ^ 2 < |(-a) ^ 2 + C * (-a) - 1|) := by
  constructor
  · intro hC
    have hm := mul_le_mul_of_nonneg_right hC (show 0 ≤ a by omega)
    nlinarith
  · intro hC
    have hm := mul_le_mul_of_nonneg_right hC (show 0 ≤ a by omega)
    have hn : a ^ 2 - C * a - 1 < 0 := by nlinarith [sq_nonneg a]
    have he : (-a) ^ 2 + C * (-a) - 1 = a ^ 2 - C * a - 1 := by ring
    rw [he, abs_of_neg hn]
    nlinarith

noncomputable def pairedHelperProduct {I : Type*}
    (S : Finset I) (C : I → ℤ) (x : ℤ) : ℤ :=
  ∏ i ∈ S, (x ^ 2 + C i * x - 1)

/-- Multiplication of the actual strict quadratic margins gives the full
norm-product gap; repeated coefficient values are allowed. -/
theorem paired_helper_product_margins {I : Type*}
    (S : Finset I) (C : I → ℤ) (a : ℤ)
    (hS : S.Nonempty) (ha : 2 ≤ a) :
    ((∀ i ∈ S, 2 ≤ C i) → a ^ (2 * S.card) < pairedHelperProduct S C a) ∧
      ((∀ i ∈ S, 2 * a ≤ C i) →
        a ^ (2 * S.card) < |pairedHelperProduct S C (-a)|) := by
  have hp : 0 < a ^ 2 := pow_pos (by omega) _
  constructor
  · intro hC
    have h := Finset.prod_lt_prod_of_nonempty₀
      (fun i (_hi : i ∈ S) => hp)
      (fun i hi => (paired_helper_quadratic_margins a (C i) ha).1 (hC i hi)) hS
    simpa only [Finset.prod_const, ← pow_mul, pairedHelperProduct] using h
  · intro hC
    have h := Finset.prod_lt_prod_of_nonempty₀
      (fun i (_hi : i ∈ S) => hp)
      (fun i hi => (paired_helper_quadratic_margins a (C i) ha).2 (hC i hi)) hS
    simpa only [Finset.prod_const, ← pow_mul, pairedHelperProduct, Finset.abs_prod] using h

private theorem paired_helper_large_abs_nondivisor (d v : ℤ)
    (hv : 1 < v) (hbig : v ≤ |d|) : ¬ d ∣ 1 - v := by
  rintro ⟨z, hz⟩
  have hd : d ∣ v - 1 := by
    refine ⟨-z, ?_⟩
    calc
      v - 1 = -(1 - v) := by ring
      _ = d * (-z) := by rw [hz]; ring
  have habs : |d| ∣ v - 1 := (abs_dvd d (v - 1)).mpr hd
  have hle := Int.le_of_dvd (show 0 < v - 1 by omega) habs
  omega

/-- A positive exponent no larger than the actual number of factors makes
the two literal product divisibilities impossible. -/
theorem paired_helper_product_nondivisibility {I : Type*}
    (S : Finset I) (C : I → ℤ) (a : ℤ) (e : ℕ)
    (ha : 2 ≤ a) (he : 1 ≤ e) (heS : e ≤ S.card) :
    ((∀ i ∈ S, 2 ≤ C i) →
      ¬ pairedHelperProduct S C a ∣ 1 - a ^ (2 * e)) ∧
    ((∀ i ∈ S, 2 * a ≤ C i) →
      ¬ pairedHelperProduct S C (-a) ∣ 1 - a ^ (2 * e)) := by
  have hS : S.Nonempty := Finset.card_pos.mp (by omega)
  have ha1 : 1 ≤ a := by omega
  have hv : 1 < a ^ (2 * e) := by
    have h := pow_le_pow_right₀ ha1 (show 1 ≤ 2 * e by omega)
    simp only [pow_one] at h
    omega
  have hp : a ^ (2 * e) ≤ a ^ (2 * S.card) :=
    pow_le_pow_right₀ ha1 (Nat.mul_le_mul_left 2 heS)
  constructor
  · intro hC
    have hg := (paired_helper_product_margins S C a hS ha).1 hC
    apply paired_helper_large_abs_nondivisor _ _ hv
    exact (hp.trans (le_of_lt hg)).trans (le_abs_self _)
  · intro hC
    have hg := (paired_helper_product_margins S C a hS ha).2 hC
    exact paired_helper_large_abs_nondivisor _ _ hv (hp.trans (le_of_lt hg))

noncomputable def pairedHelperPolynomial {I : Type*}
    (S : Finset I) (C : I → ℤ) : ℤ[X] :=
  ∏ i ∈ S, (X ^ 2 + Polynomial.C (C i) * X - 1)

/-- Evaluation of the acquired literal polynomial divisor produces the
integer product divisor used by the range exclusion. -/
theorem paired_helper_polynomial_divisor_eval {I : Type*}
    (S : Finset I) (C : I → ℤ) (F : ℤ[X]) (e : ℕ)
    (hdiv : pairedHelperPolynomial S C ∣ F - X ^ (2 * e)) (a : ℤ) :
    pairedHelperProduct S C a ∣ F.eval a - a ^ (2 * e) := by
  obtain ⟨Q, hQ⟩ := hdiv
  refine ⟨Q.eval a, ?_⟩
  have h := congrArg (fun P : ℤ[X] => P.eval a) hQ
  simpa only [pairedHelperPolynomial, pairedHelperProduct, Polynomial.eval_sub,
    Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_mul,
    Polynomial.eval_prod, Polynomial.eval_add, Polynomial.eval_C,
    Polynomial.eval_one] using h

/-- The actual polynomial divisor and quadratic coefficient inequalities
exclude value one at the positive and bounded negative integer arguments. -/
theorem paired_helper_integer_value_exclusion {I : Type*}
    (S : Finset I) (C : I → ℤ) (F : ℤ[X]) (a : ℤ) (e : ℕ)
    (ha : 2 ≤ a) (he : 1 ≤ e) (heS : e ≤ S.card)
    (hdiv : pairedHelperPolynomial S C ∣ F - X ^ (2 * e)) :
    ((∀ i ∈ S, 2 ≤ C i) → F.eval a ≠ 1) ∧
      ((∀ i ∈ S, 2 * a ≤ C i) → F.eval (-a) ≠ 1) := by
  constructor
  · intro hC hroot
    have hd := paired_helper_polynomial_divisor_eval S C F e hdiv a
    rw [hroot] at hd
    exact (paired_helper_product_nondivisibility S C a e ha he heS).1 hC hd
  · intro hC hroot
    have hd := paired_helper_polynomial_divisor_eval S C F e hdiv (-a)
    rw [hroot] at hd
    have hd' : pairedHelperProduct S C (-a) ∣ 1 - a ^ (2 * e) := by
      simpa only [pow_mul, neg_sq] using hd
    exact (paired_helper_product_nondivisibility S C a e ha he heS).2 hC hd'

#print axioms paired_helper_quadratic_margins
#print axioms paired_helper_product_margins
#print axioms paired_helper_product_nondivisibility
#print axioms paired_helper_polynomial_divisor_eval
#print axioms paired_helper_integer_value_exclusion

end SemiprimeDiscussion
