import Wimmelbilder.QuarterPrefixCarry

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An acquired odd scale whose first carry is exactly a requested source
split on a supplied short interval. No global support or tensor-value
claim follows from this local pattern. -/

def boundaryOddCeiling (K a : ℕ) : ℕ :=
  2 * ((K + a - 1) / (2 * a)) + 1

theorem boundary_odd_ceiling_odd (K a : ℕ) :
    boundaryOddCeiling K a % 2 = 1 := by
  unfold boundaryOddCeiling
  omega

/-- This is the actual odd ceiling, including the case that a divides K. -/
theorem boundary_odd_ceiling_product (K a : ℕ) (ha : 0 < a) :
    K ≤ boundaryOddCeiling K a * a ∧
      boundaryOddCeiling K a * a < K + 2 * a := by
  have he := Nat.mod_add_div (K + a - 1) (2 * a)
  have hr := Nat.mod_lt (K + a - 1) (by omega : 0 < 2 * a)
  have hs : K + a - 1 + 1 = K + a := by omega
  unfold boundaryOddCeiling
  constructor <;> nlinarith [Nat.zero_le ((K + a - 1) % (2 * a))]

theorem boundary_odd_ceiling_minimal (K a d : ℕ) (ha : 0 < a)
    (hd : d % 2 = 1) (hKd : K ≤ d * a) :
    boundaryOddCeiling K a ≤ d := by
  have hc := boundary_odd_ceiling_odd K a
  have hb := (boundary_odd_ceiling_product K a ha).2
  by_contra h
  have hgap : d + 2 ≤ boundaryOddCeiling K a := by omega
  have hm := Nat.mul_le_mul_right a hgap
  nlinarith

def boundaryCarryAdmissible (K a r c : ℕ) : Prop :=
  c % 2 = 1 ∧ c < K ∧ c * (a - 2) < K ∧ K ≤ c * a ∧ c * r < 2 * K

/-- The actual constructed scale lies in the full first-carry pool. The
square bound and source split inequality are explicit hypotheses. -/
theorem boundary_odd_ceiling_admissible (K a r : ℕ)
    (ha : 3 ≤ a) (har : a ≤ r) (hr : r + 2 ≤ 2 * a) (hSquare : r * r < K) :
    boundaryCarryAdmissible K a r (boundaryOddCeiling K a) := by
  let c := boundaryOddCeiling K a
  have hProd := boundary_odd_ceiling_product K a (by omega)
  change K ≤ c * a ∧ c * a < K + 2 * a at hProd
  have haa : a * a < K := lt_of_le_of_lt (Nat.mul_le_mul har har) hSquare
  have hac : a < c := by
    by_contra h
    have hm := Nat.mul_le_mul_right a (show c ≤ a by omega)
    omega
  have hsplit : c * (a - 2) + 2 * c = c * a := by
    calc
      c * (a - 2) + 2 * c = c * ((a - 2) + 2) := by ring
      _ = c * a := by rw [Nat.sub_add_cancel (by omega)]
  have hBefore : c * (a - 2) < K := by omega
  have hcr : c ≤ c * (a - 2) := by
    simpa only [Nat.mul_one] using
      Nat.mul_le_mul_left c (show 1 ≤ a - 2 by omega)
  have hCanonical : c < K := lt_of_le_of_lt hcr hBefore
  have harK : a * r < K :=
    lt_of_le_of_lt (Nat.mul_le_mul_right r har) hSquare
  have hMul : (c * a) * r < (K + 2 * a) * r :=
    Nat.mul_lt_mul_of_pos_right hProd.2 (by omega)
  have hEnd := Nat.mul_le_mul_left K hr
  have hScaled : a * (c * r) < a * (2 * K) := by nlinarith
  have hAfter : c * r < 2 * K :=
    (Nat.mul_lt_mul_left (by omega : 0 < a)).mp hScaled
  exact ⟨boundary_odd_ceiling_odd K a, hCanonical, hBefore, hProd.1, hAfter⟩

/-- Every admissible scale has this exact quotient, not merely its parity,
on odd points of the retained source interval. -/
theorem boundary_carry_quotient (K a r c x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (ha : a % 2 = 1) (hx : x % 2 = 1) (hxr : x ≤ r) :
    c * x / K = if a ≤ x then 1 else 0 := by
  rcases hc with ⟨_, _, hBefore, hAt, hAfter⟩
  by_cases hax : a ≤ x
  · rw [ite_eq_left hax]
    apply Nat.div_eq_of_lt_le
    · have hm := Nat.mul_le_mul_left c hax
      omega
    · have hm := Nat.mul_le_mul_left c hxr
      omega
  · rw [ite_eq_right hax]
    apply Nat.div_eq_of_lt
    have hgap : x ≤ a - 2 := by omega
    exact lt_of_le_of_lt (Nat.mul_le_mul_left c hgap) hBefore

theorem boundary_carry_bit (K a r c x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (ha : a % 2 = 1) (hx : x % 2 = 1) (hxr : x ≤ r) :
    (c * x / K) % 2 = if a ≤ x then 1 else 0 := by
  rw [boundary_carry_quotient K a r c x hc ha hx hxr]
  split_ifs <;> rfl

theorem canonical_boundary_carry_bit (K a r x : ℕ)
    (ha : 3 ≤ a) (har : a ≤ r) (hr : r + 2 ≤ 2 * a) (hSquare : r * r < K)
    (haOdd : a % 2 = 1) (hx : x % 2 = 1) (hxr : x ≤ r) :
    (boundaryOddCeiling K a * x / K) % 2 = if a ≤ x then 1 else 0 := by
  exact boundary_carry_bit K a r (boundaryOddCeiling K a) x
    (boundary_odd_ceiling_admissible K a r ha har hr hSquare) haOdd hx hxr

/-- All choices in the pool have the same local pattern. No equality is
claimed outside the supplied source range. -/
theorem boundary_pool_local_pattern (K a r c d x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (hd : boundaryCarryAdmissible K a r d)
    (ha : a % 2 = 1) (hx : x % 2 = 1) (hxr : x ≤ r) :
    c * x / K = d * x / K := by
  rw [boundary_carry_quotient K a r c x hc ha hx hxr,
    boundary_carry_quotient K a r d x hd ha hx hxr]

/-- A common outside band where every pool scale has quotient two. -/
theorem boundary_pool_second_band (K a r c x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (hLo : 2 * a ≤ x) (hHi : 2 * x ≤ 3 * r) :
    c * x / K = 2 := by
  rcases hc with ⟨_, _, _, hAt, hAfter⟩
  have hMulLo := Nat.mul_le_mul_left c hLo
  have hMulHi := Nat.mul_le_mul_left c hHi
  apply Nat.div_eq_of_lt_le <;> nlinarith

/-- A second common outside band where every pool scale has quotient three.
The upper endpoint is inclusive because the pool has c*r < 2*K. -/
theorem boundary_pool_third_band (K a r c x : ℕ)
    (hc : boundaryCarryAdmissible K a r c)
    (hLo : 3 * a ≤ x) (hHi : x ≤ 2 * r) :
    c * x / K = 3 := by
  rcases hc with ⟨_, _, _, hAt, hAfter⟩
  have hMulLo := Nat.mul_le_mul_left c hLo
  have hMulHi := Nat.mul_le_mul_left c hHi
  apply Nat.div_eq_of_lt_le <;> nlinarith

#print axioms boundary_odd_ceiling_odd
#print axioms boundary_odd_ceiling_product
#print axioms boundary_odd_ceiling_minimal
#print axioms boundary_odd_ceiling_admissible
#print axioms boundary_carry_quotient
#print axioms boundary_carry_bit
#print axioms canonical_boundary_carry_bit
#print axioms boundary_pool_local_pattern
#print axioms boundary_pool_second_band
#print axioms boundary_pool_third_band

end SemiprimeDiscussion
