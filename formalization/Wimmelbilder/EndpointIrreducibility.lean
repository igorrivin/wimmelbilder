import Wimmelbilder.CommonFieldEndpointSource
import Mathlib.RingTheory.Polynomial.Eisenstein.Criterion
import Mathlib.RingTheory.Polynomial.GaussLemma

/-!
Actual irreducibility of the endpoint product over the integers and the
rationals. The reciprocal coefficient conditions come from the literal
endpoint source. Standard Eisenstein and Gauss theorems supply the two
irreducibility steps; no irreducibility premise is used by either public
theorem. Signature, fields, units, source laws and costs are outside this
module.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

variable {I : Type*} [DecidableEq I]

private theorem endpoint_polynomial_primitive
    (s : Finset I) (w : I → ℤ) (e : I) (c : ℤ) (he : e ∈ s) :
    (endpointPolynomial s w e c).IsPrimitive := by
  intro a ha
  have hv : a ∣ (endpointPolynomial s w e c).eval (w e) := by
    simpa only [eval_C] using Polynomial.eval_dvd (x := w e) ha
  rw [(endpoint_source_values s w e c).1 e he] at hv
  exact isUnit_of_dvd_one hv

private theorem endpoint_reverse_primitive (p : ℤ[X]) (hp : p.IsPrimitive) :
    p.reverse.IsPrimitive := by
  intro a ha
  apply hp a
  apply (C_dvd_iff_dvd_coeff a p).mpr
  intro i
  have hh := (C_dvd_iff_dvd_coeff a p.reverse).mp ha (revAt p.natDegree i)
  simpa only [coeff_reverse, revAt_invol] using hh

private theorem endpoint_unit_of_reverse_unit (p : ℤ[X])
    (hp0 : p.coeff 0 ≠ 0) (hu : IsUnit p.reverse) : IsUnit p := by
  have htd : p.natTrailingDegree = 0 :=
    natTrailingDegree_eq_zero.mpr (Or.inr hp0)
  have hd := natDegree_eq_zero_of_isUnit hu
  rw [reverse_natDegree, htd, Nat.sub_zero] at hd
  have hpC := eq_C_of_natDegree_eq_zero hd
  rw [hpC, reverse_C] at hu
  rwa [hpC]

private theorem endpoint_irreducible_of_reverse (p : ℤ[X])
    (hp0 : p.coeff 0 ≠ 0) (hp : Irreducible p.reverse) : Irreducible p := by
  constructor
  · intro hu
    have hpC := eq_C_of_natDegree_eq_zero (natDegree_eq_zero_of_isUnit hu)
    apply hp.not_isUnit
    rw [hpC, reverse_C]
    rwa [hpC] at hu
  · intro a b hab
    have hzero : a.coeff 0 * b.coeff 0 ≠ 0 := by
      rw [← mul_coeff_zero, ← hab]
      exact hp0
    have hab' : p.reverse = a.reverse * b.reverse := by
      rw [hab, reverse_mul_of_domain]
    rcases hp.2 hab' with ha | hb
    · exact Or.inl (endpoint_unit_of_reverse_unit a (mul_ne_zero_iff.mp hzero).1 ha)
    · exact Or.inr (endpoint_unit_of_reverse_unit b (mul_ne_zero_iff.mp hzero).2 hb)

/-- The actual endpoint polynomial is irreducible over the integers for
every nonempty endpoint choice and every coefficient congruent to two
modulo four, without any distinctness condition on the node values. -/
theorem endpoint_source_irreducible_int
    (s : Finset I) (w : I → ℤ) (e : I) (c : ℤ)
    (he : e ∈ s) (hc : c % 4 = 2) :
    Irreducible (endpointPolynomial s w e c) := by
  let p := endpointPolynomial s w e c
  let n := 2 * s.card - 1
  have hc0 : c ≠ 0 := by intro hz; simp [hz] at hc
  have hdeg : p.natDegree = n := (endpoint_source_degree s w e c he hc0).1
  have hcard : 0 < s.card := Finset.card_pos.mpr ⟨e, he⟩
  have hn : 0 < n := by dsimp [n]; omega
  have hcert := endpoint_source_reciprocal_certificate s w e c he hc
  have hodd : Odd (p.reverse.coeff n) := hcert.2.2.2
  have hcoeff : p.reverse.coeff n ≠ 0 := by
    intro hz
    rw [hz] at hodd
    exact Int.not_odd_zero hodd
  have hrdeg : p.reverse.natDegree = n := by
    apply le_antisymm
    · simpa only [hdeg] using p.reverse_natDegree_le
    · exact le_natDegree_of_ne_zero hcoeff
  have hp0 : p.coeff 0 ≠ 0 := by
    have hh := hcoeff
    rw [coeff_reverse, hdeg, revAt_le le_rfl, Nat.sub_self] at hh
    exact hh
  have htwo : Prime (2 : ℤ) := by
    refine ⟨by decide, by decide, ?_⟩
    intro a b hab
    rcases Int.even_or_odd a with ha | ha
    · exact Or.inl ha.two_dvd
    · rcases Int.even_or_odd b with hb | hb
      · exact Or.inr hb.two_dvd
      · exact False.elim ((Int.not_even_iff_odd.mpr (Int.odd_mul.mpr ⟨ha, hb⟩))
          (even_iff_two_dvd.mpr hab))
  have hirr : Irreducible p.reverse := by
    apply Polynomial.irreducible_of_eisenstein_criterion
      (P := Ideal.span ({2} : Set ℤ)) (Ideal.isPrime_span_singleton_of_prime htwo)
    · rw [Ideal.mem_span_singleton, leadingCoeff, hrdeg]
      intro hd
      exact (Int.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hd)
    · intro j hj
      apply Ideal.mem_span_singleton.mpr
      exact hcert.2.2.1 j (by simpa only [hrdeg] using coe_lt_degree.mp hj)
    · apply natDegree_pos_iff_degree_pos.mp
      simpa only [hrdeg] using hn
    · rw [Ideal.span_singleton_pow, Ideal.mem_span_singleton]
      simpa only [show (2 : ℤ) ^ 2 = 4 by norm_num] using hcert.2.1
    · exact endpoint_reverse_primitive p (endpoint_polynomial_primitive s w e c he)
  exact endpoint_irreducible_of_reverse p hp0 hirr

/-- Official Gauss transfer gives actual irreducibility over the
rationals of the literal endpoint polynomial. -/
theorem endpoint_source_irreducible_rat
    (s : Finset I) (w : I → ℤ) (e : I) (c : ℤ)
    (he : e ∈ s) (hc : c % 4 = 2) :
    Irreducible ((endpointPolynomial s w e c).map (Int.castRingHom ℚ)) := by
  exact (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast
    (endpoint_polynomial_primitive s w e c he)).mp
    (endpoint_source_irreducible_int s w e c he hc)

#print axioms endpoint_source_irreducible_int
#print axioms endpoint_source_irreducible_rat

end SemiprimeDiscussion
