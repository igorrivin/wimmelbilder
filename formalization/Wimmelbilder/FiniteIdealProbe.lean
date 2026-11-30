import Mathlib.Algebra.Polynomial.Div
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.Ideal.Span

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Two finite identities used by the quotient-ideal probe.  The first
multiplies actual lifted polynomial factors along an ideal filtration.
The second derives preservation of the generated ideal from the actual
polynomial division identity.  Characteristic-polynomial acquisition,
coefficient CRT, finite-module sampling, heights and costs are ordinary
arguments outside this module. -/

/-- Polynomial factors which successively lower an actual ideal
filtration from top to bottom have an evaluated product equal to zero. -/
theorem layer_product_annihilator {R : Type*} [CommRing R]
    (alpha : R) (n : ℕ) (J : ℕ → Ideal R) (p : ℕ → Polynomial R)
    (hzero : J 0 = ⊤) (hlast : J n = ⊥)
    (hstep : ∀ i < n, ∀ x ∈ J i, (p i).eval alpha * x ∈ J (i + 1)) :
    (∏ i ∈ Finset.range n, p i).eval alpha = 0 := by
  have hmem : ∀ k, k ≤ n → (∏ i ∈ Finset.range k, p i).eval alpha ∈ J k := by
    intro k
    induction k with
    | zero =>
        intro _
        simp [hzero]
    | succ k ih =>
        intro hk
        have hprev := ih (Nat.le_of_succ_le hk)
        have hnext := hstep k (Nat.lt_of_succ_le hk)
          ((∏ i ∈ Finset.range k, p i).eval alpha) hprev
        simpa only [Finset.prod_range_succ, Polynomial.eval_mul, mul_comm] using hnext
  have hfinal := hmem n le_rfl
  rw [hlast] at hfinal
  exact Ideal.mem_bot.mp hfinal

/-- The actual polynomial remainder has the same generated ideal
modulo any ideal containing the divisor's evaluation.  Monicity is
needed for the usual degree bound, but this equality is valid for every
divisor under Mathlib's `modByMonic` convention. -/
theorem polynomial_remainder_preserves_generated_ideal
    {R : Type*} [CommRing R] (alpha : R) (J : Ideal R)
    (beta H : Polynomial R) (hH : H.eval alpha ∈ J) :
    Ideal.span ({(beta %ₘ H).eval alpha} : Set R) ⊔ J =
      Ideal.span ({beta.eval alpha} : Set R) ⊔ J := by
  have hdiv : (beta %ₘ H).eval alpha +
      H.eval alpha * (beta /ₘ H).eval alpha = beta.eval alpha := by
    simpa only [Polynomial.eval_add, Polynomial.eval_mul] using
      congrArg (Polynomial.eval alpha) (Polynomial.modByMonic_add_div beta H)
  have hmul : H.eval alpha * (beta /ₘ H).eval alpha ∈ J :=
    J.mul_mem_right ((beta /ₘ H).eval alpha) hH
  apply le_antisymm
  · apply sup_le
    · apply (Ideal.span_singleton_le_iff_mem _).mpr
      have hb : beta.eval alpha ∈
          Ideal.span ({beta.eval alpha} : Set R) ⊔ J :=
        Submodule.mem_sup_left (Ideal.subset_span (by simp))
      have hm : H.eval alpha * (beta /ₘ H).eval alpha ∈
          Ideal.span ({beta.eval alpha} : Set R) ⊔ J :=
        Submodule.mem_sup_right hmul
      rw [eq_sub_iff_add_eq.mpr hdiv]
      exact (Ideal.span ({beta.eval alpha} : Set R) ⊔ J).sub_mem hb hm
    · exact le_sup_right
  · apply sup_le
    · apply (Ideal.span_singleton_le_iff_mem _).mpr
      have hr : (beta %ₘ H).eval alpha ∈
          Ideal.span ({(beta %ₘ H).eval alpha} : Set R) ⊔ J :=
        Submodule.mem_sup_left (Ideal.subset_span (by simp))
      have hm : H.eval alpha * (beta /ₘ H).eval alpha ∈
          Ideal.span ({(beta %ₘ H).eval alpha} : Set R) ⊔ J :=
        Submodule.mem_sup_right hmul
      rw [← hdiv]
      exact (Ideal.span ({(beta %ₘ H).eval alpha} : Set R) ⊔ J).add_mem hr hm
    · exact le_sup_right

#print axioms layer_product_annihilator
#print axioms polynomial_remainder_preserves_generated_ideal

end SemiprimeDiscussion
