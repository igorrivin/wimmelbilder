import Wimmelbilder.MixedQuadraticNorm
import Mathlib.Algebra.Polynomial.Eval.Coeff

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

section
variable {R : Type*} [CommRing R]

/-- The literal anchor specified by its constant-first coefficient list. -/
noncomputable def quadraticAnchorPolynomial : List R → R[X]
  | [] => 0
  | a :: as => C a + X * quadraticAnchorPolynomial as

noncomputable def quadraticCompilerModulus (b c : R) : R[X] :=
  X ^ 2 + C b * X + C c

/-- Horner reduction modulo X^2+bX+c, ordered as (constant, linear). -/
def quadraticHornerState (b c : R) : List R → R × R
  | [] => (0, 0)
  | a :: as =>
      let p := quadraticHornerState b c as
      (a - c * p.2, p.1 - b * p.2)

/-- The actual quotient is propagated together with the two-coordinate state. -/
noncomputable def quadraticHornerQuotient (b c : R) : List R → R[X]
  | [] => 0
  | _a :: as => X * quadraticHornerQuotient b c as + C (quadraticHornerState b c as).2

def quadraticCompiledNorm (b c : R) (as : List R) : R :=
  mixedPairNorm b c (quadraticHornerState b c as)

/-- Empty input and a literal constant have the actual initialized state. -/
theorem quadratic_horner_initial (b c a : R) :
    quadraticHornerState b c [] = (0, 0) ∧
    quadraticHornerState b c [a] = (a, 0) ∧
    quadraticHornerQuotient b c [a] = 0 ∧
    quadraticCompiledNorm b c [a] = a ^ 2 := by
  simp [quadraticHornerState, quadraticHornerQuotient,
    quadraticCompiledNorm, mixedPairNorm]

/-- The compiler constructs an exact polynomial quotient and remainder;
neither divisibility nor a remainder identity is supplied as an input. -/
theorem quadratic_horner_reduction (b c : R) (as : List R) :
    quadraticAnchorPolynomial as =
      quadraticHornerQuotient b c as * quadraticCompilerModulus b c +
        C (quadraticHornerState b c as).2 * X + C (quadraticHornerState b c as).1 := by
  induction as with
  | nil => simp [quadraticAnchorPolynomial, quadraticHornerState, quadraticHornerQuotient]
  | cons a as ih =>
    simp only [quadraticAnchorPolynomial, quadraticHornerQuotient, quadraticHornerState]
    rw [ih]
    simp only [quadraticCompilerModulus, map_sub, map_mul]
    ring

/-- Evaluation at any actual quadratic root agrees with the compiled state,
including over a ring with zero divisors. -/
theorem quadratic_horner_eval (b c z : R) (as : List R)
    (hz : z ^ 2 + b * z + c = 0) :
    (quadraticAnchorPolynomial as).eval z =
      mixedPairEval (quadraticHornerState b c as) z := by
  have he := congrArg (fun p : R[X] => p.eval z) (quadratic_horner_reduction b c as)
  simp only [quadraticCompilerModulus, eval_add, eval_mul, eval_pow, eval_X, eval_C] at he
  rw [hz, mul_zero, zero_add] at he
  simpa only [mixedPairEval, add_comm] using he

/-- The actual Horner update has this smaller norm recurrence. It exposes
the cancellation hidden in the square of the two-coordinate remainder. -/
theorem quadratic_horner_norm_step (b c a : R) (as : List R) :
    quadraticCompiledNorm b c (a :: as) =
      a ^ 2 + a * (-b * (quadraticHornerState b c as).1 +
        (b ^ 2 - 2 * c) * (quadraticHornerState b c as).2) +
        c * quadraticCompiledNorm b c as := by
  simp only [quadraticCompiledNorm, quadraticHornerState, mixedPairNorm]
  ring

/-- At the two roots of the literal quadratic, the compiled scalar is the
product of actual anchor values. The roots and their multiplicities are
retained; no resultant or norm conclusion is assumed. -/
theorem quadratic_compiler_root_product (b c r s : R) (as : List R)
    (hs : r + s = -b) (hp : r * s = c) :
    (quadraticAnchorPolynomial as).eval r * (quadraticAnchorPolynomial as).eval s =
      quadraticCompiledNorm b c as := by
  have hr : r ^ 2 + b * r + c = 0 := by
    calc
      _ = r * (r + s + b) + (c - r * s) := by ring
      _ = 0 := by rw [hs, hp]; ring
  have ht : s ^ 2 + b * s + c = 0 := by
    calc
      _ = s * (r + s + b) + (c - r * s) := by ring
      _ = 0 := by rw [hs, hp]; ring
  rw [quadratic_horner_eval b c r as hr, quadratic_horner_eval b c s as ht]
  exact mixed_pair_root_product b c r s _ hs hp

/-- The conjugate remainder multiplies to the computed norm up to an
explicit multiple of the quadratic modulus. -/
theorem quadratic_compiler_conjugate_identity (b c e : R) (as : List R) :
    let u := (quadraticHornerState b c as).2
    let v := (quadraticHornerState b c as).1
    let s := C (e * (v - b * u)) - C (e * u) * X
    quadraticAnchorPolynomial as * s + quadraticCompilerModulus b c *
      (C (e * u ^ 2) - quadraticHornerQuotient b c as * s) =
        C (e * quadraticCompiledNorm b c as) := by
  dsimp only
  rw [quadratic_horner_reduction b c as]
  simp only [quadraticCompilerModulus, quadraticCompiledNorm, mixedPairNorm,
    map_sub, map_mul, map_add, map_pow]
  ring

/-- A verified unit value of the literal compiled norm yields explicit
polynomial Bezout coefficients; no coprimality oracle is supplied. -/
theorem quadratic_compiler_unit_certificate (b c e : R) (as : List R)
    (he : e * quadraticCompiledNorm b c as = 1) :
    ∃ s t : R[X], quadraticAnchorPolynomial as * s +
      quadraticCompilerModulus b c * t = 1 := by
  let u := (quadraticHornerState b c as).2
  let v := (quadraticHornerState b c as).1
  let s := C (e * (v - b * u)) - C (e * u) * X
  refine ⟨s, C (e * u ^ 2) - quadraticHornerQuotient b c as * s, ?_⟩
  have hc := quadratic_compiler_conjugate_identity b c e as
  simpa only [he, map_one] using hc

end

#print axioms quadratic_horner_initial
#print axioms quadratic_horner_reduction
#print axioms quadratic_horner_eval
#print axioms quadratic_horner_norm_step
#print axioms quadratic_compiler_root_product
#print axioms quadratic_compiler_conjugate_identity
#print axioms quadratic_compiler_unit_certificate

end SemiprimeDiscussion
