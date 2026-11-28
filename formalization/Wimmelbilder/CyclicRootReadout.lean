import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.CharP.Two

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Bilinear core of the invariant cyclic-feature root readout.
    Polarization, self-adjoint transport and genuine linear-kernel closure
    are checked. The concrete dyadic group generators, their square classes,
    finite-dimensional tensor annihilator duality, mask acquisition and
    complexity are separate ordinary arguments. -/

section BilinearCore

variable {R V : Type*} [CommRing R] [CharP R 2]
  [AddCommGroup V] [Module R V]

/-- An alternating bilinear form is symmetric in characteristic two. -/
theorem cyclic_alternating_symmetric
    (B : V →ₗ[R] V →ₗ[R] R) (hAlt : ∀ x, B x x = 0) :
    ∀ x y, B x y = B y x := by
  intro x y
  have h := hAlt (x + y)
  simp only [map_add, LinearMap.add_apply] at h
  simp only [hAlt, zero_add, add_zero] at h
  exact (CharTwo.add_eq_zero.mp h).symm

/-- Polarizing an identically zero twisted diagonal gives its cross identity. -/
theorem cyclic_twisted_diagonal_polarization
    (B : V →ₗ[R] V →ₗ[R] R) (T : V →ₗ[R] V)
    (hTwist : ∀ x, B x (T x) = 0) :
    ∀ x y, B x (T y) = B y (T x) := by
  intro x y
  have h := hTwist (x + y)
  simp only [map_add, LinearMap.add_apply] at h
  simp only [hTwist, zero_add, add_zero] at h
  exact (CharTwo.add_eq_zero.mp h).symm

/-- Ordinary and twisted alternating diagonals force self-adjointness. -/
theorem cyclic_twisted_diagonal_self_adjoint
    (B : V →ₗ[R] V →ₗ[R] R) (T : V →ₗ[R] V)
    (hAlt : ∀ x, B x x = 0) (hTwist : ∀ x, B x (T x) = 0) :
    ∀ x y, B (T x) y = B x (T y) := by
  intro x y
  calc
    B (T x) y = B y (T x) := cyclic_alternating_symmetric B hAlt _ _
    _ = B x (T y) := (cyclic_twisted_diagonal_polarization B T hTwist x y).symm

end BilinearCore

section GeneralBilinear

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

/-- Commuting self-adjoint operators have a self-adjoint product. -/
theorem cyclic_self_adjoint_comp
    (B : V →ₗ[R] V →ₗ[R] R) (S T : V →ₗ[R] V)
    (hS : ∀ x y, B (S x) y = B x (S y))
    (hT : ∀ x y, B (T x) y = B x (T y))
    (hComm : ∀ x, S (T x) = T (S x)) :
    ∀ x y, B ((S.comp T) x) y = B x ((S.comp T) y) := by
  intro x y
  change B (S (T x)) y = B x (S (T y))
  calc
    B (S (T x)) y = B (T x) (S y) := hS _ _
    _ = B x (T (S y)) := hT _ _
    _ = B x (S (T y)) := congrArg (B x) (hComm y).symm

/-- Inverse self-adjointness needs no nondegeneracy of the form. -/
theorem cyclic_self_adjoint_inverse
    (B : V →ₗ[R] V →ₗ[R] R) (T : V ≃ₗ[R] V)
    (hT : ∀ x y, B (T x) y = B x (T y)) :
    ∀ x y, B (T.symm x) y = B x (T.symm y) := by
  intro x y
  have h := hT (T.symm x) (T.symm y)
  simp only [LinearEquiv.apply_symm_apply] at h
  exact h.symm

/-- Move a self-adjoint operator across a vanishing twisted diagonal. -/
theorem cyclic_square_diagonal_transport
    (B : V →ₗ[R] V →ₗ[R] R) (S T : V →ₗ[R] V)
    (hS : ∀ x y, B (S x) y = B x (S y))
    (hTwist : ∀ x, B x (T x) = 0) :
    ∀ x, B x (S (T (S x))) = 0 := by
  intro x
  exact (hS x (T (S x))).symm.trans (hTwist (S x))

/-- Genuine span closure: pairwise vanishing on a spanning family kills
the bilinear map, by applying linear-kernel closure to each argument. -/
theorem cyclic_bilinear_zero_of_spanning_pairs
    {I : Type*} (B : V →ₗ[R] V →ₗ[R] R) (u : I → V)
    (hSpan : Submodule.span R (Set.range u) = ⊤)
    (hPairs : ∀ i j, B (u i) (u j) = 0) : B = 0 := by
  have hRight (i : I) : ∀ y, B (u i) y = 0 := by
    have hKer : Submodule.span R (Set.range u) ≤ LinearMap.ker (B (u i)) := by
      apply Submodule.span_le.mpr
      rintro z ⟨j, rfl⟩
      exact hPairs i j
    intro y
    have hy : y ∈ Submodule.span R (Set.range u) := by
      rw [hSpan]
      trivial
    exact hKer hy
  have hKer : Submodule.span R (Set.range u) ≤ LinearMap.ker B := by
    apply Submodule.span_le.mpr
    rintro z ⟨i, rfl⟩
    change B (u i) = 0
    ext y
    exact hRight i y
  ext x y
  have hx : x ∈ Submodule.span R (Set.range u) := by
    rw [hSpan]
    trivial
  have hz : B x = 0 := hKer hx
  exact congrArg (fun F : V →ₗ[R] R => F y) hz

end GeneralBilinear

section CyclicAction

variable {R V G : Type*} [CommRing R]
  [AddCommGroup V] [Module R V] [CommMonoid G]

/-- Supplied square-class coverage transports all twisted diagonal zeros.
Self-adjointness of the whole action is an explicit hypothesis here;
its extension from concrete group generators is ordinary in the application. -/
theorem cyclic_square_class_diagonal_zero
    (B : V →ₗ[R] V →ₗ[R] R) (T : G → V →ₗ[R] V) (C : Set G)
    (hMul : ∀ a b x, T (a * b) x = T a (T b x))
    (hSelf : ∀ g x y, B (T g x) y = B x (T g y))
    (hCover : ∀ g, ∃ c ∈ C, ∃ h, g = c * (h * h))
    (hDiagonal : ∀ c ∈ C, ∀ x, B x (T c x) = 0) :
    ∀ g x, B x (T g x) = 0 := by
  intro g x
  obtain ⟨c, hc, h, hg⟩ := hCover g
  have heq : g = h * (c * h) := hg.trans (mul_left_comm c h h)
  rw [heq, hMul, hMul]
  exact cyclic_square_diagonal_transport B (T h) (T c) (hSelf h) (hDiagonal c hc) x

/-- A cyclic orbit span and the transported zeros force the annihilating
bilinear map itself to vanish. No spanning conclusion is assumed for B. -/
theorem cyclic_root_annihilator_zero
    (B : V →ₗ[R] V →ₗ[R] R) (T : G → V →ₗ[R] V) (C : Set G) (v : V)
    (hMul : ∀ a b x, T (a * b) x = T a (T b x))
    (hSelf : ∀ g x y, B (T g x) y = B x (T g y))
    (hCover : ∀ g, ∃ c ∈ C, ∃ h, g = c * (h * h))
    (hDiagonal : ∀ c ∈ C, ∀ x, B x (T c x) = 0)
    (hCyclic : Submodule.span R (Set.range (fun a => T a v)) = ⊤) :
    B = 0 := by
  have hAll := cyclic_square_class_diagonal_zero B T C hMul hSelf hCover hDiagonal
  apply cyclic_bilinear_zero_of_spanning_pairs B (fun a => T a v) hCyclic
  intro a b
  calc
    B (T a v) (T b v) = B v (T a (T b v)) := hSelf a _ _
    _ = B v (T (a * b) v) := congrArg (B v) (hMul a b v).symm
    _ = 0 := hAll (a * b) v

end CyclicAction

#print axioms cyclic_alternating_symmetric
#print axioms cyclic_twisted_diagonal_polarization
#print axioms cyclic_twisted_diagonal_self_adjoint
#print axioms cyclic_self_adjoint_comp
#print axioms cyclic_self_adjoint_inverse
#print axioms cyclic_square_diagonal_transport
#print axioms cyclic_bilinear_zero_of_spanning_pairs
#print axioms cyclic_square_class_diagonal_zero
#print axioms cyclic_root_annihilator_zero

end SemiprimeDiscussion
