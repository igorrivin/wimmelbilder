import Wimmelbilder.SparseMomentAffineReadout

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A verified affine contradiction with exactly one unvalidated count-one
row proves the original value of that row is zero. The actual finite
combination is checked, not merely its final scalar consequence. -/

def hypothesisRowCombination {J V : Type*}
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P : V → ZMod 2) (alpha : ZMod 2) : AffineCoefficientRow V (ZMod 2) :=
  alpha • (P, 1) + ∑ j ∈ pool, weights j • (rows j, rhs j)

/-- The same actual certificate weights act on coefficients and claimed
values. The distinguished hypothesis has claimed value one. -/
theorem hypothesis_combination_coordinates {J V : Type*}
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P : V → ZMod 2) (alpha : ZMod 2) :
    (∀ v, (hypothesisRowCombination pool rows rhs weights P alpha).1 v =
      alpha * P v + ∑ j ∈ pool, weights j * rows j v) ∧
    (hypothesisRowCombination pool rows rhs weights P alpha).2 =
      alpha + ∑ j ∈ pool, weights j * rhs j := by
  classical
  have hs : (∀ v, (∑ j ∈ pool, weights j • (rows j, rhs j)).1 v =
      ∑ j ∈ pool, weights j * rows j v) ∧
      (∑ j ∈ pool, weights j • (rows j, rhs j)).2 =
        ∑ j ∈ pool, weights j * rhs j := by
    induction pool using Finset.induction_on with
    | empty => simp
    | @insert j pool hj ih =>
        constructor
        · intro v
          rw [Finset.sum_insert hj, Finset.sum_insert hj]
          change weights j * rows j v + _ = _
          rw [ih.1 v]
        · rw [Finset.sum_insert hj, Finset.sum_insert hj]
          change weights j * rhs j + _ = _
          rw [ih.2]
  constructor
  · intro v
    change alpha * P v + _ = _
    rw [hs.1 v]
  · change alpha * 1 + _ = _
    rw [hs.2, mul_one]

/-- A zero coefficient vector and claimed RHS one are an actual affine
contradiction row, obtained from the displayed finite weighted inputs. -/
theorem hypothesis_combination_contradiction_row {J V : Type*}
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P : V → ZMod 2) (alpha : ZMod 2)
    (hcoeff : ∀ v, alpha * P v + ∑ j ∈ pool, weights j * rows j v = 0)
    (hclaimed : alpha + ∑ j ∈ pool, weights j * rhs j = 1) :
    hypothesisRowCombination pool rows rhs weights P alpha = (0, 1) := by
  obtain ⟨hleft, hright⟩ := hypothesis_combination_coordinates pool rows rhs weights P alpha
  apply Prod.ext
  · funext v
    exact (hleft v).trans (hcoeff v)
  · exact hright.trans hclaimed

/-- All independently valid source rows disappear under the actual
solution's residual, leaving just the distinguished hypothesis residual. -/
theorem hypothesis_combination_actual_residual {J V : Type*} [Fintype V]
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P x : V → ZMod 2) (alpha : ZMod 2)
    (hvalid : ∀ j ∈ pool, oneHotPairing (rows j) x = rhs j) :
    affineResidual x (hypothesisRowCombination pool rows rhs weights P alpha) =
      alpha * (oneHotPairing P x - 1) := by
  have hzero : ∀ j ∈ pool, affineResidual x (rows j, rhs j) = 0 := by
    intro j hj
    change oneHotPairing (rows j) x - rhs j = 0
    rw [hvalid j hj, sub_self]
  simp only [hypothesisRowCombination, map_add, map_sum, map_smul, smul_eq_mul]
  have hs : (∑ j ∈ pool, weights j * affineResidual x (rows j, rhs j)) = 0 := by
    apply Finset.sum_eq_zero
    intro j hj
    rw [hzero j hj, mul_zero]
  rw [hs, add_zero]
  rfl

/-- A verified contradiction must use the count-one hypothesis with
coefficient one, and proves its true original value is zero. No premise
that the claimed hypothesis is itself valid is made. -/
theorem sole_hypothesis_refutation_readout {J V : Type*} [Fintype V]
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P x : V → ZMod 2) (alpha : ZMod 2)
    (hvalid : ∀ j ∈ pool, oneHotPairing (rows j) x = rhs j)
    (hcoeff : ∀ v, alpha * P v + ∑ j ∈ pool, weights j * rows j v = 0)
    (hclaimed : alpha + ∑ j ∈ pool, weights j * rhs j = 1) :
    alpha = 1 ∧ oneHotPairing P x = 0 := by
  have hres := hypothesis_combination_actual_residual pool rows rhs weights P x alpha hvalid
  rw [hypothesis_combination_contradiction_row pool rows rhs weights P alpha hcoeff hclaimed] at hres
  have hscalar : alpha * (oneHotPairing P x - 1) = -1 := by
    simpa [affineResidual] using hres.symm
  have hbits : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
  rcases hbits alpha with ha | ha
  · rw [ha, zero_mul] at hscalar
    exact (neg_ne_zero.mpr (one_ne_zero : (1 : ZMod 2) ≠ 0) hscalar.symm).elim
  · refine ⟨ha, ?_⟩
    rw [ha, one_mul] at hscalar
    have hadd := congrArg (fun z : ZMod 2 => z + 1) hscalar
    simpa only [sub_add_cancel, neg_add_cancel] using hadd

/-- For an actual unique event, the derived zero class indicator excludes
its point. Unique-event arithmetic is an explicit hypothesis here. -/
theorem unique_event_class_refutation {J V : Type*} [Fintype V] [DecidableEq V]
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (event inClass : V → Prop) [DecidablePred event] [DecidablePred inClass]
    (point : V) (hunique : ∀ v, event v ↔ v = point) (alpha : ZMod 2)
    (hvalid : ∀ j ∈ pool, oneHotPairing (rows j)
      (fun v => if event v then 1 else 0) = rhs j)
    (hcoeff : ∀ v, alpha * (if inClass v then 1 else 0) +
      ∑ j ∈ pool, weights j * rows j v = 0)
    (hclaimed : alpha + ∑ j ∈ pool, weights j * rhs j = 1) :
    ¬ inClass point := by
  have hx : (fun v => if event v then (1 : ZMod 2) else 0) = oneHotVector point := by
    funext v
    simp only [hunique, oneHotVector]
  have hread := (sole_hypothesis_refutation_readout pool rows rhs weights
    (fun v => if inClass v then 1 else 0)
    (fun v => if event v then 1 else 0) alpha hvalid hcoeff hclaimed).2
  rw [hx, onehot_pairing_unit] at hread
  intro hin
  simp [hin] at hread

/-- The class contains no actual event, rather than merely an even number
of them, because the actual event has a unique point. -/
theorem unique_event_class_refutation_empty {J V : Type*} [Fintype V] [DecidableEq V]
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (event inClass : V → Prop) [DecidablePred event] [DecidablePred inClass]
    (point : V) (hunique : ∀ v, event v ↔ v = point) (alpha : ZMod 2)
    (hvalid : ∀ j ∈ pool, oneHotPairing (rows j)
      (fun v => if event v then 1 else 0) = rhs j)
    (hcoeff : ∀ v, alpha * (if inClass v then 1 else 0) +
      ∑ j ∈ pool, weights j * rows j v = 0)
    (hclaimed : alpha + ∑ j ∈ pool, weights j * rhs j = 1) :
    Finset.univ.filter (fun v => event v ∧ inClass v) = ∅ := by
  have hnot := unique_event_class_refutation pool rows rhs weights event inClass point
    hunique alpha hvalid hcoeff hclaimed
  ext v
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
  rintro ⟨hev, hcl⟩
  have hv := (hunique v).1 hev
  exact hnot (hv ▸ hcl)

/-- The coefficient assignment need not itself be one-hot: an explicit
query interpretation into a separate unique-event domain is sufficient. -/
theorem refuted_query_unique_event_empty
    {J V X : Type*} [Fintype V] [Fintype X] [DecidableEq X]
    (pool : Finset J) (rows : J → V → ZMod 2) (rhs weights : J → ZMod 2)
    (P x : V → ZMod 2) (alpha : ZMod 2)
    (hvalid : ∀ j ∈ pool, oneHotPairing (rows j) x = rhs j)
    (hcoeff : ∀ v, alpha * P v + ∑ j ∈ pool, weights j * rows j v = 0)
    (hclaimed : alpha + ∑ j ∈ pool, weights j * rhs j = 1)
    (event inClass : X → Prop) [DecidablePred event] [DecidablePred inClass]
    (point : X) (hunique : ∀ u, event u ↔ u = point)
    (hquery : oneHotPairing P x = oneHotPairing
      (fun u => if inClass u then 1 else 0) (fun u => if event u then 1 else 0)) :
    Finset.univ.filter (fun u => event u ∧ inClass u) = ∅ := by
  have hread := (sole_hypothesis_refutation_readout pool rows rhs weights
    P x alpha hvalid hcoeff hclaimed).2
  rw [hquery] at hread
  have hx : (fun u => if event u then (1 : ZMod 2) else 0) = oneHotVector point := by
    funext u
    simp only [hunique, oneHotVector]
  rw [hx, onehot_pairing_unit] at hread
  have hnot : ¬ inClass point := by
    intro hin
    simp [hin] at hread
  ext u
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
  rintro ⟨hev, hcl⟩
  exact hnot ((hunique u).1 hev ▸ hcl)

#print axioms hypothesis_combination_coordinates
#print axioms hypothesis_combination_contradiction_row
#print axioms hypothesis_combination_actual_residual
#print axioms sole_hypothesis_refutation_readout
#print axioms unique_event_class_refutation
#print axioms unique_event_class_refutation_empty
#print axioms refuted_query_unique_event_empty

end SemiprimeDiscussion
