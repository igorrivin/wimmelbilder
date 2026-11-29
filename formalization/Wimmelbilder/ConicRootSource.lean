import Mathlib.Algebra.Group.Commute.Units
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

section
variable {R : Type*} [CommRing R]

def conicPrivate (two t : Rˣ) : R :=
  ((t : R) + (↑(t⁻¹) : R)) * (↑(two⁻¹) : R)

def conicPublic (two t : Rˣ) : R :=
  ((t : R) - (↑(t⁻¹) : R)) * (↑(two⁻¹) : R)

private theorem conic_two_inverse (two : Rˣ) (h2 : (two : R) = 2) :
    (2 : R) * (↑(two⁻¹) : R) = 1 := by
  rw [← h2]
  simp

/-- Both actual coordinates recover the parameter and its actual unit inverse. -/
theorem conic_coordinate_recovery (two t : Rˣ) (h2 : (two : R) = 2) :
    conicPrivate two t + conicPublic two t = (t : R) ∧
      conicPrivate two t - conicPublic two t = (↑(t⁻¹) : R) := by
  have hh := conic_two_inverse two h2
  constructor
  · calc
      _ = (t : R) * (2 * (↑(two⁻¹) : R)) := by
        unfold conicPrivate conicPublic
        ring
      _ = _ := by rw [hh, mul_one]
  · calc
      _ = (↑(t⁻¹) : R) * (2 * (↑(two⁻¹) : R)) := by
        unfold conicPrivate conicPublic
        ring
      _ = _ := by rw [hh, mul_one]

/-- The source lies on the literal conic; no square-root oracle is a premise. -/
theorem conic_source_equation (two t : Rˣ) (h2 : (two : R) = 2) :
    conicPrivate two t ^ 2 - conicPublic two t ^ 2 = 1 := by
  have h := conic_coordinate_recovery two t h2
  calc
    _ = (conicPrivate two t + conicPublic two t) *
        (conicPrivate two t - conicPublic two t) := by ring
    _ = (t : R) * (↑(t⁻¹) : R) := by rw [h.1, h.2]
    _ = 1 := by simp

abbrev ConicPoint (R : Type*) [CommRing R] :=
  {p : R × R // p.1 ^ 2 - p.2 ^ 2 = 1}

/-- Every conic point supplies its own inverse certificate, also with zero divisors. -/
def conicPointUnit (p : ConicPoint R) : Rˣ where
  val := p.val.1 + p.val.2
  inv := p.val.1 - p.val.2
  val_inv := by
    calc
      _ = p.val.1 ^ 2 - p.val.2 ^ 2 := by ring
      _ = 1 := p.property
  inv_val := by
    calc
      _ = p.val.1 ^ 2 - p.val.2 ^ 2 := by ring
      _ = 1 := p.property

theorem conic_point_reconstruction (two : Rˣ) (h2 : (two : R) = 2)
    (p : ConicPoint R) :
    conicPrivate two (conicPointUnit p) = p.val.1 ∧
      conicPublic two (conicPointUnit p) = p.val.2 := by
  have hh := conic_two_inverse two h2
  constructor
  · change ((p.val.1 + p.val.2) + (p.val.1 - p.val.2)) *
      (↑(two⁻¹) : R) = p.val.1
    calc
      _ = p.val.1 * (2 * (↑(two⁻¹) : R)) := by ring
      _ = _ := by rw [hh, mul_one]
  · change ((p.val.1 + p.val.2) - (p.val.1 - p.val.2)) *
      (↑(two⁻¹) : R) = p.val.2
    calc
      _ = p.val.2 * (2 * (↑(two⁻¹) : R)) := by ring
      _ = _ := by rw [hh, mul_one]

/-- Explicit forward and inverse maps, with every conic point retained. -/
def conicSourceEquiv (two : Rˣ) (h2 : (two : R) = 2) : Rˣ ≃ ConicPoint R where
  toFun t := ⟨(conicPrivate two t, conicPublic two t), conic_source_equation two t h2⟩
  invFun := conicPointUnit
  left_inv t := by
    apply Units.ext
    exact (conic_coordinate_recovery two t h2).1
  right_inv p := by
    apply Subtype.ext
    exact Prod.ext (conic_point_reconstruction two h2 p).1
      (conic_point_reconstruction two h2 p).2

/-- The actual fixed-public-offset parameter fiber is the full square-root fiber. -/
def conicRootFiberEquiv (two : Rˣ) (h2 : (two : R) = 2) (v : R) :
    {t : Rˣ // conicPublic two t = v} ≃ {h : R // h ^ 2 = v ^ 2 + 1} where
  toFun t := ⟨conicPrivate two t.val, by
    have h := conic_source_equation two t.val h2
    rw [t.property] at h
    calc
      _ = (conicPrivate two t.val ^ 2 - v ^ 2) + v ^ 2 := by ring
      _ = v ^ 2 + 1 := by rw [h]; ring⟩
  invFun h := ⟨conicPointUnit ⟨(h.val, v), by
    change h.val ^ 2 - v ^ 2 = 1
    rw [h.property]
    ring⟩, (conic_point_reconstruction two h2 _).2⟩
  left_inv t := by
    apply Subtype.ext
    apply Units.ext
    change conicPrivate two t.val + v = (t.val : R)
    calc
      _ = conicPrivate two t.val + conicPublic two t.val :=
        congrArg (fun z : R => conicPrivate two t.val + z) t.property.symm
      _ = _ := (conic_coordinate_recovery two t.val h2).1
  right_inv h := by
    apply Subtype.ext
    exact (conic_point_reconstruction two h2 _).1

/-- In finite rings this is the exact count underlying the uniform conditional law. -/
theorem conic_root_fiber_card (two : Rˣ) (h2 : (two : R) = 2) (v : R) :
    Nat.card {t : Rˣ // conicPublic two t = v} =
      Nat.card {h : R // h ^ 2 = v ^ 2 + 1} :=
  Nat.card_congr (conicRootFiberEquiv two h2 v)

/-- The unit test is constant on a fixed public fiber. -/
theorem conic_root_unit_iff (h v : R) (he : h ^ 2 = v ^ 2 + 1) :
    IsUnit h ↔ IsUnit (v ^ 2 + 1) := by
  rw [← he]
  exact (isUnit_pow_iff (by decide : (2 : ℕ) ≠ 0)).symm

end

#print axioms conic_coordinate_recovery
#print axioms conic_source_equation
#print axioms conic_point_reconstruction
#print axioms conicSourceEquiv
#print axioms conicRootFiberEquiv
#print axioms conic_root_fiber_card
#print axioms conic_root_unit_iff

end SemiprimeDiscussion
