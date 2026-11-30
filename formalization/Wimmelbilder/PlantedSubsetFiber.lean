import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Subgroup.Ker
import Mathlib.Data.Rat.Cast.Order
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.FieldSimp

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact subset-sum fibers for the free coefficients of a planted row.
Surjectivity is proved for the literal zero-one incidence maps. Finite
uniform zero-event masses are then derived from actual fiber cards.
The additive group may be any finite commutative group. -/

section Incidence

variable {I G : Type*} [DecidableEq I] [AddCommGroup G]

def plantedSubsetSum (S : Finset I) : (I → G) →+ G where
  toFun a := ∑ i ∈ S, a i
  map_zero' := by simp
  map_add' a b := by simp [Finset.sum_add_distrib]

def plantedSubsetPair (S T : Finset I) : (I → G) →+ G × G where
  toFun a := (plantedSubsetSum S a, plantedSubsetSum T a)
  map_zero' := by simp
  map_add' a b := by simp

theorem planted_subset_single (S : Finset I) (j : I) (x : G) :
    plantedSubsetSum S (fun i => if i = j then x else 0) =
      if j ∈ S then x else 0 := by
  classical
  simp [plantedSubsetSum]

/-- A nonempty zero-one incidence row is actually surjective. -/
theorem planted_subset_sum_surjective (S : Finset I) (hS : S.Nonempty) :
    Function.Surjective (plantedSubsetSum S : (I → G) → G) := by
  obtain ⟨j, hj⟩ := hS
  intro x
  refine ⟨fun i => if i = j then x else 0, ?_⟩
  rw [planted_subset_single, ite_eq_left hj]

private theorem planted_subset_pair_surjective_of_difference
    (S T : Finset I) (i : I) (hiS : i ∈ S) (hiT : i ∉ T)
    (hT : T.Nonempty) :
    Function.Surjective (plantedSubsetPair S T : (I → G) → G × G) := by
  obtain ⟨j, hjT⟩ := hT
  rintro ⟨x, y⟩
  refine ⟨(fun n => if n = i then x - (if j ∈ S then y else 0) else 0) +
      (fun n => if n = j then y else 0), ?_⟩
  apply Prod.ext
  · change plantedSubsetSum S _ = x
    rw [map_add, planted_subset_single, planted_subset_single, ite_eq_left hiS]
    exact sub_add_cancel _ _
  · change plantedSubsetSum T _ = y
    rw [map_add, planted_subset_single, planted_subset_single,
      ite_eq_right hiT, ite_eq_left hjT, zero_add]

/-- Distinct nonempty zero-one incidence rows are jointly surjective.
This is proved directly, including nested and overlapping subsets. -/
theorem planted_subset_pair_surjective
    (S T : Finset I) (hS : S.Nonempty) (hT : T.Nonempty) (hne : S ≠ T) :
    Function.Surjective (plantedSubsetPair S T : (I → G) → G × G) := by
  by_cases hST : S ⊆ T
  · have hTS : ¬T ⊆ S := fun h => hne (Finset.Subset.antisymm hST h)
    obtain ⟨i, hiT, hiS⟩ := Finset.not_subset.mp hTS
    have hf := planted_subset_pair_surjective_of_difference (G := G) T S i hiT hiS hS
    rintro ⟨x, y⟩
    obtain ⟨a, ha⟩ := hf (y, x)
    refine ⟨a, ?_⟩
    exact Prod.ext (congrArg Prod.snd ha) (congrArg Prod.fst ha)
  · obtain ⟨i, hiS, hiT⟩ := Finset.not_subset.mp hST
    exact planted_subset_pair_surjective_of_difference S T i hiS hiT hT

private def plantedSubsetZeroEquiv (S : Finset I) :
    (plantedSubsetSum S : (I → G) →+ G).ker ≃
      {a : I → G // ∑ i ∈ S, a i = 0} where
  toFun a := ⟨a.val, a.property⟩
  invFun a := ⟨a.val, a.property⟩
  left_inv _ := rfl
  right_inv _ := rfl

private def plantedSubsetPairZeroEquiv (S T : Finset I) :
    (plantedSubsetPair S T : (I → G) →+ G × G).ker ≃
      {a : I → G // (∑ i ∈ S, a i = 0) ∧ (∑ i ∈ T, a i = 0)} where
  toFun a := ⟨a.val, ⟨congrArg Prod.fst a.property, congrArg Prod.snd a.property⟩⟩
  invFun a := ⟨a.val, Prod.ext a.property.1 a.property.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

end Incidence

section FiberMass

private noncomputable def plantedTotalKernelEquiv
    {V W : Type*} [AddCommGroup V] [AddCommGroup W]
    (f : V →+ W) (hf : Function.Surjective f) : V ≃ W × f.ker where
  toFun x := ⟨f x, ⟨x - Classical.choose (hf (f x)), by
    change f (x - Classical.choose (hf (f x))) = 0
    rw [map_sub, Classical.choose_spec (hf (f x)), sub_self]⟩⟩
  invFun y := Classical.choose (hf y.1) + y.2.1
  left_inv x := by simp
  right_inv y := by
    obtain ⟨w, z⟩ := y
    have hz : f z.1 = 0 := z.2
    have hs : f (Classical.choose (hf w)) = w := Classical.choose_spec (hf w)
    apply Prod.ext
    · simp [map_add, hs, hz]
    · apply Subtype.ext
      simp [map_add, hs, hz]

/-- Exact finite cardinal identity for an actually surjective additive map. -/
theorem planted_surjective_kernel_card
    {V W : Type*} [AddCommGroup V] [AddCommGroup W]
    (f : V →+ W) (hf : Function.Surjective f) :
    Nat.card V = Nat.card W * Nat.card f.ker := by
  exact (Nat.card_congr (plantedTotalKernelEquiv f hf)).trans (Nat.card_prod _ _)

/-- The uniform zero-event mass follows from cardinalities, rather than
an assumed distribution on the image. -/
theorem planted_surjective_zero_mass
    {V W : Type*} [AddCommGroup V] [AddCommGroup W] [Finite V] [Finite W]
    (f : V →+ W) (hf : Function.Surjective f) :
    (Nat.card f.ker : ℚ) / Nat.card V = 1 / (Nat.card W : ℚ) := by
  have hW : (Nat.card W : ℚ) ≠ 0 := by exact_mod_cast (Nat.card_pos (α := W)).ne'
  have hker : (Nat.card f.ker : ℚ) ≠ 0 := by
    exact_mod_cast (Nat.card_pos (α := f.ker)).ne'
  rw [planted_surjective_kernel_card f hf, Nat.cast_mul]
  field_simp

variable {I G : Type*} [Fintype I] [DecidableEq I] [AddCommGroup G] [Finite G]

omit [Finite G] in
/-- Literal single zero-subset fiber cardinality times q is q^k. -/
theorem planted_subset_zero_card (S : Finset I) (hS : S.Nonempty) :
    Nat.card G * Nat.card {a : I → G // ∑ i ∈ S, a i = 0} =
      Nat.card G ^ Fintype.card I := by
  have hc := planted_surjective_kernel_card (plantedSubsetSum S : (I → G) →+ G)
    (planted_subset_sum_surjective S hS)
  rw [Nat.card_congr (plantedSubsetZeroEquiv (G := G) S)] at hc
  simpa only [Nat.card_fun, Nat.card_eq_fintype_card (α := I)] using hc.symm

omit [Finite G] in
/-- Literal joint zero-subset fiber cardinality times q^2 is q^k. -/
theorem planted_subset_pair_zero_card
    (S T : Finset I) (hS : S.Nonempty) (hT : T.Nonempty) (hne : S ≠ T) :
    Nat.card G ^ 2 *
        Nat.card {a : I → G // (∑ i ∈ S, a i = 0) ∧ (∑ i ∈ T, a i = 0)} =
      Nat.card G ^ Fintype.card I := by
  have hc := planted_surjective_kernel_card (plantedSubsetPair S T : (I → G) →+ G × G)
    (planted_subset_pair_surjective S T hS hT hne)
  rw [Nat.card_congr (plantedSubsetPairZeroEquiv (G := G) S T)] at hc
  simpa only [Nat.card_fun, Nat.card_eq_fintype_card (α := I), Nat.card_prod,
    pow_two] using hc.symm

/-- Actual uniform zero-event mass for a nonempty subset is 1/q. -/
theorem planted_subset_zero_mass (S : Finset I) (hS : S.Nonempty) :
    (Nat.card {a : I → G // ∑ i ∈ S, a i = 0} : ℚ) /
        Nat.card (I → G) = 1 / (Nat.card G : ℚ) :=
  planted_surjective_zero_mass (plantedSubsetSum S : (I → G) →+ G)
    (planted_subset_sum_surjective S hS)

/-- Actual uniform joint mass for distinct nonempty subsets is 1/q^2. -/
theorem planted_subset_pair_zero_mass
    (S T : Finset I) (hS : S.Nonempty) (hT : T.Nonempty) (hne : S ≠ T) :
    (Nat.card {a : I → G // (∑ i ∈ S, a i = 0) ∧ (∑ i ∈ T, a i = 0)} : ℚ) /
        Nat.card (I → G) = 1 / (Nat.card G : ℚ) ^ 2 := by
  have hc := planted_surjective_zero_mass (plantedSubsetPair S T : (I → G) →+ G × G)
    (planted_subset_pair_surjective S T hS hT hne)
  rw [Nat.card_congr (plantedSubsetPairZeroEquiv (G := G) S T), Nat.card_prod] at hc
  simpa only [Nat.cast_mul, pow_two] using hc

end FiberMass

#print axioms planted_subset_sum_surjective
#print axioms planted_subset_pair_surjective
#print axioms planted_surjective_kernel_card
#print axioms planted_subset_zero_card
#print axioms planted_subset_pair_zero_card
#print axioms planted_subset_zero_mass
#print axioms planted_subset_pair_zero_mass

end SemiprimeDiscussion
