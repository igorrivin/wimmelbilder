import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

def collarFeature {I : Type*} (P Q : I → ℤ) (i : I) (r : Fin 3) : ℤ :=
  if r = 0 then 1 else if r = 1 then P i else Q i

def collarGramEntry {I : Type*} [Fintype I] (P Q : I → ℤ) (r c : Fin 3) : ℤ :=
  ∑ i, collarFeature P Q i r * collarFeature P Q i c

/-- The explicit six-term determinant of a three-by-three integer array. -/
def collarDeterminantThree (A : Fin 3 → Fin 3 → ℤ) : ℤ :=
  A 0 0 * A 1 1 * A 2 2 + A 0 1 * A 1 2 * A 2 0 + A 0 2 * A 1 0 * A 2 1 -
    A 0 2 * A 1 1 * A 2 0 - A 0 1 * A 1 0 * A 2 2 - A 0 0 * A 1 2 * A 2 1

def collarGramVolume {I : Type*} [Fintype I] (P Q : I → ℤ) : ℤ :=
  collarDeterminantThree (collarGramEntry P Q)

def collarMoment {I : Type*} [Fintype I] (P Q : I → ℤ) (r s : ℕ) : ℤ :=
  ∑ i, P i ^ r * Q i ^ s

def collarTriangleDet {I : Type*} (P Q : I → ℤ) (a b c : I) : ℤ :=
  (P b - P a) * (Q c - Q a) - (Q b - Q a) * (P c - P a)

def collarTripleSum {I : Type*} [Fintype I] (f : I → I → I → ℤ) : ℤ :=
  ∑ a, ∑ b, ∑ c, f a b c

/-- The six moments come from the actual feature Gram entries. -/
theorem collar_gram_six_moments {I : Type*} [Fintype I] (P Q : I → ℤ) :
    collarGramVolume P Q =
      collarMoment P Q 0 0 * collarMoment P Q 2 0 * collarMoment P Q 0 2 +
      2 * collarMoment P Q 1 0 * collarMoment P Q 0 1 * collarMoment P Q 1 1 -
      collarMoment P Q 0 0 * collarMoment P Q 1 1 ^ 2 -
      collarMoment P Q 2 0 * collarMoment P Q 0 1 ^ 2 -
      collarMoment P Q 0 2 * collarMoment P Q 1 0 ^ 2 := by
  simp [collarGramVolume, collarDeterminantThree, collarGramEntry, collarFeature,
    collarMoment, pow_two, mul_comm]; ring

private theorem collar_triple_add {I : Type*} [Fintype I] (f g : I → I → I → ℤ) :
    collarTripleSum (fun a b c => f a b c + g a b c) =
      collarTripleSum f + collarTripleSum g := by
  simp [collarTripleSum, Finset.sum_add_distrib]

private theorem collar_triple_sub {I : Type*} [Fintype I] (f g : I → I → I → ℤ) :
    collarTripleSum (fun a b c => f a b c - g a b c) =
      collarTripleSum f - collarTripleSum g := by
  simp [collarTripleSum, Finset.sum_sub_distrib]

private theorem collar_triple_product {I : Type*} [Fintype I] (f g h : I → ℤ) :
    collarTripleSum (fun a b c => f a * g b * h c) =
      (∑ a, f a) * (∑ b, g b) * (∑ c, h c) := by
  simp only [collarTripleSum, ← Finset.mul_sum, ← Finset.sum_mul]

private theorem collar_triple_swap_last {I : Type*} [Fintype I] (f : I → I → I → ℤ) :
    collarTripleSum (fun a b c => f a c b) = collarTripleSum f := by
  unfold collarTripleSum
  apply Finset.sum_congr rfl
  intro a _ha
  exact Finset.sum_comm

private theorem collar_triple_rotate {I : Type*} [Fintype I] (f : I → I → I → ℤ) :
    collarTripleSum (fun a b c => f b c a) = collarTripleSum f := by
  unfold collarTripleSum
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro b _hb
  exact Finset.sum_comm

private theorem collar_triple_rotate_back {I : Type*} [Fintype I] (f : I → I → I → ℤ) :
    collarTripleSum (fun a b c => f c a b) = collarTripleSum f := by
  exact (collar_triple_rotate (fun a b c => f c a b)).symm

private def collarGramTerm {I : Type*} (P Q : I → ℤ) (a b c : I) : ℤ :=
  P b * Q c * collarTriangleDet P Q a b c

private theorem collar_gram_term_sum {I : Type*} [Fintype I] (P Q : I → ℤ) :
    collarTripleSum (collarGramTerm P Q) = collarGramVolume P Q := by
  have he : collarGramTerm P Q = fun a b c =>
      1 * (P b) ^ 2 * (Q c) ^ 2 + Q a * P b * (P c * Q c) +
      P a * (P b * Q b) * Q c - Q a * (P b) ^ 2 * Q c -
      P a * P b * (Q c) ^ 2 - 1 * (P b * Q b) * (P c * Q c) := by
    funext a b c
    unfold collarGramTerm collarTriangleDet
    ring
  rw [he, collar_gram_six_moments]
  simp only [collar_triple_add, collar_triple_sub, collar_triple_product]
  simp [collarMoment, pow_two]; ring

private def collarGramCyclicTerm {I : Type*} (P Q : I → ℤ) (a b c : I) : ℤ :=
  collarGramTerm P Q a b c + collarGramTerm P Q b c a + collarGramTerm P Q c a b

private theorem collar_cyclic_term_sum {I : Type*} [Fintype I] (P Q : I → ℤ) :
    collarTripleSum (collarGramCyclicTerm P Q) = 3 * collarGramVolume P Q := by
  change collarTripleSum (fun a b c =>
    collarGramTerm P Q a b c + collarGramTerm P Q b c a + collarGramTerm P Q c a b) = _
  rw [collar_triple_add, collar_triple_add,
    collar_triple_rotate (collarGramTerm P Q),
    collar_triple_rotate_back (collarGramTerm P Q), collar_gram_term_sum]
  ring

/-- Finite Cauchy--Binet in actual three-coordinate arithmetic. Every
ordered triple is retained, and repeated indices have their true zero determinant. -/
theorem collar_gram_ordered_triples {I : Type*} [Fintype I] (P Q : I → ℤ) :
    6 * collarGramVolume P Q =
      collarTripleSum (fun a b c => collarTriangleDet P Q a b c ^ 2) := by
  have he : (fun a b c => collarTriangleDet P Q a b c ^ 2) =
      (fun a b c => collarGramCyclicTerm P Q a b c + collarGramCyclicTerm P Q a c b) := by
    funext a b c
    unfold collarGramCyclicTerm collarGramTerm collarTriangleDet
    ring
  rw [he, collar_triple_add,
    collar_triple_swap_last (collarGramCyclicTerm P Q), collar_cyclic_term_sum]
  ring

theorem collar_gram_nonneg {I : Type*} [Fintype I] (P Q : I → ℤ) :
    0 ≤ collarGramVolume P Q := by
  have hh : 0 ≤ collarTripleSum (fun a b c => collarTriangleDet P Q a b c ^ 2) := by
    apply Finset.sum_nonneg
    intro a _ha
    apply Finset.sum_nonneg
    intro b _hb
    exact Finset.sum_nonneg (fun c _hc => sq_nonneg (collarTriangleDet P Q a b c))
  rw [← collar_gram_ordered_triples] at hh
  omega

/-- Zero volume is exactly the simultaneous vanishing of all actual
integer triangle determinants; no rank or geometric premise is supplied. -/
theorem collar_gram_zero_iff {I : Type*} [Fintype I] (P Q : I → ℤ) :
    collarGramVolume P Q = 0 ↔ ∀ a b c, collarTriangleDet P Q a b c = 0 := by
  constructor
  · intro hzero a b c
    have hz : collarTripleSum (fun a b c => collarTriangleDet P Q a b c ^ 2) = 0 := by
      rw [← collar_gram_ordered_triples, hzero, mul_zero]
    have hnonneg : ∀ a b, 0 ≤ ∑ c, collarTriangleDet P Q a b c ^ 2 := by
      intro a b
      exact Finset.sum_nonneg (fun c _hc => sq_nonneg (collarTriangleDet P Q a b c))
    have hsum0 := (Finset.sum_eq_zero_iff_of_nonneg
      (fun a _ha => Finset.sum_nonneg (fun b _hb => hnonneg a b))).mp hz
    have hsum1 := (Finset.sum_eq_zero_iff_of_nonneg (fun b _hb => hnonneg a b)).mp
      (hsum0 a (Finset.mem_univ a))
    have hsum2 := (Finset.sum_eq_zero_iff_of_nonneg
      (fun c _hc => sq_nonneg (collarTriangleDet P Q a b c))).mp
      (hsum1 b (Finset.mem_univ b))
    exact sq_eq_zero_iff.mp (hsum2 c (Finset.mem_univ c))
  · intro hzero
    have hh := collar_gram_ordered_triples P Q
    simp only [collarTripleSum, hzero, zero_pow (by decide : 2 ≠ 0), Finset.sum_const_zero] at hh
    omega

/-- Two distinct actual points identify a nontrivial common affine line
when the computed Gram volume vanishes. -/
theorem collar_gram_zero_common_line {I : Type*} [Fintype I] (P Q : I → ℤ)
    (a b : I) (hdist : (P a, Q a) ≠ (P b, Q b)) (hzero : collarGramVolume P Q = 0) :
    (Q b - Q a ≠ 0 ∨ P a - P b ≠ 0) ∧
      ∀ c, (Q b - Q a) * P c + (P a - P b) * Q c =
        (Q b - Q a) * P a + (P a - P b) * Q a := by
  constructor
  · by_contra h
    push Not at h
    apply hdist
    apply Prod.ext
    · exact sub_eq_zero.mp h.2
    · exact (sub_eq_zero.mp h.1).symm
  · intro c
    have hh := (collar_gram_zero_iff P Q).mp hzero a b c
    unfold collarTriangleDet at hh
    nlinarith

#print axioms collar_gram_six_moments
#print axioms collar_gram_ordered_triples
#print axioms collar_gram_nonneg
#print axioms collar_gram_zero_iff
#print axioms collar_gram_zero_common_line

end SemiprimeDiscussion
