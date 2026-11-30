import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Literal algebra and integer bounds for the determinant-one two-shear
change of variables. Prime-divisor averages, sampling laws, class-group
interpretations and expected work are not asserted here. -/

section Ring
variable {R : Type*} [CommRing R]

def randomShearA (a b c u : R) : R := a + b * u + c * u ^ 2

def randomShearB (a b c t u : R) : R :=
  b + 2 * c * u + 2 * t * randomShearA a b c u

def randomShearC (a b c t u : R) : R :=
  c + t * (b + 2 * c * u) + t ^ 2 * randomShearA a b c u

/-- The three coefficients are those of the actual binary-form substitution. -/
theorem random_shear_substitution (a b c t u x y : R) :
    a * (x + t * y) ^ 2 + b * (x + t * y) * (u * x + (1 + u * t) * y) +
        c * (u * x + (1 + u * t) * y) ^ 2 =
      randomShearA a b c u * x ^ 2 + randomShearB a b c t u * x * y +
        randomShearC a b c t u * y ^ 2 := by
  unfold randomShearB randomShearC randomShearA
  ring

/-- The actual transformed coefficients have exactly the original discriminant. -/
theorem random_shear_discriminant (a b c t u : R) :
    randomShearB a b c t u ^ 2 -
        4 * randomShearA a b c u * randomShearC a b c t u = b ^ 2 - 4 * a * c := by
  unfold randomShearB randomShearC randomShearA
  ring

/-- The determinant-one inverse recovers all three original coefficients. -/
theorem random_shear_inverse_coefficients (a b c t u : R) :
    (1 + u * t) ^ 2 * randomShearA a b c u -
          u * (1 + u * t) * randomShearB a b c t u +
          u ^ 2 * randomShearC a b c t u = a ∧
      -2 * t * (1 + u * t) * randomShearA a b c u +
          (1 + 2 * u * t) * randomShearB a b c t u -
          2 * u * randomShearC a b c t u = b ∧
      t ^ 2 * randomShearA a b c u - t * randomShearB a b c t u +
          randomShearC a b c t u = c := by
  unfold randomShearB randomShearC randomShearA
  constructor
  · ring
  · constructor <;> ring

/-- Simultaneous vanishing is preserved over every commutative ring,
so reduction modulo any prime preserves a nonzero coefficient triple. -/
theorem random_shear_zero_iff (a b c t u : R) :
    (randomShearA a b c u = 0 ∧ randomShearB a b c t u = 0 ∧
      randomShearC a b c t u = 0) ↔ a = 0 ∧ b = 0 ∧ c = 0 := by
  constructor
  · rintro ⟨hA, hB, hC⟩
    obtain ⟨ha, hb, hc⟩ := random_shear_inverse_coefficients a b c t u
    simp only [hA, hB, hC, mul_zero, sub_zero, add_zero] at ha hb hc
    exact ⟨ha.symm, hb.symm, hc.symm⟩
  · rintro ⟨rfl, rfl, rfl⟩
    simp [randomShearA, randomShearB, randomShearC]

end Ring

/-- A reduced positive parent and positive shear parameters make all
three transformed integer coefficients strictly positive. -/
theorem random_shear_positive_coefficients (a b c t u : ℤ)
    (ha : 0 < a) (hac : a ≤ c) (hb : |b| ≤ a) (ht : 1 ≤ t) (hu : 1 ≤ u) :
    0 < randomShearA a b c u ∧ 0 < randomShearB a b c t u ∧
      0 < randomShearC a b c t u := by
  have hb0 : -a ≤ b := (abs_le.mp hb).1
  have hc : 0 < c := lt_of_lt_of_le ha hac
  have hcu : c ≤ c * u := by nlinarith
  have hq : 0 < b + 2 * c * u := by linarith
  have hbu : 0 ≤ b + c * u := by linarith
  have hprod : 0 ≤ u * (b + c * u) := mul_nonneg (by linarith) hbu
  have hA : 0 < randomShearA a b c u := by
    unfold randomShearA
    nlinarith
  have htA : 0 < 2 * t * randomShearA a b c u := by positivity
  have htq : 0 < t * (b + 2 * c * u) := mul_pos (by linarith) hq
  have htsqA : 0 ≤ t ^ 2 * randomShearA a b c u :=
    mul_nonneg (sq_nonneg _) (le_of_lt hA)
  refine ⟨hA, ?_, ?_⟩
  · unfold randomShearB
    linarith
  · unfold randomShearC
    linarith

/-- The actual coefficient heights obey a common quartic shear bound. -/
theorem random_shear_height_bound (a b c t u H T : ℤ)
    (ha : |a| ≤ H) (hb : |b| ≤ H) (hc : |c| ≤ H)
    (ht : 1 ≤ t) (hu : 1 ≤ u) (htT : t ≤ T) (huT : u ≤ T) :
    |randomShearA a b c u| ≤ 16 * H * T ^ 4 ∧
      |randomShearB a b c t u| ≤ 16 * H * T ^ 4 ∧
      |randomShearC a b c t u| ≤ 16 * H * T ^ 4 := by
  have hH : 0 ≤ H := (abs_nonneg a).trans ha
  have hT : 1 ≤ T := ht.trans htT
  have ht0 : 0 ≤ t := by linarith
  have hu0 : 0 ≤ u := by linarith
  have hT0 : 0 ≤ T := by linarith
  have hu2 : u ^ 2 ≤ T ^ 2 := (sq_le_sq₀ hu0 hT0).mpr huT
  have ht2 : t ^ 2 ≤ T ^ 2 := (sq_le_sq₀ ht0 hT0).mpr htT
  have hT2 : 1 ≤ T ^ 2 := by nlinarith only [hT, sq_nonneg (T - 1)]
  have hTle2 : T ≤ T ^ 2 := by nlinarith only [hT, sq_nonneg (T - 1)]
  have hT2le4 : T ^ 2 ≤ T ^ 4 := by nlinarith only [hT2, sq_nonneg (T ^ 2 - 1)]
  have hHT : H ≤ H * T := by simpa using mul_le_mul_of_nonneg_left hT hH
  have hHT2 : H ≤ H * T ^ 2 := by simpa using mul_le_mul_of_nonneg_left hT2 hH
  have hHTle2 : H * T ≤ H * T ^ 2 := mul_le_mul_of_nonneg_left hTle2 hH
  have hHT2le4 : H * T ^ 2 ≤ H * T ^ 4 := mul_le_mul_of_nonneg_left hT2le4 hH
  have habu : |b * u| ≤ H * T := by
    rw [abs_mul, abs_of_nonneg hu0]
    exact mul_le_mul hb huT hu0 hH
  have hacu2 : |c * u ^ 2| ≤ H * T ^ 2 := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg u)]
    exact mul_le_mul hc hu2 (sq_nonneg _) hH
  have hA : |randomShearA a b c u| ≤ 3 * H * T ^ 2 := by
    unfold randomShearA
    have htri₁ : |a + b * u + c * u ^ 2| ≤ |a + b * u| + |c * u ^ 2| :=
      abs_add_le _ _
    have htri₂ : |a + b * u| ≤ |a| + |b * u| := abs_add_le _ _
    linarith only [htri₁, htri₂, ha, habu, hacu2, hHT2, hHTle2]
  have hq : |b + 2 * c * u| ≤ 3 * H * T := by
    have hcu : |2 * c * u| ≤ 2 * H * T := by
      rw [abs_mul, abs_mul, abs_of_nonneg (by norm_num : (0 : ℤ) ≤ 2),
        abs_of_nonneg hu0]
      exact mul_le_mul (mul_le_mul_of_nonneg_left hc (by norm_num)) huT hu0
        (by positivity)
    have htri := abs_add_le b (2 * c * u)
    linarith only [htri, hb, hcu, hHT]
  have htA : |2 * t * randomShearA a b c u| ≤ 6 * H * T ^ 3 := by
    rw [abs_mul, abs_mul, abs_of_nonneg (by norm_num : (0 : ℤ) ≤ 2),
      abs_of_nonneg ht0]
    have hh := mul_le_mul (mul_le_mul_of_nonneg_left htT (by norm_num : (0 : ℤ) ≤ 2))
      hA (abs_nonneg _) (by positivity : (0 : ℤ) ≤ 2 * T)
    convert hh using 1; ring
  have htq : |t * (b + 2 * c * u)| ≤ 3 * H * T ^ 2 := by
    rw [abs_mul, abs_of_nonneg ht0]
    have hh := mul_le_mul htT hq (abs_nonneg _) hT0
    convert hh using 1; ring
  have htsqA : |t ^ 2 * randomShearA a b c u| ≤ 3 * H * T ^ 4 := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg t)]
    have hh := mul_le_mul ht2 hA (abs_nonneg _) (sq_nonneg T)
    convert hh using 1; ring
  have hHT3le4 : H * T ^ 3 ≤ H * T ^ 4 := by
    have hm := mul_le_mul_of_nonneg_left hTle2 (show 0 ≤ H * T ^ 2 by positivity)
    convert hm using 1 <;> ring
  have hHTle4 : H * T ≤ H * T ^ 4 := hHTle2.trans hHT2le4
  have hHT4 : 0 ≤ H * T ^ 4 := by positivity
  refine ⟨by linarith only [hA, hHT2le4, hHT4], ?_, ?_⟩
  · unfold randomShearB
    have htri := abs_add_le (b + 2 * c * u) (2 * t * randomShearA a b c u)
    linarith only [htri, hq, htA, hHTle4, hHT3le4, hHT4]
  · unfold randomShearC
    have htri₁ : |c + t * (b + 2 * c * u) + t ^ 2 * randomShearA a b c u| ≤
        |c + t * (b + 2 * c * u)| + |t ^ 2 * randomShearA a b c u| := abs_add_le _ _
    have htri₂ : |c + t * (b + 2 * c * u)| ≤ |c| + |t * (b + 2 * c * u)| :=
      abs_add_le _ _
    linarith only [htri₁, htri₂, hc, htq, htsqA, hHT2, hHT2le4, hHT4]

#print axioms random_shear_substitution
#print axioms random_shear_discriminant
#print axioms random_shear_inverse_coefficients
#print axioms random_shear_zero_iff
#print axioms random_shear_positive_coefficients
#print axioms random_shear_height_bound

end SemiprimeDiscussion
