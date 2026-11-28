import Wimmelbilder.AffineFiberParity

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Pair cancellation for a finite set and an involution. The set need
    not itself be invariant: its intersection with its inverse image is.
    The inverse-map specialization is in a supplied commutative group,
    so all members are already units. This is not an interval-count
    acquisition theorem. -/

/-- On an invariant finite set, all nonfixed involution orbits cancel
    in parity. -/
theorem invariant_involution_fixed_parity
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x)
    (hclosed : ∀ x ∈ S, g x ∈ S) :
    (S.card : ZMod 2) = ((S.filter (fun x => g x = x)).card : ZMod 2) := by
  let T := S.filter (fun x => g x ≠ x)
  have hzero : (T.card : ZMod 2) = 0 := by
    have hsum := Finset.sum_involution (s := T) (f := fun _ : X => (1 : ZMod 2))
      (fun x _ => g x)
      (fun _ _ => CharTwo.add_self_eq_zero (1 : ZMod 2))
      (fun x hx _ => (Finset.mem_filter.mp hx).2)
      (fun x hx => by
        have hxS := (Finset.mem_filter.mp hx).1
        have hxN := (Finset.mem_filter.mp hx).2
        apply Finset.mem_filter.mpr
        refine ⟨hclosed x hxS, ?_⟩
        intro h
        have heq : x = g x := (hinv x).symm.trans h
        exact hxN heq.symm)
      (fun x _ => hinv x)
    simpa using hsum
  have hcard := Finset.card_filter_add_card_filter_not (s := S) (fun x => g x = x)
  have hcast := congrArg (fun n : ℕ => (n : ZMod 2)) hcard
  rw [Nat.cast_add] at hcast
  change ((S.filter (fun x => g x = x)).card : ZMod 2) + (T.card : ZMod 2) =
    (S.card : ZMod 2) at hcast
  rw [hzero, add_zero] at hcast
  exact hcast.symm

/-- Restricting both ends to an arbitrary supplied finite set leaves
    exactly its fixed-point parity, even if g does not preserve S. -/
theorem involution_intersection_parity
    {X : Type*} [DecidableEq X] (S : Finset X) (g : X → X)
    (hinv : ∀ x, g (g x) = x) :
    ((S.filter (fun x => g x ∈ S)).card : ZMod 2) =
      ((S.filter (fun x => g x = x)).card : ZMod 2) := by
  have hclosed : ∀ x ∈ S.filter (fun x => g x ∈ S),
      g x ∈ S.filter (fun x => g x ∈ S) := by
    intro x hx
    obtain ⟨hxS, hgS⟩ := Finset.mem_filter.mp hx
    exact Finset.mem_filter.mpr ⟨hgS, by simpa only [hinv x] using hxS⟩
  have h := invariant_involution_fixed_parity
    (S.filter (fun x => g x ∈ S)) g hinv hclosed
  have hfixed : (S.filter (fun x => g x ∈ S)).filter (fun x => g x = x) =
      S.filter (fun x => g x = x) := by
    ext x
    simp only [Finset.mem_filter]
    constructor
    · exact fun h => ⟨h.1.1, h.2⟩
    · intro hx
      exact ⟨⟨hx.1, by simpa only [hx.2] using hx.1⟩, hx.2⟩
  rw [hfixed] at h
  exact h

def inversePartner {G : Type*} [CommGroup G] (target a : G) : G :=
  target * a⁻¹

theorem inverse_partner_involution {G : Type*} [CommGroup G] (target a : G) :
    inversePartner target (inversePartner target a) = a := by
  simp [inversePartner]

theorem inverse_partner_fixed_iff {G : Type*} [CommGroup G] (target a : G) :
    inversePartner target a = a ↔ a ^ 2 = target := by
  constructor
  · intro h
    have hmul := congrArg (fun z : G => z * a) h
    simpa only [inversePartner, mul_assoc, inv_mul_cancel, mul_one, pow_two] using hmul.symm
  · intro h
    have hmul := congrArg (fun z : G => z * a⁻¹) h
    simpa only [inversePartner, pow_two, mul_assoc, mul_inv_cancel, mul_one] using hmul.symm

/-- For a supplied unit group, an inverse-image intersection is counted
    in parity by its square roots that remain in the same finite set.
    Taking target=u⁻¹*N gives the scaled inverse-map instance. -/
theorem inverse_intersection_square_parity
    {G : Type*} [CommGroup G] [DecidableEq G]
    (S : Finset G) (target : G) :
    ((S.filter (fun a => inversePartner target a ∈ S)).card : ZMod 2) =
      ((S.filter (fun a => a ^ 2 = target)).card : ZMod 2) := by
  simpa only [inverse_partner_fixed_iff] using
    involution_intersection_parity S (inversePartner target)
      (inverse_partner_involution target)

/-- Membership in a translated target set is tested by pulling back
    through that same group element. -/
theorem inverse_scaled_set_membership
    {G : Type*} [CommGroup G] [DecidableEq G]
    (S : Finset G) (u a : G) :
    a ∈ S.image (fun b => u * b) ↔ u⁻¹ * a ∈ S := by
  constructor
  · intro h
    obtain ⟨b, hb, heq⟩ := Finset.mem_image.mp h
    rw [← heq]
    simpa using hb
  · intro h
    exact Finset.mem_image.mpr ⟨u⁻¹ * a, h, by simp⟩

/-- The actual scaled-target instance: inverse image of u*S inside S
    has the parity of roots a²=u⁻¹*N that are still in S. -/
theorem inverse_scaled_intersection_square_parity
    {G : Type*} [CommGroup G] [DecidableEq G]
    (S : Finset G) (u N : G) :
    ((S.filter (fun a => inversePartner N a ∈ S.image (fun b => u * b))).card :
      ZMod 2) = ((S.filter (fun a => a ^ 2 = u⁻¹ * N)).card : ZMod 2) := by
  have hsets : S.filter (fun a => inversePartner N a ∈ S.image (fun b => u * b)) =
      S.filter (fun a => inversePartner (u⁻¹ * N) a ∈ S) := by
    ext a
    simp only [Finset.mem_filter, inverse_scaled_set_membership, inversePartner, mul_assoc]
  rw [hsets]
  exact inverse_intersection_square_parity S (u⁻¹ * N)

#print axioms invariant_involution_fixed_parity
#print axioms involution_intersection_parity
#print axioms inverse_partner_involution
#print axioms inverse_partner_fixed_iff
#print axioms inverse_intersection_square_parity
#print axioms inverse_scaled_set_membership
#print axioms inverse_scaled_intersection_square_parity

end SemiprimeDiscussion
