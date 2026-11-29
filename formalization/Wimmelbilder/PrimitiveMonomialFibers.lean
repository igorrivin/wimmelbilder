import Wimmelbilder.MonomialCertificate
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
noncomputable local instance primitiveMonomialPropDecidable (p : Prop) : Decidable p :=
  Classical.propDecidable p

/-! Exact fibers of an actual primitive integer monomial. The section is
constructed from a literal Bezout identity. Finite cardinalities and the
union bound are derived, not assumed as a uniform-distribution premise.
Number fields, height bounds and arithmetic source acquisition are outside
this module. -/

section
variable {G : Type*} [CommGroup G] {s : ℕ}

def primitiveMonomialHom (e : Fin s → ℤ) : (Fin s → G) →* G where
  toFun x := ∏ i, x i ^ e i
  map_one' := by simp
  map_mul' x y := by simp [mul_zpow, Finset.prod_mul_distrib]

def primitiveMonomialSection (a : Fin s → ℤ) (g : G) : Fin s → G :=
  fun i => g ^ a i

abbrev primitiveMonomialKernel (e : Fin s → ℤ) :=
  {x : Fin s → G // primitiveMonomialHom e x = 1}

/-- The actual Bezout coefficients give a right inverse at every g. -/
theorem primitive_monomial_section (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) (g : G) :
    primitiveMonomialHom e (primitiveMonomialSection a g) = g := by
  change (∏ i, (g ^ a i) ^ e i) = g
  simp_rw [← zpow_mul]
  rw [← monomial_zpow_sum, h, zpow_one]

/-- Explicit splitting into the kernel coordinate and the image value. -/
def primitiveMonomialSplitEquiv (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) :
    primitiveMonomialKernel (G := G) e × G ≃ (Fin s → G) where
  toFun z := z.1.val * primitiveMonomialSection a z.2
  invFun x :=
    (⟨x / primitiveMonomialSection a (primitiveMonomialHom e x), by
      rw [map_div, primitive_monomial_section e a h]
      simp⟩,
      primitiveMonomialHom e x)
  left_inv z := by
    apply Prod.ext
    · apply Subtype.ext
      change (z.1.val * primitiveMonomialSection a z.2) /
        primitiveMonomialSection a
          (primitiveMonomialHom e (z.1.val * primitiveMonomialSection a z.2)) = z.1.val
      rw [map_mul, z.1.property, primitive_monomial_section e a h, one_mul]
      exact mul_div_cancel_right _ _
    · change primitiveMonomialHom e (z.1.val * primitiveMonomialSection a z.2) = z.2
      rw [map_mul, z.1.property, primitive_monomial_section e a h, one_mul]
  right_inv x := by
    change x / primitiveMonomialSection a (primitiveMonomialHom e x) *
      primitiveMonomialSection a (primitiveMonomialHom e x) = x
    exact div_mul_cancel _ _

/-- Division by the explicit section identifies each full fiber with
the kernel, including all coordinate multiplicities. -/
def primitiveMonomialFiberEquiv (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) (g : G) :
    {x : Fin s → G // primitiveMonomialHom e x = g} ≃
      primitiveMonomialKernel (G := G) e where
  toFun x := ⟨x.val / primitiveMonomialSection a g, by
    rw [map_div, x.property, primitive_monomial_section e a h]
    simp⟩
  invFun k := ⟨k.val * primitiveMonomialSection a g, by
    rw [map_mul, k.property, primitive_monomial_section e a h, one_mul]⟩
  left_inv x := by
    apply Subtype.ext
    exact div_mul_cancel _ _
  right_inv k := by
    apply Subtype.ext
    exact mul_div_cancel_right _ _

theorem primitive_monomial_arity_pos (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) : 0 < s := by
  cases s with
  | zero => simp at h
  | succ s => exact Nat.succ_pos s

variable [Fintype G]

/-- The literal splitting gives the product cardinality of the kernel. -/
theorem primitive_monomial_kernel_card_mul (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) :
    Nat.card (primitiveMonomialKernel (G := G) e) * Fintype.card G =
      (Fintype.card G) ^ s := by
  classical
  have hc := Nat.card_congr (primitiveMonomialSplitEquiv (G := G) e a h)
  simpa [Nat.card_eq_fintype_card] using hc

/-- This is an exact derived kernel count, with positivity supplied by
the actual group identity rather than an assumed fiber size. -/
theorem primitive_monomial_kernel_card (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) :
    Nat.card (primitiveMonomialKernel (G := G) e) = (Fintype.card G) ^ (s - 1) := by
  have hs := primitive_monomial_arity_pos e a h
  have hs' : (s - 1) + 1 = s := by omega
  apply Nat.eq_of_mul_eq_mul_right (Fintype.card_pos (α := G))
  calc
    Nat.card (primitiveMonomialKernel (G := G) e) * Fintype.card G =
        (Fintype.card G) ^ s := primitive_monomial_kernel_card_mul e a h
    _ = (Fintype.card G) ^ (s - 1) * Fintype.card G := by
      conv_lhs => rw [← hs', pow_succ]

/-- Every output of the actual monomial has exactly the same number of
preimages. No surjectivity or uniformity premise is supplied. -/
theorem primitive_monomial_fiber_card (e a : Fin s → ℤ)
    (h : ∑ i, a i * e i = 1) (g : G) :
    (Finset.univ.filter fun x : Fin s → G => primitiveMonomialHom e x = g).card =
      (Fintype.card G) ^ (s - 1) := by
  classical
  have hc := Nat.card_congr (primitiveMonomialFiberEquiv (G := G) e a h g)
  have hf : (Finset.univ.filter fun x : Fin s → G =>
      primitiveMonomialHom e x = g).card = Nat.card (primitiveMonomialKernel (G := G) e) := by
    simpa [Nat.card_eq_fintype_card, Fintype.card_subtype] using hc
  exact hf.trans (primitive_monomial_kernel_card e a h)

/-- The actual set of tuples satisfying at least one listed relation. -/
noncomputable def primitiveRelationAssignments (E : Finset (Fin s → ℤ)) :
    Finset (Fin s → G) := by
  classical
  exact E.biUnion fun e => Finset.univ.filter fun x => primitiveMonomialHom e x = 1

theorem mem_primitiveRelationAssignments (E : Finset (Fin s → ℤ)) (x : Fin s → G) :
    x ∈ primitiveRelationAssignments E ↔
      ∃ e ∈ E, (∏ i, x i ^ e i) = 1 := by
  classical
  simp only [primitiveRelationAssignments, Finset.mem_biUnion,
    Finset.mem_filter, Finset.mem_univ, true_and]
  rfl

/-- A finite family of primitive exponent vectors gives the claimed
union count for its actual monomial zero sets. The Bezout witness is
an integer property of each listed relation, not a fiber-count premise. -/
theorem primitive_relation_union_card (E : Finset (Fin s → ℤ))
    (hE : ∀ e ∈ E, ∃ a : Fin s → ℤ, ∑ i, a i * e i = 1) :
    (primitiveRelationAssignments (G := G) E).card ≤
      E.card * (Fintype.card G) ^ (s - 1) := by
  classical
  unfold primitiveRelationAssignments
  apply Finset.card_biUnion_le.trans
  apply le_of_eq
  calc
    (∑ e ∈ E, (Finset.univ.filter fun x : Fin s → G =>
        primitiveMonomialHom e x = 1).card) =
        ∑ _e ∈ E, (Fintype.card G) ^ (s - 1) := by
      apply Finset.sum_congr rfl
      intro e he
      obtain ⟨a, ha⟩ := hE e he
      exact primitive_monomial_fiber_card e a ha 1
    _ = E.card * (Fintype.card G) ^ (s - 1) := by simp

end

#print axioms primitive_monomial_section
#print axioms primitiveMonomialSplitEquiv
#print axioms primitiveMonomialFiberEquiv
#print axioms primitive_monomial_arity_pos
#print axioms primitive_monomial_kernel_card_mul
#print axioms primitive_monomial_kernel_card
#print axioms primitive_monomial_fiber_card
#print axioms mem_primitiveRelationAssignments
#print axioms primitive_relation_union_card

end SemiprimeDiscussion
