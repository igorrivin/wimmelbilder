import Wimmelbilder.ReferencePowerGate
import Mathlib.GroupTheory.OrderOfElement

namespace SemiprimeDiscussion

open Polynomial
open scoped BigOperators
set_option autoImplicit false

/-! Arithmetic soundness of the acquired local square filter. The
polynomial divisibility and the denominator inverse are actual certificates.
Finite-field acquisition, character bits, probability and costs are ordinary. -/

/-- A polynomial square certificate descends through the supplied literal
inverse even when its original root is not in the power order. -/
theorem local_square_denominator_reduction {R E : Type*}
    [CommRing R] [CommRing E] (F T D V : R[X])
    (psi : R[X] →+* E) (v : E)
    (hdiv : F ∣ T ^ 2 - D ^ 2 * V) (hF : psi F = 0)
    (hinv : psi D * v = 1) :
    psi V = (psi T * v) ^ 2 := by
  obtain ⟨Q, hQ⟩ := hdiv
  have hzero : (psi T) ^ 2 - (psi D) ^ 2 * psi V = 0 := by
    calc
      _ = psi (T ^ 2 - D ^ 2 * V) := by simp only [map_sub, map_mul, map_pow]
      _ = psi (F * Q) := congrArg psi hQ
      _ = 0 := by rw [map_mul, hF, zero_mul]
  calc
    psi V = psi V * (psi D * v) ^ 2 := by rw [hinv]; ring
    _ = (psi T * v) ^ 2 - v ^ 2 *
        ((psi T) ^ 2 - (psi D) ^ 2 * psi V) := by ring
    _ = (psi T * v) ^ 2 := by rw [hzero]; ring

/-- The exact powering map used by the residue-field character. -/
def localPowerCharacter {G : Type*} [CommGroup G] (e : ℕ) : G →* G where
  toFun x := x ^ e
  map_one' := one_pow e
  map_mul' x y := mul_pow x y e

/-- Cardinality 2e makes the literal power character kill squares and
take values of square one. No cyclicity or character-kernel premise is used. -/
theorem local_power_character_squares {G : Type*} [CommGroup G] [Fintype G]
    (e : ℕ) (hcard : Fintype.card G = 2 * e) (x : G) :
    localPowerCharacter e (x ^ 2) = 1 ∧
      (localPowerCharacter e x) ^ 2 = 1 := by
  constructor
  · change (x ^ 2) ^ e = 1
    rw [← pow_mul, ← hcard]
    exact pow_card_eq_one
  · change (x ^ e) ^ 2 = 1
    rw [← pow_mul, Nat.mul_comm e 2, ← hcard]
    exact pow_card_eq_one

/-- The actual selected product of residue units has character one when
its polynomial certificate descends. The residue square root is constructed
as a unit from its nonzero square, rather than supplied as a unit premise. -/
theorem local_square_character_selected_product {I R E : Type*}
    [CommRing R] [Field E] [Fintype Eˣ]
    (indices : Finset I) (a : I → Eˣ) (bits : I → Bool)
    (e : ℕ) (hcard : Fintype.card Eˣ = 2 * e)
    (F T D V : R[X]) (psi : R[X] →+* E) (v : E)
    (hdiv : F ∣ T ^ 2 - D ^ 2 * V) (hF : psi F = 0)
    (hinv : psi D * v = 1)
    (hV : psi V = ((∏ i ∈ indices, if bits i then a i else 1 : Eˣ) : E)) :
    (∏ i ∈ indices, if bits i then localPowerCharacter e (a i) else 1) = 1 := by
  let selected : Eˣ := ∏ i ∈ indices, if bits i then a i else 1
  have hsquare : (selected : E) = (psi T * v) ^ 2 :=
    hV.symm.trans (local_square_denominator_reduction F T D V psi v hdiv hF hinv)
  have hroot : psi T * v ≠ 0 := by
    intro hz
    have hselected : (selected : E) = 0 := by
      calc
        (selected : E) = (psi T * v) ^ 2 := hsquare
        _ = 0 := by rw [hz, zero_pow (by decide)]
    exact Units.ne_zero selected hselected
  let root : Eˣ := Units.mk0 (psi T * v) hroot
  have hroot_sq : root ^ 2 = selected := by
    apply Units.ext
    change (psi T * v) ^ 2 = (selected : E)
    exact hsquare.symm
  have hchar : localPowerCharacter e selected = 1 := by
    rw [← hroot_sq]
    exact (local_power_character_squares e hcard root).1
  simpa only [selected, map_prod, apply_ite, map_one] using hchar

/-- The two actual normalized numerators give the same character as the
pair of units: the removed fourth power is a square, with no field search. -/
theorem local_square_character_pair_numerator {G : Type*}
    [CommGroup G] [Fintype G] (e : ℕ)
    (hcard : Fintype.card G = 2 * e) (l u v q q' : G)
    (hu : l ^ 2 * u = q) (hv : l ^ 2 * v = q') :
    localPowerCharacter e (u * v) = localPowerCharacter e (q * q') := by
  have hl := (local_power_character_squares e hcard l).1
  rw [← hu, ← hv]
  simp only [map_mul, hl, one_mul]

#print axioms local_square_denominator_reduction
#print axioms local_power_character_squares
#print axioms local_square_character_selected_product
#print axioms local_square_character_pair_numerator

end SemiprimeDiscussion
