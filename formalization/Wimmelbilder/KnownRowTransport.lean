import Wimmelbilder.InverseInvolutionParity
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual finite inverse-kernel transport by two reciprocal unit scales.
    The change of variables is proved using a bijection of the group.
    Compact descriptor acquisition, useful source rows, numerical-radius
    bounds, and algorithmic bit costs remain separate constructions. -/

/-- The two reciprocal coordinate changes preserve the inverse partner. -/
theorem inverse_transport_partner
    {G : Type*} [CommGroup G] (a N x : G) :
    a * (N * x⁻¹) = N * (a⁻¹ * x)⁻¹ := by
  simp only [mul_inv_rev, inv_inv, mul_assoc, mul_left_comm, mul_comm]

/-- Reindexing an actual finite inverse-kernel sum transports any row,
not just a separable mask product. No invariance hypothesis is supplied. -/
theorem finite_inverse_row_transport
    {G A : Type*} [CommGroup G] [Fintype G] [AddCommMonoid A]
    (Q : G → G → A) (a N : G) :
    (∑ x : G, Q (a⁻¹ * x) (a * (N * x⁻¹))) =
      ∑ x : G, Q x (N * x⁻¹) := by
  have hbij : Function.Bijective (fun x : G => a⁻¹ * x) := by
    constructor
    · intro x y h
      exact mul_left_cancel h
    · intro y
      refine ⟨a * y, ?_⟩
      simp only [inv_mul_cancel_left]
  apply Fintype.sum_bijective (fun x : G => a⁻¹ * x) hbij
    (fun x => Q (a⁻¹ * x) (a * (N * x⁻¹)))
    (fun x => Q x (N * x⁻¹))
  intro x
  rw [inverse_transport_partner]

/-- The weighted separable form of reciprocal-scale transport.
The coefficient semiring need not be commutative. -/
theorem finite_inverse_separable_transport
    {G R : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (f g : G → R) (a N : G) :
    (∑ x : G, f (a⁻¹ * x) * g (a * (N * x⁻¹))) =
      ∑ x : G, f x * g (N * x⁻¹) :=
  finite_inverse_row_transport (fun x y => f x * g y) a N

/-- Every term of a finite weighted row combination is transported, and
the actual sum retains its value. Coefficients stay on the left. -/
theorem finite_inverse_linear_row_transport
    {G R I : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (pool : Finset I) (w : I → R) (Q : I → G → G → R) (a N : G) :
    (∑ x : G, ∑ i ∈ pool, w i * Q i (a⁻¹ * x) (a * (N * x⁻¹))) =
      ∑ i ∈ pool, w i * (∑ x : G, Q i x (N * x⁻¹)) := by
  calc
    (∑ x : G, ∑ i ∈ pool, w i * Q i (a⁻¹ * x) (a * (N * x⁻¹))) =
        ∑ x : G, ∑ i ∈ pool, w i * Q i x (N * x⁻¹) :=
      finite_inverse_row_transport (fun x y => ∑ i ∈ pool, w i * Q i x y) a N
    _ = ∑ i ∈ pool, ∑ x : G, w i * Q i x (N * x⁻¹) :=
      Finset.sum_comm
    _ = ∑ i ∈ pool, w i * (∑ x : G, Q i x (N * x⁻¹)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.mul_sum]

/-- A supplied known value, including an external additive correction,
survives the proved transport. The correction is not a kernel tensor. -/
theorem finite_inverse_known_row_transport
    {G A : Type*} [CommGroup G] [Fintype G] [AddCommMonoid A]
    (Q : G → G → A) (a N : G) (correction value : A)
    (hknown : (∑ x : G, Q x (N * x⁻¹)) + correction = value) :
    (∑ x : G, Q (a⁻¹ * x) (a * (N * x⁻¹))) + correction = value := by
  rw [finite_inverse_row_transport]
  exact hknown

#print axioms inverse_transport_partner
#print axioms finite_inverse_row_transport
#print axioms finite_inverse_separable_transport
#print axioms finite_inverse_linear_row_transport
#print axioms finite_inverse_known_row_transport

end SemiprimeDiscussion
