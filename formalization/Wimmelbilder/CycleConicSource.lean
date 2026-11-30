import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Group.Commute.Units
import Mathlib.Logic.Equiv.Defs
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact algebra of the circle source and its full indexed root fibers.
The parameter equivalence proves that no unit-coordinate circle point is
lost. The later fiber equivalence proves unique reconstruction after
publishing cross-products. No sampling-cost or probability theorem is
asserted by these algebraic statements. -/

def cycleCircleH {F : Type*} [Field F] (u : F) : F :=
  2 * u / (1 + u ^ 2)

def cycleCircleA {F : Type*} [Field F] (u : F) : F :=
  (1 - u ^ 2) / (1 + u ^ 2)

abbrev CycleConicParameter (F : Type*) [Field F] :=
  {u : F // u ≠ 0 ∧ 1 + u ^ 2 ≠ 0 ∧ 1 - u ^ 2 ≠ 0}

abbrev CycleConicPoint (F : Type*) [Field F] :=
  {p : F × F // p.1 ^ 2 + p.2 ^ 2 = 1 ∧ p.1 ≠ 0 ∧ p.2 ≠ 0}

theorem cycle_conic_parameter_equation {F : Type*} [Field F]
    (u : F) (hden : 1 + u ^ 2 ≠ 0) :
    cycleCircleH u ^ 2 + cycleCircleA u ^ 2 = 1 := by
  unfold cycleCircleH cycleCircleA
  field_simp [hden]
  ring

theorem cycle_conic_one_add_ne_zero {F : Type*} [Field F]
    (h a : F) (hc : h ^ 2 + a ^ 2 = 1) (hh : h ≠ 0) :
    1 + a ≠ 0 := by
  have hf : h ^ 2 = (1 - a) * (1 + a) := by
    linear_combination hc
  intro hz
  rw [hz, mul_zero] at hf
  exact (pow_ne_zero 2 hh) hf

theorem cycle_conic_inverse_denominators {F : Type*} [Field F]
    (h a : F) (hc : h ^ 2 + a ^ 2 = 1) (hh : h ≠ 0) :
    1 + (h / (1 + a)) ^ 2 = 2 / (1 + a) ∧
      1 - (h / (1 + a)) ^ 2 = 2 * a / (1 + a) := by
  have hp := cycle_conic_one_add_ne_zero h a hc hh
  constructor
  · field_simp [hp]
    linear_combination hc
  · field_simp [hp]
    linear_combination -hc

theorem cycle_conic_point_reconstruction {F : Type*} [Field F]
    (htwo : (2 : F) ≠ 0) (h a : F)
    (hc : h ^ 2 + a ^ 2 = 1) (hh : h ≠ 0) :
    cycleCircleH (h / (1 + a)) = h ∧
      cycleCircleA (h / (1 + a)) = a := by
  have hp := cycle_conic_one_add_ne_zero h a hc hh
  have hd := cycle_conic_inverse_denominators h a hc hh
  constructor
  · unfold cycleCircleH
    rw [hd.1]
    field_simp [hp, htwo]
  · unfold cycleCircleA
    rw [hd.1, hd.2]
    field_simp [hp, htwo]

theorem cycle_conic_parameter_recovery {F : Type*} [Field F]
    (htwo : (2 : F) ≠ 0) (u : F) (hden : 1 + u ^ 2 ≠ 0) :
    cycleCircleH u / (1 + cycleCircleA u) = u := by
  have he : 1 + cycleCircleA u = 2 / (1 + u ^ 2) := by
    unfold cycleCircleA
    field_simp [hden]
    ring
  rw [he]
  unfold cycleCircleH
  field_simp [hden, htwo]

/-- Every valid parameter and every unit-coordinate circle point occurs
exactly once under the explicit forward and inverse formulas. -/
def cycleConicParameterEquiv {F : Type*} [Field F]
    (htwo : (2 : F) ≠ 0) : CycleConicParameter F ≃ CycleConicPoint F where
  toFun u := ⟨(cycleCircleH u.val, cycleCircleA u.val),
    cycle_conic_parameter_equation u.val u.property.2.1,
    div_ne_zero (mul_ne_zero htwo u.property.1) u.property.2.1,
    div_ne_zero u.property.2.2 u.property.2.1⟩
  invFun p := ⟨p.val.1 / (1 + p.val.2), by
    have hp := cycle_conic_one_add_ne_zero p.val.1 p.val.2
      p.property.1 p.property.2.1
    have hd := cycle_conic_inverse_denominators p.val.1 p.val.2
      p.property.1 p.property.2.1
    refine ⟨div_ne_zero p.property.2.1 hp, ?_, ?_⟩
    · rw [hd.1]
      exact div_ne_zero htwo hp
    · rw [hd.2]
      exact div_ne_zero (mul_ne_zero htwo p.property.2.2) hp⟩
  left_inv u := by
    apply Subtype.ext
    exact cycle_conic_parameter_recovery htwo u.val u.property.2.1
  right_inv p := by
    apply Subtype.ext
    exact Prod.ext
      (cycle_conic_point_reconstruction htwo p.val.1 p.val.2
        p.property.1 p.property.2.1).1
      (cycle_conic_point_reconstruction htwo p.val.1 p.val.2
        p.property.1 p.property.2.1).2

abbrev CycleSavedRootFamily {I F : Type*} [Field F] (r : I → F) :=
  {h : I → F // ∀ i, h i ^ 2 = r i}

abbrev CycleCircleFiber {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (r t : I → F) :=
  {p : (I → F) × (I → F) // ∀ i,
    p.1 i ^ 2 = r i ∧
    p.1 i ^ 2 + p.2 i ^ 2 = 1 ∧
    p.1 i ≠ 0 ∧ p.2 i ≠ 0 ∧ p.1 i * p.2 (σ i) = t i}

def cycleConicComplement {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (t h : I → F) (i : I) : F :=
  t (σ.symm i) / h (σ.symm i)

/-- Every choice of saved square roots reconstructs complements on the
circle. The successor permutation need not consist of a single cycle. -/
theorem cycle_conic_complement_square {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (r t h : I → F)
    (hr : ∀ i, r i ≠ 0)
    (hcompat : ∀ i, t i ^ 2 = r i * (1 - r (σ i)))
    (hh : ∀ i, h i ^ 2 = r i) (i : I) :
    cycleConicComplement σ t h i ^ 2 = 1 - r i := by
  unfold cycleConicComplement
  rw [div_pow, hh (σ.symm i), hcompat (σ.symm i), σ.apply_symm_apply]
  field_simp [hr (σ.symm i)]

/-- The displayed cross-products uniquely determine every complement
after the saved roots have been chosen. -/
theorem cycle_conic_complement_unique {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (t h a : I → F)
    (hh : ∀ i, h i ≠ 0)
    (hcross : ∀ i, h i * a (σ i) = t i) :
    cycleConicComplement σ t h = a := by
  funext i
  unfold cycleConicComplement
  apply (div_eq_iff (hh (σ.symm i))).2
  simpa only [σ.apply_symm_apply, mul_comm] using (hcross (σ.symm i)).symm

/-- The actual fixed-public-data fiber is equivalent to the entire
product of the saved square-root fibers. In particular no parity
direction is lost by publishing the cross-products. -/
def cycleConicFiberEquiv {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (r t : I → F)
    (hr : ∀ i, r i ≠ 0) (ht : ∀ i, t i ≠ 0)
    (hcompat : ∀ i, t i ^ 2 = r i * (1 - r (σ i))) :
    CycleSavedRootFamily r ≃ CycleCircleFiber σ r t where
  toFun h := ⟨(h.val, cycleConicComplement σ t h.val), by
    have hn : ∀ i, h.val i ≠ 0 := by
      intro i hz
      have he := h.property i
      rw [hz, zero_pow (by decide : (2 : ℕ) ≠ 0)] at he
      exact hr i he.symm
    intro i
    refine ⟨h.property i, ?_, hn i, ?_, ?_⟩
    · rw [h.property i,
        cycle_conic_complement_square σ r t h.val hr hcompat h.property i]
      ring
    · exact div_ne_zero (ht (σ.symm i)) (hn (σ.symm i))
    · change h.val i * (t (σ.symm (σ i)) / h.val (σ.symm (σ i))) = t i
      rw [σ.symm_apply_apply]
      field_simp [hn i]⟩
  invFun p := ⟨p.val.1, fun i => (p.property i).1⟩
  left_inv h := by
    apply Subtype.ext
    rfl
  right_inv p := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · exact cycle_conic_complement_unique σ t p.val.1 p.val.2
        (fun i => (p.property i).2.2.1)
        (fun i => (p.property i).2.2.2.2)

/-- Exact cardinal equality; finite uniform sampling is a separate
interpretation of the explicitly constructed fiber equivalence. -/
theorem cycle_conic_fiber_card {I F : Type*} [Field F]
    (σ : Equiv.Perm I) (r t : I → F)
    (hr : ∀ i, r i ≠ 0) (ht : ∀ i, t i ≠ 0)
    (hcompat : ∀ i, t i ^ 2 = r i * (1 - r (σ i))) :
    Nat.card (CycleSavedRootFamily r) = Nat.card (CycleCircleFiber σ r t) :=
  Nat.card_congr (cycleConicFiberEquiv σ r t hr ht hcompat)

/-- Independent signs on the saved roots are compensated by signs on
the preceding complements, preserving all published cross-products. -/
theorem cycle_conic_sign_preservation {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (h a ε : I → R) (hε : ∀ i, ε i ^ 2 = 1) (i : I) :
    (ε i * h i) ^ 2 = h i ^ 2 ∧
      (ε (σ.symm i) * a i) ^ 2 = a i ^ 2 ∧
      (ε i * h i) * (ε (σ.symm (σ i)) * a (σ i)) = h i * a (σ i) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [mul_pow, hε i, one_mul]
  · rw [mul_pow, hε (σ.symm i), one_mul]
  · rw [σ.symm_apply_apply]
    calc
      (ε i * h i) * (ε i * a (σ i)) = ε i ^ 2 * (h i * a (σ i)) := by ring
      _ = h i * a (σ i) := by rw [hε i, one_mul]

abbrev CycleUnitRootFamily {I R : Type*} [CommRing R] (r : I → Rˣ) :=
  {h : I → Rˣ // ∀ i, (h i : R) ^ 2 = (r i : R)}

abbrev CycleUnitCircleFiber {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (r t : I → Rˣ) :=
  {p : (I → Rˣ) × (I → Rˣ) // ∀ i,
    (p.1 i : R) ^ 2 = (r i : R) ∧
    (p.1 i : R) ^ 2 + (p.2 i : R) ^ 2 = 1 ∧
    p.1 i * p.2 (σ i) = t i}

def cycleUnitComplement {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (t h : I → Rˣ) (i : I) : Rˣ :=
  t (σ.symm i) * (h (σ.symm i))⁻¹

theorem cycle_unit_complement_square {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (r t h : I → Rˣ)
    (hcompat : ∀ i, (t i : R) ^ 2 = (r i : R) * (1 - (r (σ i) : R)))
    (hh : ∀ i, (h i : R) ^ 2 = (r i : R)) (i : I) :
    (cycleUnitComplement σ t h i : R) ^ 2 = 1 - (r i : R) := by
  have hinv : (h (σ.symm i) : R) ^ 2 *
      (↑((h (σ.symm i))⁻¹) : R) ^ 2 = 1 := by
    rw [← mul_pow]
    simp
  unfold cycleUnitComplement
  rw [Units.val_mul, mul_pow, hcompat (σ.symm i), σ.apply_symm_apply,
    ← hh (σ.symm i)]
  calc
    (h (σ.symm i) : R) ^ 2 * (1 - (r i : R)) *
        (↑((h (σ.symm i))⁻¹) : R) ^ 2 =
        (1 - (r i : R)) * ((h (σ.symm i) : R) ^ 2 *
          (↑((h (σ.symm i))⁻¹) : R) ^ 2) := by ring
    _ = 1 - (r i : R) := by rw [hinv, mul_one]

theorem cycle_unit_complement_unique {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (t h a : I → Rˣ)
    (hcross : ∀ i, h i * a (σ i) = t i) :
    cycleUnitComplement σ t h = a := by
  funext i
  unfold cycleUnitComplement
  rw [← hcross (σ.symm i), σ.apply_symm_apply]
  calc
    (h (σ.symm i) * a i) * (h (σ.symm i))⁻¹ =
        a i * (h (σ.symm i) * (h (σ.symm i))⁻¹) := by ac_rfl
    _ = a i := by rw [mul_inv_cancel, mul_one]

/-- Full root-fiber reconstruction over a commutative ring, including
composite residue rings: all divisions are by supplied units. -/
def cycleUnitFiberEquiv {I R : Type*} [CommRing R]
    (σ : Equiv.Perm I) (r t : I → Rˣ)
    (hcompat : ∀ i, (t i : R) ^ 2 = (r i : R) * (1 - (r (σ i) : R))) :
    CycleUnitRootFamily r ≃ CycleUnitCircleFiber σ r t where
  toFun h := ⟨(h.val, cycleUnitComplement σ t h.val), by
    intro i
    refine ⟨h.property i, ?_, ?_⟩
    · rw [h.property i,
        cycle_unit_complement_square σ r t h.val hcompat h.property i]
      ring
    · change h.val i *
        (t (σ.symm (σ i)) * (h.val (σ.symm (σ i)))⁻¹) = t i
      rw [σ.symm_apply_apply]
      calc
        h.val i * (t i * (h.val i)⁻¹) =
            t i * (h.val i * (h.val i)⁻¹) := by ac_rfl
        _ = t i := by rw [mul_inv_cancel, mul_one]⟩
  invFun p := ⟨p.val.1, fun i => (p.property i).1⟩
  left_inv h := by
    apply Subtype.ext
    rfl
  right_inv p := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · exact cycle_unit_complement_unique σ t p.val.1 p.val.2
        (fun i => (p.property i).2.2)

def cycleUnitRootPiEquiv {I R : Type*} [CommRing R] (r : I → Rˣ) :
    CycleUnitRootFamily r ≃ (∀ i, {h : Rˣ // (h : R) ^ 2 = (r i : R)}) where
  toFun h i := ⟨h.val i, h.property i⟩
  invFun h := ⟨fun i => (h i).val, fun i => (h i).property⟩
  left_inv h := by
    apply Subtype.ext
    rfl
  right_inv h := by
    funext i
    apply Subtype.ext
    rfl

/-- The complete public fiber has the product of the individual root
fiber cardinalities, rather than an assumed independent-fiber count. -/
theorem cycle_unit_fiber_card_product {I R : Type*} [Fintype I] [CommRing R]
    (σ : Equiv.Perm I) (r t : I → Rˣ)
    (hcompat : ∀ i, (t i : R) ^ 2 = (r i : R) * (1 - (r (σ i) : R))) :
    Nat.card (CycleUnitCircleFiber σ r t) =
      ∏ i, Nat.card {h : Rˣ // (h : R) ^ 2 = (r i : R)} := by
  calc
    Nat.card (CycleUnitCircleFiber σ r t) = Nat.card (CycleUnitRootFamily r) :=
      (Nat.card_congr (cycleUnitFiberEquiv σ r t hcompat)).symm
    _ = Nat.card (∀ i, {h : Rˣ // (h : R) ^ 2 = (r i : R)}) :=
      Nat.card_congr (cycleUnitRootPiEquiv r)
    _ = ∏ i, Nat.card {h : Rˣ // (h : R) ^ 2 = (r i : R)} := Nat.card_pi

/-- In particular, four-element input root fibers give exactly 4^k
private choices in the complete published cross-product fiber. -/
theorem cycle_unit_fiber_card_four_pow {I R : Type*} [Fintype I] [CommRing R]
    (σ : Equiv.Perm I) (r t : I → Rˣ)
    (hcompat : ∀ i, (t i : R) ^ 2 = (r i : R) * (1 - (r (σ i) : R)))
    (hfour : ∀ i, Nat.card {h : Rˣ // (h : R) ^ 2 = (r i : R)} = 4) :
    Nat.card (CycleUnitCircleFiber σ r t) = 4 ^ Fintype.card I := by
  rw [cycle_unit_fiber_card_product σ r t hcompat]
  simp_rw [hfour]
  simp

#print axioms cycle_conic_parameter_equation
#print axioms cycle_conic_inverse_denominators
#print axioms cycleConicParameterEquiv
#print axioms cycle_conic_complement_square
#print axioms cycle_conic_complement_unique
#print axioms cycleConicFiberEquiv
#print axioms cycle_conic_fiber_card
#print axioms cycle_conic_sign_preservation
#print axioms cycle_unit_complement_square
#print axioms cycleUnitFiberEquiv
#print axioms cycle_unit_fiber_card_product
#print axioms cycle_unit_fiber_card_four_pow

end SemiprimeDiscussion
