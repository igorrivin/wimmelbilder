import Wimmelbilder.QuadraticWorklist
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Module.Prod

namespace SemiprimeDiscussion

/-! Semantic terminal certificates. Rank-nullity is used in the ordinary
    application to identify the low kernel; this module checks the
    resulting stability and the two-point surjectivity witness. It does
    not assume that every worklist reaches such a kernel. -/

section Kernel

variable {K V W I : Type*} [Semiring K]
  [AddCommMonoid V] [Module K V] [AddCommMonoid W] [Module K W]

/-- A low-degree vanishing space is stable whenever every supplied
    multiplication operator preserves the full vanishing kernel. -/
theorem low_kernel_is_worklist_fixed
    (low : Submodule K V) (f : I → V →ₗ[K] V) (evaluation : V →ₗ[K] W)
    (preserves : ∀ i, (LinearMap.ker evaluation).map (f i) ≤ LinearMap.ker evaluation) :
    worklistLowStep low f (low ⊓ LinearMap.ker evaluation) =
      low ⊓ LinearMap.ker evaluation := by
  have envelope : worklistProlong f (low ⊓ LinearMap.ker evaluation) ≤
      LinearMap.ker evaluation := by
    refine sup_le inf_le_right (iSup_le fun i => ?_)
    exact (Submodule.map_mono inf_le_right).trans (preserves i)
  apply le_antisymm
  · intro x hx
    exact ⟨hx.2, envelope hx.1⟩
  · intro x hx
    exact ⟨(show low ⊓ LinearMap.ker evaluation ≤
      worklistProlong f (low ⊓ LinearMap.ker evaluation) from le_sup_left) hx, hx.1⟩

/-- A separately certified low-kernel identity suffices even when an
    operational queue has not been exhausted. -/
theorem worklist_fixed_of_semantic_kernel
    (low R : Submodule K V) (f : I → V →ₗ[K] V) (evaluation : V →ₗ[K] W)
    (identified : R = low ⊓ LinearMap.ker evaluation)
    (preserves : ∀ i, (LinearMap.ker evaluation).map (f i) ≤ LinearMap.ker evaluation) :
    worklistLowStep low f R = R := by
  rw [identified]
  exact low_kernel_is_worklist_fixed low f evaluation preserves

end Kernel

/-- Evaluation of one shared Boolean function at two supplied points. -/
def twoPointEvaluation {A : Type*} (p q : A) :
    (A → ZMod 2) →ₗ[ZMod 2] (ZMod 2 × ZMod 2) where
  toFun r := (r p, r q)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Constants and one distinguishing coordinate make the restricted
    two-point evaluation onto. The points and discriminator are explicit
    witnesses for a terminal certificate, not inputs to initial inference. -/
theorem low_two_point_evaluation_onto {A : Type*}
    (low : Submodule (ZMod 2) (A → ZMod 2)) (p q : A) (h : A → ZMod 2)
    (constant_mem : (fun _ => (1 : ZMod 2)) ∈ low) (h_mem : h ∈ low)
    (hp : h p = 0) (hq : h q = 1) :
    ∀ a b : ZMod 2, ∃ r : low, twoPointEvaluation p q r = (a, b) := by
  intro a b
  let r : A → ZMod 2 := a • (fun _ => 1) + (b-a) • h
  have hr : r ∈ low := low.add_mem (low.smul_mem a constant_mem)
    (low.smul_mem (b-a) h_mem)
  refine ⟨⟨r, hr⟩, ?_⟩
  apply Prod.ext <;> simp [twoPointEvaluation, r, hp, hq]

/-- Pointwise multiplication preserves both zero evaluations. -/
theorem two_point_multiplication_preserves_zero {A : Type*}
    (p q : A) (multiplier row : A → ZMod 2)
    (vanishes : twoPointEvaluation p q row = 0) :
    twoPointEvaluation p q (fun x => multiplier x * row x) = 0 := by
  have hp : row p = 0 := congrArg Prod.fst vanishes
  have hq : row q = 0 := congrArg Prod.snd vanishes
  apply Prod.ext <;> simp [twoPointEvaluation, hp, hq]

#print axioms low_kernel_is_worklist_fixed
#print axioms worklist_fixed_of_semantic_kernel
#print axioms low_two_point_evaluation_onto
#print axioms two_point_multiplication_preserves_zero

end SemiprimeDiscussion
