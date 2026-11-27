import Mathlib.Logic.Equiv.Set

namespace SemiprimeDiscussion

/-! Equality partitions and their occupied-image pairing. These statements
    hold for arbitrary index and value types; they formalize no counting,
    independence, probability, or arithmetic factor-detection law. -/

/-- No pair of indices has equality in exactly one coordinate precisely when
    the two coordinate maps induce the same equality relation. -/
theorem no_one_coordinate_collision_iff
    {I A B : Type*} (x : I → A) (y : I → B) :
    (¬ ∃ i j, (x i = x j ∧ y i ≠ y j) ∨ (x i ≠ x j ∧ y i = y j)) ↔
      ∀ i j, x i = x j ↔ y i = y j := by
  constructor
  · intro h i j
    constructor
    · intro hx
      by_contra hy
      exact h ⟨i, j, Or.inl ⟨hx, hy⟩⟩
    · intro hy
      by_contra hx
      exact h ⟨i, j, Or.inr ⟨hx, hy⟩⟩
  · intro h hex
    obtain ⟨i, j, hpair⟩ := hex
    rcases hpair with ⟨hx, hy⟩ | ⟨hx, hy⟩
    · exact hy ((h i j).mp hx)
    · exact hx ((h i j).mpr hy)

/-- The occupied support of the paired observations, with repetitions removed. -/
abbrev equalitySupport {I A B : Type*} (x : I → A) (y : I → B) :=
  Set.range (fun i => (x i, y i))

/-- First projection from occupied paired support to the occupied first image. -/
def equalitySupportFirst {I A B : Type*} (x : I → A) (y : I → B) :
    equalitySupport x y → Set.range x := fun z =>
  ⟨z.val.1, by
    obtain ⟨i, hi⟩ := z.property
    exact ⟨i, congrArg Prod.fst hi⟩⟩

/-- Second projection from occupied paired support to the occupied second image. -/
def equalitySupportSecond {I A B : Type*} (x : I → A) (y : I → B) :
    equalitySupport x y → Set.range y := fun z =>
  ⟨z.val.2, by
    obtain ⟨i, hi⟩ := z.property
    exact ⟨i, congrArg Prod.snd hi⟩⟩

theorem equalitySupportFirst_surjective
    {I A B : Type*} (x : I → A) (y : I → B) :
    Function.Surjective (equalitySupportFirst x y) := by
  rintro ⟨a, i, rfl⟩
  exact ⟨⟨(x i, y i), ⟨i, rfl⟩⟩, rfl⟩

theorem equalitySupportSecond_surjective
    {I A B : Type*} (x : I → A) (y : I → B) :
    Function.Surjective (equalitySupportSecond x y) := by
  rintro ⟨b, i, rfl⟩
  exact ⟨⟨(x i, y i), ⟨i, rfl⟩⟩, rfl⟩

/-- The first support projection is injective iff equality in the first
    coordinate forces equality in the second coordinate. -/
theorem equalitySupportFirst_injective_iff
    {I A B : Type*} (x : I → A) (y : I → B) :
    Function.Injective (equalitySupportFirst x y) ↔
      ∀ i j, x i = x j → y i = y j := by
  constructor
  · intro h i j hij
    have hpair := h (show equalitySupportFirst x y ⟨(x i, y i), ⟨i, rfl⟩⟩ =
        equalitySupportFirst x y ⟨(x j, y j), ⟨j, rfl⟩⟩ from Subtype.ext hij)
    exact congrArg (fun z : equalitySupport x y => z.val.2) hpair
  · intro h a b hab
    obtain ⟨i, hi⟩ := a.property
    obtain ⟨j, hj⟩ := b.property
    apply Subtype.ext
    rw [← hi, ← hj]
    apply Prod.ext
    · exact (congrArg Prod.fst hi).trans
        ((congrArg Subtype.val hab).trans (congrArg Prod.fst hj).symm)
    · apply h i j
      exact (congrArg Prod.fst hi).trans
        ((congrArg Subtype.val hab).trans (congrArg Prod.fst hj).symm)

/-- Both support projections are injective exactly when equality partitions agree. -/
theorem equality_support_projections_iff
    {I A B : Type*} (x : I → A) (y : I → B) :
    (Function.Injective (equalitySupportFirst x y) ∧
      Function.Injective (equalitySupportSecond x y)) ↔
      ∀ i j, x i = x j ↔ y i = y j := by
  constructor
  · rintro ⟨hx, hy⟩ i j
    constructor
    · exact (equalitySupportFirst_injective_iff x y).mp hx i j
    · intro hij
      have hpair := hy (show equalitySupportSecond x y ⟨(x i, y i), ⟨i, rfl⟩⟩ =
          equalitySupportSecond x y ⟨(x j, y j), ⟨j, rfl⟩⟩ from Subtype.ext hij)
      exact congrArg (fun z : equalitySupport x y => z.val.1) hpair
  · intro h
    constructor
    · exact (equalitySupportFirst_injective_iff x y).mpr (fun i j => (h i j).mp)
    · intro a b hab
      obtain ⟨i, hi⟩ := a.property
      obtain ⟨j, hj⟩ := b.property
      have hy : y i = y j := (congrArg Prod.snd hi).trans
        ((congrArg Subtype.val hab).trans (congrArg Prod.snd hj).symm)
      apply Subtype.ext
      rw [← hi, ← hj]
      exact Prod.ext ((h i j).mpr hy) hy

/-- Matching equality partitions induce a bijection of their occupied images.
    The construction uses only the two projections from paired support. -/
noncomputable def occupiedImageEquiv
    {I A B : Type*} (x : I → A) (y : I → B)
    (h : ∀ i j, x i = x j ↔ y i = y j) : Set.range x ≃ Set.range y :=
  (Equiv.ofBijective (equalitySupportFirst x y)
    ⟨((equality_support_projections_iff x y).mpr h).1,
      equalitySupportFirst_surjective x y⟩).symm.trans
    (Equiv.ofBijective (equalitySupportSecond x y)
      ⟨((equality_support_projections_iff x y).mpr h).2,
        equalitySupportSecond_surjective x y⟩)

/-- The occupied-image equivalence sends every first observation to its
    paired second observation, including repeated observations. -/
theorem occupiedImageEquiv_apply
    {I A B : Type*} (x : I → A) (y : I → B)
    (h : ∀ i j, x i = x j ↔ y i = y j) (i : I) :
    occupiedImageEquiv x y h ⟨x i, ⟨i, rfl⟩⟩ = ⟨y i, ⟨i, rfl⟩⟩ := by
  let efirst := Equiv.ofBijective (equalitySupportFirst x y)
    ⟨((equality_support_projections_iff x y).mpr h).1,
      equalitySupportFirst_surjective x y⟩
  let esecond := Equiv.ofBijective (equalitySupportSecond x y)
    ⟨((equality_support_projections_iff x y).mpr h).2,
      equalitySupportSecond_surjective x y⟩
  change esecond (efirst.symm ⟨x i, ⟨i, rfl⟩⟩) = _
  have hfirst : efirst ⟨(x i, y i), ⟨i, rfl⟩⟩ = ⟨x i, ⟨i, rfl⟩⟩ := rfl
  rw [← hfirst, Equiv.symm_apply_apply]
  rfl

/-- A bijection compatible with all observations exists exactly when the
    equality partitions agree. Empty occupied images are allowed. -/
theorem occupied_image_pairing_iff
    {I A B : Type*} (x : I → A) (y : I → B) :
    (∃ e : Set.range x ≃ Set.range y,
      ∀ i, e ⟨x i, ⟨i, rfl⟩⟩ = ⟨y i, ⟨i, rfl⟩⟩) ↔
      ∀ i j, x i = x j ↔ y i = y j := by
  constructor
  · rintro ⟨e, he⟩ i j
    constructor
    · intro hx
      have hp := congrArg e (show (⟨x i, ⟨i, rfl⟩⟩ : Set.range x) =
          ⟨x j, ⟨j, rfl⟩⟩ from Subtype.ext hx)
      rw [he i, he j] at hp
      exact congrArg Subtype.val hp
    · intro hy
      have hp : e ⟨x i, ⟨i, rfl⟩⟩ = e ⟨x j, ⟨j, rfl⟩⟩ := by
        rw [he i, he j]
        exact Subtype.ext hy
      exact congrArg Subtype.val (e.injective hp)
  · intro h
    exact ⟨occupiedImageEquiv x y h, occupiedImageEquiv_apply x y h⟩

#print axioms no_one_coordinate_collision_iff
#print axioms equality_support_projections_iff
#print axioms occupiedImageEquiv
#print axioms occupiedImageEquiv_apply
#print axioms occupied_image_pairing_iff

end SemiprimeDiscussion
