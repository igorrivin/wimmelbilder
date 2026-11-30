import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Commute.Units
import Mathlib.Data.Rat.Cast.Order
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! An explicit source uniform on one linear coefficient hyperplane.
The planted coordinate is acquired by a supplied unit inverse, so the
construction is valid over composite residue rings. The rational point
mass below is the actual finite pushforward count of the free uniform
coefficients. No factoring-success conclusion is asserted. -/

section Algebra

variable {I R : Type*} [Fintype I] [CommRing R]

def plantedLinearConstant (h0 : Rˣ) (h c : I → R) : R :=
  -(↑(h0⁻¹) : R) * ∑ i, c i * h i

def plantedLinearCoefficients (h0 : Rˣ) (h c : I → R) : R × (I → R) :=
  (plantedLinearConstant h0 h c, c)

abbrev PlantedLinearFiber (h0 : Rˣ) (h : I → R) :=
  {a : R × (I → R) // a.1 * (h0 : R) + ∑ i, a.2 i * h i = 0}

/-- The chosen coordinate satisfies the actual linear equation. -/
theorem planted_linear_equation (h0 : Rˣ) (h c : I → R) :
    plantedLinearConstant h0 h c * (h0 : R) + ∑ i, c i * h i = 0 := by
  unfold plantedLinearConstant
  calc
    -(↑(h0⁻¹) : R) * (∑ i, c i * h i) * (h0 : R) + ∑ i, c i * h i =
        -((↑(h0⁻¹) : R) * (h0 : R)) * (∑ i, c i * h i) +
          ∑ i, c i * h i := by ring
    _ = 0 := by simp

/-- The remaining coefficients uniquely determine the planted one. -/
theorem planted_linear_constant_unique (h0 : Rˣ) (h c : I → R) (a0 : R)
    (ha : a0 * (h0 : R) + ∑ i, c i * h i = 0) :
    plantedLinearConstant h0 h c = a0 := by
  unfold plantedLinearConstant
  calc
    -(↑(h0⁻¹) : R) * (∑ i, c i * h i) =
        a0 * ((h0 : R) * (↑(h0⁻¹) : R)) -
          (a0 * (h0 : R) + ∑ i, c i * h i) * (↑(h0⁻¹) : R) := by ring
    _ = a0 := by rw [ha]; simp

/-- Every coefficient vector satisfying the equation has exactly one
free-coordinate preimage under the implemented source. -/
def plantedLinearEquiv (h0 : Rˣ) (h : I → R) :
    (I → R) ≃ PlantedLinearFiber h0 h where
  toFun c := ⟨plantedLinearCoefficients h0 h c, planted_linear_equation h0 h c⟩
  invFun a := a.val.2
  left_inv c := rfl
  right_inv a := by
    apply Subtype.ext
    apply Prod.ext
    · exact planted_linear_constant_unique h0 h a.val.2 a.val.1 a.property
    · rfl

theorem planted_linear_coefficients_injective (h0 : Rˣ) (h : I → R) :
    Function.Injective (plantedLinearCoefficients h0 h) := by
  intro c d heq
  exact congrArg Prod.snd heq

/-- The source fiber has exactly q^k elements. -/
theorem planted_linear_fiber_card (h0 : Rˣ) (h : I → R) :
    Nat.card (PlantedLinearFiber h0 h) = Nat.card R ^ Fintype.card I := by
  calc
    Nat.card (PlantedLinearFiber h0 h) = Nat.card (I → R) :=
      (Nat.card_congr (plantedLinearEquiv h0 h)).symm
    _ = Nat.card R ^ Fintype.card I := by
      rw [Nat.card_fun, Nat.card_eq_fintype_card (α := I)]

omit [CommRing R] in
/-- The unrestricted coefficient space has q^(k+1) elements. -/
theorem planted_linear_full_card :
    Nat.card (R × (I → R)) = Nat.card R ^ (Fintype.card I + 1) := by
  rw [Nat.card_prod, Nat.card_fun, Nat.card_eq_fintype_card (α := I), pow_succ]
  exact Nat.mul_comm _ _

/-- An actual output point has one free preimage, and every point
outside the planted equation has none. -/
theorem planted_linear_preimage_card [DecidableEq R] (h0 : Rˣ) (h : I → R)
    (a : R × (I → R)) :
    Nat.card {c : I → R // plantedLinearCoefficients h0 h c = a} =
      if a.1 * (h0 : R) + ∑ i, a.2 i * h i = 0 then 1 else 0 := by
  classical
  by_cases ha : a.1 * (h0 : R) + ∑ i, a.2 i * h i = 0
  · rw [ite_eq_left ha]
    let c0 : {c : I → R // plantedLinearCoefficients h0 h c = a} :=
      ⟨a.2, Prod.ext (planted_linear_constant_unique h0 h a.2 a.1 ha) rfl⟩
    apply Nat.card_eq_one_iff_exists.mpr
    refine ⟨c0, fun c => ?_⟩
    apply Subtype.ext
    exact planted_linear_coefficients_injective h0 h
      (c.property.trans c0.property.symm)
  · rw [ite_eq_right ha]
    have hempty : IsEmpty {c : I → R // plantedLinearCoefficients h0 h c = a} :=
      ⟨fun c => by
        apply ha
        rw [← c.property]
        exact planted_linear_equation h0 h c.val⟩
    exact @Nat.card_of_isEmpty _ hempty

/-- Independent free rows give all rows of planted equations, with no
extra compatibility assumption between the rows. -/
def plantedLinearRowsEquiv {J : Type*} (h0 : Rˣ) (h : I → R) :
    (J → I → R) ≃ (J → PlantedLinearFiber h0 h) :=
  Equiv.piCongrRight fun _ => plantedLinearEquiv h0 h

theorem planted_linear_rows_fiber_card {J : Type*} [Fintype J]
    (h0 : Rˣ) (h : I → R) :
    Nat.card (J → PlantedLinearFiber h0 h) =
      Nat.card R ^ (Fintype.card I * Fintype.card J) := by
  rw [Nat.card_fun, planted_linear_fiber_card,
    Nat.card_eq_fintype_card (α := J), pow_mul]

end Algebra

section FiniteMass

variable {I R : Type*} [Fintype I] [CommRing R] [Finite R]

/-- Actual finite pushforward mass of the source from uniform free
coefficients; this is not a postulated conditional distribution. -/
noncomputable def plantedLinearMass (h0 : Rˣ) (h : I → R)
    (a : R × (I → R)) : ℚ :=
  (Nat.card {c : I → R // plantedLinearCoefficients h0 h c = a} : ℚ) /
    (Nat.card (I → R) : ℚ)

noncomputable def independentLinearCoefficientMass (I R : Type*) : ℚ :=
  1 / (Nat.card (R × (I → R)) : ℚ)

/-- Exact likelihood ratio q on the planted hyperplane and zero off it. -/
theorem planted_linear_mass_formula [DecidableEq R] (h0 : Rˣ) (h : I → R)
    (a : R × (I → R)) :
    plantedLinearMass h0 h a =
      if a.1 * (h0 : R) + ∑ i, a.2 i * h i = 0 then
        (Nat.card R : ℚ) * independentLinearCoefficientMass I R else 0 := by
  classical
  have hq : (Nat.card R : ℚ) ≠ 0 := by exact_mod_cast (Nat.card_pos (α := R)).ne'
  have hpow : ((Nat.card R : ℚ) ^ Fintype.card I) ≠ 0 := pow_ne_zero _ hq
  unfold plantedLinearMass independentLinearCoefficientMass
  rw [planted_linear_preimage_card, planted_linear_full_card,
    Nat.card_fun, Nat.card_eq_fintype_card (α := I)]
  push_cast
  split_ifs
  · field_simp
    rw [pow_succ]
  · simp

/-- On r planted rows the product pushforward mass has exact likelihood
ratio q^r relative to independent uniform coefficient rows. -/
theorem planted_linear_rows_likelihood [DecidableEq R]
    {J : Type*} [Fintype J] (h0 : Rˣ) (h : I → R)
    (a : J → R × (I → R))
    (ha : ∀ j, (a j).1 * (h0 : R) + ∑ i, (a j).2 i * h i = 0) :
    (∏ j, plantedLinearMass h0 h (a j)) =
      (Nat.card R : ℚ) ^ Fintype.card J *
        ∏ _j : J, independentLinearCoefficientMass I R := by
  calc
    (∏ j, plantedLinearMass h0 h (a j)) =
        ∏ _j : J, (Nat.card R : ℚ) * independentLinearCoefficientMass I R := by
      apply Finset.prod_congr rfl
      intro j _
      rw [planted_linear_mass_formula, ite_eq_left (ha j)]
    _ = (Nat.card R : ℚ) ^ Fintype.card J *
        ∏ _j : J, independentLinearCoefficientMass I R := by
      rw [Finset.prod_mul_distrib]
      simp

end FiniteMass

#print axioms planted_linear_equation
#print axioms planted_linear_constant_unique
#print axioms plantedLinearEquiv
#print axioms planted_linear_fiber_card
#print axioms planted_linear_full_card
#print axioms planted_linear_preimage_card
#print axioms planted_linear_mass_formula
#print axioms plantedLinearRowsEquiv
#print axioms planted_linear_rows_fiber_card
#print axioms planted_linear_rows_likelihood

end SemiprimeDiscussion
