import Wimmelbilder.MonomialCertificate
import Wimmelbilder.BinaryPowerRelationReadout
import Mathlib.Logic.Equiv.Basic

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section
variable {I G : Type*} [Fintype I] [CommGroup G]

/-- Literal row-wise monomials with signed integer exponents. -/
def rootMonomialTransform (E : I → I → ℤ) (x : I → G) : I → G :=
  fun i => ∏ j, x j ^ E i j

/-- Expanding and exchanging the actual products gives integer matrix
composition, before any inverse or square-fiber hypothesis is imposed. -/
theorem root_monomial_transform_comp (E F : I → I → ℤ) (x : I → G) :
    rootMonomialTransform E (rootMonomialTransform F x) =
      rootMonomialTransform (fun i k => ∑ j, E i j * F j k) x := by
  funext i
  change (∏ j, (∏ k, x k ^ F j k) ^ E i j) =
    ∏ k, x k ^ (∑ j, E i j * F j k)
  calc
    (∏ j, (∏ k, x k ^ F j k) ^ E i j) =
        ∏ j, ∏ k, (x k ^ F j k) ^ E i j := by
      apply Finset.prod_congr rfl
      intro j _hj
      exact (Finset.prod_zpow (fun k => x k ^ F j k) Finset.univ (E i j)).symm
    _ = ∏ k, ∏ j, (x k ^ F j k) ^ E i j := Finset.prod_comm
    _ = ∏ k, x k ^ (∑ j, E i j * F j k) := by
      apply Finset.prod_congr rfl
      intro k _hk
      rw [monomial_zpow_sum]
      apply Finset.prod_congr rfl
      intro j _hj
      rw [← zpow_mul, Int.mul_comm]

private theorem root_monomial_transform_square (E : I → I → ℤ)
    (x : I → G) (i : I) :
    (rootMonomialTransform E x i) ^ 2 =
      rootMonomialTransform E (fun j => (x j) ^ 2) i := by
  simp only [rootMonomialTransform, pow_two, mul_zpow, Finset.prod_mul_distrib]

variable [DecidableEq I]

/-- The actual integer identity array acts as the identity monomial map. -/
theorem root_monomial_transform_identity (x : I → G) :
    rootMonomialTransform (fun i j => if i = j then 1 else 0) x = x := by
  funext i
  simp [rootMonomialTransform]

private theorem root_monomial_transform_inverse (E F : I → I → ℤ)
    (hEF : ∀ i k, (∑ j, E i j * F j k) = if i = k then 1 else 0)
    (x : I → G) :
    rootMonomialTransform E (rootMonomialTransform F x) = x := by
  rw [root_monomial_transform_comp]
  have he : (fun i k => ∑ j, E i j * F j k) =
      (fun i k => if i = k then 1 else 0) := by
    funext i k
    exact hEF i k
  rw [he, root_monomial_transform_identity]

/-- Two acquired integer inverse-array equations supply both inverse
maps. Bijectivity is a conclusion, not a supplied group hypothesis. -/
def unimodularRootMonomialEquiv (E F : I → I → ℤ)
    (hEF : ∀ i k, (∑ j, E i j * F j k) = if i = k then 1 else 0)
    (hFE : ∀ i k, (∑ j, F i j * E j k) = if i = k then 1 else 0) :
    (I → G) ≃ (I → G) where
  toFun := rootMonomialTransform E
  invFun := rootMonomialTransform F
  left_inv x := root_monomial_transform_inverse F E hFE x
  right_inv y := root_monomial_transform_inverse E F hEF y

/-- One actual square root for every public coordinate, including empty
individual fibers and the empty index type. -/
abbrev UnimodularRootBox (R : I → G) := ∀ i, {x : G // x ^ 2 = R i}

/-- Restrict the literal inverse monomial maps to the entire Cartesian
square-root box. Both public square equations and inverse maps are derived. -/
def unimodularRootSquareBoxEquiv (E F : I → I → ℤ)
    (hEF : ∀ i k, (∑ j, E i j * F j k) = if i = k then 1 else 0)
    (hFE : ∀ i k, (∑ j, F i j * E j k) = if i = k then 1 else 0)
    (R : I → G) :
    UnimodularRootBox R ≃ UnimodularRootBox (rootMonomialTransform E R) where
  toFun x := fun i => ⟨rootMonomialTransform E (fun j => (x j).val) i, by
    rw [root_monomial_transform_square]
    have hx : (fun j => (x j).val ^ 2) = R := funext fun j => (x j).property
    rw [hx]⟩
  invFun y := fun i => ⟨rootMonomialTransform F (fun j => (y j).val) i, by
    rw [root_monomial_transform_square]
    have hy : (fun j => (y j).val ^ 2) = rootMonomialTransform E R :=
      funext fun j => (y j).property
    rw [hy]
    exact congrFun (root_monomial_transform_inverse F E hFE R) i⟩
  left_inv x := by
    funext i
    apply Subtype.ext
    change rootMonomialTransform F
      (rootMonomialTransform E (fun j => (x j).val)) i = (x i).val
    exact congrFun (root_monomial_transform_inverse F E hFE
      (fun j => (x j).val)) i
  right_inv y := by
    funext i
    apply Subtype.ext
    change rootMonomialTransform E
      (rootMonomialTransform F (fun j => (y j).val)) i = (y i).val
    exact congrFun (root_monomial_transform_inverse E F hEF
      (fun j => (y j).val)) i

/-- Different odd powers at every output coordinate still give an exact
full-box equivalence. This reuses the explicit inverse from the preceding
binary readout module, rather than assuming independent output fibers. -/
def unimodularOddRootSquareBoxEquiv (E F : I → I → ℤ)
    (hEF : ∀ i k, (∑ j, E i j * F j k) = if i = k then 1 else 0)
    (hFE : ∀ i k, (∑ j, F i j * E j k) = if i = k then 1 else 0)
    (R : I → G) (j : I → ℕ) :
    UnimodularRootBox R ≃
      UnimodularRootBox (fun i => (rootMonomialTransform E R i) ^ (2 * j i + 1)) :=
  (unimodularRootSquareBoxEquiv E F hEF hFE R).trans
    (Equiv.piCongrRight fun i =>
      binaryPowerOddSquareFiberEquiv (rootMonomialTransform E R i) (j i))

end

#print axioms root_monomial_transform_comp
#print axioms root_monomial_transform_identity
#print axioms unimodularRootMonomialEquiv
#print axioms unimodularRootSquareBoxEquiv
#print axioms unimodularOddRootSquareBoxEquiv

end SemiprimeDiscussion
