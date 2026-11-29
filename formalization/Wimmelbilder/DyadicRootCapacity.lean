import Mathlib.Algebra.Ring.Commute
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Nat.Factorization.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual finite root and divisibility bounds used for the nonunit
denominator branch of the Farey sampler.  No sampler, CRT reconstruction,
root-capacity assumption, or running-time bound is supplied here. -/

section Roots
variable {K L : Type*} [CommRing K] [NoZeroDivisors K] [Monoid L]

/-- Fixing the second coordinate of two actual product square roots
leaves only the two signs of the first coordinate. -/
theorem product_square_roots_fixed_second {w x z : K × L}
    (hx : x ^ 2 = w) (hz : z ^ 2 = w) (hs : x.2 = z.2) :
    x = z ∨ x = (-z.1, z.2) := by
  have hp : x.1 ^ 2 = z.1 ^ 2 := congrArg Prod.fst (hx.trans hz.symm)
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hp with h | h
  · exact Or.inl (Prod.ext h hs)
  · exact Or.inr (Prod.ext h hs)

variable [Fintype K] [Fintype L]

noncomputable def fixedSecondSquareRoots (w : K × L) (y : L) : Finset (K × L) := by
  classical
  exact Finset.univ.filter (fun x => x ^ 2 = w ∧ x.2 = y)

/-- The actual filtered product-root fiber has at most two elements,
including when it is empty or the two signs coincide. -/
theorem fixed_second_square_roots_card (w : K × L) (y : L) :
    (fixedSecondSquareRoots w y).card ≤ 2 := by
  classical
  by_cases hn : (fixedSecondSquareRoots w y).Nonempty
  · obtain ⟨z, hz⟩ := hn
    have hz' : z ^ 2 = w ∧ z.2 = y := by
      simpa [fixedSecondSquareRoots] using hz
    have hsub : fixedSecondSquareRoots w y ⊆ {z, (-z.1, z.2)} := by
      intro x hx
      have hx' : x ^ 2 = w ∧ x.2 = y := by
        simpa [fixedSecondSquareRoots] using hx
      have he := product_square_roots_fixed_second hx'.1 hz'.1
        (hx'.2.trans hz'.2.symm)
      simpa only [Finset.mem_insert, Finset.mem_singleton] using he
    exact (Finset.card_le_card hsub).trans Finset.card_le_two
  · simp [Finset.not_nonempty_iff_eq_empty.mp hn]

end Roots

/-- The actual positive dyadic block, with its divisibility filter. -/
def dyadicDivisibleSlots (T d : ℕ) : Finset ℕ :=
  (Finset.Ico T (2 * T)).filter (fun t => d ∣ t)

/-- A dyadic block contains no more positive multiples than the entire
initial interval.  Their exact floor count cancels the divisor weight.
This stronger bound implies the ordinary bound by 3*T. -/
theorem dyadic_divisible_slots_weight (T d : ℕ) (hT : 0 < T) :
    d * (dyadicDivisibleSlots T d).card ≤ 2 * T := by
  have hsub : dyadicDivisibleSlots T d ⊆
      (Finset.Ioc 0 (2 * T)).filter (fun t => d ∣ t) := by
    intro t ht
    rcases Finset.mem_filter.mp ht with ⟨hi, hd⟩
    rcases Finset.mem_Ico.mp hi with ⟨hl, hu⟩
    exact Finset.mem_filter.mpr
      ⟨Finset.mem_Ioc.mpr ⟨hT.trans_le hl, hu.le⟩, hd⟩
  have hc := Finset.card_le_card hsub
  rw [Nat.Ioc_filter_dvd_card_eq_div] at hc
  calc
    d * (dyadicDivisibleSlots T d).card ≤ d * (2 * T / d) :=
      Nat.mul_le_mul_left d hc
    _ ≤ 2 * T := by
      simpa only [Nat.mul_comm] using Nat.div_mul_le_self (2 * T) d

#print axioms product_square_roots_fixed_second
#print axioms fixed_second_square_roots_card
#print axioms dyadic_divisible_slots_weight

end SemiprimeDiscussion
