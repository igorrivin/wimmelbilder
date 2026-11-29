import Wimmelbilder.GridPolynomialCover

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! The actual quadratic trace recurrence and its original-image filter.
The finite root bound is proved for this polynomial, not assumed as a
density hypothesis. CRT, source conditioning and resultant specialization
remain ordinary mathematics in the accompanying note. -/

noncomputable def catalogueTrace {F : Type*} [Field F] : ℕ → F[X]
  | 0 => C 2
  | 1 => -X
  | j + 2 => -X * catalogueTrace (j + 1) + catalogueTrace j

theorem catalogue_trace_bounds {F : Type*} [Field F] (j : ℕ) :
    (catalogueTrace (F := F) j).natDegree ≤ j ∧
    (catalogueTrace (F := F) (j + 1)).natDegree ≤ j + 1 ∧
    (catalogueTrace (F := F) (j + 1)).coeff (j + 1) = (-1) ^ (j + 1) := by
  induction j with
  | zero => simp [catalogueTrace]
  | succ j ih =>
    refine ⟨ih.2.1, ?_, ?_⟩
    · change (-X * catalogueTrace (F := F) (j + 1) + catalogueTrace j).natDegree ≤ j + 1 + 1
      apply Polynomial.natDegree_add_le_of_degree_le
      · have h := Polynomial.natDegree_mul_le (p := (-X : F[X]))
          (q := catalogueTrace (j + 1))
        simp only [Polynomial.natDegree_neg, Polynomial.natDegree_X] at h
        omega
      · exact ih.1.trans (by omega)
    · change (-X * catalogueTrace (F := F) (j + 1) + catalogueTrace j).coeff (j + 1 + 1) = _
      rw [Polynomial.coeff_add, neg_mul, Polynomial.coeff_neg,
        Polynomial.coeff_X_mul]
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega :
        (catalogueTrace (F := F) j).natDegree < j + 1 + 1)]
      simp only [ih.2.2, add_zero, pow_succ]
      ring

/-- Evaluation really gives the sum of powers of the two supplied roots. -/
theorem catalogue_trace_eval {F : Type*} [Field F] (x y z : F)
    (hs : y + z = -x) (hy : y ^ 2 + x * y - 1 = 0)
    (hz : z ^ 2 + x * z - 1 = 0) (j : ℕ) :
    (catalogueTrace j).eval x = y ^ j + z ^ j := by
  induction j using Nat.twoStepInduction with
  | zero => simp [catalogueTrace]; ring
  | one => simpa [catalogueTrace] using hs.symm
  | more j ih ih1 =>
    change (-X * catalogueTrace (j + 1) + catalogueTrace j).eval x = _
    simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_neg,
      Polynomial.eval_X, ih, ih1]
    have hy' : y ^ 2 = 1 - x * y := eq_sub_iff_add_eq.mpr (sub_eq_zero.mp hy)
    have hz' : z ^ 2 = 1 - x * z := eq_sub_iff_add_eq.mpr (sub_eq_zero.mp hz)
    calc
      _ = y ^ j * (1 - x * y) + z ^ j * (1 - x * z) := by ring
      _ = y ^ j * y ^ 2 + z ^ j * z ^ 2 := by rw [hy', hz']
      _ = _ := by ring

noncomputable def catalogueImageFilter {F : Type*} [Field F] (a : F) (m : ℕ) : F[X] :=
  C a * (X * (catalogueTrace (m + 1) - catalogueTrace m)) - C 2 * catalogueTrace m

theorem catalogue_image_filter_degree {F : Type*} [Field F] (a : F)
    (ha : a ≠ 0) (m : ℕ) : (catalogueImageFilter a m).natDegree = m + 2 := by
  have hb := catalogue_trace_bounds (F := F) m
  have hz1 : (catalogueTrace (F := F) m).coeff (m + 1) = 0 :=
    Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
  have hz2 : (catalogueTrace (F := F) m).coeff (m + 2) = 0 :=
    Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
  apply Polynomial.natDegree_eq_of_le_of_coeff_ne_zero
  · unfold catalogueImageFilter
    apply (Polynomial.natDegree_sub_le _ _).trans
    apply max_le
    · have hd : (catalogueTrace (F := F) (m + 1) - catalogueTrace m).natDegree ≤ m + 1 :=
        (Polynomial.natDegree_sub_le _ _).trans (max_le hb.2.1 (hb.1.trans (by omega)))
      have h1 := Polynomial.natDegree_mul_le
        (p := (X : F[X])) (q := catalogueTrace (m + 1) - catalogueTrace m)
      have h2 := Polynomial.natDegree_mul_le
        (p := C a) (q := X * (catalogueTrace (m + 1) - catalogueTrace m))
      simp only [Polynomial.natDegree_C, Polynomial.natDegree_X] at h1 h2
      omega
    · have h := Polynomial.natDegree_mul_le
        (p := (C 2 : F[X])) (q := catalogueTrace m)
      simp only [Polynomial.natDegree_C] at h
      omega
  · have hc : (catalogueImageFilter a m).coeff (m + 2) = a * (-1) ^ (m + 1) := by
      simp only [catalogueImageFilter, Polynomial.coeff_sub, Polynomial.coeff_C_mul,
        Polynomial.coeff_X_mul]
      rw [hb.2.2, hz1, hz2]
      ring
    rw [hc]
    exact mul_ne_zero ha (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))

/-- A whole finite subset of a field contains at most m+2 exceptional
original images. The nonzero polynomial and its degree are derived. -/
theorem catalogue_image_filter_root_card {F : Type*} [Field F] [DecidableEq F]
    (a : F) (ha : a ≠ 0) (m : ℕ) (seeds : Finset F) :
    (seeds.filter fun x => (catalogueImageFilter a m).eval x = 0).card ≤ m + 2 := by
  classical
  let zeros := seeds.filter fun x => (catalogueImageFilter a m).eval x = 0
  have hd := catalogue_image_filter_degree a ha m
  have hn : catalogueImageFilter a m ≠ 0 := by
    intro hz
    rw [hz, Polynomial.natDegree_zero] at hd
    omega
  by_contra hbad
  have hlt : m + 2 < zeros.card := Nat.lt_of_not_ge hbad
  have hg : gridSeparateDegreeBound (C (catalogueImageFilter a m)) (m + 2) := by
    constructor
    · simp
    · intro i
      by_cases hi : i = 0
      · simpa [hi] using hd.le
      · simp [Polynomial.coeff_C, hi]
  have he := grid_polynomial_eq_zero zeros zeros (C (catalogueImageFilter a m))
    (m + 2) hg hlt hlt (by
      intro x hx y _hy
      simpa [gridPolynomialEval] using (Finset.mem_filter.mp hx).2)
  have hc := congrArg (fun p : F[X][X] => p.coeff 0) he
  exact hn (by simpa using hc)

#print axioms catalogue_trace_bounds
#print axioms catalogue_trace_eval
#print axioms catalogue_image_filter_degree
#print axioms catalogue_image_filter_root_card

end SemiprimeDiscussion
