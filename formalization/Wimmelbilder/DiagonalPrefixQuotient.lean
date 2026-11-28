import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A source-cell split duplicates one coefficient. The actual linear map
is injective, and a finite generator-wise row identity preserves every
available relation. The receiving module may be a quotient by certified
zero rows. Arithmetic range certificates, coordinate acquisition and rank
computation remain ordinary. -/

section Refinement

variable {R I V : Type*} [CommRing R] [Fintype I] [DecidableEq I]
  [AddCommGroup V] [Module R V]

def prefixCoefficientRefinement (focus : I) :
    (I → R) →ₗ[R] (Sum I Unit → R) where
  toFun := fun x j => Sum.elim x (fun _ => x focus) j
  map_add' := by
    intro x y
    funext j
    cases j <;> rfl
  map_smul' := by
    intro a x
    funext j
    cases j <;> rfl

omit [Fintype I] [DecidableEq I] in
theorem prefix_refinement_left_inverse (focus : I) :
    Function.LeftInverse (fun y : Sum I Unit → R => fun i => y (Sum.inl i))
      (prefixCoefficientRefinement focus) := by
  intro x
  rfl

omit [Fintype I] [DecidableEq I] in
theorem prefix_refinement_injective (focus : I) :
    Function.Injective (prefixCoefficientRefinement (R := R) focus) :=
  (prefix_refinement_left_inverse focus).injective

omit [Fintype I] in
private theorem prefix_scalar_sum (a : R) (f : I → V) (s : Finset I) :
    a • (∑ i ∈ s, f i) = ∑ i ∈ s, a • f i := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih => simp only [Finset.sum_insert hi, smul_add, ih]

def prefixRowCombination (rows : I → V) : (I → R) →ₗ[R] V where
  toFun := fun x => ∑ i, x i • rows i
  map_add' := by
    intro x y
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' := by
    intro a x
    change (∑ i, (a * x i) • rows i) = a • (∑ i, x i • rows i)
    simp_rw [mul_smul]
    exact (prefix_scalar_sum a (fun i => x i • rows i) Finset.univ).symm

def prefixSplitRowCombination (left : I → V) (extra : V) :
    (Sum I Unit → R) →ₗ[R] V where
  toFun := fun x => (∑ i, x (Sum.inl i) • left i) + x (Sum.inr ()) • extra
  map_add' := by
    intro x y
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
    ac_rfl
  map_smul' := by
    intro a x
    change (∑ i, (a * x (Sum.inl i)) • left i) + (a * x (Sum.inr ())) • extra =
      a • ((∑ i, x (Sum.inl i) • left i) + x (Sum.inr ()) • extra)
    simp_rw [mul_smul, smul_add]
    rw [prefix_scalar_sum]

/-- The old selected row is the sum of its two children; every other row
is unchanged. This actual finite-sum identity also applies to their images
in a supplied quotient by zero rows. -/
theorem prefix_refinement_preserves_value
    (focus : I) (old left : I → V) (extra : V)
    (hRows : ∀ i, old i = left i + if i = focus then extra else 0)
    (x : I → R) :
    prefixSplitRowCombination left extra (prefixCoefficientRefinement focus x) =
      prefixRowCombination old x := by
  change (∑ i, x i • left i) + x focus • extra = ∑ i, x i • old i
  simp_rw [hRows, smul_add]
  rw [Finset.sum_add_distrib]
  congr 1
  simp only [smul_ite, smul_zero]
  symm
  rw [Finset.sum_eq_single focus]
  · simp
  · intro i _ hi
    simp [hi]
  · simp

/-- Preserving actual row values preserves membership in any supplied
available-row submodule, including a readable block plus known rows. -/
theorem prefix_refinement_preserves_relation
    (focus : I) (old left : I → V) (extra : V)
    (hRows : ∀ i, old i = left i + if i = focus then extra else 0)
    (available : Submodule R V) (x : I → R)
    (hx : prefixRowCombination old x ∈ available) :
    prefixSplitRowCombination left extra (prefixCoefficientRefinement focus x) ∈
      available := by
  rw [prefix_refinement_preserves_value focus old left extra hRows]
  exact hx

/-- The whole old coefficient-relation space maps into the new one.
Injectivity of the same refinement map is proved above, not assumed. -/
theorem prefix_refinement_relation_space
    (focus : I) (old left : I → V) (extra : V)
    (hRows : ∀ i, old i = left i + if i = focus then extra else 0)
    (available : Submodule R V) :
    Submodule.map (prefixCoefficientRefinement focus)
        (Submodule.comap (prefixRowCombination old) available) ≤
      Submodule.comap (prefixSplitRowCombination left extra) available := by
  rintro y ⟨x, hx, rfl⟩
  exact prefix_refinement_preserves_relation focus old left extra hRows available x hx

end Refinement

/-- The finite-dimensional consequence uses supplied actual ranks; rank
identification and its acquisition are not hidden in this Nat inequality. -/
theorem prefix_split_defect_bound (t rankOld rankNew : ℕ)
    (hOld : rankOld ≤ t) (hRank : rankOld ≤ rankNew) :
    t + 1 - rankNew ≤ (t - rankOld) + 1 := by
  omega

/-- Charge actual nonnegative gains against injections and retain the
terminal defect. No bound on failed proposal work follows from this alone. -/
theorem prefix_defect_trace_budget (defect injection gain : ℕ → ℕ) (steps : ℕ)
    (hStep : ∀ i < steps, defect (i + 1) + gain i ≤ defect i + injection i) :
    (∑ i ∈ Finset.range steps, gain i) + defect steps ≤
      defect 0 + ∑ i ∈ Finset.range steps, injection i := by
  induction steps with
  | zero => simp
  | succ steps ih =>
    have hPrior := ih (fun i hi => hStep i (by omega))
    have hLast := hStep steps (by omega)
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    omega

theorem prefix_defect_total_gain_bound
    (defect injection gain : ℕ → ℕ) (steps initial cuts : ℕ)
    (hStep : ∀ i < steps, defect (i + 1) + gain i ≤ defect i + injection i)
    (hInitial : defect 0 ≤ initial)
    (hCuts : (∑ i ∈ Finset.range steps, injection i) ≤ cuts) :
    (∑ i ∈ Finset.range steps, gain i) + defect steps ≤ initial + cuts := by
  have hTrace := prefix_defect_trace_budget defect injection gain steps hStep
  omega

#print axioms prefix_refinement_left_inverse
#print axioms prefix_refinement_injective
#print axioms prefix_refinement_preserves_value
#print axioms prefix_refinement_preserves_relation
#print axioms prefix_refinement_relation_space
#print axioms prefix_split_defect_bound
#print axioms prefix_defect_trace_budget
#print axioms prefix_defect_total_gain_bound

end SemiprimeDiscussion
