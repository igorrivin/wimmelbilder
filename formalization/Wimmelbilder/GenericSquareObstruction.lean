import Wimmelbilder.GridPolynomialCover
import Mathlib.Algebra.Prime.Defs

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

/-! A prime polynomial occurring once cannot be hidden by squaring an
arbitrary rational-function denominator. The actual division and degree
descent are proved here; generic-field identification stays ordinary. -/

/-- One step of the literal prime-division descent. Both coordinates
acquire a factor p, and the same equation remains after cancellation. -/
theorem generic_prime_square_descent {R : Type*} [CommRing R] [IsDomain R]
    (p Q u v : R) (hp : Prime p) (hQ : ¬p ∣ Q)
    (heq : u ^ 2 = p * Q * v ^ 2) :
    ∃ u' v' : R, u = p * u' ∧ v = p * v' ∧
      u' ^ 2 = p * Q * v' ^ 2 := by
  have hpu : p ∣ u := hp.dvd_of_dvd_pow (show p ∣ u ^ 2 from
    ⟨Q * v ^ 2, by rw [heq]; ring⟩)
  obtain ⟨u', hu⟩ := hpu
  have hcancel : p * u' ^ 2 = Q * v ^ 2 := by
    apply mul_left_cancel₀ hp.ne_zero
    calc
      p * (p * u' ^ 2) = (p * u') ^ 2 := by ring
      _ = p * Q * v ^ 2 := by rw [← hu]; exact heq
      _ = p * (Q * v ^ 2) := by ring
  have hpv : p ∣ v := hp.dvd_of_dvd_pow
    ((hp.dvd_or_dvd (show p ∣ Q * v ^ 2 from ⟨u' ^ 2, hcancel.symm⟩)).resolve_left hQ)
  obtain ⟨v', hv⟩ := hpv
  refine ⟨u', v', hu, hv, ?_⟩
  apply mul_left_cancel₀ hp.ne_zero
  calc
    p * u' ^ 2 = Q * v ^ 2 := hcancel
    _ = p * (p * Q * v' ^ 2) := by rw [hv]; ring

/-- A nonconstant prime occurring once rules out every cleared square
equation with nonzero polynomial denominator, by strict degree descent. -/
theorem generic_polynomial_prime_square_obstruction {K : Type*} [Field K]
    (p Q u v : K[X]) (hp : Prime p) (hdegree : 0 < p.natDegree)
    (hQ : ¬p ∣ Q) (hv : v ≠ 0) :
    u ^ 2 ≠ p * Q * v ^ 2 := by
  have descent : ∀ n : ℕ, ∀ a b : K[X], b.natDegree = n → b ≠ 0 →
      a ^ 2 = p * Q * b ^ 2 → False := by
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro a b hbdegree hb heq
      obtain ⟨a', b', ha', hb', heq'⟩ := generic_prime_square_descent p Q a b hp hQ heq
      have hb'zero : b' ≠ 0 := by
        intro hz
        exact hb (by rw [hb', hz, mul_zero])
      have hsmaller : b'.natDegree < n := by
        have hd : b.natDegree = p.natDegree + b'.natDegree := by
          rw [hb', Polynomial.natDegree_mul hp.ne_zero hb'zero]
        omega
      exact ih b'.natDegree hsmaller a' b' rfl hb'zero heq'
  intro heq
  exact descent v.natDegree u v rfl hv heq

private theorem generic_prime_not_dvd_product {I R : Type*}
    [CommRing R] [IsDomain R] (p : R) (hp : Prime p)
    (indices : Finset I) (q : I → R) (h : ∀ i ∈ indices, ¬p ∣ q i) :
    ¬p ∣ ∏ i ∈ indices, q i := by
  classical
  induction indices using Finset.induction_on with
  | empty => simpa only [Finset.prod_empty] using hp.not_dvd_one
  | @insert i indices hi ih =>
    rw [Finset.prod_insert hi]
    exact hp.not_dvd_mul (h i (Finset.mem_insert_self _ _))
      (ih (fun j hj => h j (Finset.mem_insert_of_mem hj)))

/-- An actually selected prime factor and nondivisibility of the other
factors suffice for the entire finite product; no squareclass conclusion
or supplied valuation is a premise. -/
theorem generic_selected_product_square_obstruction {I K : Type*}
    [Field K] (indices : Finset I) (q : I → K[X]) (j : I)
    (hj : j ∈ indices) (hp : Prime (q j)) (hdegree : 0 < (q j).natDegree)
    (hother : ∀ i ∈ indices, i ≠ j → ¬q j ∣ q i)
    (u v : K[X]) (hv : v ≠ 0) :
    u ^ 2 ≠ (∏ i ∈ indices, q i) * v ^ 2 := by
  classical
  have hrest : ¬q j ∣ ∏ i ∈ indices.erase j, q i :=
    generic_prime_not_dvd_product (q j) hp (indices.erase j) q
      (fun i hi => hother i (Finset.mem_erase.mp hi).2 (Finset.mem_erase.mp hi).1)
  have hprod : q j * (∏ i ∈ indices.erase j, q i) = ∏ i ∈ indices, q i :=
    Finset.mul_prod_erase indices q hj
  rw [← hprod]
  exact generic_polynomial_prime_square_obstruction (q j)
    (∏ i ∈ indices.erase j, q i) u v hp hdegree hrest hv

/-- Actual fractions in any field embedding of the polynomial ring
cannot turn this selected product, divided by a square, into a square.
The numerator and both nonzero denominators are literal polynomials. -/
theorem generic_selected_fraction_square_obstruction {I K E : Type*}
    [Field K] [Field E] (indices : Finset I) (q : I → K[X]) (j : I)
    (hj : j ∈ indices) (hp : Prime (q j)) (hdegree : 0 < (q j).natDegree)
    (hother : ∀ i ∈ indices, i ≠ j → ¬q j ∣ q i)
    (psi : K[X] →+* E) (hinjective : Function.Injective psi)
    (u v l : K[X]) (hv : v ≠ 0) (hl : l ≠ 0) :
    (psi u / psi v) ^ 2 ≠ psi (∏ i ∈ indices, q i) / (psi l) ^ 2 := by
  have hv' : psi v ≠ 0 := by
    intro hz
    exact hv (hinjective (by simpa only [map_zero] using hz))
  have hl' : psi l ≠ 0 := by
    intro hz
    exact hl (hinjective (by simpa only [map_zero] using hz))
  intro heq
  have hcross : (psi u) ^ 2 * (psi l) ^ 2 =
      psi (∏ i ∈ indices, q i) * (psi v) ^ 2 :=
    (div_eq_div_iff (pow_ne_zero 2 hv') (pow_ne_zero 2 hl')).mp
      (by simpa only [div_pow] using heq)
  have hpoly : (u * l) ^ 2 = (∏ i ∈ indices, q i) * v ^ 2 := by
    apply hinjective
    simp only [map_mul, map_pow]
    calc
      (psi u * psi l) ^ 2 = (psi u) ^ 2 * (psi l) ^ 2 := by ring
      _ = psi (∏ i ∈ indices, q i) * (psi v) ^ 2 := hcross
  exact generic_selected_product_square_obstruction indices q j hj hp hdegree hother
    (u * l) v hv hpoly

#print axioms generic_prime_square_descent
#print axioms generic_polynomial_prime_square_obstruction
#print axioms generic_selected_product_square_obstruction
#print axioms generic_selected_fraction_square_obstruction

end SemiprimeDiscussion
