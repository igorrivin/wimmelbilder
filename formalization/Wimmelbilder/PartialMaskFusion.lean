import Wimmelbilder.ComplementaryLiftFusion
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite partial-mask fusion. A disjoint rectangle partition isolates
the shared mask, where the checked complementary congruence identity
applies. Output coefficients are preserved pointwise. No endpoint-grid
algorithm, closure bound, or terminal evaluator is formalized here. -/

def rectangleSum {X Y R : Type*} [AddCommMonoid R]
    (K : X → Y → R) (A : Finset X) (B : Finset Y) : R :=
  ∑ x ∈ A, ∑ y ∈ B, K x y

/-- A left mask splits into the part outside another mask and their
intersection. The equality holds over any additive commutative monoid. -/
theorem rectangle_sum_split_left
    {X Y R : Type*} [DecidableEq X] [AddCommMonoid R]
    (K : X → Y → R) (A C : Finset X) (B : Finset Y) :
    rectangleSum K A B =
      rectangleSum K (A \ C) B + rectangleSum K (A ∩ C) B := by
  unfold rectangleSum
  rw [← Finset.sum_union (Finset.disjoint_sdiff_inter A C),
    Finset.sdiff_union_inter]

/-- The analogous partition on the right retains the same left variable. -/
theorem rectangle_sum_split_right
    {X Y R : Type*} [DecidableEq Y] [AddCommMonoid R]
    (K : X → Y → R) (A : Finset X) (B D : Finset Y) :
    rectangleSum K A B =
      rectangleSum K A (B \ D) + rectangleSum K A (B ∩ D) := by
  unfold rectangleSum
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro x hx
  rw [← Finset.sum_union (Finset.disjoint_sdiff_inter B D),
    Finset.sdiff_union_inter]

/-- Three disjoint rectangles partition A×B: the two remainders and the
common rectangle with C×D. This is not a product of independent counts. -/
theorem rectangle_overlap_partition
    {X Y R : Type*} [DecidableEq X] [DecidableEq Y] [AddCommMonoid R]
    (K : X → Y → R) (A C : Finset X) (B D : Finset Y) :
    rectangleSum K A B =
      rectangleSum K (A \ C) B + rectangleSum K (A ∩ C) (B \ D) +
      rectangleSum K (A ∩ C) (B ∩ D) := by
  rw [rectangle_sum_split_left K A C B,
    rectangle_sum_split_right K (A ∩ C) B D]
  exact (add_assoc _ _ _).symm

/-- Any certified replacement for the common rectangle yields the exact
five-piece partial-mask rule. Remainders stay at their original kernels. -/
theorem partial_mask_kernel_fusion
    {X Y R : Type*} [DecidableEq X] [DecidableEq Y] [AddCommMonoid R]
    (K₀ K₁ : X → Y → R) (A C : Finset X) (B D : Finset Y) (low : R)
    (hCommon : rectangleSum K₀ (A ∩ C) (B ∩ D) +
      rectangleSum K₁ (A ∩ C) (B ∩ D) = low) :
    rectangleSum K₀ A B + rectangleSum K₁ C D =
      low + rectangleSum K₀ (A \ C) B +
      rectangleSum K₀ (A ∩ C) (B \ D) +
      rectangleSum K₁ (C \ A) D +
      rectangleSum K₁ (A ∩ C) (D \ B) := by
  rw [rectangle_overlap_partition K₀ A C B D,
    rectangle_overlap_partition K₁ C A D B,
    Finset.inter_comm C A, Finset.inter_comm D B]
  calc
    _ = (rectangleSum K₀ (A ∩ C) (B ∩ D) +
          rectangleSum K₁ (A ∩ C) (B ∩ D)) +
        rectangleSum K₀ (A \ C) B +
        rectangleSum K₀ (A ∩ C) (B \ D) +
        rectangleSum K₁ (C \ A) D +
        rectangleSum K₁ (A ∩ C) (D \ B) := by ac_rfl
    _ = _ := by rw [hCommon]

/-- The actual congruence kernel used for parity counts. -/
def congruenceRectangle (M n : ℕ) (A B : Finset ℕ) : ZMod 2 :=
  rectangleSum (fun a b => if (a * b) % M = n then 1 else 0) A B

/-- Actual partial-mask congruence fusion modulo 2Q. The low term is the
fiber-parity weighted common rectangle modulo Q; no identical-mask
premise is imposed on the two parent queries. -/
theorem partial_mask_congruence_fusion
    (Q n : ℕ) (hQ : 0 < Q) (hn : n < Q)
    (A B C D : Finset ℕ) :
    congruenceRectangle (2 * Q) n A B +
      congruenceRectangle (2 * Q) (n + Q) C D =
      (∑ x : Fin Q, ∑ y : Fin Q,
        sharedPushforward (A ∩ C) (lowerResidue Q hQ) (fun _ => (1 : ZMod 2)) x *
        sharedPushforward (B ∩ D) (lowerResidue Q hQ) (fun _ => (1 : ZMod 2)) y *
        (if (x.val * y.val) % Q = n then 1 else 0)) +
      congruenceRectangle (2 * Q) n (A \ C) B +
      congruenceRectangle (2 * Q) n (A ∩ C) (B \ D) +
      congruenceRectangle (2 * Q) (n + Q) (C \ A) D +
      congruenceRectangle (2 * Q) (n + Q) (A ∩ C) (D \ B) := by
  unfold congruenceRectangle
  apply partial_mask_kernel_fusion
  have h := complementary_congruence_parity Q n hQ hn
    (A ∩ C) (B ∩ D) (fun _ => (1 : ZMod 2)) (fun _ => (1 : ZMod 2))
  simpa only [rectangleSum, one_mul] using h

/-- Partial fusion applies only on the common output support. This
function equality keeps every requested prefix answer individually. -/
theorem partial_mask_output_vectors
    {X Y P : Type*} [DecidableEq X] [DecidableEq Y]
    (K₀ K₁ : X → Y → ZMod 2) (A C : Finset X) (B D : Finset Y)
    (low : ZMod 2) (α β : P → ZMod 2)
    (hCommon : rectangleSum K₀ (A ∩ C) (B ∩ D) +
      rectangleSum K₁ (A ∩ C) (B ∩ D) = low) :
    (fun p => α p * rectangleSum K₀ A B + β p * rectangleSum K₁ C D) =
      (fun p => (α p * β p) *
        (low + rectangleSum K₀ (A \ C) B +
          rectangleSum K₀ (A ∩ C) (B \ D) +
          rectangleSum K₁ (C \ A) D +
          rectangleSum K₁ (A ∩ C) (D \ B)) +
        (α p + α p * β p) * rectangleSum K₀ A B +
        (β p + α p * β p) * rectangleSum K₁ C D) := by
  apply complementary_output_vectors
  exact (partial_mask_kernel_fusion K₀ K₁ A C B D low hCommon).symm

/-- The standard zero/one Boolean indicator, viewed in the rationals. -/
def boolChargeIndicator (x : Bool) : ℚ := if x then 1 else 0

/-- Pointwise overlap accounting. C is one upper-cell charge and D the
supplied total lower-projection charge. They need not be nonnegative for
this algebraic identity; cost interpretations require separate bounds. -/
theorem boolean_overlap_charge (x y : Bool) (C D : ℚ) :
    C * boolChargeIndicator (Bool.xor x y) +
      D * boolChargeIndicator (x && y) =
      C * (boolChargeIndicator x + boolChargeIndicator y) +
        (D - 2 * C) * boolChargeIndicator (x && y) := by
  cases x <;> cases y <;> simp [boolChargeIndicator]
  ring

/-- Finite weighted overlap law on the SAME seed. The weights, C and D
are arbitrary rationals. No normalization, nonnegativity or independence
is required for equality. A supplied charge is not an evaluator cost proof. -/
theorem finite_weighted_overlap_charge
    {Ω : Type*} (pool : Finset Ω) (weight : Ω → ℚ)
    (X Y : Ω → Bool) (C D : ℚ) :
    (∑ ω ∈ pool, weight ω *
        (C * boolChargeIndicator (Bool.xor (X ω) (Y ω)) +
          D * boolChargeIndicator (X ω && Y ω))) =
      C * ((∑ ω ∈ pool, weight ω * boolChargeIndicator (X ω)) +
        (∑ ω ∈ pool, weight ω * boolChargeIndicator (Y ω))) +
      (D - 2 * C) * (∑ ω ∈ pool,
        weight ω * boolChargeIndicator (X ω && Y ω)) := by
  calc
    _ = ∑ ω ∈ pool,
        (C * (weight ω * boolChargeIndicator (X ω)) +
          C * (weight ω * boolChargeIndicator (Y ω)) +
          (D - 2 * C) * (weight ω * boolChargeIndicator (X ω && Y ω))) := by
      apply Finset.sum_congr rfl
      intro ω hω
      rw [boolean_overlap_charge]
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum]
      ring

#print axioms rectangle_sum_split_left
#print axioms rectangle_sum_split_right
#print axioms rectangle_overlap_partition
#print axioms partial_mask_kernel_fusion
#print axioms partial_mask_congruence_fusion
#print axioms partial_mask_output_vectors
#print axioms boolean_overlap_charge
#print axioms finite_weighted_overlap_charge

end SemiprimeDiscussion
