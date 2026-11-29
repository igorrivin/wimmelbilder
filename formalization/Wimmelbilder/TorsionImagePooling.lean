import Wimmelbilder.GridPolynomialCover
import Mathlib.Data.Finset.Prod

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

private theorem pooling_root_count {F : Type*} [Field F]
    (s : Finset F) (p : F[X]) (d : ℕ) (hp : p ≠ 0)
    (hd : p.natDegree ≤ d) (hz : ∀ x ∈ s, p.eval x = 0) : s.card ≤ d := by
  classical
  by_contra hbad
  have hlt : d < s.card := Nat.lt_of_not_ge hbad
  have hdegree : gridSeparateDegreeBound (C p) d := by
    constructor
    · simp
    · intro i
      by_cases hi : i = 0
      · simpa [hi] using hd
      · simp [Polynomial.coeff_C, hi]
  have he := grid_polynomial_eq_zero s s (C p) d hdegree hlt hlt
    (by intro x hx y _hy; simpa [gridPolynomialEval] using hz x hx)
  have hc := congrArg (fun q : F[X][X] => q.coeff 0) he
  exact hp (by simpa using hc)

/-- The literal power-one filter in a field has at most t elements.
    The polynomial root count is derived using the checked grid theorem. -/
theorem pooling_power_roots_card {F : Type*} [Field F] [DecidableEq F]
    (s : Finset F) (t : ℕ) (ht : 0 < t) :
    (s.filter (fun x => x ^ t = 1)).card ≤ t := by
  classical
  apply pooling_root_count _ ((X : F[X]) ^ t - C 1) t
  · intro h
    have hc := congrArg (fun p : F[X] => p.coeff t) h
    simp [Polynomial.coeff_one, Nat.ne_of_gt ht] at hc
  · simp only [Polynomial.natDegree_X_pow_sub_C, le_refl]
  · intro x hx
    have he := (Finset.mem_filter.mp hx).2
    simpa using sub_eq_zero.mpr he

/-- Actual product-field labels whose two coordinates have a common
    positive annihilating exponent no larger than T. -/
noncomputable def torsionImagePool {F K : Type*} [Field F] [Field K]
    (left : Finset F) (right : Finset K) (T : ℕ) : Finset (F × K) := by
  classical
  exact (Finset.Icc 1 T).biUnion fun t =>
    (left.filter (fun x => x ^ t = 1)) ×ˢ (right.filter (fun y => y ^ t = 1))

theorem mem_torsionImagePool {F K : Type*} [Field F] [Field K]
    (left : Finset F) (right : Finset K) (T : ℕ) (z : F × K) :
    z ∈ torsionImagePool left right T ↔
      z.1 ∈ left ∧ z.2 ∈ right ∧
        ∃ t, 1 ≤ t ∧ t ≤ T ∧ z.1 ^ t = 1 ∧ z.2 ^ t = 1 := by
  classical
  simp only [torsionImagePool, Finset.mem_biUnion, Finset.mem_Icc,
    Finset.mem_product, Finset.mem_filter]
  constructor
  · rintro ⟨t, ⟨ht, hT⟩, ⟨hl, heL⟩, ⟨hr, heR⟩⟩
    exact ⟨hl, hr, t, ht, hT, heL, heR⟩
  · rintro ⟨hl, hr, t, ht, hT, heL, heR⟩
    exact ⟨t, ⟨ht, hT⟩, ⟨hl, heL⟩, ⟨hr, heR⟩⟩

/-- The entire actual label union has the sum-of-squares budget. -/
theorem torsion_image_pool_card {F K : Type*} [Field F] [Field K]
    (left : Finset F) (right : Finset K) (T : ℕ) :
    (torsionImagePool left right T).card ≤ ∑ t ∈ Finset.Icc 1 T, t ^ 2 := by
  classical
  unfold torsionImagePool
  apply Finset.card_biUnion_le.trans
  apply Finset.sum_le_sum
  intro t ht
  rw [Finset.card_product, pow_two]
  exact Nat.mul_le_mul
    (pooling_power_roots_card left t (Finset.mem_Icc.mp ht).1)
    (pooling_power_roots_card right t (Finset.mem_Icc.mp ht).1)

section Dictionary
variable {A : Type*} [DecidableEq A]

/-- The dictionary's literal first occurrences, excluding its initial keys. -/
noncomputable def poolingFreshIndices (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    Finset ℕ := by
  classical
  exact (Finset.range n).filter fun i => f i ∉ seed ∪ (Finset.range i).image f

/-- Every processed index outside the fresh set compares with a prior key. -/
noncomputable def poolingRepeatIndices (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    Finset ℕ := (Finset.range n) \ poolingFreshIndices f seed n

theorem pooling_fresh_labels_injective (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    Set.InjOn f (poolingFreshIndices f seed n) := by
  classical
  intro i hi j hj he
  have hi' := (Finset.mem_filter.mp hi).2
  have hj' := (Finset.mem_filter.mp hj).2
  rcases lt_trichotomy i j with hij | hij | hji
  · exfalso
    apply hj'
    exact Finset.mem_union_right _ (Finset.mem_image.mpr
      ⟨i, Finset.mem_range.mpr hij, he⟩)
  · exact hij
  · exfalso
    apply hi'
    exact Finset.mem_union_right _ (Finset.mem_image.mpr
      ⟨j, Finset.mem_range.mpr hji, he.symm⟩)

/-- The fresh labels are exactly all observed labels absent from the seed. -/
theorem pooling_fresh_image (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    (poolingFreshIndices f seed n).image f = (Finset.range n).image f \ seed := by
  classical
  ext a
  constructor
  · rintro ha
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ha
    obtain ⟨hin, hnew⟩ := Finset.mem_filter.mp hi
    refine Finset.mem_sdiff.mpr ⟨Finset.mem_image.mpr ⟨i, hin, rfl⟩, ?_⟩
    intro hs
    exact hnew (Finset.mem_union_left _ hs)
  · intro ha
    obtain ⟨hobs, hseed⟩ := Finset.mem_sdiff.mp ha
    obtain ⟨i, hin, hia⟩ := Finset.mem_image.mp hobs
    have hex : ∃ j, f j = a := ⟨i, hia⟩
    let j := Nat.find hex
    have hja : f j = a := Nat.find_spec hex
    have hjn : j < n := (Nat.find_min' hex hia).trans_lt (Finset.mem_range.mp hin)
    refine Finset.mem_image.mpr ⟨j, ?_, hja⟩
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_range.mpr hjn, ?_⟩
    intro hprior
    rcases Finset.mem_union.mp hprior with hs | hp
    · exact hseed (hja ▸ hs)
    · obtain ⟨k, hkj, he⟩ := Finset.mem_image.mp hp
      exact Nat.find_min hex (Finset.mem_range.mp hkj) (he.trans hja)

/-- Cardinality is derived from the chronological definition and injection. -/
theorem pooling_fresh_card (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    (poolingFreshIndices f seed n).card = ((Finset.range n).image f \ seed).card := by
  classical
  rw [← Finset.card_image_of_injOn (pooling_fresh_labels_injective f seed n),
    pooling_fresh_image]

/-- Every processed index is exactly one fresh insertion or one repeat. -/
theorem pooling_fresh_repeat_partition (f : ℕ → A) (seed : Finset A) (n : ℕ) :
    (poolingRepeatIndices f seed n).card + (poolingFreshIndices f seed n).card = n := by
  have hs : poolingFreshIndices f seed n ⊆ Finset.range n := by
    classical
    exact Finset.filter_subset _ _
  simpa only [poolingRepeatIndices, Finset.card_range] using
    Finset.card_sdiff_add_card_eq_card hs

/-- An acquired finite label pool bounds first insertions even with a
    preseeded dictionary; all further actual occurrences are repeats. -/
theorem pooling_repeat_budget (f : ℕ → A) (seed pool : Finset A) (n : ℕ)
    (hpool : ∀ i < n, f i ∈ pool) :
    n ≤ (pool \ seed).card + (poolingRepeatIndices f seed n).card := by
  classical
  have hs : (Finset.range n).image f \ seed ⊆ pool \ seed := by
    intro a ha
    obtain ⟨ho, hn⟩ := Finset.mem_sdiff.mp ha
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ho
    exact Finset.mem_sdiff.mpr ⟨hpool i (Finset.mem_range.mp hi), hn⟩
  have hc : (poolingFreshIndices f seed n).card ≤ (pool \ seed).card := by
    rw [pooling_fresh_card]
    exact Finset.card_le_card hs
  have hp := pooling_fresh_repeat_partition f seed n
  omega

end Dictionary

/-- Combining the actual product-field root pool with the actual dictionary
    gives the admission-minus-repeat budget, without a supplied pool size. -/
theorem torsion_pooling_repeat_budget {F K : Type*} [Field F] [Field K]
    [DecidableEq F] [DecidableEq K]
    (left : Finset F) (right : Finset K) (T n : ℕ)
    (f : ℕ → F × K) (seed : Finset (F × K))
    (hf : ∀ i < n, (f i).1 ∈ left ∧ (f i).2 ∈ right ∧
      ∃ t, 1 ≤ t ∧ t ≤ T ∧ (f i).1 ^ t = 1 ∧ (f i).2 ^ t = 1) :
    n ≤ (∑ t ∈ Finset.Icc 1 T, t ^ 2) + (poolingRepeatIndices f seed n).card := by
  classical
  have hp := pooling_repeat_budget f seed (torsionImagePool left right T) n
    (by intro i hi; exact (mem_torsionImagePool left right T (f i)).mpr (hf i hi))
  have hc := (Finset.card_le_card (Finset.sdiff_subset :
    torsionImagePool left right T \ seed ⊆ torsionImagePool left right T)).trans
      (torsion_image_pool_card left right T)
  omega

#print axioms pooling_power_roots_card
#print axioms mem_torsionImagePool
#print axioms torsion_image_pool_card
#print axioms pooling_fresh_labels_injective
#print axioms pooling_fresh_image
#print axioms pooling_fresh_card
#print axioms pooling_fresh_repeat_partition
#print axioms pooling_repeat_budget
#print axioms torsion_pooling_repeat_budget

end SemiprimeDiscussion
