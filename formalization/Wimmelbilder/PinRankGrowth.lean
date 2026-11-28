import Mathlib.Order.Lattice
import Mathlib.Data.Nat.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

/-! Local excess bounds for a supplied natural-valued lattice rank.
    Monotonicity and the modular dimension identity are explicit premises.
    Finite-dimensional subspaces satisfy those premises, but that
    instantiation and the induction over a factor-consuming elimination
    schedule are not formalized in this module. -/

/-- Intersecting nested spaces with a fixed space cannot increase their
    rank excess. The additive formulation avoids natural subtraction. -/
theorem pin_rank_inf_excess
    {Λ : Type*} [Lattice Λ] (rank : Λ → ℕ)
    (rank_mono : Monotone rank)
    (rank_modular : ∀ A B, rank (A ⊔ B) + rank (A ⊓ B) = rank A + rank B)
    {U U' : Λ} (hU : U ≤ U') (W : Λ) :
    rank (U' ⊓ W) + rank U ≤ rank (U ⊓ W) + rank U' := by
  have hsup : rank (U ⊔ W) ≤ rank (U' ⊔ W) :=
    rank_mono (sup_le_sup hU le_rfl)
  have hleft := rank_modular U W
  have hright := rank_modular U' W
  omega

/-- Joining two nested pairs makes the rank excess at most the sum of
    the two input excesses. No disjointness hypothesis is required. -/
theorem pin_rank_sup_excess
    {Λ : Type*} [Lattice Λ] (rank : Λ → ℕ)
    (rank_mono : Monotone rank)
    (rank_modular : ∀ A B, rank (A ⊔ B) + rank (A ⊓ B) = rank A + rank B)
    {U U' V V' : Λ} (hU : U ≤ U') (hV : V ≤ V') :
    rank (U' ⊔ V') + rank U + rank V ≤
      rank (U ⊔ V) + rank U' + rank V' := by
  have hinf : rank (U ⊓ V) ≤ rank (U' ⊓ V') :=
    rank_mono (inf_le_inf hU hV)
  have hleft := rank_modular U V
  have hright := rank_modular U' V'
  omega

/-- Adjoining a supplied rank-at-most-one element increases rank by at
    most one. Applying this to a vector span is a separate instantiation. -/
theorem pin_rank_one_adjoin
    {Λ : Type*} [Lattice Λ] (rank : Λ → ℕ)
    (rank_modular : ∀ A B, rank (A ⊔ B) + rank (A ⊓ B) = rank A + rank B)
    (U P : Λ) (hP : rank P ≤ 1) :
    rank (U ⊔ P) ≤ rank U + 1 := by
  have h := rank_modular U P
  omega

#print axioms pin_rank_inf_excess
#print axioms pin_rank_sup_excess
#print axioms pin_rank_one_adjoin

end SemiprimeDiscussion
