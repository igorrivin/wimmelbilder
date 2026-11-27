import Mathlib.Algebra.Group.Subgroup.Ker
import Mathlib.GroupTheory.Coset.Card

namespace SemiprimeDiscussion

/-- A specified fiber, without assuming it is nonempty. -/
abbrev homFiber {G H : Type*} [Group G] [Group H] (φ : G →* H) (h : H) :=
  {x : G // φ x = h}

/-- The ratio of two elements in the same fiber lies in the kernel.
The order is `x * y⁻¹`; commutativity is not required. -/
def collisionRatio {G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) (pair : homFiber φ h × homFiber φ h) : φ.ker :=
  ⟨(pair.1 : G) * (pair.2 : G)⁻¹, by
    change φ ((pair.1 : G) * (pair.2 : G)⁻¹) = 1
    rw [map_mul, map_inv, pair.1.property, pair.2.property, mul_inv_cancel]⟩

/-- Ordered collision pairs are in bijection with a fiber element and an
arbitrary kernel element: `(x,y) ↦ (y,x*y⁻¹)`, inverse `(y,k) ↦ (k*y,y)`.
For a nonempty finite fiber this is the algebra behind a uniform kernel ratio
from two independent uniform fiber samples. No probability premise is hidden
in this equivalence. -/
def collisionFiberEquiv {G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) :
    (homFiber φ h × homFiber φ h) ≃ (homFiber φ h × φ.ker) where
  toFun pair := (pair.2, collisionRatio φ h pair)
  invFun pair :=
    (⟨(pair.2 : G) * (pair.1 : G), by
      have hk : φ (pair.2 : G) = 1 := pair.2.property
      change φ ((pair.2 : G) * (pair.1 : G)) = h
      rw [map_mul, hk, pair.1.property, one_mul]⟩, pair.1)
  left_inv := by
    rintro ⟨x, y⟩
    apply Prod.ext
    · apply Subtype.ext
      change ((x : G) * (y : G)⁻¹) * (y : G) = (x : G)
      simp only [mul_assoc, inv_mul_cancel, mul_one]
    · rfl
  right_inv := by
    rintro ⟨y, k⟩
    apply Prod.ext
    · rfl
    · apply Subtype.ext
      change ((k : G) * (y : G)) * (y : G)⁻¹ = (k : G)
      simp only [mul_assoc, mul_inv_cancel, mul_one]

/-- Fixing a ratio leaves exactly one collision pair for each choice of the
second fiber element. This is stronger than just kernel membership. -/
def collisionRatioFiberEquiv {G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) (k : φ.ker) :
    {pair : homFiber φ h × homFiber φ h // collisionRatio φ h pair = k} ≃
      homFiber φ h where
  toFun pair := pair.val.2
  invFun y := ⟨(collisionFiberEquiv φ h).symm (y, k), by
    apply Subtype.ext
    change ((k : G) * (y : G)) * (y : G)⁻¹ = (k : G)
    simp only [mul_assoc, mul_inv_cancel, mul_one]⟩
  left_inv := by
    intro pair
    apply Subtype.ext
    apply (collisionFiberEquiv φ h).injective
    change (collisionFiberEquiv φ h)
        ((collisionFiberEquiv φ h).symm (pair.val.2, k)) =
      (collisionFiberEquiv φ h) pair.val
    rw [Equiv.apply_symm_apply]
    apply Prod.ext
    · rfl
    · exact pair.property.symm
  right_inv := by
    intro y
    rfl

/-- Every specified kernel ratio occurs in equally many ordered collision
pairs. `Nat.card` also covers empty fibers, where both sides are zero. -/
theorem collision_ratio_fiber_card {G H : Type*} [Group G] [Group H]
    (φ : G →* H) (h : H) (k : φ.ker) :
    Nat.card {pair : homFiber φ h × homFiber φ h // collisionRatio φ h pair = k} =
      Nat.card (homFiber φ h) :=
  Nat.card_congr (collisionRatioFiberEquiv φ h k)

#print axioms collisionRatio
#print axioms collisionFiberEquiv
#print axioms collisionRatioFiberEquiv
#print axioms collision_ratio_fiber_card

end SemiprimeDiscussion
