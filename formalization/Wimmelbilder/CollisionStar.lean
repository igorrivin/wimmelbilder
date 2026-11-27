import Wimmelbilder.CollisionFiber

namespace SemiprimeDiscussion

/-- All collision ratios with one shared anchor. The order is `x_i * y⁻¹`,
    which works in an arbitrary group, without commutativity. -/
def collisionStarRatios {I G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H)
    (samples : homFiber φ h × (I → homFiber φ h)) : I → φ.ker :=
  fun i => collisionRatio φ h (samples.2 i, samples.1)

/-- An anchor and any family of additional fiber elements are equivalent to
    the same anchor and an arbitrary family of kernel ratios.

    Forward: `(y, x_i) ↦ (y, x_i*y⁻¹)`.
    Inverse: `(y, k_i) ↦ (y, k_i*y)`.

    This is an exact product equivalence, valid also for empty fibers and
    infinite index types. It is not itself a probability statement. -/
def collisionStarEquiv {I G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) :
    (homFiber φ h × (I → homFiber φ h)) ≃
      (homFiber φ h × (I → φ.ker)) where
  toFun samples := (samples.1, collisionStarRatios φ h samples)
  invFun samples :=
    (samples.1, fun i =>
      ⟨(samples.2 i : G) * (samples.1 : G), by
        have hk : φ (samples.2 i : G) = 1 := (samples.2 i).property
        change φ ((samples.2 i : G) * (samples.1 : G)) = h
        rw [map_mul, hk, samples.1.property, one_mul]⟩)
  left_inv := by
    rintro ⟨y, x⟩
    apply Prod.ext
    · rfl
    · funext i
      apply Subtype.ext
      change ((x i : G) * (y : G)⁻¹) * (y : G) = (x i : G)
      simp only [mul_assoc, inv_mul_cancel, mul_one]
  right_inv := by
    rintro ⟨y, k⟩
    apply Prod.ext
    · rfl
    · funext i
      apply Subtype.ext
      change ((k i : G) * (y : G)) * (y : G)⁻¹ = (k i : G)
      simp only [mul_assoc, mul_inv_cancel, mul_one]

/-- Fixing an entire vector of shared-anchor ratios leaves exactly one star
    for each choice of anchor. This records joint, not just marginal, fibers. -/
def collisionStarRatioFiberEquiv {I G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) (k : I → φ.ker) :
    {samples : homFiber φ h × (I → homFiber φ h) //
      collisionStarRatios φ h samples = k} ≃ homFiber φ h where
  toFun samples := samples.val.1
  invFun y := ⟨(collisionStarEquiv φ h).symm (y, k), by
    change ((collisionStarEquiv φ h)
      ((collisionStarEquiv φ h).symm (y, k))).2 = k
    rw [Equiv.apply_symm_apply]⟩
  left_inv := by
    intro samples
    apply Subtype.ext
    apply (collisionStarEquiv φ h).injective
    change (collisionStarEquiv φ h)
        ((collisionStarEquiv φ h).symm (samples.val.1, k)) =
      (collisionStarEquiv φ h) samples.val
    rw [Equiv.apply_symm_apply]
    apply Prod.ext
    · rfl
    · exact samples.property.symm
  right_inv := by
    intro y
    rfl

/-- Every specified joint kernel-ratio vector has exactly one preimage for
    each anchor. `Nat.card` includes empty fibers, where both sides are zero. -/
theorem collision_star_ratio_fiber_card {I G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) (k : I → φ.ker) :
    Nat.card {samples : homFiber φ h × (I → homFiber φ h) //
      collisionStarRatios φ h samples = k} = Nat.card (homFiber φ h) :=
  Nat.card_congr (collisionStarRatioFiberEquiv φ h k)

#print axioms collisionStarRatios
#print axioms collisionStarEquiv
#print axioms collisionStarRatioFiberEquiv
#print axioms collision_star_ratio_fiber_card

end SemiprimeDiscussion
