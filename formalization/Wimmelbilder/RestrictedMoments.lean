import Wimmelbilder.SharedSeparator

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Exact recovery identities for one- and two-bit restrictions of a
    supplied finite weighted Boolean family. The additive identities apply
    in particular to natural counts and to counts reduced modulo two or
    four. No moment-acquisition algorithm or its complexity is formalized. -/

def weightedBooleanTotal {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) : R :=
  ∑ ω ∈ family, weight ω

def weightedBooleanBitCount {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (bit : Ω → Bool)
    (value : Bool) : R :=
  ∑ ω ∈ family, if bit ω = value then weight ω else 0

def weightedBooleanPairCount {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool)
    (leftValue rightValue : Bool) : R :=
  ∑ ω ∈ family,
    if left ω = leftValue ∧ right ω = rightValue then weight ω else 0

def weightedBooleanFirstMoment {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (bit : Ω → Bool) : R :=
  weightedBooleanBitCount family weight bit true

def weightedBooleanSecondMoment {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool) : R :=
  weightedBooleanPairCount family weight left right true true

/-- C₀ + Mᵢ = Z, avoiding truncated subtraction for natural counts. -/
theorem restricted_moment_zero
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (bit : Ω → Bool) :
    weightedBooleanBitCount family weight bit false +
      weightedBooleanFirstMoment family weight bit =
        weightedBooleanTotal family weight := by
  unfold weightedBooleanBitCount weightedBooleanFirstMoment weightedBooleanTotal
  unfold weightedBooleanBitCount
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω hω
  cases bit ω <;> simp

/-- C₁₀ + Mᵢⱼ = Mᵢ. -/
theorem restricted_moment_ten
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool) :
    weightedBooleanPairCount family weight left right true false +
      weightedBooleanSecondMoment family weight left right =
        weightedBooleanFirstMoment family weight left := by
  unfold weightedBooleanPairCount weightedBooleanSecondMoment
    weightedBooleanFirstMoment weightedBooleanBitCount
  unfold weightedBooleanPairCount
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω hω
  cases left ω <;> cases right ω <;> simp

/-- C₀₁ + Mᵢⱼ = Mⱼ. -/
theorem restricted_moment_zero_one
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool) :
    weightedBooleanPairCount family weight left right false true +
      weightedBooleanSecondMoment family weight left right =
        weightedBooleanFirstMoment family weight right := by
  unfold weightedBooleanPairCount weightedBooleanSecondMoment
    weightedBooleanFirstMoment weightedBooleanBitCount
  unfold weightedBooleanPairCount
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω hω
  cases left ω <;> cases right ω <;> simp

/-- C₀₀ + Mᵢ + Mⱼ = Z + Mᵢⱼ. This equality remains literal over ℕ. -/
theorem restricted_moment_zero_zero
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool) :
    weightedBooleanPairCount family weight left right false false +
      weightedBooleanFirstMoment family weight left +
      weightedBooleanFirstMoment family weight right =
        weightedBooleanTotal family weight +
          weightedBooleanSecondMoment family weight left right := by
  unfold weightedBooleanPairCount weightedBooleanSecondMoment
    weightedBooleanFirstMoment weightedBooleanBitCount weightedBooleanTotal
  unfold weightedBooleanPairCount
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro ω hω
  cases left ω <;> cases right ω <;> simp

/-- C₁₁ = Mᵢⱼ by the definition of the mixed moment. -/
theorem restricted_moment_one_one
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (left right : Ω → Bool) :
    weightedBooleanPairCount family weight left right true true =
      weightedBooleanSecondMoment family weight left right := rfl

/-- Repeating the same observed bit makes the diagonal second moment its
    first moment; the formulas do not require two distinct coordinates. -/
theorem restricted_moment_diagonal
    {Ω R : Type*} [AddCommMonoid R]
    (family : Finset Ω) (weight : Ω → R) (bit : Ω → Bool) :
    weightedBooleanSecondMoment family weight bit bit =
      weightedBooleanFirstMoment family weight bit := by
  simp [weightedBooleanSecondMoment, weightedBooleanPairCount,
    weightedBooleanFirstMoment, weightedBooleanBitCount]

private theorem boolean_joint_weight
    {R : Type*} [Semiring R] (p q : Bool) (a b : R) :
    (if p = true ∧ q = true then a * b else 0) =
      (if p = true then a else 0) * (if q = true then b else 0) := by
  cases p <;> cases q <;> simp

/-- A cross-private mixed moment contracts the two conditional first-moment
    tables over the same separator. The weights and tables are supplied. -/
theorem shared_separator_private_moment_product
    {S A B R : Type*} [CommSemiring R]
    (separators : Finset S) (leftAssignments : Finset A)
    (rightAssignments : Finset B) (f : S → A → R) (g : S → B → R)
    (leftBit : S → A → Bool) (rightBit : S → B → Bool) :
    (∑ s ∈ separators, ∑ a ∈ leftAssignments, ∑ b ∈ rightAssignments,
      if leftBit s a = true ∧ rightBit s b = true then f s a * g s b else 0) =
      ∑ s ∈ separators,
        (∑ a ∈ leftAssignments, if leftBit s a = true then f s a else 0) *
        (∑ b ∈ rightAssignments, if rightBit s b = true then g s b else 0) := by
  simp_rw [boolean_joint_weight]
  exact shared_separator_contraction separators leftAssignments rightAssignments
    (fun s a => if leftBit s a = true then f s a else 0)
    (fun s b => if rightBit s b = true then g s b else 0)

#print axioms restricted_moment_zero
#print axioms restricted_moment_ten
#print axioms restricted_moment_zero_one
#print axioms restricted_moment_zero_zero
#print axioms restricted_moment_one_one
#print axioms restricted_moment_diagonal
#print axioms shared_separator_private_moment_product

end SemiprimeDiscussion
