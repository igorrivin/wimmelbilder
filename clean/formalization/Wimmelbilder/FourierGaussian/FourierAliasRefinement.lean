import Wimmelbilder.FourierGaussian.BilinearCharacterSum
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
attribute [local instance] Classical.propDecidable

section Algebra
variable {I K : Type*} [Fintype I] [CommRing K]

/-- Original occurrences are retained, even when their integer defects coincide. -/
def weightedAlias (m : ℕ) (d : I → ℤ) (w : I → K) : K :=
  ∑ i : I, if (m : ℤ) ∣ d i then w i else 0

/-- The signed child split is gated by the actual parent congruence. -/
def aliasRefinementSign (m : ℕ) (d : ℤ) : K :=
  if (m : ℤ) ∣ d then (if ((2 * m : ℕ) : ℤ) ∣ d then 1 else -1) else 0

def weightedAliasDetail (m : ℕ) (d : I → ℤ) (w : I → K) : K :=
  ∑ i : I, w i * aliasRefinementSign m (d i)

private theorem child_alias_implies_parent (m : ℕ) (d : ℤ)
    (h : ((2 * m : ℕ) : ℤ) ∣ d) : (m : ℤ) ∣ d := by
  obtain ⟨k, hk⟩ := h
  refine ⟨2 * k, ?_⟩
  push_cast at hk
  nlinarith [hk]

/-- The recurrence is derived from the actual integer congruence partition. -/
theorem weighted_alias_partition (m : ℕ) (d : I → ℤ) (w : I → K) :
    2 * weightedAlias (2 * m) d w = weightedAlias m d w + weightedAliasDetail m d w := by
  have hi (i : I) :
      2 * (if ((2 * m : ℕ) : ℤ) ∣ d i then w i else 0) =
        (if (m : ℤ) ∣ d i then w i else 0) + w i * aliasRefinementSign m (d i) := by
    by_cases hc : ((2 * m : ℕ) : ℤ) ∣ d i
    · have hp := child_alias_implies_parent m (d i) hc
      simp only [aliasRefinementSign, hp, hc, ite_true, mul_one]
      ring
    · by_cases hp : (m : ℤ) ∣ d i <;>
        simp only [aliasRefinementSign, hp, hc, ite_true, ite_false, mul_neg,
          mul_one, mul_zero, add_neg_cancel, zero_add]
  unfold weightedAlias weightedAliasDetail
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun i _ => hi i)

/-- The actual radix-two levels, including level zero and negative defects. -/
theorem dyadic_alias_partition (j : ℕ) (d : I → ℤ) (w : I → K) :
    2 * weightedAlias (2 ^ (j + 1)) d w =
      weightedAlias (2 ^ j) d w + weightedAliasDetail (2 ^ j) d w := by
  simpa only [pow_succ, Nat.mul_comm] using weighted_alias_partition (2 ^ j) d w

end Algebra

section Character
variable {K : Type*} [CommRing K] [IsDomain K]

omit [IsDomain K] in
private theorem finite_geometric_telescope (r : K) (m : ℕ) :
    (r - 1) * (∑ k ∈ Finset.range m, r ^ k) = r ^ m - 1 := by
  induction m with
  | zero => simp
  | succ m ih => rw [Finset.sum_range_succ, mul_add, ih, pow_succ]; ring

private theorem finite_geometric_root_sum (r : K) (m : ℕ) (hr : r ^ m = 1) :
    (∑ k ∈ Finset.range m, r ^ k) = if r = 1 then (m : K) else 0 := by
  by_cases h : r = 1
  · simp [h]
  · rw [ite_eq_right h]
    have he := finite_geometric_telescope r m
    rw [hr, sub_self] at he
    exact (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr h)

/-- This is the actual sum over the odd representatives 1,3,...,2m-1.
The source modulus may be composite; no inverse of m or 2 is used. -/
theorem odd_frequency_alias (m : ℕ) (χ : AddChar (ZMod (2 * m)) K)
    (hχ : ∀ x : ZMod (2 * m), χ x = 1 ↔ x = 0) (d : ℤ) :
    (∑ k ∈ Finset.range m, χ ((d : ZMod (2 * m)) * (2 * (k : ZMod (2 * m)) + 1))) =
      (m : K) * aliasRefinementSign m d := by
  let z : ZMod (2 * m) := d
  have hcast : (2 : ZMod (2 * m)) * z = ((2 * d : ℤ) : ZMod (2 * m)) := by
    simp [z]
  have hz : (2 : ZMod (2 * m)) * z = 0 ↔ (m : ℤ) ∣ d := by
    rw [hcast, ZMod.intCast_zmod_eq_zero_iff_dvd]
    constructor
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      push_cast at hk
      nlinarith [hk]
    · rintro ⟨k, hk⟩
      refine ⟨k, ?_⟩
      push_cast
      nlinarith [hk]
  have hchar : χ (2 * z) = 1 ↔ (m : ℤ) ∣ d := (hχ _).trans hz
  have hpow : χ (2 * z) ^ m = 1 := by
    rw [← χ.map_nsmul_eq_pow, nsmul_eq_mul]
    have he : (m : ZMod (2 * m)) * (2 * z) = 0 := by
      calc
        _ = ((2 * m : ℕ) : ZMod (2 * m)) * z := by push_cast; ring
        _ = 0 := by simp
    rw [he, χ.map_zero_eq_one]
  have hi (k : ℕ) : χ (z * (2 * (k : ZMod (2 * m)) + 1)) =
      χ z * χ (2 * z) ^ k := by
    have he : z * (2 * (k : ZMod (2 * m)) + 1) = z + k • (2 * z) := by
      rw [nsmul_eq_mul]; ring
    rw [he, χ.map_add_eq_mul, χ.map_nsmul_eq_pow]
  change (∑ k ∈ Finset.range m, χ (z * (2 * (k : ZMod (2 * m)) + 1))) = _
  simp_rw [hi]
  rw [← Finset.mul_sum, finite_geometric_root_sum _ m hpow]
  by_cases hp : (m : ℤ) ∣ d
  · rw [ite_eq_left (hchar.mpr hp)]
    by_cases hc : ((2 * m : ℕ) : ℤ) ∣ d
    · have he : z = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd d (2 * m)).mpr hc
      unfold aliasRefinementSign
      rw [ite_eq_left hp, ite_eq_left hc, he, χ.map_zero_eq_one]
      ring
    · have hne : χ z ≠ 1 := by
        intro he
        exact hc ((ZMod.intCast_zmod_eq_zero_iff_dvd d (2 * m)).mp ((hχ z).mp he))
      have hs : (χ z - 1) * (χ z + 1) = 0 := by
        have he : χ z * χ z = 1 := by
          rw [← χ.map_add_eq_mul, ← two_mul]
          exact hchar.mpr hp
        calc
          _ = χ z * χ z - 1 := by ring
          _ = 0 := by rw [he]; ring
      have he : χ z = -1 := by
        have hzero := (mul_eq_zero.mp hs).resolve_left (sub_ne_zero.mpr hne)
        exact eq_neg_of_add_eq_zero_left hzero
      unfold aliasRefinementSign
      rw [ite_eq_left hp, ite_eq_right hc, he]
      ring
  · rw [ite_eq_right (mt hchar.mp hp)]
    simp [aliasRefinementSign, hp]

/-- The original weighted occurrence sum equals the actual odd-frequency packet. -/
theorem weighted_odd_frequency_alias {I : Type*} [Fintype I]
    (m : ℕ) (χ : AddChar (ZMod (2 * m)) K)
    (hχ : ∀ x : ZMod (2 * m), χ x = 1 ↔ x = 0)
    (d : I → ℤ) (w : I → K) :
    (∑ k ∈ Finset.range m, ∑ i : I,
      w i * χ ((d i : ZMod (2 * m)) * (2 * (k : ZMod (2 * m)) + 1))) =
      (m : K) * weightedAliasDetail m d w := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, odd_frequency_alias m χ hχ]
  unfold weightedAliasDetail
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun _ _ => by ring)

/-- A complete Fourier average before division, derived from finite translation. -/
theorem weighted_complete_frequency_alias {I : Type*} [Fintype I]
    (m : ℕ) [NeZero m] (χ : AddChar (ZMod m) K)
    (hχ : ∀ x : ZMod m, χ x = 1 ↔ x = 0) (d : I → ℤ) (w : I → K) :
    (∑ k : ZMod m, ∑ i : I, w i * χ ((d i : ZMod m) * k)) =
      (m : K) * weightedAlias m d w := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, faithful_character_scalar_sum χ hχ]
  simp only [ZMod.intCast_zmod_eq_zero_iff_dvd, ZMod.card]
  unfold weightedAlias
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : (m : ℤ) ∣ d i <;> simp [h, mul_comm]

end Character

#print axioms weighted_alias_partition
#print axioms dyadic_alias_partition
#print axioms odd_frequency_alias
#print axioms weighted_odd_frequency_alias
#print axioms weighted_complete_frequency_alias

end SemiprimeDiscussion
