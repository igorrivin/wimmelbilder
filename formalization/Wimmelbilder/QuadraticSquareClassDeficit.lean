import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

namespace SemiprimeDiscussion

/-!
The linear dimension ledger for square-class extraction.  The maps and the
bound on the exceptional subspace are explicit inputs.  In the quadratic
application, `nu` records all finite-prime valuation parities and `f` records
square classes; the arithmetic identification of its kernel image with a
Selmer subspace and the genus-theory dimension bound are not asserted here.
-/

section GeneralField

variable {K V W Q : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W]
  [AddCommGroup Q] [Module K Q]

/-- A dimension deficit on the valuation kernel produces a nonzero vector
annihilated by both maps.  Neither ambient codomain need be finite-dimensional. -/
theorem valuation_squareclass_deficit
    (nu : V →ₗ[K] W) (f : V →ₗ[K] Q)
    (S : Submodule K Q) [FiniteDimensional K S]
    (hS : ∀ x ∈ nu.ker, f x ∈ S)
    (hdim : Module.finrank K nu.range + Module.finrank K S < Module.finrank K V) :
    ∃ e : V, e ≠ 0 ∧ nu e = 0 ∧ f e = 0 := by
  classical
  let g : nu.ker →ₗ[K] S :=
    (f.comp nu.ker.subtype).codRestrict S (fun x => hS x x.property)
  have hnull := nu.finrank_range_add_finrank_ker
  have hsmall : Module.finrank K S < Module.finrank K nu.ker := by omega
  have hg : g.ker ≠ ⊥ := LinearMap.ker_ne_bot_of_finrank_lt hsmall
  obtain ⟨x, hx, hx0⟩ := (Submodule.ne_bot_iff _).mp hg
  refine ⟨x.val, ?_, x.property, ?_⟩
  · intro h
    apply hx0
    exact Subtype.ext h
  · have h := congrArg Subtype.val (LinearMap.mem_ker.mp hx)
    exact h

/-- The exceptional-space bound is kept separate from linear rank-nullity.
For a quadratic field, a genus/Selmer theorem would supply `hbound`. -/
theorem valuation_squareclass_deficit_of_bound
    (nu : V →ₗ[K] W) (f : V →ₗ[K] Q)
    (S : Submodule K Q) [FiniteDimensional K S]
    (hS : ∀ x ∈ nu.ker, f x ∈ S) (t : ℕ)
    (hbound : Module.finrank K S ≤ t + 1)
    (hdeficit : Module.finrank K nu.range + t + 1 < Module.finrank K V) :
    ∃ e : V, e ≠ 0 ∧ nu e = 0 ∧ f e = 0 := by
  apply valuation_squareclass_deficit nu f S hS
  omega

end GeneralField

section BinarySeeds

variable {W Q : Type*}
  [AddCommGroup W] [Module (ZMod 2) W]
  [AddCommGroup Q] [Module (ZMod 2) Q]

/-- A nonempty binary seed subset has trivial square class if the number of
seeds exceeds the valuation rank plus the supplied quadratic Selmer bound. -/
theorem binary_quadratic_squareclass_deficit
    (k t : ℕ)
    (nu : (Fin k → ZMod 2) →ₗ[ZMod 2] W)
    (f : (Fin k → ZMod 2) →ₗ[ZMod 2] Q)
    (S : Submodule (ZMod 2) Q) [FiniteDimensional (ZMod 2) S]
    (hS : ∀ x ∈ nu.ker, f x ∈ S)
    (hbound : Module.finrank (ZMod 2) S ≤ t + 1)
    (hdeficit : Module.finrank (ZMod 2) nu.range + t + 1 < k) :
    ∃ e : Fin k → ZMod 2, e ≠ 0 ∧ nu e = 0 ∧ f e = 0 := by
  apply valuation_squareclass_deficit_of_bound nu f S hS t hbound
  simpa only [Module.finrank_pi, Fintype.card_fin] using hdeficit

end BinarySeeds

#print axioms valuation_squareclass_deficit
#print axioms valuation_squareclass_deficit_of_bound
#print axioms binary_quadratic_squareclass_deficit

end SemiprimeDiscussion
