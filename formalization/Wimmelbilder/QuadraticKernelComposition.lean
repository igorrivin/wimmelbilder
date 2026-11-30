import Wimmelbilder.QuadraticSquareClassKernel
import Wimmelbilder.KernelParityLift

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Compose the acquired quadratic descent certificates with the actual
integer row matrix and its binary original-coordinate product. The field
root is converted to a unit using its nonzero square; a unit root is not
an extra premise. Source laws, basis acquisition, and costs are ordinary. -/

private theorem quadratic_kernel_field_unit_square_iff {K : Type*}
    [Field K] (a : Kˣ) :
    (∃ y : K, y ^ 2 = (a : K)) ↔ ∃ y : Kˣ, y ^ 2 = a := by
  constructor
  · rintro ⟨y, hy⟩
    have hy0 : y ≠ 0 := by
      intro hz
      apply Units.ne_zero a
      rw [← hy, hz]
      simp
    refine ⟨Units.mk0 y hy0, ?_⟩
    apply Units.ext
    change y ^ 2 = (a : K)
    exact hy
  · rintro ⟨y, hy⟩
    refine ⟨(y : K), ?_⟩
    have h := congrArg (fun u : Kˣ => (u : K)) hy
    simpa only [Units.val_pow_eq_pow_val] using h

/-- The full original-row square criterion. The entries of the matrix
are literal integer exponents, while natural column multiplicities include
the intended binary choices. Parity reduction uses the checked even-part
correction; the powered descent certificates are derived from the supplied
row identities rather than assumed for the selected product. -/
theorem quadratic_original_row_kernel_iff
    {F K I J : Type*} [Field F] [Field K] [Fintype I] [Fintype J]
    (Q : QuadraticBasisPresentation F K)
    (htwo : (2 : F) ≠ 0) (hD : Q.discr ≠ 0)
    (x : I → Kˣ) (B : I → J → ℤ) (c : J → ℕ)
    (κ : J → F) (ρ : J → K)
    (hκ : ∀ j, κ j ≠ 0) (hρ : ∀ j, ρ j ≠ 0)
    (hc : ∀ j,
      ((∏ i, x i ^ B i j : Kˣ) : K) * Q.scalar (κ j) = (ρ j) ^ 2) :
    (∃ y : K, y ^ 2 =
      ((∏ i, x i ^ ((∑ j, B i j * (c j : ℤ)) % 2) : Kˣ) : K)) ↔
      (∃ q : F, q ^ 2 = ∏ j, (κ j) ^ c j) ∨
      ∃ q : F, q ^ 2 = (∏ j, (κ j) ^ c j) / Q.discr := by
  classical
  let row : J → Kˣ := fun j => ∏ i, x i ^ B i j
  have hcpow : ∀ j,
      ((row j : K) ^ c j) * Q.scalar ((κ j) ^ c j) =
        ((ρ j) ^ c j) ^ 2 := by
    intro j
    calc
      _ = ((row j : K) * Q.scalar (κ j)) ^ c j := by rw [map_pow, mul_pow]
      _ = ((ρ j) ^ 2) ^ c j := congrArg (fun a : K => a ^ c j) (hc j)
      _ = ((ρ j) ^ c j) ^ 2 := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  have hfieldRows :
      (∃ y : K, y ^ 2 = ((∏ j, (row j) ^ (c j : ℤ) : Kˣ) : K)) ↔
        (∃ q : F, q ^ 2 = ∏ j, (κ j) ^ c j) ∨
        ∃ q : F, q ^ 2 = (∏ j, (κ j) ^ c j) / Q.discr := by
    have h := quadratic_two_pass_kernel_iff Q htwo hD Finset.univ
      (fun j => (row j : K) ^ c j) (fun j => (ρ j) ^ c j)
      (fun j => (κ j) ^ c j)
      (fun j _ => pow_ne_zero _ (hκ j))
      (fun j _ => pow_ne_zero _ (hρ j)) (fun j _ => hcpow j)
    simpa only [Units.coe_prod, Units.val_zpow_eq_zpow_val,
      zpow_natCast, Units.val_pow_eq_pow_val] using h
  exact (quadratic_kernel_field_unit_square_iff _).trans
    ((kernel_parity_square_iff x B (fun j => (c j : ℤ))).symm.trans
      ((quadratic_kernel_field_unit_square_iff _).symm.trans hfieldRows))

#print axioms quadratic_original_row_kernel_iff

end SemiprimeDiscussion
