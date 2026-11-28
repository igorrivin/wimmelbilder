import Wimmelbilder.ComponentFixedAlignment
import Wimmelbilder.QuadraticSpanPooling
import Mathlib.Algebra.BigOperators.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual component buckets test every aligned diagonal/polar row.
The completeness proof expands arbitrary component coefficients in their
point basis and uses actual bilinearity. No acquired matrix, cycle basis,
bucket identity, or successful search is assumed. -/

def componentUnit {C : Type*} [DecidableEq C] (c : C) : C → ZMod 2 :=
  fun d => if d = c then 1 else 0

/-- Every component coefficient function is acquired algebraically from
the actual finite point basis; this is not a spanning-set premise. -/
theorem component_units_span
    {C : Type*} [Fintype C] [DecidableEq C] :
    Submodule.span (ZMod 2) (Set.range (componentUnit (C := C))) = ⊤ := by
  apply le_antisymm le_top
  intro w _
  have hw : w = ∑ c : C, w c • componentUnit c := by
    funext d
    simp [componentUnit, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  rw [hw]
  apply Submodule.sum_mem
  intro c _
  exact Submodule.smul_mem _ (w c) (Submodule.subset_span ⟨c, rfl⟩)

/-- Actual bilinear coefficient rows formed from source/target labels. -/
def componentRowBilinear {I C : Type*} (left right : I → C) :
    (C → ZMod 2) →ₗ[ZMod 2] (C → ZMod 2) →ₗ[ZMod 2] (I → I → ZMod 2) where
  toFun a := {
    toFun := fun b => outerCoefficientRow (componentMask left a) (componentMask right b)
    map_add' b c := by
      funext i j
      simp [outerCoefficientRow, componentMask, mul_add]
    map_smul' c b := by
      funext i j
      simp [outerCoefficientRow, componentMask, smul_eq_mul, mul_left_comm]
  }
  map_add' a b := by
    ext c i j
    simp [outerCoefficientRow, componentMask, add_mul]
  map_smul' c a := by
    ext b i j
    simp [outerCoefficientRow, componentMask, smul_eq_mul, mul_assoc]

/-- Ordered component buckets. Each dual edge contributes at its two
actual cross-label pairs. Unordered off-diagonal buckets add transposes. -/
def componentBucket {I C E : Type*} [Fintype E] [DecidableEq C]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2)
    (c d : C) : ZMod 2 :=
  ∑ e : E, dual e *
    ((if left (src e) = c then 1 else 0) * (if right (dst e) = d then 1 else 0) +
     (if left (dst e) = c then 1 else 0) * (if right (src e) = d then 1 else 0))

/-- A diagonal bucket is exactly the dual pairing with that component's
aligned diagonal, including the diagonal case once rather than twice. -/
theorem component_bucket_diagonal_pairing
    {I C E : Type*} [Fintype E] [DecidableEq C]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2) (c : C) :
    alternatingEdgePairing src dst dual
      (componentAlignmentDiagonal left right (componentUnit c)) =
        componentBucket left right src dst dual c c := rfl

/-- Off-diagonal unordered buckets are sums of the two ordered buckets;
their pairing is the actual aligned polar. -/
theorem component_bucket_polar_pairing
    {I C E : Type*} [Fintype E] [DecidableEq C]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2) (c d : C) :
    alternatingEdgePairing src dst dual
      (componentAlignmentPolar left right (componentUnit c) (componentUnit d)) =
        componentBucket left right src dst dual c d +
          componentBucket left right src dst dual d c := by
  unfold componentAlignmentPolar
  rw [map_add]
  rfl

/-- Vanishing of all diagonal and unordered off-diagonal buckets is
equivalent to annihilation of the entire scale's alignment row span. -/
theorem component_buckets_zero_iff_alignment_annihilated
    {I C E : Type*} [Fintype C] [DecidableEq C] [Fintype E]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2) :
    ((∀ c, componentBucket left right src dst dual c c = 0) ∧
      (∀ c d, componentBucket left right src dst dual c d +
        componentBucket left right src dst dual d c = 0)) ↔
    (∀ Q ∈ Submodule.span (ZMod 2) (componentAlignmentRows left right),
      alternatingEdgePairing src dst dual Q = 0) := by
  constructor
  · rintro ⟨hdiag, hpolar⟩
    let B := componentRowBilinear left right
    let L := LinearMap.ker (alternatingEdgePairing src dst dual)
    have hunit_diag : ∀ f ∈ Set.range (componentUnit (C := C)), B f f ∈ L := by
      rintro f ⟨c, rfl⟩
      change alternatingEdgePairing src dst dual
        (componentAlignmentDiagonal left right (componentUnit c)) = 0
      rw [component_bucket_diagonal_pairing]
      exact hdiag c
    have hunit_polar : ∀ f ∈ Set.range (componentUnit (C := C)),
        ∀ g ∈ Set.range (componentUnit (C := C)), B f g + B g f ∈ L := by
      rintro f ⟨c, rfl⟩ g ⟨d, rfl⟩
      change alternatingEdgePairing src dst dual
        (componentAlignmentPolar left right (componentUnit c) (componentUnit d)) = 0
      rw [component_bucket_polar_pairing]
      exact hpolar c d
    have all_mem (f : C → ZMod 2) :
        f ∈ Submodule.span (ZMod 2) (Set.range (componentUnit (C := C))) := by
      rw [component_units_span]
      trivial
    have hdiag_all (f : C → ZMod 2) : B f f ∈ L :=
      quadratic_diag_mem_span B _ L hunit_diag hunit_polar f (all_mem f)
    have hpolar_all (f g : C → ZMod 2) : B f g + B g f ∈ L :=
      quadratic_polar_mem_span B _ L hunit_polar f g (all_mem f) (all_mem g)
    intro Q hQ
    change Q ∈ L
    apply (Submodule.span_le.mpr ?_) hQ
    rintro Q (⟨f, rfl⟩ | ⟨f, g, rfl⟩)
    · exact hdiag_all f
    · exact hpolar_all f g
  · intro hall
    constructor
    · intro c
      rw [← component_bucket_diagonal_pairing]
      exact hall _ (Submodule.subset_span (Or.inl ⟨componentUnit c, rfl⟩))
    · intro c d
      rw [← component_bucket_polar_pairing]
      exact hall _ (Submodule.subset_span (Or.inr ⟨componentUnit c, componentUnit d, rfl⟩))

/-- A nonzero bucket selects an actual generator outside any acquired
submodule annihilated by the supplied dual. This is strict row progress,
not merely a new labelled row or a claimed numerical rank. -/
theorem component_bucket_hit_outside_acquired_span
    {I C E : Type*} [DecidableEq C] [Fintype E]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2)
    (A : Submodule (ZMod 2) (I → I → ZMod 2))
    (hA : ∀ Q ∈ A, alternatingEdgePairing src dst dual Q = 0)
    (hhit : (∃ c, componentBucket left right src dst dual c c ≠ 0) ∨
      (∃ c d, componentBucket left right src dst dual c d +
        componentBucket left right src dst dual d c ≠ 0)) :
    ∃ Q ∈ componentAlignmentRows left right, Q ∉ A := by
  rcases hhit with ⟨c, hc⟩ | ⟨c, d, hcd⟩
  · refine ⟨componentAlignmentDiagonal left right (componentUnit c),
      Or.inl ⟨componentUnit c, rfl⟩, ?_⟩
    intro hmem
    have hz := hA _ hmem
    rw [component_bucket_diagonal_pairing] at hz
    exact hc hz
  · refine ⟨componentAlignmentPolar left right (componentUnit c) (componentUnit d),
      Or.inr ⟨componentUnit c, componentUnit d, rfl⟩, ?_⟩
    intro hmem
    have hz := hA _ hmem
    rw [component_bucket_polar_pairing] at hz
    exact hcd hz

/-- An actual bucket hit makes the acquired submodule strictly larger
when its selected row is adjoined. Finite-dimensional rank bounds are a
separate consequence of this strict inclusion. -/
theorem component_bucket_hit_strict_span
    {I C E : Type*} [DecidableEq C] [Fintype E]
    (left right : I → C) (src dst : E → I) (dual : E → ZMod 2)
    (A : Submodule (ZMod 2) (I → I → ZMod 2))
    (hA : ∀ Q ∈ A, alternatingEdgePairing src dst dual Q = 0)
    (hhit : (∃ c, componentBucket left right src dst dual c c ≠ 0) ∨
      (∃ c d, componentBucket left right src dst dual c d +
        componentBucket left right src dst dual d c ≠ 0)) :
    ∃ Q ∈ componentAlignmentRows left right,
      A < A ⊔ Submodule.span (ZMod 2) {Q} := by
  obtain ⟨Q, hQ, hnot⟩ := component_bucket_hit_outside_acquired_span
    left right src dst dual A hA hhit
  refine ⟨Q, hQ, lt_of_le_of_ne le_sup_left ?_⟩
  intro heq
  apply hnot
  rw [heq]
  exact Submodule.mem_sup_right (Submodule.subset_span (Set.mem_singleton Q))

#print axioms component_units_span
#print axioms component_bucket_diagonal_pairing
#print axioms component_bucket_polar_pairing
#print axioms component_buckets_zero_iff_alignment_annihilated
#print axioms component_bucket_hit_outside_acquired_span
#print axioms component_bucket_hit_strict_span

end SemiprimeDiscussion
