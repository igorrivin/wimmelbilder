import Wimmelbilder.CommonValueBinaryForm
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.RingTheory.IntegralClosure.Algebra.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-! Actual endpoint integrality. The two integer polynomial values one
produce signed-monic Mobius polynomials at a supplied field root. Both
the ratio and its inverse are proved integral; no integrality premise
on either element is used. Their inverse identities then produce a unit
of the actual integral closure. Norms, source laws and costs are outside
this finite algebra statement. -/

private theorem endpoint_atom_ne_zero
    {K : Type*} [Field K] [Algebra ℤ K]
    (f : ℤ[X]) (w : ℤ) (α : K) (hw : f.eval w = 1)
    (hroot : f.eval₂ (algebraMap ℤ K) α = 0) :
    algebraMap ℤ K w - α ≠ 0 := by
  intro hz
  have ha : α = algebraMap ℤ K w := (sub_eq_zero.mp hz).symm
  rw [ha, eval₂_at_apply, hw, map_one] at hroot
  exact one_ne_zero hroot

private theorem endpoint_homogeneous_scale
    {K : Type*} [Field K] (φ : ℤ →+* K)
    (p : ℤ[X]) (d : ℕ) (hdegree : p.natDegree ≤ d) (u β : K) :
    commonBinaryValue (fun j => φ (p.coeff j)) d u (β * u) =
      u ^ d * p.eval₂ φ β := by
  rw [eval₂_eq_sum_range' φ (show p.natDegree < d + 1 by omega)]
  unfold commonBinaryValue
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j hj
  have hjd : j ≤ d := by have := Finset.mem_range.mp hj; omega
  calc
    φ (p.coeff j) * u ^ (d - j) * (β * u) ^ j =
        (u ^ (d - j) * u ^ j) * (φ (p.coeff j) * β ^ j) := by
          rw [mul_pow]
          ring
    _ = u ^ d * (φ (p.coeff j) * β ^ j) := by
      rw [← pow_add, Nat.sub_add_cancel hjd]

private theorem endpoint_transform_root
    {K : Type*} [Field K] (φ : ℤ →+* K)
    (p : ℤ[X]) (d : ℕ) (hdegree : p.natDegree ≤ d)
    (δ : ℤ) (x β : K)
    (hlinear : -φ δ * x = β * (1 - x))
    (hroot : p.eval₂ φ β = 0) :
    (commonValueTransform p.coeff d 1 δ).eval₂ φ x = 0 := by
  have he : (commonValueTransform p.coeff d 1 δ).eval₂ φ x =
      commonBinaryValue (fun j => φ (p.coeff j)) d (1 - x) (-φ δ * x) := by
    simp only [commonValueTransform, commonBinaryValue, eval₂_finsetSum,
      eval₂_mul, eval₂_pow, eval₂_sub, eval₂_neg, eval₂_one,
      eval₂_C, eval₂_X, map_one, one_mul]
  rw [he, hlinear, endpoint_homogeneous_scale φ p d hdegree, hroot, mul_zero]

/-- The endpoint equations and the actual field root acquire a monic
integer annihilator of the displayed ratio. The input polynomial need
not itself be monic, and distinct endpoints are unnecessary. -/
theorem endpoint_ratio_monic_annihilator
    {K : Type*} [Field K] [Algebra ℤ K]
    (f : ℤ[X]) (w0 wi : ℤ) (α : K)
    (hw0 : f.eval w0 = 1) (hwi : f.eval wi = 1)
    (hroot : f.eval₂ (algebraMap ℤ K) α = 0) :
    ∃ P : ℤ[X], P.Monic ∧
      P.eval₂ (algebraMap ℤ K)
        ((algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α)) = 0 := by
  let φ : ℤ →+* K := algebraMap ℤ K
  let p : ℤ[X] := f.comp (X + C wi)
  let d := p.natDegree + 2
  let δ := w0 - wi
  let x := (φ wi - α) / (φ w0 - α)
  have hd : 2 ≤ d := by omega
  have hdegree : p.natDegree ≤ d := by omega
  have hzero : p.coeff 0 = (1 : ℤ) := by
    simpa [p, coeff_zero_eq_eval_zero] using hwi
  have hvalue : commonBinaryValue p.coeff d 1 δ = (1 : ℤ) := by
    have he := eval_eq_sum_range' (p := p)
      (n := d + 1) (show p.natDegree < d + 1 by omega) δ
    have hp : p.eval δ = 1 := by simpa [p, δ] using hw0
    simpa only [commonBinaryValue, one_pow, mul_one, hp] using he.symm
  obtain ⟨Q, I, hfactor, _hconstant, hmonic, _hinverse, _hrootinverse⟩ :=
    common_value_unit_polynomial.{0} p.coeff d hd 1 δ 1 1 0
      (by decide) (by ring) (one_dvd _) hzero hvalue
  have hden : φ w0 - α ≠ 0 := endpoint_atom_ne_zero f w0 α hw0 hroot
  have hlinear : -φ δ * x = (α - φ wi) * (1 - x) := by
    dsimp [δ, x]
    rw [map_sub]
    field_simp [hden]
    ring
  have hpRoot : p.eval₂ φ (α - φ wi) = 0 := by
    change (f.comp (X + C wi)).eval₂ φ (α - φ wi) = 0
    rw [eval₂_comp]
    have he : (X + C wi : ℤ[X]).eval₂ φ (α - φ wi) = α := by
      rw [eval₂_add, eval₂_X, eval₂_C, sub_add_cancel]
    rw [he]
    exact hroot
  have hT := endpoint_transform_root φ p d hdegree δ x (α - φ wi) hlinear hpRoot
  have hTQ : commonValueTransform p.coeff d 1 δ = Q := by simpa using hfactor
  rw [hTQ] at hT
  refine ⟨C ((-1 : ℤ) ^ d) * Q, hmonic, ?_⟩
  change (C ((-1 : ℤ) ^ d) * Q).eval₂ φ x = 0
  rw [eval₂_mul, eval₂_C, hT, mul_zero]

/-- Both endpoints produce actual integral elements, including the
inverse of the ratio. There is no supplied integrality hypothesis. -/
theorem endpoint_ratio_and_inverse_integral
    {K : Type*} [Field K] [Algebra ℤ K]
    (f : ℤ[X]) (w0 wi : ℤ) (α : K)
    (hw0 : f.eval w0 = 1) (hwi : f.eval wi = 1)
    (hroot : f.eval₂ (algebraMap ℤ K) α = 0) :
    IsIntegral ℤ ((algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α)) ∧
      IsIntegral ℤ (((algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α))⁻¹) := by
  obtain ⟨P, hP, hPr⟩ := endpoint_ratio_monic_annihilator f w0 wi α hw0 hwi hroot
  obtain ⟨Q, hQ, hQr⟩ := endpoint_ratio_monic_annihilator f wi w0 α hwi hw0 hroot
  constructor
  · exact ⟨P, hP, hPr⟩
  · simpa only [inv_div] using (show IsIntegral ℤ
      ((algebraMap ℤ K w0 - α) / (algebraMap ℤ K wi - α)) from ⟨Q, hQ, hQr⟩)

/-- The ratio is a unit of the actual integral closure, with its field
inverse certified integral by the endpoint equations. -/
theorem endpoint_ratio_global_unit
    {K : Type*} [Field K] [Algebra ℤ K]
    (f : ℤ[X]) (w0 wi : ℤ) (α : K)
    (hw0 : f.eval w0 = 1) (hwi : f.eval wi = 1)
    (hroot : f.eval₂ (algebraMap ℤ K) α = 0) :
    ∃ hint : IsIntegral ℤ
        ((algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α)),
      IsUnit (⟨(algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α), hint⟩ :
        integralClosure ℤ K) := by
  obtain ⟨hint, hinv⟩ := endpoint_ratio_and_inverse_integral f w0 wi α hw0 hwi hroot
  have hnum := endpoint_atom_ne_zero f wi α hwi hroot
  have hden := endpoint_atom_ne_zero f w0 α hw0 hroot
  have hne : (algebraMap ℤ K wi - α) / (algebraMap ℤ K w0 - α) ≠ 0 :=
    div_ne_zero hnum hden
  refine ⟨hint, ⟨⟨⟨_, hint⟩, ⟨_, hinv⟩, ?_, ?_⟩, rfl⟩⟩
  · apply Subtype.ext
    exact mul_inv_cancel₀ hne
  · apply Subtype.ext
    exact inv_mul_cancel₀ hne

#print axioms endpoint_atom_ne_zero
#print axioms endpoint_homogeneous_scale
#print axioms endpoint_transform_root
#print axioms endpoint_ratio_monic_annihilator
#print axioms endpoint_ratio_and_inverse_integral
#print axioms endpoint_ratio_global_unit

end SemiprimeDiscussion
