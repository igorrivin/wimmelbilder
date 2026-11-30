import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! The literal interpolation and correction identities for the shared
determinant target source. The degree, height, irreducibility, prime supply
and expected arithmetic costs are established in the ordinary companion.
No assertion about a global-square relation follows from these identities. -/

section Interpolation

variable {R : Type*} [CommRing R] {m : ℕ}

def determinantLinear (a b : Fin m → R) (i : Fin m) (x y : R) : R :=
  b i * x - a i * y

def determinantKernel (a b : Fin m → R) (x y : R) : R :=
  ∏ i, determinantLinear a b i x y

def determinantBasis (a b s t : Fin m → R) (e : ℕ)
    (i : Fin m) (x y : R) : R :=
  (s i * x + t i * y) ^ e *
    ∏ j ∈ Finset.univ.erase i, determinantLinear a b j x y

def determinantTarget (a b : Fin m → R) (i : Fin m) : R :=
  ∏ j ∈ Finset.univ.erase i, (b j * a i - a j * b i)

def determinantInterpolant (a b s t c : Fin m → R) (e : ℕ)
    (x y : R) : R :=
  ∑ i, c i * determinantBasis a b s t e i x y

/-- The actual product of the point's primitive linear forms vanishes
at every one of those points. No interpolation equation is a premise. -/
theorem determinant_kernel_at_point (a b : Fin m → R) (i : Fin m) :
    determinantKernel a b (a i) (b i) = 0 := by
  apply Finset.prod_eq_zero (Finset.mem_univ i)
  dsimp [determinantLinear]
  ring

/-- Bezout linear forms and the product of all other point factors give
the actual diagonal interpolation matrix. -/
theorem determinant_basis_at_point (a b s t : Fin m → R) (e : ℕ)
    (hbezout : ∀ i, s i * a i + t i * b i = 1)
    (i j : Fin m) :
    determinantBasis a b s t e i (a j) (b j) =
      if i = j then determinantTarget a b i else 0 := by
  classical
  by_cases hij : i = j
  · subst j
    simp [determinantBasis, hbezout, determinantTarget, determinantLinear]
  · simp only [hij, ite_false]
    have hj : j ∈ Finset.univ.erase i := Finset.mem_erase.mpr
      ⟨Ne.symm hij, Finset.mem_univ j⟩
    have hz : (∏ k ∈ Finset.univ.erase i,
        determinantLinear a b k (a j) (b j)) = 0 := by
      apply Finset.prod_eq_zero hj
      dsimp [determinantLinear]
      ring
    simp only [determinantBasis, hz, mul_zero]

/-- The displayed integer formula acquires all determinant-multiple
targets simultaneously; their compatibility is a conclusion. -/
theorem determinant_interpolant_values (a b s t c : Fin m → R)
    (e : ℕ) (hbezout : ∀ i, s i * a i + t i * b i = 1)
    (j : Fin m) :
    determinantInterpolant a b s t c e (a j) (b j) =
      c j * determinantTarget a b j := by
  classical
  simp [determinantInterpolant,
    determinant_basis_at_point a b s t e hbezout]

/-- Every correction by the explicit common kernel preserves all the
acquired values, without solving another interpolation problem. -/
theorem determinant_correction_preserves_values
    (a b : Fin m → R) (F S : R → R → R) (i : Fin m) :
    F (a i) (b i) +
        determinantKernel a b (a i) (b i) * S (a i) (b i) =
      F (a i) (b i) := by
  rw [determinant_kernel_at_point, zero_mul, add_zero]

/-- Given the acquired inverse at the extra point, the stated scalar
correction gives a zero there while retaining every prescribed value.
The same ring identity applies after reduction modulo the input. -/
theorem determinant_modular_root_correction
    (a b : Fin m → R) (F H : R → R → R)
    (ell r q u : R)
    (hu : (ell * determinantKernel a b r q * H r q) * u = 1) :
    F r q + ell * determinantKernel a b r q *
        (-F r q * u) * H r q = 0 ∧
      ∀ i : Fin m, F (a i) (b i) +
          ell * determinantKernel a b (a i) (b i) *
            (-F r q * u) * H (a i) (b i) = F (a i) (b i) := by
  constructor
  · calc
      _ = F r q - F r q *
          ((ell * determinantKernel a b r q * H r q) * u) := by ring
      _ = 0 := by rw [hu]; ring
  · intro i
    rw [determinant_kernel_at_point]
    ring

end Interpolation

/-- An even batch consisting of one common denominator and an odd
number of prime numerators represents exactly the all-seed parity.
The public denominator power is retained in the recovered root. -/
theorem determinant_prime_batch_root_pullback {H : Type*} [CommGroup H]
    (r : ℕ) (p beta : H) (u : Fin (2 * r + 1) → H)
    (hbeta : beta ^ 2 = p * ∏ i, u i) :
    (beta / p ^ (r + 1)) ^ 2 = ∏ i, (u i / p) := by
  have hprod : (∏ i, u i / p) = (∏ i, u i) / p ^ (2 * r + 1) := by
    rw [Finset.prod_div_distrib]
    simp
  have hpow : (p ^ (r + 1)) ^ 2 = p ^ (2 * r + 1) * p := by
    rw [← pow_mul, show (r + 1) * 2 = (2 * r + 1) + 1 by ring, pow_succ]
  rw [div_pow, hbeta, hpow, hprod, mul_comm p (∏ i, u i)]
  exact mul_div_mul_right_eq_div _ _ _

#print axioms determinant_kernel_at_point
#print axioms determinant_basis_at_point
#print axioms determinant_interpolant_values
#print axioms determinant_correction_preserves_values
#print axioms determinant_modular_root_correction
#print axioms determinant_prime_batch_root_pullback

end SemiprimeDiscussion
