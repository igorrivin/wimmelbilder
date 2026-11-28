import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Numerical profile inequalities for supplied affine-term ranks.
    The intended maximum R gives Phi = sum_i 2^(R-r_i). The rank data,
    surviving subsets, and join/intersection identities are hypotheses.
    This module does not acquire affine equations, prove rank-nullity,
    formalize a sampler, or bound total contraction work. -/

/-- The natural-number rank profile of a supplied finite list of terms. -/
def affineRankProfile {I : Type*} (terms : Finset I) (rank : I → ℕ) (R : ℕ) : ℕ :=
  ∑ i ∈ terms, 2 ^ (R - rank i)

/-- A profile bounds the number of supplied terms, including repetitions
    represented by distinct labels. -/
theorem affine_profile_card_le
    {I : Type*} (terms : Finset I) (rank : I → ℕ) (R : ℕ) :
    terms.card ≤ affineRankProfile terms rank R := by
  calc
    terms.card = ∑ _i ∈ terms, (1 : ℕ) := by simp
    _ ≤ affineRankProfile terms rank R := by
      apply Finset.sum_le_sum
      intro i _
      exact Nat.pow_pos (by decide)

/-- Dropping the same d ranks from every term and the common maximum
    preserves the profile exactly. -/
theorem affine_profile_uniform_drop
    {I : Type*} (terms : Finset I) (rank : I → ℕ) (R d : ℕ)
    (hDrop : ∀ i ∈ terms, d ≤ rank i)
    (hRank : ∀ i ∈ terms, rank i ≤ R) :
    affineRankProfile terms (fun i => rank i - d) (R - d) =
      affineRankProfile terms rank R := by
  apply Finset.sum_congr rfl
  intro i hi
  have hd := hDrop i hi
  have hr := hRank i hi
  have hExponent : R - d - (rank i - d) = R - rank i := by omega
  rw [hExponent]

/-- Raw private parity projection retains only a subset, subtracts the
    same d from each surviving rank, and may lower the final maximum.
    These supplied numerical conditions suffice for nonincrease. -/
theorem affine_profile_drop_subset
    {I : Type*} (terms live : Finset I) (rank : I → ℕ) (R R' d : ℕ)
    (hSubset : live ⊆ terms)
    (hDrop : ∀ i ∈ live, d ≤ rank i)
    (hRank : ∀ i ∈ live, rank i ≤ R)
    (hMaximum : R' + d ≤ R) :
    affineRankProfile live (fun i => rank i - d) R' ≤
      affineRankProfile terms rank R := by
  calc
    affineRankProfile live (fun i => rank i - d) R' ≤
        affineRankProfile live rank R := by
      apply Finset.sum_le_sum
      intro i hi
      have hd := hDrop i hi
      have hr := hRank i hi
      have hExponent : R' - (rank i - d) ≤ R - rank i := by omega
      exact Nat.pow_le_pow_right (by decide) hExponent
    _ ≤ affineRankProfile terms rank R := by
      exact Finset.sum_le_sum_of_subset_of_nonneg hSubset (fun _ _ _ => Nat.zero_le _)

/-- An exact join rank identity and an overlap interval of width omega
    bound the complete consistent-pair profile. Inconsistent pairs are
    represented by the zero branch; no pair independence is assumed. -/
theorem affine_profile_join_le
    {I J : Type*} (left : Finset I) (right : Finset J)
    (rankA : I → ℕ) (rankB : J → ℕ)
    (joined overlap : I → J → ℕ) (valid : I → J → Prop)
    [∀ i j, Decidable (valid i j)] (RA RB R hmin omega : ℕ)
    (hRankA : ∀ i ∈ left, rankA i ≤ RA)
    (hRankB : ∀ j ∈ right, rankB j ≤ RB)
    (hJoined : ∀ i ∈ left, ∀ j ∈ right, valid i j → joined i j ≤ R)
    (hIdentity : ∀ i ∈ left, ∀ j ∈ right, valid i j →
      joined i j + overlap i j = rankA i + rankB j)
    (hOverlap : ∀ i ∈ left, ∀ j ∈ right, valid i j →
      overlap i j ≤ hmin + omega)
    (hMaximum : R + hmin ≤ RA + RB) :
    (∑ i ∈ left, ∑ j ∈ right,
      if valid i j then 2 ^ (R - joined i j) else 0) ≤
      2 ^ omega * affineRankProfile left rankA RA * affineRankProfile right rankB RB := by
  calc
    (∑ i ∈ left, ∑ j ∈ right,
        if valid i j then 2 ^ (R - joined i j) else 0) ≤
        ∑ i ∈ left, ∑ j ∈ right,
          2 ^ omega * 2 ^ (RA - rankA i) * 2 ^ (RB - rankB j) := by
      apply Finset.sum_le_sum
      intro i hi
      apply Finset.sum_le_sum
      intro j hj
      by_cases hv : valid i j
      · simp only [hv, ↓reduceIte]
        have ha := hRankA i hi
        have hb := hRankB j hj
        have hc := hJoined i hi j hj hv
        have he := hIdentity i hi j hj hv
        have ho := hOverlap i hi j hj hv
        have hExponent : R - joined i j ≤
            omega + (RA - rankA i) + (RB - rankB j) := by omega
        calc
          _ ≤ 2 ^ (omega + (RA - rankA i) + (RB - rankB j)) :=
            Nat.pow_le_pow_right (by decide) hExponent
          _ = _ := by rw [pow_add, pow_add]
      · simp only [hv, ↓reduceIte]
        exact Nat.zero_le _
    _ = _ := by
      unfold affineRankProfile
      simp only [Finset.mul_sum, Finset.sum_mul, mul_assoc]
      rw [Finset.sum_comm]

#print axioms affine_profile_card_le
#print axioms affine_profile_uniform_drop
#print axioms affine_profile_drop_subset
#print axioms affine_profile_join_le

end SemiprimeDiscussion
