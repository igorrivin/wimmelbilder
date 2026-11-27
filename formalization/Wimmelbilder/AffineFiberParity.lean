import Mathlib.Algebra.Group.Subgroup.Ker
import Mathlib.GroupTheory.Coset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Finite affine-fiber cardinality and parity. The additive formulation
    applies to linear systems over F₂ without introducing a rank computation.
    An affine constraint is explicitly `f x + c = b`. These results do not
    supply an algorithm for constructing that constraint from a tensor
    contraction, or for evaluating an arbitrary base/mixed contraction. -/

variable {V W : Type*} [AddCommGroup V] [AddCommGroup W]

/-- Solutions of one additive affine equation (the target may encode a whole
    vector of equations). -/
abbrev affineSolutionFiber (f : V →+ W) (c b : W) :=
  {x : V // f x + c = b}

/-- Once a solution is specified, subtracting it identifies its affine fiber
    with the kernel. This holds for arbitrary additive commutative groups. -/
def affineFiberKernelEquiv (f : V →+ W) (c b : W)
    (x₀ : V) (hx₀ : f x₀ + c = b) :
    affineSolutionFiber f c b ≃ f.ker where
  toFun x := ⟨(x : V) - x₀, by
    change f ((x : V) - x₀) = 0
    have heq : f (x : V) = f x₀ := add_right_cancel (x.property.trans hx₀.symm)
    simp [map_sub, heq]⟩
  invFun k := ⟨(k : V) + x₀, by
    have hk : f (k : V) = 0 := k.property
    simp [map_add, hk, hx₀]⟩
  left_inv x := by
    apply Subtype.ext
    exact sub_add_cancel (x : V) x₀
  right_inv k := by
    apply Subtype.ext
    exact add_sub_cancel_right (k : V) x₀

/-- Every nonempty affine fiber has the cardinality of the kernel. -/
theorem affine_fiber_card_of_point (f : V →+ W) (c b : W)
    (x₀ : V) (hx₀ : f x₀ + c = b) :
    Nat.card (affineSolutionFiber f c b) = Nat.card f.ker :=
  Nat.card_congr (affineFiberKernelEquiv f c b x₀ hx₀)

/-- An affine fiber is empty or has exactly the kernel's cardinality. -/
theorem affine_fiber_card_zero_or_kernel (f : V →+ W) (c b : W) :
    Nat.card (affineSolutionFiber f c b) = 0 ∨
      Nat.card (affineSolutionFiber f c b) = Nat.card f.ker := by
  classical
  by_cases hex : ∃ x : V, f x + c = b
  · obtain ⟨x₀, hx₀⟩ := hex
    exact Or.inr (affine_fiber_card_of_point f c b x₀ hx₀)
  · have : IsEmpty (affineSolutionFiber f c b) :=
      ⟨fun x => hex ⟨x.val, x.property⟩⟩
    exact Or.inl (Nat.card_eq_zero.mpr (Or.inl this))

/-- A kernel has exactly one element precisely when it is trivial. -/
theorem additive_kernel_card_one_iff (f : V →+ W) :
    Nat.card f.ker = 1 ↔ ∀ k, f k = 0 → k = 0 := by
  constructor
  · intro h k hk
    have hs := (Nat.card_eq_one_iff_unique.mp h).1
    have heq : (⟨k, hk⟩ : f.ker) = 0 := hs.elim _ _
    exact congrArg Subtype.val heq
  · intro h
    apply Nat.card_eq_one_iff_unique.mpr
    constructor
    · constructor
      intro x y
      apply Subtype.ext
      exact (h (x : V) x.property).trans (h (y : V) y.property).symm
    · exact ⟨0⟩

/-- Any fixed-point-free involution pairs a finite type into an even number
    of elements. The conclusion is expressed directly in F₂. -/
theorem finite_involution_card_mod_two {T : Type*} [Finite T]
    (swap : T → T) (hinv : ∀ x, swap (swap x) = x)
    (hfree : ∀ x, swap x ≠ x) :
    (Nat.card T : ZMod 2) = 0 := by
  classical
  let := Fintype.ofFinite T
  have hsum := Finset.sum_ninvolution (s := Finset.univ)
    (f := fun _ : T => (1 : ZMod 2)) swap
    (fun _ => CharTwo.add_self_eq_zero (1 : ZMod 2))
    (fun x _ => hfree x) (fun _ => Finset.mem_univ _)
    hinv
  simpa [Nat.card_eq_fintype_card] using hsum

/-- A nonzero kernel element of order two pairs the solutions of any affine
    equation, even when that equation has no solutions. -/
theorem affine_fiber_parity_of_kernel_translation [Finite V]
    (f : V →+ W) (c b : W) (k : V)
    (hk : f k = 0) (hne : k ≠ 0) (htwo : k + k = 0) :
    (Nat.card (affineSolutionFiber f c b) : ZMod 2) = 0 := by
  let swap : affineSolutionFiber f c b → affineSolutionFiber f c b :=
    fun x => ⟨(x : V) + k, by simpa [map_add, hk] using x.property⟩
  apply finite_involution_card_mod_two swap
  · intro x
    apply Subtype.ext
    change ((x : V) + k) + k = (x : V)
    rw [add_assoc, htwo, add_zero]
  · intro x heq
    have hv : (x : V) + k = (x : V) := congrArg Subtype.val heq
    exact hne (add_eq_left.mp hv)

/-- Over a finite additive group of exponent two, an affine solution count
    has odd parity exactly when there is a unique solution. In particular,
    no independence between individual equations is assumed. -/
theorem affine_fiber_parity_one_iff_unique [Finite V]
    (f : V →+ W) (c b : W) (htwo : ∀ x : V, x + x = 0) :
    (Nat.card (affineSolutionFiber f c b) : ZMod 2) = 1 ↔
      ∃! x : V, f x + c = b := by
  classical
  constructor
  · intro hodd
    have hex : ∃ x : V, f x + c = b := by
      by_contra hnone
      have : IsEmpty (affineSolutionFiber f c b) :=
        ⟨fun x => hnone ⟨x.val, x.property⟩⟩
      have hzero : Nat.card (affineSolutionFiber f c b) = 0 :=
        Nat.card_eq_zero.mpr (Or.inl inferInstance)
      rw [hzero, Nat.cast_zero] at hodd
      exact zero_ne_one hodd
    obtain ⟨x₀, hx₀⟩ := hex
    refine ⟨x₀, hx₀, ?_⟩
    intro x hx
    by_contra hne
    have hk : f (x - x₀) = 0 := by
      have heq : f x = f x₀ := add_right_cancel (hx.trans hx₀.symm)
      simp [map_sub, heq]
    have hn : x - x₀ ≠ 0 := fun h => hne (sub_eq_zero.mp h)
    have hzero := affine_fiber_parity_of_kernel_translation f c b
      (x - x₀) hk hn (htwo _)
    exact zero_ne_one (hzero.symm.trans hodd)
  · rintro ⟨x₀, hx₀, huniq⟩
    have hcard : Nat.card (affineSolutionFiber f c b) = 1 := by
      apply Nat.card_eq_one_iff_unique.mpr
      constructor
      · constructor
        intro x y
        apply Subtype.ext
        exact (huniq x.val x.property).trans (huniq y.val y.property).symm
      · exact ⟨⟨x₀, hx₀⟩⟩
    rw [hcard, Nat.cast_one]

/-- Concrete Boolean-coordinate specialization. A collection of affine
    F₂ equations can be encoded by an additive map into any additive target. -/
theorem boolean_affine_fiber_parity_one_iff_unique
    {I : Type*} [Finite I] (f : (I → ZMod 2) →+ W) (c b : W) :
    (Nat.card (affineSolutionFiber f c b) : ZMod 2) = 1 ↔
      ∃! x : I → ZMod 2, f x + c = b := by
  apply affine_fiber_parity_one_iff_unique
  intro x
  funext i
  exact CharTwo.add_self_eq_zero (x i)

#print axioms affineFiberKernelEquiv
#print axioms affine_fiber_card_of_point
#print axioms affine_fiber_card_zero_or_kernel
#print axioms additive_kernel_card_one_iff
#print axioms finite_involution_card_mod_two
#print axioms affine_fiber_parity_of_kernel_translation
#print axioms affine_fiber_parity_one_iff_unique
#print axioms boolean_affine_fiber_parity_one_iff_unique

end SemiprimeDiscussion
