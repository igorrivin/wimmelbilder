import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

section RingIdentities
variable {R : Type*} [CommRing R]

def cubicSquarePlus (a r s x : R) : R := a * x ^ 3 + r * x ^ 2 + s * x + 1
def cubicSquareMinus (a r s x : R) : R := -a * x ^ 3 + r * x ^ 2 - s * x + 1
def cubicSquareSextic (a c x : R) : R := a ^ 2 * x ^ 6 + c * x ^ 2 - 1

/-- The two literal cubic factors give the actual square-construction sextic. -/
theorem cubic_square_factorization (a r s c x : R)
    (hr : r ^ 2 = 2 * a * s) (hc : c = s ^ 2 - 2 * r) :
    cubicSquarePlus a r s x * cubicSquareMinus a r s x =
      -cubicSquareSextic a c x := by
  unfold cubicSquarePlus cubicSquareMinus cubicSquareSextic
  calc
    _ = -a ^ 2 * x ^ 6 + (r ^ 2 - 2 * a * s) * x ^ 4 +
        (2 * r - s ^ 2) * x ^ 2 + 1 := by ring
    _ = _ := by rw [hr, hc]; ring

/-- The literal readout numerator differs from a square by the actual cubic equation. -/
theorem cubic_square_polynomial_defect (a r s c x : R)
    (hr : r ^ 2 = 2 * a * s) (hc : c = s ^ 2 - 2 * r) :
    (x ^ 2 + c + r) ^ 2 - (x ^ 2 + c) * (x + s) ^ 2 =
      -2 * s * (x ^ 3 + c * x - a) := by
  calc
    _ = -2 * s * (x ^ 3 + c * x - a) +
        (c + 2 * r - s ^ 2) * (x ^ 2 + c) + (r ^ 2 - 2 * a * s) := by ring
    _ = _ := by rw [hc, hr]; ring

def cubicSquareR (t : R) : R := 6 * t
def cubicSquareS (A t : R) : R := 6 * A * t ^ 2
def cubicSquareC (A t : R) : R := 36 * A ^ 2 * t ^ 4 - 12 * t

/-- The initialized integer polynomials satisfy the cross-multiplied equations. -/
theorem cubic_square_integer_parameters (A t : R) :
    A * cubicSquareR t ^ 2 = 6 * cubicSquareS A t ∧
      cubicSquareC A t = cubicSquareS A t ^ 2 - 2 * cubicSquareR t := by
  unfold cubicSquareR cubicSquareS cubicSquareC
  constructor <;> ring

/-- The literal coefficient equations imply the public modular square identity. -/
theorem cubic_square_modular_identity (u r s c σ : R)
    (hr : r ^ 2 = 2 * u * σ * s)
    (hcσ : c = σ - u ^ 2) (hcr : c = s ^ 2 - 2 * r) :
    (r + σ) ^ 2 = σ * (u + s) ^ 2 := by
  calc
    _ = σ * (u + s) ^ 2 + σ * (c - (s ^ 2 - 2 * r)) +
        (r ^ 2 - 2 * u * σ * s) := by rw [hcσ]; ring
    _ = _ := by rw [hcr, hr]; ring

end RingIdentities

section FieldIdentities
variable {K : Type*} [Field K]

/-- Actual specialization a=3/A, with its denominator guarded. -/
theorem cubic_square_field_parameters (A t : K) (hA : A ≠ 0) :
    cubicSquareR t ^ 2 = 2 * (3 / A) * cubicSquareS A t ∧
      cubicSquareC A t = cubicSquareS A t ^ 2 - 2 * cubicSquareR t := by
  have h := cubic_square_integer_parameters A t
  constructor
  · calc
      _ = (6 * cubicSquareS A t) / A :=
        (eq_div_iff hA).mpr (by simpa only [mul_comm] using h.1)
      _ = _ := by ring
  · exact h.2

/-- The initialized coefficients therefore give the actual cubic factorization. -/
theorem cubic_square_initialized_factorization (A t x : K) (hA : A ≠ 0) :
    cubicSquarePlus (3 / A) (cubicSquareR t) (cubicSquareS A t) x *
      cubicSquareMinus (3 / A) (cubicSquareR t) (cubicSquareS A t) x =
      -cubicSquareSextic (3 / A) (cubicSquareC A t) x := by
  obtain ⟨hr, hc⟩ := cubic_square_field_parameters A t hA
  exact cubic_square_factorization _ _ _ _ _ hr hc

/-- At a root of the actual cubic, the explicit rational function is a square root. -/
theorem cubic_square_at_cubic_root (a r s c x : K)
    (hr : r ^ 2 = 2 * a * s) (hc : c = s ^ 2 - 2 * r)
    (hx : x ^ 3 + c * x = a) (hden : x + s ≠ 0) :
    ((x ^ 2 + c + r) / (x + s)) ^ 2 = x ^ 2 + c := by
  have h := cubic_square_polynomial_defect a r s c x hr hc
  rw [hx, sub_self, mul_zero] at h
  rw [div_pow, sub_eq_zero.mp h]
  exact mul_div_cancel_right₀ (x ^ 2 + c) (pow_ne_zero 2 hden)

/-- The readout divides only by the explicitly guarded public denominator. -/
theorem cubic_square_quotient_readout (u r s c σ : K)
    (hr : r ^ 2 = 2 * u * σ * s)
    (hcσ : c = σ - u ^ 2) (hcr : c = s ^ 2 - 2 * r)
    (hden : u + s ≠ 0) :
    ((r + σ) / (u + s)) ^ 2 = σ := by
  rw [div_pow, cubic_square_modular_identity u r s c σ hr hcσ hcr]
  exact mul_div_cancel_right₀ σ (pow_ne_zero 2 hden)

/-- A zero readout denominator at a nonzero square forces the cubic derivative to vanish. -/
theorem cubic_square_bad_denominator (u r s c σ : K)
    (hr : r ^ 2 = 2 * u * σ * s)
    (hcσ : c = σ - u ^ 2) (hcr : c = s ^ 2 - 2 * r)
    (hσ : σ ≠ 0) (hden : u + s = 0) :
    3 * u ^ 2 + c = 0 := by
  have hid := cubic_square_modular_identity u r s c σ hr hcσ hcr
  rw [hden, zero_pow (by decide : (2 : ℕ) ≠ 0), mul_zero] at hid
  have hrs : r + σ = 0 := (sq_eq_zero_iff).mp hid
  have hs : s = -u := by
    calc
      s = (u + s) - u := by ring
      _ = -u := by rw [hden]; ring
  have hrv : r = -σ := by
    calc
      r = (r + σ) - σ := by ring
      _ = -σ := by rw [hrs]; ring
  have hz : σ * (3 * u ^ 2 + c) = 0 := by
    calc
      _ = r ^ 2 - 2 * u * σ * s := by rw [hcσ, hs, hrv]; ring
      _ = 0 := by rw [hr]; ring
  exact (mul_eq_zero.mp hz).resolve_left hσ

def cubicSquareY (t : K) : K := ((t - 1) ^ 2 + 1) / 2
def cubicSquareV (t : K) : K := t ^ 2 / 2
def cubicSquareW (t : K) : K := t * cubicSquareY t

/-- A concrete one-parameter initializer supplies both actual construction equations. -/
theorem cubic_square_one_parameter_initializer (u t : K) (h2 : (2 : K) ≠ 0) :
    (u ^ 2 * cubicSquareW t) ^ 2 =
        2 * u * (u ^ 2 * cubicSquareY t ^ 2) * (u * cubicSquareV t) ∧
      u ^ 2 * cubicSquareY t ^ 2 - u ^ 2 =
        (u * cubicSquareV t) ^ 2 - 2 * (u ^ 2 * cubicSquareW t) := by
  unfold cubicSquareW cubicSquareY cubicSquareV
  constructor
  · field_simp [h2]
  · field_simp [h2]
    ring

end FieldIdentities

#print axioms cubic_square_factorization
#print axioms cubic_square_polynomial_defect
#print axioms cubic_square_integer_parameters
#print axioms cubic_square_modular_identity
#print axioms cubic_square_field_parameters
#print axioms cubic_square_initialized_factorization
#print axioms cubic_square_at_cubic_root
#print axioms cubic_square_quotient_readout
#print axioms cubic_square_bad_denominator
#print axioms cubic_square_one_parameter_initializer

end SemiprimeDiscussion
