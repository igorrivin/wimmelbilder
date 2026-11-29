import Wimmelbilder.FourierGaussian.FourierImportance
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section
variable {I J K : Type*} [Fintype I] [Fintype J] [DecidableEq J]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def finiteFeatureValue (V : I → J → K) (c : J → K) (x : I) : K :=
  ∑ a, V x a * c a

def finiteFeatureGram (V : I → J → K) (a b : J) : K :=
  ∑ x, V x a * V x b

def finiteFeatureKernel (V : I → J → K) (A : J → J → K) (x y : I) : K :=
  ∑ a, ∑ b, V x a * A a b * V y b

def finiteFeatureLeftInverse (V : I → J → K) (A : J → J → K) : Prop :=
  ∀ a c, (∑ b, A a b * finiteFeatureGram V b c) = if a = c then 1 else 0

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Reproduction of each actual feature column from the verified inverse. -/
theorem finite_feature_column_reproduction (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (x : I) (c : J) :
    (∑ y, finiteFeatureKernel V A x y * V y c) = V x c := by
  classical
  unfold finiteFeatureLeftInverse at hA
  calc
    _ = ∑ a, ∑ b, ∑ y, (V x a * A a b) * (V y b * V y c) := by
      simp only [finiteFeatureKernel, Finset.sum_mul]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro a _ha
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro b _hb
      apply Finset.sum_congr rfl
      intro y _hy
      ring
    _ = ∑ a, V x a * (∑ b, A a b * finiteFeatureGram V b c) := by
      simp only [finiteFeatureGram, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro a _ha
      apply Finset.sum_congr rfl
      intro b _hb
      apply Finset.sum_congr rfl
      intro y _hy
      ring
    _ = V x c := by
      simp_rw [hA]
      simp

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Every actual linear combination of the selected features is reproduced. -/
theorem finite_feature_reproduction (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (c : J → K) (x : I) :
    (∑ y, finiteFeatureKernel V A x y * finiteFeatureValue V c y) =
      finiteFeatureValue V c x := by
  simp only [finiteFeatureValue, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _ha
  simp_rw [← mul_assoc]
  rw [← Finset.sum_mul, finite_feature_column_reproduction V A hA]

omit [Fintype I] [LinearOrder K] [IsStrictOrderedRing K] [DecidableEq J] in
private theorem finite_feature_kernel_row (V : I → J → K) (A : J → J → K)
    (x y : I) :
    finiteFeatureKernel V A x y =
      finiteFeatureValue V (fun b => ∑ a, V x a * A a b) y := by
  unfold finiteFeatureKernel finiteFeatureValue
  rw [Finset.sum_comm]
  simp only [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro b _hb
  apply Finset.sum_congr rfl
  intro a _ha
  ring

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- The norm identity is derived from the actual feature-span reproduction. -/
theorem finite_feature_kernel_squared_norm (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (x : I) :
    (∑ y, finiteFeatureKernel V A x y ^ 2) = finiteFeatureKernel V A x x := by
  have h := finite_feature_reproduction V A hA
    (fun b => ∑ a, V x a * A a b) x
  simp only [← finite_feature_kernel_row V A x, ← pow_two] at h
  exact h

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Finite cyclic sum expansion computes the exact leverage normalizer. -/
theorem finite_feature_leverage_mass (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) :
    (∑ x, finiteFeatureKernel V A x x) = (Fintype.card J : K) := by
  classical
  unfold finiteFeatureLeftInverse at hA
  calc
    _ = ∑ a, ∑ b, A a b * finiteFeatureGram V b a := by
      unfold finiteFeatureKernel
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro a _ha
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro b _hb
      simp only [finiteFeatureGram, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x _hx
      ring
    _ = (Fintype.card J : K) := by
      simp_rw [hA]
      simp

theorem finite_feature_leverage_nonneg (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (x : I) :
    0 ≤ finiteFeatureKernel V A x x := by
  rw [← finite_feature_kernel_squared_norm V A hA]
  exact Finset.sum_nonneg (fun y _hy => sq_nonneg (finiteFeatureKernel V A x y))

/-- Cauchy applied to the actual reproducing row bounds every squared feature. -/
theorem finite_feature_norm_domination (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (c : J → K) (x : I) :
    finiteFeatureValue V c x ^ 2 ≤
      finiteFeatureKernel V A x x * (∑ y, finiteFeatureValue V c y ^ 2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun y => finiteFeatureKernel V A x y) (fun y => finiteFeatureValue V c y)
  rw [finite_feature_reproduction V A hA c x,
    finite_feature_kernel_squared_norm V A hA x] at h
  exact h

/-- Division is used only with the actual positive squared norm. -/
theorem finite_feature_probability_domination (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (c : J → K) (x : I)
    (hnorm : 0 < ∑ y, finiteFeatureValue V c y ^ 2) :
    finiteFeatureValue V c x ^ 2 / (∑ y, finiteFeatureValue V c y ^ 2) ≤
      finiteFeatureKernel V A x x := by
  apply (div_le_iff₀ hnorm).mpr
  exact finite_feature_norm_domination V A hA c x

theorem finite_feature_leverage_le_one (V : I → J → K) (A : J → J → K)
    (hA : finiteFeatureLeftInverse V A) (x : I) :
    finiteFeatureKernel V A x x ≤ 1 := by
  classical
  have hterm : finiteFeatureKernel V A x x ^ 2 ≤
      ∑ y, finiteFeatureKernel V A x y ^ 2 :=
    Finset.single_le_sum
      (fun y _hy => sq_nonneg (finiteFeatureKernel V A x y)) (Finset.mem_univ x)
  rw [finite_feature_kernel_squared_norm V A hA x] at hterm
  nlinarith

end

#print axioms finite_feature_column_reproduction
#print axioms finite_feature_reproduction
#print axioms finite_feature_kernel_squared_norm
#print axioms finite_feature_leverage_mass
#print axioms finite_feature_leverage_nonneg
#print axioms finite_feature_norm_domination
#print axioms finite_feature_probability_domination
#print axioms finite_feature_leverage_le_one

end SemiprimeDiscussion
