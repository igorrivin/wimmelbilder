import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Units.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact finite contraction of a deterministic graph with retained
    masks. Bijectivity is not needed for the graph identities; a supplied
    unit gives the affine-permutation specialization below. All masks
    are functions on the same states and parameters. Their acquisition,
    compressed representation and summation over parameters are separate. -/

/-- A mask on the incoming state times the graph of one deterministic
    transition. A zero mask removes the state without changing its map. -/
def maskedTransition {X Y R : Type*} [Zero R] [One R] [Mul R]
    [DecidableEq Y] (f : X → Y) (mask : X → R) (x : X) (y : Y) : R :=
  mask x * (if y = f x then 1 else 0)

/-- A private intermediate state is substituted once, including an
    arbitrary mask attached to that very same state. -/
theorem guarded_graph_mask_contraction
    {X Y Z R : Type*} [Fintype Y] [DecidableEq Y] [DecidableEq Z]
    [Semiring R] (f : X → Y) (g : Y → Z) (mask : Y → R) (x : X) (z : Z) :
    (∑ y : Y, (if y = f x then (1 : R) else 0) * mask y *
      (if z = g y then 1 else 0)) =
      mask (f x) * (if z = g (f x) then 1 else 0) := by
  simp only [ite_mul, one_mul, zero_mul]
  simp

/-- Series composition retains both masks; the second is pulled back
    through the first map. This holds over a possibly noncommutative
    semiring, with the displayed multiplication order. -/
theorem masked_transition_series
    {X Y Z R : Type*} [Fintype Y] [DecidableEq Y] [DecidableEq Z]
    [Semiring R] (f : X → Y) (g : Y → Z)
    (leftMask : X → R) (rightMask : Y → R) (x : X) (z : Z) :
    (∑ y : Y, maskedTransition f leftMask x y *
      maskedTransition g rightMask y z) =
      maskedTransition (fun c => g (f c))
        (fun c => leftMask c * rightMask (f c)) x z := by
  calc
    (∑ y : Y, maskedTransition f leftMask x y *
        maskedTransition g rightMask y z) =
        maskedTransition f leftMask x (f x) *
          maskedTransition g rightMask (f x) z := by
      apply Finset.sum_eq_single
      · intro y _ hy
        simp [maskedTransition, hy]
      · intro h
        simp at h
    _ = _ := by simp [maskedTransition]

/-- Parallel graphs impose equality of their two destination maps.
    The resulting restriction is retained in the incoming mask. -/
theorem masked_transition_parallel
    {X Y R : Type*} [DecidableEq Y] [Semiring R]
    (f g : X → Y) (leftMask rightMask : X → R) (x : X) (y : Y) :
    maskedTransition f leftMask x y * maskedTransition g rightMask x y =
      maskedTransition f
        (fun c => (leftMask c * rightMask c) *
          (if f c = g c then 1 else 0)) x y := by
  by_cases hf : y = f x
  · subst y
    by_cases hfg : f x = g x <;> simp [maskedTransition, hfg]
  · simp [maskedTransition, hf]

/-- Shared parameters are retained pointwise, rather than independently
    summed in the two children. No finite type is needed for parameters. -/
theorem masked_transition_parameter_series
    {P X Y Z R : Type*} [Fintype Y] [DecidableEq Y] [DecidableEq Z]
    [Semiring R] (f : P → X → Y) (g : P → Y → Z)
    (leftMask : P → X → R) (rightMask : P → Y → R)
    (p : P) (x : X) (z : Z) :
    (∑ y : Y, maskedTransition (f p) (leftMask p) x y *
      maskedTransition (g p) (rightMask p) y z) =
      maskedTransition (fun c => g p (f p c))
        (fun c => leftMask p c * rightMask p (f p c)) x z :=
  masked_transition_series (f p) (g p) (leftMask p) (rightMask p) x z

/-- Solving q*D+v=C with an explicitly supplied invertible coefficient. -/
def unitAffineTransition {A : Type*} [Ring A] (q : Aˣ) (v C : A) : A :=
  (↑q⁻¹ : A) * (C - v)

theorem unit_affine_transition_graph
    {A : Type*} [Ring A] (q : Aˣ) (v C D : A) :
    D = unitAffineTransition q v C ↔ (q : A) * D + v = C := by
  rw [unitAffineTransition, Units.eq_inv_mul_iff_mul_eq, eq_sub_iff_add_eq]

/-- Each supplied unit-affine row has precisely one outgoing state. -/
theorem unit_affine_transition_unique
    {A : Type*} [Ring A] (q : Aˣ) (v C : A) :
    ∃! D, (q : A) * D + v = C := by
  refine ⟨unitAffineTransition q v C, ?_, ?_⟩
  · exact (unit_affine_transition_graph q v C _).mp rfl
  · intro D hD
    exact (unit_affine_transition_graph q v C D).mpr hD

/-- The supplied-unit transition is a genuine permutation, not merely
    a graph with one outgoing edge. -/
theorem unit_affine_transition_bijective
    {A : Type*} [Ring A] (q : Aˣ) (v : A) :
    Function.Bijective (unitAffineTransition q v) := by
  constructor
  · intro C D h
    calc
      C = (q : A) * unitAffineTransition q v C + v :=
        ((unit_affine_transition_graph q v C _).mp rfl).symm
      _ = (q : A) * unitAffineTransition q v D + v := by rw [h]
      _ = D := (unit_affine_transition_graph q v D _).mp rfl
  · intro D
    refine ⟨(q : A) * D + v, ?_⟩
    exact ((unit_affine_transition_graph q v _ D).mpr rfl).symm

/-- Two affine-permutation labels compose with the ordered shift
    v + q*w. The intermediate state and the shared coefficient ring
    are unchanged; no separate parameter is introduced. -/
theorem unit_affine_transition_compose
    {A : Type*} [CommRing A] (q r : Aˣ) (v w C : A) :
    unitAffineTransition r w (unitAffineTransition q v C) =
      unitAffineTransition (q * r) (v + (q : A) * w) C := by
  apply (unit_affine_transition_graph (q * r) (v + (q : A) * w) C _).mpr
  have hr := (unit_affine_transition_graph r w (unitAffineTransition q v C) _).mp rfl
  have hq := (unit_affine_transition_graph q v C _).mp rfl
  calc
    (↑(q * r) : A) * unitAffineTransition r w (unitAffineTransition q v C) +
        (v + (q : A) * w) =
        (q : A) * ((r : A) * unitAffineTransition r w
          (unitAffineTransition q v C) + w) + v := by
            simp only [Units.val_mul]
            ring
    _ = (q : A) * unitAffineTransition q v C + v := by rw [hr]
    _ = C := hq

/-- The actual power-block label order: powers r then s add, while the
    later public digit block is shifted by the earlier block length.
    For the carry application take a supplied unit with value two in
    ZMod a; deriving that unit from odd a and choosing guarded natural
    representatives are not part of this statement. -/
theorem unit_affine_power_block_compose
    {A : Type*} [CommRing A] (q : Aˣ) (r s : ℕ) (v w C : A) :
    unitAffineTransition (q ^ s) w (unitAffineTransition (q ^ r) v C) =
      unitAffineTransition (q ^ (r + s)) (v + (q : A) ^ r * w) C := by
  simpa only [pow_add, Units.val_pow_eq_pow_val] using
    unit_affine_transition_compose (q ^ r) (q ^ s) v w C

/-- Finite contraction for the supplied affine-unit labels, retaining
    the second mask at its reconstructed intermediate state. -/
theorem unit_affine_masked_series
    {A R : Type*} [CommRing A] [Fintype A] [DecidableEq A] [Semiring R]
    (q r : Aˣ) (v w : A) (leftMask rightMask : A → R) (C D : A) :
    (∑ E : A,
      maskedTransition (unitAffineTransition q v) leftMask C E *
        maskedTransition (unitAffineTransition r w) rightMask E D) =
      maskedTransition (unitAffineTransition (q * r) (v + (q : A) * w))
        (fun c => leftMask c * rightMask (unitAffineTransition q v c)) C D := by
  rw [masked_transition_series]
  simp only [maskedTransition, unit_affine_transition_compose]

#print axioms guarded_graph_mask_contraction
#print axioms masked_transition_series
#print axioms masked_transition_parallel
#print axioms masked_transition_parameter_series
#print axioms unit_affine_transition_graph
#print axioms unit_affine_transition_unique
#print axioms unit_affine_transition_bijective
#print axioms unit_affine_transition_compose
#print axioms unit_affine_power_block_compose
#print axioms unit_affine_masked_series

end SemiprimeDiscussion
