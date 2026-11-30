import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Finite algebra for retrying the square-coefficient endpoint source.
The bad inverse sum is transported to an actual quadratic equation.
Its constant term two proves that it is nonzero in odd characteristic,
which gives the two-root and four-pair bounds. Sampling unit roots,
CRT reconstruction, probabilities, and costs remain ordinary arguments. -/

noncomputable def endpointSquareTransportPolynomial
    {R : Type*} [CommRing R] (B r : R) : R[X] :=
  C (B * r) * X ^ 2 + C 2

/-- The acquired inverse certificates turn the actual failed inverse sum
into a root of the literal retry quadratic, even in a composite ring. -/
theorem endpoint_square_transport_calibration
    {R : Type*} [CommRing R] (B r rInv t tInv : R)
    (hr : r * rInv = 1) (ht : t * tInv = 1)
    (hzero : B + 2 * (rInv * tInv ^ 2) = 0) :
    (endpointSquareTransportPolynomial B r).eval t = 0 := by
  have hi : (r * t ^ 2) * (rInv * tInv ^ 2) = 1 := by
    calc
      (r * t ^ 2) * (rInv * tInv ^ 2) =
          (r * rInv) * (t * tInv) ^ 2 := by ring
      _ = 1 := by rw [hr, ht]; ring
  simp only [endpointSquareTransportPolynomial, eval_add, eval_mul,
    eval_C, eval_pow, eval_X]
  calc
    (B * r) * t ^ 2 + 2 =
        (r * t ^ 2) * (B + 2 * (rInv * tInv ^ 2)) +
          2 * (1 - (r * t ^ 2) * (rInv * tInv ^ 2)) := by ring
    _ = 0 := by rw [hzero, hi]; ring

/-- The actual polynomial is nonzero because its constant coefficient
is two; its degree is at most two even if the quadratic term vanishes. -/
theorem endpoint_square_transport_polynomial_bounds
    {F : Type*} [Field F] (B r : F) (htwo : (2 : F) ≠ 0) :
    endpointSquareTransportPolynomial B r ≠ 0 ∧
      (endpointSquareTransportPolynomial B r).natDegree ≤ 2 := by
  constructor
  · intro hz
    have hc := congrArg (fun p : F[X] => p.eval 0) hz
    exact htwo (by simpa [endpointSquareTransportPolynomial] using hc)
  · have hterm : (C (B * r) * X ^ 2).natDegree ≤ 2 :=
      (natDegree_C_mul_le _ _).trans (natDegree_X_pow_le 2)
    unfold endpointSquareTransportPolynomial
    simpa only [max_self] using natDegree_add_le_of_le hterm
      (show (C (2 : F)).natDegree ≤ 2 by simp)

noncomputable def endpointSquareTransportRoots
    {F : Type*} [Field F] [Fintype F] (B r : F) : Finset F := by
  classical
  exact Finset.univ.filter fun t =>
    (endpointSquareTransportPolynomial B r).eval t = 0

/-- There are at most two actual bad roots in any finite field where
two is nonzero, without a supplied root-count assumption. -/
theorem endpoint_square_transport_roots_card
    {F : Type*} [Field F] [Fintype F] (B r : F) (htwo : (2 : F) ≠ 0) :
    (endpointSquareTransportRoots B r).card ≤ 2 := by
  classical
  have hp := endpoint_square_transport_polynomial_bounds B r htwo
  have hs : (endpointSquareTransportRoots B r).val ⊆
      (endpointSquareTransportPolynomial B r).roots := by
    intro t ht
    apply (mem_roots hp.1).mpr
    exact (Finset.mem_filter.mp ht).2
  exact (card_le_degree_of_subset_roots hs).trans hp.2

/-- The Cartesian product of the actual two local bad-root sets has
at most four labels; CRT and its unit-source law are ordinary inputs. -/
theorem endpoint_square_transport_root_pairs_card
    {F K : Type*} [Field F] [Fintype F] [Field K] [Fintype K]
    (BF rF : F) (BK rK : K) (hF : (2 : F) ≠ 0) (hK : (2 : K) ≠ 0) :
    ((endpointSquareTransportRoots BF rF) ×ˢ
      (endpointSquareTransportRoots BK rK)).card ≤ 4 := by
  rw [Finset.card_product]
  calc
    (endpointSquareTransportRoots BF rF).card *
        (endpointSquareTransportRoots BK rK).card ≤ 2 * 2 :=
      Nat.mul_le_mul (endpoint_square_transport_roots_card BF rF hF)
        (endpoint_square_transport_roots_card BK rK hK)
    _ = 4 := by decide

#print axioms endpoint_square_transport_calibration
#print axioms endpoint_square_transport_polynomial_bounds
#print axioms endpoint_square_transport_roots_card
#print axioms endpoint_square_transport_root_pairs_card

end SemiprimeDiscussion
