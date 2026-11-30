import Wimmelbilder.QuadraticSquareClassKernel
import Wimmelbilder.QuadraticNormCoordinates

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Relative norm and exact norm-kernel descent for an actual quadratic
basis over an arbitrary scalar field. Together with the existing complete
two-pass theorem, these statements allow the same reduction at every level
of a supplied quadratic tower. Arithmetic costs and source frequency are
not hypotheses or conclusions of this algebraic module. -/

variable {F K : Type*} [Field F] [Field K]

/-- Coordinates are determined by the actual quadratic basis. The choice
is used only to define the mathematical norm; its value is unique. -/
noncomputable def quadraticBasisCoordinates
    (Q : QuadraticBasisPresentation F K) (x : K) : F × F :=
  (Classical.choose (Q.coordinates x),
    Classical.choose (Classical.choose_spec (Q.coordinates x)))

theorem quadratic_basis_coordinates_spec
    (Q : QuadraticBasisPresentation F K) (x : K) :
    x = Q.scalar (quadraticBasisCoordinates Q x).1 +
      Q.scalar (quadraticBasisCoordinates Q x).2 * Q.theta :=
  Classical.choose_spec (Classical.choose_spec (Q.coordinates x))

/-- The relative quadratic norm, not an assumed norm oracle. -/
noncomputable def quadraticBasisNorm
    (Q : QuadraticBasisPresentation F K) (x : K) : F :=
  quadraticNorm Q.discr (quadraticBasisCoordinates Q x)

theorem quadratic_basis_mul_coordinates
    (Q : QuadraticBasisPresentation F K) (a b c d : F) :
    (Q.scalar a + Q.scalar b * Q.theta) *
        (Q.scalar c + Q.scalar d * Q.theta) =
      Q.scalar (a * c + Q.discr * b * d) +
        Q.scalar (a * d + b * c) * Q.theta := by
  simp only [map_add, map_mul]
  calc
    _ = Q.scalar a * Q.scalar c +
          Q.scalar Q.discr * Q.scalar b * Q.scalar d +
          (Q.scalar a * Q.scalar d + Q.scalar b * Q.scalar c) * Q.theta +
          Q.scalar b * Q.scalar d * (Q.theta ^ 2 - Q.scalar Q.discr) := by ring
    _ = _ := by rw [Q.theta_sq]; ring

theorem quadratic_basis_norm_coordinates
    (Q : QuadraticBasisPresentation F K) (a b : F) :
    quadraticBasisNorm Q (Q.scalar a + Q.scalar b * Q.theta) =
      a ^ 2 - Q.discr * b ^ 2 := by
  have h := quadratic_basis_coordinates_unique Q _ _ a b
    (quadratic_basis_coordinates_spec Q
      (Q.scalar a + Q.scalar b * Q.theta)).symm
  simp only [quadraticBasisNorm, quadraticNorm, h.1, h.2]

theorem quadratic_basis_norm_mul
    (Q : QuadraticBasisPresentation F K) (x y : K) :
    quadraticBasisNorm Q (x * y) =
      quadraticBasisNorm Q x * quadraticBasisNorm Q y := by
  obtain ⟨a, b, hx⟩ := Q.coordinates x
  obtain ⟨c, d, hy⟩ := Q.coordinates y
  rw [hx, hy, quadratic_basis_mul_coordinates]
  simp only [quadratic_basis_norm_coordinates]
  ring

theorem quadratic_basis_norm_scalar
    (Q : QuadraticBasisPresentation F K) (a : F) :
    quadraticBasisNorm Q (Q.scalar a) = a ^ 2 := by
  simpa using quadratic_basis_norm_coordinates Q a 0

/-- A nonzero field element has nonzero relative norm. -/
theorem quadratic_basis_norm_ne_zero
    (Q : QuadraticBasisPresentation F K) (x : K) (hx : x ≠ 0) :
    quadraticBasisNorm Q x ≠ 0 := by
  obtain ⟨a, b, hab⟩ := Q.coordinates x
  rw [hab, quadratic_basis_norm_coordinates]
  intro hn
  have hp : a ^ 2 = Q.discr * b ^ 2 := sub_eq_zero.mp hn
  by_cases hb : b = 0
  · have ha : a = 0 := by
      have : a ^ 2 = 0 := by simpa [hb] using hp
      by_contra ha
      exact (pow_ne_zero 2 ha) this
    exact hx (by simp [hab, ha, hb])
  · apply quadratic_basis_discriminant_nonsquare Q
    refine ⟨a / b, ?_⟩
    rw [div_pow, hp]
    field_simp

/-- The constructed norm is a multiplicative map, including at zero. -/
noncomputable def quadraticBasisNormHom
    (Q : QuadraticBasisPresentation F K) : K →*₀ F where
  toFun := quadraticBasisNorm Q
  map_zero' := by
    simpa using quadratic_basis_norm_scalar Q 0
  map_one' := by
    simpa using quadratic_basis_norm_scalar Q 1
  map_mul' := quadratic_basis_norm_mul Q

/-- This is the actual norm product used as the first recursive input. -/
theorem quadratic_basis_norm_product {I : Type*}
    (Q : QuadraticBasisPresentation F K) (S : Finset I) (x : I → K) :
    quadraticBasisNorm Q (∏ i ∈ S, x i) =
      ∏ i ∈ S, quadraticBasisNorm Q (x i) :=
  map_prod (quadraticBasisNormHom Q) x S

/-- A scalar descent certificate necessarily passes the norm-square test.
Its norm root is given explicitly in scalar coordinates of the witness. -/
theorem quadratic_scalar_descent_has_square_norm
    (Q : QuadraticBasisPresentation F K) (a b κ : F) (ρ : K)
    (hκ : κ ≠ 0)
    (hc : (Q.scalar a + Q.scalar b * Q.theta) * Q.scalar κ = ρ ^ 2) :
    ∃ s : F, s ^ 2 = a ^ 2 - Q.discr * b ^ 2 := by
  obtain ⟨u, v, huv⟩ := Q.coordinates ρ
  have hcoord :
      Q.scalar (a * κ) + Q.scalar (b * κ) * Q.theta =
        Q.scalar (u ^ 2 + Q.discr * v ^ 2) +
          Q.scalar (2 * u * v) * Q.theta := by
    calc
      _ = (Q.scalar a + Q.scalar b * Q.theta) * Q.scalar κ := by
        simp only [map_mul]; ring
      _ = ρ ^ 2 := hc
      _ = _ := by rw [huv, quadratic_basis_square_coordinates]
  obtain ⟨ha, hb⟩ := quadratic_basis_coordinates_unique Q _ _ _ _ hcoord
  have hn :
      κ ^ 2 * (a ^ 2 - Q.discr * b ^ 2) =
        (u ^ 2 - Q.discr * v ^ 2) ^ 2 := by
    calc
      _ = (a * κ) ^ 2 - Q.discr * (b * κ) ^ 2 := by ring
      _ = (u ^ 2 + Q.discr * v ^ 2) ^ 2 -
          Q.discr * (2 * u * v) ^ 2 := by rw [ha, hb]
      _ = _ := by ring
  refine ⟨(u ^ 2 - Q.discr * v ^ 2) / κ, ?_⟩
  rw [div_pow]
  apply (div_eq_iff (pow_ne_zero 2 hκ)).mpr
  exact hn.symm.trans (mul_comm _ _)

/-- Exact relative norm-kernel descent, in both directions. The only
nonzero scalar twist comes from the smaller field; no squareclass
conclusion is assumed in the quadratic presentation. -/
theorem quadratic_norm_kernel_exact
    (Q : QuadraticBasisPresentation F K) (htwo : (2 : F) ≠ 0)
    (x : K) (hx : x ≠ 0) :
    (∃ s : F, s ^ 2 = quadraticBasisNorm Q x) ↔
      ∃ κ : F, ∃ ρ : K, κ ≠ 0 ∧ ρ ≠ 0 ∧ x * Q.scalar κ = ρ ^ 2 := by
  obtain ⟨a, b, hab⟩ := Q.coordinates x
  constructor
  · rintro ⟨s, hs⟩
    have hs' : s ^ 2 = a ^ 2 - Q.discr * b ^ 2 := by
      simpa only [hab, quadratic_basis_norm_coordinates] using hs
    simpa only [← hab] using
      quadratic_norm_square_descent Q htwo a b s (by simpa only [← hab] using hx) hs'
  · rintro ⟨κ, ρ, hκ, _, hc⟩
    rw [hab, quadratic_basis_norm_coordinates]
    exact quadratic_scalar_descent_has_square_norm Q a b κ ρ hκ (by
      simpa only [← hab] using hc)

/-- Every candidate square product is contained in the first recursive
kernel formed from the actual relative norms. -/
theorem quadratic_square_product_passes_norm_kernel {I : Type*}
    (Q : QuadraticBasisPresentation F K) (S : Finset I) (x : I → K)
    (hsq : ∃ y : K, y ^ 2 = ∏ i ∈ S, x i) :
    ∃ s : F, s ^ 2 = ∏ i ∈ S, quadraticBasisNorm Q (x i) := by
  obtain ⟨y, hy⟩ := hsq
  refine ⟨quadraticBasisNorm Q y, ?_⟩
  have hn := congrArg (quadraticBasisNorm Q) hy
  rw [quadratic_basis_norm_product] at hn
  simpa only [pow_two, quadratic_basis_norm_mul] using hn

#print axioms quadratic_basis_coordinates_spec
#print axioms quadratic_basis_mul_coordinates
#print axioms quadratic_basis_norm_coordinates
#print axioms quadratic_basis_norm_mul
#print axioms quadratic_basis_norm_scalar
#print axioms quadratic_basis_norm_ne_zero
#print axioms quadratic_basis_norm_product
#print axioms quadratic_scalar_descent_has_square_norm
#print axioms quadratic_norm_kernel_exact
#print axioms quadratic_square_product_passes_norm_kernel

end SemiprimeDiscussion
