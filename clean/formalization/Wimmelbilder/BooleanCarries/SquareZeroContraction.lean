import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Square-zero correction expansion and its finite-contraction consequence.
    The assignment set is arbitrary and may be exponentially large. The
    identities leave every base and single-insertion contraction unevaluated;
    they provide no coefficient acquisition or efficient contraction method. -/

/-- Pairwise products of distinct corrections vanish, so every term with
    two or more insertions disappears. Individual corrections need not square
    to zero because each indexed factor occurs only once. -/
theorem square_zero_product_expansion
    {I R : Type*} [DecidableEq I] [CommRing R]
    (s : Finset I) (a delta : I → R)
    (hzero : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → delta i * delta j = 0) :
    (∏ i ∈ s, (a i + delta i)) =
      (∏ i ∈ s, a i) + ∑ i ∈ s, delta i * ∏ j ∈ s.erase i, a j := by
  revert hzero
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
      intro hzero
      have hs : ∀ j ∈ s, ∀ k ∈ s, j ≠ k → delta j * delta k = 0 := by
        intro j hj k hk hjk
        exact hzero j (Finset.mem_insert_of_mem hj) k (Finset.mem_insert_of_mem hk) hjk
      have hcross : delta i * (∑ j ∈ s, delta j * ∏ k ∈ s.erase j, a k) = 0 := by
        rw [Finset.mul_sum]
        apply Finset.sum_eq_zero
        intro j hj
        have hij : i ≠ j := by intro heq; exact hi (heq ▸ hj)
        have hprod := hzero i (Finset.mem_insert_self i s) j (Finset.mem_insert_of_mem hj) hij
        rw [← mul_assoc, hprod, zero_mul]
      have hsingle :
          (∑ j ∈ s, delta j * ∏ k ∈ (insert i s).erase j, a k) =
            a i * (∑ j ∈ s, delta j * ∏ k ∈ s.erase j, a k) := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j hj
        have hij : i ≠ j := by intro heq; exact hi (heq ▸ hj)
        have hnmem : i ∉ s.erase j := fun h => hi (Finset.mem_of_mem_erase h)
        rw [Finset.erase_insert_of_ne hij, Finset.prod_insert hnmem]
        ring
      rw [Finset.prod_insert hi, ih hs, Finset.prod_insert hi,
        Finset.sum_insert hi, Finset.erase_insert hi, hsingle]
      calc
        _ = a i * (∏ j ∈ s, a j) +
            (delta i * (∏ j ∈ s, a j) +
              a i * (∑ j ∈ s, delta j * ∏ k ∈ s.erase j, a k)) +
            delta i * (∑ j ∈ s, delta j * ∏ k ∈ s.erase j, a k) := by ring
        _ = _ := by rw [hcross, add_zero]

/-- Summing the pointwise expansion gives the exact base contraction plus
    one contraction per insertion position. No independence assumptions are
    needed: all tensor entries may depend on the same complete assignment. -/
theorem square_zero_contraction_expansion
    {I Assignment R : Type*} [DecidableEq I] [CommRing R]
    (s : Finset I) (assignments : Finset Assignment)
    (a delta : I → Assignment → R)
    (hzero : ∀ omega ∈ assignments, ∀ i ∈ s, ∀ j ∈ s,
      i ≠ j → delta i omega * delta j omega = 0) :
    (∑ omega ∈ assignments, ∏ i ∈ s, (a i omega + delta i omega)) =
      (∑ omega ∈ assignments, ∏ i ∈ s, a i omega) +
        ∑ i ∈ s, ∑ omega ∈ assignments,
          delta i omega * ∏ j ∈ s.erase i, a j omega := by
  calc
    _ = ∑ omega ∈ assignments,
        ((∏ i ∈ s, a i omega) +
          ∑ i ∈ s, delta i omega * ∏ j ∈ s.erase i, a j omega) := by
      apply Finset.sum_congr rfl
      intro omega homega
      exact square_zero_product_expansion s (fun i => a i omega)
        (fun i => delta i omega) (hzero omega homega)
    _ = _ := by rw [Finset.sum_add_distrib, Finset.sum_comm]

/-- Two even corrections multiply to zero in the actual ring Z/4Z. -/
theorem zmod_four_even_product_zero (b c : ZMod 4) :
    (2 * b) * (2 * c) = 0 := by
  calc
    _ = (4 : ZMod 4) * (b * c) := by ring
    _ = 0 := by rw [show (4 : ZMod 4) = 0 from ZMod.natCast_self 4, zero_mul]

/-- Concrete precision-two contraction identity over Z/4Z. Its single
    insertion contractions are multiplied by two; no dual-number ring is
    substituted for Z/4Z, and no contraction is presumed easy to evaluate. -/
theorem zmod_four_contraction_expansion
    {I Assignment : Type*} [DecidableEq I]
    (s : Finset I) (assignments : Finset Assignment)
    (a b : I → Assignment → ZMod 4) :
    (∑ omega ∈ assignments, ∏ i ∈ s, (a i omega + 2 * b i omega)) =
      (∑ omega ∈ assignments, ∏ i ∈ s, a i omega) +
        2 * (∑ i ∈ s, ∑ omega ∈ assignments,
          b i omega * ∏ j ∈ s.erase i, a j omega) := by
  have hzero : ∀ omega ∈ assignments, ∀ i ∈ s, ∀ j ∈ s,
      i ≠ j → (2 * b i omega) * (2 * b j omega) = 0 := by
    intro omega homega i hi j hj hij
    exact zmod_four_even_product_zero (b i omega) (b j omega)
  rw [square_zero_contraction_expansion s assignments a (fun i omega => 2 * b i omega) hzero]
  simp only [Finset.mul_sum, mul_assoc]

#print axioms square_zero_product_expansion
#print axioms square_zero_contraction_expansion
#print axioms zmod_four_even_product_zero
#print axioms zmod_four_contraction_expansion

end SemiprimeDiscussion
