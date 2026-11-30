import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.LinearCombination
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite affine exclusions for a short residue search.  The interval
count below derives each actual exclusion from a unit slope and the
modulus bound.  Prime supply, CRT, sieve bounds and gcd exits are ordinary
arithmetic consequences, not claims of this module. -/

/-- A unit-slope affine equation has the displayed unique root, over any
commutative ring; no finite-fiber capacity is assumed. -/
theorem short_affine_root_iff {R : Type*} [CommRing R]
    (a c : R) (u : Rˣ) :
    a + (u : R) * c = 0 ↔ c = -((↑(u⁻¹) : R) * a) := by
  constructor
  · intro h
    have hmul := congrArg (fun x : R => (↑(u⁻¹) : R) * x) h
    have hs : (↑(u⁻¹) : R) * a + c = 0 := by
      simpa [mul_add, ← mul_assoc] using hmul
    linear_combination hs
  · intro h
    rw [h]
    simp [mul_neg, ← mul_assoc]

/-- For B actual affine conditions, each modulus greater than B+1 and
each slope a unit, at least two integers in 0,...,B+1 avoid every zero.
The moduli may differ and need not be prime. -/
theorem short_residue_two_survivors (B : ℕ) (p : Fin B → ℕ)
    (a : ∀ i, ZMod (p i)) (u : ∀ i, (ZMod (p i))ˣ)
    (hp : ∀ i, B + 1 < p i) :
    2 ≤ ((Finset.range (B + 2)).filter fun c =>
      ∀ i, a i + (u i : ZMod (p i)) * (c : ZMod (p i)) ≠ 0).card := by
  classical
  let bad (i : Fin B) : Finset ℕ := (Finset.range (B + 2)).filter fun c =>
    a i + (u i : ZMod (p i)) * (c : ZMod (p i)) = 0
  have hsingle (i : Fin B) : (bad i).card ≤ 1 := by
    apply Finset.card_le_one.mpr
    intro x hx y hy
    obtain ⟨hxrange, hxzero⟩ := Finset.mem_filter.mp hx
    obtain ⟨hyrange, hyzero⟩ := Finset.mem_filter.mp hy
    have hxp : x < p i := by
      have := Finset.mem_range.mp hxrange
      have := hp i
      omega
    have hyp : y < p i := by
      have := Finset.mem_range.mp hyrange
      have := hp i
      omega
    have hcast : (x : ZMod (p i)) = (y : ZMod (p i)) :=
      ((short_affine_root_iff (a i) (x : ZMod (p i)) (u i)).mp hxzero).trans
        ((short_affine_root_iff (a i) (y : ZMod (p i)) (u i)).mp hyzero).symm
    have hv := congrArg ZMod.val hcast
    simpa only [ZMod.val_natCast_of_lt hxp, ZMod.val_natCast_of_lt hyp] using hv
  have hbad : (Finset.univ.biUnion bad).card ≤ B := by
    calc
      (Finset.univ.biUnion bad).card ≤ ∑ i : Fin B, (bad i).card :=
        Finset.card_biUnion_le
      _ ≤ ∑ _i : Fin B, 1 := Finset.sum_le_sum (fun i _ => hsingle i)
      _ = B := by simp
  have hsubset : Finset.univ.biUnion bad ⊆ Finset.range (B + 2) := by
    intro c hc
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp hc
    exact (Finset.mem_filter.mp hi).1
  have hgood : ((Finset.range (B + 2)).filter fun c =>
      ∀ i, a i + (u i : ZMod (p i)) * (c : ZMod (p i)) ≠ 0) =
      Finset.range (B + 2) \ Finset.univ.biUnion bad := by
    ext c
    simp [bad]
    intro hc
    exact Or.inl hc
  rw [hgood]
  have hcount := Finset.card_sdiff_add_card_eq_card hsubset
  rw [Finset.card_range] at hcount
  omega

/-- Two candidate values cannot both vanish when their separation and
the affine slope are units.  A modular gcd interpretation is separate. -/
theorem short_affine_unit_separation {R : Type*} [CommRing R] [Nontrivial R]
    (a b c₁ c₂ : R) (hb : IsUnit b) (hc : IsUnit (c₁ - c₂)) :
    ¬ (a + b * c₁ = 0 ∧ a + b * c₂ = 0) := by
  rintro ⟨h₁, h₂⟩
  have hz : b * (c₁ - c₂) = 0 := by
    linear_combination h₁ - h₂
  exact (hb.mul hc).ne_zero hz

#print axioms short_affine_root_iff
#print axioms short_residue_two_survivors
#print axioms short_affine_unit_separation

end SemiprimeDiscussion
