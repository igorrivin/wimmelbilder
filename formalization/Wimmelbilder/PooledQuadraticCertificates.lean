import Wimmelbilder.QuadraticSquareClassKernel
import Wimmelbilder.KernelParityLift

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Pool rational descent certificates from different quadratic fields.
The final identities take place in one commutative group, for example
the units modulo N; no compositum of the quadratic fields is an input.
The local two-sign lemma justifies the integer gcd sign selection used
to make every scalar descent representative a unit modulo N. -/

/-- An integral element with square norm supplies both explicit descent
identities. The scalar trace and norm equation are retained literally. -/
theorem integral_quadratic_descent_signs
    {R : Type*} [CommRing R] (a t s : R)
    (hquad : a ^ 2 - t * a + s ^ 2 = 0) :
    a * (t + 2 * s) = (a + s) ^ 2 ∧
      a * (t - 2 * s) = (a - s) ^ 2 := by
  constructor
  · calc
      _ = (a + s) ^ 2 - (a ^ 2 - t * a + s ^ 2) := by ring
      _ = _ := by rw [hquad]; ring
  · calc
      _ = (a - s) ^ 2 - (a ^ 2 - t * a + s ^ 2) := by ring
      _ = _ := by rw [hquad]; ring

/-- At an odd residue field, the two scalar representatives cannot both
vanish when the specialized integral element is nonzero. Consequently
gcd testing one sign either splits the modulus or permits a unit sign. -/
theorem integral_quadratic_descent_nonvanishing
    {F : Type*} [Field F] (a t s : F)
    (htwo : (2 : F) ≠ 0) (ha : a ≠ 0)
    (hquad : a ^ 2 - t * a + s ^ 2 = 0) :
    t + 2 * s ≠ 0 ∨ t - 2 * s ≠ 0 := by
  obtain ⟨hp, hm⟩ := integral_quadratic_descent_signs a t s hquad
  by_cases hplus : t + 2 * s = 0
  · right
    intro hminus
    have hpsq : (a + s) ^ 2 = 0 := by rw [← hp, hplus, mul_zero]
    have hmsq : (a - s) ^ 2 = 0 := by rw [← hm, hminus, mul_zero]
    have hp0 : a + s = 0 := mul_self_eq_zero.mp (by simpa [pow_two] using hpsq)
    have hm0 : a - s = 0 := mul_self_eq_zero.mp (by simpa [pow_two] using hmsq)
    have hz : (2 : F) * a = 0 := by
      calc
        _ = (a + s) + (a - s) := by ring
        _ = 0 := by rw [hp0, hm0]; ring
    exact ha ((mul_eq_zero.mp hz).resolve_left htwo)
  · exact Or.inl hplus

/-- A shared rational relation combines rows from arbitrarily many
quadratic blocks. Only their actual unit certificates are needed. -/
theorem pooled_quadratic_square_certificate
    {I J G : Type*} [Fintype I] [Fintype J] [CommGroup G]
    (R κ a : I → G) (Δ δ : J → G) (e : I → ℕ) (f : J → ℕ) (q : G)
    (ha : ∀ i, (a i) ^ 2 = R i * κ i)
    (hδ : ∀ j, (δ j) ^ 2 = Δ j)
    (hq : q ^ 2 = (∏ i, (κ i) ^ e i) * (∏ j, (Δ j) ^ f j)) :
    ((∏ i, (a i) ^ e i) * (∏ j, (δ j) ^ f j) / q) ^ 2 =
      ∏ i, (R i) ^ e i := by
  have hrows : (∏ i, (a i) ^ e i) ^ 2 =
      (∏ i, (R i) ^ e i) * (∏ i, (κ i) ^ e i) := by
    rw [← Finset.prod_pow]
    calc
      _ = ∏ i, ((a i) ^ 2) ^ e i := by
        apply Finset.prod_congr rfl
        intro i _
        exact pow_right_comm _ _ _
      _ = ∏ i, (R i * κ i) ^ e i := by simp only [ha]
      _ = _ := by simp only [mul_pow, Finset.prod_mul_distrib]
  have hhelpers : (∏ j, (δ j) ^ f j) ^ 2 = ∏ j, (Δ j) ^ f j := by
    rw [← Finset.prod_pow]
    apply Finset.prod_congr rfl
    intro j _
    rw [pow_right_comm, hδ]
  rw [div_pow, mul_pow, hrows, hhelpers, mul_assoc, hq]
  exact mul_div_cancel_right _ _

/-- The shared certificate also gives the exact original binary product.
This includes the even-exponent correction across every acquired block. -/
theorem pooled_quadratic_original_root
    {I J H G : Type*} [Fintype I] [Fintype J] [Fintype H] [CommGroup G]
    (x : I → G) (B : I → J → ℤ)
    (κ a : J → G) (Δ δ : H → G) (e : J → ℕ) (f : H → ℕ) (q : G)
    (ha : ∀ j, (a j) ^ 2 = (∏ i, x i ^ B i j) * κ j)
    (hδ : ∀ h, (δ h) ^ 2 = Δ h)
    (hq : q ^ 2 = (∏ j, (κ j) ^ e j) * (∏ h, (Δ h) ^ f h)) :
    (((∏ j, (a j) ^ e j) * (∏ h, (δ h) ^ f h) / q) /
      (∏ i, x i ^ ((∑ j, B i j * (e j : ℤ)) / 2))) ^ 2 =
      ∏ i, x i ^ ((∑ j, B i j * (e j : ℤ)) % 2) := by
  apply kernel_parity_root_correction x B (fun j => (e j : ℤ))
  simpa only [zpow_natCast] using pooled_quadratic_square_certificate
    (fun j => ∏ i, x i ^ B i j) κ a Δ δ e f q ha hδ hq

#print axioms integral_quadratic_descent_signs
#print axioms integral_quadratic_descent_nonvanishing
#print axioms pooled_quadratic_square_certificate
#print axioms pooled_quadratic_original_root

end SemiprimeDiscussion
