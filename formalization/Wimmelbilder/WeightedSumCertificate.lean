import Mathlib.Algebra.Ring.Commute
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

/-! Classical weighted-sum certificates and their exponent reduction.
    No search, density, primality, complexity, or extraction algorithm is
    asserted. The root identities expose two weighted-factor candidates;
    candidate divisibility and any returned factor still need checking. -/

/-- The weighted-sum discriminant is the square of the weighted difference. -/
theorem weighted_sum_discriminant (a b p q : ℤ) :
    (a * q + b * p) ^ 2 - 4 * a * b * (p * q) = (a * q - b * p) ^ 2 := by
  ring

/-- Given the sum and absolute difference, the two roots are the weighted
    factors, with their order determined by the sign of the difference. -/
theorem weighted_sum_candidates
    (a b p q S D : ℤ)
    (hS : S = a * q + b * p) (hD : D = |a * q - b * p|) :
    ((S + D) / 2 = a * q ∧ (S - D) / 2 = b * p) ∨
      ((S + D) / 2 = b * p ∧ (S - D) / 2 = a * q) := by
  have htwo : (2 : ℤ) ≠ 0 := by decide
  rcases abs_choice (a * q - b * p) with hpos | hneg
  · left
    have hplus : S + D = 2 * (a * q) := by rw [hD, hpos, hS]; ring
    have hminus : S - D = 2 * (b * p) := by rw [hD, hpos, hS]; ring
    rw [hplus, hminus]
    exact ⟨Int.mul_ediv_cancel_left _ htwo, Int.mul_ediv_cancel_left _ htwo⟩
  · right
    have hplus : S + D = 2 * (b * p) := by rw [hD, hneg, hS]; ring
    have hminus : S - D = 2 * (a * q) := by rw [hD, hneg, hS]; ring
    rw [hplus, hminus]
    exact ⟨Int.mul_ediv_cancel_left _ htwo, Int.mul_ediv_cancel_left _ htwo⟩

/-- Nonnegative weighted factors give nonnegative integer root candidates. -/
theorem weighted_sum_candidates_nonneg
    (a b p q S D : ℤ)
    (hS : S = a * q + b * p) (hD : D = |a * q - b * p|)
    (haq : 0 ≤ a * q) (hbp : 0 ≤ b * p) :
    0 ≤ (S + D) / 2 ∧ 0 ≤ (S - D) / 2 := by
  rcases weighted_sum_candidates a b p q S D hS hD with ⟨hp, hm⟩ | ⟨hp, hm⟩
  · exact ⟨hp ▸ haq, hm ▸ hbp⟩
  · exact ⟨hp ▸ hbp, hm ▸ haq⟩

/-- A checked nonnegative square root of the discriminant is necessarily
    the absolute weighted difference, assuming the proposed sum is correct. -/
theorem weighted_discriminant_root
    (a b p q N S D : ℤ)
    (hN : N = p * q) (hS : S = a * q + b * p)
    (hDnonneg : 0 ≤ D) (hroot : D ^ 2 = S ^ 2 - 4 * a * b * N) :
    D = |a * q - b * p| := by
  have hsquare : D ^ 2 = (a * q - b * p) ^ 2 := by
    rw [hroot, hS, hN]
    exact weighted_sum_discriminant a b p q
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hsquare with hp | hm
  · have hnonneg : 0 ≤ a * q - b * p := hp ▸ hDnonneg
    exact hp.trans (abs_of_nonneg hnonneg).symm
  · have hnonpos : a * q - b * p ≤ 0 := by linarith
    exact hm.trans (abs_of_nonpos hnonpos).symm

/-- A nonnegative discriminant-square certificate yields the same two
    weighted-factor candidates without assuming their order. -/
theorem weighted_sum_square_certificate
    (a b p q N S D : ℤ)
    (hN : N = p * q) (hS : S = a * q + b * p)
    (hDnonneg : 0 ≤ D) (hroot : D ^ 2 = S ^ 2 - 4 * a * b * N) :
    ((S + D) / 2 = a * q ∧ (S - D) / 2 = b * p) ∨
      ((S + D) / 2 = b * p ∧ (S - D) / 2 = a * q) :=
  weighted_sum_candidates a b p q S D hS
    (weighted_discriminant_root a b p q N S D hN hS hDnonneg hroot)

/-- The signed difference has this orientation. -/
theorem weighted_exponent_difference (a b p q : ℤ) :
    a * q + b * p - (a * (p * q) + b) = (p - 1) * (b - a * q) := by
  ring

/-- A local exponent relation reduces the weighted sum to a public product
    exponent. Natural-power algebra suffices: even a monoid is enough. -/
theorem weighted_sum_power_reduction
    {G : Type*} [Monoid G] (u : G) (a b p q : ℕ)
    (hp : 1 ≤ p) (hu : u ^ (p - 1) = 1) :
    u ^ (a * q + b * p) = u ^ (a * (p * q) + b) := by
  have hup : u ^ p = u := by
    calc
      u ^ p = u ^ ((p - 1) + 1) := by rw [Nat.sub_add_cancel hp]
      _ = u ^ (p - 1) * u := pow_succ u (p - 1)
      _ = u := by rw [hu, one_mul]
  calc
    u ^ (a * q + b * p) = u ^ (a * q) * (u ^ p) ^ b := by
      rw [pow_add, Nat.mul_comm b p, pow_mul u p b]
    _ = u ^ (a * q) * u ^ b := by rw [hup]
    _ = (u ^ p) ^ (a * q) * u ^ b := by rw [hup]
    _ = u ^ (p * (a * q) + b) := by rw [pow_add, pow_mul u p (a * q)]
    _ = u ^ (a * (p * q) + b) := by congr 1; ring

#print axioms weighted_sum_discriminant
#print axioms weighted_sum_candidates
#print axioms weighted_sum_candidates_nonneg
#print axioms weighted_discriminant_root
#print axioms weighted_sum_square_certificate
#print axioms weighted_exponent_difference
#print axioms weighted_sum_power_reduction

end SemiprimeDiscussion
