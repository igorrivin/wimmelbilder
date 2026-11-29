import Wimmelbilder.AcquisitionBudgetMinimax
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Arithmetic of the actual separated point rectangles and the
extra-parent-valuation gate. Counting is by an explicit quotient
coordinate injection, with no smoothness or probability premise. -/

/-- The literal numerator and denominator windows force the actual
determinant and slope separation used by the two-point source. Only
the window endpoints needed for this conclusion are assumed. -/
theorem point_pair_rectangle_separation {K : Type*}
    [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (M Q V r a₁ b₁ a₂ b₂ t₁ t₂ : K)
    (hQ : 0 < Q) (hQM : Q ≤ M) (_hV : 0 < V)
    (hb₁ : 5 * V / 8 < b₁) (hb₂ : 5 * V / 8 < b₂)
    (hb₂u : b₂ ≤ 21 * V / 32)
    (ht₁ : t₁ ≤ 5 * M * V / 64)
    (ht₂ : 7 * M * V / 64 < t₂)
    (hv₁ : t₁ = r * b₁ - Q * a₁)
    (hv₂ : t₂ = r * b₂ - Q * a₂) :
    24 * (a₁ * b₂ - a₂ * b₁) > b₁ * b₂ ∧
      a₁ / b₁ - a₂ / b₂ > 1 / 24 := by
  have hM : 0 < M := hQ.trans_le hQM
  have hb₁p : 0 < b₁ := by linarith
  have hb₂p : 0 < b₂ := by linarith
  have hlo : 8 * t₁ < M * b₁ := by
    have h := mul_lt_mul_of_pos_left hb₁ hM
    nlinarith only [h, ht₁]
  have hhi : M * b₂ < 6 * t₂ := by
    have h := mul_le_mul_of_nonneg_left hb₂u hM.le
    nlinarith only [h, ht₂]
  have hleft := mul_lt_mul_of_pos_right hlo hb₂p
  have hright := mul_lt_mul_of_pos_right hhi hb₁p
  have hgap : M * (b₁ * b₂) <
      24 * (t₂ * b₁ - t₁ * b₂) := by
    nlinarith only [hleft, hright]
  have hdet : t₂ * b₁ - t₁ * b₂ = Q * (a₁ * b₂ - a₂ * b₁) := by
    rw [hv₁, hv₂]
    ring
  rw [hdet] at hgap
  have hprod : 0 < b₁ * b₂ := mul_pos hb₁p hb₂p
  have hcomp := mul_le_mul_of_nonneg_right hQM hprod.le
  have hcancel : Q * (b₁ * b₂) <
      Q * (24 * (a₁ * b₂ - a₂ * b₁)) := by
    nlinarith only [hgap, hcomp]
  have hsep := (mul_lt_mul_iff_right₀ hQ).mp hcancel
  refine ⟨hsep, ?_⟩
  have hrat : a₁ / b₁ - a₂ / b₂ =
      (a₁ * b₂ - a₂ * b₁) / (b₁ * b₂) := by
    rw [div_sub_div _ _ (ne_of_gt hb₁p) (ne_of_gt hb₂p)]
    ring
  rw [hrat]
  apply (div_lt_div_iff₀ (by norm_num : (0 : K) < 24) hprod).2
  nlinarith only [hsep]

/-- Opposite numerator-coordinate parity makes the actual determinant
odd, while the two common-root congruences force its parent divisor. -/
theorem point_pair_determinant_parity
    (a₁ b₁ a₂ b₂ l s : ℤ)
    (ha₁ : Even a₁) (ha₂ : Odd a₂)
    (hb₁ : Odd b₁) (_hb₂ : Odd b₂)
    (h₁ : l ∣ a₁ - s * b₁) (h₂ : l ∣ a₂ - s * b₂) :
    Odd (a₁ * b₂ - a₂ * b₁) ∧ l ∣ a₁ * b₂ - a₂ * b₁ := by
  refine ⟨(ha₁.mul_right b₂).sub_odd (ha₂.mul hb₁), ?_⟩
  obtain ⟨u, hu⟩ := h₁
  obtain ⟨v, hv⟩ := h₂
  refine ⟨u * b₂ - v * b₁, ?_⟩
  calc
    a₁ * b₂ - a₂ * b₁ =
        (a₁ - s * b₁) * b₂ - (a₂ - s * b₂) * b₁ := by ring
    _ = _ := by rw [hu, hv]; ring

/-- An actual inverse for the fixed first denominator converts the
determinant divisibility into one literal residue class for a₂.
The source uses m = l²; the identity needs no primality premise. -/
theorem point_pair_determinant_lift
    (a₁ b₁ a₂ b₂ m bi v : ℤ) (hb : b₁ * bi + m * v = 1) :
    m ∣ a₁ * b₂ - a₂ * b₁ ↔ m ∣ a₂ - a₁ * bi * b₂ := by
  constructor
  · rintro ⟨q, hq⟩
    refine ⟨v * a₂ - bi * q, ?_⟩
    calc
      a₂ - a₁ * bi * b₂ =
          (b₁ * bi + m * v) * a₂ - a₁ * bi * b₂ := by rw [hb, one_mul]
      _ = m * v * a₂ - bi * (a₁ * b₂ - a₂ * b₁) := by ring
      _ = _ := by rw [hq]; ring
  · rintro ⟨q, hq⟩
    refine ⟨v * a₁ * b₂ - b₁ * q, ?_⟩
    calc
      a₁ * b₂ - a₂ * b₁ =
          a₁ * b₂ * (b₁ * bi + m * v) - a₂ * b₁ := by rw [hb, mul_one]
      _ = m * v * a₁ * b₂ - b₁ * (a₂ - a₁ * bi * b₂) := by ring
      _ = _ := by rw [hq]; ring

def pointPairBadBox (a₁ b₁ : ℤ) (m V : ℕ) : Finset (ℕ × ℕ) :=
  ((Finset.range V).product (Finset.range V)).filter
    (fun p => (m : ℤ) ∣ a₁ * (p.2 : ℤ) - (p.1 : ℤ) * b₁)

private def pointPairQuotientCode (m : ℕ) (p : ℕ × ℕ) : ℕ × ℕ :=
  (p.2, p.1 / m)

/-- The actual bad determinant points inject into denominator/quotient
coordinates. This proves the complete finite box bound, including V=0;
no residue-class count or central density is supplied as a premise. -/
theorem point_pair_bad_box_card
    (a₁ b₁ bi v : ℤ) (m V : ℕ)
    (hb : b₁ * bi + (m : ℤ) * v = 1) :
    (pointPairBadBox a₁ b₁ m V).card ≤ V * (V / m + 1) := by
  have hc : ((Finset.range V).product
      (Finset.range (V / m + 1))).card = V * (V / m + 1) := by simp
  rw [← hc]
  apply Finset.card_le_card_of_injOn (pointPairQuotientCode m)
  · intro p hp
    obtain ⟨hp, _⟩ := Finset.mem_filter.mp hp
    obtain ⟨ha, hb'⟩ := Finset.mem_product.mp hp
    have ha' := Finset.mem_range.mp ha
    apply Finset.mem_product.mpr
    refine ⟨hb', Finset.mem_range.mpr ?_⟩
    exact Nat.lt_succ_of_le (Nat.div_le_div_right (Nat.le_of_lt ha'))
  · intro p hp q hq he
    have hbq : p.2 = q.2 := congrArg Prod.fst he
    have hquot : p.1 / m = q.1 / m := congrArg Prod.snd he
    have hpD := (Finset.mem_filter.mp hp).2
    have hqD := (Finset.mem_filter.mp hq).2
    have hpr := (point_pair_determinant_lift
      a₁ b₁ (p.1 : ℤ) (p.2 : ℤ) (m : ℤ) bi v hb).mp hpD
    have hqr := (point_pair_determinant_lift
      a₁ b₁ (q.1 : ℤ) (q.2 : ℤ) (m : ℤ) bi v hb).mp hqD
    have hd : (m : ℤ) ∣ (q.1 : ℤ) - (p.1 : ℤ) := by
      have h := Int.dvd_sub hqr hpr
      rw [hbq] at h
      convert h using 1; ring
    have hm : (p.1 : ℤ) ≡ (q.1 : ℤ) [ZMOD (m : ℤ)] :=
      Int.modEq_iff_dvd.mpr hd
    have hrem : p.1 % m = q.1 % m := Int.natCast_modEq_iff.mp hm
    have ha : p.1 = q.1 := by
      calc
        p.1 = p.1 % m + m * (p.1 / m) := (Nat.mod_add_div _ _).symm
        _ = q.1 % m + m * (q.1 / m) := by rw [hrem, hquot]
        _ = q.1 := Nat.mod_add_div _ _
    exact Prod.ext ha hbq

#print axioms point_pair_rectangle_separation
#print axioms point_pair_determinant_parity
#print axioms point_pair_determinant_lift
#print axioms point_pair_bad_box_card

end SemiprimeDiscussion
