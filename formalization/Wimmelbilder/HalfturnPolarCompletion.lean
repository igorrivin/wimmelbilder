import Mathlib.LinearAlgebra.TensorProduct.Map
import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators TensorProduct

/-! Actual bilinear and tensor identities in characteristic two.
No invariance of a supplied working space, inverse-kernel formula,
root certificate acquisition, or recursive compactness is assumed. -/

section Bilinear

variable {R V X : Type*} [CommRing R] [CharP R 2]
  [AddCommGroup V] [Module R V] [AddCommGroup X] [Module R X]

include R in
theorem halfturn_module_add_self (x : X) : x + x = 0 := by
  calc
    x + x = ((1 : R) + 1) • x := by simp [add_smul]
    _ = 0 := by rw [one_add_one_eq_two, CharTwo.two_eq_zero, zero_smul]

def halfturnDiagonal (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (x : V) : X :=
  B x (T x)

def halfturnPolar (B : V →ₗ[R] V →ₗ[R] X) (T : V →ₗ[R] V) (x y : V) : X :=
  B x (T y) + B y (T x)

/-- The image of 1+J is fixed by an actual involution J. -/
theorem halfturn_sum_fixed (J : V →ₗ[R] V)
    (hJ : ∀ x, J (J x) = x) (x : V) :
    J (x + J x) = x + J x := by
  rw [map_add, hJ]
  exact add_comm _ _

/-- Actual square-zero identity for q=1+J, rather than a supplied q²=0
premise. It uses the involution and characteristic-two cancellation. -/
theorem halfturn_sum_square_zero (J : V →ₗ[R] V)
    (hJ : ∀ x, J (J x) = x) (x : V) :
    (x + J x) + J (x + J x) = 0 := by
  rw [halfturn_sum_fixed J hJ]
  exact halfturn_module_add_self (R := R) _

/-- Two genuine polar rows express the mixed coefficient with a fixed
second vector. B need not be symmetric or alternating. -/
theorem halfturn_fixed_polar_identity
    (B : V →ₗ[R] V →ₗ[R] X) (J : V →ₗ[R] V)
    (x b : V) (hb : J b = b) :
    halfturnPolar B LinearMap.id x b + halfturnPolar B J x b =
      B b (x + J x) := by
  simp only [halfturnPolar, LinearMap.id_apply, hb]
  calc
    (B x b + B b x) + (B x b + B b (J x)) =
        (B x b + B x b) + (B b x + B b (J x)) := by ac_rfl
    _ = B b (x + J x) := by
      rw [halfturn_module_add_self (R := R)]
      simp only [zero_add, map_add]

/-- A retained section/preimage turns the preceding equation into an
actual low-by-low coefficient identity. -/
theorem halfturn_fixed_section_polar
    (B : V →ₗ[R] V →ₗ[R] X) (J : V →ₗ[R] V)
    (x a b : V) (hx : x + J x = a) (hb : J b = b) :
    halfturnPolar B LinearMap.id x b + halfturnPolar B J x b = B b a := by
  rw [halfturn_fixed_polar_identity B J x b hb, hx]

/-- Paired diagonal rows form a mixed row when the scale commutes with J. -/
theorem halfturn_paired_diagonal
    (B : V →ₗ[R] V →ₗ[R] X) (J T : V →ₗ[R] V)
    (hcomm : ∀ x, J (T x) = T (J x)) (x : V) :
    halfturnDiagonal B T x + halfturnDiagonal B (J.comp T) x =
      B x (T (x + J x)) := by
  simp only [halfturnDiagonal, LinearMap.comp_apply, hcomm, map_add]

/-- The same paired-row identity retains both ordered mixed operands. -/
theorem halfturn_paired_polar
    (B : V →ₗ[R] V →ₗ[R] X) (J T : V →ₗ[R] V)
    (hcomm : ∀ x, J (T x) = T (J x)) (x y : V) :
    halfturnPolar B T x y + halfturnPolar B (J.comp T) x y =
      B x (T (y + J y)) + B y (T (x + J x)) := by
  simp only [halfturnPolar, LinearMap.comp_apply, hcomm, map_add]
  ac_rfl

end Bilinear

section SectionLift

variable {R V W X : Type*} [CommRing R] [CharP R 2]
  [AddCommGroup V] [Module R V] [AddCommGroup W] [Module R W]
  [AddCommGroup X] [Module R X]

/-- A structural section relation q*s=iota and an intertwined scale lift
a lower diagonal to two actual top diagonal rows. -/
theorem halfturn_section_diagonal
    (B : V →ₗ[R] V →ₗ[R] X) (J T : V →ₗ[R] V)
    (s iota : W →ₗ[R] V) (C : W →ₗ[R] W)
    (hcomm : ∀ x, J (T x) = T (J x))
    (hsection : ∀ a, s a + J (s a) = iota a)
    (haction : ∀ a, T (iota a) = iota (C a)) (a : W) :
    halfturnDiagonal B T (s a) + halfturnDiagonal B (J.comp T) (s a) =
      B (s a) (iota (C a)) := by
  rw [halfturn_paired_diagonal B J T hcomm, hsection, haction]

theorem halfturn_section_polar
    (B : V →ₗ[R] V →ₗ[R] X) (J T : V →ₗ[R] V)
    (s iota : W →ₗ[R] V) (C : W →ₗ[R] W)
    (hcomm : ∀ x, J (T x) = T (J x))
    (hsection : ∀ a, s a + J (s a) = iota a)
    (haction : ∀ a, T (iota a) = iota (C a)) (a b : W) :
    halfturnPolar B T (s a) (s b) +
        halfturnPolar B (J.comp T) (s a) (s b) =
      B (s a) (iota (C b)) + B (s b) (iota (C a)) := by
  rw [halfturn_paired_polar B J T hcomm, hsection, hsection, haction, haction]

/-- Actual tensor coefficient version of the two-polar low-by-low rule. -/
theorem halfturn_low_tensor_two_polars
    (J : V →ₗ[R] V) (s iota : W →ₗ[R] V)
    (hsection : ∀ a, s a + J (s a) = iota a)
    (hfixed : ∀ b, J (iota b) = iota b) (a b : W) :
    halfturnPolar (TensorProduct.mk R V V) LinearMap.id (s a) (iota b) +
        halfturnPolar (TensorProduct.mk R V V) J (s a) (iota b) =
      iota b ⊗ₜ[R] iota a := by
  exact halfturn_fixed_section_polar (TensorProduct.mk R V V) J
    (s a) (iota a) (iota b) (hsection a) (hfixed b)

/-- The supplied section and inclusion induce an actual tensor map.
Its lower diagonal image is a sum of two top diagonal coefficient rows. -/
theorem halfturn_tensor_section_diagonal
    (J T : V →ₗ[R] V) (s iota : W →ₗ[R] V) (C : W →ₗ[R] W)
    (hcomm : ∀ x, J (T x) = T (J x))
    (hsection : ∀ a, s a + J (s a) = iota a)
    (haction : ∀ a, T (iota a) = iota (C a)) (a : W) :
    TensorProduct.map s iota (a ⊗ₜ[R] C a) =
      halfturnDiagonal (TensorProduct.mk R V V) T (s a) +
        halfturnDiagonal (TensorProduct.mk R V V) (J.comp T) (s a) := by
  rw [TensorProduct.map_tmul]
  exact (halfturn_section_diagonal (TensorProduct.mk R V V) J T s iota C
    hcomm hsection haction a).symm

/-- The same actual tensor map lifts a lower polar coefficient row. -/
theorem halfturn_tensor_section_polar
    (J T : V →ₗ[R] V) (s iota : W →ₗ[R] V) (C : W →ₗ[R] W)
    (hcomm : ∀ x, J (T x) = T (J x))
    (hsection : ∀ a, s a + J (s a) = iota a)
    (haction : ∀ a, T (iota a) = iota (C a)) (a b : W) :
    TensorProduct.map s iota (a ⊗ₜ[R] C b + b ⊗ₜ[R] C a) =
      halfturnPolar (TensorProduct.mk R V V) T (s a) (s b) +
        halfturnPolar (TensorProduct.mk R V V) (J.comp T) (s a) (s b) := by
  rw [map_add, TensorProduct.map_tmul, TensorProduct.map_tmul]
  exact (halfturn_section_polar (TensorProduct.mk R V V) J T s iota C
    hcomm hsection haction a b).symm

/-- A finite coefficient certificate is transported with its exact
coefficients. Per-generator identities are established above for the
diagonal and polar menu; a lower scalar answer is not this hypothesis. -/
theorem halfturn_tensor_coefficient_certificate
    {I : Type*} (indices : Finset I) (coeff : I → R)
    (s iota : W →ₗ[R] V) (lower : I → W ⊗[R] W) (upper : I → V ⊗[R] V)
    (hlift : ∀ i ∈ indices, TensorProduct.map s iota (lower i) = upper i)
    (Q : W ⊗[R] W) (hQ : Q = ∑ i ∈ indices, coeff i • lower i) :
    TensorProduct.map s iota Q = ∑ i ∈ indices, coeff i • upper i := by
  rw [hQ, map_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [map_smul, hlift i hi]

end SectionLift

#print axioms halfturn_module_add_self
#print axioms halfturn_sum_fixed
#print axioms halfturn_sum_square_zero
#print axioms halfturn_fixed_polar_identity
#print axioms halfturn_fixed_section_polar
#print axioms halfturn_paired_diagonal
#print axioms halfturn_paired_polar
#print axioms halfturn_section_diagonal
#print axioms halfturn_section_polar
#print axioms halfturn_low_tensor_two_polars
#print axioms halfturn_tensor_section_diagonal
#print axioms halfturn_tensor_section_polar
#print axioms halfturn_tensor_coefficient_certificate

end SemiprimeDiscussion
