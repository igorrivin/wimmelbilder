import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Faithful shared tensor coordinates from a supplied left inverse.
    The evaluation matrix may have exponentially many rows: it appears
    only in the proof. Basis acquisition, random evaluation and bit costs
    are separate ordinary constructions. -/

section SharedCoordinates

variable {R X I : Type*} [Semiring R]

/-- Apply the same linear feature evaluation to both coefficient indices.
For a finite family over commutative coefficients this is E Z E-transpose. -/
def sharedTensorImage (E : (I → R) →ₗ[R] (X → R))
    (Z : I → I → R) : X → X → R :=
  fun x y => E (fun i => E (Z i) y) x

/-- Apply a supplied left inverse to both function indices. -/
def sharedTensorRecovery (L : (X → R) → (I → R))
    (T : X → X → R) : I → I → R :=
  fun i j => L (fun y => L (fun x => T x y) i) j

/-- Recover a coefficient matrix from its two-variable evaluation matrix.
The left inverse is a proof hypothesis, not an algorithmic input that
must be explicitly acquired on the full function domain. -/
theorem shared_tensor_coordinate_recovery
    (E : (I → R) →ₗ[R] (X → R)) (L : (X → R) → (I → R))
    (hLeft : Function.LeftInverse L E) (Z : I → I → R) :
    sharedTensorRecovery L (sharedTensorImage E Z) = Z := by
  funext i j
  change L (fun y => L (E (fun a => E (Z a) y)) i) j = Z i j
  have hInner : (fun y => L (E (fun a => E (Z a) y)) i) = E (Z i) := by
    funext y
    exact congrFun (hLeft (fun a => E (Z a) y)) i
  rw [hInner]
  exact congrFun (hLeft (Z i)) j

/-- Independent feature coordinates give independent tensor coordinates. -/
theorem shared_tensor_coordinates_injective
    (E : (I → R) →ₗ[R] (X → R)) (L : (X → R) → (I → R))
    (hLeft : Function.LeftInverse L E) :
    Function.Injective (sharedTensorImage E) := by
  intro A B h
  have hr := congrArg (sharedTensorRecovery L) h
  simpa only [shared_tensor_coordinate_recovery E L hLeft] using hr

/-- A coefficient matrix represents the zero function exactly when it
is zero, under the supplied left-inverse hypothesis. -/
theorem shared_tensor_coordinates_zero_iff
    (E : (I → R) →ₗ[R] (X → R)) (L : (X → R) → (I → R))
    (hLeft : Function.LeftInverse L E) (Z : I → I → R) :
    sharedTensorImage E Z = 0 ↔ Z = 0 := by
  have hz : sharedTensorImage E (0 : I → I → R) = 0 := by
    funext x y
    change E (fun _ : I => E (0 : I → R) y) x = 0
    simp only [map_zero, Pi.zero_apply]
    exact congrFun E.map_zero x
  constructor
  · intro h
    apply shared_tensor_coordinates_injective E L hLeft
    exact h.trans hz.symm
  · intro h
    exact h ▸ hz

end SharedCoordinates

#print axioms shared_tensor_coordinate_recovery
#print axioms shared_tensor_coordinates_injective
#print axioms shared_tensor_coordinates_zero_iff

end SemiprimeDiscussion
