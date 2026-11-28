import Wimmelbilder.KnownRowTransport

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual finite one-leg transfer through the inverse kernel. The finite
    scale set is supplied and need not be a subgroup. No compact subgroup
    representation, parity-fiber compiler or bit-complexity claim is assumed
    or proved in this module. -/

/-- A scale moves from one kernel operand to the other with the same action.
This is a consequence of the already proved reciprocal change of variables. -/
theorem finite_inverse_one_leg_transport
    {G R : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (f g : G → R) (a N : G) :
    (∑ x : G, f (a⁻¹ * x) * g (N * x⁻¹)) =
      ∑ x : G, f x * g (a⁻¹ * (N * x⁻¹)) := by
  simpa only [inv_mul_cancel_left] using
    (finite_inverse_separable_transport f (fun y => g (a⁻¹ * y)) a N)

/-- Transfer an actual sum over any supplied finite family of scales.
There is no hypothesis that the kernel is invariant. -/
theorem finite_inverse_scale_sum_transfer
    {G R : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (f g : G → R) (scales : Finset G) (N : G) :
    (∑ x : G, (∑ a ∈ scales, f (a⁻¹ * x)) * g (N * x⁻¹)) =
      ∑ x : G, f x * (∑ a ∈ scales, g (a⁻¹ * (N * x⁻¹))) := by
  calc
    (∑ x : G, (∑ a ∈ scales, f (a⁻¹ * x)) * g (N * x⁻¹)) =
        ∑ a ∈ scales, ∑ x : G, f (a⁻¹ * x) * g (N * x⁻¹) := by
      simp_rw [Finset.sum_mul]
      exact Finset.sum_comm
    _ = ∑ a ∈ scales, ∑ x : G, f x * g (a⁻¹ * (N * x⁻¹)) := by
      apply Finset.sum_congr rfl
      intro a _
      exact finite_inverse_one_leg_transport f g a N
    _ = ∑ x : G, f x * (∑ a ∈ scales, g (a⁻¹ * (N * x⁻¹))) := by
      rw [Finset.sum_comm]
      simp_rw [Finset.mul_sum]

/-- A separately proved zero scale sum on the second operand makes the
transferred first-operand contraction zero. -/
theorem finite_inverse_scale_sum_zero
    {G R : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (f g : G → R) (scales : Finset G) (N : G)
    (hzero : ∀ y : G, (∑ a ∈ scales, g (a⁻¹ * y)) = 0) :
    (∑ x : G, (∑ a ∈ scales, f (a⁻¹ * x)) * g (N * x⁻¹)) = 0 := by
  rw [finite_inverse_scale_sum_transfer]
  simp only [hzero, mul_zero, Finset.sum_const_zero]

/-- Finite weighted combinations preserve the exact one-leg transfer.
Coefficients remain on the left; commutativity of the semiring is not needed. -/
theorem finite_inverse_linear_scale_sum_transfer
    {G R I : Type*} [CommGroup G] [Fintype G] [Semiring R]
    (pool : Finset I) (weight : I → R) (f g : I → G → R)
    (scales : Finset G) (N : G) :
    (∑ i ∈ pool, weight i *
      (∑ x : G, (∑ a ∈ scales, f i (a⁻¹ * x)) * g i (N * x⁻¹))) =
      ∑ i ∈ pool, weight i *
        (∑ x : G, f i x * (∑ a ∈ scales, g i (a⁻¹ * (N * x⁻¹)))) := by
  apply Finset.sum_congr rfl
  intro i _
  rw [finite_inverse_scale_sum_transfer]

#print axioms finite_inverse_one_leg_transport
#print axioms finite_inverse_scale_sum_transfer
#print axioms finite_inverse_scale_sum_zero
#print axioms finite_inverse_linear_scale_sum_transfer

end SemiprimeDiscussion
