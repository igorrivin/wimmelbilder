import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
attribute [local instance] Classical.propDecidable

/-! Actual finite character sums over rings, including composite `ZMod M`.
The character has values in a domain; the source ring need not be a domain.
Faithfulness means that the character takes the value one only at zero.
All cancellation below is derived by finite translation, not postulated. -/

section Character
variable {G K : Type*} [AddCommGroup G] [Fintype G]
  [CommRing K] [IsDomain K]

/-- Finite character orthogonality, proved by translating the actual sum. -/
theorem finite_character_sum (χ : AddChar G K) :
    (∑ x : G, χ x) =
      if (∀ x : G, χ x = 1) then (Fintype.card G : K) else 0 := by
  classical
  by_cases ht : ∀ x : G, χ x = 1
  · simp [ht]
  · rw [ite_eq_right ht]
    obtain ⟨z, hz⟩ := not_forall.mp ht
    have hs : (∑ x : G, χ (z + x)) = ∑ x : G, χ x :=
      Fintype.sum_bijective _ (AddGroup.addLeft_bijective z) _ _ (fun _ => rfl)
    simp_rw [χ.map_add_eq_mul] at hs
    rw [← Finset.mul_sum] at hs
    exact eq_zero_of_mul_eq_self_left hz hs

end Character

section Ring
variable {R K : Type*} [CommRing R] [Fintype R] [DecidableEq R]
  [CommRing K] [IsDomain K]

/-- A faithful additive character kills every nonzero scalar frequency. -/
theorem faithful_character_scalar_sum (χ : AddChar R K)
    (hχ : ∀ x : R, χ x = 1 ↔ x = 0) (c : R) :
    (∑ x : R, χ (c * x)) =
      if c = 0 then (Fintype.card R : K) else 0 := by
  classical
  have htr : (∀ x : R, χ.mulShift c x = 1) ↔ c = 0 := by
    constructor
    · intro h
      exact (hχ c).mp (by simpa using h 1)
    · intro hc x
      simp [hc]
  have hs := finite_character_sum (χ.mulShift c)
  simp only [htr] at hs
  simpa only [AddChar.mulShift_apply] using hs

def bilinearCharacterSum (χ : AddChar R K) (c a b : R) : K :=
  ∑ x : R, ∑ y : R, χ (c * x * y + a * x + b * y)

/-- The quadratic two-variable sum reduces to the actual affine congruence fiber. -/
theorem bilinear_character_fiber (χ : AddChar R K)
    (hχ : ∀ x : R, χ x = 1 ↔ x = 0) (c a b : R) :
    bilinearCharacterSum χ c a b =
      (Fintype.card R : K) *
        ∑ y : {y : R // c * y = -a}, χ (b * y.1) := by
  classical
  unfold bilinearCharacterSum
  rw [Finset.sum_comm]
  have hi (y : R) :
      (∑ x : R, χ (c * x * y + a * x + b * y)) =
        if c * y = -a then (Fintype.card R : K) * χ (b * y) else 0 := by
    have he (x : R) : c * x * y + a * x + b * y =
        (c * y + a) * x + b * y := by ring
    simp_rw [he, χ.map_add_eq_mul]
    rw [← Finset.sum_mul, faithful_character_scalar_sum χ hχ]
    by_cases h : c * y = -a
    · simp [h]
    · have hz : c * y + a ≠ 0 := by
        intro hz
        apply h
        exact eq_neg_of_add_eq_zero_left hz
      simp [h, hz]
  simp_rw [hi]
  rw [← Finset.sum_filter]
  rw [Finset.sum_subtype (p := fun y : R => c * y = -a) _ (by simp)]
  exact (Finset.mul_sum _ _ _).symm

/-- The actual multiplication kernel as a finite additive subgroup. -/
def characterMulKernel (c : R) : AddSubgroup R where
  carrier := {z | c * z = 0}
  zero_mem' := mul_zero c
  add_mem' := by
    intro x y hx hy
    change c * x = 0 at hx
    change c * y = 0 at hy
    change c * (x + y) = 0
    rw [mul_add, hx, hy, add_zero]
  neg_mem' := by
    intro x hx
    change c * x = 0 at hx
    change c * (-x) = 0
    rw [mul_neg, hx, neg_zero]

noncomputable instance characterMulKernelFintype (c : R) :
    Fintype (characterMulKernel c) := Fintype.ofFinite _

private def kernelCharacter (χ : AddChar R K) (c b : R) :
    AddChar (characterMulKernel c) K where
  toFun z := χ (b * (z : R))
  map_zero_eq_one' := by simp
  map_add_eq_mul' x y := by
    change χ (b * ((x : R) + (y : R))) = _
    rw [mul_add, χ.map_add_eq_mul]

/-- Cancellation on the true kernel, including a nontrivial restricted character. -/
theorem character_kernel_sum (χ : AddChar R K) (c b : R) :
    (∑ z : characterMulKernel c, χ (b * (z : R))) =
      if (∀ z : R, c * z = 0 → χ (b * z) = 1)
      then (Fintype.card (characterMulKernel c) : K) else 0 := by
  classical
  have he : (∀ z : characterMulKernel c, kernelCharacter χ c b z = 1) ↔
      (∀ z : R, c * z = 0 → χ (b * z) = 1) := by
    constructor
    · intro h z hz
      exact h ⟨z, hz⟩
    · intro h z
      exact h z z.property
  have hs := finite_character_sum (kernelCharacter χ c b)
  simp only [he] at hs
  simpa only [kernelCharacter, AddChar.coe_mk] using hs

private def characterFiberEquiv (c a y₀ : R) (hy₀ : c * y₀ = -a) :
    characterMulKernel c ≃ {y : R // c * y = -a} where
  toFun z := ⟨y₀ + z, by
    have hz : c * (z : R) = 0 := z.property
    simp [mul_add, hy₀, hz]⟩
  invFun y := ⟨y - y₀, by change c * (y.1 - y₀) = 0; rw [mul_sub, y.property, hy₀]; ring⟩
  left_inv z := by ext; simp
  right_inv y := by ext; simp

omit [IsDomain K] in
/-- The affine fiber is translated from the multiplication kernel, with its phase retained. -/
theorem character_fiber_translate (χ : AddChar R K) (c a b y₀ : R)
    (hy₀ : c * y₀ = -a) :
    (∑ y : {y : R // c * y = -a}, χ (b * y.1)) =
      χ (b * y₀) * ∑ z : characterMulKernel c, χ (b * (z : R)) := by
  classical
  rw [← Fintype.sum_equiv (characterFiberEquiv c a y₀ hy₀)
    (fun z => χ (b * (y₀ + (z : R))))
    (fun y => χ (b * y.1)) (fun _ => rfl)]
  simp_rw [mul_add, χ.map_add_eq_mul]
  exact (Finset.mul_sum _ _ _).symm

/-- Exact zero-or-phase evaluation after supplying one affine solution.
The kernel cardinal and its character restriction are genuine finite objects. -/
theorem bilinear_character_coset (χ : AddChar R K)
    (hχ : ∀ x : R, χ x = 1 ↔ x = 0) (c a b y₀ : R)
    (hy₀ : c * y₀ = -a) :
    bilinearCharacterSum χ c a b =
      (Fintype.card R : K) * χ (b * y₀) *
        (if (∀ z : R, c * z = 0 → χ (b * z) = 1)
         then (Fintype.card (characterMulKernel c) : K) else 0) := by
  rw [bilinear_character_fiber χ hχ, character_fiber_translate χ c a b y₀ hy₀,
    character_kernel_sum]
  ring

/-- The degenerate bilinear coefficient is handled without division. -/
theorem bilinear_character_zero_coefficient (χ : AddChar R K)
    (hχ : ∀ x : R, χ x = 1 ↔ x = 0) (a b : R) :
    bilinearCharacterSum χ 0 a b =
      if a = 0 ∧ b = 0 then (Fintype.card R : K) ^ 2 else 0 := by
  classical
  unfold bilinearCharacterSum
  simp_rw [zero_mul, zero_add, χ.map_add_eq_mul, ← Finset.mul_sum]
  rw [← Finset.sum_mul, faithful_character_scalar_sum χ hχ,
    faithful_character_scalar_sum χ hχ]
  by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> simp [ha, hb, pow_two]

end Ring

/-- In particular the complete sum is valid for every positive composite modulus. -/
theorem zmod_bilinear_character_fiber {M : ℕ} [NeZero M]
    {K : Type*} [CommRing K] [IsDomain K] (χ : AddChar (ZMod M) K)
    (hχ : ∀ x : ZMod M, χ x = 1 ↔ x = 0) (c a b : ZMod M) :
    bilinearCharacterSum χ c a b =
      (M : K) * ∑ y : {y : ZMod M // c * y = -a}, χ (b * y.1) := by
  simpa using bilinear_character_fiber χ hχ c a b

#print axioms finite_character_sum
#print axioms faithful_character_scalar_sum
#print axioms bilinear_character_fiber
#print axioms character_kernel_sum
#print axioms character_fiber_translate
#print axioms bilinear_character_coset
#print axioms bilinear_character_zero_coefficient
#print axioms zmod_bilinear_character_fiber

end SemiprimeDiscussion
