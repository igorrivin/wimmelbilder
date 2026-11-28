import Wimmelbilder.DiagonalPrefixQuotient
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A catalogue with one common pattern on a region can be localized by
an outside-kernel relation whose coefficient sum is one. These statements
use actual function values. Sampled coordinates require their own faithful
evaluation event. No existence or acquisition-cost bound is assumed away. -/

section Pattern

variable {I X F : Type*} [Fintype I] [CommSemiring F]

theorem aligned_prefix_inside_sum (f : I → X → F) (g : X → F)
    (A : Set X) (hPattern : ∀ i x, x ∈ A → f i x = g x)
    (coeff : I → F) (x : X) (hx : x ∈ A) :
    (∑ i, coeff i * f i x) = (∑ i, coeff i) * g x := by
  simp_rw [hPattern _ x hx]
  exact (Finset.sum_mul Finset.univ coeff (g x)).symm

/-- The coefficient test is necessary as well as sufficient when the
common pattern takes value one somewhere in the retained region. -/
theorem aligned_prefix_localization_iff (f : I → X → F) (g : X → F)
    (A : Set X) [DecidablePred (fun x => x ∈ A)]
    (hPattern : ∀ i x, x ∈ A → f i x = g x)
    (x₀ : X) (hx₀ : x₀ ∈ A) (hg₀ : g x₀ = 1) (coeff : I → F) :
    (∀ x, (∑ i, coeff i * f i x) = if x ∈ A then g x else 0) ↔
      (∑ i, coeff i) = 1 ∧
        ∀ x, x ∉ A → (∑ i, coeff i * f i x) = 0 := by
  constructor
  · intro h
    constructor
    · have h₀ := h x₀
      rw [aligned_prefix_inside_sum f g A hPattern coeff x₀ hx₀] at h₀
      simpa [hx₀, hg₀] using h₀
    · intro x hx
      simpa [hx] using h x
  · rintro ⟨hSum, hOutside⟩ x
    by_cases hx : x ∈ A
    · rw [aligned_prefix_inside_sum f g A hPattern coeff x hx, hSum]
      simp [hx]
    · simpa [hx] using hOutside x hx

/-- If every retained evaluation row is reproduced at an outside point,
no combination of the supplied catalogue is nonzero and supported inside.
The same outside point need not work for different retained points. -/
theorem outside_reproduction_forces_zero (f : I → X → F) (A : Set X)
    (hReproduce : ∀ x, x ∈ A → ∃ y, y ∉ A ∧ ∀ i, f i x = f i y)
    (coeff : I → F)
    (hOutside : ∀ y, y ∉ A → (∑ i, coeff i * f i y) = 0) :
    ∀ x, (∑ i, coeff i * f i x) = 0 := by
  intro x
  by_cases hx : x ∈ A
  · obtain ⟨y, hy, hxy⟩ := hReproduce x hx
    simp_rw [hxy]
    exact hOutside y hy
  · exact hOutside x hx

end Pattern

section BinaryKernel

variable {I Y : Type*}

/-- Translating by a useful outside-kernel vector interchanges its zero
and one coefficient-sum fibers. The particular linear functional is
supplied, so it can be the sum of original catalogue coefficients. -/
def alignedKernelZeroOneEquiv
    (O : (I → ZMod 2) →ₗ[ZMod 2] (Y → ZMod 2))
    (s : (I → ZMod 2) →ₗ[ZMod 2] ZMod 2)
    (u : I → ZMod 2) (huO : O u = 0) (huS : s u = 1) :
    {v : I → ZMod 2 // O v = 0 ∧ s v = 0} ≃
      {v : I → ZMod 2 // O v = 0 ∧ s v = 1} where
  toFun v := ⟨v.1 + u, by
    constructor
    · simp only [map_add, v.2.1, huO, zero_add]
    · simp only [map_add, v.2.2, huS, zero_add]⟩
  invFun v := ⟨v.1 + u, by
    constructor
    · simp only [map_add, v.2.1, huO, zero_add]
    · rw [map_add, v.2.2, huS]
      exact CharTwo.add_self_eq_zero 1⟩
  left_inv v := by
    apply Subtype.ext
    funext i
    change (v.1 i + u i) + u i = v.1 i
    rw [add_assoc, CharTwo.add_self_eq_zero, add_zero]
  right_inv v := by
    apply Subtype.ext
    funext i
    change (v.1 i + u i) + u i = v.1 i
    rw [add_assoc, CharTwo.add_self_eq_zero, add_zero]

theorem aligned_kernel_equal_fiber_card
    (O : (I → ZMod 2) →ₗ[ZMod 2] (Y → ZMod 2))
    (s : (I → ZMod 2) →ₗ[ZMod 2] ZMod 2)
    (u : I → ZMod 2) (huO : O u = 0) (huS : s u = 1) :
    Nat.card {v : I → ZMod 2 // O v = 0 ∧ s v = 0} =
      Nat.card {v : I → ZMod 2 // O v = 0 ∧ s v = 1} :=
  Nat.card_congr (alignedKernelZeroOneEquiv O s u huO huS)

/-- If the tested coefficient functional is zero on every acquired
kernel basis generator, it is zero on every explicitly represented
combination of those generators. Completeness of that basis is a
separate linear-algebra obligation. -/
theorem aligned_kernel_span_no_unit
    {J : Type*} [Fintype J]
    (s : (I → ZMod 2) →ₗ[ZMod 2] ZMod 2)
    (basis : J → (I → ZMod 2)) (hs : ∀ j, s (basis j) = 0)
    (coeff : J → ZMod 2) :
    s (∑ j, coeff j • basis j) = 0 := by
  rw [map_sum]
  simp only [map_smul, hs, smul_zero, Finset.sum_const_zero]

end BinaryKernel

#print axioms aligned_prefix_inside_sum
#print axioms aligned_prefix_localization_iff
#print axioms outside_reproduction_forces_zero
#print axioms aligned_kernel_equal_fiber_card
#print axioms aligned_kernel_span_no_unit

end SemiprimeDiscussion
