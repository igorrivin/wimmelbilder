import Wimmelbilder.PointPairArithmetic
import Mathlib.Algebra.Order.Ring.Abs

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Literal short-vector witness arithmetic. The code of a witness is
(v,v',k₁,k₂); the coordinate equations and a Bezout certificate derive
its injectivity. Prime populations, lattice reduction and probability
are not premises or conclusions of the finite cardinality theorem. -/

private theorem prime_anchor_short_multiple_zero (m x : ℤ)
    (hdiv : m ∣ x) (hshort : |x| < m) : x = 0 := by
  by_cases hx : 0 ≤ x
  · exact Int.eq_zero_of_dvd_of_nonneg_of_lt hx
      (by simpa only [abs_of_nonneg hx] using hshort) hdiv
  · have hn : 0 ≤ -x := by omega
    have hneg : -x = 0 := Int.eq_zero_of_dvd_of_nonneg_of_lt hn
      (by simpa only [abs_of_neg (by omega : x < 0)] using hshort)
      (Int.dvd_neg.mpr hdiv)
    omega

/-- An actual multiple last coordinate and the two original lattice
congruences force the same multiple in every sufficiently short coordinate. -/
theorem prime_anchor_multiple_coordinate
    (N H R u v u' v' c : ℤ)
    (hu : |u| ≤ H) (hu' : |u'| ≤ 2 * H) (hc : |c| ≤ 3)
    (hsize : 5 * H < N) (hv' : v' = c * v)
    (h₁ : N ∣ u - R * v) (h₂ : N ∣ u' - R * v') :
    u' = c * u := by
  obtain ⟨a, ha⟩ := h₁
  obtain ⟨b, hb⟩ := h₂
  have hdiv : N ∣ u' - c * u := by
    refine ⟨b - c * a, ?_⟩
    calc
      u' - c * u = (u' - R * v') - c * (u - R * v) := by rw [hv']; ring
      _ = N * (b - c * a) := by rw [ha, hb]; ring
  have hprod : |c * u| ≤ 3 * H := by
    rw [abs_mul]
    exact mul_le_mul hc hu (abs_nonneg _) (by norm_num)
  have hshort : |u' - c * u| < N := by
    calc
      |u' - c * u| = |u' + -(c * u)| := by rw [sub_eq_add_neg]
      _ ≤ |u'| + |-(c * u)| := abs_add_le _ _
      _ = |u'| + |c * u| := by rw [abs_neg]
      _ ≤ 5 * H := by linarith only [hu', hprod]
      _ < N := hsize
  exact sub_eq_zero.mp (prime_anchor_short_multiple_zero N _ hdiv hshort)

/-- The determinant equation derives the literal numerator bound for
each quotient coordinate of a short witness. -/
theorem prime_anchor_quotient_bound
    (N H u v u' v' k : ℤ) (hN : 0 ≤ N) (hH : 0 ≤ H)
    (hu : |u| ≤ H) (hv : |v| ≤ H)
    (hu' : |u'| ≤ 2 * H) (hv' : |v'| ≤ 2 * H)
    (heq : u * v' - u' * v = N * k) :
    N * |k| ≤ 4 * H ^ 2 := by
  have hp₁ : |u * v'| ≤ 2 * H ^ 2 := by
    rw [abs_mul]
    calc
      |u| * |v'| ≤ H * (2 * H) := mul_le_mul hu hv' (abs_nonneg _) hH
      _ = _ := by ring
  have hp₂ : |u' * v| ≤ 2 * H ^ 2 := by
    rw [abs_mul]
    calc
      |u'| * |v| ≤ (2 * H) * H :=
        mul_le_mul hu' hv (abs_nonneg _) (by omega)
      _ = _ := by ring
  calc
    N * |k| = |N * k| := by rw [abs_mul, abs_of_nonneg hN]
    _ = |u * v' - u' * v| := by rw [heq]
    _ ≤ |u * v'| + |u' * v| := by
      simpa only [sub_eq_add_neg, abs_neg] using
        (abs_add_le (u * v') (-(u' * v)))
    _ ≤ 4 * H ^ 2 := by linarith only [hp₁, hp₂]

/-- The actual Bezout relation and equal determinant quotients recover
both coordinates uniquely from a difference shorter than v. -/
theorem prime_anchor_coordinate_unique
    (N v v' k u u' w w' s t : ℤ) (hv : 0 < v)
    (hbezout : v * s + v' * t = 1)
    (hu : u * v' - u' * v = N * k)
    (hw : w * v' - w' * v = N * k)
    (hshort : |u - w| < v) : u = w ∧ u' = w' := by
  have hcross : (u - w) * v' = (u' - w') * v := by
    nlinarith only [hu, hw]
  have hdiv : v ∣ u - w := by
    refine ⟨(u - w) * s + (u' - w') * t, ?_⟩
    calc
      u - w = (u - w) * (v * s + v' * t) := by rw [hbezout, mul_one]
      _ = v * ((u - w) * s) + ((u - w) * v') * t := by ring
      _ = v * ((u - w) * s) + ((u' - w') * v) * t := by rw [hcross]
      _ = v * ((u - w) * s + (u' - w') * t) := by ring
  have heq : u = w := sub_eq_zero.mp
    (prime_anchor_short_multiple_zero v _ hdiv hshort)
  have hlast : (u' - w') * v = 0 := by rw [heq, sub_self, zero_mul] at hcross; exact hcross.symm
  have hzero : u' - w' = 0 :=
    (mul_eq_zero.mp hlast).resolve_right (ne_of_gt hv)
  exact ⟨heq, sub_eq_zero.mp hzero⟩

structure PrimeAnchorWitness where
  u₁ : ℤ
  u₂ : ℤ
  v : ℤ
  u₁' : ℤ
  u₂' : ℤ
  v' : ℤ
  k₁ : ℤ
  k₂ : ℤ
  deriving DecidableEq

structure PrimeAnchorWitness.Valid (N H : ℤ) (x : PrimeAnchorWitness) : Prop where
  v_pos : 0 < x.v
  v_lower : H < 2 * x.v
  u₁_lower : H < 2 * x.u₁
  u₁_upper : x.u₁ ≤ H
  u₂_lower : H < 2 * x.u₂
  u₂_upper : x.u₂ ≤ H
  bezout : ∃ s t : ℤ, x.v * s + x.v' * t = 1
  equation₁ : x.u₁ * x.v' - x.u₁' * x.v = N * x.k₁
  equation₂ : x.u₂ * x.v' - x.u₂' * x.v = N * x.k₂

def primeAnchorWitnessCode (x : PrimeAnchorWitness) : (ℤ × ℤ) × (ℤ × ℤ) :=
  ((x.v, x.v'), (x.k₁, x.k₂))

noncomputable def primeAnchorWitnessSet
    (records : Finset PrimeAnchorWitness) (V V' K : Finset ℤ)
    (N H : ℤ) : Finset PrimeAnchorWitness := by
  classical
  exact records.filter (fun x => x.v ∈ V ∧ x.v' ∈ V' ∧
    x.k₁ ∈ K ∧ x.k₂ ∈ K ∧ x.Valid N H)

/-- The code (v,v',k₁,k₂) is derived to be injective on the actual
integer witnesses. The bound is not supplied as a count or an
injectivity hypothesis. Empty sets are permitted. -/
theorem prime_anchor_witness_card
    (records : Finset PrimeAnchorWitness) (V V' K : Finset ℤ)
    (N H : ℤ) :
    (primeAnchorWitnessSet records V V' K N H).card ≤
      V.card * V'.card * K.card ^ 2 := by
  classical
  have hc : ((V.product V').product (K.product K)).card =
      V.card * V'.card * K.card ^ 2 := by simp [pow_two, Nat.mul_assoc]
  rw [← hc]
  apply Finset.card_le_card_of_injOn primeAnchorWitnessCode
  · intro x hx
    rcases (Finset.mem_filter.mp hx).2 with ⟨hv, hv', hk₁, hk₂, _⟩
    exact Finset.mem_product.mpr
      ⟨Finset.mem_product.mpr ⟨hv, hv'⟩, Finset.mem_product.mpr ⟨hk₁, hk₂⟩⟩
  · intro x hx y hy heq
    rcases (Finset.mem_filter.mp hx).2 with ⟨_, _, _, _, hxvalid⟩
    rcases (Finset.mem_filter.mp hy).2 with ⟨_, _, _, _, hyvalid⟩
    have hv : x.v = y.v := congrArg (fun z : (ℤ × ℤ) × (ℤ × ℤ) => z.1.1) heq
    have hv' : x.v' = y.v' := congrArg (fun z : (ℤ × ℤ) × (ℤ × ℤ) => z.1.2) heq
    have hk₁ : x.k₁ = y.k₁ := congrArg (fun z : (ℤ × ℤ) × (ℤ × ℤ) => z.2.1) heq
    have hk₂ : x.k₂ = y.k₂ := congrArg (fun z : (ℤ × ℤ) × (ℤ × ℤ) => z.2.2) heq
    obtain ⟨s, t, hbezout⟩ := hxvalid.bezout
    have hshort₁ : |x.u₁ - y.u₁| < x.v := by
      have h₁ := hxvalid.u₁_lower
      have h₂ := hxvalid.u₁_upper
      have h₃ := hyvalid.u₁_lower
      have h₄ := hyvalid.u₁_upper
      have h₅ := hxvalid.v_lower
      apply abs_lt.mpr
      omega
    have hshort₂ : |x.u₂ - y.u₂| < x.v := by
      have h₁ := hxvalid.u₂_lower
      have h₂ := hxvalid.u₂_upper
      have h₃ := hyvalid.u₂_lower
      have h₄ := hyvalid.u₂_upper
      have h₅ := hxvalid.v_lower
      apply abs_lt.mpr
      omega
    have hy₁ : y.u₁ * x.v' - y.u₁' * x.v = N * x.k₁ := by
      simpa only [hv, hv', hk₁] using hyvalid.equation₁
    have hy₂ : y.u₂ * x.v' - y.u₂' * x.v = N * x.k₂ := by
      simpa only [hv, hv', hk₂] using hyvalid.equation₂
    obtain ⟨hu₁, hu₁'⟩ := prime_anchor_coordinate_unique
      N x.v x.v' x.k₁ x.u₁ x.u₁' y.u₁ y.u₁' s t
      hxvalid.v_pos hbezout hxvalid.equation₁ hy₁ hshort₁
    obtain ⟨hu₂, hu₂'⟩ := prime_anchor_coordinate_unique
      N x.v x.v' x.k₂ x.u₂ x.u₂' y.u₂ y.u₂' s t
      hxvalid.v_pos hbezout hxvalid.equation₂ hy₂ hshort₂
    cases x
    cases y
    simp_all

#print axioms prime_anchor_multiple_coordinate
#print axioms prime_anchor_quotient_bound
#print axioms prime_anchor_coordinate_unique
#print axioms prime_anchor_witness_card

end SemiprimeDiscussion
