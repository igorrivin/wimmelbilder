import Wimmelbilder.AffineNormSelector

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section Ring
variable {K : Type*} [CommRing K]

/-- Actual factors congruent to the same signed constant give the displayed
quotient of their product minus one. -/
theorem prime_helper_factor_product (B U V : K[X]) (ε : K)
    (hε : ε ^ 2 = 1) :
    (C ε + B * U) * (C ε + B * V) =
      1 + B * (C ε * (U + V) + B * U * V) := by
  have hεC : (C ε : K[X]) ^ 2 = 1 := by
    rw [← map_pow, hε, map_one]
  calc
    _ = (C ε) ^ 2 + B * (C ε * (U + V) + B * U * V) := by ring
    _ = _ := by rw [hεC]

/-- Two literal division certificates construct the affine remainder of
the completion term, including its strict degree bound. -/
theorem prime_helper_offset_affine_remainder
    (B H A Q Q₁ R S : K[X]) (t : K)
    (hH : H = B * Q + R) (hXH : A + X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree) :
    A + (X + C t) * H = B * (Q₁ + C t * Q) + (S + C t * R) ∧
      (S + C t * R).degree < B.degree := by
  constructor
  · calc
      _ = (A + X * H) + C t * H := by ring
      _ = (B * Q₁ + S) + C t * (B * Q + R) := by rw [hXH, hH]
      _ = _ := by ring
  · have hmul : (C t * R).degree ≤ R.degree := by
      simpa only [Polynomial.smul_eq_C_mul] using Polynomial.degree_smul_le t R
    exact lt_of_le_of_lt (degree_add_le _ _) (max_lt_iff.mpr ⟨hS, hmul.trans_lt hR⟩)

/-- The original zero-offset API is a specialization of the acquired
offset remainder identity. -/
theorem prime_helper_affine_remainder
    (B H Q Q₁ R S : K[X]) (t : K)
    (hH : H = B * Q + R) (hXH : X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree) :
    (X + C t) * H = B * (Q₁ + C t * Q) + (S + C t * R) ∧
      (S + C t * R).degree < B.degree := by
  simpa only [zero_add] using prime_helper_offset_affine_remainder
    B H 0 Q Q₁ R S t hH (by simpa only [zero_add] using hXH) hR hS

end Ring

section Domain
variable {K : Type*} [CommRing K] [NoZeroDivisors K]

/-- Cancel the actual common helper polynomial from a supplied factorization
of the literal completion. No quotient identity is an input premise. -/
private theorem prime_helper_offset_factor_quotient (B H A U V : K[X]) (ε t : K)
    (hB : B ≠ 0) (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * (A + (X + C t) * H) =
      (C ε + B * U) * (C ε + B * V)) :
    A + (X + C t) * H = C ε * (U + V) + B * U * V := by
  apply mul_left_cancel₀ hB
  apply add_left_cancel (a := (1 : K[X]))
  exact hfactor.trans (prime_helper_factor_product B U V ε hε)

/-- Preserve the literal zero-offset cancellation theorem. -/
theorem prime_helper_factor_quotient (B H U V : K[X]) (ε t : K)
    (hB : B ≠ 0) (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * ((X + C t) * H) =
      (C ε + B * U) * (C ε + B * V)) :
    (X + C t) * H = C ε * (U + V) + B * U * V := by
  simpa only [zero_add] using prime_helper_offset_factor_quotient B H 0 U V ε t
    hB hε (by simpa only [zero_add] using hfactor)

/-- The actual factorization forces the affine remainder to equal the
component sum. Divisibility and degree, rather than a supplied remainder
equality, force every high coefficient to vanish. -/
theorem prime_helper_offset_factor_remainder
    (B H A Q Q₁ R S U V : K[X]) (ε t : K) (d : ℕ)
    (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * (A + (X + C t) * H) =
      (C ε + B * U) * (C ε + B * V))
    (hH : H = B * Q + R) (hXH : A + X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree)
    (hU : U.degree ≤ (d : WithBot ℕ)) (hV : V.degree ≤ (d : WithBot ℕ))
    (hB : (d : WithBot ℕ) < B.degree) :
    S + C t * R = C ε * (U + V) ∧
      ∀ j : ℕ, d < j → (S + C t * R).coeff j = 0 := by
  have hBn : B ≠ 0 := by
    intro hz
    simp only [hz, degree_zero, not_lt_bot] at hB
  obtain ⟨hwhole, hsmall⟩ :=
    prime_helper_offset_affine_remainder B H A Q Q₁ R S t hH hXH hR hS
  have hquot : B * (Q₁ + C t * Q) + (S + C t * R) =
      C ε * (U + V) + B * U * V :=
    hwhole.symm.trans (prime_helper_offset_factor_quotient B H A U V ε t hBn hε hfactor)
  have hdiv : B ∣ (S + C t * R) - C ε * (U + V) := by
    refine ⟨U * V - (Q₁ + C t * Q), ?_⟩
    calc
      _ = (B * (Q₁ + C t * Q) + (S + C t * R)) -
          (C ε * (U + V) + B * U * V) +
          B * (U * V - (Q₁ + C t * Q)) := by ring
      _ = _ := by rw [hquot]; ring
  have hsum : (C ε * (U + V)).degree ≤ (d : WithBot ℕ) := by
    calc
      _ ≤ (C ε).degree + (U + V).degree := degree_mul_le _ _
      _ ≤ 0 + (d : WithBot ℕ) :=
        add_le_add degree_C_le ((degree_add_le _ _).trans (max_le hU hV))
      _ = d := zero_add _
  have hsub : ((S + C t * R) - C ε * (U + V)).degree < B.degree :=
    lt_of_le_of_lt (degree_sub_le _ _)
      (max_lt_iff.mpr ⟨hsmall, hsum.trans_lt hB⟩)
  have heq : S + C t * R = C ε * (U + V) :=
    sub_eq_zero.mp (Polynomial.eq_zero_of_dvd_of_degree_lt hdiv hsub)
  refine ⟨heq, ?_⟩
  intro j hj
  apply Polynomial.coeff_eq_zero_of_degree_lt
  rw [heq]
  exact hsum.trans_lt (WithBot.coe_lt_coe.mpr hj)

/-- Preserve the original factor-linked low-degree remainder API without
duplicating its divisibility and degree proof. -/
theorem prime_helper_factor_remainder
    (B H Q Q₁ R S U V : K[X]) (ε t : K) (d : ℕ)
    (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * ((X + C t) * H) =
      (C ε + B * U) * (C ε + B * V))
    (hH : H = B * Q + R) (hXH : X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree)
    (hU : U.degree ≤ (d : WithBot ℕ)) (hV : V.degree ≤ (d : WithBot ℕ))
    (hB : (d : WithBot ℕ) < B.degree) :
    S + C t * R = C ε * (U + V) ∧
      ∀ j : ℕ, d < j → (S + C t * R).coeff j = 0 := by
  exact prime_helper_offset_factor_remainder B H 0 Q Q₁ R S U V ε t d hε
    (by simpa only [zero_add] using hfactor) hH
    (by simpa only [zero_add] using hXH) hR hS hU hV hB

end Domain

/-- A nontrivial high-coefficient equation from the actual factorization
either excludes a zero slope or supplies the explicit rational candidate.
The statement works over any field, and hence over the acquired rational
coefficient data. -/
theorem prime_helper_offset_factor_candidate {K : Type*} [Field K]
    (B H A Q Q₁ R S U V : K[X]) (ε t : K) (d j : ℕ)
    (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * (A + (X + C t) * H) =
      (C ε + B * U) * (C ε + B * V))
    (hH : H = B * Q + R) (hXH : A + X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree)
    (hU : U.degree ≤ (d : WithBot ℕ)) (hV : V.degree ≤ (d : WithBot ℕ))
    (hB : (d : WithBot ℕ) < B.degree) (hj : d < j)
    (hnontrivial : R.coeff j ≠ 0 ∨ S.coeff j ≠ 0) :
    R.coeff j ≠ 0 ∧ t = -(S.coeff j) / R.coeff j := by
  have hzero := (prime_helper_offset_factor_remainder B H A Q Q₁ R S U V ε t d
    hε hfactor hH hXH hR hS hU hV hB).2 j hj
  simp only [coeff_add, coeff_C_mul] at hzero
  have hslope : R.coeff j ≠ 0 := by
    intro hz
    have hconstant : S.coeff j = 0 := by simpa only [hz, mul_zero, add_zero] using hzero
    exact hnontrivial.elim (fun h => h hz) (fun h => h hconstant)
  refine ⟨hslope, (eq_div_iff hslope).mpr ?_⟩
  exact eq_neg_of_add_eq_zero_right hzero

/-- Preserve the original exact candidate formula as the zero-offset
specialization of the actual factorization theorem. -/
theorem prime_helper_factor_candidate {K : Type*} [Field K]
    (B H Q Q₁ R S U V : K[X]) (ε t : K) (d j : ℕ)
    (hε : ε ^ 2 = 1)
    (hfactor : 1 + B * ((X + C t) * H) =
      (C ε + B * U) * (C ε + B * V))
    (hH : H = B * Q + R) (hXH : X * H = B * Q₁ + S)
    (hR : R.degree < B.degree) (hS : S.degree < B.degree)
    (hU : U.degree ≤ (d : WithBot ℕ)) (hV : V.degree ≤ (d : WithBot ℕ))
    (hB : (d : WithBot ℕ) < B.degree) (hj : d < j)
    (hnontrivial : R.coeff j ≠ 0 ∨ S.coeff j ≠ 0) :
    R.coeff j ≠ 0 ∧ t = -(S.coeff j) / R.coeff j := by
  exact prime_helper_offset_factor_candidate B H 0 Q Q₁ R S U V ε t d j hε
    (by simpa only [zero_add] using hfactor) hH
    (by simpa only [zero_add] using hXH) hR hS hU hV hB hj hnontrivial

#print axioms prime_helper_factor_product
#print axioms prime_helper_affine_remainder
#print axioms prime_helper_factor_quotient
#print axioms prime_helper_factor_remainder
#print axioms prime_helper_factor_candidate
#print axioms prime_helper_offset_affine_remainder
#print axioms prime_helper_offset_factor_remainder
#print axioms prime_helper_offset_factor_candidate

end SemiprimeDiscussion
