import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Logic.Equiv.Defs

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual gated pullbacks by an equivalence and its inverse. These
identities need only a zero-valued codomain, not a field, bilinearity,
an invariant function space, or arithmetic carry assumptions. -/

def carryMask {X V : Type*} [Zero V] (p : X → Bool)
    (f : X → V) (x : X) : V := if p x then f x else 0

def carryPullback {X V : Type*} (rho : X ≃ X)
    (f : X → V) (x : X) : V := f (rho x)

def carryForward {X V : Type*} [Zero V] (rho : X ≃ X)
    (p : X → Bool) (f : X → V) (x : X) : V :=
  if p x then f (rho x) else 0

def carryBackward {X V : Type*} [Zero V] (rho : X ≃ X)
    (p : X → Bool) (f : X → V) (x : X) : V :=
  if p (rho.symm x) then f (rho.symm x) else 0

/-- Forward after backward is the original point mask. -/
theorem carry_forward_backward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryForward rho p : (X → V) → (X → V)) ∘ carryBackward rho p = carryMask p := by
  funext f x
  cases hp : p x <;>
    simp [carryForward, carryBackward, carryMask, hp]

/-- Backward after forward is the mask transported by the inverse. -/
theorem carry_backward_forward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryBackward rho p : (X → V) → (X → V)) ∘ carryForward rho p =
      carryMask (fun x => p (rho.symm x)) := by
  funext f x
  cases hp : p (rho.symm x) <;>
    simp [carryForward, carryBackward, carryMask, hp]

theorem carry_forward_backward_forward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryForward rho p : (X → V) → (X → V)) ∘ carryBackward rho p ∘
      carryForward rho p = carryForward rho p := by
  funext f x
  cases hp : p x <;>
    simp [Function.comp_def, carryForward, carryBackward, hp]

theorem carry_backward_forward_backward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryBackward rho p : (X → V) → (X → V)) ∘ carryForward rho p ∘
      carryBackward rho p = carryBackward rho p := by
  funext f x
  cases hp : p (rho.symm x) <;>
    simp [Function.comp_def, carryForward, carryBackward, hp]

/-- Complementing just the backward gate makes the first product zero. -/
theorem carry_forward_complement_backward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryForward rho p : (X → V) → (X → V)) ∘
      carryBackward rho (fun x => !(p x)) = 0 := by
  funext f x
  cases hp : p x <;>
    simp [carryForward, carryBackward, hp]

/-- The opposite order also vanishes with the complemented gate. -/
theorem carry_complement_backward_forward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryBackward rho (fun x => !(p x)) : (X → V) → (X → V)) ∘
      carryForward rho p = 0 := by
  funext f x
  cases hp : p (rho.symm x) <;>
    simp [carryForward, carryBackward, hp]

/-- With pullback T_rho f = f composed with rho, this is B T_rho,
not T_rho B. The resulting mask is p composed with rho inverse. -/
theorem carry_backward_pullback {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryBackward rho p : (X → V) → (X → V)) ∘ carryPullback rho =
      carryMask (fun x => p (rho.symm x)) := by
  funext f x
  simp [carryBackward, carryPullback, carryMask]

theorem carry_inverse_pullback_forward {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryPullback rho.symm : (X → V) → (X → V)) ∘ carryForward rho p =
      carryMask (fun x => p (rho.symm x)) := by
  funext f x
  simp [carryForward, carryPullback, carryMask]

theorem carry_pair_transport {X V : Type*} [Zero V]
    (rho : X ≃ X) (p : X → Bool) :
    (carryBackward rho p : (X → V) → (X → V)) ∘ carryPullback rho =
      carryPullback rho.symm ∘ carryForward rho p := by
  rw [carry_backward_pullback, carry_inverse_pullback_forward]

#print axioms carry_forward_backward
#print axioms carry_backward_forward
#print axioms carry_forward_backward_forward
#print axioms carry_backward_forward_backward
#print axioms carry_forward_complement_backward
#print axioms carry_complement_backward_forward
#print axioms carry_backward_pullback
#print axioms carry_inverse_pullback_forward
#print axioms carry_pair_transport

end SemiprimeDiscussion
