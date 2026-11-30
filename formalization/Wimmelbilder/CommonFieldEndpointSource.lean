import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Reverse
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
Finite certificates for the endpoint common-field polynomial. The actual
product yields its node values, degree, leading coefficient, reciprocal
Eisenstein coefficient conditions, and calibrated derivative. CRT
acquisition, irreducibility, the one-real signature, number-field unit
interpretation, cost and private-source laws remain ordinary. In the
source application there are m-1 unit ratios in degree 2m-1, so these
certificates do not assert a nonzero square kernel.
-/

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

variable {I : Type*} [DecidableEq I]

section Ring
variable {R : Type*} [CommRing R]

noncomputable def endpointTail (s : Finset I) (w : I → R) (e : I) : R[X] :=
  ∏ i ∈ s.erase e, (X - C (w i))

noncomputable def endpointKernel (s : Finset I) (w : I → R) (e : I) : R[X] :=
  (X - C (w e)) * endpointTail s w e ^ 2

noncomputable def endpointPolynomial (s : Finset I) (w : I → R)
    (e : I) (c : R) : R[X] :=
  1 + C c * endpointKernel s w e

private theorem endpoint_tail_eval_sq (s : Finset I) (w : I → R) (e : I) :
    (endpointTail s w e).eval 0 ^ 2 = (∏ i ∈ s.erase e, w i) ^ 2 := by
  simp only [endpointTail, eval_prod, eval_sub, eval_X, eval_C, zero_sub]
  rw [← Finset.prod_pow, ← Finset.prod_pow]
  apply Finset.prod_congr rfl
  intro i hi
  ring

/-- Literal node values and the actual constant-term calibration formula. -/
theorem endpoint_source_values (s : Finset I) (w : I → R) (e : I) (c : R) :
    (∀ i ∈ s, (endpointPolynomial s w e c).eval (w i) = 1) ∧
      (endpointPolynomial s w e c).eval 0 =
        1 - c * w e * (∏ i ∈ s.erase e, w i) ^ 2 := by
  constructor
  · intro i hi
    by_cases hie : i = e
    · subst i
      simp [endpointPolynomial, endpointKernel]
    · have hm : i ∈ s.erase e := Finset.mem_erase.mpr ⟨hie, hi⟩
      have hz : (endpointTail s w e).eval (w i) = 0 := by
        simp only [endpointTail, eval_prod, eval_sub, eval_X, eval_C]
        exact Finset.prod_eq_zero hm (sub_self _)
      simp [endpointPolynomial, endpointKernel, hz]
  · simp only [endpointPolynomial, endpointKernel, eval_add, eval_one, eval_mul,
      eval_C, eval_sub, eval_X, eval_pow, zero_sub, endpoint_tail_eval_sq]
    ring

private theorem endpoint_product_derivative_zero
    (s : Finset I) (w u : I → R) (hu : ∀ i ∈ s, w i * u i = 1) :
    (∏ i ∈ s, (X - C (w i))).derivative.eval 0 =
      -(∏ i ∈ s, (X - C (w i))).eval 0 * (∑ i ∈ s, u i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have hui := hu i (Finset.mem_insert_self _ _)
    have hus : ∀ j ∈ s, w j * u j = 1 := fun j hj => hu j (Finset.mem_insert_of_mem hj)
    rw [Finset.prod_insert hi, Finset.sum_insert hi]
    simp only [derivative_mul, derivative_X_sub_C, eval_add, eval_mul,
      eval_sub, eval_X, eval_C, zero_sub, one_mul]
    rw [ih hus]
    linear_combination -(∏ j ∈ s, (X - C (w j))).eval 0 * hui

/-- Actual differentiation of the product derives both the modular root
and its inverse-sum derivative from acquired inverse/calibration data. -/
theorem endpoint_source_calibrated_derivative
    (s : Finset I) (w u : I → R) (e : I) (c : R) (he : e ∈ s)
    (hu : ∀ i ∈ s, w i * u i = 1)
    (hc : c * w e * (∏ i ∈ s.erase e, w i) ^ 2 = 1) :
    (endpointPolynomial s w e c).eval 0 = 0 ∧
      (endpointPolynomial s w e c).derivative.eval 0 =
        2 * (∑ i ∈ s, u i) - u e := by
  have hf : (endpointPolynomial s w e c).eval 0 = 0 := by
    rw [(endpoint_source_values s w e c).2, hc, sub_self]
  have ht : (endpointTail s w e).derivative.eval 0 =
      -(endpointTail s w e).eval 0 * (∑ i ∈ s.erase e, u i) :=
    endpoint_product_derivative_zero (s.erase e) w u
      (fun i hi => hu i (Finset.mem_of_mem_erase hi))
  have hlog : (endpointKernel s w e).derivative.eval 0 =
      -(endpointKernel s w e).eval 0 *
        (u e + 2 * ∑ i ∈ s.erase e, u i) := by
    simp only [endpointKernel, derivative_mul, derivative_X_sub_C, derivative_pow,
      eval_add, eval_mul, eval_sub, eval_X, eval_C, eval_pow,
      zero_sub, one_mul]
    norm_num only
    rw [ht]
    linear_combination -(endpointTail s w e).eval 0 ^ 2 * hu e he
  have hcf : c * (endpointKernel s w e).eval 0 = -1 := by
    have hh := hf
    simp only [endpointPolynomial, eval_add, eval_one, eval_mul, eval_C] at hh
    linear_combination hh
  have hsum : (∑ i ∈ s.erase e, u i) + u e = ∑ i ∈ s, u i :=
    Finset.sum_erase_add s u he
  refine ⟨hf, ?_⟩
  simp only [endpointPolynomial, derivative_add, derivative_one, derivative_C_mul,
    eval_mul, eval_C, zero_add]
  rw [hlog]
  calc
    c * (-(endpointKernel s w e).eval 0 *
        (u e + 2 * ∑ i ∈ s.erase e, u i)) =
        -(c * (endpointKernel s w e).eval 0) *
          (u e + 2 * ∑ i ∈ s.erase e, u i) := by ring
    _ = u e + 2 * ∑ i ∈ s.erase e, u i := by rw [hcf]; ring
    _ = 2 * (∑ i ∈ s, u i) - u e := by rw [← hsum]; ring

/-- The two actual endpoint derivatives cannot both vanish when their
node images differ. Over Z/NZ this excludes two full-N derivative failures;
proper-gcd exits and selecting a unit derivative are ordinary operations. -/
theorem endpoint_source_derivative_separation
    (s : Finset I) (w u : I → R) (e f : I) (c d : R)
    (he : e ∈ s) (hf : f ∈ s) (hu : ∀ i ∈ s, w i * u i = 1)
    (hc : c * w e * (∏ i ∈ s.erase e, w i) ^ 2 = 1)
    (hd : d * w f * (∏ i ∈ s.erase f, w i) ^ 2 = 1) :
    w e * w f * ((endpointPolynomial s w e c).derivative.eval 0 -
        (endpointPolynomial s w f d).derivative.eval 0) = w e - w f ∧
      (w e ≠ w f →
        (endpointPolynomial s w e c).derivative.eval 0 ≠ 0 ∨
        (endpointPolynomial s w f d).derivative.eval 0 ≠ 0) := by
  have heq := (endpoint_source_calibrated_derivative s w u e c he hu hc).2
  have hfq := (endpoint_source_calibrated_derivative s w u f d hf hu hd).2
  have hid : w e * w f * ((endpointPolynomial s w e c).derivative.eval 0 -
      (endpointPolynomial s w f d).derivative.eval 0) = w e - w f := by
    rw [heq, hfq]
    linear_combination w e * hu f hf - w f * hu e he
  refine ⟨hid, ?_⟩
  intro hne
  by_cases hz : (endpointPolynomial s w e c).derivative.eval 0 = 0
  · right
    intro hz'
    rw [hz, hz'] at hid
    apply hne
    have hh : w e - w f = 0 := by simpa using hid.symm
    exact sub_eq_zero.mp hh
  · exact Or.inl hz

end Ring

private theorem endpoint_kernel_monic (s : Finset I) (w : I → ℤ) (e : I) :
    (endpointKernel s w e).Monic := by
  have ht : (endpointTail s w e).Monic :=
    monic_prod_of_monic _ _ (fun i hi => monic_X_sub_C (w i))
  exact (monic_X_sub_C (w e)).mul (ht.pow 2)

private theorem endpoint_kernel_degree (s : Finset I) (w : I → ℤ) (e : I) :
    (endpointKernel s w e).natDegree = 1 + 2 * (s.erase e).card := by
  have ht : (endpointTail s w e).Monic :=
    monic_prod_of_monic _ _ (fun i hi => monic_X_sub_C (w i))
  have htd : (endpointTail s w e).natDegree = (s.erase e).card := by
    dsimp [endpointTail]
    rw [natDegree_prod_of_monic (s.erase e) (fun i => X - C (w i))
      (fun i hi => monic_X_sub_C (w i))]
    simp only [natDegree_X_sub_C]
    simp
  rw [endpointKernel, (monic_X_sub_C (w e)).natDegree_mul (ht.pow 2),
    natDegree_X_sub_C, ht.natDegree_pow, htd]

/-- Exact degree 2m-1 and the actual leading coefficient, including all
endpoints and without requiring distinctness of the supplied node values. -/
theorem endpoint_source_degree (s : Finset I) (w : I → ℤ) (e : I)
    (c : ℤ) (he : e ∈ s) (hc : c ≠ 0) :
    (endpointPolynomial s w e c).natDegree = 2 * s.card - 1 ∧
      (endpointPolynomial s w e c).leadingCoeff = c := by
  have hh := endpoint_kernel_degree s w e
  have hm := endpoint_kernel_monic s w e
  have hd : (C c * endpointKernel s w e).natDegree = 1 + 2 * (s.erase e).card := by
    rw [natDegree_C_mul hc, hh]
  have hlt : (1 : ℤ[X]).natDegree < (C c * endpointKernel s w e).natDegree := by
    simp only [natDegree_one, hd]
    omega
  have hcard : 0 < s.card := Finset.card_pos.mpr ⟨e, he⟩
  constructor
  · rw [endpointPolynomial, natDegree_add_eq_right_of_natDegree_lt hlt, hd,
      Finset.card_erase_of_mem he]
    omega
  · rw [endpointPolynomial, leadingCoeff_add_of_degree_lt (degree_lt_degree hlt),
      hm.leadingCoeff_C_mul]

/-- These are the actual reciprocal-polynomial coefficient conditions
for Eisenstein at 2. Irreducibility is not taken as a premise or claimed
as formalized here; the reciprocal itself, not a supplied substitute, occurs. -/
theorem endpoint_source_reciprocal_certificate
    (s : Finset I) (w : I → ℤ) (e : I) (c : ℤ)
    (he : e ∈ s) (hc : c % 4 = 2) :
    (endpointPolynomial s w e c).reverse.coeff 0 = c ∧
      ¬(4 : ℤ) ∣ (endpointPolynomial s w e c).reverse.coeff 0 ∧
      (∀ j < 2 * s.card - 1,
        (2 : ℤ) ∣ (endpointPolynomial s w e c).reverse.coeff j) ∧
      Odd ((endpointPolynomial s w e c).reverse.coeff (2 * s.card - 1)) := by
  have hc0 : c ≠ 0 := by intro hz; simp [hz] at hc
  have hdeg := (endpoint_source_degree s w e c he hc0).1
  have hlead := (endpoint_source_degree s w e c he hc0).2
  have hzero : (endpointPolynomial s w e c).reverse.coeff 0 = c := by
    rw [coeff_zero_reverse, hlead]
  have hrem := Int.emod_add_mul_ediv c 4
  have heven : (2 : ℤ) ∣ c := ⟨1 + 2 * (c / 4), by omega⟩
  have hn4 : ¬(4 : ℤ) ∣ c := by
    intro hh
    have hz := Int.emod_eq_zero_of_dvd hh
    omega
  refine ⟨hzero, by simpa only [hzero] using hn4, ?_, ?_⟩
  · intro j hj
    rw [coeff_reverse, hdeg, revAt_le (Nat.le_of_lt hj)]
    have hne : 2 * s.card - 1 - j ≠ 0 := by omega
    have hh : (endpointPolynomial s w e c).coeff (2 * s.card - 1 - j) =
        c * (endpointKernel s w e).coeff (2 * s.card - 1 - j) := by
      simp [endpointPolynomial, coeff_one, hne]
    rw [hh]
    exact heven.mul_right _
  · rw [coeff_reverse, hdeg, revAt_le le_rfl, Nat.sub_self]
    simp only [endpointPolynomial, coeff_add, coeff_one_zero, coeff_C_mul]
    obtain ⟨k, hk⟩ := heven
    refine ⟨k * (endpointKernel s w e).coeff 0, ?_⟩
    rw [hk]
    ring

#print axioms endpoint_source_values
#print axioms endpoint_source_calibrated_derivative
#print axioms endpoint_source_derivative_separation
#print axioms endpoint_source_degree
#print axioms endpoint_source_reciprocal_certificate

end SemiprimeDiscussion
