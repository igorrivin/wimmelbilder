import Wimmelbilder.CommonValueBinaryForm
import Mathlib.RingTheory.Norm.Defs

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! The elementary principal-anchor compiler for the literal square
target. The homogeneous value and an acquired inverse produce the
integer quotient; the ring identity then constructs an integral unit
candidate. The final norm corollary has explicit norm hypotheses.
No prime supply, source frequency, or number-field norm formula is
asserted in this finite algebra module. -/

/-- Homogenization in coefficient order: `h 0` is the constant
coefficient and `h 1` is the linear coefficient. -/
def principalAnchorBinaryValue {R : Type*} [CommRing R]
    (h : ℕ → R) (d : ℕ) (x y : R) : R :=
  commonBinaryValue h d y x

private theorem principal_anchor_binary_tail {R : Type*} [CommRing R]
    (h : ℕ → R) (d : ℕ) (hd : 2 ≤ d) (x y : R) :
    principalAnchorBinaryValue h d x y =
      h 0 * y ^ d + h 1 * y ^ (d - 1) * x +
        x ^ 2 * ∑ j ∈ Finset.range (d - 1),
          h (j + 2) * y ^ (d - (j + 2)) * x ^ j := by
  unfold principalAnchorBinaryValue commonBinaryValue
  rw [show d + 1 = 2 + (d - 1) by omega, Finset.sum_range_add]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero,
    Nat.sub_zero, pow_zero, mul_one, zero_add, pow_one]
  rw [Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro j _hj
  rw [show 2 + j = j + 2 by omega, pow_add]
  ring

/-- The actual homogeneous target forces the coefficient divisibility.
The inverse of `b` is supplied as a literal Bezout certificate. -/
theorem principal_anchor_linear_divisibility
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (P b c bi bp : ℤ) (hP : P ≠ 0)
    (hzero : h 0 = P) (hunit : b * bi + P * bp = 1)
    (hvalue : principalAnchorBinaryValue h d (P * c) b = P ^ 2) :
    P ∣ b + c * h 1 := by
  let T := ∑ j ∈ Finset.range (d - 1),
    h (j + 2) * b ^ (d - (j + 2)) * (P * c) ^ j
  have he := principal_anchor_binary_tail h d hd (P * c) b
  rw [hzero, hvalue] at he
  have hcancel : b ^ (d - 1) * (b + c * h 1) + P * c ^ 2 * T = P := by
    apply mul_left_cancel₀ hP
    have hd' : d - 1 + 1 = d := by omega
    have hb : b ^ d = b ^ (d - 1) * b := by rw [← pow_succ, hd']
    calc
      P * (b ^ (d - 1) * (b + c * h 1) + P * c ^ 2 * T) =
          P * b ^ d + h 1 * b ^ (d - 1) * (P * c) + (P * c) ^ 2 * T := by
            rw [hb]
            ring
      _ = P ^ 2 := by simpa only [T] using he.symm
      _ = P * P := by ring
  have hlin : P ∣ (b + c * h 1) * b ^ (d - 1) := by
    refine ⟨1 - c ^ 2 * T, ?_⟩
    nlinarith only [hcancel]
  have hu : Int.ModEq P (b * bi) 1 := by
    apply Int.modEq_iff_dvd.mpr
    exact ⟨bp, by linarith only [hunit]⟩
  have hp := hu.pow (d - 1)
  rw [Int.modEq_iff_dvd] at hp
  simp only [one_pow, mul_pow] at hp
  obtain ⟨w, hw⟩ := hp
  obtain ⟨z, hz⟩ := hlin
  refine ⟨z * bi ^ (d - 1) + (b + c * h 1) * w, ?_⟩
  calc
    b + c * h 1 = (b + c * h 1) *
        (b ^ (d - 1) * bi ^ (d - 1) + P * w) := by
          have hh : b ^ (d - 1) * bi ^ (d - 1) + P * w = 1 := by
            linarith only [hw]
          rw [hh, mul_one]
    _ = ((b + c * h 1) * b ^ (d - 1)) * bi ^ (d - 1) +
        P * ((b + c * h 1) * w) := by ring
    _ = P * (z * bi ^ (d - 1) + (b + c * h 1) * w) := by rw [hz]; ring

/-- The quotient is acquired from the homogeneous value, rather than
being assumed as an additional divisibility premise. -/
theorem principal_anchor_acquired_quotient
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (P b c bi bp : ℤ) (hP : P ≠ 0)
    (hzero : h 0 = P) (hunit : b * bi + P * bp = 1)
    (hvalue : principalAnchorBinaryValue h d (P * c) b = P ^ 2) :
    ∃ t : ℤ, b + c * h 1 = P * t :=
  principal_anchor_linear_divisibility h d hd P b c bi bp hP hzero hunit hvalue

/-- The literal square-denominator certificate works in any
commutative ring, including a composite residue ring. -/
theorem principal_anchor_square_certificate
    {R : Type*} [CommRing R] (α Q Rtail P f1 b c t : R)
    (hroot : α * Q = -P) (htail : Q = f1 + α * Rtail)
    (hquotient : b + c * f1 = P * t) :
    α ^ 2 * (t * Q - c * Rtail) = P * c - b * α := by
  calc
    α ^ 2 * (t * Q - c * Rtail) =
        (α * Q) * (α * t - c) + α * c * f1 := by rw [htail]; ring
    _ = (-P) * (α * t - c) + α * c * f1 := by rw [hroot]
    _ = P * c - α * (P * t - c * f1) := by ring
    _ = P * c - b * α := by rw [← hquotient]; ring

/-- The acquired integer quotient and the ring certificate are linked
through an actual coefficient homomorphism. -/
theorem principal_anchor_integral_compiler
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (P b c bi bp : ℤ) (hP : P ≠ 0)
    (hzero : h 0 = P) (hunit : b * bi + P * bp = 1)
    (hvalue : principalAnchorBinaryValue h d (P * c) b = P ^ 2)
    {R : Type*} [CommRing R] (φ : ℤ →+* R) (α Q Rtail : R)
    (hroot : α * Q = -φ P) (htail : Q = φ (h 1) + α * Rtail) :
    ∃ t : ℤ, b + c * h 1 = P * t ∧
      α ^ 2 * (φ t * Q - φ c * Rtail) = φ (P * c) - φ b * α := by
  obtain ⟨t, ht⟩ := principal_anchor_acquired_quotient
    h d hd P b c bi bp hP hzero hunit hvalue
  refine ⟨t, ht, ?_⟩
  have ht' : φ b + φ c * φ (h 1) = φ P * φ t := by
    simpa only [map_add, map_mul] using congrArg φ ht
  simpa only [map_mul] using principal_anchor_square_certificate
    α Q Rtail (φ P) (φ (h 1)) (φ b) (φ c) (φ t) hroot htail ht'

/-- In a finite free algebra over a domain, the certificate and the two
actual norm values make the constructed element a norm-one unit. -/
theorem principal_anchor_norm_one_unit
    {A S : Type*} [CommRing A] [IsDomain A] [CommRing S] [Algebra A S]
    [Module.Free A S] [Module.Finite A S]
    (α η target : S) (P : A) (hP : P ≠ 0)
    (hcertificate : α ^ 2 * η = target)
    (hαnorm : Algebra.norm A (α ^ 2) = P ^ 2)
    (htargetnorm : Algebra.norm A target = P ^ 2) :
    Algebra.norm A η = 1 ∧ IsUnit η := by
  have hn := congrArg (Algebra.norm A) hcertificate
  rw [map_mul, hαnorm, htargetnorm] at hn
  have hnorm : Algebra.norm A η = 1 := by
    apply mul_left_cancel₀ (pow_ne_zero 2 hP)
    simpa only [mul_one] using hn
  refine ⟨hnorm, ?_⟩
  have hdet : IsUnit (LinearMap.det (Algebra.lmul A S η)) := by
    change IsUnit (Algebra.norm A η)
    rw [hnorm]
    exact isUnit_one
  have hlmul : IsUnit (Algebra.lmul A S η) :=
    (LinearMap.isUnit_iff_isUnit_det _).mpr hdet
  exact (Algebra.lmul_isUnit_iff (R := A)).mp hlmul

#print axioms principal_anchor_binary_tail
#print axioms principal_anchor_linear_divisibility
#print axioms principal_anchor_acquired_quotient
#print axioms principal_anchor_square_certificate
#print axioms principal_anchor_integral_compiler
#print axioms principal_anchor_norm_one_unit

end SemiprimeDiscussion
