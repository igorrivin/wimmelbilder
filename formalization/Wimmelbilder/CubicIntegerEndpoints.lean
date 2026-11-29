import Wimmelbilder.FourierImportance
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

set_option autoImplicit false

def cubicIntegerModel (u v z : ℤ) : ℤ := z * (z - 2 * u) * (z - 2 * v)

/-- The actual two positive factors give the endpoint gap, including when one is one. -/
theorem cubic_positive_pair_product (x y : ℤ) (hx : 1 ≤ x) (hy : 1 ≤ y)
    (hs : 10 ≤ x + y) : 9 ≤ x * y := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]

/-- The six actual integer endpoint values have alternating signs and magnitude at least nine. -/
theorem cubic_integer_endpoint_bounds (u v : ℤ)
    (hu : 1 ≤ u) (huv : u < v) (hv : 5 ≤ v) :
    cubicIntegerModel u v (-1) ≤ -9 ∧
    9 ≤ cubicIntegerModel u v 1 ∧
    9 ≤ cubicIntegerModel u v (2 * u - 1) ∧
    cubicIntegerModel u v (2 * u + 1) ≤ -9 ∧
    cubicIntegerModel u v (2 * v - 1) ≤ -9 ∧
    9 ≤ cubicIntegerModel u v (2 * v + 1) := by
  have h1 := cubic_positive_pair_product (2 * u + 1) (2 * v + 1)
    (by omega) (by omega) (by omega)
  have h2 := cubic_positive_pair_product (2 * u - 1) (2 * v - 1)
    (by omega) (by omega) (by omega)
  have h3 := cubic_positive_pair_product (2 * u - 1) (2 * v - 2 * u + 1)
    (by omega) (by omega) (by omega)
  have h4 := cubic_positive_pair_product (2 * u + 1) (2 * v - 2 * u - 1)
    (by omega) (by omega) (by omega)
  have h5 := cubic_positive_pair_product (2 * v - 1) (2 * v - 2 * u - 1)
    (by omega) (by omega) (by omega)
  have h6 := cubic_positive_pair_product (2 * v + 1) (2 * v - 2 * u + 1)
    (by omega) (by omega) (by omega)
  unfold cubicIntegerModel
  exact ⟨by nlinarith [h1], by nlinarith [h2], by nlinarith [h3],
    by nlinarith [h4], by nlinarith [h5], by nlinarith [h6]⟩

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def cubicShiftedModel (u v : ℤ) (t x : K) : K :=
  x * (x - (u : K)) * (x - (v : K)) + t

/-- Rescaling the actual cubic by two gives the integer model, with the shift retained. -/
theorem cubic_shifted_rescaling (u v z : ℤ) (t : K) :
    8 * cubicShiftedModel u v t ((z : K) / 2) =
      (cubicIntegerModel u v z : K) + 8 * t := by
  simp only [cubicShiftedModel, cubicIntegerModel, Int.cast_mul, Int.cast_sub,
    Int.cast_ofNat]
  ring

/-- Every shift of absolute value at most one retains a strict endpoint margin of one eighth.
This ordered-field statement applies to real values without importing analytic root machinery. -/
theorem cubic_shifted_endpoint_bounds (u v : ℤ) (t : K)
    (hu : 1 ≤ u) (huv : u < v) (hv : 5 ≤ v) (ht : |t| ≤ 1) :
    cubicShiftedModel u v t (-(1 / 2)) ≤ -(1 / 8) ∧
    1 / 8 ≤ cubicShiftedModel u v t (1 / 2) ∧
    1 / 8 ≤ cubicShiftedModel u v t ((u : K) - 1 / 2) ∧
    cubicShiftedModel u v t ((u : K) + 1 / 2) ≤ -(1 / 8) ∧
    cubicShiftedModel u v t ((v : K) - 1 / 2) ≤ -(1 / 8) ∧
    1 / 8 ≤ cubicShiftedModel u v t ((v : K) + 1 / 2) := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := cubic_integer_endpoint_bounds u v hu huv hv
  have hneg (z : ℤ) (hz : cubicIntegerModel u v z ≤ -9) :
      cubicShiftedModel u v t ((z : K) / 2) ≤ -(1 / 8) := by
    have hz' : (cubicIntegerModel u v z : K) ≤ -9 := by exact_mod_cast hz
    have hs := cubic_shifted_rescaling u v z t
    nlinarith [(abs_le.mp ht).2]
  have hpos (z : ℤ) (hz : 9 ≤ cubicIntegerModel u v z) :
      1 / 8 ≤ cubicShiftedModel u v t ((z : K) / 2) := by
    have hz' : (9 : K) ≤ (cubicIntegerModel u v z : K) := by exact_mod_cast hz
    have hs := cubic_shifted_rescaling u v z t
    nlinarith [(abs_le.mp ht).1]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · convert hneg (-1) h1 using 1; simp only [cubicShiftedModel]; push_cast; ring
  · simpa using hpos 1 h2
  · convert hpos (2 * u - 1) h3 using 1;
      simp only [cubicShiftedModel]; push_cast; ring
  · convert hneg (2 * u + 1) h4 using 1;
      simp only [cubicShiftedModel]; push_cast; ring
  · convert hneg (2 * v - 1) h5 using 1;
      simp only [cubicShiftedModel]; push_cast; ring
  · convert hpos (2 * v + 1) h6 using 1;
      simp only [cubicShiftedModel]; push_cast; ring

end OrderedField

#print axioms cubic_positive_pair_product
#print axioms cubic_integer_endpoint_bounds
#print axioms cubic_shifted_rescaling
#print axioms cubic_shifted_endpoint_bounds

end SemiprimeDiscussion
