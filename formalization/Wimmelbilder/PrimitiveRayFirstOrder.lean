import Mathlib.Algebra.Group.Units.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.CharP.Two
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! An explicit first-order pair algebra, including actual units and
integer powers. Its multiplication is the degree-one truncation of
power-series multiplication. No formal-series or lattice enumeration
implementation is assumed or constructed here. -/

@[ext] structure FirstOrderJet (F : Type*) where
  constant : F
  linear : F

namespace FirstOrderJet

variable {F : Type*} [CommRing F]

instance : One (FirstOrderJet F) := ⟨⟨1, 0⟩⟩
instance : Mul (FirstOrderJet F) :=
  ⟨fun x y => ⟨x.constant * y.constant,
    x.constant * y.linear + x.linear * y.constant⟩⟩

@[simp] theorem one_constant : (1 : FirstOrderJet F).constant = 1 := rfl
@[simp] theorem one_linear : (1 : FirstOrderJet F).linear = 0 := rfl
@[simp] theorem mul_constant (x y : FirstOrderJet F) :
    (x*y).constant = x.constant*y.constant := rfl
@[simp] theorem mul_linear (x y : FirstOrderJet F) :
    (x*y).linear = x.constant*y.linear+x.linear*y.constant := rfl

instance : CommMonoid (FirstOrderJet F) where
  one_mul x := by ext <;> simp
  mul_one x := by ext <;> simp
  mul_assoc x y z := by ext <;> simp <;> ring
  mul_comm x y := by ext <;> simp <;> ring

/-- The pair for 1 + η ε is an actual unit, with inverse 1 - η ε. -/
def perturbation (η : F) : (FirstOrderJet F)ˣ where
  val := ⟨1, η⟩
  inv := ⟨1, -η⟩
  val_inv := by ext <;> simp
  inv_val := by ext <;> simp

@[simp] theorem perturbation_constant (η : F) :
    (perturbation η : FirstOrderJet F).constant = 1 := rfl
@[simp] theorem perturbation_linear (η : F) :
    (perturbation η : FirstOrderJet F).linear = η := rfl

theorem perturbation_mul (η ζ : F) :
    perturbation η * perturbation ζ = perturbation (η+ζ) := by
  apply Units.ext
  ext <;> simp [perturbation, add_comm]

theorem perturbation_zero : perturbation (0 : F) = 1 := by
  apply Units.ext
  rfl

theorem perturbation_inv (η : F) :
    (perturbation η)⁻¹ = perturbation (-η) := by
  apply Units.ext
  rfl

theorem perturbation_pow (η : F) (n : ℕ) :
    (perturbation η)^n = perturbation ((n:F)*η) := by
  induction n with
  | zero => simp [perturbation_zero]
  | succ n ih =>
      rw [pow_succ, ih, perturbation_mul]
      congr 1
      push_cast
      ring

/-- Signed exponents are powers in the actual unit group, not a
definition that assumes the desired coefficient. -/
theorem perturbation_zpow (η : F) (v : ℤ) :
    (perturbation η)^v = perturbation ((v:F)*η) := by
  cases v with
  | ofNat n => simpa using perturbation_pow η n
  | negSucc n =>
      rw [zpow_negSucc, perturbation_pow, perturbation_inv]
      congr 1
      push_cast
      ring

theorem perturbation_product {ι : Type*} (s : Finset ι) (η : ι → F) :
    (∏ i ∈ s, perturbation (η i)) = perturbation (∑ i ∈ s, η i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [perturbation_zero]
  | @insert i s hi ih =>
      rw [Finset.prod_insert hi, Finset.sum_insert hi, ih, perturbation_mul]

/-- The finite indexed integer-power product has exactly the expected
constant and linear coefficients. -/
theorem perturbation_integer_product {ι : Type*} (s : Finset ι)
    (η : ι → F) (v : ι → ℤ) :
    (∏ i ∈ s, (perturbation (η i))^(v i)) =
      perturbation (∑ i ∈ s, (v i:F)*η i) := by
  simp_rw [perturbation_zpow]
  exact perturbation_product s (fun i => (v i:F)*η i)

theorem integer_product_coefficients {ι : Type*} (s : Finset ι)
    (η : ι → F) (v : ι → ℤ) :
    ((∏ i ∈ s, (perturbation (η i))^(v i) : (FirstOrderJet F)ˣ) : FirstOrderJet F).constant = 1 ∧
    ((∏ i ∈ s, (perturbation (η i))^(v i) : (FirstOrderJet F)ˣ) : FirstOrderJet F).linear =
      ∑ i ∈ s, (v i:F)*η i := by
  rw [perturbation_integer_product]
  exact ⟨rfl, rfl⟩

end FirstOrderJet

/-- Explicit finite binary-linear independence, phrased as injectivity
of the actual F₂ coefficient map so no uncached basis API is needed. -/
def BinaryCoefficientIndependent {ι F : Type*} [Fintype ι]
    [CommRing F] [CharP F 2] (η : ι → F) : Prop :=
  Function.Injective (fun b : ι → ZMod 2 => ∑ i, (ZMod.cast (b i) : F) * η i)

/-- An integer Bézout certificate implies a nonzero binary coefficient
vector, for signed as well as nonnegative integer coordinates. -/
theorem bezout_binary_vector_ne_zero {ι : Type*} [Fintype ι]
    (v c : ι → ℤ) (h : ∑ i, c i * v i = 1) :
    (fun i => (v i : ZMod 2)) ≠ (fun _ => 0) := by
  intro hz
  have hc : (∑ i, (c i : ZMod 2) * (v i : ZMod 2)) = 1 := by
    simpa only [Int.cast_sum, Int.cast_mul, Int.cast_one] using
      congrArg (fun z : ℤ => (z : ZMod 2)) h
  have hv : ∀ i, (v i : ZMod 2) = 0 := fun i => congrFun hz i
  simp only [hv, mul_zero, Finset.sum_const_zero] at hc
  exact zero_ne_one hc

/-- Primitivity supplied by Bézout forces an actual odd coordinate. -/
theorem bezout_exists_odd_coordinate {ι : Type*} [Fintype ι]
    (v c : ι → ℤ) (h : ∑ i, c i * v i = 1) : ∃ i, Odd (v i) := by
  classical
  have hn := bezout_binary_vector_ne_zero v c h
  have hex : ∃ i, (v i : ZMod 2) ≠ 0 := by
    by_contra hh
    apply hn
    funext i
    by_contra hi
    exact hh ⟨i, hi⟩
  rcases hex with ⟨i, hi⟩
  refine ⟨i, ?_⟩
  have hd : ¬ (2 : ℤ) ∣ v i := by
    intro hd
    exact hi ((ZMod.intCast_zmod_eq_zero_iff_dvd (v i) 2).mpr hd)
  have hz : v i % 2 ≠ 0 := by
    simpa only [Int.dvd_iff_emod_eq_zero] using hd
  have hlow := Int.emod_nonneg (v i) (by decide : (2 : ℤ) ≠ 0)
  have hhigh := Int.emod_lt_of_pos (v i) (by decide : (0 : ℤ) < 2)
  apply Int.odd_iff.mpr
  omega

/-- Binary independence is used on the whole parity vector; the
nonzero linear coefficient is derived, not an extra assumption. -/
theorem primitive_ray_linear_ne_zero {ι F : Type*} [Fintype ι]
    [CommRing F] [CharP F 2] (η : ι → F)
    (hη : BinaryCoefficientIndependent η) (v c : ι → ℤ)
    (hprimitive : ∑ i, c i * v i = 1) :
    (∑ i, (v i:F)*η i) ≠ 0 := by
  intro hz
  have he : (fun i => (v i : ZMod 2)) = (fun _ => 0) := by
    apply hη
    simpa only [ZMod.cast_intCast', ZMod.cast_zero, zero_mul,
      Finset.sum_const_zero] using hz
  exact bezout_binary_vector_ne_zero v c hprimitive he

/-- The actual first-order pair for 1 - b times a product. -/
def firstOrderDenominator {F : Type*} [CommRing F]
    (b : F) (p : FirstOrderJet F) : FirstOrderJet F :=
  ⟨1 - b * p.constant, -b * p.linear⟩

theorem primitive_denominator_simple_zero {ι F : Type*} [Fintype ι]
    [CommRing F] [CharP F 2] (η : ι → F)
    (hη : BinaryCoefficientIndependent η) (v c : ι → ℤ)
    (hprimitive : ∑ i, c i * v i = 1) :
    let p : FirstOrderJet F := ↑(∏ i, (FirstOrderJet.perturbation (η i))^(v i))
    (firstOrderDenominator 1 p).constant = 0 ∧
      (firstOrderDenominator 1 p).linear = ∑ i, (v i:F)*η i ∧
      (firstOrderDenominator 1 p).linear ≠ 0 := by
  dsimp
  rw [FirstOrderJet.perturbation_integer_product]
  simp only [firstOrderDenominator, FirstOrderJet.perturbation_constant,
    FirstOrderJet.perturbation_linear, one_mul, sub_self, neg_one_mul]
  rw [CharTwo.neg_eq]
  exact ⟨True.intro, rfl, primitive_ray_linear_ne_zero η hη v c hprimitive⟩

theorem denominator_constant_ne_zero {ι F : Type*} [Fintype ι]
    [CommRing F] (η : ι → F) (v : ι → ℤ) (b : F) (hb : b ≠ 1) :
    let p : FirstOrderJet F := ↑(∏ i, (FirstOrderJet.perturbation (η i))^(v i))
    (firstOrderDenominator b p).constant ≠ 0 := by
  dsimp
  rw [FirstOrderJet.perturbation_integer_product]
  simpa only [firstOrderDenominator, FirstOrderJet.perturbation_constant, mul_one,
    sub_ne_zero] using Ne.symm hb

#print axioms FirstOrderJet.perturbation_zpow
#print axioms FirstOrderJet.perturbation_integer_product
#print axioms FirstOrderJet.integer_product_coefficients
#print axioms bezout_binary_vector_ne_zero
#print axioms bezout_exists_odd_coordinate
#print axioms primitive_ray_linear_ne_zero
#print axioms primitive_denominator_simple_zero
#print axioms denominator_constant_ne_zero

end SemiprimeDiscussion
