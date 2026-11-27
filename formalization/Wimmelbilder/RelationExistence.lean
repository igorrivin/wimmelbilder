import Mathlib.GroupTheory.OrderOfElement

namespace SemiprimeDiscussion

/-- Every element already has a positive certificate bounded by the group size.
This is an existence theorem; it does not provide a polynomial-time procedure
for finding the order or this certificate from a succinct group representation. -/
theorem positive_relation_exists {G : Type*} [LeftCancelMonoid G] [Fintype G]
    (u : G) : ∃ M : ℕ, 0 < M ∧ M ≤ Fintype.card G ∧ u ^ M = 1 := by
  exact ⟨orderOf u, (isOfFinOrder_of_finite u).orderOf_pos,
    orderOf_le_card_univ, pow_orderOf_eq_one u⟩

/-- If the group has fewer than 2^n elements, every sample has an n-bit
positive relation. Efficient acquisition, rather than existence, is the gap. -/
theorem bounded_positive_relation_exists {G : Type*} [LeftCancelMonoid G]
    [Fintype G] (u : G) (n : ℕ) (hcard : Fintype.card G < 2 ^ n) :
    ∃ M : ℕ, 0 < M ∧ M < 2 ^ n ∧ u ^ M = 1 := by
  obtain ⟨M, hpos, hbound, hpow⟩ := positive_relation_exists u
  exact ⟨M, hpos, hbound.trans_lt hcard, hpow⟩

#print axioms positive_relation_exists
#print axioms bounded_positive_relation_exists

end SemiprimeDiscussion
