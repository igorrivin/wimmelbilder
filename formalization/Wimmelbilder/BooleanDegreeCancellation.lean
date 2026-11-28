import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Logic.Function.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! General finite Boolean-support cancellation. The coordinate set may
    be Fin d or any supplied finite type. Every monomial support must omit
    a coordinate; different monomials may omit different coordinates.
    The module does not acquire an expansion, prove an MvPolynomial degree
    bound, or justify discarding terms before other factors are included. -/

/-- A Boolean-valued summand invariant under flipping one coordinate
    cancels on the full assignment cube. -/
theorem boolean_sum_of_unused_coordinate
    {I : Type*} [Fintype I] [DecidableEq I]
    (j : I) (f : (I → ZMod 2) → ZMod 2)
    (hUnused : ∀ σ : I → ZMod 2,
      f (Function.update σ j (σ j + 1)) = f σ) :
    (∑ σ : I → ZMod 2, f σ) = 0 := by
  let flip : (I → ZMod 2) → (I → ZMod 2) :=
    fun σ => Function.update σ j (σ j + 1)
  have hInvolution : ∀ σ, flip (flip σ) = σ := by
    intro σ
    funext i
    by_cases hi : i = j
    · subst i
      simp only [flip, Function.update_self]
      have h : ∀ a : ZMod 2, (a + 1) + 1 = a := by decide
      exact h (σ j)
    · simp only [flip, Function.update_of_ne hi]
  have hFree : ∀ σ, flip σ ≠ σ := by
    intro σ hfixed
    have h : ∀ a : ZMod 2, a + 1 ≠ a := by decide
    apply h (σ j)
    simpa only [flip, Function.update_self] using congrFun hfixed j
  exact Finset.sum_ninvolution (s := Finset.univ) (f := f) flip
    (fun σ => by
      have h : f (flip σ) = f σ := hUnused σ
      rw [h]
      exact CharTwo.add_self_eq_zero _)
    (fun σ _ => hFree σ) (fun _ => Finset.mem_univ _) hInvolution

/-- A monomial omitting a designated coordinate has total parity zero. -/
theorem boolean_monomial_sum_of_omitted_coordinate
    {I : Type*} [Fintype I] [DecidableEq I]
    (support : Finset I) (j : I) (hj : j ∉ support) :
    (∑ σ : I → ZMod 2, ∏ i ∈ support, σ i) = 0 := by
  apply boolean_sum_of_unused_coordinate j
  intro σ
  apply Finset.prod_congr rfl
  intro i hi
  have hij : i ≠ j := fun h => hj (h ▸ hi)
  exact Function.update_of_ne hij (σ j + 1) σ

/-- Proper support suffices; an omitted coordinate need not be supplied
    separately. In particular this applies to supports of size less than d
    on the coordinate type Fin d. -/
theorem boolean_monomial_sum_of_proper_support
    {I : Type*} [Fintype I] [DecidableEq I]
    (support : Finset I) (hProper : support ≠ Finset.univ) :
    (∑ σ : I → ZMod 2, ∏ i ∈ support, σ i) = 0 := by
  classical
  have hMissing : ∃ j : I, j ∉ support := by
    by_contra h
    apply hProper
    apply Finset.eq_univ_of_forall
    intro j
    by_contra hj
    exact h ⟨j, hj⟩
  obtain ⟨j, hj⟩ := hMissing
  exact boolean_monomial_sum_of_omitted_coordinate support j hj

/-- Any supplied finite F₂-linear combination of proper-support
    monomials has zero total parity. No common omitted coordinate is
    required, and zero coefficients need no special treatment. -/
theorem boolean_polynomial_sum_of_proper_supports
    {I T : Type*} [Fintype I] [DecidableEq I]
    (terms : Finset T) (coefficient : T → ZMod 2) (support : T → Finset I)
    (hProper : ∀ t ∈ terms, support t ≠ Finset.univ) :
    (∑ σ : I → ZMod 2, ∑ t ∈ terms,
      coefficient t * (∏ i ∈ support t, σ i)) = 0 := by
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro t ht
  rw [← Finset.mul_sum, boolean_monomial_sum_of_proper_support (support t) (hProper t ht)]
  exact mul_zero _

#print axioms boolean_sum_of_unused_coordinate
#print axioms boolean_monomial_sum_of_omitted_coordinate
#print axioms boolean_monomial_sum_of_proper_support
#print axioms boolean_polynomial_sum_of_proper_supports

end SemiprimeDiscussion
