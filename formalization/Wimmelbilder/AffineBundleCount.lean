import Wimmelbilder.AffineFiberParity
import Wimmelbilder.SharedPushforward

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Rank-free counting of an implicitly supplied equal-weight affine
    bundle. Quotient exactness is an explicit hypothesis. The kernel
    cardinality retains repeated right-hand sides; replacing it by one
    would in general be incorrect. Computing a quotient, acquiring a
    compact bundle, and the binary rank-nullity formula are not formalized
    by these theorems. -/

variable {V W U : Type*} [AddCommGroup V] [AddCommGroup W]
  [AddCommGroup U]

/-- A supplied exact quotient decides whether a target fiber is empty.
    Otherwise its cardinality is exactly the cardinality of the kernel.
    For additive maps, hExact is the pointwise form of ker Q = range B. -/
theorem affine_bundle_fiber_card [DecidableEq U]
    (B : V →+ W) (Q : W →+ U)
    (hExact : ∀ t : W, Q t = 0 ↔ ∃ σ : V, B σ = t) (t : W) :
    Nat.card {σ : V // B σ = t} =
      if Q t = 0 then Nat.card B.ker else 0 := by
  classical
  by_cases ht : Q t = 0
  · obtain ⟨σ, hσ⟩ := (hExact t).mp ht
    have h := affine_fiber_card_of_point B 0 t σ (by simpa using hσ)
    simpa only [affineSolutionFiber, add_zero, ht, ite_true] using h
  · have : IsEmpty {σ : V // B σ = t} :=
      ⟨fun σ => ht ((hExact t).mpr ⟨σ.val, σ.property⟩)⟩
    simp only [ht, ite_false]
    exact Nat.card_eq_zero.mpr (Or.inl inferInstance)

/-- Every supplied bundle parameter contributes the same natural weight.
    All repeated right-hand sides are counted, through the kernel factor. -/
theorem affine_bundle_weighted_sum [Fintype V] [DecidableEq W]
    [DecidableEq U] (B : V →+ W) (Q : W →+ U)
    (hExact : ∀ t : W, Q t = 0 ↔ ∃ σ : V, B σ = t)
    (t : W) (weight : ℕ) :
    (∑ σ : V, if B σ = t then weight else 0) =
      if Q t = 0 then Nat.card B.ker * weight else 0 := by
  classical
  have hsum : (∑ σ : V, if B σ = t then weight else 0) =
      Nat.card {σ : V // B σ = t} * weight := by
    rw [Nat.card_eq_fintype_card, Fintype.card_subtype]
    rw [← Finset.sum_filter]
    simp
  rw [hsum, affine_bundle_fiber_card B Q hExact t]
  by_cases ht : Q t = 0 <;> simp [ht]

/-- An arbitrary supplied target map may depend on an assignment. The
    identity applies pointwise, without enumerating the bundle parameters. -/
theorem affine_bundle_target_pullback {X : Type*}
    [Fintype V] [DecidableEq W] [DecidableEq U]
    (B : V →+ W) (Q : W →+ U)
    (hExact : ∀ t : W, Q t = 0 ↔ ∃ σ : V, B σ = t)
    (target : X → W) (x : X) (weight : ℕ) :
    (∑ σ : V, if B σ = target x then weight else 0) =
      if Q (target x) = 0 then Nat.card B.ker * weight else 0 :=
  affine_bundle_weighted_sum B Q hExact (target x) weight

#print axioms affine_bundle_fiber_card
#print axioms affine_bundle_weighted_sum
#print axioms affine_bundle_target_pullback

end SemiprimeDiscussion
