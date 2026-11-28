import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! An all-observable invariant identifies a supplied injective boundary
    chart exactly. Delta observables recover each point and detect support
    outside the chart image. No chart acquisition, uniqueness of auxiliary
    extensions, contraction implementation, or complexity is proved here. -/

/-- The all-observable invariant determines the acquired message at every
    chart point. Injectivity prevents several parameters sharing a point. -/
theorem boundary_observable_pullback
    {X Y : Type*} [Fintype X] [Fintype Y]
    (theta : Y → X) (hInjective : Function.Injective theta)
    (f : X → ZMod 2) (M : Y → ZMod 2)
    (hObservable : ∀ H : X → ZMod 2,
      (∑ x : X, f x * H x) = ∑ y : Y, M y * H (theta y))
    (y : Y) : M y = f (theta y) := by
  classical
  have h := hObservable (fun x => if x = theta y then 1 else 0)
  simpa [hInjective.eq_iff] using h.symm

/-- Every point outside the supplied chart image has zero original weight.
    This part of the argument does not require chart injectivity. -/
theorem boundary_observable_outside
    {X Y : Type*} [Fintype X] [Fintype Y]
    (theta : Y → X) (f : X → ZMod 2) (M : Y → ZMod 2)
    (hObservable : ∀ H : X → ZMod 2,
      (∑ x : X, f x * H x) = ∑ y : Y, M y * H (theta y))
    (x : X) (hx : x ∉ Set.range theta) : f x = 0 := by
  classical
  have hnot : ∀ y : Y, theta y ≠ x := fun y hy => hx ⟨y, hy⟩
  have h := hObservable (fun z => if z = x then 1 else 0)
  simpa [hnot] using h

/-- Conversely, zero weight outside an injective chart and pointwise
    pullback on that chart preserve every supplied observable. -/
theorem boundary_observable_of_pullback
    {X Y : Type*} [Fintype X] [Fintype Y]
    (theta : Y → X) (hInjective : Function.Injective theta)
    (f : X → ZMod 2) (M : Y → ZMod 2)
    (hOutside : ∀ x : X, x ∉ Set.range theta → f x = 0)
    (hPullback : ∀ y : Y, M y = f (theta y)) (H : X → ZMod 2) :
    (∑ x : X, f x * H x) = ∑ y : Y, M y * H (theta y) := by
  exact (Fintype.sum_of_injective theta hInjective
    (fun y => M y * H (theta y)) (fun x => f x * H x)
    (fun x hx => by rw [hOutside x hx, zero_mul])
    (fun y => by rw [hPullback y])).symm

/-- Exact semantic equivalence, with the injective chart hypothesis
    explicit on both directions of the interface. -/
theorem boundary_observable_iff
    {X Y : Type*} [Fintype X] [Fintype Y]
    (theta : Y → X) (hInjective : Function.Injective theta)
    (f : X → ZMod 2) (M : Y → ZMod 2) :
    (∀ H : X → ZMod 2,
      (∑ x : X, f x * H x) = ∑ y : Y, M y * H (theta y)) ↔
      (∀ y : Y, M y = f (theta y)) ∧
      (∀ x : X, x ∉ Set.range theta → f x = 0) := by
  constructor
  · intro h
    exact ⟨boundary_observable_pullback theta hInjective f M h,
      boundary_observable_outside theta f M h⟩
  · rintro ⟨hPullback, hOutside⟩ H
    exact boundary_observable_of_pullback theta hInjective f M hOutside hPullback H

#print axioms boundary_observable_pullback
#print axioms boundary_observable_outside
#print axioms boundary_observable_of_pullback
#print axioms boundary_observable_iff

end SemiprimeDiscussion
