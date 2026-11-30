import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Squareclass independence for a supplied gcd-free basis. The proofs
use the fundamental theorem of arithmetic, but require no prime
factorization as input. Construction of the basis and the running
time of gcd refinement or binary elimination are separate claims. -/

/-- A nonsquare natural base has square powers exactly at even exponents. -/
theorem gcd_free_nonsquare_power_iff (b e : ℕ) (hb : ¬ IsSquare b) :
    IsSquare (b ^ e) ↔ Even e := by
  constructor
  · intro hs
    obtain ⟨p, hp, hodd⟩ : ∃ p : ℕ, p.Prime ∧ ¬ Even (b.factorization p) := by
      simpa only [Nat.isSquare_iff_even_factorization, not_forall, not_imp,
        exists_prop] using hb
    have heven := Nat.isSquare_iff_even_factorization.mp hs p hp
    simp only [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul] at heven
    exact (Nat.even_mul.mp heven).resolve_right hodd
  · exact fun he => he.isSquare_pow b

/-- Pairwise coprime nonsquare natural bases give independent squareclasses.
The bases need not be squarefree or prime. -/
theorem gcd_free_product_square_iff
    {ι : Type*} [Fintype ι] (b e : ι → ℕ)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i)) :
    IsSquare (∏ i, b i ^ e i) ↔ ∀ i, Even (e i) := by
  classical
  have hb0 : ∀ i, b i ≠ 0 := by
    intro i h0
    apply hns i
    simp [h0]
  constructor
  · intro hs i
    obtain ⟨p, hp, hodd⟩ : ∃ p : ℕ, p.Prime ∧ ¬ Even ((b i).factorization p) := by
      simpa only [Nat.isSquare_iff_even_factorization, not_forall, not_imp,
        exists_prop] using hns i
    have hpi : p ∣ b i := Nat.dvd_of_factorization_pos (by
      intro hz
      exact hodd (by simp [hz]))
    have hpj : ∀ j, j ≠ i → ¬ p ∣ b j := by
      intro j hji hpj
      apply hp.not_dvd_one
      have hgcd := Nat.dvd_gcd hpi hpj
      simpa only [(hcop i j hji.symm).gcd_eq_one] using hgcd
    have hval : (∏ j, b j ^ e j).factorization p = e i * (b i).factorization p := by
      rw [Nat.factorization_prod_apply (fun j _ => pow_ne_zero _ (hb0 j))]
      calc
        ∑ j, (b j ^ e j).factorization p = (b i ^ e i).factorization p := by
          apply Finset.sum_eq_single i
          · intro j _hj hji
            simp only [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul,
              Nat.factorization_eq_zero_of_not_dvd (hpj j hji), mul_zero]
          · intro hi
            exact False.elim (hi (Finset.mem_univ i))
        _ = e i * (b i).factorization p := by
          simp only [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]
    have heven := Nat.isSquare_iff_even_factorization.mp hs p hp
    rw [hval] at heven
    exact (Nat.even_mul.mp heven).resolve_right hodd
  · intro he
    exact Finset.isSquare_prod _ (fun i _ => (he i).isSquare_pow (b i))

/-- The same supplied natural basis is independent in rational squareclasses. -/
theorem gcd_free_rational_product_square_iff
    {ι : Type*} [Fintype ι] (b e : ι → ℕ)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i)) :
    IsSquare (∏ i, (b i : ℚ) ^ e i) ↔ ∀ i, Even (e i) := by
  have hcast : (∏ i, (b i : ℚ) ^ e i) = ((∏ i, b i ^ e i : ℕ) : ℚ) := by
    simp only [Nat.cast_prod, Nat.cast_pow]
  rw [hcast, Rat.isSquare_natCast_iff]
  exact gcd_free_product_square_iff b e hcop hns

/-- A nonzero rational square factor does not affect squareclass. -/
theorem gcd_free_square_factor_iff (s a : ℚ) (hs : s ≠ 0) :
    IsSquare (s ^ 2 * a) ↔ IsSquare a := by
  constructor
  · rintro ⟨u, hu⟩
    refine ⟨u / s, ?_⟩
    have heq : a = u ^ 2 / s ^ 2 := by
      apply (eq_div_iff (pow_ne_zero 2 hs)).mpr
      calc
        a * s ^ 2 = s ^ 2 * a := by ring
        _ = u ^ 2 := by simpa only [pow_two] using hu
    rw [heq]
    ring
  · exact fun ha => (IsSquare.sq s).mul ha

/-- Literal row representations aggregate by the exponent matrix.
This is an identity, without enumeration of subsets. -/
theorem gcd_free_basis_product_expansion
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (s : ι → ℚ) (b : κ → ℕ) (E : κ → ι → ℕ) (e : ι → ℕ) :
    (∏ i, ((s i) ^ 2 * ∏ j, (b j : ℚ) ^ E j i) ^ e i) =
      (∏ i, s i ^ e i) ^ 2 *
        ∏ j, (b j : ℚ) ^ (∑ i, E j i * e i) := by
  classical
  calc
    _ = (∏ i, ((s i) ^ 2) ^ e i) *
        ∏ i, (∏ j, (b j : ℚ) ^ E j i) ^ e i := by
      simp_rw [mul_pow]
      rw [Finset.prod_mul_distrib]
    _ = (∏ i, s i ^ e i) ^ 2 *
        ∏ i, ∏ j, (b j : ℚ) ^ (E j i * e i) := by
      congr 1
      · rw [← Finset.prod_pow]
        apply Finset.prod_congr rfl
        intro i _hi
        rw [pow_right_comm]
      · apply Finset.prod_congr rfl
        intro i _hi
        rw [← Finset.prod_pow]
        simp only [← pow_mul]
    _ = (∏ i, s i ^ e i) ^ 2 *
        ∏ j, ∏ i, (b j : ℚ) ^ (E j i * e i) := by
      rw [Finset.prod_comm]
    _ = _ := by
      congr 1
      apply Finset.prod_congr rfl
      intro j _hj
      exact Finset.prod_pow_eq_pow_sum _ _ _

/-- From actual positive rational row representations, being a square
is exactly the parity kernel of the supplied exponent matrix. -/
theorem gcd_free_rational_matrix_kernel_iff
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (r s : ι → ℚ) (b : κ → ℕ) (E : κ → ι → ℕ) (e : ι → ℕ)
    (hs : ∀ i, s i ≠ 0)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i))
    (hrep : ∀ i, r i = (s i) ^ 2 * ∏ j, (b j : ℚ) ^ E j i) :
    IsSquare (∏ i, r i ^ e i) ↔
      ∀ j, Even (∑ i, E j i * e i) := by
  classical
  have hprod : (∏ i, r i ^ e i) =
      (∏ i, s i ^ e i) ^ 2 * ∏ j, (b j : ℚ) ^ (∑ i, E j i * e i) := by
    simp_rw [hrep]
    exact gcd_free_basis_product_expansion s b E e
  rw [hprod, gcd_free_square_factor_iff _ _
    (Finset.prod_ne_zero_iff.mpr (fun i _hi => pow_ne_zero _ (hs i)))]
  exact gcd_free_rational_product_square_iff b _ hcop hns

/-- The rational sign is one additional parity coordinate. -/
theorem gcd_free_signed_product_square_iff
    {ι : Type*} [Fintype ι] (b e : ι → ℕ) (k : ℕ)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i)) :
    IsSquare ((-1 : ℚ) ^ k * ∏ i, (b i : ℚ) ^ e i) ↔
      Even k ∧ ∀ i, Even (e i) := by
  classical
  have hbpos : ∀ i, 0 < (b i : ℚ) := by
    intro i
    have hb0 : b i ≠ 0 := by
      intro h0
      apply hns i
      simp [h0]
    exact_mod_cast Nat.pos_of_ne_zero hb0
  have hprodpos : 0 < ∏ i, (b i : ℚ) ^ e i :=
    Finset.prod_pos (fun i _hi => pow_pos (hbpos i) _)
  by_cases hk : Even k
  · rw [hk.neg_one_pow, one_mul]
    simp only [hk, true_and]
    exact gcd_free_rational_product_square_iff b e hcop hns
  · have hnot : ¬ IsSquare ((-1 : ℚ) ^ k * ∏ i, (b i : ℚ) ^ e i) := by
      intro hsq
      have hneg : (-1 : ℚ) ^ k * ∏ i, (b i : ℚ) ^ e i < 0 := by
        simpa only [neg_one_pow_eq_ite, ite_eq_right hk, neg_one_mul] using
          neg_neg_of_pos hprodpos
      exact (not_le_of_gt hneg) hsq.nonneg
    simp only [hnot, hk, false_and]

/-- The same criterion written as the actual binary matrix kernel. -/
theorem gcd_free_rational_binary_kernel_iff
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (r s : ι → ℚ) (b : κ → ℕ) (E : κ → ι → ℕ) (e : ι → ℕ)
    (hs : ∀ i, s i ≠ 0)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i))
    (hrep : ∀ i, r i = (s i) ^ 2 * ∏ j, (b j : ℚ) ^ E j i) :
    IsSquare (∏ i, r i ^ e i) ↔
      ∀ j, (∑ i, (E j i : ZMod 2) * (e i : ZMod 2)) = 0 := by
  rw [gcd_free_rational_matrix_kernel_iff r s b E e hs hcop hns hrep]
  apply forall_congr'
  intro j
  rw [← ZMod.natCast_eq_zero_iff_even]
  simp only [Nat.cast_sum, Nat.cast_mul]

/-- Signed rational row representations aggregate with one sign row. -/
theorem gcd_free_signed_basis_product_expansion
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (s : ι → ℚ) (b : κ → ℕ) (σ : ι → ℕ)
    (E : κ → ι → ℕ) (e : ι → ℕ) :
    (∏ i, ((-1 : ℚ) ^ σ i * (s i) ^ 2 *
        ∏ j, (b j : ℚ) ^ E j i) ^ e i) =
      (∏ i, s i ^ e i) ^ 2 *
        ((-1 : ℚ) ^ (∑ i, σ i * e i) *
          ∏ j, (b j : ℚ) ^ (∑ i, E j i * e i)) := by
  classical
  calc
    _ = (∏ i, (-1 : ℚ) ^ (σ i * e i)) *
        ∏ i, ((s i) ^ 2 * ∏ j, (b j : ℚ) ^ E j i) ^ e i := by
      rw [← Finset.prod_mul_distrib]
      apply Finset.prod_congr rfl
      intro i _hi
      simp only [pow_mul, mul_pow]
      ring
    _ = _ := by
      rw [Finset.prod_pow_eq_pow_sum, gcd_free_basis_product_expansion]
      ring

/-- Complete signed rational squareclass criterion for a supplied gcd-free
basis and literal row representations. The sign and basis rows are all
linear parity equations in the exponent vector. -/
theorem gcd_free_signed_rational_matrix_kernel_iff
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (r s : ι → ℚ) (b : κ → ℕ) (σ : ι → ℕ)
    (E : κ → ι → ℕ) (e : ι → ℕ)
    (hs : ∀ i, s i ≠ 0)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i))
    (hrep : ∀ i, r i = (-1 : ℚ) ^ σ i * (s i) ^ 2 *
      ∏ j, (b j : ℚ) ^ E j i) :
    IsSquare (∏ i, r i ^ e i) ↔
      Even (∑ i, σ i * e i) ∧ ∀ j, Even (∑ i, E j i * e i) := by
  classical
  have hprod : (∏ i, r i ^ e i) =
      (∏ i, s i ^ e i) ^ 2 *
        ((-1 : ℚ) ^ (∑ i, σ i * e i) *
          ∏ j, (b j : ℚ) ^ (∑ i, E j i * e i)) := by
    simp_rw [hrep]
    exact gcd_free_signed_basis_product_expansion s b σ E e
  rw [hprod, gcd_free_square_factor_iff _ _
    (Finset.prod_ne_zero_iff.mpr (fun i _hi => pow_ne_zero _ (hs i)))]
  exact gcd_free_signed_product_square_iff b _ _ hcop hns

/-- The full signed criterion in binary matrix notation. -/
theorem gcd_free_signed_rational_binary_kernel_iff
    {ι κ : Type*} [Fintype ι] [Fintype κ]
    (r s : ι → ℚ) (b : κ → ℕ) (σ : ι → ℕ)
    (E : κ → ι → ℕ) (e : ι → ℕ)
    (hs : ∀ i, s i ≠ 0)
    (hcop : ∀ i j, i ≠ j → Nat.Coprime (b i) (b j))
    (hns : ∀ i, ¬ IsSquare (b i))
    (hrep : ∀ i, r i = (-1 : ℚ) ^ σ i * (s i) ^ 2 *
      ∏ j, (b j : ℚ) ^ E j i) :
    IsSquare (∏ i, r i ^ e i) ↔
      (∑ i, (σ i : ZMod 2) * (e i : ZMod 2)) = 0 ∧
        ∀ j, (∑ i, (E j i : ZMod 2) * (e i : ZMod 2)) = 0 := by
  rw [gcd_free_signed_rational_matrix_kernel_iff r s b σ E e hs hcop hns hrep]
  simp_rw [← ZMod.natCast_eq_zero_iff_even, Nat.cast_sum, Nat.cast_mul]

#print axioms gcd_free_nonsquare_power_iff
#print axioms gcd_free_product_square_iff
#print axioms gcd_free_rational_product_square_iff
#print axioms gcd_free_square_factor_iff
#print axioms gcd_free_basis_product_expansion
#print axioms gcd_free_rational_matrix_kernel_iff
#print axioms gcd_free_signed_product_square_iff
#print axioms gcd_free_rational_binary_kernel_iff
#print axioms gcd_free_signed_basis_product_expansion
#print axioms gcd_free_signed_rational_matrix_kernel_iff
#print axioms gcd_free_signed_rational_binary_kernel_iff

end SemiprimeDiscussion
