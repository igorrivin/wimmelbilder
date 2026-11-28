import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Int.Basic
import Mathlib.Logic.Function.Iterate

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! A finite integer mixed-difference kernel.  The two permutations have
explicitly supplied single-orbit hypotheses.  Cyclic shifts, sparse group
ring boundaries, collision tries and their costs are ordinary applications,
not formalized acquisition algorithms in this module. -/

/-- An invariant function is constant along a supplied single orbit. -/
theorem single_orbit_invariant_constant {X Y : Type*}
    (s : X → X) (f : X → Y)
    (hOrbit : ∀ x y : X, ∃ n : ℕ, s^[n] x = y)
    (hInv : ∀ x : X, f (s x) = f x) :
    ∀ x y : X, f x = f y := by
  intro x y
  obtain ⟨n, hn⟩ := hOrbit x y
  have hIter : ∀ n : ℕ, f (s^[n] x) = f x := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
        rw [Function.iterate_succ_apply', hInv, ih]
  exact ((congrArg f hn).symm.trans (hIter n)).symm

/-- On a finite nonempty set, an integer constant with zero sum is zero.
The nonzero cardinality is cancelled in ℤ, not in characteristic two. -/
theorem finite_integer_constant_zero_of_sum {X : Type*}
    [Fintype X] [Nonempty X] (f : X → ℤ)
    (hConst : ∀ x y : X, f x = f y) (hSum : ∑ x, f x = 0) :
    ∀ x : X, f x = 0 := by
  intro x
  have hProduct : (Fintype.card X : ℤ) * f x = 0 := by
    calc
      (Fintype.card X : ℤ) * f x = ∑ _y : X, f x := by simp
      _ = ∑ y : X, f y := by
        apply Finset.sum_congr rfl
        intro y _
        exact hConst x y
      _ = 0 := hSum
  exact (mul_eq_zero.mp hProduct).resolve_left
    (Int.natCast_ne_zero.mpr Fintype.card_ne_zero)

/-- The kernel of the mixed difference consists of constants.  The first
difference f∘t-f is s-invariant; its sum is zero because t permutes X.
No commutation hypothesis is needed for this stated ordering of the two
differences. -/
theorem integer_mixed_difference_kernel_constant {X : Type*}
    [Fintype X] [Nonempty X] (s t : X ≃ X) (f : X → ℤ)
    (hS : ∀ x y : X, ∃ n : ℕ, (s : X → X)^[n] x = y)
    (hT : ∀ x y : X, ∃ n : ℕ, (t : X → X)^[n] x = y)
    (hMixed : ∀ x : X,
      f (t (s x)) - f (s x) = f (t x) - f x) :
    ∀ x y : X, f x = f y := by
  let d : X → ℤ := fun x => f (t x) - f x
  have hDConst : ∀ x y : X, d x = d y :=
    single_orbit_invariant_constant s d hS hMixed
  have hDSum : ∑ x : X, d x = 0 := by
    change (∑ x : X, (f (t x) - f x)) = 0
    rw [Finset.sum_sub_distrib, t.sum_comp f, sub_self]
  have hDZero := finite_integer_constant_zero_of_sum d hDConst hDSum
  have hTInv : ∀ x : X, f (t x) = f x := by
    intro x
    exact sub_eq_zero.mp (hDZero x)
  exact single_orbit_invariant_constant t f hT hTInv

/-- A zero-mean integer function with vanishing mixed difference is zero.
For cyclic shifts by 1 and a unit c this is the exact kernel step behind
the two-boundary alignment identity; those shifts and their transitivity
are not instantiated here. -/
theorem integer_mixed_difference_zero_sum_kernel {X : Type*}
    [Fintype X] [Nonempty X] (s t : X ≃ X) (f : X → ℤ)
    (hS : ∀ x y : X, ∃ n : ℕ, (s : X → X)^[n] x = y)
    (hT : ∀ x y : X, ∃ n : ℕ, (t : X → X)^[n] x = y)
    (hMixed : ∀ x : X,
      f (t (s x)) - f (s x) = f (t x) - f x)
    (hSum : ∑ x, f x = 0) :
    ∀ x : X, f x = 0 :=
  finite_integer_constant_zero_of_sum f
    (integer_mixed_difference_kernel_constant s t f hS hT hMixed) hSum

#print axioms single_orbit_invariant_constant
#print axioms finite_integer_constant_zero_of_sum
#print axioms integer_mixed_difference_kernel_constant
#print axioms integer_mixed_difference_zero_sum_kernel

end SemiprimeDiscussion
