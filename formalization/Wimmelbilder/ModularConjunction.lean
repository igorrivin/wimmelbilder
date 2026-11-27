import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Pi

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact modular constraints on a shared assignment.

The conjunction uses the same two natural numbers, or the same assignment,
in every component. The product-coefficient-ring theorem is a different
identity: contraction in that ring computes componentwise contractions.
Neither identity supplies an efficient contraction algorithm, a probability
law, or independence of modular solution sets.
-/

/-- Two coprime modular constraints on the same values combine exactly. -/
theorem shared_modular_conjunction {r s x y : ℕ} (hrs : Nat.Coprime r s) :
    (Nat.ModEq r x y ∧ Nat.ModEq s x y) ↔ Nat.ModEq (r * s) x y :=
  Nat.modEq_and_modEq_iff_modEq_mul hrs

/-- Congruence is equality when both nonnegative values are below a bound
    no larger than the modulus. -/
theorem modular_equality_no_overflow {x y B M : ℕ}
    (hx : x < B) (hy : y < B) (hBM : B ≤ M) :
    Nat.ModEq M x y ↔ x = y := by
  change x % M = y % M ↔ x = y
  rw [Nat.mod_eq_of_lt (lt_of_lt_of_le hx hBM),
    Nat.mod_eq_of_lt (lt_of_lt_of_le hy hBM)]

/-- The exact coprime conjunction plus an explicit no-overflow bound. -/
theorem shared_modular_conjunction_no_overflow {r s x y B : ℕ}
    (hrs : Nat.Coprime r s) (hx : x < B) (hy : y < B)
    (hB : B ≤ r * s) :
    (Nat.ModEq r x y ∧ Nat.ModEq s x y) ↔ x = y :=
  (shared_modular_conjunction hrs).trans
    (modular_equality_no_overflow hx hy hB)

/-- Coprimality with each member gives coprimality with their finite product. -/
theorem modular_coprime_product_right
    {I : Type*} [DecidableEq I] (indices : Finset I) (modulus : I → ℕ)
    (r : ℕ) (hcop : ∀ i ∈ indices, Nat.Coprime r (modulus i)) :
    Nat.Coprime r (∏ i ∈ indices, modulus i) := by
  revert hcop
  induction indices using Finset.induction_on with
  | empty =>
      intro hcop
      simp
  | @insert i indices hi ih =>
      intro hcop
      rw [Finset.prod_insert hi]
      exact (hcop i (Finset.mem_insert_self i indices)).mul_right
        (ih fun j hj => hcop j (Finset.mem_insert_of_mem hj))

/-- Several pairwise coprime moduli constrain one shared pair of values.
    This includes the empty family, whose product is one. -/
theorem shared_modular_family_conjunction
    {I : Type*} [DecidableEq I] (indices : Finset I) (modulus : I → ℕ)
    (hcop : ∀ i ∈ indices, ∀ j ∈ indices,
      i ≠ j → Nat.Coprime (modulus i) (modulus j))
    (x y : ℕ) :
    (∀ i ∈ indices, Nat.ModEq (modulus i) x y) ↔
      Nat.ModEq (∏ i ∈ indices, modulus i) x y := by
  revert hcop
  induction indices using Finset.induction_on with
  | empty =>
      intro hcop
      simp [Nat.ModEq, Nat.mod_one]
  | @insert i indices hi ih =>
      intro hcop
      have hrest : ∀ a ∈ indices, ∀ b ∈ indices,
          a ≠ b → Nat.Coprime (modulus a) (modulus b) := by
        intro a ha b hb hab
        exact hcop a (Finset.mem_insert_of_mem ha)
          b (Finset.mem_insert_of_mem hb) hab
      have hiprod : Nat.Coprime (modulus i) (∏ j ∈ indices, modulus j) := by
        apply modular_coprime_product_right
        intro j hj
        exact hcop i (Finset.mem_insert_self i indices)
          j (Finset.mem_insert_of_mem hj) (ne_of_mem_of_not_mem hj hi).symm
      rw [Finset.prod_insert hi,
        ← Nat.modEq_and_modEq_iff_modEq_mul hiprod]
      simp only [Finset.forall_mem_insert]
      rw [ih hrest]

/-- The finite conjunction is equality once its product modulus covers
    the entire possible value range. -/
theorem shared_modular_family_no_overflow
    {I : Type*} [DecidableEq I] (indices : Finset I) (modulus : I → ℕ)
    (hcop : ∀ i ∈ indices, ∀ j ∈ indices,
      i ≠ j → Nat.Coprime (modulus i) (modulus j))
    {x y B : ℕ} (hx : x < B) (hy : y < B)
    (hB : B ≤ ∏ i ∈ indices, modulus i) :
    (∀ i ∈ indices, Nat.ModEq (modulus i) x y) ↔ x = y :=
  (shared_modular_family_conjunction indices modulus hcop x y).trans
    (modular_equality_no_overflow hx hy hB)

/-- Filtering the same finite assignment pool by all modular constraints
    gives precisely its equality solutions under the stated bounds. -/
theorem shared_modular_solution_filter
    {Ω I : Type*} [DecidableEq Ω] [DecidableEq I]
    (assignments : Finset Ω) (indices : Finset I) (modulus : I → ℕ)
    (f g : Ω → ℕ) (B : ℕ)
    (hcop : ∀ i ∈ indices, ∀ j ∈ indices,
      i ≠ j → Nat.Coprime (modulus i) (modulus j))
    (hf : ∀ ω ∈ assignments, f ω < B)
    (hg : ∀ ω ∈ assignments, g ω < B)
    (hB : B ≤ ∏ i ∈ indices, modulus i) :
    assignments.filter (fun ω => ∀ i ∈ indices, Nat.ModEq (modulus i) (f ω) (g ω)) =
      assignments.filter (fun ω => f ω = g ω) := by
  ext ω
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨hω, hmods⟩
    exact ⟨hω, (shared_modular_family_no_overflow indices modulus hcop
      (hf ω hω) (hg ω hω) hB).mp hmods⟩
  · rintro ⟨hω, heq⟩
    exact ⟨hω, (shared_modular_family_no_overflow indices modulus hcop
      (hf ω hω) (hg ω hω) hB).mpr heq⟩

/-- The actual shared-assignment indicator contraction counts the
    conjunction. It is not the product of separately contracted counts. -/
theorem shared_modular_indicator_contraction
    {Ω R : Type*} [CommSemiring R]
    (assignments : Finset Ω) (f g : Ω → ℕ) (r s B : ℕ)
    (hrs : Nat.Coprime r s)
    (hf : ∀ ω ∈ assignments, f ω < B)
    (hg : ∀ ω ∈ assignments, g ω < B) (hB : B ≤ r * s) :
    (∑ ω ∈ assignments,
      (if Nat.ModEq r (f ω) (g ω) then (1 : R) else 0) *
      (if Nat.ModEq s (f ω) (g ω) then (1 : R) else 0)) =
      ∑ ω ∈ assignments, if f ω = g ω then (1 : R) else 0 := by
  apply Finset.sum_congr rfl
  intro ω hω
  have heq := shared_modular_conjunction_no_overflow hrs
    (hf ω hω) (hg ω hω) hB
  by_cases hr : Nat.ModEq r (f ω) (g ω)
  · by_cases hs : Nat.ModEq s (f ω) (g ω)
    · simp only [ite_eq_left hr, ite_eq_left hs,
        ite_eq_left (heq.mp ⟨hr, hs⟩), one_mul]
    · have hne : f ω ≠ g ω := fun h => hs (heq.mpr h).2
      simp [hr, hs, hne]
  · have hne : f ω ≠ g ω := fun h => hr (heq.mpr h).1
    simp [hr, hne]

/-- A contraction over a product coefficient ring is exactly the pair
    of its coordinate contractions, with the same assignment and vertex
    indexing. This theorem is not a conjunction of Boolean constraints. -/
theorem product_ring_contraction_componentwise
    {Ω V R S : Type*} [CommSemiring R] [CommSemiring S]
    (assignments : Finset Ω) (vertices : Finset V)
    (tensor : Ω → V → R × S) :
    (∑ ω ∈ assignments, ∏ v ∈ vertices, tensor ω v) =
      (∑ ω ∈ assignments, ∏ v ∈ vertices, (tensor ω v).1,
       ∑ ω ∈ assignments, ∏ v ∈ vertices, (tensor ω v).2) := by
  apply Prod.ext <;> simp only [Prod.fst_sum, Prod.snd_sum,
    Prod.fst_prod, Prod.snd_prod]

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.shared_modular_family_no_overflow
#print axioms SemiprimeDiscussion.shared_modular_solution_filter
#print axioms SemiprimeDiscussion.shared_modular_indicator_contraction
#print axioms SemiprimeDiscussion.product_ring_contraction_componentwise
