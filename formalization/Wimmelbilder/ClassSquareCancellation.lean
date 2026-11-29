import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.GroupTheory.Coset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
noncomputable local instance (p : Prop) : Decidable p := Classical.propDecidable p

/-! Actual finite squaring fibers, square cosets, and cancellation of their
cardinality in the product-density bound. The arithmetic product-fiber bound
is explicit; no ideal constructor, sampler, or time bound is formalized. -/

section
variable {G : Type*} [CommGroup G]

abbrev classSquareHom : G →* G := powMonoidHom 2

/-- Division by an actual square root identifies its full fiber with the kernel. -/
def classSquareFiberEquiv (y r : G) (hr : r ^ 2 = y) :
    {x : G // x ^ 2 = y} ≃ (classSquareHom (G := G)).ker where
  toFun x := ⟨x.val / r, by
    change (x.val / r) ^ 2 = 1
    simp [div_pow, x.property, hr]⟩
  invFun k := ⟨k.val * r, by
    have hk : k.val ^ 2 = 1 := k.property
    simp [mul_pow, hk, hr]⟩
  left_inv x := by
    apply Subtype.ext
    exact div_mul_cancel x.val r
  right_inv k := by
    apply Subtype.ext
    exact mul_div_cancel_right k.val r

variable [Fintype G]

noncomputable def classSquarePreimage (S : Finset G) : Finset G := by
  classical
  exact Finset.univ.filter fun x => x ^ 2 ∈ S

/-- This is the cardinal of the actual polynomial fiber, not a supplied fiber law. -/
theorem class_square_fiber_card (y r : G) (hr : r ^ 2 = y) :
    (Finset.univ.filter fun x : G => x ^ 2 = y).card =
      Nat.card (classSquareHom (G := G)).ker := by
  classical
  have h := Nat.card_congr (classSquareFiberEquiv y r hr)
  simpa [Nat.card_eq_fintype_card, Fintype.card_subtype] using h

/-- Every finite set of actual squares has exactly kernel-cardinality many preimages per point. -/
theorem class_square_preimage_card (S : Finset G)
    (hS : ∀ y ∈ S, ∃ r : G, r ^ 2 = y) :
    (classSquarePreimage S).card =
      Nat.card (classSquareHom (G := G)).ker * S.card := by
  classical
  have hsum := Finset.sum_card_fiberwise_eq_card_filter
    (Finset.univ : Finset G) S (fun x : G => x ^ 2)
  change (Finset.univ.filter fun x : G => x ^ 2 ∈ S).card = _
  rw [← hsum]
  calc
    _ = ∑ _ ∈ S, Nat.card (classSquareHom (G := G)).ker := by
      apply Finset.sum_congr rfl
      intro y hy
      obtain ⟨r, hr⟩ := hS y hy
      exact class_square_fiber_card y r hr
    _ = _ := by simp [Nat.mul_comm]

/-- The actual square quotient has the same cardinality as the actual square kernel. -/
theorem class_square_quotient_card :
    Nat.card (G ⧸ (classSquareHom (G := G)).range) =
      Nat.card (classSquareHom (G := G)).ker := by
  let f : G →* G := classSquareHom
  have hker := Subgroup.card_eq_card_quotient_mul_card_subgroup f.ker
  have hrange := Subgroup.card_eq_card_quotient_mul_card_subgroup f.range
  have he : Nat.card (G ⧸ f.ker) = Nat.card f.range :=
    Nat.card_congr (QuotientGroup.quotientKerEquivRange f).toEquiv
  rw [he] at hker
  have hm : Nat.card (G ⧸ f.range) * Nat.card f.range =
      Nat.card f.ker * Nat.card f.range := by
    rw [← hrange, hker, Nat.mul_comm]
  exact Nat.eq_of_mul_eq_mul_right (Nat.card_pos (α := f.range)) hm

omit [Fintype G] in
private theorem same_square_coset_product {a b : G}
    (h : (a : G ⧸ (classSquareHom (G := G)).range) =
      (b : G ⧸ (classSquareHom (G := G)).range)) :
    ∃ r : G, r ^ 2 = a * b := by
  have hb : ((b : G ⧸ (classSquareHom (G := G)).range)) ^ 2 = 1 := by
    rw [← QuotientGroup.mk_pow]
    apply (QuotientGroup.eq_one_iff _).mpr
    exact ⟨b, rfl⟩
  have hab : a * b ∈ (classSquareHom (G := G)).range := by
    apply (QuotientGroup.eq_one_iff _).mp
    rw [QuotientGroup.mk_mul, h]
    simpa [pow_two] using hb
  exact hab

variable {W : Type*} [Fintype W]

noncomputable def classSquareCosetPairs (v : W → G) : Finset (W × W) := by
  classical
  exact Finset.univ.filter fun u =>
    (v u.1 : G ⧸ (classSquareHom (G := G)).range) =
      (v u.2 : G ⧸ (classSquareHom (G := G)).range)

noncomputable def classSquareProducts (v : W → G) : Finset G := by
  classical
  exact (classSquareCosetPairs v).image (fun u => v u.1 * v u.2)

private theorem general_same_class_card {C : Type*} [Fintype C] [DecidableEq C]
    (c : W → C) :
    (Fintype.card W) ^ 2 ≤
      Fintype.card C * (Finset.univ.filter fun u : W × W => c u.1 = c u.2).card := by
  classical
  let a (g : C) := (Finset.univ.filter fun u : W => c u = g).card
  have ha : (∑ g : C, a g) = Fintype.card W := by
    simpa [a] using Finset.sum_card_fiberwise_eq_card_filter
      (Finset.univ : Finset W) Finset.univ c
  have hp : (Finset.univ.filter fun u : W × W => c u.1 = c u.2).card =
      ∑ g : C, a g ^ 2 := by
    have hs (u : W × W) :
        (if c u.1 = c u.2 then 1 else 0 : ℕ) =
          ∑ g : C, (if c u.1 = g then 1 else 0) * (if c u.2 = g then 1 else 0) := by
      simp [eq_comm]
    simp_rw [Finset.card_filter, hs]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro g _
    rw [Fintype.sum_prod_type]
    simp only [a, Finset.card_filter, pow_two, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_comm
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun g : C => (1 : ℕ)) a
  simpa [ha, ← hp] using hc

/-- Cauchy counting over the actual square quotient, with its derived kernel cardinality. -/
theorem class_square_same_coset_count (v : W → G) :
    (Fintype.card W) ^ 2 ≤
      Nat.card (classSquareHom (G := G)).ker * (classSquareCosetPairs v).card := by
  classical
  have h := general_same_class_card
    (fun w : W => (v w : G ⧸ (classSquareHom (G := G)).range))
  have hp : (Finset.univ.filter fun u : W × W =>
      (v u.1 : G ⧸ (classSquareHom (G := G)).range) =
        (v u.2 : G ⧸ (classSquareHom (G := G)).range)) =
      classSquareCosetPairs v := by
    ext u
    simp [classSquareCosetPairs]
  rw [hp] at h
  rw [← Nat.card_eq_fintype_card
    (α := G ⧸ (classSquareHom (G := G)).range), class_square_quotient_card] at h
  exact h

omit [Fintype G] in
/-- The actual products of the retained pairs lie in the image of squaring. -/
theorem class_square_products_are_squares (v : W → G) :
    ∀ y ∈ classSquareProducts v, ∃ r : G, r ^ 2 = y := by
  classical
  intro y hy
  obtain ⟨u, hu, rfl⟩ := Finset.mem_image.mp hy
  exact same_square_coset_product (Finset.mem_filter.mp hu).2

/-- A bound on the literal product fibers combines with the derived square-map
fiber law.  The square-kernel factor cancels from the final inequality. -/
theorem class_square_product_cancellation (v : W → G) (B : ℕ)
    (hB : ∀ y : G,
      ((classSquareCosetPairs v).filter fun u : W × W => v u.1 * v u.2 = y).card ≤ B) :
    (Fintype.card W) ^ 2 ≤
      B * (classSquarePreimage (classSquareProducts v)).card := by
  classical
  have hp : (classSquareCosetPairs v).card ≤ (classSquareProducts v).card * B := by
    rw [Finset.card_eq_sum_card_image (fun u : W × W => v u.1 * v u.2)]
    calc
      _ ≤ ∑ _ ∈ classSquareProducts v, B := by
        apply Finset.sum_le_sum
        intro y _
        exact hB y
      _ = _ := by simp
  calc
    _ ≤ Nat.card (classSquareHom (G := G)).ker * (classSquareCosetPairs v).card :=
      class_square_same_coset_count v
    _ ≤ Nat.card (classSquareHom (G := G)).ker * ((classSquareProducts v).card * B) :=
      Nat.mul_le_mul_left _ hp
    _ = B * (classSquarePreimage (classSquareProducts v)).card := by
      rw [class_square_preimage_card _ (class_square_products_are_squares v)]
      ring

end

#print axioms class_square_fiber_card
#print axioms class_square_preimage_card
#print axioms class_square_quotient_card
#print axioms class_square_same_coset_count
#print axioms class_square_products_are_squares
#print axioms class_square_product_cancellation

end SemiprimeDiscussion
