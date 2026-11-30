import Wimmelbilder.SUnitRelationReadout

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact transfer from an integer combination of acquired relation rows
to its binary exponent vector. The even exponent correction is retained
in the recovered square root. No source-frequency or cost bound is asserted. -/

/-- A square root for a product of basis rows supplies a square root for
the binary original-row product, after dividing by the exact even part. -/
theorem kernel_parity_root_correction {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (x : I → G) (B : I → J → ℤ) (c : J → ℤ) (β : G)
    (hβ : β ^ 2 = ∏ j, (∏ i, x i ^ B i j) ^ c j) :
    (β / (∏ i, x i ^ ((∑ j, B i j * c j) / 2))) ^ 2 =
      ∏ i, x i ^ ((∑ j, B i j * c j) % 2) := by
  have hp : (∏ i, x i ^ (∑ j, B i j * c j)) =
      (∏ i, x i ^ ((∑ j, B i j * c j) % 2)) *
        (∏ i, x i ^ ((∑ j, B i j * c j) / 2)) ^ 2 := by
    simpa using relation_product_parity Finset.univ x
      (fun i => ∑ j, B i j * c j)
  rw [div_pow, hβ, shared_atom_row_expansion, hp]
  exact mul_div_cancel_right _ _

/-- Completeness of parity reduction for squares, with no loss of the
integer exponent vector used by the row-basis combination. -/
theorem kernel_parity_square_iff {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (x : I → G) (B : I → J → ℤ) (c : J → ℤ) :
    (∃ β : G, β ^ 2 = ∏ j, (∏ i, x i ^ B i j) ^ c j) ↔
      ∃ y : G, y ^ 2 = ∏ i, x i ^ ((∑ j, B i j * c j) % 2) := by
  constructor
  · rintro ⟨β, hβ⟩
    exact ⟨_, kernel_parity_root_correction x B c β hβ⟩
  · rintro ⟨y, hy⟩
    refine ⟨y * (∏ i, x i ^ ((∑ j, B i j * c j) / 2)), ?_⟩
    rw [mul_pow, hy, shared_atom_row_expansion]
    symm
    simpa using relation_product_parity Finset.univ x
      (fun i => ∑ j, B i j * c j)

/-- Specialization preserves the literal corrected root. -/
theorem kernel_parity_specialization {I J G H : Type*}
    [Fintype I] [Fintype J] [CommGroup G] [CommGroup H]
    (φ : G →* H) (x : I → G) (B : I → J → ℤ) (c : J → ℤ) (β : G)
    (hβ : β ^ 2 = ∏ j, (∏ i, x i ^ B i j) ^ c j) :
    (φ (β / (∏ i, x i ^ ((∑ j, B i j * c j) / 2)))) ^ 2 =
      ∏ i, φ (x i) ^ ((∑ j, B i j * c j) % 2) := by
  have h := congrArg φ (kernel_parity_root_correction x B c β hβ)
  simpa using h

#print axioms kernel_parity_root_correction
#print axioms kernel_parity_square_iff
#print axioms kernel_parity_specialization

end SemiprimeDiscussion
