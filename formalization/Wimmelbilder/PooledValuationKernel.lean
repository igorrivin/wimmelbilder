import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Data.Fintype.BigOperators

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The full valuation rows are explicit functions. An omitted label unique
to one column forces that column's coefficient to vanish. Replacing all
omitted labels by these coordinate rows preserves the exact integer kernel.
The arithmetic construction of the labels and integer-kernel algorithms
are outside this finite sum identity. -/

section

variable {L A : Type*} [Fintype A] [DecidableEq A] [DecidableEq L]

/-- Actual valuation of an integer combination of the supplied atoms. -/
def pooledValuationAction (V : L → A → ℤ) (u : A → ℤ) (l : L) : ℤ :=
  ∑ a, V l a * u a

omit [DecidableEq A] [DecidableEq L] in
/-- A genuine private label reads a nonzero multiple of one coefficient. -/
theorem pooled_private_label_action
    (V : L → A → ℤ) (u : A → ℤ) (l : L) (a : A)
    (hprivate : ∀ b, b ≠ a → V l b = 0) :
    pooledValuationAction V u l = V l a * u a := by
  classical
  unfold pooledValuationAction
  apply Finset.sum_eq_single a
  · intro b _ hba
    rw [hprivate b hba, zero_mul]
  · intro ha
    exact False.elim (ha (Finset.mem_univ a))

omit [DecidableEq A] [DecidableEq L] in
/-- The private valuation is nonzero exactly when that coefficient is. -/
theorem pooled_private_label_zero_iff
    (V : L → A → ℤ) (u : A → ℤ) (l : L) (a : A)
    (hnonzero : V l a ≠ 0)
    (hprivate : ∀ b, b ≠ a → V l b = 0) :
    pooledValuationAction V u l = 0 ↔ u a = 0 := by
  rw [pooled_private_label_action V u l a hprivate]
  exact mul_eq_zero.trans (or_iff_right hnonzero)

/-- Retained rows together with one coordinate per opaque column give the
entire kernel. Private-label existence and omitted-row support are the
local arithmetic hypotheses; the kernel equality is the conclusion. -/
theorem pooled_valuation_kernel_iff
    (V : L → A → ℤ) (known : Finset L) (opaqueCols : Finset A)
    (hprivate : ∀ a ∈ opaqueCols, ∃ l, l ∉ known ∧ V l a ≠ 0 ∧
      ∀ b, b ≠ a → V l b = 0)
    (hsupport : ∀ l, l ∉ known → ∀ a, a ∉ opaqueCols → V l a = 0)
    (u : A → ℤ) :
    (∀ l, pooledValuationAction V u l = 0) ↔
      (∀ l ∈ known, pooledValuationAction V u l = 0) ∧
      (∀ a ∈ opaqueCols, u a = 0) := by
  constructor
  · intro h
    refine ⟨fun l _ => h l, ?_⟩
    intro a ha
    obtain ⟨l, _, hn, hp⟩ := hprivate a ha
    exact (pooled_private_label_zero_iff V u l a hn hp).mp (h l)
  · rintro ⟨hk, ho⟩ l
    by_cases hl : l ∈ known
    · exact hk l hl
    · apply Finset.sum_eq_zero
      intro a _
      by_cases ha : a ∈ opaqueCols
      · rw [ho a ha, mul_zero]
      · rw [hsupport l hl a ha, zero_mul]

/-- The acquired finite matrix retains each known row and appends literal
unit-coordinate rows, rather than fabricated unknown valuations. -/
def pooledCompressedMatrix (V : L → A → ℤ)
    (known : Finset L) (opaqueCols : Finset A) :
    ({l // l ∈ known} ⊕ {a // a ∈ opaqueCols}) → A → ℤ
  | Sum.inl l, a => V l.1 a
  | Sum.inr b, a => if a = b.1 then 1 else 0

omit [DecidableEq L] in
/-- The actual compressed matrix has exactly the retained-row and opaque
coordinate equations. -/
theorem pooled_compressed_equations_iff
    (V : L → A → ℤ) (known : Finset L) (opaqueCols : Finset A) (u : A → ℤ) :
    (∀ r, (∑ a, pooledCompressedMatrix V known opaqueCols r a * u a) = 0) ↔
      (∀ l ∈ known, pooledValuationAction V u l = 0) ∧
      (∀ a ∈ opaqueCols, u a = 0) := by
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · intro l hl
      exact h (Sum.inl ⟨l, hl⟩)
    · intro a ha
      simpa [pooledCompressedMatrix] using h (Sum.inr ⟨a, ha⟩)
  · rintro ⟨hk, ho⟩ r
    cases r with
    | inl l => exact hk l.1 l.2
    | inr a => simpa [pooledCompressedMatrix] using ho a.1 a.2

/-- Exact kernel preservation for the literal finite compressed matrix. -/
theorem pooled_compressed_kernel_iff
    (V : L → A → ℤ) (known : Finset L) (opaqueCols : Finset A)
    (hprivate : ∀ a ∈ opaqueCols, ∃ l, l ∉ known ∧ V l a ≠ 0 ∧
      ∀ b, b ≠ a → V l b = 0)
    (hsupport : ∀ l, l ∉ known → ∀ a, a ∉ opaqueCols → V l a = 0)
    (u : A → ℤ) :
    (∀ r, (∑ a, pooledCompressedMatrix V known opaqueCols r a * u a) = 0) ↔
      (∀ l, pooledValuationAction V u l = 0) := by
  exact (pooled_compressed_equations_iff V known opaqueCols u).trans
    (pooled_valuation_kernel_iff V known opaqueCols hprivate hsupport u).symm

omit [DecidableEq A] [DecidableEq L] in
/-- Combining recorded rows commutes with the actual integer valuation sum. -/
theorem pooled_valuation_row_expansion {I : Type*} [Fintype I]
    (V : L → A → ℤ) (C : A → I → ℤ) (e : I → ℤ) (l : L) :
    pooledValuationAction V (fun a => ∑ i, C a i * e i) l =
      ∑ i, (∑ a, V l a * C a i) * e i := by
  unfold pooledValuationAction
  simp only [Finset.mul_sum, Finset.sum_mul, ← mul_assoc]
  exact Finset.sum_comm

/-- The compression also preserves the integer kernel after multiplication
by the actual saved row-exponent matrix. -/
theorem pooled_compressed_row_kernel_iff {I : Type*} [Fintype I]
    (V : L → A → ℤ) (known : Finset L) (opaqueCols : Finset A)
    (hprivate : ∀ a ∈ opaqueCols, ∃ l, l ∉ known ∧ V l a ≠ 0 ∧
      ∀ b, b ≠ a → V l b = 0)
    (hsupport : ∀ l, l ∉ known → ∀ a, a ∉ opaqueCols → V l a = 0)
    (C : A → I → ℤ) (e : I → ℤ) :
    (∀ r, (∑ i, (∑ a, pooledCompressedMatrix V known opaqueCols r a * C a i) *
      e i) = 0) ↔
    (∀ l, (∑ i, (∑ a, V l a * C a i) * e i) = 0) := by
  have h := pooled_compressed_kernel_iff V known opaqueCols hprivate hsupport
    (fun a => ∑ i, C a i * e i)
  simp only [← pooled_valuation_row_expansion] at h ⊢
  exact h

omit [DecidableEq A] [DecidableEq L] in
/-- A basis with a private nonzero label at every column is injective on
integer exponents. Thus the actual product of its valuation matrix and
the recorded exponent matrix has precisely the exponent matrix's kernel.
For pairwise coprime nonunit ideals, private-label existence is supplied
by their disjoint prime-ideal supports, not by a kernel-equality premise. -/
theorem pooled_private_basis_kernel_iff {B : Type*} [Fintype B]
    (W : L → B → ℤ) (E : B → A → ℤ)
    (hprivate : ∀ b, ∃ l, W l b ≠ 0 ∧ ∀ c, c ≠ b → W l c = 0)
    (u : A → ℤ) :
    (∀ l, (∑ a, (∑ b, W l b * E b a) * u a) = 0) ↔
      (∀ b, (∑ a, E b a * u a) = 0) := by
  constructor
  · intro h b
    obtain ⟨l, hn, hp⟩ := hprivate b
    have hz : pooledValuationAction W (fun c => ∑ a, E c a * u a) l = 0 :=
      (pooled_valuation_row_expansion W E u l).trans (h l)
    exact (pooled_private_label_zero_iff W _ l b hn hp).mp hz
  · intro h l
    rw [← pooled_valuation_row_expansion W E u l]
    simp only [pooledValuationAction, h, mul_zero, Finset.sum_const_zero]

end

#print axioms pooled_private_label_action
#print axioms pooled_private_label_zero_iff
#print axioms pooled_valuation_kernel_iff
#print axioms pooled_compressed_equations_iff
#print axioms pooled_compressed_kernel_iff
#print axioms pooled_valuation_row_expansion
#print axioms pooled_compressed_row_kernel_iff
#print axioms pooled_private_basis_kernel_iff

end SemiprimeDiscussion
