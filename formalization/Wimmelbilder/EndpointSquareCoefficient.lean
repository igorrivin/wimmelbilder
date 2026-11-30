import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! The actual square-coefficient endpoint equation supplies a square root
of the anchor atom. Its normalized products are expressed in the original
unit list. Field signature, norms, integrality interpretation, acquisition
cost and private-root laws remain ordinary source statements. -/

section FieldIdentities

variable {I K : Type*} [DecidableEq I] [Field K]

def endpointSquareH (s : Finset I) (w : I → K) (α : K) : K :=
  ∏ i ∈ s, (w i - α)

def endpointSquareU (s : Finset I) (w : I → K) (α : K) : K :=
  ∏ i ∈ s, ((w i - α) / (1 - α))

def endpointSquareRoot (s : Finset I) (w : I → K) (c α : K) : K :=
  (c * endpointSquareH s w α)⁻¹

omit [DecidableEq I] in
/-- The actual polynomial root gives a legal denominator and the displayed
anchor square root; no square identity is supplied as a premise. -/
theorem endpoint_square_coefficient_root
    (s : Finset I) (w : I → K) (c α : K) (hc : c ≠ 0)
    (hroot : 1 + c ^ 2 * (α - 1) * (endpointSquareH s w α) ^ 2 = 0) :
    c * endpointSquareH s w α ≠ 0 ∧
      endpointSquareRoot s w c α ≠ 0 ∧
      (endpointSquareRoot s w c α) ^ 2 = 1 - α := by
  have hH : endpointSquareH s w α ≠ 0 := by
    intro hz
    simp [hz] at hroot
  have hden : c * endpointSquareH s w α ≠ 0 := mul_ne_zero hc hH
  have hclear : (c * endpointSquareH s w α) ^ 2 * (1 - α) = 1 := by
    linear_combination -hroot
  refine ⟨hden, inv_ne_zero hden, ?_⟩
  dsimp only [endpointSquareRoot]
  apply mul_left_cancel₀ (pow_ne_zero 2 hden)
  calc
    (c * endpointSquareH s w α) ^ 2 *
        ((c * endpointSquareH s w α)⁻¹) ^ 2 = 1 := by
      rw [← mul_pow, mul_inv_cancel₀ hden, one_pow]
    _ = (c * endpointSquareH s w α) ^ 2 * (1 - α) := hclear.symm

omit [DecidableEq I] in
/-- Both product identities come from the actual finite list. In particular
the helper c*b has the old product squareclass, with a written square. -/
theorem endpoint_square_coefficient_products
    (s : Finset I) (w : I → K) (c α : K) (hc : c ≠ 0)
    (hroot : 1 + c ^ 2 * (α - 1) * (endpointSquareH s w α) ^ 2 = 0) :
    c * (endpointSquareRoot s w c α) ^ (2 * s.card + 1) *
        endpointSquareU s w α = 1 ∧
      (c * endpointSquareRoot s w c α) * endpointSquareU s w α =
        (((endpointSquareRoot s w c α)⁻¹) ^ s.card) ^ 2 := by
  let b := endpointSquareRoot s w c α
  obtain ⟨hden, hb, hsquare⟩ :=
    endpoint_square_coefficient_root s w c α hc hroot
  change b ≠ 0 at hb
  change b ^ 2 = 1 - α at hsquare
  have ha : 1 - α ≠ 0 := hsquare ▸ pow_ne_zero 2 hb
  have hcbH : c * b * endpointSquareH s w α = 1 := by
    calc
      c * b * endpointSquareH s w α =
          (c * endpointSquareH s w α) * b := by ring
      _ = 1 := mul_inv_cancel₀ hden
  have hU : endpointSquareU s w α * (b ^ 2) ^ s.card =
      endpointSquareH s w α := by
    calc
      endpointSquareU s w α * (b ^ 2) ^ s.card =
          ∏ i ∈ s, (((w i - α) / (1 - α)) * b ^ 2) := by
        simp only [endpointSquareU, Finset.prod_mul_distrib, Finset.prod_const]
      _ = endpointSquareH s w α := by
        apply Finset.prod_congr rfl
        intro i hi
        rw [hsquare, div_mul_cancel₀ _ ha]
  have hfirst : c * b ^ (2 * s.card + 1) * endpointSquareU s w α = 1 := by
    calc
      c * b ^ (2 * s.card + 1) * endpointSquareU s w α =
          c * b * (endpointSquareU s w α * (b ^ 2) ^ s.card) := by
        rw [pow_add, pow_one, pow_mul]
        ring
      _ = c * b * endpointSquareH s w α := by rw [hU]
      _ = 1 := hcbH
  refine ⟨hfirst, ?_⟩
  change (c * b) * endpointSquareU s w α = ((b⁻¹) ^ s.card) ^ 2
  apply mul_left_cancel₀ (pow_ne_zero (2 * s.card) hb)
  calc
    b ^ (2 * s.card) * ((c * b) * endpointSquareU s w α) =
        c * b ^ (2 * s.card + 1) * endpointSquareU s w α := by
      rw [pow_add, pow_one]
      ring
    _ = 1 := hfirst
    _ = b ^ (2 * s.card) * ((b⁻¹) ^ s.card) ^ 2 := by
      rw [← pow_mul, Nat.mul_comm s.card 2, ← mul_pow,
        mul_inv_cancel₀ hb, one_pow]

omit [DecidableEq I] in
/-- The acquired v=c*b satisfies the literal monic integral-model equation
when the source coefficients are integers. Only its field identity is formalized. -/
theorem endpoint_square_coefficient_integral_equation
    (s : Finset I) (w : I → K) (c α : K) (hc : c ≠ 0)
    (hroot : 1 + c ^ 2 * (α - 1) * (endpointSquareH s w α) ^ 2 = 0) :
    let v := c * endpointSquareRoot s w c α
    v * (∏ i ∈ s, (v ^ 2 + c ^ 2 * (w i - 1))) = c ^ (2 * s.card) := by
  let b := endpointSquareRoot s w c α
  obtain ⟨hden, _, hsquare⟩ :=
    endpoint_square_coefficient_root s w c α hc hroot
  change b ^ 2 = 1 - α at hsquare
  have hcbH : c * b * endpointSquareH s w α = 1 := by
    calc
      c * b * endpointSquareH s w α =
          (c * endpointSquareH s w α) * b := by ring
      _ = 1 := mul_inv_cancel₀ hden
  change (c * b) * (∏ i ∈ s, ((c * b) ^ 2 + c ^ 2 * (w i - 1))) = _
  have heach (i : I) : (c * b) ^ 2 + c ^ 2 * (w i - 1) =
      c ^ 2 * (w i - α) := by
    rw [mul_pow, hsquare]
    ring
  calc
    (c * b) * (∏ i ∈ s, ((c * b) ^ 2 + c ^ 2 * (w i - 1))) =
        (c * b) * (∏ i ∈ s, (c ^ 2 * (w i - α))) := by
      simp only [heach]
    _ = c ^ (2 * s.card) * (c * b * endpointSquareH s w α) := by
      rw [Finset.prod_mul_distrib, Finset.prod_const, pow_mul]
      dsimp only [endpointSquareH]
      ring
    _ = c ^ (2 * s.card) := by rw [hcbH, mul_one]

end FieldIdentities

/-- The actual product calibration squares without any root oracle or
factorization premise. It applies directly in the residue ring. -/
theorem endpoint_square_coefficient_calibration
    {I R : Type*} [DecidableEq I] [CommRing R]
    (s : Finset I) (r : I → R) (c : R)
    (hcal : c * (∏ i ∈ s, r i) = 1) :
    c ^ 2 * (∏ i ∈ s, (r i) ^ 2) = 1 := by
  rw [Finset.prod_pow, ← mul_pow, hcal, one_pow]

#print axioms endpoint_square_coefficient_root
#print axioms endpoint_square_coefficient_products
#print axioms endpoint_square_coefficient_integral_equation
#print axioms endpoint_square_coefficient_calibration

end SemiprimeDiscussion
