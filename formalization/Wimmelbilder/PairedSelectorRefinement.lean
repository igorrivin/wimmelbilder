import Wimmelbilder.FiniteIntegerDifferenceKernel
import Mathlib.Data.Finset.Prod

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An actual selector patched on paired cells preserves every old label.
Its two integer indicator boundaries agree exactly. The physical half-turn,
interval-cut acquisition and all-scale catalogue are ordinary applications. -/

/-- The original label on the two halves of each paired cell. -/
def pairedOldLabel {X I O : Type*} (cell : X → I) (half : X → Bool)
    (low high : I → O) (x : X) : O :=
  if half x then high (cell x) else low (cell x)

/-- Keep the old half-selector whenever the paired halves have different
old labels. Otherwise the supplied phase is allowed to choose freely. -/
def patchedPairSelector {X I O : Type*} [DecidableEq O]
    (cell : X → I) (half phase : X → Bool) (low high : I → O) (x : X) : Bool :=
  if low (cell x) = high (cell x) then phase x else half x

def pairedNewLabel {X I O : Type*} [DecidableEq O]
    (cell : X → I) (half phase : X → Bool) (low high : I → O) (x : X) : I × Bool :=
  (cell x, patchedPairSelector cell half phase low high x)

def pairedOldDecoder {I O : Type*} (low high : I → O) (label : I × Bool) : O :=
  if label.2 then high label.1 else low label.1

/-- Complementarity is derived for the actual piecewise patch, using
invariance of the cell and complementarity of both supplied selectors. -/
theorem patched_pair_selector_complement {X I O : Type*} [DecidableEq O]
    (tau : X → X) (cell : X → I) (half phase : X → Bool) (low high : I → O)
    (hc : ∀ x, cell (tau x) = cell x)
    (hh : ∀ x, half (tau x) = !(half x))
    (hp : ∀ x, phase (tau x) = !(phase x)) (x : X) :
    patchedPairSelector cell half phase low high (tau x) =
      !(patchedPairSelector cell half phase low high x) := by
  unfold patchedPairSelector
  rw [hc]
  split_ifs <;> simp only [hh, hp]

/-- The old label is recovered from the new label by an explicit map.
No refinement or equality of the final functions is assumed. -/
theorem patched_pair_old_label_reconstruction {X I O : Type*} [DecidableEq O]
    (cell : X → I) (half phase : X → Bool) (low high : I → O) (x : X) :
    pairedOldDecoder low high (pairedNewLabel cell half phase low high x) =
      pairedOldLabel cell half low high x := by
  unfold pairedOldDecoder pairedNewLabel pairedOldLabel patchedPairSelector
  by_cases heq : low (cell x) = high (cell x)
  · cases hp : phase x <;> cases hh : half x <;> simp [heq]
  · simp [heq]

/-- Every old function is literally the pullback of a function on the
new labels, so all old pointwise masks are preserved simultaneously. -/
theorem patched_pair_old_function_reconstruction {X I O R : Type*} [DecidableEq O]
    (cell : X → I) (half phase : X → Bool) (low high : I → O) (value : O → R) :
    (fun x => value (pairedOldDecoder low high
      (pairedNewLabel cell half phase low high x))) =
      fun x => value (pairedOldLabel cell half low high x) := by
  funext x
  rw [patched_pair_old_label_reconstruction]

theorem patched_pair_equal_new_labels_equal_old {X I O : Type*} [DecidableEq O]
    (cell : X → I) (half phase : X → Bool) (low high : I → O) (x y : X)
    (h : pairedNewLabel cell half phase low high x =
      pairedNewLabel cell half phase low high y) :
    pairedOldLabel cell half low high x = pairedOldLabel cell half low high y := by
  rw [← patched_pair_old_label_reconstruction cell half phase low high x,
    ← patched_pair_old_label_reconstruction cell half phase low high y, h]

/-- Integer indicators of the two actual selector pieces. -/
def pairedSelectorIndicator {X I : Type*} [DecidableEq I]
    (cell : X → I) (selector : X → Bool) (i : I) (b : Bool) (x : X) : ℤ :=
  if cell x = i ∧ selector x = b then 1 else 0

def pairedCellIndicator {X I : Type*} [DecidableEq I]
    (cell : X → I) (i : I) (x : X) : ℤ :=
  if cell x = i then 1 else 0

/-- On a paired cell, either selector piece plus its half-turn equals
the entire original cell, over the integers. -/
theorem paired_selector_indicator_sum {X I : Type*} [DecidableEq I]
    (tau : X → X) (cell : X → I) (selector : X → Bool)
    (hc : ∀ x, cell (tau x) = cell x)
    (hs : ∀ x, selector (tau x) = !(selector x)) (i : I) (b : Bool) (x : X) :
    pairedSelectorIndicator cell selector i b x +
      pairedSelectorIndicator cell selector i b (tau x) = pairedCellIndicator cell i x := by
  unfold pairedSelectorIndicator pairedCellIndicator
  rw [hc, hs]
  by_cases hi : cell x = i
  · cases hb : b <;> cases hv : selector x <;> simp [hi]
  · simp [hi]

/-- The actual integer two-shift boundary of either piece is the
ordinary boundary of its paired cell, independent of the selector. -/
theorem paired_selector_boundary {X I : Type*} [DecidableEq I]
    (step tau : X → X) (cell : X → I) (selector : X → Bool)
    (hc : ∀ x, cell (tau x) = cell x)
    (hs : ∀ x, selector (tau x) = !(selector x)) (i : I) (b : Bool) (x : X) :
    (pairedSelectorIndicator cell selector i b (step x) +
        pairedSelectorIndicator cell selector i b (tau (step x))) -
      (pairedSelectorIndicator cell selector i b x +
        pairedSelectorIndicator cell selector i b (tau x)) =
      integerPermutationDifference step (pairedCellIndicator cell i) x := by
  rw [paired_selector_indicator_sum tau cell selector hc hs,
    paired_selector_indicator_sum tau cell selector hc hs]
  rfl

/-- A finite pool closed under the half-turn realizes both labels over
each occupied paired cell. This is an equality of actual image sets. -/
theorem paired_selector_label_image {X I : Type*} [DecidableEq X] [DecidableEq I]
    (pool : Finset X) (tau : X → X) (cell : X → I) (selector : X → Bool)
    (hclosed : ∀ x ∈ pool, tau x ∈ pool)
    (hc : ∀ x, cell (tau x) = cell x)
    (hs : ∀ x, selector (tau x) = !(selector x)) :
    pool.image (fun x => (cell x, selector x)) =
      (pool.image cell).product (Finset.univ : Finset Bool) := by
  ext label
  constructor
  · intro h
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp h
    exact Finset.mem_product.mpr ⟨Finset.mem_image.mpr ⟨x, hx, rfl⟩,
      Finset.mem_univ _⟩
  · intro h
    obtain ⟨x, hx, hcell⟩ := Finset.mem_image.mp (Finset.mem_product.mp h).1
    by_cases hb : selector x = label.2
    · exact Finset.mem_image.mpr ⟨x, hx, Prod.ext hcell hb⟩
    · refine Finset.mem_image.mpr ⟨tau x, hclosed x hx, Prod.ext ?_ ?_⟩
      · exact (hc x).trans hcell
      · rw [hs]
        cases hv : selector x <;> cases hl : label.2 <;> simp_all

theorem paired_selector_label_count {X I : Type*} [DecidableEq X] [DecidableEq I]
    (pool : Finset X) (tau : X → X) (cell : X → I) (selector : X → Bool)
    (hclosed : ∀ x ∈ pool, tau x ∈ pool)
    (hc : ∀ x, cell (tau x) = cell x)
    (hs : ∀ x, selector (tau x) = !(selector x)) :
    (pool.image (fun x => (cell x, selector x))).card = 2 * (pool.image cell).card := by
  rw [paired_selector_label_image pool tau cell selector hclosed hc hs,
    Finset.product_eq_sprod, Finset.card_product]
  simp [Nat.mul_comm]

/-- The constructed patch has exactly two occupied new atoms per paired
cell, while the preceding reconstruction retains the old partition. -/
theorem patched_pair_label_count {X I O : Type*}
    [DecidableEq X] [DecidableEq I] [DecidableEq O]
    (pool : Finset X) (tau : X → X) (cell : X → I) (half phase : X → Bool)
    (low high : I → O) (hclosed : ∀ x ∈ pool, tau x ∈ pool)
    (hc : ∀ x, cell (tau x) = cell x)
    (hh : ∀ x, half (tau x) = !(half x))
    (hp : ∀ x, phase (tau x) = !(phase x)) :
    (pool.image (pairedNewLabel cell half phase low high)).card =
      2 * (pool.image cell).card := by
  exact paired_selector_label_count pool tau cell
    (patchedPairSelector cell half phase low high) hclosed hc
    (patched_pair_selector_complement tau cell half phase low high hc hh hp)

#print axioms patched_pair_selector_complement
#print axioms patched_pair_old_label_reconstruction
#print axioms patched_pair_old_function_reconstruction
#print axioms patched_pair_equal_new_labels_equal_old
#print axioms paired_selector_indicator_sum
#print axioms paired_selector_boundary
#print axioms paired_selector_label_image
#print axioms paired_selector_label_count
#print axioms patched_pair_label_count

end SemiprimeDiscussion
