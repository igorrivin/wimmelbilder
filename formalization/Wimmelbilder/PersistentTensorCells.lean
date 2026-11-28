import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual finite address sets for retained rows in an append-only tensor
    basis. This certifies the allocation telescope, not an implementation
    of Gaussian elimination or acquisition of functional coordinates. -/

def tensorCoefficientCells {E B : Type*} (rows : Finset E) (basis : Finset B) :
    Finset (E × (B × B)) := rows.product (basis.product basis)

theorem tensor_coefficient_cells_card
    {E B : Type*} (rows : Finset E) (basis : Finset B) :
    (tensorCoefficientCells rows basis).card = rows.card * basis.card ^ 2 := by
  simp only [tensorCoefficientCells, Finset.product_eq_sprod, Finset.card_product, pow_two]

theorem tensor_coefficient_cells_mono
    {E B : Type*} {rows rows' : Finset E} {basis basis' : Finset B}
    (hr : rows ⊆ rows') (hb : basis ⊆ basis') :
    tensorCoefficientCells rows basis ⊆ tensorCoefficientCells rows' basis' :=
  Finset.product_subset_product hr (Finset.product_subset_product hb hb)

/-- New addresses are exactly old rows at new tensor coordinates, together
with new rows at all current tensor coordinates. -/
theorem new_tensor_coefficient_cells_split
    {E B : Type*} [DecidableEq E] [DecidableEq B]
    {rows rows' : Finset E} (basis basis' : Finset B) (hr : rows ⊆ rows') :
    tensorCoefficientCells rows' basis' \ tensorCoefficientCells rows basis =
      rows.product ((basis'.product basis') \ (basis.product basis)) ∪
        (rows' \ rows).product (basis'.product basis') := by
  ext x
  simp only [tensorCoefficientCells, Finset.product_eq_sprod, Finset.mem_sdiff, Finset.mem_product,
    Finset.mem_union]
  constructor
  · rintro ⟨⟨he, hp⟩, hold⟩
    by_cases hx : x.1 ∈ rows
    · exact Or.inl ⟨hx, hp, fun h => hold ⟨hx, h⟩⟩
    · exact Or.inr ⟨⟨he, hx⟩, hp⟩
  · rintro (⟨he, hp, hold⟩ | ⟨⟨he, hold⟩, hp⟩)
    · exact ⟨⟨hr he, hp⟩, fun h => hold h.2⟩
    · exact ⟨⟨he, hp⟩, fun h => hold h.1⟩

theorem new_tensor_coefficient_cells_card
    {E B : Type*} [DecidableEq E] [DecidableEq B]
    {rows rows' : Finset E} (basis basis' : Finset B) (hr : rows ⊆ rows') :
    (tensorCoefficientCells rows' basis' \ tensorCoefficientCells rows basis).card =
      rows.card * ((basis'.product basis') \ (basis.product basis)).card +
        (rows' \ rows).card * basis'.card ^ 2 := by
  have hd : Disjoint
      (rows.product ((basis'.product basis') \ (basis.product basis)))
      ((rows' \ rows).product (basis'.product basis')) := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    exact (Finset.mem_sdiff.mp (Finset.mem_product.mp hy).1).2
      (Finset.mem_product.mp hx).1
  rw [new_tensor_coefficient_cells_split basis basis' hr, Finset.card_union_of_disjoint hd]
  simp only [Finset.product_eq_sprod, Finset.card_product, pow_two]

theorem new_tensor_coefficient_cells_add_old
    {E B : Type*} [DecidableEq E] [DecidableEq B]
    {rows rows' : Finset E} {basis basis' : Finset B}
    (hr : rows ⊆ rows') (hb : basis ⊆ basis') :
    (tensorCoefficientCells rows' basis' \ tensorCoefficientCells rows basis).card +
      rows.card * basis.card ^ 2 = rows'.card * basis'.card ^ 2 := by
  simpa only [tensor_coefficient_cells_card] using
    Finset.card_sdiff_add_card_eq_card (tensor_coefficient_cells_mono hr hb)

/-- Every coefficient address is acquired once over an actual nested trace. -/
theorem persistent_tensor_cell_telescope
    {E B : Type*} [DecidableEq E] [DecidableEq B]
    (rows : ℕ → Finset E) (basis : ℕ → Finset B)
    (hr : ∀ i, rows i ⊆ rows (i+1)) (hb : ∀ i, basis i ⊆ basis (i+1))
    (n : ℕ) :
    (∑ i ∈ Finset.range n,
      (tensorCoefficientCells (rows (i+1)) (basis (i+1)) \
        tensorCoefficientCells (rows i) (basis i)).card) +
      (rows 0).card * (basis 0).card ^ 2 =
        (rows n).card * (basis n).card ^ 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ]
      have hs := new_tensor_coefficient_cells_add_old (hr n) (hb n)
      omega

/-- Separate per-stage acquisition charges stay in the ledger. Only the
actual fresh-cell part amortizes to one final joint size. -/
theorem persistent_tensor_cell_cost_bound
    {E B : Type*} [DecidableEq E] [DecidableEq B]
    (rows : ℕ → Finset E) (basis : ℕ → Finset B)
    (hr : ∀ i, rows i ⊆ rows (i+1)) (hb : ∀ i, basis i ⊆ basis (i+1))
    (cost acquisition : ℕ → ℕ) (unit n : ℕ)
    (hcost : ∀ i ∈ Finset.range n, cost i ≤ acquisition i + unit *
      (tensorCoefficientCells (rows (i+1)) (basis (i+1)) \
        tensorCoefficientCells (rows i) (basis i)).card) :
    (∑ i ∈ Finset.range n, cost i) + unit * ((rows 0).card * (basis 0).card ^ 2) ≤
      (∑ i ∈ Finset.range n, acquisition i) +
        unit * ((rows n).card * (basis n).card ^ 2) := by
  have hs := Finset.sum_le_sum hcost
  have ht := persistent_tensor_cell_telescope rows basis hr hb n
  calc
    (∑ i ∈ Finset.range n, cost i) + unit * ((rows 0).card * (basis 0).card ^ 2) ≤
        Finset.sum (Finset.range n) (fun i => acquisition i + unit *
          (tensorCoefficientCells (rows (i+1)) (basis (i+1)) \
            tensorCoefficientCells (rows i) (basis i)).card) +
          unit * ((rows 0).card * (basis 0).card ^ 2) :=
      Nat.add_le_add_right hs _
    _ = (∑ i ∈ Finset.range n, acquisition i) +
        unit * ((rows n).card * (basis n).card ^ 2) := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, Nat.add_assoc,
        ← Nat.mul_add, ht]

#print axioms tensor_coefficient_cells_card
#print axioms tensor_coefficient_cells_mono
#print axioms new_tensor_coefficient_cells_split
#print axioms new_tensor_coefficient_cells_card
#print axioms new_tensor_coefficient_cells_add_old
#print axioms persistent_tensor_cell_telescope
#print axioms persistent_tensor_cell_cost_bound

end SemiprimeDiscussion
