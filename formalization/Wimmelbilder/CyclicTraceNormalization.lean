import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! The explicit coefficient matrix of multiplication by r in the
power basis of z^N=c. The trace is an actual finite diagonal sum. -/

def cyclicCoefficientMatrix {R : Type*} [Semiring R] {N : ℕ}
    (c : R) (r : Fin N → R) (i j : Fin N) : R :=
  if h : j.val ≤ i.val then
    r ⟨i.val - j.val, by have hi := i.isLt; omega⟩
  else
    c * r ⟨N + i.val - j.val, by
      have hi := i.isLt
      have hj := j.isLt
      omega⟩

def cyclicCoefficientTrace {R : Type*} [Semiring R] {N : ℕ}
    (c : R) (r : Fin N → R) : R :=
  ∑ i : Fin N, cyclicCoefficientMatrix c r i i

theorem cyclic_coefficient_matrix_diagonal {R : Type*} [Semiring R]
    {N : ℕ} (hN : 0 < N) (c : R) (r : Fin N → R) (i : Fin N) :
    cyclicCoefficientMatrix c r i i = r ⟨0, hN⟩ := by
  simp [cyclicCoefficientMatrix]

theorem cyclic_coefficient_trace_eq {R : Type*} [Semiring R]
    {N : ℕ} (hN : 0 < N) (c : R) (r : Fin N → R) :
    cyclicCoefficientTrace c r = (N : R) * r ⟨0, hN⟩ := by
  simp [cyclicCoefficientTrace, cyclic_coefficient_matrix_diagonal hN,
    nsmul_eq_mul]

theorem cyclic_coefficient_trace_modulus_zero {N : ℕ}
    (hN : 0 < N) (c : ZMod N) (r : Fin N → ZMod N) :
    cyclicCoefficientTrace c r = 0 := by
  rw [cyclic_coefficient_trace_eq hN]
  simp

theorem cyclic_trace_alone_has_no_coefficient_decoder {N : ℕ}
    (hN : 1 < N) (c : ZMod N) :
    ¬ ∃ decode : ZMod N → ZMod N, ∀ r : Fin N → ZMod N,
      decode (cyclicCoefficientTrace c r) = r ⟨0, by omega⟩ := by
  rintro ⟨decode, hdecode⟩
  have h0 := hdecode (fun _ => 0)
  have h1 := hdecode (fun _ => 1)
  rw [cyclic_coefficient_trace_modulus_zero (by omega)] at h0 h1
  have h01 : (0 : ZMod N) = 1 := h0.symm.trans h1
  have hdiv : N ∣ 1 := (ZMod.natCast_eq_zero_iff 1 N).mp (by simpa using h01.symm)
  have hle := Nat.le_of_dvd (by decide : 0 < 1) hdiv
  omega

theorem lifted_trace_residue_divisible {N x : ℕ} :
    N ∣ (N * x) % (N * N) := by
  rw [Nat.mul_mod_mul_left]
  exact dvd_mul_right N (x % N)

theorem lifted_trace_residue_digit {N x : ℕ} (hN : 0 < N) :
    ((N * x) % (N * N)) / N = x % N := by
  rw [Nat.mul_mod_mul_left, Nat.mul_div_cancel_left _ hN]

/-- The geometric-sum certificate keeps the public twist parameter. -/
theorem parameterized_trace_resolvent_bezout {R : Type*} [CommRing R]
    (c y : R) (m : ℕ) :
    (1 + c * y * (∑ i ∈ Finset.range m, y ^ i)) * (1 - c * y ^ m) -
      (c * ∑ i ∈ Finset.range m, y ^ i) * (1 - c * y ^ (m + 1)) = 1 - c := by
  have h := geom_sum_mul_neg y m
  calc
    _ = 1 - c + c * ((1 - y ^ m) - (∑ i ∈ Finset.range m, y ^ i) * (1 - y)) := by
      rw [pow_succ]
      ring
    _ = 1 - c := by rw [h]; ring

/-- A genuine Bezout certificate for the normalized power-trace
resolvent factors, obtained from the actual finite geometric sum. -/
theorem normalized_trace_resolvent_bezout {R : Type*} [CommRing R]
    (y : R) (m : ℕ) :
    (-1 - 2 * y * (∑ i ∈ Finset.range m, y ^ i)) * (1 - 2 * y ^ m) +
      (2 * ∑ i ∈ Finset.range m, y ^ i) * (1 - 2 * y ^ (m + 1)) = 1 := by
  have h := geom_sum_mul_neg y m
  calc
    _ = 1 + 2 * ((∑ i ∈ Finset.range m, y ^ i) * (1 - y) - (1 - y ^ m)) := by
      rw [pow_succ]
      ring
    _ = 1 := by rw [h]; ring

#print axioms cyclic_coefficient_matrix_diagonal
#print axioms cyclic_coefficient_trace_eq
#print axioms cyclic_coefficient_trace_modulus_zero
#print axioms cyclic_trace_alone_has_no_coefficient_decoder
#print axioms lifted_trace_residue_divisible
#print axioms lifted_trace_residue_digit
#print axioms parameterized_trace_resolvent_bezout
#print axioms normalized_trace_resolvent_bezout

end SemiprimeDiscussion
