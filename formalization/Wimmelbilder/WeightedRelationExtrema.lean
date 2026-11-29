import Wimmelbilder.NormMarginCells

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section Ring
variable {K I : Type*} [CommRing K]

/-- Recentring the actual finite relation sum at a supplied coordinate. -/
theorem weighted_relation_recenter (s : Finset I) (m q l : I → K) (c : K) :
    (∑ i ∈ s, m i * q i * l i) =
      c * (∑ i ∈ s, m i * l i) +
        ∑ i ∈ s, m i * (q i - c) * l i := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  ring

/-- The literal degree-weighted defect expands into the two actual
relation sums and the two actual total weights. -/
theorem weighted_relation_defect (s : Finset I) (m q l δ : I → K)
    (D L c : K) :
    (∑ i ∈ s, m i * (q i - c) * (D * l i - δ i * L)) =
      D * (∑ i ∈ s, m i * q i * l i) -
      L * (∑ i ∈ s, m i * δ i * q i) -
      c * (D * (∑ i ∈ s, m i * l i) -
        L * (∑ i ∈ s, m i * δ i)) := by
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  ring

end Ring

section OrderedField
variable {K I : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Actual degree balance and relation sums exclude a positive maximum
at a row whose off-coordinate defect is strictly positive. -/
theorem weighted_relation_no_positive_max (s : Finset I)
    (m q l δ : I → K) (D L : K) (j : I)
    (hm : ∀ i ∈ s, 0 < m i) (hD : 0 < D)
    (hdegree : ∑ i ∈ s, m i * δ i = D)
    (hbalance : ∑ i ∈ s, m i * δ i * q i = 0)
    (htotal : ∑ i ∈ s, m i * l i = L)
    (hrelation : ∑ i ∈ s, m i * q i * l i = 0)
    (hjpos : 0 < q j)
    (hoff : ∀ i ∈ s, i ≠ j → δ i * L < D * l i) :
    ¬ (∀ i ∈ s, q i ≤ q j) := by
  intro hmax
  have hstrict : ∃ i ∈ s, q i < q j := by
    by_contra hn
    have heq : ∀ i ∈ s, q i = q j := by
      intro i hi
      exact le_antisymm (hmax i hi) (le_of_not_gt (fun h => hn ⟨i, hi, h⟩))
    have hz : D * q j = 0 := by
      calc
        _ = (∑ i ∈ s, m i * δ i) * q j := by rw [hdegree]
        _ = ∑ i ∈ s, m i * δ i * q i := by
          rw [Finset.sum_mul]
          apply Finset.sum_congr rfl
          intro i hi
          rw [heq i hi]
        _ = 0 := hbalance
    exact (ne_of_gt (mul_pos hD hjpos)) hz
  have hdef : (∑ i ∈ s, m i * (q i - q j) * (D * l i - δ i * L)) = 0 := by
    rw [weighted_relation_defect, hrelation, hbalance, htotal, hdegree]
    ring
  have hneg : (∑ i ∈ s, m i * (q i - q j) * (D * l i - δ i * L)) <
      ∑ _i ∈ s, (0 : K) := by
    apply Finset.sum_lt_sum
    · intro i hi
      by_cases he : i = j
      · simp [he]
      · exact mul_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonneg_of_nonpos (hm i hi).le (sub_nonpos.mpr (hmax i hi)))
          (sub_pos.mpr (hoff i hi he)).le
    · obtain ⟨i, hi, hlt⟩ := hstrict
      have hij : i ≠ j := by intro he; simp [he] at hlt
      exact ⟨i, hi, mul_neg_of_neg_of_pos
        (mul_neg_of_pos_of_neg (hm i hi) (sub_neg.mpr hlt))
        (sub_pos.mpr (hoff i hi hij))⟩
  simp [hdef] at hneg

/-- The negative-minimum exclusion is derived by negating the same
actual coordinate array; its finite relation sums are recomputed. -/
theorem weighted_relation_no_negative_min (s : Finset I)
    (m q l δ : I → K) (D L : K) (j : I)
    (hm : ∀ i ∈ s, 0 < m i) (hD : 0 < D)
    (hdegree : ∑ i ∈ s, m i * δ i = D)
    (hbalance : ∑ i ∈ s, m i * δ i * q i = 0)
    (htotal : ∑ i ∈ s, m i * l i = L)
    (hrelation : ∑ i ∈ s, m i * q i * l i = 0)
    (hjneg : q j < 0)
    (hoff : ∀ i ∈ s, i ≠ j → δ i * L < D * l i) :
    ¬ (∀ i ∈ s, q j ≤ q i) := by
  have hb : (∑ i ∈ s, m i * δ i * (-q i)) = 0 := by
    simp only [mul_neg, Finset.sum_neg_distrib, hbalance, neg_zero]
  have hr : (∑ i ∈ s, m i * (-q i) * l i) = 0 := by
    simp only [mul_neg, neg_mul, Finset.sum_neg_distrib, hrelation, neg_zero]
  intro hmin
  apply weighted_relation_no_positive_max s m (fun i => -q i) l δ D L j
    hm hD hdegree hb htotal hr (neg_pos.mpr hjneg) hoff
  intro i hi
  exact neg_le_neg (hmin i hi)

/-- One literal off-diagonal coordinate is allowed to have a negative
row value. The diagonal is unrestricted because its recentered term is
zero. Choosing `b = j` covers the case with no bad off-diagonal entry. -/
theorem weighted_relation_single_bad_coordinate [DecidableEq I]
    (s : Finset I) (m q l : I → K) (L : K) (j k b : I)
    (hk : k ∈ s) (hb : b ∈ s) (hbk : b ≠ k)
    (hm : ∀ i ∈ s, 0 ≤ m i) (hmk : m k = 1)
    (hL : 0 < L) (hjpos : 0 < q j) (hkneg : q k < 0)
    (hmax : ∀ i ∈ s, q i ≤ q j)
    (hmin : ∀ i ∈ s, q k ≤ q i)
    (hgood : ∀ i ∈ s, i ≠ b → i ≠ j → 0 ≤ l i)
    (hbad : b ≠ j → -L ≤ l b) (hlarge : (m b + 1) * L < l k)
    (htotal : ∑ i ∈ s, m i * l i = L)
    (hrelation : ∑ i ∈ s, m i * q i * l i = 0) : False := by
  let f : I → K := fun i => m i * (q i - q j) * l i
  let R : K := q j - q k
  have hR : 0 < R := by dsimp [R]; linarith
  have hb' : b ∈ s.erase k := Finset.mem_erase.mpr ⟨hbk, hb⟩
  have hrest : (∑ i ∈ (s.erase k).erase b, f i) ≤ 0 := by
    apply Finset.sum_nonpos
    intro i hi
    have his : i ∈ s := Finset.mem_of_mem_erase (Finset.mem_of_mem_erase hi)
    by_cases hij : i = j
    · simp [f, hij]
    exact mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (hm i his) (sub_nonpos.mpr (hmax i his)))
      (hgood i his (Finset.ne_of_mem_erase hi) hij)
  have hfb : f b ≤ m b * R * L := by
    by_cases hbj : b = j
    · have hp : 0 ≤ m b * R * L :=
        mul_nonneg (mul_nonneg (hm b hb) hR.le) hL.le
      simpa [f, hbj] using hp
    calc
      f b = m b * ((q b - q j) * l b) := by dsimp [f]; ring
      _ ≤ m b * ((q b - q j) * (-L)) :=
        mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonpos_left (hbad hbj) (sub_nonpos.mpr (hmax b hb))) (hm b hb)
      _ = m b * (q j - q b) * L := by ring
      _ ≤ m b * R * L := by
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (sub_le_sub_left (hmin b hb) (q j)) (hm b hb)) hL.le
  have hfk : f k = -R * l k := by dsimp [f, R]; rw [hmk]; ring
  have hsplit : (∑ i ∈ s, f i) =
      (∑ i ∈ (s.erase k).erase b, f i) + f b + f k := by
    calc
      _ = (∑ i ∈ s.erase k, f i) + f k :=
        (Finset.sum_erase_add s f hk).symm
      _ = _ := by rw [← Finset.sum_erase_add (s.erase k) f hb']
  have hsum : (∑ i ∈ s, f i) ≤ m b * R * L - R * l k := by
    rw [hsplit, hfk]
    linarith
  have hid : 0 = q j * L + ∑ i ∈ s, f i := by
    have he := weighted_relation_recenter s m q l (q j)
    rw [htotal, hrelation] at he
    exact he
  have hbound : q j * L + (m b * R * L - R * l k) < 0 := by
    have ht := mul_lt_mul_of_pos_left hlarge hR
    have hn : q k * L < 0 := mul_neg_of_neg_of_pos hkneg hL
    have he : q j * L + (m b * R * L - R * l k) =
        q k * L + (R * ((m b + 1) * L) - R * l k) := by
      dsimp [R]
      ring
    rw [he]
    linarith
  linarith

end OrderedField

#print axioms weighted_relation_recenter
#print axioms weighted_relation_defect
#print axioms weighted_relation_no_positive_max
#print axioms weighted_relation_no_negative_min
#print axioms weighted_relation_single_bad_coordinate

end SemiprimeDiscussion
