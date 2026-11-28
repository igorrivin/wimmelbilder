import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.Group.Units.Basic
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact exponent reduction for degree-four characteristic-two jets.
The nilpotence premise is algebraic; no series data structure or running
time is asserted. In particular the reduction also applies to negative
integer exponents of the actual constructed unit. -/

theorem char_two_one_add_pow_eight {F : Type*} [CommRing F] [CharP F 2]
    (x : F) : (1+x)^8 = 1+x^8 := by
  calc
    (1+x)^8 = (((1+x)^2)^2)^2 := by ring
    _ = 1+x^8 := by
      simp only [CharTwo.add_sq, one_pow, ← pow_mul]

theorem fifth_nilpotent_one_add_pow_eight {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) : (1+x)^8 = 1 := by
  have he : x^8 = 0 := by
    calc
      x^8 = x^5*x^3 := by ring
      _ = 0 := by rw [hx, zero_mul]
  rw [char_two_one_add_pow_eight, he, add_zero]

/-- An actual unit for 1+x; its inverse is a fixed natural power. -/
def degreeFourJetUnit {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) : Fˣ where
  val := 1+x
  inv := (1+x)^7
  val_inv := by
    calc
      (1+x)*(1+x)^7 = (1+x)^8 := by ring
      _ = 1 := fifth_nilpotent_one_add_pow_eight x hx
  inv_val := by
    calc
      (1+x)^7*(1+x) = (1+x)^8 := by ring
      _ = 1 := fifth_nilpotent_one_add_pow_eight x hx

@[simp] theorem degree_four_jet_unit_val {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) : (degreeFourJetUnit x hx : F) = 1+x := rfl

/-- Linking the ring identity to any supplied actual unit with that
value avoids making a new choice of inverse in the application. -/
theorem fifth_nilpotent_unit_pow_eight {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) (u : Fˣ) (hu : (u : F) = 1+x) : u^8 = 1 := by
  apply Units.ext
  change (u : F)^8 = 1
  rw [hu]
  exact fifth_nilpotent_one_add_pow_eight x hx

/-- Exponent reduction is valid for every signed integer, in any
group with the supplied exponent-eight relation. -/
theorem exponent_eight_signed_reduction {G : Type*} [Group G]
    (u : G) (hu : u^8 = 1) (v : ℤ) : u^v = u^(v % 8) := by
  exact zpow_eq_zpow_emod' v hu

theorem degree_four_jet_signed_reduction {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) (v : ℤ) :
    (degreeFourJetUnit x hx)^v = (degreeFourJetUnit x hx)^(v % 8) := by
  exact exponent_eight_signed_reduction (degreeFourJetUnit x hx)
    (fifth_nilpotent_unit_pow_eight x hx (degreeFourJetUnit x hx) rfl) v

/-- The reduced signed exponent is an ordinary natural exponent below
eight, including when the original integer exponent is negative. -/
theorem degree_four_jet_bounded_natural_exponent
    {F : Type*} [CommRing F] [CharP F 2]
    (x : F) (hx : x^5 = 0) (v : ℤ) :
    (v % 8).toNat < 8 ∧
      (↑((degreeFourJetUnit x hx)^v) : F) = (1+x)^((v % 8).toNat) := by
  have hlo := Int.emod_nonneg v (by decide : (8 : ℤ) ≠ 0)
  have hhi := Int.emod_lt_of_pos v (by decide : (0 : ℤ) < 8)
  constructor
  · omega
  · rw [degree_four_jet_signed_reduction]
    have he : v % 8 = ((v % 8).toNat : ℤ) := by omega
    rw [he, zpow_natCast]
    change (1+x)^((v % 8).toNat) = (1+x)^((v % 8).toNat)
    rfl

#print axioms char_two_one_add_pow_eight
#print axioms fifth_nilpotent_one_add_pow_eight
#print axioms degreeFourJetUnit
#print axioms fifth_nilpotent_unit_pow_eight
#print axioms exponent_eight_signed_reduction
#print axioms degree_four_jet_signed_reduction
#print axioms degree_four_jet_bounded_natural_exponent

end SemiprimeDiscussion
