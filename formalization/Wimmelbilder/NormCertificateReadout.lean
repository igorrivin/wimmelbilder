import Wimmelbilder.ReferencePowerGate

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! A literal polynomial norm certificate supplies a denominator inverse
at a simple residue root when its leading weight and cofactor are units.
No factorization or root-extraction conclusion is an input premise. -/

/-- Squaring an actual Bezout relation acquires an inverse for the
denominator of a square relation, over any commutative ring. -/
theorem norm_bezout_denominator_inverse {R : Type*} [CommRing R]
    (a b q u v : R) (hnorm : a ^ 2 = q * b ^ 2)
    (hbezout : a * u + b * v = 1) :
    b * (q * b * u ^ 2 + 2 * a * u * v + b * v ^ 2) = 1 := by
  calc
    b * (q * b * u ^ 2 + 2 * a * u * v + b * v ^ 2) =
        (q * b ^ 2) * u ^ 2 + 2 * (a * u) * (b * v) + (b * v) ^ 2 := by ring
    _ = (a * u + b * v) ^ 2 := by rw [← hnorm]; ring
    _ = 1 := by rw [hbezout]; ring

/-- Differentiate the actual weighted norm identity and evaluate at
a zero of F; the cofactor derivative disappears by that supplied zero. -/
theorem norm_certificate_derivative {R : Type*} [CommRing R]
    (E O A B H F : R[X]) (x : R)
    (h : E * A ^ 2 - O * B ^ 2 = H * F) (hf : F.eval x = 0) :
    H.eval x * F.derivative.eval x =
      E.derivative.eval x * (A.eval x) ^ 2 +
      2 * E.eval x * A.eval x * A.derivative.eval x -
      O.derivative.eval x * (B.eval x) ^ 2 -
      2 * O.eval x * B.eval x * B.derivative.eval x := by
  have hd := congrArg (fun p : R[X] => p.derivative.eval x) h
  simp only [derivative_sub, derivative_mul, derivative_pow,
    eval_sub, eval_add, eval_mul, eval_pow, eval_C, hf, mul_zero, zero_add] at hd
  norm_num only at hd
  simp only [pow_one] at hd
  calc
    H.eval x * F.derivative.eval x =
        E.derivative.eval x * (A.eval x) ^ 2 +
          E.eval x * (2 * A.eval x * A.derivative.eval x) -
        (O.derivative.eval x * (B.eval x) ^ 2 +
          O.eval x * (2 * B.eval x * B.derivative.eval x)) := hd.symm
    _ = _ := by ring

/-- A weighted polynomial norm certificate, an actual leading-weight
inverse, and an actual cofactor-times-derivative inverse acquire both a
denominator inverse and a square root in the residue ring itself. -/
theorem norm_certificate_readout {R : Type*} [CommRing R]
    (E O A B H F : R[X]) (x ei di : R)
    (h : E * A ^ 2 - O * B ^ 2 = H * F) (hf : F.eval x = 0)
    (he : E.eval x * ei = 1)
    (hd : (H.eval x * F.derivative.eval x) * di = 1) :
    ∃ bi : R, B.eval x * bi = 1 ∧
      (A.eval x * bi) ^ 2 = ei * O.eval x := by
  let a := A.eval x
  let b := B.eval x
  let q := ei * O.eval x
  have he' : ei * E.eval x = 1 := by simpa only [mul_comm] using he
  have heval := congrArg (fun p : R[X] => p.eval x) h
  simp only [eval_sub, eval_mul, eval_pow, hf, mul_zero] at heval
  have hn : a ^ 2 = q * b ^ 2 := by
    have hv := congrArg (fun z : R => ei * z) (sub_eq_zero.mp heval)
    change ei * (E.eval x * a ^ 2) = ei * (O.eval x * b ^ 2) at hv
    calc
      a ^ 2 = ei * (E.eval x * a ^ 2) := by rw [← mul_assoc, he', one_mul]
      _ = ei * (O.eval x * b ^ 2) := hv
      _ = q * b ^ 2 := by dsimp [q]; ring
  let u := (E.derivative.eval x * a + 2 * E.eval x * A.derivative.eval x) * di
  let v := -(O.derivative.eval x * b + 2 * O.eval x * B.derivative.eval x) * di
  have hbz : a * u + b * v = 1 := by
    have hd' := norm_certificate_derivative E O A B H F x h hf
    calc
      a * u + b * v = (H.eval x * F.derivative.eval x) * di := by
        rw [hd']
        dsimp [a, b, u, v]
        ring
      _ = 1 := hd
  let bi := q * b * u ^ 2 + 2 * a * u * v + b * v ^ 2
  have hbi : b * bi = 1 :=
    norm_bezout_denominator_inverse a b q u v hn hbz
  refine ⟨bi, hbi, ?_⟩
  change (a * bi) ^ 2 = q
  calc
    (a * bi) ^ 2 = a ^ 2 * bi ^ 2 := by ring
    _ = q * (b * bi) ^ 2 := by rw [hn]; ring
    _ = q := by rw [hbi]; ring

#print axioms norm_bezout_denominator_inverse
#print axioms norm_certificate_derivative
#print axioms norm_certificate_readout

end SemiprimeDiscussion
