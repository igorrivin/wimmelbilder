import Wimmelbilder.QuadraticNormCompiler
import Mathlib.Algebra.Polynomial.Degree.Domain

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section Ring
variable {R : Type*} [CommRing R]

def affineNormPairScale (m : R) (p : R × R) : R × R :=
  (m * p.1, m * p.2)

def affineNormPair (p j : R × R) (t : R) : R × R :=
  (p.1 + t * j.1, p.2 + t * j.2)

/-- The literal cross term for the quadratic norm, in constant/linear order. -/
def affineNormPolar (b c : R) (p j : R × R) : R :=
  2 * p.1 * j.1 - b * (p.1 * j.2 + p.2 * j.1) + 2 * c * p.2 * j.2

def affineNormQuotient (b c m q₀ : R) (p l : R × R) (t : R) : R :=
  q₀ + t * affineNormPolar b c p l + t ^ 2 * m * mixedPairNorm b c l

/-- The parameter polynomial is derived from the actual two-coordinate norm. -/
theorem affine_norm_expansion (b c t : R) (p j : R × R) :
    mixedPairNorm b c (affineNormPair p j t) =
      mixedPairNorm b c p + t * affineNormPolar b c p j +
        t ^ 2 * mixedPairNorm b c j := by
  simp only [mixedPairNorm, affineNormPair, affineNormPolar]
  ring

/-- Coordinate divisibility of the varying term supplies the second factor
of m in the quadratic parameter term; no norm-square premise is supplied. -/
theorem affine_norm_supported_quotient (b c m q₀ t : R) (p l : R × R)
    (hp : mixedPairNorm b c p = 1 + m * q₀) :
    mixedPairNorm b c (affineNormPair p (affineNormPairScale m l) t) =
      1 + m * affineNormQuotient b c m q₀ p l t := by
  have hscale : mixedPairNorm b c (affineNormPairScale m l) =
      m ^ 2 * mixedPairNorm b c l := by
    simp only [mixedPairNorm, affineNormPairScale]
    ring
  have hpolar : affineNormPolar b c p (affineNormPairScale m l) =
      m * affineNormPolar b c p l := by
    simp only [affineNormPolar, affineNormPairScale]
    ring
  rw [affine_norm_expansion, hp, hscale, hpolar]
  simp only [affineNormQuotient]
  ring

/-- The two acquired quotient certificates construct an explicit quotient
and a genuine degree-bounded affine remainder. The square term is absorbed
into the displayed multiple of M, rather than assumed to vanish. -/
theorem affine_norm_polynomial_remainder
    (b c M q₀ D₀ D₁ A₀ A₁ : R[X]) (p l : R[X] × R[X]) (t : R)
    (hp : mixedPairNorm b c p = 1 + M * q₀)
    (hq : q₀ = M * D₀ + A₀)
    (hc : affineNormPolar b c p l = M * D₁ + A₁)
    (hA₀ : A₀.degree < M.degree) (hA₁ : A₁.degree < M.degree) :
    mixedPairNorm b c (affineNormPair p (affineNormPairScale M l) (C t)) =
      1 + M * (M * (D₀ + C t * D₁ + (C t) ^ 2 * mixedPairNorm b c l) +
        (A₀ + C t * A₁)) ∧
    (A₀ + C t * A₁).degree < M.degree := by
  constructor
  · rw [affine_norm_supported_quotient b c M q₀ (C t) p l hp]
    simp only [affineNormQuotient]
    rw [hq, hc]
    ring
  · have hmul : (C t * A₁).degree ≤ A₁.degree := by
      simpa only [Polynomial.smul_eq_C_mul] using Polynomial.degree_smul_le t A₁
    exact lt_of_le_of_lt (degree_add_le _ _) (max_lt_iff.mpr ⟨hA₀, hmul.trans_lt hA₁⟩)

/-- The quotient for a product is obtained from actual component norms and
the existing multiplication law for quadratic remainders. -/
theorem affine_norm_component_product (b c ε m u v : R) (p q : R × R)
    (hε : ε ^ 2 = 1)
    (hp : mixedPairNorm b c p = ε + m * u)
    (hq : mixedPairNorm b c q = ε + m * v) :
    mixedPairNorm b c (mixedPairMul b c p q) =
      1 + m * (ε * (u + v) + m * u * v) := by
  rw [mixed_pair_norm_mul, hp, hq]
  calc
    _ = ε ^ 2 + m * (ε * (u + v) + m * u * v) := by ring
    _ = _ := by rw [hε]

end Ring

section Domain
variable {R : Type*} [CommRing R] [NoZeroDivisors R]

/-- Two explicit norm-quotient certificates force the actual remainder to
be the component sum. Divisibility plus the strict degree bound proves
uniqueness; the desired low-degree conclusion is not an input premise. -/
theorem affine_norm_component_remainder
    (b c M D A U V : R[X]) (ε : R) (p q : R[X] × R[X])
    (hε : ε ^ 2 = 1)
    (hp : mixedPairNorm b c p = C ε + M * U)
    (hq : mixedPairNorm b c q = C ε + M * V)
    (hwhole : mixedPairNorm b c (mixedPairMul b c p q) =
      1 + M * (M * D + A))
    (hA : A.degree < M.degree)
    (hU : U.degree ≤ (2 : WithBot ℕ))
    (hV : V.degree ≤ (2 : WithBot ℕ))
    (hM : (2 : WithBot ℕ) < M.degree) :
    A = C ε * (U + V) ∧ ∀ j : ℕ, 2 < j → A.coeff j = 0 := by
  have hm : M ≠ 0 := by
    intro hz
    simp only [hz, degree_zero, not_lt_bot] at hM
  have hεC : (C ε : R[X]) ^ 2 = 1 := by
    rw [← map_pow, hε, map_one]
  have hprod := affine_norm_component_product b c (C ε) M U V p q hεC hp hq
  have hquot : M * D + A = C ε * (U + V) + M * U * V := by
    apply mul_left_cancel₀ hm
    exact add_left_cancel (hwhole.symm.trans hprod)
  have hdiv : M ∣ A - C ε * (U + V) := by
    refine ⟨U * V - D, ?_⟩
    calc
      _ = (M * D + A) - (C ε * (U + V) + M * U * V) +
          M * (U * V - D) := by ring
      _ = _ := by rw [hquot]; ring
  have hsmall : (C ε * (U + V)).degree ≤ (2 : WithBot ℕ) := by
    calc
      _ ≤ (C ε).degree + (U + V).degree := degree_mul_le _ _
      _ ≤ 0 + 2 := add_le_add degree_C_le ((degree_add_le _ _).trans (max_le hU hV))
      _ = 2 := zero_add _
  have hsub : (A - C ε * (U + V)).degree < M.degree :=
    lt_of_le_of_lt (degree_sub_le _ _) (max_lt_iff.mpr ⟨hA, hsmall.trans_lt hM⟩)
  have heq : A = C ε * (U + V) :=
    sub_eq_zero.mp (Polynomial.eq_zero_of_dvd_of_degree_lt hdiv hsub)
  refine ⟨heq, ?_⟩
  intro j hj
  apply Polynomial.coeff_eq_zero_of_degree_lt
  rw [heq]
  exact hsmall.trans_lt (WithBot.coe_lt_coe.mpr hj)

/-- One nonzero coefficient of the actual affine slope already makes its
vanishing test injective in the parameter, including over the integers. -/
theorem affine_norm_parameter_unique (A₀ A₁ : R[X]) (j : ℕ) (t u : R)
    (hslope : A₁.coeff j ≠ 0)
    (ht : (A₀ + C t * A₁).coeff j = 0)
    (hu : (A₀ + C u * A₁).coeff j = 0) : t = u := by
  simp only [coeff_add, coeff_C_mul] at ht hu
  have hmul : t * A₁.coeff j = u * A₁.coeff j :=
    add_left_cancel (ht.trans hu.symm)
  exact mul_right_cancel₀ hslope hmul

end Domain

#print axioms affine_norm_expansion
#print axioms affine_norm_supported_quotient
#print axioms affine_norm_polynomial_remainder
#print axioms affine_norm_component_product
#print axioms affine_norm_component_remainder
#print axioms affine_norm_parameter_unique

end SemiprimeDiscussion
