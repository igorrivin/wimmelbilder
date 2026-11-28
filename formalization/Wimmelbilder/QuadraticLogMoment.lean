import Wimmelbilder.OddMomentScaleCatalogue
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! First and second moments of an actual additive character on a group.
The finite image is taken under multiplication by a unit/group element.
The dyadic logarithm character, weighted acquisition and root extraction
are ordinary applications, not assumptions disguised as finite identities. -/

def characterMaskMoment {G R : Type*} [Group G] [CommRing R]
    (χ : Additive G →+ R) (A : Finset G) : R :=
  ∑ x ∈ A, χ (Additive.ofMul x)

def characterMaskSquareMoment {G R : Type*} [Group G] [CommRing R]
    (χ : Additive G →+ R) (A : Finset G) : R :=
  ∑ x ∈ A, χ (Additive.ofMul x) ^ 2

theorem additive_character_product {G R : Type*} [Group G] [CommRing R]
    (χ : Additive G →+ R) (c x : G) :
    χ (Additive.ofMul (c * x)) = χ (Additive.ofMul c) + χ (Additive.ofMul x) :=
  χ.map_add (Additive.ofMul c) (Additive.ofMul x)

theorem finite_translated_square_sum {I R : Type*} [DecidableEq I] [CommRing R]
    (A : Finset I) (value : I → R) (δ : R) :
    (∑ x ∈ A, (δ + value x) ^ 2) =
      (A.card : R) * δ ^ 2 + 2 * δ * (∑ x ∈ A, value x) +
        ∑ x ∈ A, value x ^ 2 := by
  induction A using Finset.induction_on with
  | empty => simp
  | @insert x A hx ih =>
      simp only [Finset.sum_insert hx, Finset.card_insert_of_notMem hx,
        Nat.cast_add, Nat.cast_one]
      rw [ih]
      ring

theorem character_mask_moment_image {G R : Type*} [Group G] [DecidableEq G]
    [CommRing R] (χ : Additive G →+ R) (A : Finset G) (c : G) :
    characterMaskMoment χ (A.image (fun x => c * x)) =
      (A.card : R) * χ (Additive.ofMul c) + characterMaskMoment χ A := by
  unfold characterMaskMoment
  rw [Finset.sum_image]
  · simp only [additive_character_product, Finset.sum_add_distrib,
      Finset.sum_const, nsmul_eq_mul]
  · intro x _ y _ h
    exact mul_left_cancel h

theorem character_mask_square_moment_image {G R : Type*} [Group G] [DecidableEq G]
    [CommRing R] (χ : Additive G →+ R) (A : Finset G) (c : G) :
    characterMaskSquareMoment χ (A.image (fun x => c * x)) =
      (A.card : R) * χ (Additive.ofMul c) ^ 2 +
        2 * χ (Additive.ofMul c) * characterMaskMoment χ A +
          characterMaskSquareMoment χ A := by
  unfold characterMaskSquareMoment characterMaskMoment
  rw [Finset.sum_image]
  · simp only [additive_character_product]
    exact finite_translated_square_sum A (fun x => χ (Additive.ofMul x)) _
  · intro x _ y _ h
    exact mul_left_cancel h

/-- Eliminate the quadratic shift term using the actual first-moment
transport. The resulting necessary congruence is linear in the character
of the unknown scale. -/
theorem character_mask_linear_square_relation {G R : Type*} [Group G]
    [DecidableEq G] [CommRing R] (χ : Additive G →+ R) (A : Finset G) (c : G) :
    χ (Additive.ofMul c) *
        (characterMaskMoment χ A + characterMaskMoment χ (A.image (fun x => c * x))) =
      characterMaskSquareMoment χ (A.image (fun x => c * x)) -
        characterMaskSquareMoment χ A := by
  rw [character_mask_moment_image, character_mask_square_moment_image]
  ring

/-- Actual mask equality, rather than equality of moment data, supplies
the alignment premise. The two moment equations are necessary tests. -/
theorem aligned_mask_character_relations {G R : Type*} [Group G] [DecidableEq G]
    [CommRing R] (χ : Additive G →+ R) (A B : Finset G) (c : G)
    (hAlign : A.image (fun x => c * x) = B) :
    characterMaskMoment χ B - characterMaskMoment χ A =
        (A.card : R) * χ (Additive.ofMul c) ∧
      χ (Additive.ofMul c) * (characterMaskMoment χ A + characterMaskMoment χ B) =
        characterMaskSquareMoment χ B - characterMaskSquareMoment χ A := by
  constructor
  · rw [← hAlign, character_mask_moment_image]
    ring
  · simpa only [hAlign] using character_mask_linear_square_relation χ A c

#print axioms additive_character_product
#print axioms finite_translated_square_sum
#print axioms character_mask_moment_image
#print axioms character_mask_square_moment_image
#print axioms character_mask_linear_square_relation
#print axioms aligned_mask_character_relations

end SemiprimeDiscussion
