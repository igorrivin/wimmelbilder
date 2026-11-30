import Wimmelbilder.DeterminantIdealCorrection

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-! Finite algebra for the sign-minus-one determinant prescription.
The residue correction, square ideal, dyadic depth contradiction and
square-times-one-plus-eight factorization are derived. Interpreting
the integer inequalities as local valuations and applying Hensel's
lemma remain outside these statements. -/

/-- The actual least-residue correction prescribes minus one modulo
the kernel and M, while retaining every interpolation target. -/
theorem determinant_negative_polynomial_correction
    (Fstar S L Q R T E : ℤ[X]) (a u b M K : ℤ)
    (hM : 0 < M) (hu : a * u + M * b = 1)
    (hS : S ^ 2 = Fstar + L * R)
    (hdivision : Q - R + 1 = L * T + E) :
    Fstar + L * Q + C a * L * determinantResidueCorrection E u M -
        C (a * M * K) * L =
      S ^ 2 + L * (-1 + L * T + C M *
        (determinantResidueQuotient E a u b M - C (a * K))) ∧
    (∀ x : ℤ, L.eval x = 0 →
      (Fstar + L * Q + C a * L * determinantResidueCorrection E u M -
        C (a * M * K) * L).eval x = Fstar.eval x) := by
  have hcorr := (determinant_residue_correction E a u b M hM hu).1
  constructor
  · have hQ : Q = R - 1 + L * T + E := by
      calc
        Q = (Q - R + 1) + R - 1 := by ring
        _ = _ := by rw [hdivision]; ring
    rw [hQ]
    calc
      _ = (Fstar + L * R) + L *
          (-1 + L * T + (E + C a * determinantResidueCorrection E u M) -
            C (a * M * K)) := by ring
      _ = S ^ 2 + L *
          (-1 + L * T + C M * determinantResidueQuotient E a u b M -
            C (a * M * K)) := by rw [← hS, hcorr]
      _ = _ := by simp only [map_mul]; ring
  · intro x hx
    simp [hx]

section RingCertificate
variable {R : Type*} [CommRing R]

def determinantPositiveGeometricInverse (M V : R) : R :=
  1 + M * V + (M * V) ^ 2 + (M * V) ^ 3

/-- Fourth-power divisibility and the negative prescription derive
the actual Bezout relation and reverse square-ideal generator. -/
theorem determinant_negative_order_bezout (gamma S J M T V W : R)
    (hJ : J = -1 + gamma * T + M * V)
    (hM : M ^ 4 = gamma * W) (hS : S ^ 2 = -gamma * J) :
    gamma * (W * V ^ 4 + T * determinantPositiveGeometricInverse M V) -
        J * determinantPositiveGeometricInverse M V = 1 ∧
    gamma = gamma ^ 2 * (W * V ^ 4 + T * determinantPositiveGeometricInverse M V) +
      S ^ 2 * determinantPositiveGeometricInverse M V := by
  have hb : gamma * (W * V ^ 4 + T * determinantPositiveGeometricInverse M V) -
        J * determinantPositiveGeometricInverse M V = 1 := by
    calc
      _ = 1 + (gamma * W - M ^ 4) * V ^ 4 := by
        rw [hJ]
        unfold determinantPositiveGeometricInverse
        ring
      _ = 1 := by rw [hM]; ring
  refine ⟨hb, ?_⟩
  calc
    gamma = gamma * (gamma * (W * V ^ 4 + T * determinantPositiveGeometricInverse M V) -
        J * determinantPositiveGeometricInverse M V) := by rw [hb, mul_one]
    _ = _ := by rw [hS]; ring

/-- The negative prescription still supplies a genuine square ideal
in the written commutative ring, without a valuation or ideal premise. -/
theorem determinant_negative_square_ideal (gamma S J M T V W : R)
    (hJ : J = -1 + gamma * T + M * V)
    (hM : M ^ 4 = gamma * W) (hS : S ^ 2 = -gamma * J) :
    (Ideal.span ({gamma, S} : Set R)) ^ 2 = Ideal.span ({gamma} : Set R) := by
  let I : Ideal R := Ideal.span {gamma, S}
  change I ^ 2 = Ideal.span {gamma}
  rw [pow_two]
  apply le_antisymm
  · apply Ideal.mul_le.mpr
    intro x hx y hy
    obtain ⟨u, v, rfl⟩ := Ideal.mem_span_pair.mp hx
    obtain ⟨u', v', rfl⟩ := Ideal.mem_span_pair.mp hy
    apply Ideal.mem_span_singleton.mpr
    refine ⟨gamma * u * u' + S * (u * v' + v * u') - J * v * v', ?_⟩
    calc
      (u * gamma + v * S) * (u' * gamma + v' * S) =
          gamma * (gamma * u * u' + S * (u * v' + v * u') - J * v * v') +
            v * v' * (S ^ 2 + gamma * J) := by ring
      _ = _ := by rw [hS]; ring
  · apply Submodule.span_le.mpr
    intro z hz
    have hz' : z = gamma := Set.mem_singleton_iff.mp hz
    subst z
    have hg : gamma ∈ I := Ideal.subset_span (by simp)
    have hs : S ∈ I := Ideal.subset_span (by simp)
    have hgg : gamma ^ 2 ∈ I * I := by
      simpa only [pow_two] using Ideal.mul_mem_mul hg hg
    have hss : S ^ 2 ∈ I * I := by
      simpa only [pow_two] using Ideal.mul_mem_mul hs hs
    have hh := (I * I).add_mem
      ((I * I).mul_mem_right (W * V ^ 4 + T * determinantPositiveGeometricInverse M V) hgg)
      ((I * I).mul_mem_right (determinantPositiveGeometricInverse M V) hss)
    rw [← (determinant_negative_order_bezout gamma S J M T V W hJ hM hS).2] at hh
    exact hh

private theorem determinant_product_one_add (I : Type*) [Fintype I]
    (c : R) (z : I → R) : ∃ t : R, (∏ i, (1 + c * z i)) = 1 + c * t := by
  classical
  suffices h : ∀ A : Finset I, ∃ t : R, (∏ i ∈ A, (1 + c * z i)) = 1 + c * t by
    simpa using h Finset.univ
  intro A
  induction A using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert i A hi ih =>
    obtain ⟨t, ht⟩ := ih
    refine ⟨z i + t + c * z i * t, ?_⟩
    rw [Finset.prod_insert hi, ht]
    ring

/-- All node differences divisible by eight and an actual inverse of
the reference factor derive a square times one-plus-eight. No local
square or Hensel conclusion is supplied or asserted. -/
theorem determinant_eight_factor_product {h : ℕ}
    (a : Fin (2 * h) → R) (a0 alpha u : R) (z : Fin (2 * h) → R)
    (hinv : (a0 - alpha) * u = 1)
    (hdiff : ∀ i, a i - a0 = 8 * z i) :
    ∃ t : R, (∏ i, (a i - alpha)) = ((a0 - alpha) ^ h) ^ 2 * (1 + 8 * t) := by
  obtain ⟨t, ht⟩ := determinant_product_one_add (Fin (2 * h)) (8 : R) (fun i => z i * u)
  refine ⟨t, ?_⟩
  have hf (i : Fin (2 * h)) :
      a i - alpha = (a0 - alpha) * (1 + 8 * (z i * u)) := by
    calc
      a i - alpha = (a0 - alpha) + (a i - a0) := by ring
      _ = (a0 - alpha) + 8 * z i := by rw [hdiff i]
      _ = (a0 - alpha) + 8 * z i * ((a0 - alpha) * u) := by rw [hinv, mul_one]
      _ = _ := by ring
  simp_rw [hf]
  rw [Finset.prod_mul_distrib, ht]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  congr 1
  rw [Nat.mul_comm 2 h, pow_mul]

end RingCertificate

/-- The actual finite valuation ledger forces every integral factor
to depth at least three times v(2). Unequal factors can occur only
above that depth; the interpolation sum bound and the square equation
exclude a shallower common depth. -/
theorem determinant_dyadic_depth {m : ℕ} (w : Fin m → ℤ) (e s : ℤ)
    (hm : 2 ≤ m) (he : 0 < e) (hw : ∀ i, 0 ≤ w i)
    (hclose : ∀ i j, w i ≠ w j → 3 * e ≤ min (w i) (w j))
    (htail : ∀ i, (∀ j, w j = w i) → e + ∑ j ∈ Finset.univ.erase i, w j ≤ s)
    (hsquare : ∑ i, w i = 2 * s) :
    (∀ i, 3 * e ≤ w i) ∧ 2 * e < ∑ i, w i := by
  classical
  have hmz : (2 : ℤ) ≤ m := by exact_mod_cast hm
  have hdeep (i : Fin m) : 3 * e ≤ w i := by
    by_contra hi
    have hilow : w i < 3 * e := lt_of_not_ge hi
    have hall : ∀ j, w j = w i := by
      intro j
      by_contra hj
      have hc := hclose i j (Ne.symm hj)
      have hmin : min (w i) (w j) ≤ w i := min_le_left _ _
      omega
    have htotal : ∑ j, w j = (m : ℤ) * w i := by
      simp only [hall, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul]
    have herase := Finset.sum_erase_add Finset.univ w (Finset.mem_univ i)
    have hbound := htail i hall
    have hnonneg := mul_nonneg (sub_nonneg.mpr hmz) (hw i)
    nlinarith only [htotal, herase, hbound, hsquare, hnonneg, he]
  refine ⟨hdeep, ?_⟩
  have hsum : (m : ℤ) * (3 * e) ≤ ∑ i, w i := by
    calc
      (m : ℤ) * (3 * e) = ∑ _i : Fin m, 3 * e := by simp
      _ ≤ _ := Finset.sum_le_sum (fun i _ => hdeep i)
  nlinarith only [hsum, hmz, he]

#print axioms determinant_negative_polynomial_correction
#print axioms determinant_negative_order_bezout
#print axioms determinant_negative_square_ideal
#print axioms determinant_eight_factor_product
#print axioms determinant_dyadic_depth

end SemiprimeDiscussion
