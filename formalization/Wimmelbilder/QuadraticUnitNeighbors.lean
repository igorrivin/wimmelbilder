import Wimmelbilder.MixedQuadraticNorm
import Mathlib.Data.Int.GCD

namespace SemiprimeDiscussion

set_option autoImplicit false

section Ring
variable {R : Type*} [CommRing R]

/-- The literal base quadratic after translating its first linear factor. -/
def neighborQuadratic (c x : R) : R := x ^ 2 + c * x + 1

/-- The proposed neighbor, with both original linear-factor offsets retained. -/
def neighborShiftedQuadratic (c a b x : R) : R :=
  (x + a) * (x + c + b) + 1

/-- The explicit resultant expression for the two monic quadratics. -/
def neighborResultant (c a b : R) : R :=
  (a + b) ^ 2 + a * b * (c + b) * (a - c)

theorem neighbor_shifted_remainder (c a b x : R) :
    neighborShiftedQuadratic c a b x =
      neighborQuadratic c x + (a + b) * x + a * (c + b) := by
  simp only [neighborShiftedQuadratic, neighborQuadratic]
  ring

/-- The actual linear remainder has the displayed resultant as its norm. -/
theorem neighbor_resultant_norm (c a b : R) :
    neighborResultant c a b = mixedPairNorm c 1 (a * (c + b), a + b) := by
  simp only [neighborResultant, mixedPairNorm]
  ring

/-- At both roots of the base, the product of the actual neighbor values
    is the explicit resultant; no norm/product identity is assumed. -/
theorem neighbor_resultant_root_product (c a b r s : R)
    (hs : r + s = -c) (hp : r * s = 1) :
    neighborShiftedQuadratic c a b r * neighborShiftedQuadratic c a b s =
      neighborResultant c a b := by
  have hr : neighborQuadratic c r = 0 := by
    calc
      _ = r * (r + s + c) + (1 - r * s) := by
        simp only [neighborQuadratic]; ring
      _ = 0 := by rw [hs, hp]; ring
  have hs' : neighborQuadratic c s = 0 := by
    calc
      _ = s * (r + s + c) + (1 - r * s) := by
        simp only [neighborQuadratic]; ring
      _ = 0 := by rw [hs, hp]; ring
  rw [neighbor_shifted_remainder, neighbor_shifted_remainder, hr, hs']
  calc
    _ = mixedPairEval (a * (c + b), a + b) r *
        mixedPairEval (a * (c + b), a + b) s := by
      simp only [mixedPairEval]; ring
    _ = _ := by
      rw [mixed_pair_root_product c 1 r s _ hs hp, neighbor_resultant_norm]

/-- An actual scalar inverse of the norm gives explicit inverse coordinates
    in the quadratic algebra, including over rings with zero divisors. -/
theorem neighbor_conjugate_inverse (c u v e : R)
    (he : e * mixedPairNorm c 1 (v, u) = 1) :
    mixedPairMul c 1 (v, u) (e * (v - c * u), -(e * u)) = (1, 0) := by
  apply Prod.ext
  · change v * (e * (v - c * u)) - 1 * u * -(e * u) = 1
    calc
      _ = e * mixedPairNorm c 1 (v, u) := by
        simp only [mixedPairNorm]; ring
      _ = 1 := he
  · change v * -(e * u) + u * (e * (v - c * u)) - c * u * -(e * u) = 0
    ring

/-- The common offset factor contributes exactly its square to the resultant. -/
theorem neighbor_resultant_normalization (c g a b : R) :
    neighborResultant c (g * a) (g * b) =
      g ^ 2 * mixedPairNorm c 1 (a * (c + g * b), a + b) := by
  simp only [neighborResultant, mixedPairNorm]
  ring

/-- Literal integral cubic interpolation after the normalized norm is a unit.
    The two displayed quotients are explicit; no interpolation oracle occurs. -/
theorem neighbor_pair_interpolant (c g a b e x : R)
    (he : e * mixedPairNorm c 1 (a * (c + g * b), a + b) = 1) :
    let u := a + b
    let v := a * (c + g * b)
    let p := e * a * (u * x + c * u + g * u ^ 2 - v)
    let f := x + neighborQuadratic c x * p
    f - x = neighborQuadratic c x * p ∧
      f - (x + g * a) = neighborShiftedQuadratic c (g * a) (g * b) x *
        (e * a * (u * x + c * u - v)) := by
  dsimp only
  constructor
  · ring
  · have hdefect :
        (x + neighborQuadratic c x *
          (e * a * ((a + b) * x + c * (a + b) + g * (a + b) ^ 2 -
            a * (c + g * b)))) - (x + g * a) -
          neighborShiftedQuadratic c (g * a) (g * b) x *
            (e * a * ((a + b) * x + c * (a + b) - a * (c + g * b))) =
          g * a * (e * mixedPairNorm c 1 (a * (c + g * b), a + b) - 1) := by
      simp only [neighborQuadratic, neighborShiftedQuadratic, mixedPairNorm]
      ring
    rw [he, sub_self, mul_zero] at hdefect
    exact sub_eq_zero.mp hdefect

/-- Recovering the normalized first offset is exactly the stated quadratic. -/
theorem neighbor_recovery_iff (c g u v a : R) :
    a * (c + g * (u - a)) = v ↔
      g * a ^ 2 - (c + g * u) * a + v = 0 := by
  rw [show g * a ^ 2 - (c + g * u) * a + v =
    v - a * (c + g * (u - a)) by ring, sub_eq_zero]
  exact eq_comm

end Ring

/-- The coordinates are computed by the actual nonnegative integer gcd
    and exact integer quotients, not supplied normalized factors. -/
def neighborGcdCoordinates (c a b : ℤ) : ℤ × ℤ :=
  let g : ℤ := Int.gcd a b
  (a / g * (c + g * (b / g)), a / g + b / g)

theorem neighbor_gcd_resultant_normalization (c a b : ℤ) :
    neighborResultant c a b =
      (Int.gcd a b : ℤ) ^ 2 * mixedPairNorm c 1 (neighborGcdCoordinates c a b) := by
  have ha : (Int.gcd a b : ℤ) * (a / Int.gcd a b) = a := by
    simpa only [mul_comm] using Int.ediv_mul_cancel (Int.gcd_dvd_left a b)
  have hb : (Int.gcd a b : ℤ) * (b / Int.gcd a b) = b := by
    simpa only [mul_comm] using Int.ediv_mul_cancel (Int.gcd_dvd_right a b)
  calc
    _ = neighborResultant c ((Int.gcd a b : ℤ) * (a / Int.gcd a b))
        ((Int.gcd a b : ℤ) * (b / Int.gcd a b)) := by rw [ha, hb]
    _ = _ := neighbor_resultant_normalization c _ _ _

/-- For a genuinely different offset pair, the normalized norm condition
    is equivalent to the signed gcd-square resultant condition. -/
theorem neighbor_normalized_norm_iff (c a b e : ℤ) (hab : a ≠ 0 ∨ b ≠ 0) :
    mixedPairNorm c 1 (neighborGcdCoordinates c a b) = e ↔
      neighborResultant c a b = e * (Int.gcd a b : ℤ) ^ 2 := by
  have hg : (Int.gcd a b : ℤ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (Int.gcd_pos_iff.mpr hab)
  rw [neighbor_gcd_resultant_normalization, mul_comm e]
  exact ⟨fun h => congrArg (fun z : ℤ => (Int.gcd a b : ℤ) ^ 2 * z) h,
    fun h => mul_left_cancel₀ (pow_ne_zero 2 hg) h⟩

/-- With a nonzero offset gcd, the integer quadratic and its discriminant
    square equation are equivalent, so a square-root test loses no roots. -/
theorem neighbor_discriminant_iff (c g u v a : ℤ) (hg : g ≠ 0) :
    g * a ^ 2 - (c + g * u) * a + v = 0 ↔
      (2 * g * a - (c + g * u)) ^ 2 = (c + g * u) ^ 2 - 4 * g * v := by
  have hid :
      (2 * g * a - (c + g * u)) ^ 2 - ((c + g * u) ^ 2 - 4 * g * v) =
        (4 * g) * (g * a ^ 2 - (c + g * u) * a + v) := by ring
  constructor
  · intro h
    apply sub_eq_zero.mp
    rw [hid, h, mul_zero]
  · intro h
    have hz : (4 * g) * (g * a ^ 2 - (c + g * u) * a + v) = 0 := by
      rw [← hid, h, sub_self]
    exact (mul_eq_zero.mp hz).resolve_left (mul_ne_zero (by decide) hg)

#print axioms neighbor_shifted_remainder
#print axioms neighbor_resultant_norm
#print axioms neighbor_resultant_root_product
#print axioms neighbor_conjugate_inverse
#print axioms neighbor_resultant_normalization
#print axioms neighbor_pair_interpolant
#print axioms neighbor_recovery_iff
#print axioms neighbor_gcd_resultant_normalization
#print axioms neighbor_normalized_norm_iff
#print axioms neighbor_discriminant_iff

end SemiprimeDiscussion
