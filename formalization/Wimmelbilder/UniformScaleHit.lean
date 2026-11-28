import Wimmelbilder.InverseInvolutionParity
import Mathlib.Algebra.Field.Rat

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact eligible-scale counting.  The equivalence is algebraic and does
not require finiteness.  Uniform probabilities below are explicit rational
cardinality ratios for finite groups, not a running-time or sampling theorem. -/

abbrev scaleProductSolutions {G : Type*} [CommGroup G]
    (A B : Set G) (N : G) :=
  {xy : G × G // xy.1 ∈ A ∧ xy.2 ∈ B ∧ xy.1 * xy.2 = N}

abbrev eligibleScale {G : Type*} [CommGroup G]
    (A B : Set G) (a b : G) :=
  {c : G // c * a ∈ B ∧ c⁻¹ * b ∈ A}

/-- For a supplied product pair, eligible scales correspond to every
solution in the rectangle, via c ↦ (c⁻¹*b,c*a), inverse (x,y) ↦ y*a⁻¹. -/
def eligibleScaleEquiv {G : Type*} [CommGroup G]
    (A B : Set G) (N a b : G) (hab : a * b = N) :
    eligibleScale A B a b ≃ scaleProductSolutions A B N where
  toFun c := ⟨(c.val⁻¹ * b, c.val * a), c.property.2, c.property.1, by
    calc
      (c.val⁻¹ * b) * (c.val * a) = (c.val⁻¹ * c.val) * (a * b) := by ac_rfl
      _ = N := by simp [hab]⟩
  invFun xy := ⟨xy.val.2 * a⁻¹, by
    constructor
    · simpa only [mul_assoc, inv_mul_cancel, mul_one] using xy.property.2.1
    · have heq : xy.val.1 * xy.val.2 = a * b := xy.property.2.2.trans hab.symm
      have hfirst : (xy.val.2 * a⁻¹)⁻¹ * b = xy.val.1 := by
        calc
          (xy.val.2 * a⁻¹)⁻¹ * b = (a * b) * xy.val.2⁻¹ := by
            simp only [mul_inv_rev, inv_inv]
            ac_rfl
          _ = (xy.val.1 * xy.val.2) * xy.val.2⁻¹ := by rw [heq]
          _ = xy.val.1 := by simp only [mul_assoc, mul_inv_cancel, mul_one]
      rw [hfirst]
      exact xy.property.1⟩
  left_inv := by
    intro c
    apply Subtype.ext
    change (c.val * a) * a⁻¹ = c.val
    simp only [mul_assoc, mul_inv_cancel, mul_one]
  right_inv := by
    intro xy
    apply Subtype.ext
    apply Prod.ext
    · change (xy.val.2 * a⁻¹)⁻¹ * b = xy.val.1
      have heq : xy.val.1 * xy.val.2 = a * b := xy.property.2.2.trans hab.symm
      calc
        (xy.val.2 * a⁻¹)⁻¹ * b = (a * b) * xy.val.2⁻¹ := by
          simp only [mul_inv_rev, inv_inv]
          ac_rfl
        _ = (xy.val.1 * xy.val.2) * xy.val.2⁻¹ := by rw [heq]
        _ = xy.val.1 := by simp only [mul_assoc, mul_inv_cancel, mul_one]
    · change (xy.val.2 * a⁻¹) * a = xy.val.2
      simp only [mul_assoc, inv_mul_cancel, mul_one]

theorem eligible_scale_card {G : Type*} [CommGroup G]
    (A B : Set G) (N a b : G) (hab : a * b = N) :
    Nat.card (eligibleScale A B a b) = Nat.card (scaleProductSolutions A B N) :=
  Nat.card_congr (eligibleScaleEquiv A B N a b hab)

/-- An incidence is a solution edge together with a scale whose root block
contains it.  This uses the eligibility predicate; the block identity below
connects it to actual rectangle membership. -/
abbrev scaleEdgeIncidences {G : Type*} [CommGroup G]
    (A B : Set G) (N : G) :=
  Σ edge : scaleProductSolutions A B N,
    eligibleScale A B edge.val.1 edge.val.2

def scaleEdgeIncidencesEquiv {G : Type*} [CommGroup G]
    (A B : Set G) (N : G) :
    scaleEdgeIncidences A B N ≃
      scaleProductSolutions A B N × scaleProductSolutions A B N :=
  Equiv.sigmaEquivProdOfEquiv fun edge =>
    eligibleScaleEquiv A B N edge.val.1 edge.val.2 edge.property.2.2

/-- The exact total incidence count is C², before dividing by the number
of possible scales.  No independence of different solution edges is used. -/
theorem scale_edge_incidence_card {G : Type*} [CommGroup G]
    (A B : Set G) (N : G) :
    Nat.card (scaleEdgeIncidences A B N) =
      Nat.card (scaleProductSolutions A B N) ^ 2 := by
  rw [Nat.card_congr (scaleEdgeIncidencesEquiv A B N), Nat.card_prod, pow_two]

/-- The finite uniform scale's hit probability for one fixed edge. -/
theorem uniform_scale_edge_mass {G : Type*} [CommGroup G] [Finite G]
    (A B : Set G) (N a b : G) (hab : a * b = N) :
    (Nat.card (eligibleScale A B a b) : ℚ) / (Nat.card G : ℚ) =
      (Nat.card (scaleProductSolutions A B N) : ℚ) / (Nat.card G : ℚ) := by
  rw [eligible_scale_card A B N a b hab]

/-- Cardinality-ratio form of the expected number of enclosed edges. -/
theorem uniform_scale_incidence_mass {G : Type*} [CommGroup G] [Finite G]
    (A B : Set G) (N : G) :
    (Nat.card (scaleEdgeIncidences A B N) : ℚ) / (Nat.card G : ℚ) =
      (Nat.card (scaleProductSolutions A B N) : ℚ) ^ 2 / (Nat.card G : ℚ) := by
  rw [scale_edge_incidence_card]
  simp only [Nat.cast_pow]

theorem uniform_scale_single_edge_mass {G : Type*} [CommGroup G] [Finite G]
    (A B : Set G) (N a b : G) (hab : a * b = N)
    (hone : Nat.card (scaleProductSolutions A B N) = 1) :
    (Nat.card (eligibleScale A B a b) : ℚ) / (Nat.card G : ℚ) =
      1 / (Nat.card G : ℚ) := by
  rw [eligible_scale_card A B N a b hab, hone]
  rfl

def scaleRootMask {G : Type*} [CommGroup G] [DecidableEq G]
    (A B : Finset G) (c : G) : Finset G :=
  A.filter (fun x => c * x ∈ B)

/-- On an original rectangle edge, root-block membership is precisely
eligibility.  This statement does not reveal either individual edge. -/
theorem scale_root_block_membership {G : Type*} [CommGroup G] [DecidableEq G]
    (A B : Finset G) (a b c : G) (ha : a ∈ A) (hb : b ∈ B) :
    (a ∈ scaleRootMask A B c ∧
      b ∈ (scaleRootMask A B c).image (fun x => c * x)) ↔
      c * a ∈ B ∧ c⁻¹ * b ∈ A := by
  rw [inverse_scaled_set_membership]
  simp [scaleRootMask, ha, hb]

/-- The enclosed inverse-edge parity is read by masked square roots.
It is separate from the total number of edges enclosed by a scale. -/
theorem scale_root_block_parity {G : Type*} [CommGroup G] [DecidableEq G]
    (A B : Finset G) (c N : G) :
    (((scaleRootMask A B c).filter (fun a =>
      inversePartner N a ∈ (scaleRootMask A B c).image (fun x => c * x))).card :
        ZMod 2) =
      (((scaleRootMask A B c).filter (fun a => a ^ 2 = c⁻¹ * N)).card : ZMod 2) :=
  inverse_scaled_intersection_square_parity (scaleRootMask A B c) c N

#print axioms eligibleScaleEquiv
#print axioms eligible_scale_card
#print axioms scaleEdgeIncidencesEquiv
#print axioms scale_edge_incidence_card
#print axioms uniform_scale_edge_mass
#print axioms uniform_scale_incidence_mass
#print axioms uniform_scale_single_edge_mass
#print axioms scale_root_block_membership
#print axioms scale_root_block_parity

end SemiprimeDiscussion
