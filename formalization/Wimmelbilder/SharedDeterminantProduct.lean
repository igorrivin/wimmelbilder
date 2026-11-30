import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Every unordered determinant occurs in exactly two point targets.
The literal product is therefore a square times the product of the
chosen cofactors. No claim that the latter product is a square follows. -/

section SymmetricProduct

variable {I M : Type*} [Fintype I] [LinearOrder I] [CommMonoid M]

/-- The product over all directed off-diagonal entries of a symmetric
weight matrix is the square of its upper-triangular product. -/
theorem shared_symmetric_offdiagonal_product (w : I → I → M)
    (hsym : ∀ i j, w i j = w j i) :
    (∏ i, ∏ j ∈ Finset.univ.filter (fun j => j ≠ i), w i j) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j), w i j) ^ 2 := by
  classical
  have hsplit (i j : I) :
      (if j ≠ i then w i j else 1) =
        (if i < j then w i j else 1) * (if j < i then w i j else 1) := by
    rcases lt_trichotomy i j with hij | rfl | hji
    · simp [hij, not_lt_of_ge hij.le, (ne_of_lt hij).symm]
    · simp
    · simp [hji, not_lt_of_ge hji.le, ne_of_lt hji]
  have hswap : (∏ i, ∏ j, if j < i then w i j else 1) =
      ∏ i, ∏ j, if i < j then w i j else 1 := by
    calc
      (∏ i, ∏ j, if j < i then w i j else 1) =
          ∏ j, ∏ i, if j < i then w i j else 1 := Finset.prod_comm
      _ = ∏ i, ∏ j, if i < j then w i j else 1 := by
        apply Finset.prod_congr rfl
        intro i _
        apply Finset.prod_congr rfl
        intro j _
        rw [hsym j i]
  simp_rw [Finset.prod_filter]
  calc
    (∏ i, ∏ j, if j ≠ i then w i j else 1) =
        (∏ i, ∏ j, if i < j then w i j else 1) *
          (∏ i, ∏ j, if j < i then w i j else 1) := by
      simp_rw [hsplit, Finset.prod_mul_distrib]
    _ = (∏ i, ∏ j, if i < j then w i j else 1) ^ 2 := by
      rw [hswap, pow_two]

/-- Cofactors remain in the product; only the shared symmetric weights
are forced to contribute a square. -/
theorem shared_symmetric_corrected_product (w : I → I → M)
    (hsym : ∀ i j, w i j = w j i) (c : I → M) :
    (∏ i, (∏ j ∈ Finset.univ.filter (fun j => j ≠ i), w i j) * c i) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j), w i j) ^ 2 *
        ∏ i, c i := by
  rw [Finset.prod_mul_distrib, shared_symmetric_offdiagonal_product w hsym]

theorem shared_symmetric_target_product (w : I → I → M)
    (hsym : ∀ i j, w i j = w j i) (c v : I → M)
    (hv : ∀ i, v i = (∏ j ∈ Finset.univ.filter (fun j => j ≠ i), w i j) * c i) :
    (∏ i, v i) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j), w i j) ^ 2 *
        ∏ i, c i := by
  simp_rw [hv]
  exact shared_symmetric_corrected_product w hsym c

/-- If the actual remaining cofactors are supplied squares, the entire
target product has the explicit square root shown here. -/
theorem shared_symmetric_square_cofactor_product (w : I → I → M)
    (hsym : ∀ i j, w i j = w j i) (s v : I → M)
    (hv : ∀ i, v i =
      (∏ j ∈ Finset.univ.filter (fun j => j ≠ i), w i j) * s i ^ 2) :
    (∏ i, v i) =
      ((∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j), w i j) *
        ∏ i, s i) ^ 2 := by
  rw [shared_symmetric_target_product w hsym (fun i => s i ^ 2) v hv,
    Finset.prod_pow, mul_pow]

end SymmetricProduct

section IntegerDeterminants

variable {I : Type*} [Fintype I] [LinearOrder I]

def sharedAbsDeterminant (a b : I → ℤ) (i j : I) : ℤ :=
  |a i * b j - a j * b i|

omit [Fintype I] [LinearOrder I] in
theorem shared_abs_determinant_symmetric (a b : I → ℤ) (i j : I) :
    sharedAbsDeterminant a b i j = sharedAbsDeterminant a b j i := by
  unfold sharedAbsDeterminant
  have he : a j * b i - a i * b j = -(a i * b j - a j * b i) := by ring
  rw [he, abs_neg]

/-- Direct integer absolute-determinant instance of the double-counting
identity. Zero determinants are allowed. -/
theorem shared_abs_determinant_product (a b : I → ℤ) :
    (∏ i, ∏ j ∈ Finset.univ.filter (fun j => j ≠ i),
      |a i * b j - a j * b i|) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        |a i * b j - a j * b i|) ^ 2 :=
  shared_symmetric_offdiagonal_product (sharedAbsDeterminant a b)
    (shared_abs_determinant_symmetric a b)

private theorem shared_integer_abs_prod {J : Type*} (s : Finset J) (f : J → ℤ) :
    |∏ j ∈ s, f j| = ∏ j ∈ s, |f j| := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih => simp [Finset.prod_insert hj, abs_mul, ih]

/-- The point target may equivalently be written as the absolute value
of its signed determinant product, using the source's erased-index form. -/
theorem shared_determinant_erase_product (a b : I → ℤ) :
    (∏ i, |∏ j ∈ Finset.univ.erase i, (a i * b j - a j * b i)|) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        |a i * b j - a j * b i|) ^ 2 := by
  classical
  have herase (i : I) : Finset.univ.erase i =
      Finset.univ.filter (fun j : I => j ≠ i) := by
    ext j
    simp
  simp_rw [shared_integer_abs_prod, herase]
  exact shared_abs_determinant_product a b

/-- Literal determinant-multiple targets have exactly the displayed
square factor and the unaltered cofactor product. -/
theorem shared_determinant_target_product (a b c v : I → ℤ)
    (hv : ∀ i, v i =
      |∏ j ∈ Finset.univ.erase i, (a i * b j - a j * b i)| * c i) :
    (∏ i, v i) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        |a i * b j - a j * b i|) ^ 2 * ∏ i, c i := by
  simp_rw [hv]
  rw [Finset.prod_mul_distrib, shared_determinant_erase_product]

def sharedNatAbsDeterminant (a b : I → ℤ) (i j : I) : ℕ :=
  (a i * b j - a j * b i).natAbs

omit [Fintype I] [LinearOrder I] in
theorem shared_nat_abs_determinant_symmetric (a b : I → ℤ) (i j : I) :
    sharedNatAbsDeterminant a b i j = sharedNatAbsDeterminant a b j i := by
  unfold sharedNatAbsDeterminant
  have he : a j * b i - a i * b j = -(a i * b j - a j * b i) := by ring
  rw [he, Int.natAbs_neg]

/-- The same symmetric-product identity directly in natural absolute
determinants, without an integer cast or sign convention. -/
theorem shared_nat_abs_determinant_product (a b : I → ℤ) :
    (∏ i, ∏ j ∈ Finset.univ.filter (fun j => j ≠ i),
      (a i * b j - a j * b i).natAbs) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        (a i * b j - a j * b i).natAbs) ^ 2 :=
  shared_symmetric_offdiagonal_product (sharedNatAbsDeterminant a b)
    (shared_nat_abs_determinant_symmetric a b)

theorem shared_nat_abs_determinant_target_product
    (a b : I → ℤ) (c v : I → ℕ)
    (hv : ∀ i, v i =
      (∏ j ∈ Finset.univ.filter (fun j => j ≠ i),
        (a i * b j - a j * b i).natAbs) * c i) :
    (∏ i, v i) =
      (∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        (a i * b j - a j * b i).natAbs) ^ 2 * ∏ i, c i :=
  shared_symmetric_target_product (sharedNatAbsDeterminant a b)
    (shared_nat_abs_determinant_symmetric a b) c v hv

theorem shared_nat_abs_determinant_square_cofactor_product
    (a b : I → ℤ) (s v : I → ℕ)
    (hv : ∀ i, v i =
      (∏ j ∈ Finset.univ.filter (fun j => j ≠ i),
        (a i * b j - a j * b i).natAbs) * s i ^ 2) :
    (∏ i, v i) =
      ((∏ i, ∏ j ∈ Finset.univ.filter (fun j => i < j),
        (a i * b j - a j * b i).natAbs) * ∏ i, s i) ^ 2 :=
  shared_symmetric_square_cofactor_product (sharedNatAbsDeterminant a b)
    (shared_nat_abs_determinant_symmetric a b) s v hv

end IntegerDeterminants

#print axioms shared_symmetric_offdiagonal_product
#print axioms shared_symmetric_corrected_product
#print axioms shared_symmetric_target_product
#print axioms shared_symmetric_square_cofactor_product
#print axioms shared_abs_determinant_symmetric
#print axioms shared_abs_determinant_product
#print axioms shared_determinant_erase_product
#print axioms shared_determinant_target_product
#print axioms shared_nat_abs_determinant_symmetric
#print axioms shared_nat_abs_determinant_product
#print axioms shared_nat_abs_determinant_target_product
#print axioms shared_nat_abs_determinant_square_cofactor_product

end SemiprimeDiscussion
