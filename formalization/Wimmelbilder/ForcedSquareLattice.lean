import Wimmelbilder.QuadraticFormNormRelations
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination

/-!
Actual integer operations for forcing a square divisor of a represented
quadratic-form value.  The discriminant root and a gcd certificate acquire
the form root; the quotient form's discriminant and pullback are derived.
The last claim concerns only a determinant-one substitution, not the
nonunimodular square-index pullback.  Ideal-class interpretation, reduction,
source distributions and bit costs remain ordinary.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- A linear congruence correction lifts the actual discriminant square
from modulus `4*s` to modulus `4*s^2`, for composite `s` as well. -/
theorem forced_square_composite_lift
    (b₀ D s c k l : ℤ)
    (hroot : b₀ ^ 2 - D = 4 * s * c)
    (hlift : b₀ * k + c = s * l) :
    (b₀ + 2 * s * k) ^ 2 - D = 4 * s ^ 2 * (l + k ^ 2) := by
  linear_combination hroot + 4 * s * hlift

/-- An actual discriminant square and the integer gcd gate construct
a root of the form modulo `s^2`; that form root is not an input. -/
theorem forced_square_discriminant_root
    (a b c s δ : ℤ)
    (hcop : Int.gcd (2 * a) s = 1)
    (hroot : s ^ 2 ∣ δ ^ 2 - (b ^ 2 - 4 * a * c)) :
    ∃ r c' : ℤ,
      quadraticFormValue a b c (r, 1) = s ^ 2 * c' ∧
      s ^ 2 ∣ 2 * a * r + b - δ := by
  have hi : IsCoprime (2 * a) (s ^ 2) :=
    (Int.isCoprime_iff_gcd_eq_one.mpr hcop).pow_right (n := 2)
  obtain ⟨ai, v, hi⟩ := hi
  let r := ai * (δ - b)
  have hlinear : 2 * a * r + b = δ - s ^ 2 * v * (δ - b) := by
    dsimp [r]
    linear_combination (δ - b) * hi
  obtain ⟨w, hw⟩ := hroot
  have hscaled : s ^ 2 ∣ 4 * a * quadraticFormValue a b c (r, 1) := by
    refine ⟨w - v * (δ - b) * (2 * a * r + b + δ), ?_⟩
    simp only [quadraticFormValue, one_pow, mul_one]
    linear_combination hw + (2 * a * r + b + δ) * hlinear
  have hcancel : IsCoprime (s ^ 2) (4 * a) := by
    refine ⟨4 * a * ai * v + s ^ 2 * v ^ 2, a * ai ^ 2, ?_⟩
    have hi2 := congrArg (fun z : ℤ => z ^ 2) hi
    linear_combination hi2
  obtain ⟨c', hc'⟩ := hcancel.dvd_of_dvd_mul_left hscaled
  refine ⟨r, c', hc', ?_⟩
  refine ⟨-v * (δ - b), ?_⟩
  linear_combination hlinear

/-- The acquired value quotient gives the actual discriminant-preserving
form and its square-index pullback, including all mixed coefficients. -/
theorem forced_square_quotient_form
    {R : Type*} [CommRing R] (a b c s r c' x y : R)
    (hvalue : quadraticFormValue a b c (r, 1) = s ^ 2 * c') :
    (2 * a * r + b) ^ 2 - 4 * (a * s ^ 2) * c' = b ^ 2 - 4 * a * c ∧
      quadraticFormValue a b c (s ^ 2 * x + r * y, y) =
        s ^ 2 * quadraticFormValue (a * s ^ 2) (2 * a * r + b) c' (x, y) := by
  simp only [quadraticFormValue, one_pow, mul_one] at hvalue ⊢
  constructor
  · linear_combination 4 * a * hvalue
  · linear_combination y ^ 2 * hvalue

/-- A literal determinant-one integer substitution preserves a
primitive coordinate pair.  No reduction or primitiveness conclusion
is assumed for the square-index pullback. -/
theorem forced_square_unimodular_primitive
    (p q r s x y : ℤ) (hdet : p * s - q * r = 1)
    (hprimitive : Int.gcd x y = 1) :
    Int.gcd (p * x + q * y) (r * x + s * y) = 1 := by
  obtain ⟨u, v, huv⟩ := Int.isCoprime_iff_gcd_eq_one.mpr hprimitive
  apply Int.isCoprime_iff_gcd_eq_one.mp
  refine ⟨u * s - v * r, v * p - u * q, ?_⟩
  linear_combination (u * x + v * y) * hdet + huv

/-- Changing the representative of the same root modulo `s^2` gives
the actual sheared quotient form, rather than a new independent form. -/
theorem forced_square_residue_shear
    {R : Type*} [CommRing R] (a b c s r c' t x y : R)
    (hvalue : quadraticFormValue a b c (r, 1) = s ^ 2 * c') :
    let cnew := c' + (2 * a * r + b) * t + a * s ^ 2 * t ^ 2
    quadraticFormValue a b c (r + s ^ 2 * t, 1) = s ^ 2 * cnew ∧
      quadraticFormValue (a * s ^ 2) (2 * a * (r + s ^ 2 * t) + b)
          cnew (x, y) =
        quadraticFormValue (a * s ^ 2) (2 * a * r + b) c' (x + t * y, y) := by
  dsimp only
  simp only [quadraticFormValue, one_pow, mul_one] at hvalue ⊢
  constructor
  · linear_combination hvalue
  · ring

#print axioms forced_square_composite_lift
#print axioms forced_square_discriminant_root
#print axioms forced_square_quotient_form
#print axioms forced_square_unimodular_primitive
#print axioms forced_square_residue_shear

end SemiprimeDiscussion
