import Wimmelbilder.QuadraticNormCoordinates

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! A simple root of a norm form acquires the denominator inverse.
The final domain statement concerns a common ring of definition;
it does not posit a characteristic-zero field map into a finite ring.
Polynomial/source acquisition and probabilistic consequences remain
ordinary. -/

section RingCertificate
variable {R : Type*} [CommRing R]

def normBezoutDenominatorInverse (A p q a b : R) : R :=
  A * q * a ^ 2 + 2 * p * a * b + q * b ^ 2

/-- Squaring the literal Bezout combination exposes an actual
denominator inverse when the norm form vanishes. -/
theorem norm_bezout_square_identity (A p q a b : R) :
    q * normBezoutDenominatorInverse A p q a b +
      (p ^ 2 - A * q ^ 2) * a ^ 2 = (p * a + q * b) ^ 2 := by
  unfold normBezoutDenominatorInverse
  ring

/-- The square equation and an acquired Bezout combination force q
to be a unit, with the displayed inverse and an actual public root.
No denominator-unit premise is supplied. -/
theorem norm_unit_denominator_from_bezout (A p q a b : R)
    (hsquare : p ^ 2 = A * q ^ 2) (hbezout : p * a + q * b = 1) :
    q * normBezoutDenominatorInverse A p q a b = 1 ∧
    IsUnit q ∧ (p * normBezoutDenominatorInverse A p q a b) ^ 2 = A := by
  have hi := norm_bezout_square_identity A p q a b
  rw [hsquare, sub_self, zero_mul, add_zero, hbezout, one_pow] at hi
  refine ⟨hi, ?_, ?_⟩
  · exact ⟨⟨q, normBezoutDenominatorInverse A p q a b, hi,
      by simpa only [mul_comm] using hi⟩, rfl⟩
  · calc
      (p * normBezoutDenominatorInverse A p q a b) ^ 2 =
          p ^ 2 * normBezoutDenominatorInverse A p q a b ^ 2 := by ring
      _ = A * (q * normBezoutDenominatorInverse A p q a b) ^ 2 := by
        rw [hsquare]
        ring
      _ = A := by rw [hi]; ring

/-- A unit value of the actual differentiated norm expression
supplies the Bezout coefficients. Its explicit inverse then yields
the denominator unit and the public square root. -/
theorem norm_simple_root_denominator (A p q Aprime pprime qprime dinv : R)
    (hsquare : p ^ 2 = A * q ^ 2)
    (hderivative : (2 * p * pprime - Aprime * q ^ 2 - 2 * A * q * qprime) * dinv = 1) :
    let a := 2 * pprime * dinv
    let b := (-Aprime * q - 2 * A * qprime) * dinv
    q * normBezoutDenominatorInverse A p q a b = 1 ∧
      IsUnit q ∧ (p * normBezoutDenominatorInverse A p q a b) ^ 2 = A := by
  dsimp only
  apply norm_unit_denominator_from_bezout A p q _ _ hsquare
  calc
    _ = (2 * p * pprime - Aprime * q ^ 2 - 2 * A * q * qprime) * dinv := by ring
    _ = 1 := hderivative

end RingCertificate

/-- Two roots in a common integral domain differ by one global sign.
Any shared ring map preserves that sign; independently selecting
different signs at residue factors is not a conclusion of extraction. -/
theorem norm_planted_hom_same_sign {K R : Type*}
    [CommRing K] [IsDomain K] [CommRing R]
    (phi : K →+* R) (A x y : K) (hx : x ^ 2 = A) (hy : y ^ 2 = A) :
    (x = y ∧ phi x = phi y) ∨ (x = -y ∧ phi x = -phi y) := by
  have hprod : (x - y) * (x + y) = 0 := by
    calc
      (x - y) * (x + y) = x ^ 2 - y ^ 2 := by ring
      _ = 0 := by rw [hx, hy, sub_self]
  rcases mul_eq_zero.mp hprod with hminus | hplus
  · have hxy : x = y := sub_eq_zero.mp hminus
    exact Or.inl ⟨hxy, congrArg phi hxy⟩
  · have hxy : x = -y := eq_neg_of_add_eq_zero_left hplus
    refine Or.inr ⟨hxy, ?_⟩
    rw [hxy, map_neg]

#print axioms norm_bezout_square_identity
#print axioms norm_unit_denominator_from_bezout
#print axioms norm_simple_root_denominator
#print axioms norm_planted_hom_same_sign

end SemiprimeDiscussion
