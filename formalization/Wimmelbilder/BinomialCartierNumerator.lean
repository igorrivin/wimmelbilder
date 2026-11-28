import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Ring.Commute
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Actual parity sections of a finite polynomial numerator. The
constant-term acquisition problem is not assumed solved by this update. -/

noncomputable def polynomialParitySection {R : Type*} [CommRing R]
    (b : Bool) (P : R[X]) : R[X] := by
  classical
  exact P.sum (fun k a => if k % 2 = b.toNat then monomial (k / 2) a else 0)

theorem twice_parity_section_eval_one {R : Type*} [CommRing R]
    (b : Bool) (P : R[X]) :
    2 * (polynomialParitySection b P).eval 1 =
      P.eval 1 + (-1) ^ b.toNat * P.eval (-1) := by
  classical
  unfold polynomialParitySection
  rw [Polynomial.eval_sum, Polynomial.eval_eq_sum, Polynomial.eval_eq_sum]
  simp only [Polynomial.sum_def]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro k _
  have hk : k % 2 = 0 ∨ k % 2 = 1 := by omega
  have hpow : (-1 : R) ^ k = (-1) ^ (k % 2) := neg_one_pow_eq_pow_mod_two k
  cases b <;> rcases hk with hk | hk <;>
    simp [hk, hpow, Polynomial.eval_monomial] <;> ring

noncomputable def binomialCartierStep {R : Type*} [CommRing R]
    (d : ℕ) (b : Bool) (P : R[X]) : R[X] :=
  polynomialParitySection b (P * (1 + X) ^ d)

theorem twice_binomial_cartier_step_eval_one {R : Type*} [CommRing R]
    {d : ℕ} (hd : 0 < d) (b : Bool) (P : R[X]) :
    2 * (binomialCartierStep d b P).eval 1 = P.eval 1 * 2 ^ d := by
  rw [binomialCartierStep, twice_parity_section_eval_one]
  simp [Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
    Polynomial.eval_X, zero_pow (Nat.ne_of_gt hd), one_add_one_eq_two]

theorem binomial_cartier_step_eval_one {R : Type*} [CommRing R]
    (h2 : IsUnit (2 : R)) {d : ℕ} (hd : 0 < d) (b : Bool) (P : R[X]) :
    (binomialCartierStep d b P).eval 1 = 2 ^ (d - 1) * P.eval 1 := by
  apply h2.mul_left_cancel
  rw [twice_binomial_cartier_step_eval_one hd]
  have hpow : (2 : R) ^ d = 2 ^ (d - 1) * 2 := by
    rw [← pow_succ, Nat.sub_add_cancel hd]
  rw [hpow]
  ring

noncomputable def binomialCartierIter {R : Type*} [CommRing R]
    (d : ℕ) (bits : ℕ → Bool) : ℕ → R[X]
  | 0 => 1
  | r + 1 => binomialCartierStep d (bits r) (binomialCartierIter d bits r)

theorem binomial_cartier_iter_eval_one {R : Type*} [CommRing R]
    (h2 : IsUnit (2 : R)) {d : ℕ} (hd : 0 < d)
    (bits : ℕ → Bool) (r : ℕ) :
    (binomialCartierIter (R := R) d bits r).eval 1 = 2 ^ (r * (d - 1)) := by
  induction r with
  | zero => simp [binomialCartierIter]
  | succ r ih =>
    rw [binomialCartierIter, binomial_cartier_step_eval_one h2 hd, ih]
    rw [← pow_add]
    congr 1
    ring

theorem binomial_cartier_iter_eval_one_is_unit {R : Type*} [CommRing R]
    (h2 : IsUnit (2 : R)) {d : ℕ} (hd : 0 < d)
    (bits : ℕ → Bool) (r : ℕ) :
    IsUnit ((binomialCartierIter (R := R) d bits r).eval 1) := by
  rw [binomial_cartier_iter_eval_one h2 hd]
  exact h2.pow _

theorem binomial_cartier_iter_no_linear_cancellation {R : Type*}
    [CommRing R] [Nontrivial R] (h2 : IsUnit (2 : R)) {d : ℕ} (hd : 0 < d)
    (bits : ℕ → Bool) (r : ℕ) :
    ¬ (1 - X : R[X]) ∣ binomialCartierIter d bits r := by
  rintro ⟨Q, hQ⟩
  have hz : (binomialCartierIter (R := R) d bits r).eval 1 = 0 := by
    rw [hQ]
    simp
  exact (binomial_cartier_iter_eval_one_is_unit h2 hd bits r).ne_zero hz

#print axioms twice_parity_section_eval_one
#print axioms twice_binomial_cartier_step_eval_one
#print axioms binomial_cartier_step_eval_one
#print axioms binomial_cartier_iter_eval_one
#print axioms binomial_cartier_iter_eval_one_is_unit
#print axioms binomial_cartier_iter_no_linear_cancellation

end SemiprimeDiscussion
