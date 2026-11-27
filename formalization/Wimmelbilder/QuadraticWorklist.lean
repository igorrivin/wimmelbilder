import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Fintype.Card

namespace SemiprimeDiscussion

/-! Abstract linear invariants for a quadratic worklist. The low subspace
    and linear multiplication operators are supplied. Reachability adds
    one operator image of a currently low row at a time. These theorems
    do not construct echelon bases, verify Python code, or prove that a
    multiplication system acquires a small factor projection. -/

section LinearWorklist

variable {K V I : Type*} [Semiring K] [AddCommMonoid V] [Module K V]

/-- The supplied row space and its one-operator images. -/
def worklistProlong (f : I → V →ₗ[K] V) (R : Submodule K V) : Submodule K V :=
  R ⊔ ⨆ i, R.map (f i)

/-- Prolong, then retain only the supplied low-degree subspace. -/
def worklistLowStep (low : Submodule K V) (f : I → V →ₗ[K] V)
    (R : Submodule K V) : Submodule K V :=
  worklistProlong f R ⊓ low

/-- An abstract history of inserted products. Linear combinations are
    represented by submodule sum/span, independently of any pivot order. -/
inductive WorklistReach (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial : Submodule K V) : Submodule K V → Prop
  | start : WorklistReach low f initial initial
  | insert {S : Submodule K V} (prior : WorklistReach low f initial S)
      (i : I) (x : V) (hx : x ∈ S ⊓ low) :
      WorklistReach low f initial (S ⊔ Submodule.span K {f i x})

/-- No abstract insertion loses an original row. -/
theorem worklist_retains_initial (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial S : Submodule K V) (reach : WorklistReach low f initial S) :
    initial ≤ S := by
  induction reach with
  | start => exact le_rfl
  | insert prior i x hx ih => exact ih.trans le_sup_left

/-- Reachability is contained in every row space closed under the exact
    inference rule: apply an operator only to a currently low row.
    This identifies the derivation system without using a degree-drop
    multiplication rule for higher-degree rows. -/
theorem worklist_le_closed (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial S U : Submodule K V) (reach : WorklistReach low f initial S)
    (contains : initial ≤ U) (closed : ∀ i, (U ⊓ low).map (f i) ≤ U) :
    S ≤ U := by
  induction reach with
  | start => exact contains
  | @insert S prior i x hx ih =>
    refine sup_le ih ?_
    rw [Submodule.span_le]
    intro y hy
    have hyx : y = f i x := Set.mem_singleton_iff.mp hy
    subst y
    exact closed i ⟨x, ⟨ih hx.1, hx.2⟩, rfl⟩

/-- Compare the entire persistent high-degree space with the prolongation
    of ANY stable low space containing the input. This is the invariant
    needed for minimality; merely comparing high rows to the low space
    itself would be incorrect. -/
theorem worklist_stable_envelope (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial S U : Submodule K V) (reach : WorklistReach low f initial S)
    (contains : initial ≤ U) (stable : worklistLowStep low f U = U) :
    S ≤ worklistProlong f U := by
  induction reach with
  | start => exact contains.trans le_sup_left
  | @insert S prior i x hx ih =>
    have hxU : x ∈ U := by
      have hxStep : x ∈ worklistLowStep low f U := ⟨ih hx.1, hx.2⟩
      simpa only [stable] using hxStep
    have hfx : f i x ∈ worklistProlong f U := by
      have hle : U.map (f i) ≤ worklistProlong f U :=
        (le_iSup (fun j => U.map (f j)) i).trans le_sup_right
      exact hle ⟨x, hxU, rfl⟩
    refine sup_le ih ?_
    rw [Submodule.span_le]
    intro y hy
    have hyx : y = f i x := Set.mem_singleton_iff.mp hy
    subst y
    exact hfx

/-- Every reached low row lies in every stable low extension of the input. -/
theorem worklist_low_le_stable (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial S U : Submodule K V) (reach : WorklistReach low f initial S)
    (contains : initial ≤ U) (stable : worklistLowStep low f U = U) :
    S ⊓ low ≤ U := by
  intro x hx
  have h : x ∈ worklistLowStep low f U :=
    ⟨worklist_stable_envelope low f initial S U reach contains stable hx.1, hx.2⟩
  simpa only [stable] using h

/-- At a terminal state, all operator images of low rows have already
    entered the persistent space. The resulting low space is stable. -/
theorem worklist_terminal_fixed (low S : Submodule K V)
    (f : I → V →ₗ[K] V)
    (done : ∀ i, (S ⊓ low).map (f i) ≤ S) :
    worklistLowStep low f (S ⊓ low) = S ⊓ low := by
  apply le_antisymm
  · refine le_inf ?_ inf_le_right
    exact inf_le_left.trans (sup_le inf_le_left (iSup_le done))
  · exact le_inf le_sup_left inf_le_right

/-- A reached terminal state is the least stable low extension of the
    supplied initial space. The terminal premise is supplied by the
    separate once-per-low-basis-row queue argument. -/
theorem worklist_terminal_least (low : Submodule K V) (f : I → V →ₗ[K] V)
    (initial S : Submodule K V) (input_low : initial ≤ low)
    (reach : WorklistReach low f initial S)
    (done : ∀ i, (S ⊓ low).map (f i) ≤ S) :
    initial ≤ S ⊓ low ∧ worklistLowStep low f (S ⊓ low) = S ⊓ low ∧
      ∀ U, initial ≤ U → worklistLowStep low f U = U → S ⊓ low ≤ U := by
  refine ⟨le_inf (worklist_retains_initial low f initial S reach) input_low,
    worklist_terminal_fixed low S f done, ?_⟩
  intro U hi hs
  exact worklist_low_le_stable low f initial S U reach hi hs

end LinearWorklist

/-- Distinct queued pivot labels in a finite low-column set bound the
    number of queued rows. The echelon argument establishes injectivity
    separately; no row-reduction implementation is assumed here. -/
theorem worklist_queue_card_bound {Q P : Type*} [Fintype Q] [Fintype P]
    (pivot : Q → P) (distinct : Function.Injective pivot) :
    Fintype.card Q ≤ Fintype.card P :=
  Fintype.card_le_of_injective pivot distinct

#print axioms worklist_retains_initial
#print axioms worklist_le_closed
#print axioms worklist_stable_envelope
#print axioms worklist_low_le_stable
#print axioms worklist_terminal_fixed
#print axioms worklist_terminal_least
#print axioms worklist_queue_card_bound

end SemiprimeDiscussion
