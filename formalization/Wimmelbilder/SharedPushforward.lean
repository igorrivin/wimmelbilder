import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact fiber sums for a supplied separator map. The source Finset may
    already impose pins, so fibers can be empty or have unequal sizes.
    No division, invariant-source assumption, or efficient acquisition of
    the map or its fibers is needed for the contraction identity. -/

def sharedPushforward {S U R : Type*} [DecidableEq U] [AddCommMonoid R]
    (states : Finset S) (L : S → U) (a : S → R) (u : U) : R :=
  ∑ s ∈ states.filter (fun s => L s = u), a s

/-- If the right factor depends only on the supplied quotient label, the
    left factor can be summed over each fiber, even when it is not itself
    constant on that fiber. -/
theorem shared_pushforward_contraction
    {S U R : Type*} [Fintype U] [DecidableEq U] [CommSemiring R]
    (states : Finset S) (L : S → U) (a : S → R) (b : U → R) :
    (∑ s ∈ states, a s * b (L s)) =
      ∑ u, sharedPushforward states L a u * b u := by
  calc
    (∑ s ∈ states, a s * b (L s)) =
        ∑ u, ∑ s ∈ states.filter (fun s => L s = u), a s * b (L s) :=
      (Finset.sum_fiberwise states L (fun s => a s * b (L s))).symm
    _ = ∑ u, ∑ s ∈ states.filter (fun s => L s = u), a s * b u := by
      apply Finset.sum_congr rfl
      intro u hu
      apply Finset.sum_congr rfl
      intro s hs
      rw [(Finset.mem_filter.mp hs).2]
    _ = ∑ u, sharedPushforward states L a u * b u := by
      simp only [sharedPushforward, Finset.sum_mul]

/-- An invariant source weight is repeated once for every retained point
    in the fiber. This keeps pin-induced and unequal-fiber multiplicities. -/
theorem shared_pushforward_invariant
    {S U R : Type*} [DecidableEq U] [AddCommMonoid R]
    (states : Finset S) (L : S → U) (aBar : U → R) (u : U) :
    sharedPushforward states L (fun s => aBar (L s)) u =
      (states.filter (fun s => L s = u)).card • aBar u := by
  unfold sharedPushforward
  calc
    (∑ s ∈ states.filter (fun s => L s = u), aBar (L s)) =
        ∑ s ∈ states.filter (fun s => L s = u), aBar u := by
      apply Finset.sum_congr rfl
      intro s hs
      rw [(Finset.mem_filter.mp hs).2]
    _ = (states.filter (fun s => L s = u)).card • aBar u := by
      simp

/-- When both factors descend, contraction still includes the exact
    cardinality of each retained fiber; a representative alone is not enough. -/
theorem shared_pushforward_invariant_contraction
    {S U R : Type*} [Fintype U] [DecidableEq U] [CommSemiring R]
    (states : Finset S) (L : S → U) (aBar b : U → R) :
    (∑ s ∈ states, aBar (L s) * b (L s)) =
      ∑ u, ((states.filter (fun s => L s = u)).card • aBar u) * b u := by
  rw [shared_pushforward_contraction states L (fun s => aBar (L s)) b]
  simp only [shared_pushforward_invariant]

#print axioms shared_pushforward_contraction
#print axioms shared_pushforward_invariant
#print axioms shared_pushforward_invariant_contraction

end SemiprimeDiscussion
