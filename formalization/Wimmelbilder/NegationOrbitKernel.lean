import Wimmelbilder.UniformScaleHit

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Supplied involutive scales preserve an actual product kernel when
applied to both masks.  The finite masked-root corollary reuses the
earlier scaled-involution theorem.  The dyadic units -1 and H-1, endpoint
closure, quarter-root classification, and acquisition costs are separate
ordinary instantiations, not conclusions of this module. -/

/-- Simultaneously scale both coordinates by κ with κ²=1.  This gives an
explicit equivalence of the actual product-solution sets, not only a
necessary linear relation between formal cell variables. -/
def involutiveScaleProductEquiv {G : Type*} [CommGroup G]
    (A B : Set G) (N κ : G) (hκ : κ * κ = 1) :
    scaleProductSolutions A B N ≃
      scaleProductSolutions ((fun x => κ * x) '' A) ((fun x => κ * x) '' B) N where
  toFun xy := ⟨(κ * xy.val.1, κ * xy.val.2),
    ⟨xy.val.1, xy.property.1, rfl⟩,
    ⟨xy.val.2, xy.property.2.1, rfl⟩, by
      calc
        (κ * xy.val.1) * (κ * xy.val.2) = (κ * κ) * (xy.val.1 * xy.val.2) := by ac_rfl
        _ = N := by rw [hκ, one_mul, xy.property.2.2]⟩
  invFun xy := ⟨(κ * xy.val.1, κ * xy.val.2), by
    rcases xy.property.1 with ⟨x, hx, hEq⟩
    have hFirst : κ * xy.val.1 = x := by rw [← hEq, ← mul_assoc, hκ, one_mul]
    rw [hFirst]
    exact hx, by
    rcases xy.property.2.1 with ⟨y, hy, hEq⟩
    have hSecond : κ * xy.val.2 = y := by rw [← hEq, ← mul_assoc, hκ, one_mul]
    rw [hSecond]
    exact hy, by
    calc
      (κ * xy.val.1) * (κ * xy.val.2) = (κ * κ) * (xy.val.1 * xy.val.2) := by ac_rfl
      _ = N := by rw [hκ, one_mul, xy.property.2.2]⟩
  left_inv := by
    intro xy
    apply Subtype.ext
    apply Prod.ext
    · change κ * (κ * xy.val.1) = xy.val.1
      rw [← mul_assoc, hκ, one_mul]
    · change κ * (κ * xy.val.2) = xy.val.2
      rw [← mul_assoc, hκ, one_mul]
  right_inv := by
    intro xy
    apply Subtype.ext
    apply Prod.ext
    · change κ * (κ * xy.val.1) = xy.val.1
      rw [← mul_assoc, hκ, one_mul]
    · change κ * (κ * xy.val.2) = xy.val.2
      rw [← mul_assoc, hκ, one_mul]

/-- The induced exact cardinality identity.  The equivalence above is
valid without finiteness; finite masks give the ordinary finite count. -/
theorem involutive_scale_product_card {G : Type*} [CommGroup G]
    (A B : Set G) (N κ : G) (hκ : κ * κ = 1) :
    Nat.card (scaleProductSolutions A B N) =
      Nat.card (scaleProductSolutions ((fun x => κ * x) '' A)
        ((fun x => κ * x) '' B) N) :=
  Nat.card_congr (involutiveScaleProductEquiv A B N κ hκ)

/-- In particular, involutive simultaneous scaling preserves parity. -/
theorem involutive_scale_product_parity {G : Type*} [CommGroup G]
    (A B : Set G) (N κ : G) (hκ : κ * κ = 1) :
    (Nat.card (scaleProductSolutions A B N) : ZMod 2) =
      (Nat.card (scaleProductSolutions ((fun x => κ * x) '' A)
        ((fun x => κ * x) '' B) N) : ZMod 2) := by
  rw [involutive_scale_product_card A B N κ hκ]

/-- A mask paired with its involutive scaled image has a root readout
with target κ*N.  No efficient root acquisition in an arbitrary group
or efficient construction of these masks is asserted. -/
theorem involutive_scale_paired_root_parity {G : Type*} [CommGroup G] [DecidableEq G]
    (A : Finset G) (N κ : G) (hκ : κ * κ = 1) :
    ((A.filter (fun a => inversePartner N a ∈ A.image (fun x => κ * x))).card : ZMod 2) =
      ((A.filter (fun a => a ^ 2 = κ * N)).card : ZMod 2) := by
  have hInv : κ⁻¹ = κ := by
    calc
      κ⁻¹ = κ⁻¹ * (κ * κ) := by rw [hκ, mul_one]
      _ = κ := by rw [← mul_assoc, inv_mul_cancel, one_mul]
  simpa only [hInv] using inverse_scaled_intersection_square_parity A κ N

#print axioms involutiveScaleProductEquiv
#print axioms involutive_scale_product_card
#print axioms involutive_scale_product_parity
#print axioms involutive_scale_paired_root_parity

end SemiprimeDiscussion
