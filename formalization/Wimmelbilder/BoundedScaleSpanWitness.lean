import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Select actual labelled rows in a fixed finite coordinate space.
The proof eliminates coordinates directly and needs no finite-dimensional
dimension or basis-extraction library. Scale selection is the image of the
selected row labels, so it preserves the entire added-row span. -/

def zeroHeadLinear {R : Type*} [Field R] (d : ℕ) :
    (Fin d → R) →ₗ[R] (Fin (d + 1) → R) where
  toFun x := Fin.cases 0 x
  map_add' x y := by
    funext j
    refine Fin.cases ?_ (fun i => ?_) j <;> simp
  map_smul' c x := by
    funext j
    refine Fin.cases ?_ (fun i => ?_) j <;> simp

theorem zero_head_tail {R : Type*} [Field R] {d : ℕ}
    (x : Fin (d + 1) → R) (hx : x 0 = 0) :
    zeroHeadLinear d (fun i => x i.succ) = x := by
  funext j
  refine Fin.cases ?_ (fun i => ?_) j
  · exact hx.symm
  · rfl

/-- A finite labelled row family in `d` actual coordinates has a spanning
subfamily of at most `d` original labels. Zero rows and repeated rows need
no special assumptions. This is proved by actual coordinate elimination. -/
theorem finite_coordinate_spanning_subset
    {R I : Type*} [Field R] [DecidableEq I]
    (d : ℕ) (pool : Finset I) (row : I → Fin d → R) :
    ∃ selected : Finset I, selected ⊆ pool ∧ selected.card ≤ d ∧
      ∀ i ∈ pool,
        row i ∈ Submodule.span R (row '' (selected : Set I)) := by
  induction d with
  | zero =>
      refine ⟨∅, Finset.empty_subset _, by simp, ?_⟩
      intro i hi
      have hz : row i = 0 := by funext j; exact Fin.elim0 j
      rw [hz]
      exact Submodule.zero_mem _
  | succ d ih =>
      by_cases hall : ∀ i ∈ pool, row i 0 = 0
      · obtain ⟨s, hs, hcard, hspan⟩ := ih (fun i j => row i j.succ)
        refine ⟨s, hs, hcard.trans (Nat.le_succ d), ?_⟩
        let L := Submodule.span R (row '' (s : Set I))
        have hle : Submodule.span R
            ((fun i j => row i j.succ) '' (s : Set I)) ≤
            L.comap (zeroHeadLinear d) := by
          apply Submodule.span_le.mpr
          rintro x ⟨i, hi, rfl⟩
          change zeroHeadLinear d (fun j => row i j.succ) ∈ L
          rw [zero_head_tail _ (hall i (hs hi))]
          exact Submodule.subset_span ⟨i, hi, rfl⟩
        intro i hi
        have h := hle (hspan i hi)
        change zeroHeadLinear d (fun j => row i j.succ) ∈ L at h
        rwa [zero_head_tail _ (hall i hi)] at h
      · push Not at hall
        obtain ⟨p, hp, hhead⟩ := hall
        let eliminated : I → Fin (d + 1) → R :=
          fun i => row i - (row i 0 / row p 0) • row p
        have hezero (i : I) : eliminated i 0 = 0 := by
          simp [eliminated, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
            div_mul_cancel₀ _ hhead]
        obtain ⟨s, hs, hcard, hspan⟩ :=
          ih (fun i j => eliminated i j.succ)
        refine ⟨insert p s, Finset.insert_subset hp hs,
          (Finset.card_insert_le p s).trans (Nat.add_le_add_right hcard 1), ?_⟩
        let L := Submodule.span R (row '' ((insert p s : Finset I) : Set I))
        have hpL : row p ∈ L :=
          Submodule.subset_span ⟨p, Finset.mem_insert_self _ _, rfl⟩
        have heL (i : I) (hi : i ∈ s) : eliminated i ∈ L := by
          apply Submodule.sub_mem
          · exact Submodule.subset_span ⟨i, Finset.mem_insert_of_mem hi, rfl⟩
          · exact Submodule.smul_mem L _ hpL
        have hle : Submodule.span R
            ((fun i j => eliminated i j.succ) '' (s : Set I)) ≤
            L.comap (zeroHeadLinear d) := by
          apply Submodule.span_le.mpr
          rintro x ⟨i, hi, rfl⟩
          change zeroHeadLinear d (fun j => eliminated i j.succ) ∈ L
          rw [zero_head_tail _ (hezero i)]
          exact heL i hi
        intro i hi
        have he : eliminated i ∈ L := by
          have h := hle (hspan i hi)
          change zeroHeadLinear d (fun j => eliminated i j.succ) ∈ L at h
          rwa [zero_head_tail _ (hezero i)] at h
        have hsum := Submodule.add_mem L he
          (Submodule.smul_mem L (row i 0 / row p 0) hpL)
        change row i ∈ L
        simpa only [eliminated, sub_add_cancel] using hsum

/-- The selected original labels preserve the entire row span, not merely
one target. -/
theorem finite_coordinate_span_equal_subset
    {R I : Type*} [Field R] [DecidableEq I]
    (d : ℕ) (pool : Finset I) (row : I → Fin d → R) :
    ∃ selected : Finset I, selected ⊆ pool ∧ selected.card ≤ d ∧
      Submodule.span R (row '' (selected : Set I)) =
        Submodule.span R (row '' (pool : Set I)) := by
  obtain ⟨s, hs, hc, hspan⟩ := finite_coordinate_spanning_subset d pool row
  refine ⟨s, hs, hc, le_antisymm ?_ ?_⟩
  · apply Submodule.span_mono
    rintro x ⟨i, hi, rfl⟩
    exact ⟨i, hs hi, rfl⟩
  · apply Submodule.span_le.mpr
    rintro x ⟨i, hi, rfl⟩
    exact hspan i hi

/-- Take the image of the selected row labels under the actual supplying
scale map. Keeping every original row at those scales preserves the full
span, while the number of scales is at most the coordinate count. -/
theorem bounded_scale_span_witness
    {R I C : Type*} [Field R] [DecidableEq I] [DecidableEq C]
    (d : ℕ) (pool : Finset I) (row : I → Fin d → R) (scale : I → C) :
    ∃ scales : Finset C, scales ⊆ pool.image scale ∧ scales.card ≤ d ∧
      Submodule.span R
          (row '' ((pool.filter (fun i => scale i ∈ scales)) : Set I)) =
        Submodule.span R (row '' (pool : Set I)) := by
  obtain ⟨s, hs, hc, heq⟩ := finite_coordinate_span_equal_subset d pool row
  refine ⟨s.image scale, Finset.image_subset_image hs,
    (Finset.card_image_le).trans hc, le_antisymm ?_ ?_⟩
  · apply Submodule.span_mono
    rintro x ⟨i, hi, rfl⟩
    exact ⟨i, (Finset.mem_filter.mp hi).1, rfl⟩
  · rw [← heq]
    apply Submodule.span_mono
    rintro x ⟨i, hi, rfl⟩
    exact ⟨i, Finset.mem_filter.mpr ⟨hs hi, Finset.mem_image_of_mem scale hi⟩, rfl⟩

/-- An arbitrary fixed baseline may be retained. The same bounded scale
set preserves its sum with the entire added-row span exactly. -/
theorem bounded_scale_span_with_baseline
    {R I C : Type*} [Field R] [DecidableEq I] [DecidableEq C]
    (d : ℕ) (pool : Finset I) (row : I → Fin d → R) (scale : I → C)
    (baseline : Submodule R (Fin d → R)) :
    ∃ scales : Finset C, scales ⊆ pool.image scale ∧ scales.card ≤ d ∧
      baseline ⊔ Submodule.span R
          (row '' ((pool.filter (fun i => scale i ∈ scales)) : Set I)) =
        baseline ⊔ Submodule.span R (row '' (pool : Set I)) := by
  obtain ⟨s, hs, hc, heq⟩ := bounded_scale_span_witness d pool row scale
  exact ⟨s, hs, hc, congrArg (fun L => baseline ⊔ L) heq⟩

/-- Membership in the full known-row span is equivalent to membership
after restricting to at most `d` supplying scales. The reverse direction
uses actual row inclusion; the forward direction uses the extracted rows. -/
theorem target_readout_iff_bounded_scales
    {R I C : Type*} [Field R] [DecidableEq I] [DecidableEq C]
    (d : ℕ) (pool : Finset I) (row : I → Fin d → R) (scale : I → C)
    (baseline : Submodule R (Fin d → R)) (target : Fin d → R) :
    target ∈ baseline ⊔ Submodule.span R (row '' (pool : Set I)) ↔
      ∃ scales : Finset C, scales ⊆ pool.image scale ∧ scales.card ≤ d ∧
        target ∈ baseline ⊔ Submodule.span R
          (row '' ((pool.filter (fun i => scale i ∈ scales)) : Set I)) := by
  constructor
  · intro ht
    obtain ⟨s, hs, hc, heq⟩ :=
      bounded_scale_span_with_baseline d pool row scale baseline
    exact ⟨s, hs, hc, heq.symm ▸ ht⟩
  · rintro ⟨s, hs, hc, ht⟩
    apply (sup_le_sup_left ?_ baseline) ht
    apply Submodule.span_mono
    rintro x ⟨i, hi, rfl⟩
    exact ⟨i, (Finset.mem_filter.mp hi).1, rfl⟩

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.finite_coordinate_spanning_subset
#print axioms SemiprimeDiscussion.finite_coordinate_span_equal_subset
#print axioms SemiprimeDiscussion.bounded_scale_span_witness
#print axioms SemiprimeDiscussion.bounded_scale_span_with_baseline
#print axioms SemiprimeDiscussion.target_readout_iff_bounded_scales
