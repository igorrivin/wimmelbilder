import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! Exact merging of two distinct parallel fibers through their supplied
    syndrome values. The coordinate proof works for an arbitrary index
    type; the indicator statement uses finite coordinates for decidability.
    This module does not acquire the syndrome map or formalize compiler
    normalization, data structures, or complexity. -/

/-- The affine parent equations omit the selected coordinate k. The
    difference vector is written explicitly as b+c over F₂. -/
abbrev parallelCosetParent {I : Type*} (y b c : I → ZMod 2) (k : I) : Prop :=
  ∀ i, i ≠ k → y i + b i = (b i + c i) * (y k + b k)

/-- Distinct syndrome vectors have a coordinate with difference one. -/
theorem parallel_coset_difference_pivot {I : Type*}
    (b c : I → ZMod 2) (hne : b ≠ c) :
    ∃ k, b k + c k = 1 := by
  classical
  have hex : ∃ k, b k ≠ c k := by
    by_contra h
    apply hne
    funext i
    by_contra hi
    exact h ⟨i, hi⟩
  obtain ⟨k, hk⟩ := hex
  have hbit : ∀ a d : ZMod 2, a ≠ d → a + d = 1 := by decide
  exact ⟨k, hbit (b k) (c k) hk⟩

/-- A parent syndrome is exactly one of the two child syndromes. No
    surjectivity assumption on any underlying syndrome map is needed. -/
theorem parallel_coset_parent_iff {I : Type*}
    (y b c : I → ZMod 2) (k : I) (hk : b k + c k = 1) :
    parallelCosetParent y b c k ↔ y = b ∨ y = c := by
  classical
  have hbit : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
  have hzero : ∀ a d : ZMod 2, a + d = 0 → a = d := by decide
  have hcancel : ∀ a d e : ZMod 2, a + d = d + e → a = e := by decide
  constructor
  · intro hp
    rcases hbit (y k + b k) with hs | hs
    · left
      funext i
      by_cases hi : i = k
      · subst i
        exact hzero (y k) (b k) hs
      · have h := hp i hi
        rw [hs, mul_zero] at h
        exact hzero (y i) (b i) h
    · right
      funext i
      by_cases hi : i = k
      · subst i
        exact hcancel (y k) (b k) (c k) (hs.trans hk.symm)
      · have h := hp i hi
        rw [hs, mul_one] at h
        exact hcancel (y i) (b i) (c i) h
  · intro hy
    rcases hy with hb | hc
    · rw [hb]
      intro i _
      have h : ∀ a d e : ZMod 2, a + a = (a + d) * (e + e) := by decide
      exact h (b i) (c i) (b k)
    · rw [hc]
      intro i _
      have h : ∀ a d e f : ZMod 2, e + f = 1 →
          d + a = (a + d) * (f + e) := by decide
      exact h (b i) (c i) (b k) (c k) hk

/-- The two child fibers are disjoint when their syndrome values differ. -/
theorem parallel_coset_children_disjoint {I : Type*}
    (y b c : I → ZMod 2) (hne : b ≠ c) :
    ¬ (y = b ∧ y = c) := by
  rintro ⟨hb, hc⟩
  exact hne (hb.symm.trans hc)

/-- Equal natural weights on the two disjoint child fibers merge to one
    copy of the same weight on their affine parent. This is an exact
    natural-number identity, not merely a parity identity. -/
theorem parallel_coset_weighted_indicator {I : Type*}
    [Fintype I] [DecidableEq I]
    (y b c : I → ZMod 2) (k : I) (hk : b k + c k = 1) (weight : ℕ) :
    (if parallelCosetParent y b c k then weight else 0) =
      (if y = b then weight else 0) + (if y = c then weight else 0) := by
  classical
  have hne : b ≠ c := by
    intro h
    have hsame : ∀ a : ZMod 2, a + a = 0 := by decide
    have hbad : (0 : ZMod 2) = 1 := by
      simpa only [h, hsame] using hk
    exact zero_ne_one hbad
  simp only [parallel_coset_parent_iff y b c k hk]
  by_cases hb : y = b
  · simp [hb, hne]
  · by_cases hc : y = c
    · simp [hc, Ne.symm hne]
    · simp [hb, hc]

/-- Pulling the identity back through any supplied syndrome map gives
    the union-of-fibers interpretation. In particular it applies to a
    supplied linear map, without requiring a linear-map library here. -/
theorem parallel_coset_syndrome_iff {X I : Type*}
    (syndrome : X → I → ZMod 2) (x : X)
    (b c : I → ZMod 2) (k : I) (hk : b k + c k = 1) :
    parallelCosetParent (syndrome x) b c k ↔
      syndrome x = b ∨ syndrome x = c :=
  parallel_coset_parent_iff (syndrome x) b c k hk

#print axioms parallel_coset_difference_pivot
#print axioms parallel_coset_parent_iff
#print axioms parallel_coset_children_disjoint
#print axioms parallel_coset_weighted_indicator
#print axioms parallel_coset_syndrome_iff

end SemiprimeDiscussion
