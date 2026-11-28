import Wimmelbilder.WeightedSymmetricReadout
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A finite orbit functional annihilates every aligned-mask coefficient
    row for a supplied involutive scale. A nonzero value separates a target
    from their linear span. The dyadic group realization and the cell
    aggregation are ordinary instantiations; concrete interval inequalities
    used in that realization are checked below. -/

def orbitPairing {G : Type*} [Mul G] (pool : Finset G) (y : G)
    (Q : G × G → ZMod 2) : ZMod 2 :=
  ∑ h ∈ pool, (Q (h, h * y) + Q (h * y, h))

/-- Pairing with the two orientations of each supplied orbit point is
linear in the coefficient row, including multiplicities of repeated points. -/
def orbitPairingLinear {G : Type*} [Mul G] (pool : Finset G) (y : G) :
    (G × G → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun := orbitPairing pool y
  map_add' := by
    intro Q R
    simp only [orbitPairing, Pi.add_apply]
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro h _
    ring
  map_smul' := by
    intro a Q
    simp only [orbitPairing, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro h _
    ring

/-- For g²=1, the aligned-mask row at (a,b) is f(a)f(g*b).
Translation by g exchanges its two orbit sums, which therefore cancel
in F₂. The supplied pool need only be closed under this translation. -/
theorem orbit_pairing_involutive_alignment_zero
    {G : Type*} [CommGroup G] [DecidableEq G]
    (pool : Finset G) (y g : G) (f : G → ZMod 2)
    (hg : g * g = 1) (hclosed : ∀ h ∈ pool, g * h ∈ pool) :
    orbitPairing pool y (fun p => f p.1 * f (g * p.2)) = 0 := by
  have hswap :
      (∑ h ∈ pool, f h * f (g * (h * y))) =
      ∑ h ∈ pool, f (h * y) * f (g * h) := by
    apply Finset.sum_bij (fun h _ => g * h)
    · intro h hh
      exact hclosed h hh
    · intro a _ b _ hab
      exact mul_left_cancel hab
    · intro h hh
      refine ⟨g * h, hclosed h hh, ?_⟩
      rw [← mul_assoc, hg, one_mul]
    · intro h _
      rw [← mul_assoc g g h, hg, one_mul]
      ac_rfl
  unfold orbitPairing
  simp only
  rw [Finset.sum_add_distrib, hswap]
  exact CharTwo.add_self_eq_zero _

/-- A nonzero orbit functional on a target is an exact obstruction to
membership in any supplied menu whose generators it annihilates. -/
theorem orbit_pairing_separates_span
    {G : Type*} [Mul G] (pool : Finset G) (y : G)
    (rows : Set (G × G → ZMod 2)) (Q : G × G → ZMod 2)
    (hRows : ∀ R ∈ rows, orbitPairing pool y R = 0)
    (hTarget : orbitPairing pool y Q ≠ 0) :
    Q ∉ Submodule.span (ZMod 2) rows := by
  have hSpan : Submodule.span (ZMod 2) rows ≤
      LinearMap.ker (orbitPairingLinear pool y) := by
    apply Submodule.span_le.mpr
    intro R hR
    exact hRows R hR
  intro hQ
  exact hTarget (hSpan hQ)

/-- Put M=8D and y=D+1. These inequalities locate the unique first-quarter
representatives of 1 and y in their four-symmetry orbits, and put 3*y
outside the target interval without wrapping. The modular realization
of the listed representatives is separate. -/
theorem three_scale_quarter_separation_bounds (D : ℕ) (hD : 4 ≤ D) :
    3 ≤ 2 * D + 1 ∧
    D + 1 ≤ 2 * D + 1 ∧
    2 * D + 1 < 3 * (D + 1) ∧
    3 * (D + 1) < 8 * D ∧
    2 * D + 1 < 8 * D - 1 ∧
    2 * D + 1 < 4 * D + 1 ∧
    2 * D + 1 < 4 * D - 1 ∧
    2 * D + 1 < 7 * D - 1 ∧
    2 * D + 1 < 5 * D + 1 ∧
    2 * D + 1 < 3 * D - 1 := by
  omega

#print axioms orbitPairingLinear
#print axioms orbit_pairing_involutive_alignment_zero
#print axioms orbit_pairing_separates_span
#print axioms three_scale_quarter_separation_bounds

end SemiprimeDiscussion
