import Wimmelbilder.BoundedScaleSpanWitness
import Wimmelbilder.SharedPacketLinearRepair
import Wimmelbilder.AffineCaseSplit
import Wimmelbilder.CappedMeanDrift
import Mathlib.Data.Fintype.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators
attribute [local instance] Classical.propDecidable

/-! Actual finite-coordinate separation and binary dual hitting.
Coordinate elimination constructs a separator rather than assuming duality.
The final probability statement is finite weighted algebra; a product law
for independently sampled scales remains an ordinary application. -/

def dualTailLinear {R : Type*} [Field R] (d : ℕ) :
    (Fin (d + 1) → R) →ₗ[R] (Fin d → R) where
  toFun x := fun i => x i.succ
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def dualEliminateHead {R : Type*} [Field R] {d : ℕ}
    (pivot : Fin (d + 1) → R) :
    (Fin (d + 1) → R) →ₗ[R] (Fin (d + 1) → R) where
  toFun x := x - (x 0 / pivot 0) • pivot
  map_add' x y := by
    funext i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      div_eq_mul_inv]
    ring
  map_smul' c x := by
    funext i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, div_eq_mul_inv,
      RingHom.id_apply]
    ring

theorem dual_eliminated_head_zero {R : Type*} [Field R] {d : ℕ}
    (pivot x : Fin (d + 1) → R) (hp : pivot 0 ≠ 0) :
    dualEliminateHead pivot x 0 = 0 := by
  change x 0 - (x 0 / pivot 0) * pivot 0 = 0
  rw [div_mul_cancel₀ _ hp, sub_self]

/-- An actual vector outside an actual coordinate subspace has a linear
separator that vanishes on that subspace and equals one on the vector.
The proof constructs it by coordinate elimination, with no abstract
finite-dimensional separation theorem or supplied basis. -/
theorem finite_coordinate_separator {R : Type*} [Field R]
    (d : ℕ) (S : Submodule R (Fin d → R)) (target : Fin d → R)
    (ht : target ∉ S) :
    ∃ f : (Fin d → R) →ₗ[R] R, (∀ x ∈ S, f x = 0) ∧ f target = 1 := by
  classical
  induction d with
  | zero =>
      have hz : target = 0 := by funext i; exact Fin.elim0 i
      exact False.elim (ht (hz ▸ S.zero_mem))
  | succ d ih =>
      by_cases hall : ∀ x ∈ S, x 0 = 0
      · by_cases htarget : target 0 = 0
        · have hnot : dualTailLinear d target ∉ S.map (dualTailLinear d) := by
            rintro ⟨x, hx, heq⟩
            apply ht
            have hxt : x = target := by
              rw [← zero_head_tail x (hall x hx), ← zero_head_tail target htarget]
              exact congrArg (zeroHeadLinear d) heq
            exact hxt ▸ hx
          obtain ⟨f, hf, ht1⟩ := ih (S.map (dualTailLinear d))
            (dualTailLinear d target) hnot
          refine ⟨f.comp (dualTailLinear d), ?_, ht1⟩
          intro x hx
          exact hf _ ⟨x, hx, rfl⟩
        · let f : (Fin (d + 1) → R) →ₗ[R] R :=
            (target 0)⁻¹ • LinearMap.proj 0
          refine ⟨f, ?_, ?_⟩
          · intro x hx
            change (target 0)⁻¹ * x 0 = 0
            rw [hall x hx, mul_zero]
          · change (target 0)⁻¹ * target 0 = 1
            exact inv_mul_cancel₀ htarget
      · push Not at hall
        obtain ⟨pivot, hpS, hp⟩ := hall
        let E := (dualTailLinear d).comp (dualEliminateHead pivot)
        have hnot : E target ∉ S.map E := by
          rintro ⟨x, hx, heq⟩
          have heleq : dualEliminateHead pivot x = dualEliminateHead pivot target := by
            rw [← zero_head_tail _ (dual_eliminated_head_zero pivot x hp),
              ← zero_head_tail _ (dual_eliminated_head_zero pivot target hp)]
            exact congrArg (zeroHeadLinear d) heq
          have hemem : dualEliminateHead pivot target ∈ S := by
            rw [← heleq]
            exact S.sub_mem hx (S.smul_mem _ hpS)
          have hsum := S.add_mem hemem (S.smul_mem (target 0 / pivot 0) hpS)
          apply ht
          simpa only [dualEliminateHead, LinearMap.coe_mk, AddHom.coe_mk,
            sub_add_cancel] using hsum
        obtain ⟨f, hf, ht1⟩ := ih (S.map E) (E target) hnot
        refine ⟨f.comp E, ?_, ht1⟩
        intro x hx
        exact hf _ ⟨x, hx, rfl⟩

/- The cached ZMod basic module supplies its ring and inverse operations,
but not the separate field-instance module. Check the two-element inverse
law directly and keep this compatible field structure local. -/
local instance binaryCoordinateField : Field (ZMod 2) where
  mul_inv_cancel := by
    intro a ha
    have h := ((by decide : ∀ b : ZMod 2, b = 0 ∨ b = 1) a).resolve_left ha
    rw [h, one_mul, ZMod.inv_one]
  inv_zero := ZMod.inv_zero 2
  nnqsmul := _
  nnqsmul_def := fun _ _ => rfl
  qsmul := _
  qsmul_def := fun _ _ => rfl

def binaryDualLinear {I : Type*} [Fintype I] (z : I → ZMod 2) :
    (I → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun := binaryDot z
  map_add' := (binaryDot z).map_add
  map_smul' c x := by
    simp [binaryDot, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, mul_assoc]

/-- Every scalar linear functional is the actual binary dot product with
its values on the original coordinate units. -/
theorem binary_functional_coordinate_representation
    {I : Type*} [Fintype I] [DecidableEq I]
    (f : (I → ZMod 2) →ₗ[ZMod 2] ZMod 2) (x : I → ZMod 2) :
    binaryDot (fun i => f (Pi.single i 1)) x = f x := by
  change (∑ i, x i * f (Pi.single i 1)) = f x
  calc
    _ = f (∑ i, x i • (Pi.single i 1 : I → ZMod 2)) := by
      simp only [map_sum, map_smul, smul_eq_mul]
    _ = f x := congrArg f (finite_coordinate_expansion x)

/-- Exact binary duality for an actual coordinate subspace. -/
theorem binary_target_not_mem_iff_dual (d : ℕ)
    (S : Submodule (ZMod 2) (Fin d → ZMod 2)) (target : Fin d → ZMod 2) :
    target ∉ S ↔ ∃ z : Fin d → ZMod 2,
      (∀ x ∈ S, binaryDot z x = 0) ∧ binaryDot z target = 1 := by
  constructor
  · intro ht
    obtain ⟨f, hf, ht1⟩ := finite_coordinate_separator d S target ht
    refine ⟨fun i => f (Pi.single i 1), ?_, ?_⟩
    · intro x hx
      rw [binary_functional_coordinate_representation]
      exact hf x hx
    · rw [binary_functional_coordinate_representation]
      exact ht1
  · rintro ⟨z, hz, ht1⟩ ht
    have hzero := hz target ht
    rw [ht1] at hzero
    exact one_ne_zero hzero

noncomputable def binaryTargetWitnesses (d : ℕ)
    (baseline : Submodule (ZMod 2) (Fin d → ZMod 2))
    (target : Fin d → ZMod 2) : Finset (Fin d → ZMod 2) := by
  classical
  exact Finset.univ.filter (fun z =>
    (∀ x ∈ baseline, binaryDot z x = 0) ∧ binaryDot z target = 1)

theorem binary_target_witness_card_le (d : ℕ)
    (baseline : Submodule (ZMod 2) (Fin d → ZMod 2))
    (target : Fin d → ZMod 2) :
    (binaryTargetWitnesses d baseline target).card ≤ 2 ^ d := by
  classical
  have h := Finset.card_le_card
    (Finset.filter_subset (s := (Finset.univ : Finset (Fin d → ZMod 2)))
      (fun z => (∀ x ∈ baseline, binaryDot z x = 0) ∧ binaryDot z target = 1))
  simpa [binaryTargetWitnesses] using h

/-- The target is readable exactly when the chosen scales hit every
actual baseline-annihilating target witness. Each hit is an actual row
of that scale's finite family, not a supplied span-completeness premise. -/
theorem binary_scale_target_readable_iff
    {A : Type*} [DecidableEq A] (d : ℕ)
    (baseline : Submodule (ZMod 2) (Fin d → ZMod 2))
    (target : Fin d → ZMod 2) (rows : A → Finset (Fin d → ZMod 2))
    (scales : Finset A) :
    target ∈ baseline ⊔ Submodule.span (ZMod 2) ((scales.biUnion rows : Finset _) : Set _) ↔
      ∀ z ∈ binaryTargetWitnesses d baseline target,
        ∃ a ∈ scales, ∃ r ∈ rows a, binaryDot z r = 1 := by
  classical
  constructor
  · intro ht z hz
    have hw : (∀ x ∈ baseline, binaryDot z x = 0) ∧ binaryDot z target = 1 := by
      simpa only [binaryTargetWitnesses, Finset.mem_filter, Finset.mem_univ, true_and]
        using hz
    by_contra hmiss
    let L := LinearMap.ker (binaryDualLinear z)
    have hb : baseline ≤ L := fun x hx => hw.1 x hx
    have hr : Submodule.span (ZMod 2) ((scales.biUnion rows : Finset _) : Set _) ≤ L := by
      apply Submodule.span_le.mpr
      intro r hr
      obtain ⟨a, ha, hra⟩ := Finset.mem_biUnion.mp hr
      have hne : binaryDot z r ≠ 1 := fun he => hmiss ⟨a, ha, r, hra, he⟩
      exact ((by decide : ∀ b : ZMod 2, b = 0 ∨ b = 1) (binaryDot z r)).resolve_right hne
    have hz0 : binaryDot z target = 0 := (sup_le hb hr) ht
    rw [hw.2] at hz0
    exact one_ne_zero hz0
  · intro hhit
    by_contra ht
    obtain ⟨z, hz, hzt⟩ := (binary_target_not_mem_iff_dual d _ target).1 ht
    have hw : z ∈ binaryTargetWitnesses d baseline target := by
      apply Finset.mem_filter.mpr
      exact ⟨Finset.mem_univ _, (fun x hx => hz x (Submodule.mem_sup_left hx)), hzt⟩
    obtain ⟨a, ha, r, hr, hval⟩ := hhit z hw
    have hrow : r ∈ baseline ⊔
        Submodule.span (ZMod 2) ((scales.biUnion rows : Finset _) : Set _) :=
      Submodule.mem_sup_right (Submodule.subset_span (Finset.mem_biUnion.mpr ⟨a, ha, hr⟩))
    have hzero := hz r hrow
    rw [hval] at hzero
    exact one_ne_zero hzero

/-- An unreadable sampled menu is covered by a surviving member of the
fixed finite witness set, with zero pairings against all sampled rows. -/
theorem binary_unreadable_surviving_witness
    {A : Type*} [DecidableEq A] (d : ℕ)
    (baseline : Submodule (ZMod 2) (Fin d → ZMod 2))
    (target : Fin d → ZMod 2) (rows : A → Finset (Fin d → ZMod 2))
    (scales : Finset A)
    (ht : target ∉ baseline ⊔
      Submodule.span (ZMod 2) ((scales.biUnion rows : Finset _) : Set _)) :
    ∃ z ∈ binaryTargetWitnesses d baseline target,
      ∀ a ∈ scales, ∀ r ∈ rows a, binaryDot z r = 0 := by
  classical
  obtain ⟨z, hz, hzt⟩ := (binary_target_not_mem_iff_dual d _ target).1 ht
  refine ⟨z, ?_, ?_⟩
  · apply Finset.mem_filter.mpr
    exact ⟨Finset.mem_univ _, (fun x hx => hz x (Submodule.mem_sup_left hx)), hzt⟩
  · intro a ha r hr
    exact hz r (Submodule.mem_sup_right
      (Submodule.subset_span (Finset.mem_biUnion.mpr ⟨a, ha, hr⟩)))

/-- A finite weighted union bound for actual unreadability. Individual
survival bounds may be correlated across witnesses; no independence or
normalization is needed for this exact finite inequality. -/
theorem binary_scale_unreadable_mass_bound
    {Ω A : Type*} [DecidableEq A] (pool : Finset Ω) (w : Ω → ℚ)
    (d : ℕ) (baseline : Submodule (ZMod 2) (Fin d → ZMod 2))
    (target : Fin d → ZMod 2) (rows : A → Finset (Fin d → ZMod 2))
    (chosen : Ω → Finset A) (δ : ℚ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hδ : 0 ≤ δ)
    (hmiss : ∀ z ∈ binaryTargetWitnesses d baseline target,
      finiteSuccessMass pool w (fun ω =>
        ∀ a ∈ chosen ω, ∀ r ∈ rows a, binaryDot z r = 0) ≤ δ) :
    finiteSuccessMass pool w (fun ω => target ∉ baseline ⊔
      Submodule.span (ZMod 2) (((chosen ω).biUnion rows : Finset _) : Set _)) ≤
        (2 : ℚ) ^ d * δ := by
  classical
  let W := binaryTargetWitnesses d baseline target
  let miss := fun z ω => ∀ a ∈ chosen ω, ∀ r ∈ rows a, binaryDot z r = 0
  have hcover : ∀ ω ∈ pool,
      target ∉ baseline ⊔ Submodule.span (ZMod 2)
        (((chosen ω).biUnion rows : Finset _) : Set _) →
      ∃ z ∈ W, miss z ω := by
    intro ω _ ht
    exact binary_unreadable_surviving_witness d baseline target rows (chosen ω) ht
  calc
    _ ≤ finiteSuccessMass pool w (fun ω => ∃ z ∈ W, miss z ω) :=
      finite_event_mass_mono pool w _ _ hw hcover
    _ ≤ ∑ z ∈ W, finiteSuccessMass pool w (miss z) :=
      finite_event_mass_exists_le pool W w miss hw
    _ ≤ ∑ _z ∈ W, δ := Finset.sum_le_sum (fun z hz => hmiss z hz)
    _ = (W.card : ℚ) * δ := by simp
    _ ≤ (2 : ℚ) ^ d * δ := by
      have hc : (W.card : ℚ) ≤ ((2 ^ d : ℕ) : ℚ) := by
        exact_mod_cast binary_target_witness_card_le d baseline target
      simpa only [Nat.cast_pow, Nat.cast_ofNat] using
        mul_le_mul_of_nonneg_right hc hδ

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.finite_coordinate_separator
#print axioms SemiprimeDiscussion.binary_functional_coordinate_representation
#print axioms SemiprimeDiscussion.binary_target_not_mem_iff_dual
#print axioms SemiprimeDiscussion.binary_target_witness_card_le
#print axioms SemiprimeDiscussion.binary_scale_target_readable_iff
#print axioms SemiprimeDiscussion.binary_unreadable_surviving_witness
#print axioms SemiprimeDiscussion.binary_scale_unreadable_mass_bound
