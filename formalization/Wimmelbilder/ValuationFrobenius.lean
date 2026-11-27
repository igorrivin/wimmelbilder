import Wimmelbilder.DirectAdder
import Mathlib.Data.Int.Basic

namespace SemiprimeDiscussion

/-! Integer certificates for precision-reduced content division and the
    divided Boolean Frobenius defect. These are pointwise identities and
    divisibility statements. Polynomial support construction, degree/bit
    bounds and a mixed-precision inference algorithm are not formalized. -/

/-- Cancel a supplied power-of-two coefficient content, reducing the
    modulus by exactly the same exponent. -/
theorem valuation_content_division (a k : Nat) (q h : ℤ)
    (content : q = (2 : ℤ)^a * h)
    (vanishes : (2 : ℤ)^(a+k) ∣ q) :
    (2 : ℤ)^k ∣ h := by
  obtain ⟨t, ht⟩ := vanishes
  have heq : (2 : ℤ)^a * h = (2 : ℤ)^a * ((2 : ℤ)^k * t) := by
    calc
      (2 : ℤ)^a * h = q := content.symm
      _ = (2 : ℤ)^(a+k) * t := ht
      _ = (2 : ℤ)^a * ((2 : ℤ)^k * t) := by rw [pow_add]; ring
  exact ⟨t, mul_left_cancel₀ (pow_ne_zero a (by decide : (2 : ℤ) ≠ 0)) heq⟩

/-- An exact divided-defect certificate loses one bit of precision.
    No cancellation of a nonunit inside a residue ring is asserted. -/
theorem valuation_frobenius_sound (k : Nat) (q h : ℤ)
    (certificate : 2*h = q*(q-1))
    (vanishes : (2 : ℤ)^(k+1) ∣ q) :
    (2 : ℤ)^k ∣ h := by
  obtain ⟨t, ht⟩ := vanishes
  have heq : (2 : ℤ)*h = 2*((2 : ℤ)^k * (t*(q-1))) := by
    calc
      (2 : ℤ)*h = q*(q-1) := certificate
      _ = ((2 : ℤ)^(k+1)*t)*(q-1) := by rw [← ht]
      _ = 2*((2 : ℤ)^k * (t*(q-1))) := by rw [pow_succ]; ring
  exact ⟨t*(q-1), mul_left_cancel₀ (by decide : (2 : ℤ) ≠ 0) heq⟩

/-- An odd integer factor cannot supply a missing power of two.
    The proof uses explicit divisibility witnesses, without a valuation API. -/
theorem valuation_odd_factor_cancel (k : Nat) (t z : ℤ)
    (divides : (2 : ℤ)^k ∣ t*(2*z-1)) : (2 : ℤ)^k ∣ t := by
  induction k generalizing t with
  | zero => simp
  | succ k ih =>
    have htwo : (2 : ℤ) ∣ (2 : ℤ)^(k+1) := by
      refine ⟨(2 : ℤ)^k, ?_⟩
      rw [pow_succ]
      ring
    obtain ⟨c, hc⟩ := dvd_trans htwo divides
    let u : ℤ := t*z-c
    have ht : t=2*u := by
      calc
        t = 2*(t*z)-t*(2*z-1) := by ring
        _ = 2*(t*z)-2*c := by rw [hc]
        _ = 2*u := by dsimp [u]; ring
    have hsmall : (2 : ℤ)^k ∣ u*(2*z-1) :=
      valuation_content_division 1 k (t*(2*z-1)) (u*(2*z-1))
        (by rw [ht]; simp only [pow_one]; ring)
        (by simpa only [Nat.add_comm 1 k] using divides)
    obtain ⟨w, hw⟩ := ih u hsmall
    refine ⟨w, ?_⟩
    calc
      t = 2*u := ht
      _ = 2*((2 : ℤ)^k*w) := by rw [hw]
      _ = (2 : ℤ)^(k+1)*w := by rw [pow_succ]; ring

/-- Exact recursive precision preservation: the original congruence is
    equivalent to its parity bit and the lower-precision divided defect. -/
theorem valuation_frobenius_iff (k : Nat) (q h : ℤ)
    (certificate : 2*h=q*(q-1)) :
    (2 : ℤ)^(k+1) ∣ q ↔ (2 : ℤ) ∣ q ∧ (2 : ℤ)^k ∣ h := by
  constructor
  · intro hq
    have htwo : (2 : ℤ) ∣ (2 : ℤ)^(k+1) := by
      refine ⟨(2 : ℤ)^k, ?_⟩
      rw [pow_succ]
      ring
    exact ⟨dvd_trans htwo hq, valuation_frobenius_sound k q h certificate hq⟩
  · rintro ⟨⟨t, ht⟩, hh⟩
    have hform : h=t*(q-1) := by
      apply mul_left_cancel₀ (by decide : (2 : ℤ) ≠ 0)
      calc
        (2 : ℤ)*h = q*(q-1) := certificate
        _ = 2*(t*(q-1)) := by rw [ht]; ring
    have htdiv : (2 : ℤ)^k ∣ t := by
      apply valuation_odd_factor_cancel k t t
      simpa only [hform, ht] using hh
    obtain ⟨w, hw⟩ := htdiv
    refine ⟨w, ?_⟩
    calc
      q = 2*t := ht
      _ = 2*((2 : ℤ)^k*w) := by rw [hw]
      _ = (2 : ℤ)^(k+1)*w := by rw [pow_succ]; ring

/-- Changing a representative by 2^(k+1) changes its divided defect
    by a multiple of 2^k. Thus the reduced-precision value is well-defined. -/
theorem valuation_frobenius_lift_independent (k : Nat) (q q' h h' : ℤ)
    (certificate : 2*h = q*(q-1))
    (certificate' : 2*h' = q'*(q'-1))
    (same_residue : (2 : ℤ)^(k+1) ∣ q'-q) :
    (2 : ℤ)^k ∣ h'-h := by
  obtain ⟨t, ht⟩ := same_residue
  have heq : (2 : ℤ)*(h'-h) = 2*((2 : ℤ)^k*(t*(q'+q-1))) := by
    calc
      (2 : ℤ)*(h'-h) = 2*h'-2*h := by ring
      _ = q'*(q'-1)-q*(q-1) := by rw [certificate, certificate']
      _ = (q'-q)*(q'+q-1) := by ring
      _ = ((2 : ℤ)^(k+1)*t)*(q'+q-1) := by rw [ht]
      _ = 2*((2 : ℤ)^k*(t*(q'+q-1))) := by rw [pow_succ]; ring
  exact ⟨t*(q'+q-1), mul_left_cancel₀ (by decide : (2 : ℤ) ≠ 0) heq⟩

/-- The addition recurrence constructs divided-defect certificates
    without dividing polynomial coefficients by an unchecked value. -/
theorem valuation_frobenius_add (a b ha hb : ℤ)
    (left : 2*ha = a*(a-1)) (right : 2*hb = b*(b-1)) :
    2*(ha+hb+a*b) = (a+b)*(a+b-1) := by
  calc
    2*(ha+hb+a*b) = 2*ha+2*hb+2*a*b := by ring
    _ = a*(a-1)+b*(b-1)+2*a*b := by rw [left, right]
    _ = (a+b)*(a+b-1) := by ring

/-- A Boolean monomial value is idempotent. Scaling its coefficient
    certificate gives the corresponding term certificate. -/
theorem valuation_frobenius_boolean_term (a h m : ℤ)
    (coefficient : 2*h = a*(a-1)) (boolean : m^2=m) :
    2*(h*m) = (a*m)*(a*m-1) := by
  calc
    2*(h*m) = (2*h)*m := by ring
    _ = a*(a-1)*m := by rw [coefficient]
    _ = a^2*m-a*m := by ring
    _ = a^2*m^2-a*m := by rw [boolean]
    _ = (a*m)*(a*m-1) := by ring

/-- The ordinary integer error of a Boolean full-adder gate. -/
def valuationAdderError (a b c s t : Bool) : ℤ :=
  (a.toNat : ℤ)+(b.toNat : ℤ)+(c.toNat : ℤ)-(s.toNat : ℤ)-2*(t.toNat : ℤ)

/-- The divided error polynomial reduced modulo two. -/
def valuationAdderDefect (a b c s t : Bool) : ZMod 2 :=
  adderBit s + adderBit t + adderBit a*adderBit b +
    adderBit a*adderBit c + adderBit b*adderBit c +
    adderBit s*(adderBit a+adderBit b+adderBit c)

/-- The explicit quadratic defect is the exact divided integer error
    modulo two, including negative integer errors. -/
theorem valuation_full_adder_defect (a b c s t : Bool) :
    (((valuationAdderError a b c s t * (valuationAdderError a b c s t-1))/2 : ℤ)
      : ZMod 2) = valuationAdderDefect a b c s t := by
  exact (by decide : ∀ a b c s t : Bool,
    (((valuationAdderError a b c s t * (valuationAdderError a b c s t-1))/2 : ℤ)
      : ZMod 2) = valuationAdderDefect a b c s t) a b c s t

/-- The parity row together with the divided defect is exactly the
    direct quadratic full-adder presentation. -/
theorem valuation_full_adder_equations (a b c s t : Bool) :
    (adderBit s+adderBit a+adderBit b+adderBit c=0 ∧
      valuationAdderDefect a b c s t=0) ↔
    directFullAdderEquations a b c s t := by
  exact (by decide : ∀ a b c s t : Bool,
    (adderBit s+adderBit a+adderBit b+adderBit c=0 ∧
      valuationAdderDefect a b c s t=0) ↔
    directFullAdderEquations a b c s t) a b c s t

#print axioms valuation_content_division
#print axioms valuation_frobenius_sound
#print axioms valuation_odd_factor_cancel
#print axioms valuation_frobenius_iff
#print axioms valuation_frobenius_lift_independent
#print axioms valuation_frobenius_add
#print axioms valuation_frobenius_boolean_term
#print axioms valuation_full_adder_defect
#print axioms valuation_full_adder_equations

end SemiprimeDiscussion
