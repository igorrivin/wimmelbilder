import Wimmelbilder.CommonFieldEndpointSource
import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Actual irreducibility over Z and Q for every nonzero endpoint coefficient
of the correct sign. Positivity of the literal endpoint product is derived.
The factor argument uses continuity, the intermediate value theorem, integer
unit values, and polynomial root counting. No irreducibility or congruence
condition on the coefficient is a premise. Source laws and costs are ordinary. -/

private theorem endpoint_real_eval_continuous (p : ℤ[X]) :
    Continuous (fun x : ℝ => p.eval₂ (Int.castRingHom ℝ) x) := by
  simp only [eval₂_eq_sum, Polynomial.sum]
  exact continuous_finsetSum _ (fun _ _ => continuous_const.mul (continuous_pow _))

private theorem endpoint_real_eval_int (p : ℤ[X]) (x : ℤ) :
    p.eval₂ (Int.castRingHom ℝ) (x : ℝ) = ((p.eval x : ℤ) : ℝ) :=
  Polynomial.eval₂_at_apply (p := p) (Int.castRingHom ℝ) x

/-- The literal endpoint product is at least one wherever the coefficient
and the endpoint displacement have the same weak sign. -/
theorem endpoint_positive_product (s : Finset ℤ) (e c : ℤ) (x : ℝ)
    (hside : 0 ≤ (c : ℝ) * (x - e)) :
    1 ≤ (endpointPolynomial s id e c).eval₂ (Int.castRingHom ℝ) x := by
  have hsq := sq_nonneg ((endpointTail s id e).eval₂ (Int.castRingHom ℝ) x)
  have hprod := mul_nonneg hside hsq
  simp only [endpointPolynomial, endpointKernel, eval₂_add, eval₂_one, eval₂_mul,
    eval₂_C, eval₂_sub, eval₂_X, eval₂_pow, id_eq]
  change 1 ≤ 1 + (c : ℝ) * ((x - (e : ℝ)) *
    (endpointTail s id e).eval₂ (Int.castRingHom ℝ) x ^ 2)
  nlinarith only [hprod]

private theorem endpoint_small_factor_unit
    (p a b : ℤ[X]) (s : Finset ℤ) (hs : s.Nonempty)
    (hab : p = a * b) (hvalues : ∀ x ∈ s, p.eval x = 1)
    (hpositive : ∀ i ∈ s, ∀ j ∈ s, ∀ x : ℝ,
      x ∈ Set.uIcc (i : ℝ) (j : ℝ) →
        0 < p.eval₂ (Int.castRingHom ℝ) x)
    (hdegree : a.natDegree < s.card) : IsUnit a := by
  obtain ⟨e, he⟩ := hs
  have hsign (x : ℤ) (hx : x ∈ s) : a.eval x = 1 ∨ a.eval x = -1 := by
    apply Int.eq_one_or_neg_one_of_mul_eq_one
    rw [← eval_mul, ← hab]
    exact hvalues x hx
  have hsame (x : ℤ) (hx : x ∈ s) : a.eval x = a.eval e := by
    by_contra hne
    have hbetween : (0 : ℝ) ∈ Set.uIcc
        (a.eval₂ (Int.castRingHom ℝ) (x : ℝ))
        (a.eval₂ (Int.castRingHom ℝ) (e : ℝ)) := by
      rw [endpoint_real_eval_int, endpoint_real_eval_int]
      rcases hsign x hx with hx1 | hx1 <;> rcases hsign e he with he1 | he1
      all_goals simp_all
    obtain ⟨z, hz, hzero⟩ :=
      intermediate_value_uIcc (endpoint_real_eval_continuous a).continuousOn hbetween
    change a.eval₂ (Int.castRingHom ℝ) z = 0 at hzero
    have hp := hpositive x hx e he z hz
    rw [hab, eval₂_mul, hzero, zero_mul] at hp
    exact (lt_irrefl 0) hp
  have ha : a = C (a.eval e) := by
    apply Polynomial.eq_of_natDegree_lt_card_of_eval_eq' a (C (a.eval e)) s
    · intro x hx
      simpa only [eval_C] using hsame x hx
    · simpa only [natDegree_C, max_zero] using hdegree
  rw [ha]
  exact Polynomial.isUnit_C.mpr (Int.isUnit_iff.mpr (hsign e he))

/-- The actual interval sign condition and unit node values imply integer
irreducibility below twice the node count. Small factors are proved constant
by IVT and root counting, rather than assumed to have constant sign. -/
theorem integer_polynomial_irreducible_of_positive_unit_values
    (p : ℤ[X]) (s : Finset ℤ) (hs : s.Nonempty)
    (hvalues : ∀ x ∈ s, p.eval x = 1)
    (hpositive : ∀ i ∈ s, ∀ j ∈ s, ∀ x : ℝ,
      x ∈ Set.uIcc (i : ℝ) (j : ℝ) →
        0 < p.eval₂ (Int.castRingHom ℝ) x)
    (hdegree : 0 < p.natDegree) (hbound : p.natDegree < 2 * s.card) :
    Irreducible p := by
  have hp0 : p ≠ 0 := by
    intro hp
    simp [hp] at hdegree
  constructor
  · intro hu
    have hz := Polynomial.natDegree_eq_zero_of_isUnit hu
    omega
  · intro a b hab
    have ha0 : a ≠ 0 := by intro ha; simp [ha] at hab; exact hp0 hab
    have hb0 : b ≠ 0 := by intro hb; simp [hb] at hab; exact hp0 hab
    have hdegrees := Polynomial.natDegree_mul ha0 hb0
    rw [← hab] at hdegrees
    have hsmall : a.natDegree < s.card ∨ b.natDegree < s.card := by omega
    rcases hsmall with ha | hb
    · exact Or.inl (endpoint_small_factor_unit p a b s hs hab hvalues hpositive ha)
    · exact Or.inr (endpoint_small_factor_unit p b a s hs
        (by rw [hab, mul_comm]) hvalues hpositive hb)

/-- Any nonzero integer coefficient of the correct endpoint sign gives an
irreducible integer endpoint polynomial. Distinct nodes are represented by
the actual finite set; no parity or primality condition on c is needed. -/
theorem endpoint_positive_irreducible_int (s : Finset ℤ) (e c : ℤ)
    (he : e ∈ s)
    (hendpoint : (0 < c ∧ ∀ i ∈ s, e ≤ i) ∨
      (c < 0 ∧ ∀ i ∈ s, i ≤ e)) :
    Irreducible (endpointPolynomial s id e c) := by
  have hc0 : c ≠ 0 := by rcases hendpoint with h | h <;> omega
  have hcard : 0 < s.card := Finset.card_pos.mpr ⟨e, he⟩
  have hdeg := (endpoint_source_degree s id e c he hc0).1
  apply integer_polynomial_irreducible_of_positive_unit_values
    (endpointPolynomial s id e c) s ⟨e, he⟩
  · exact (endpoint_source_values s id e c).1
  · intro i hi j hj x hx
    have hside : 0 ≤ (c : ℝ) * (x - e) := by
      change min (i : ℝ) (j : ℝ) ≤ x ∧ x ≤ max (i : ℝ) (j : ℝ) at hx
      rcases hendpoint with ⟨hc, hw⟩ | ⟨hc, hw⟩
      · have hci : (0 : ℝ) ≤ c := by exact_mod_cast le_of_lt hc
        have hei : (e : ℝ) ≤ i := by exact_mod_cast hw i hi
        have hej : (e : ℝ) ≤ j := by exact_mod_cast hw j hj
        exact mul_nonneg hci (sub_nonneg.mpr ((le_min hei hej).trans hx.1))
      · have hci : (c : ℝ) ≤ 0 := by exact_mod_cast le_of_lt hc
        have hie : (i : ℝ) ≤ e := by exact_mod_cast hw i hi
        have hje : (j : ℝ) ≤ e := by exact_mod_cast hw j hj
        exact mul_nonneg_of_nonpos_of_nonpos hci
          (sub_nonpos.mpr (hx.2.trans (max_le hie hje)))
    exact lt_of_lt_of_le (by norm_num) (endpoint_positive_product s e c x hside)
  · omega
  · omega

/-- The primitive endpoint polynomial is genuinely irreducible over Q,
by the preceding sign proof and official Gauss transfer. -/
theorem endpoint_positive_irreducible_rat (s : Finset ℤ) (e c : ℤ)
    (he : e ∈ s)
    (hendpoint : (0 < c ∧ ∀ i ∈ s, e ≤ i) ∨
      (c < 0 ∧ ∀ i ∈ s, i ≤ e)) :
    Irreducible ((endpointPolynomial s id e c).map (Int.castRingHom ℚ)) := by
  have hp : (endpointPolynomial s id e c).IsPrimitive := by
    intro a ha
    have hv : a ∣ (endpointPolynomial s id e c).eval e := by
      simpa only [eval_C] using Polynomial.eval_dvd (x := e) ha
    have hvalue := (endpoint_source_values s id e c).1 e he
    simp only [id_eq] at hvalue
    rw [hvalue] at hv
    exact isUnit_of_dvd_one hv
  exact (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast hp).mp
    (endpoint_positive_irreducible_int s e c he hendpoint)

#print axioms endpoint_positive_product
#print axioms integer_polynomial_irreducible_of_positive_unit_values
#print axioms endpoint_positive_irreducible_int
#print axioms endpoint_positive_irreducible_rat

end SemiprimeDiscussion
