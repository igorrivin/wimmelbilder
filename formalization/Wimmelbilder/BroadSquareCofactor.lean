import Wimmelbilder.PointPairArithmetic
import Wimmelbilder.MonomialCertificate
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Arithmetic for the broad-box square-cofactor construction. These
are actual finite counts and unit identities. Character estimates,
prime populations, interval-to-residue injections and source costs
remain outside this module. -/

/-- Squaring the acquired denominator Bezout certificate and using
the actual value equation constructs a certificate for (a,b). -/
theorem broad_square_primitive_certificate {R : Type*} [CommRing R]
    (Q r a b p l z s t : R)
    (hvalue : Q * a - r * b = -p * (l * z) ^ 2)
    (hunit : b * s + (p * l * z) * t = 1) :
    a * (-p * Q * t ^ 2) +
      b * (b * s ^ 2 + 2 * s * (p * l * z) * t + p * r * t ^ 2) = 1 := by
  calc
    _ = (b * s + (p * l * z) * t) ^ 2 -
        p * t ^ 2 * (Q * a - r * b + p * (l * z) ^ 2) := by ring
    _ = 1 := by rw [hunit, hvalue]; ring

def broadDivisorPairs {K : Type*} [Field K] [DecidableEq K]
    (roots quotients : Finset K) (r c : K) : Finset (K × K) :=
  (roots.product quotients).filter
    (fun x => x.1 ≠ 0 ∧ r * (x.2 * x.1) = c * x.1 ^ 2)

private theorem broad_divisor_linear {K : Type*} [Field K]
    (r c l j : K) (hl : l ≠ 0)
    (he : r * (j * l) = c * l ^ 2) : c * l = r * j := by
  apply mul_right_cancel₀ hl
  calc
    (c * l) * l = c * l ^ 2 := by ring
    _ = r * (j * l) := he.symm
    _ = (r * j) * l := by ring

/-- When a prime root divides its denominator, the literal congruence
determines that root from the quotient. Projection to that quotient
is an actual injection, so its finite cardinal is an upper bound. -/
theorem broad_divisor_pairs_card {K : Type*} [Field K] [DecidableEq K]
    (roots quotients : Finset K) (r c : K) (hc : c ≠ 0) :
    (broadDivisorPairs roots quotients r c).card ≤ quotients.card := by
  apply Finset.card_le_card_of_injOn Prod.snd
  · intro x hx
    exact (Finset.mem_product.mp (Finset.mem_filter.mp hx).1).2
  · intro x hx y hy hxy
    obtain ⟨_, hx0, he₁⟩ := Finset.mem_filter.mp hx
    obtain ⟨_, hy0, he₂⟩ := Finset.mem_filter.mp hy
    have h₁ := broad_divisor_linear r c x.1 x.2 hx0 he₁
    have h₂ := broad_divisor_linear r c y.1 y.2 hy0 he₂
    have hl : x.1 = y.1 := by
      apply mul_left_cancel₀ hc
      rw [h₁, h₂, hxy]
    exact Prod.ext hl hxy

def broadSquarePairs {K : Type*} [Field K] [DecidableEq K]
    (roots denominators : Finset K) (r c : K) : Finset (K × K) :=
  (roots.product denominators).filter (fun x => c * x.1 ^ 2 = r * x.2)

private theorem broad_square_fiber_card {K : Type*} [Field K] [DecidableEq K]
    (roots : Finset K) (r c b : K) (hc : c ≠ 0) :
    (roots.filter fun l => c * l ^ 2 = r * b).card ≤ 2 := by
  classical
  let S := roots.filter fun l => c * l ^ 2 = r * b
  by_cases hS : S = ∅
  · simp [show (roots.filter fun l => c * l ^ 2 = r * b) = ∅ from hS]
  obtain ⟨x, hx⟩ := Finset.nonempty_iff_ne_empty.mpr hS
  have hsub : S ⊆ {x, -x} := by
    intro y hy
    have he : y ^ 2 = x ^ 2 := by
      apply mul_left_cancel₀ hc
      exact (Finset.mem_filter.mp hy).2.trans (Finset.mem_filter.mp hx).2.symm
    have hz : (y - x) * (y + x) = 0 := by
      calc
        _ = y ^ 2 - x ^ 2 := by ring
        _ = 0 := sub_eq_zero.mpr he
    rcases mul_eq_zero.mp hz with hminus | hplus
    · have hyx : y = x := sub_eq_zero.mp hminus
      simp [hyx]
    · have hyx : y = -x := by
        calc
          y = (y + x) - x := by ring
          _ = -x := by rw [hplus]; ring
      simp [hyx]
  exact (Finset.card_le_card hsub).trans Finset.card_le_two

/-- Every denominator has at most two roots of the actual nonzero
quadratic. Summing its derived fiber counts bounds the complete pair
set; no root-count or probability bound is supplied as a premise. -/
theorem broad_square_pairs_card {K : Type*} [Field K] [DecidableEq K]
    (roots denominators : Finset K) (r c : K) (hc : c ≠ 0) :
    (broadSquarePairs roots denominators r c).card ≤ 2 * denominators.card := by
  classical
  have he : (broadSquarePairs roots denominators r c).card =
      ∑ b ∈ denominators, (roots.filter fun l => c * l ^ 2 = r * b).card := by
    unfold broadSquarePairs
    rw [Finset.card_filter]
    calc
      _ = ∑ b ∈ denominators, ∑ l ∈ roots,
          (if c * l ^ 2 = r * b then 1 else 0 : ℕ) :=
        Finset.sum_product_right roots denominators
          (fun x : K × K => (if c * x.1 ^ 2 = r * x.2 then 1 else 0 : ℕ))
      _ = _ := by
        apply Finset.sum_congr rfl
        intro b _hb
        rw [Finset.card_filter]
  rw [he]
  calc
    _ ≤ ∑ _b ∈ denominators, 2 := by
      apply Finset.sum_le_sum
      intro b _hb
      exact broad_square_fiber_card roots r c b hc
    _ = 2 * denominators.card := by simp [Nat.mul_comm]

/-- For every signed exponent pair with even total exponent, the
explicit public correction removes both square cofactors. Applying
this in the unit group supplies every inverse legitimately. -/
theorem broad_square_signed_correction {G : Type*} [CommGroup G]
    (p₁ p₂ z₁ z₂ : G) (c₁ c₂ e : ℤ) (he : 2 * e = c₁ + c₂) :
    p₁ ^ c₁ * p₂ ^ c₂ =
      (p₂ ^ e * (z₂ / z₁) ^ c₁) ^ 2 *
        ((p₁ * z₁ ^ 2) / (p₂ * z₂ ^ 2)) ^ c₁ := by
  let q := z₂ / z₁
  let η := (p₁ * z₁ ^ 2) / (p₂ * z₂ ^ 2)
  have hp : η * p₂ * q ^ 2 = p₁ := by
    simp [η, q, div_eq_mul_inv, mul_pow, mul_assoc, mul_comm, mul_left_comm]
  have hq : (q ^ 2) ^ c₁ = (q ^ c₁) ^ 2 := by
    simpa only [zpow_ofNat] using zpow_comm q (2 : ℤ) c₁
  have hpower : p₂ ^ (c₁ + c₂) = (p₂ ^ e) ^ 2 := by
    calc
      p₂ ^ (c₁ + c₂) = p₂ ^ (e * 2) := by congr 1; omega
      _ = (p₂ ^ e) ^ 2 := by simpa only [zpow_ofNat] using zpow_mul p₂ e (2 : ℤ)
  change p₁ ^ c₁ * p₂ ^ c₂ = (p₂ ^ e * q ^ c₁) ^ 2 * η ^ c₁
  calc
    _ = (η * p₂ * q ^ 2) ^ c₁ * p₂ ^ c₂ := by rw [hp]
    _ = η ^ c₁ * p₂ ^ (c₁ + c₂) * (q ^ c₁) ^ 2 := by
      rw [mul_zpow, mul_zpow, hq, zpow_add]
      simp only [mul_assoc, mul_comm, mul_left_comm]
    _ = (p₂ ^ e * q ^ c₁) ^ 2 * η ^ c₁ := by
      rw [hpower, mul_pow]
      simp only [mul_assoc, mul_comm]

#print axioms broad_square_primitive_certificate
#print axioms broad_divisor_pairs_card
#print axioms broad_square_pairs_card
#print axioms broad_square_signed_correction

end SemiprimeDiscussion
