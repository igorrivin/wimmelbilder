import Wimmelbilder.UniversalCubicUnitSource
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Finset.Prod

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Finite arithmetic for square admission in the canonical cubic source.
The input trace equations are explicit hypotheses: interpreting them as
the symmetric functions of a global square root is an ordinary argument.
The module proves the trace bounds, the actual calibrated sextic, and its
root counts over fields and pairs of fields. Integer lifts, CRT, source
probabilities, and factor exits are not formalized here. -/

/-- The actual canonical height bounds confine both integer traces. -/
theorem canonical_cubic_square_trace_bounds (N A B s t : ℤ)
    (hN : 3 ≤ N) (hB : 1 ≤ B) (hA : A = s ^ 2 - 2 * t)
    (hBt : B = 2 * s - t ^ 2) (hheight : A < 8 * N ^ 2 + 2 * N) :
    0 < s ∧ s < 4 * N ∧ t ^ 2 < 8 * N := by
  have hs : 0 < s := by nlinarith [sq_nonneg t]
  have hsq : t ^ 2 ≤ s ^ 2 := by nlinarith [sq_nonneg (s - 1)]
  have htAbs : |t| ≤ s := by
    simpa only [abs_of_pos hs] using (sq_le_sq).mp hsq
  have ht : t ≤ s := (le_abs_self t).trans htAbs
  have hcap : (s - 1) ^ 2 < 8 * N ^ 2 + 2 * N + 1 := by
    nlinarith
  have hsN : s < 4 * N := by
    by_contra h
    have hsN' : 4 * N ≤ s := le_of_not_gt h
    have hprod : 0 ≤ (s - 4 * N) * (s + 4 * N - 2) :=
      mul_nonneg (by omega) (by omega)
    have hgap : 0 < 2 * N * (4 * N - 5) :=
      mul_pos (by omega) (by omega)
    nlinarith
  exact ⟨hs, hsN, by nlinarith⟩

/-- This expanded monic sextic is the literal trace-calibration equation. -/
noncomputable def canonicalCubicSquarePolynomial {R : Type*} [CommRing R]
    (t : R) : R[X] :=
  X ^ 6 - C (6 * t) * X ^ 4 + C 8 * X ^ 3 +
    C (8 * t ^ 2) * X ^ 2 - C (16 * t) * X + C 8

/-- Calibration holds in a composite residue ring as well as a field. -/
theorem canonical_cubic_square_calibration {R : Type*} [CommRing R]
    (A B r rInv s t : R) (hr : r * rInv = 1)
    (hAr : A = 2 * r) (hBr : B = -r ^ 2 - rInv)
    (hAs : A = s ^ 2 - 2 * t) (hBs : B = 2 * s - t ^ 2) :
    (canonicalCubicSquarePolynomial t).eval s = 0 := by
  have hid : (canonicalCubicSquarePolynomial t).eval s = A ^ 3 + 4 * B * A + 8 := by
    simp only [canonicalCubicSquarePolynomial, eval_add, eval_sub, eval_mul,
      eval_pow, eval_X, eval_C]
    rw [hAs, hBs]
    ring
  rw [hid, hAr, hBr]
  calc
    (2 * r) ^ 3 + 4 * (-r ^ 2 - rInv) * (2 * r) + 8 =
        8 - 8 * (r * rInv) := by ring
    _ = 0 := by rw [hr]; ring

private theorem canonical_cubic_term_degree {R : Type*} [CommRing R]
    (a : R) (i : ℕ) (hi : i ≤ 6) :
    (C a * X ^ i).natDegree ≤ 6 :=
  (natDegree_C_mul_le _ _).trans ((natDegree_X_pow_le i).trans hi)

/-- No characteristic can cancel the leading coefficient of the sextic. -/
theorem canonical_cubic_square_monic_degree {R : Type*} [CommRing R]
    [Nontrivial R] (t : R) :
    (canonicalCubicSquarePolynomial t).Monic ∧
      (canonicalCubicSquarePolynomial t).natDegree = 6 := by
  have hdeg : (canonicalCubicSquarePolynomial t).natDegree ≤ 6 := by
    have h64 : (X ^ 6 - C (6 * t) * X ^ 4).natDegree ≤ 6 := by
      simpa only [max_self] using natDegree_sub_le_of_le (natDegree_X_pow_le 6)
        (canonical_cubic_term_degree (6 * t) 4 (by decide))
    have h643 : (X ^ 6 - C (6 * t) * X ^ 4 + C 8 * X ^ 3).natDegree ≤ 6 := by
      simpa only [max_self] using natDegree_add_le_of_le h64
        (canonical_cubic_term_degree (8 : R) 3 (by decide))
    have h6432 : (X ^ 6 - C (6 * t) * X ^ 4 + C 8 * X ^ 3 +
        C (8 * t ^ 2) * X ^ 2).natDegree ≤ 6 := by
      simpa only [max_self] using natDegree_add_le_of_le h643
        (canonical_cubic_term_degree (8 * t ^ 2) 2 (by decide))
    have h64321 : (X ^ 6 - C (6 * t) * X ^ 4 + C 8 * X ^ 3 +
        C (8 * t ^ 2) * X ^ 2 - C (16 * t) * X).natDegree ≤ 6 := by
      simpa only [max_self, pow_one] using natDegree_sub_le_of_le h6432
        (canonical_cubic_term_degree (16 * t) 1 (by decide))
    unfold canonicalCubicSquarePolynomial
    simpa only [max_self] using natDegree_add_le_of_le h64321
      (show (C (8 : R)).natDegree ≤ 6 by simp)
  have hcoeff : (canonicalCubicSquarePolynomial t).coeff 6 = 1 := by
    simp only [canonicalCubicSquarePolynomial, coeff_add, coeff_sub,
      coeff_C_mul, coeff_X_pow, coeff_X, coeff_C]
    norm_num
  exact ⟨monic_of_natDegree_le_of_coeff_eq_one 6 hdeg hcoeff,
    natDegree_eq_of_le_of_coeff_ne_zero hdeg (by rw [hcoeff]; exact one_ne_zero)⟩

/-- All roots in the actual finite field, with no supplied root-capacity bound. -/
noncomputable def canonicalCubicSquareRoots {F : Type*} [Field F] [Fintype F]
    (t : F) : Finset F := by
  classical
  exact Finset.univ.filter fun s => (canonicalCubicSquarePolynomial t).eval s = 0

/-- The literal calibrated polynomial has at most six roots in any finite field. -/
theorem canonical_cubic_square_roots_card {F : Type*} [Field F] [Fintype F]
    (t : F) : (canonicalCubicSquareRoots t).card ≤ 6 := by
  classical
  have hp := canonical_cubic_square_monic_degree t
  have hroot : (canonicalCubicSquareRoots t).val ⊆
      (canonicalCubicSquarePolynomial t).roots := by
    intro s hs
    apply (mem_roots hp.1.ne_zero).mpr
    exact (Finset.mem_filter.mp hs).2
  exact (card_le_degree_of_subset_roots hroot).trans (by rw [hp.2])

/-- The actual Cartesian set of the two local root fibers has at most 36 labels. -/
theorem canonical_cubic_square_root_pairs_card
    {F K : Type*} [Field F] [Fintype F] [Field K] [Fintype K]
    (tF : F) (tK : K) :
    ((canonicalCubicSquareRoots tF) ×ˢ (canonicalCubicSquareRoots tK)).card ≤ 36 := by
  rw [Finset.card_product]
  calc
    (canonicalCubicSquareRoots tF).card * (canonicalCubicSquareRoots tK).card ≤
        6 * 6 := Nat.mul_le_mul (canonical_cubic_square_roots_card tF)
          (canonical_cubic_square_roots_card tK)
    _ = 36 := by decide

#print axioms canonical_cubic_square_trace_bounds
#print axioms canonical_cubic_square_calibration
#print axioms canonical_cubic_square_monic_degree
#print axioms canonical_cubic_square_roots_card
#print axioms canonical_cubic_square_root_pairs_card

end SemiprimeDiscussion
