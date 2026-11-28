import Wimmelbilder.TranslatedBoundaryPool

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual quotient arithmetic for the low-slope pullback. The finite
breakpoint container and atom-space reduction remain ordinary proofs. -/

theorem carry_product_quotient (K c t y : ℕ) (hK : 0 < K) :
    c * t * y / K = c * ((t * y) % K) / K + c * (t * y / K) := by
  have he := Nat.mod_add_div (t * y) K
  calc
    c * t * y / K = (c * ((t * y) % K) + K * (c * (t * y / K))) / K := by
      congr 1
      calc
        c * t * y = c * (t * y) := by ring
        _ = c * ((t * y) % K + K * (t * y / K)) := by rw [he]
        _ = _ := by ring
    _ = _ := Nat.add_mul_div_left _ _ hK

/-- The product scale is retained as an actual natural number, so no lift
phase is discarded by reducing it modulo K. -/
theorem odd_carry_composition (K c t y : ℕ) (hK : 0 < K)
    (hc : c % 2 = 1) :
    (c * ((t * y) % K) / K) % 2 =
      ((c * t * y / K) % 2 + (t * y / K) % 2) % 2 := by
  have he := congrArg (fun n : ℕ => n % 2) (carry_product_quotient K c t y hK)
  have hcq : (c * (t * y / K)) % 2 = (t * y / K) % 2 := by
    rw [Nat.mul_mod, hc]
    simp
  rw [Nat.add_mod, hcq] at he
  omega

private theorem quotient_sum_of_multiple (K x z n : ℕ) (hK : 0 < K)
    (hSum : x + z = K * n) (hNonzero : z % K ≠ 0) :
    x / K + z / K + 1 = n := by
  have hx := Nat.mod_add_div x K
  have hz := Nat.mod_add_div z K
  have hxr := Nat.mod_lt x hK
  have hzr := Nat.mod_lt z hK
  have hPositive : 0 < z % K := by omega
  have he : K * (x / K + z / K) + (x % K + z % K) = K * n := by
    nlinarith [Nat.zero_le (x % K)]
  have hLt : x / K + z / K < n := by
    by_contra hn
    have hm := Nat.mul_le_mul_left K (show n ≤ x / K + z / K by omega)
    omega
  have hLe : n ≤ x / K + z / K + 1 := by
    by_contra hn
    have hm := Nat.mul_le_mul_left K
      (show x / K + z / K + 2 ≤ n by omega)
    nlinarith
  omega

/-- An even modulus and an odd product exclude the zero-remainder edge.
Canonical y is unnecessary: the identity holds for every odd y. -/
theorem low_slope_complementary_scale_carry (K c y : ℕ) (hK : 0 < K)
    (hEven : K % 2 = 0) (hc : c % 2 = 1) (hy : y % 2 = 1)
    (hScale : c ≤ 2 * K) :
    ((2 * K - c) * y / K) % 2 = (1 + (c * y / K) % 2) % 2 := by
  have hNonzero : (c * y) % K ≠ 0 := by
    intro hz
    have he := congrArg (fun n : ℕ => n % 2) (Nat.mod_add_div (c * y) K)
    simp [Nat.mul_mod, hEven, hc, hy, hz] at he
  have hSum : (2 * K - c) * y + c * y = K * (2 * y) := by
    calc
      (2 * K - c) * y + c * y = ((2 * K - c) + c) * y := by ring
      _ = K * (2 * y) := by rw [Nat.sub_add_cancel hScale]; ring
  have he := quotient_sum_of_multiple K ((2 * K - c) * y) (c * y)
    (2 * y) hK hSum hNonzero
  omega

/-- The low-slope expression with delta=2K-c*t is an actual carry identity.
The application separately proves that delta is small. -/
theorem reflected_scale_pullback (K c t y : ℕ) (hK : 0 < K)
    (hEven : K % 2 = 0) (hc : c % 2 = 1) (ht : t % 2 = 1)
    (hy : y % 2 = 1) (hScale : c * t < 2 * K) :
    (c * ((t * y) % K) / K) % 2 =
      (1 + (((2 * K - c * t) * y / K) % 2) + (t * y / K) % 2) % 2 := by
  have hct : (c * t) % 2 = 1 := by simp [Nat.mul_mod, hc, ht]
  have he := low_slope_complementary_scale_carry K (c * t) y hK hEven hct hy (by omega)
  have hp := odd_carry_composition K c t y hK hc
  simp only [Nat.mul_assoc] at he hp ⊢
  omega

/-- A short modular step whose forward and wrapped lengths both exceed an
interval width cannot join two points of that interval. -/
theorem modular_step_not_both_in_interval (K L S step x : ℕ)
    (hStep : step < K) (hForward : S - L < step)
    (hWrapped : S - L < K - step) :
    ¬ (L ≤ x % K ∧ x % K ≤ S ∧
      L ≤ (x + step) % K ∧ (x + step) % K ≤ S) := by
  intro hBoth
  have hK : 0 < K := by omega
  have hr := Nat.mod_lt x hK
  have he : (x + step) % K = (x % K + step) % K := by
    simp [Nat.add_mod, Nat.mod_eq_of_lt hStep]
  by_cases hLow : x % K + step < K
  · rw [Nat.mod_eq_of_lt hLow] at he
    omega
  · rw [Nat.mod_eq_sub_mod (show K ≤ x % K + step by omega),
      Nat.mod_eq_of_lt (show x % K + step - K < K by omega)] at he
    omega

theorem no_adjacent_mod_eight_preimages (K t S y : ℕ)
    (hStep : 8 * t < K) (hForward : S - 2 < 8 * t)
    (hWrapped : S - 2 < K - 8 * t) :
    ¬ (2 ≤ (t * y) % K ∧ (t * y) % K ≤ S ∧
      2 ≤ (t * (y + 8)) % K ∧ (t * (y + 8)) % K ≤ S) := by
  have he : t * (y + 8) = t * y + 8 * t := by ring
  rw [he]
  exact modular_step_not_both_in_interval K 2 S (8 * t) (t * y)
    hStep hForward hWrapped

#print axioms carry_product_quotient
#print axioms odd_carry_composition
#print axioms low_slope_complementary_scale_carry
#print axioms reflected_scale_pullback
#print axioms modular_step_not_both_in_interval
#print axioms no_adjacent_mod_eight_preimages

end SemiprimeDiscussion
