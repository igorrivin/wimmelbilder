import Wimmelbilder.RealCenterValueBound

/-!
Weighted finite center avoidance and the actual calibrated value inequality.
The rational coordinate chart, real factorization from a field signature,
Smith normal form, source acquisition and bit costs remain ordinary.
-/

namespace SemiprimeDiscussion

open scoped BigOperators

set_option autoImplicit false

variable {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- Actual determinant separation and bounded positive denominators derive
weighted center avoidance; no successful point is supplied as a premise. -/
theorem determinant_sample_avoids_centers
    {I J : Type*} [Fintype I] [Fintype J]
    (a b : I → R) (c : J → R) (q P : R)
    (hq : 0 < q) (hP : 0 < P)
    (hcard : Fintype.card J < Fintype.card I)
    (hb : ∀ i, 0 < b i) (hbu : ∀ i, b i ≤ P)
    (hdet : ∀ i j, i ≠ j → q ≤ |a i * b j - a j * b i|) :
    ∃ i, ∀ j, q / (2 * P) ≤ |a i - c j * b i| := by
  classical
  by_contra hn
  have hex : ∀ i, ∃ j, |a i - c j * b i| < q / (2 * P) := by
    intro i
    by_contra hi
    apply hn
    refine ⟨i, fun j => le_of_not_gt ?_⟩
    exact fun hj => hi ⟨j, hj⟩
  let k : I → J := fun i => Classical.choose (hex i)
  have hk : ∀ i, |a i - c (k i) * b i| < q / (2 * P) :=
    fun i => Classical.choose_spec (hex i)
  have hs : 0 ≤ q / (2 * P) := div_nonneg hq.le (by linarith)
  have hinj : Function.Injective k := by
    intro i j hij
    by_contra hne
    have hi := hk i
    have hj := hk j
    rw [← hij] at hj
    have ht := abs_sub_le
      ((a i - c (k i) * b i) * b j) 0
      ((a j - c (k i) * b j) * b i)
    simp only [sub_zero, zero_sub, abs_neg] at ht
    have hlt : |a i * b j - a j * b i| < q := by
      calc
        |a i * b j - a j * b i| =
            |(a i - c (k i) * b i) * b j -
              (a j - c (k i) * b j) * b i| := by congr 1; ring
        _ ≤ |(a i - c (k i) * b i) * b j| +
              |(a j - c (k i) * b j) * b i| := ht
        _ = |a i - c (k i) * b i| * b j +
              |a j - c (k i) * b j| * b i := by
            rw [abs_mul, abs_mul, abs_of_pos (hb j), abs_of_pos (hb i)]
        _ < q / (2 * P) * b j + q / (2 * P) * b i :=
          add_lt_add (mul_lt_mul_of_pos_right hi (hb j))
            (mul_lt_mul_of_pos_right hj (hb i))
        _ ≤ q / (2 * P) * P + q / (2 * P) * P :=
          add_le_add (mul_le_mul_of_nonneg_left (hbu j) hs)
            (mul_le_mul_of_nonneg_left (hbu i) hs)
        _ = q := by field_simp [ne_of_gt hP]; ring
    exact (not_lt_of_ge (hdet i j hne)) hlt
  have hc := Fintype.card_le_of_injective k hinj
  omega

private theorem weighted_homogeneous_product_bound
    {g : ℕ} (A r : R) (u v : Fin g → R) (a b s : R)
    (hs : 0 ≤ s) (hr : s ≤ |a - r * b|)
    (hu : ∀ j, s ≤ |a - u j * b|) :
    |A| * s ^ (2 * g + 1) ≤ |centerHomogeneousValue A r u v a b| := by
  have hq : ∀ j, s ^ 2 ≤ (a - u j * b) ^ 2 + (v j * b) ^ 2 := by
    intro j
    have hp := pow_le_pow_left₀ hs (hu j) 2
    rw [sq_abs] at hp
    nlinarith [sq_nonneg (v j * b)]
  have hprod : s ^ (2 * g) ≤
      ∏ j, ((a - u j * b) ^ 2 + (v j * b) ^ 2) := by
    calc
      s ^ (2 * g) = (s ^ 2) ^ g := by rw [pow_mul]
      _ = ∏ j : Fin g, s ^ 2 := by simp
      _ ≤ _ := Finset.prod_le_prod₀ (fun _ _ => sq_nonneg s) (fun j _ => hq j)
  have hnonneg : 0 ≤ ∏ j, ((a - u j * b) ^ 2 + (v j * b) ^ 2) :=
    Finset.prod_nonneg (fun j _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
  have hmul : s * s ^ (2 * g) ≤
      |a - r * b| * ∏ j, ((a - u j * b) ^ 2 + (v j * b) ^ 2) :=
    mul_le_mul hr hprod (pow_nonneg hs _) (abs_nonneg _)
  calc
    |A| * s ^ (2 * g + 1) = |A| * (s * s ^ (2 * g)) := by rw [pow_succ]; ring
    _ ≤ |A| * (|a - r * b| * ∏ j, ((a - u j * b) ^ 2 + (v j * b) ^ 2)) :=
      mul_le_mul_of_nonneg_left hmul (abs_nonneg A)
    _ = |centerHomogeneousValue A r u v a b| := by
      rw [centerHomogeneousValue, abs_mul, abs_mul, abs_of_nonneg hnonneg]
      ring

/-- The weighted argument applies directly to the actual homogeneous
factor product, without a common lower denominator or slope-gap premise. -/
theorem determinant_homogeneous_value_bound
    (g : ℕ) (A r : R) (u v : Fin g → R)
    (a b : Fin (g + 2) → R) (q P M : R)
    (hq : 0 < q) (hP : 0 < P)
    (hb : ∀ i, 0 < b i) (hbu : ∀ i, b i ≤ P)
    (hdet : ∀ i j, i ≠ j → q ≤ |a i * b j - a j * b i|)
    (hvalue : ∀ i, |centerHomogeneousValue A r u v (a i) (b i)| ≤ M) :
    |A| * (q / (2 * P)) ^ (2 * g + 1) ≤ M := by
  let c : Fin (g + 1) → R := Fin.cases r u
  obtain ⟨i, hi⟩ := determinant_sample_avoids_centers
    a b c q P hq hP (by simp) hb hbu hdet
  apply le_trans (weighted_homogeneous_product_bound A r u v (a i) (b i)
    (q / (2 * P)) (div_nonneg hq.le (by linarith)) ?_ ?_) (hvalue i)
  · simpa [c] using hi 0
  · intro j
    simpa [c] using hi j.succ

/-- The leading integer is an actual nonzero multiple of `N`.  The
determinant and value hypotheses then imply both calibrated inequalities. -/
theorem calibrated_integer_value_bound
    (g : ℕ) (hg : 0 < g) (A N : ℤ)
    (hN : 0 < N) (hA : A ≠ 0) (hdiv : N ∣ A)
    (r : R) (u v : Fin g → R) (a b : Fin (g + 2) → R)
    (q P M : R) (hq : 1 ≤ q) (hP : 0 < P)
    (hb : ∀ i, 0 < b i) (hbu : ∀ i, b i ≤ P)
    (hdet : ∀ i j, i ≠ j → q ≤ |a i * b j - a j * b i|)
    (hvalue : ∀ i, |centerHomogeneousValue (A : R) r u v (a i) (b i)| ≤ M)
    (hM : M ≤ q ^ 2) :
    (N : R) * q ^ (2 * g - 1) ≤ (2 * P) ^ (2 * g + 1) ∧
      (N : R) ≤ (2 * P) ^ (2 * g + 1) := by
  have hqpos : 0 < q := by linarith
  have hNr : (0 : R) < (N : R) := by exact_mod_cast hN
  obtain ⟨z, hz⟩ := hdiv
  have hz0 : z ≠ 0 := by
    intro hh
    apply hA
    simpa [hh] using hz
  have hzabs : (1 : ℤ) ≤ |z| := by
    have := abs_pos.mpr hz0
    omega
  have hzabsR : (1 : R) ≤ |(z : R)| := by exact_mod_cast hzabs
  have hAcast : (A : R) = (N : R) * (z : R) := by exact_mod_cast hz
  have hNA : (N : R) ≤ |(A : R)| := by
    rw [hAcast, abs_mul, abs_of_pos hNr]
    simpa using mul_le_mul_of_nonneg_left hzabsR hNr.le
  have hv := determinant_homogeneous_value_bound g (A : R) r u v
    a b q P M hqpos hP hb hbu hdet hvalue
  have hmain : (N : R) * (q / (2 * P)) ^ (2 * g + 1) ≤ q ^ 2 := by
    calc
      (N : R) * (q / (2 * P)) ^ (2 * g + 1) ≤
          |(A : R)| * (q / (2 * P)) ^ (2 * g + 1) :=
        mul_le_mul_of_nonneg_right hNA
          (pow_nonneg (div_nonneg hqpos.le (by linarith)) _)
      _ ≤ M := hv
      _ ≤ q ^ 2 := hM
  have hden : 0 < (2 * P) ^ (2 * g + 1) := pow_pos (by linarith) _
  have hclear : (N : R) * q ^ (2 * g + 1) ≤
      q ^ 2 * (2 * P) ^ (2 * g + 1) := by
    have hh := mul_le_mul_of_nonneg_right hmain hden.le
    simpa [div_pow, mul_assoc, ne_of_gt hden] using hh
  have he : 2 * g + 1 = (2 * g - 1) + 2 := by omega
  have hfirst : (N : R) * q ^ (2 * g - 1) ≤ (2 * P) ^ (2 * g + 1) := by
    apply (mul_le_mul_iff_left₀ (pow_pos hqpos 2)).mp
    calc
      (N : R) * q ^ (2 * g - 1) * q ^ 2 = (N : R) * q ^ (2 * g + 1) := by
        rw [he, pow_add]
        ring
      _ ≤ q ^ 2 * (2 * P) ^ (2 * g + 1) := hclear
      _ = (2 * P) ^ (2 * g + 1) * q ^ 2 := by ring
  refine ⟨hfirst, ?_⟩
  calc
    (N : R) = (N : R) * 1 := by ring
    _ ≤ (N : R) * q ^ (2 * g - 1) :=
      mul_le_mul_of_nonneg_left (one_le_pow₀ hq) hNr.le
    _ ≤ (2 * P) ^ (2 * g + 1) := hfirst

/-- The degree-power target cap gives the parent bound directly.  The
ordinary global-unit argument acquires this cap for primitive forms. -/
theorem calibrated_power_target_bound
    (g : ℕ) (A N : ℤ)
    (hN : 0 < N) (hA : A ≠ 0) (hdiv : N ∣ A)
    (r : R) (u v : Fin g → R) (a b : Fin (g + 2) → R)
    (q P M : R) (hq : 0 < q) (hP : 0 < P)
    (hb : ∀ i, 0 < b i) (hbu : ∀ i, b i ≤ P)
    (hdet : ∀ i j, i ≠ j → q ≤ |a i * b j - a j * b i|)
    (hvalue : ∀ i, |centerHomogeneousValue (A : R) r u v (a i) (b i)| ≤ M)
    (hM : M ≤ q ^ (2 * g + 1)) :
    (N : R) ≤ (2 * P) ^ (2 * g + 1) := by
  have hNr : (0 : R) < (N : R) := by exact_mod_cast hN
  obtain ⟨z, hz⟩ := hdiv
  have hz0 : z ≠ 0 := by
    intro hh
    apply hA
    simpa [hh] using hz
  have hzabs : (1 : ℤ) ≤ |z| := by
    have := abs_pos.mpr hz0
    omega
  have hzabsR : (1 : R) ≤ |(z : R)| := by exact_mod_cast hzabs
  have hAcast : (A : R) = (N : R) * (z : R) := by exact_mod_cast hz
  have hNA : (N : R) ≤ |(A : R)| := by
    rw [hAcast, abs_mul, abs_of_pos hNr]
    simpa using mul_le_mul_of_nonneg_left hzabsR hNr.le
  have hv := determinant_homogeneous_value_bound g (A : R) r u v
    a b q P M hq hP hb hbu hdet hvalue
  have hmain : (N : R) * (q / (2 * P)) ^ (2 * g + 1) ≤ q ^ (2 * g + 1) := by
    calc
      (N : R) * (q / (2 * P)) ^ (2 * g + 1) ≤
          |(A : R)| * (q / (2 * P)) ^ (2 * g + 1) :=
        mul_le_mul_of_nonneg_right hNA
          (pow_nonneg (div_nonneg hq.le (by linarith)) _)
      _ ≤ M := hv
      _ ≤ q ^ (2 * g + 1) := hM
  have hden : 0 < (2 * P) ^ (2 * g + 1) := pow_pos (by linarith) _
  have hclear : (N : R) * q ^ (2 * g + 1) ≤
      q ^ (2 * g + 1) * (2 * P) ^ (2 * g + 1) := by
    have hh := mul_le_mul_of_nonneg_right hmain hden.le
    simpa [div_pow, mul_assoc, ne_of_gt hden] using hh
  apply (mul_le_mul_iff_left₀ (pow_pos hq (2 * g + 1))).mp
  simpa only [mul_comm] using hclear

#print axioms determinant_sample_avoids_centers
#print axioms determinant_homogeneous_value_bound
#print axioms calibrated_integer_value_bound
#print axioms calibrated_power_target_bound

end SemiprimeDiscussion
