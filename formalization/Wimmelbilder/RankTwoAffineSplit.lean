import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! A supplied product-plus-remainder Boolean value has an exact disjoint
    two-branch split. These finite identities do not prove a polar-rank
    theorem, acquire the expressions u,v,l from a polynomial, or establish
    compiler size or complexity bounds. -/

/-- The zero indicator of u*v+l is the sum of the two branch indicators,
    as an equality in ℕ rather than only modulo two. -/
theorem rank_two_affine_indicator_split (u v l : ZMod 2) :
    (if u * v + l = 0 then (1 : ℕ) else 0) =
      (if u = 0 ∧ l = 0 then (1 : ℕ) else 0) +
      (if u = 1 ∧ v + l = 0 then (1 : ℕ) else 0) := by
  have h : ∀ u v l : ZMod 2,
      (if u * v + l = 0 then (1 : ℕ) else 0) =
        (if u = 0 ∧ l = 0 then (1 : ℕ) else 0) +
        (if u = 1 ∧ v + l = 0 then (1 : ℕ) else 0) := by decide
  exact h u v l

/-- The same exact split at the level of the zero set. If u,v,l are
    supplied affine functions of an assignment, each branch is affine. -/
theorem rank_two_affine_zero_iff (u v l : ZMod 2) :
    u * v + l = 0 ↔
      (u = 0 ∧ l = 0) ∨ (u = 1 ∧ v + l = 0) := by
  have h : ∀ u v l : ZMod 2,
      u * v + l = 0 ↔
        (u = 0 ∧ l = 0) ∨ (u = 1 ∧ v + l = 0) := by decide
  exact h u v l

/-- The two branches never count the same assignment twice. -/
theorem rank_two_affine_branches_disjoint (u v l : ZMod 2) :
    ¬ ((u = 0 ∧ l = 0) ∧ (u = 1 ∧ v + l = 0)) := by
  rintro ⟨⟨hu0, _⟩, ⟨hu1, _⟩⟩
  exact zero_ne_one (hu0.symm.trans hu1)

#print axioms rank_two_affine_indicator_split
#print axioms rank_two_affine_zero_iff
#print axioms rank_two_affine_branches_disjoint

end SemiprimeDiscussion
