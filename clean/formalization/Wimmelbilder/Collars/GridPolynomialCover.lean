import Wimmelbilder.BinomialSelector.NormalizedProgressionSelector

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

/-- Outer coefficients are polynomials in the first coordinate. -/
noncomputable def gridPolynomialEval {F : Type*} [Field F] (f : F[X][X]) (x y : F) : F :=
  (f.map (Polynomial.evalRingHom x)).eval y

def gridSeparateDegreeBound {F : Type*} [Field F] (f : F[X][X]) (d : ℕ) : Prop :=
  f.natDegree ≤ d ∧ ∀ i, (f.coeff i).natDegree ≤ d

/-- Total degree expressed in the actual nested coefficient array. -/
def gridTotalDegreeBound {F : Type*} [Field F] (f : F[X][X]) (d : ℕ) : Prop :=
  ∀ i j, (f.coeff i).coeff j ≠ 0 → i + j ≤ d

private theorem grid_natDegree_le {R : Type*} [Semiring R] (p : R[X]) (d : ℕ)
    (h : ∀ i, d < i → p.coeff i = 0) : p.natDegree ≤ d := by
  apply Polynomial.natDegree_le_of_degree_le
  rw [Polynomial.degree_le_iff_coeff_zero]
  intro i hi
  exact h i (WithBot.coe_lt_coe.mp hi)

theorem grid_total_degree_implies_separate {F : Type*} [Field F]
    (f : F[X][X]) (d : ℕ) (h : gridTotalDegreeBound f d) :
    gridSeparateDegreeBound f d := by
  constructor
  · apply grid_natDegree_le
    intro i hi
    ext j
    by_contra hn
    have hij := h i j hn
    omega
  · intro i
    apply grid_natDegree_le
    intro j hj
    by_contra hn
    have hij := h i j hn
    omega

private theorem grid_sum_degree_le {I R : Type*} [DecidableEq I] [Semiring R]
    (s : Finset I) (f : I → R[X]) (d : ℕ) (h : ∀ i ∈ s, (f i).natDegree ≤ d) :
    (∑ i ∈ s, f i).natDegree ≤ d := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.sum_insert hi]
    exact Polynomial.natDegree_add_le_of_degree_le
      (h i (Finset.mem_insert_self _ _))
      (ih (fun j hj => h j (Finset.mem_insert_of_mem hj)))

/-- Bounds of the actual coefficient convolution add under multiplication. -/
theorem grid_separate_degree_mul {F : Type*} [Field F]
    (f g : F[X][X]) (d e : ℕ)
    (hf : gridSeparateDegreeBound f d) (hg : gridSeparateDegreeBound g e) :
    gridSeparateDegreeBound (f * g) (d + e) := by
  constructor
  · exact Polynomial.natDegree_mul_le.trans (Nat.add_le_add hf.1 hg.1)
  · intro i
    rw [Polynomial.coeff_mul]
    apply grid_sum_degree_le
    intro ab _hab
    exact Polynomial.natDegree_mul_le.trans (Nat.add_le_add (hf.2 ab.1) (hg.2 ab.2))

theorem grid_separate_degree_prod {I F : Type*} [DecidableEq I] [Field F]
    (s : Finset I) (f : I → F[X][X]) (d : ℕ)
    (h : ∀ i ∈ s, gridSeparateDegreeBound (f i) d) :
    gridSeparateDegreeBound (∏ i ∈ s, f i) (s.card * d) := by
  induction s using Finset.induction_on with
  | empty =>
    simp only [Finset.prod_empty, Finset.card_empty, Nat.zero_mul]
    constructor
    · exact Polynomial.natDegree_one.le
    · intro i
      by_cases hi : i = 0 <;> simp [Polynomial.coeff_one, hi]
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi, Finset.card_insert_of_notMem hi, Nat.add_mul, Nat.one_mul]
    simpa only [Nat.add_comm] using grid_separate_degree_mul (f i) (∏ j ∈ s, f j)
      d (s.card * d) (h i (Finset.mem_insert_self _ _))
      (ih (fun j hj => h j (Finset.mem_insert_of_mem hj)))

/-- Different factors retain their own actual degree budgets. -/
theorem grid_separate_degree_prod_sum {I F : Type*} [DecidableEq I] [Field F]
    (s : Finset I) (f : I → F[X][X]) (d : I → ℕ)
    (h : ∀ i ∈ s, gridSeparateDegreeBound (f i) (d i)) :
    gridSeparateDegreeBound (∏ i ∈ s, f i) (∑ i ∈ s, d i) := by
  induction s using Finset.induction_on with
  | empty =>
    simp only [Finset.prod_empty, Finset.sum_empty]
    constructor
    · exact Polynomial.natDegree_one.le
    · intro i
      by_cases hi : i = 0 <;> simp [Polynomial.coeff_one, hi]
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi, Finset.sum_insert hi]
    exact grid_separate_degree_mul (f i) (∏ j ∈ s, f j)
      (d i) (∑ j ∈ s, d j) (h i (Finset.mem_insert_self _ _))
      (ih (fun j hj => h j (Finset.mem_insert_of_mem hj)))

private theorem grid_linear_factor {F : Type*} [Field F]
    (p : F[X]) (a : F) : X - C a ∣ p - C (p.eval a) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    convert dvd_add hp hq using 1
    simp [Polynomial.eval_add, map_add]
    ring
  | monomial n b =>
    rw [← C_mul_X_pow_eq_monomial]
    have hpow (n : ℕ) : X - C a ∣ (X : F[X]) ^ n - (C a) ^ n := by
      induction n with
      | zero => simp
      | succ n ih =>
        obtain ⟨q, hq⟩ := ih
        refine ⟨X * q + (C a) ^ n, ?_⟩
        calc
          (X : F[X]) ^ (n + 1) - (C a) ^ (n + 1) =
              X * (X ^ n - (C a) ^ n) + (X - C a) * (C a) ^ n := by ring
          _ = _ := by rw [hq]; ring
    obtain ⟨q, hq⟩ := hpow n
    refine ⟨C b * q, ?_⟩
    simp only [Polynomial.eval_mul, Polynomial.eval_pow,
      Polynomial.eval_C, Polynomial.eval_X, map_mul, map_pow]
    calc
      C b * X ^ n - C b * (C a) ^ n = C b * (X ^ n - (C a) ^ n) := by ring
      _ = _ := by rw [hq]; ring

private theorem grid_root_count {F : Type*} [Field F] [DecidableEq F]
    (s : Finset F) (p : F[X]) (hp : p ≠ 0) (hz : ∀ x ∈ s, p.eval x = 0) :
    s.card ≤ p.natDegree := by
  induction s using Finset.induction_on generalizing p with
  | empty => simp
  | @insert x s hx ih =>
    have hroot := grid_linear_factor p x
    rw [hz x (Finset.mem_insert_self _ _), map_zero, sub_zero] at hroot
    obtain ⟨q, hq⟩ := hroot
    have hq0 : q ≠ 0 := by intro h; apply hp; simp [hq, h]
    have hqs : ∀ y ∈ s, q.eval y = 0 := by
      intro y hy
      have h := hz y (Finset.mem_insert_of_mem hy)
      rw [hq, Polynomial.eval_mul, Polynomial.eval_sub,
        Polynomial.eval_X, Polynomial.eval_C] at h
      apply (mul_eq_zero.mp h).resolve_left
      intro he
      exact hx ((sub_eq_zero.mp he) ▸ hy)
    have hb := ih q hq0 hqs
    rw [Finset.card_insert_of_notMem hx, hq,
      Polynomial.natDegree_mul (X_sub_C_ne_zero _) hq0, natDegree_X_sub_C]
    omega

private theorem grid_univariate_zero {F : Type*} [Field F] [DecidableEq F]
    (s : Finset F) (p : F[X]) (hdegree : p.natDegree < s.card)
    (hz : ∀ x ∈ s, p.eval x = 0) : p = 0 := by
  by_contra hp
  have hcount := grid_root_count s p hp hz
  omega

private theorem grid_map_degree_le {F : Type*} [Field F] (f : F[X][X]) (x : F) :
    (f.map (Polynomial.evalRingHom x)).natDegree ≤ f.natDegree := by
  apply grid_natDegree_le
  intro i hi
  rw [Polynomial.coeff_map, Polynomial.coeff_eq_zero_of_natDegree_lt hi, map_zero]

/-- Both univariate root arguments are applied to actual grid evaluations. -/
theorem grid_polynomial_eq_zero {F : Type*} [Field F] [DecidableEq F]
    (xs ys : Finset F) (f : F[X][X]) (d : ℕ)
    (hdegree : gridSeparateDegreeBound f d)
    (hx : d < xs.card) (hy : d < ys.card)
    (hz : ∀ x ∈ xs, ∀ y ∈ ys, gridPolynomialEval f x y = 0) : f = 0 := by
  have hmap : ∀ x ∈ xs, f.map (Polynomial.evalRingHom x) = 0 := by
    intro x hxs
    apply grid_univariate_zero ys
    · exact (grid_map_degree_le f x).trans_lt (hdegree.1.trans_lt hy)
    · exact hz x hxs
  apply Polynomial.ext
  intro i
  rw [Polynomial.coeff_zero]
  apply grid_univariate_zero xs
  · exact (hdegree.2 i).trans_lt hx
  · intro x hxs
    have hh := congrArg (fun p : F[X] => p.coeff i) (hmap x hxs)
    simpa only [Polynomial.coeff_map, Polynomial.coeff_zero,
      Polynomial.coe_evalRingHom] using hh

/-- Covering a distinct rectangular grid by actual nonzero zero sets
forces the sum of their separate degree budgets to reach one side. -/
theorem grid_polynomial_cover_bound {I F : Type*} [DecidableEq I]
    [Field F] [DecidableEq F] (s : Finset I) (f : I → F[X][X])
    (xs ys : Finset F) (d : ℕ)
    (hnonzero : ∀ i ∈ s, f i ≠ 0)
    (hdegree : ∀ i ∈ s, gridSeparateDegreeBound (f i) d)
    (hcover : ∀ x ∈ xs, ∀ y ∈ ys, ∃ i ∈ s, gridPolynomialEval (f i) x y = 0) :
    min xs.card ys.card ≤ s.card * d := by
  by_contra hbad
  have hlt : s.card * d < min xs.card ys.card := Nat.lt_of_not_ge hbad
  have hprod0 : (∏ i ∈ s, f i) ≠ 0 := Finset.prod_ne_zero_iff.mpr hnonzero
  apply hprod0
  apply grid_polynomial_eq_zero xs ys _ (s.card * d)
    (grid_separate_degree_prod s f d hdegree)
    (hlt.trans_le (Nat.min_le_left _ _)) (hlt.trans_le (Nat.min_le_right _ _))
  intro x hxs y hys
  obtain ⟨i, hi, hz⟩ := hcover x hxs y hys
  simp only [gridPolynomialEval, Polynomial.map_prod, Polynomial.eval_prod]
  apply Finset.prod_eq_zero hi
  exact hz

theorem grid_total_degree_cover_bound {I F : Type*} [DecidableEq I]
    [Field F] [DecidableEq F] (s : Finset I) (f : I → F[X][X])
    (xs ys : Finset F) (d : ℕ)
    (hnonzero : ∀ i ∈ s, f i ≠ 0)
    (hdegree : ∀ i ∈ s, gridTotalDegreeBound (f i) d)
    (hcover : ∀ x ∈ xs, ∀ y ∈ ys, ∃ i ∈ s, gridPolynomialEval (f i) x y = 0) :
    min xs.card ys.card ≤ s.card * d := by
  exact grid_polynomial_cover_bound s f xs ys d hnonzero
    (fun i hi => grid_total_degree_implies_separate (f i) d (hdegree i hi)) hcover

/-- A complete actual zero-cover pays the sum of its individual budgets,
without any common degree bound or restriction on overlapping pieces. -/
theorem grid_polynomial_cover_degree_sum {I F : Type*} [DecidableEq I]
    [Field F] [DecidableEq F] (s : Finset I) (f : I → F[X][X])
    (xs ys : Finset F) (d : I → ℕ)
    (hnonzero : ∀ i ∈ s, f i ≠ 0)
    (hdegree : ∀ i ∈ s, gridSeparateDegreeBound (f i) (d i))
    (hcover : ∀ x ∈ xs, ∀ y ∈ ys, ∃ i ∈ s, gridPolynomialEval (f i) x y = 0) :
    min xs.card ys.card ≤ ∑ i ∈ s, d i := by
  by_contra hbad
  have hlt : (∑ i ∈ s, d i) < min xs.card ys.card := Nat.lt_of_not_ge hbad
  have hprod0 : (∏ i ∈ s, f i) ≠ 0 := Finset.prod_ne_zero_iff.mpr hnonzero
  apply hprod0
  apply grid_polynomial_eq_zero xs ys _ (∑ i ∈ s, d i)
    (grid_separate_degree_prod_sum s f d hdegree)
    (hlt.trans_le (Nat.min_le_left _ _)) (hlt.trans_le (Nat.min_le_right _ _))
  intro x hxs y hys
  obtain ⟨i, hi, hz⟩ := hcover x hxs y hys
  simp only [gridPolynomialEval, Polynomial.map_prod, Polynomial.eval_prod]
  apply Finset.prod_eq_zero hi
  exact hz

theorem grid_total_degree_cover_sum {I F : Type*} [DecidableEq I]
    [Field F] [DecidableEq F] (s : Finset I) (f : I → F[X][X])
    (xs ys : Finset F) (d : I → ℕ)
    (hnonzero : ∀ i ∈ s, f i ≠ 0)
    (hdegree : ∀ i ∈ s, gridTotalDegreeBound (f i) (d i))
    (hcover : ∀ x ∈ xs, ∀ y ∈ ys, ∃ i ∈ s, gridPolynomialEval (f i) x y = 0) :
    min xs.card ys.card ≤ ∑ i ∈ s, d i := by
  exact grid_polynomial_cover_degree_sum s f xs ys d hnonzero
    (fun i hi => grid_total_degree_implies_separate (f i) (d i) (hdegree i hi)) hcover

#print axioms grid_total_degree_implies_separate
#print axioms grid_separate_degree_mul
#print axioms grid_separate_degree_prod
#print axioms grid_separate_degree_prod_sum
#print axioms grid_polynomial_eq_zero
#print axioms grid_polynomial_cover_bound
#print axioms grid_total_degree_cover_bound
#print axioms grid_polynomial_cover_degree_sum
#print axioms grid_total_degree_cover_sum

end SemiprimeDiscussion
