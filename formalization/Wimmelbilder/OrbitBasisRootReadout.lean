import Wimmelbilder.InverseInvolutionParity

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact root readout for two translates of the same finite mask.
    Acquiring a cyclic orbit basis and its coordinate matrices, and the
    number/cost of arithmetic roots, are separate ordinary constructions. -/

/-- Pulling both translated masks back to one reference mask changes
the inverse target to (a*b)⁻¹*N. -/
theorem inverse_two_scaled_membership
    {G : Type*} [CommGroup G] [DecidableEq G]
    (S : Finset G) (a b N x : G) :
    inversePartner N (a * x) ∈ S.image (fun y => b * y) ↔
      inversePartner ((a * b)⁻¹ * N) x ∈ S := by
  rw [inverse_scaled_set_membership]
  simp only [inversePartner, mul_inv_rev]
  have h : b⁻¹ * (N * (x⁻¹ * a⁻¹)) = (b⁻¹ * a⁻¹ * N) * x⁻¹ := by
    simp only [mul_assoc, mul_left_comm, mul_comm]
  rw [h]

/-- The inverse-kernel count for two acquired orbit masks is the root
count in their common reference mask, in parity. -/
theorem inverse_two_scaled_intersection_square_parity
    {G : Type*} [CommGroup G] [DecidableEq G]
    (S : Finset G) (a b N : G) :
    ((((S.image (fun x => a * x)).filter
      (fun x => inversePartner N x ∈ S.image (fun y => b * y))).card : ℕ) :
        ZMod 2) =
      ((S.filter (fun x => x ^ 2 = (a * b)⁻¹ * N)).card : ZMod 2) := by
  rw [Finset.filter_image]
  have hInjective : Function.Injective (fun x : G => a * x) := by
    intro x y h
    exact mul_left_cancel h
  rw [Finset.card_image_of_injective _ hInjective]
  have hFilter : S.filter
      (fun x => inversePartner N (a * x) ∈ S.image (fun y => b * y)) =
      S.filter (fun x => inversePartner ((a * b)⁻¹ * N) x ∈ S) := by
    ext x
    simp only [Finset.mem_filter, inverse_two_scaled_membership]
  rw [hFilter]
  exact inverse_intersection_square_parity S ((a * b)⁻¹ * N)

#print axioms inverse_two_scaled_membership
#print axioms inverse_two_scaled_intersection_square_parity

end SemiprimeDiscussion
