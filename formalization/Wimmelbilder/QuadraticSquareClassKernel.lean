import Wimmelbilder.QuadraticSquareExtraction
import Wimmelbilder.SUnitRelationReadout

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The algebraic core of the two-pass quadratic squareclass calculation.
The presentation gives an actual quadratic basis over the scalar field.
The first pass takes the kernel of the scalar norms. Each row in that
kernel descends to one scalar squareclass. The second pass, with the
discriminant appended, describes ALL square products of these rows.
No enumeration of subsets occurs in the construction of the certificates.
Source frequency and bit-operation bounds are separate statements. -/

/-- Explicit basis data; no squareclass conclusion is an assumption. -/
structure QuadraticBasisPresentation (F K : Type*) [Field F] [Field K] where
  scalar : F →+* K
  discr : F
  theta : K
  theta_sq : theta ^ 2 = scalar discr
  coordinates : ∀ x : K, ∃ a b : F, x = scalar a + scalar b * theta
  independent : ∀ a b : F, scalar a + scalar b * theta = 0 → a = 0 ∧ b = 0

variable {F K : Type*} [Field F] [Field K]

theorem quadratic_basis_square_coordinates
    (Q : QuadraticBasisPresentation F K) (u v : F) :
    (Q.scalar u + Q.scalar v * Q.theta) ^ 2 =
      Q.scalar (u ^ 2 + Q.discr * v ^ 2) +
        Q.scalar (2 * u * v) * Q.theta :=
  quadratic_square_specialization Q.scalar Q.discr u v Q.theta Q.theta_sq

theorem quadratic_basis_coordinates_unique
    (Q : QuadraticBasisPresentation F K) (a b c d : F)
    (h : Q.scalar a + Q.scalar b * Q.theta =
      Q.scalar c + Q.scalar d * Q.theta) :
    a = c ∧ b = d := by
  have hz : Q.scalar (a - c) + Q.scalar (b - d) * Q.theta = 0 := by
    simp only [map_sub]
    calc
      _ = (Q.scalar a + Q.scalar b * Q.theta) -
          (Q.scalar c + Q.scalar d * Q.theta) := by ring
      _ = 0 := sub_eq_zero.mpr h
  obtain ⟨ha, hb⟩ := Q.independent (a - c) (b - d) hz
  exact ⟨sub_eq_zero.mp ha, sub_eq_zero.mp hb⟩

theorem quadratic_basis_scalar_injective
    (Q : QuadraticBasisPresentation F K) : Function.Injective Q.scalar := by
  intro a b h
  exact (quadratic_basis_coordinates_unique Q a 0 b 0 (by simpa using h)).1

/-- Independence of the actual quadratic basis excludes a square
discriminant; this is a consequence of the presentation, not a premise. -/
theorem quadratic_basis_discriminant_nonsquare
    (Q : QuadraticBasisPresentation F K) :
    ¬ ∃ q : F, q ^ 2 = Q.discr := by
  rintro ⟨q, hq⟩
  have hs : Q.theta ^ 2 = (Q.scalar q) ^ 2 := by
    rw [Q.theta_sq, ← hq, map_pow]
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hs with hp | hm
  · have h := Q.independent (-q) 1 (by simp [hp])
    exact one_ne_zero h.2
  · have h := Q.independent q 1 (by simp [hm])
    exact one_ne_zero h.2

theorem quadratic_basis_discriminant_ne_zero
    (Q : QuadraticBasisPresentation F K) : Q.discr ≠ 0 := by
  intro h
  apply quadratic_basis_discriminant_nonsquare Q
  exact ⟨0, by simp [h]⟩

/-- The coordinate test is equivalent to having a square root in the field. -/
theorem quadratic_basis_square_iff
    (Q : QuadraticBasisPresentation F K) (a b : F) :
    (∃ y : K, y ^ 2 = Q.scalar a + Q.scalar b * Q.theta) ↔
      QuadraticHasSquareRoot Q.discr a b := by
  constructor
  · rintro ⟨y, hy⟩
    obtain ⟨u, v, huv⟩ := Q.coordinates y
    rw [huv, quadratic_basis_square_coordinates] at hy
    exact ⟨u, v, quadratic_basis_coordinates_unique Q _ _ _ _ hy⟩
  · rintro ⟨u, v, hu, hv⟩
    refine ⟨Q.scalar u + Q.scalar v * Q.theta, ?_⟩
    rw [quadratic_basis_square_coordinates, hu, hv]

/-- Every square product must pass the first, scalar norm-square test. -/
theorem quadratic_basis_square_has_square_norm
    (Q : QuadraticBasisPresentation F K) (a b : F)
    (h : ∃ y : K, y ^ 2 = Q.scalar a + Q.scalar b * Q.theta) :
    ∃ s : F, s ^ 2 = a ^ 2 - Q.discr * b ^ 2 := by
  obtain ⟨u, v, hu, hv⟩ := (quadratic_basis_square_iff Q a b).mp h
  refine ⟨u ^ 2 - Q.discr * v ^ 2, ?_⟩
  rw [← hu, ← hv]
  exact (quadratic_square_norm_identity Q.discr u v).symm

/-- A scalar acquires a square root in a quadratic field in exactly two ways. -/
theorem quadratic_basis_scalar_square_iff
    (Q : QuadraticBasisPresentation F K)
    (htwo : (2 : F) ≠ 0) (hD : Q.discr ≠ 0) (z : F) :
    (∃ y : K, y ^ 2 = Q.scalar z) ↔
      (∃ q : F, q ^ 2 = z) ∨ ∃ q : F, q ^ 2 = z / Q.discr := by
  have h := quadratic_basis_square_iff Q z 0
  simp only [map_zero, zero_mul, add_zero] at h
  exact h.trans (quadratic_square_zero_second_div_iff Q.discr z htwo hD)

/-- The explicit norm-square descent identity, before choosing a sign. -/
theorem quadratic_norm_descent_identity
    (Q : QuadraticBasisPresentation F K) (a b s : F)
    (hs : s ^ 2 = a ^ 2 - Q.discr * b ^ 2) :
    (Q.scalar a + Q.scalar b * Q.theta) * Q.scalar (2 * (a + s)) =
      (Q.scalar a + Q.scalar b * Q.theta + Q.scalar s) ^ 2 := by
  have hscalar : Q.scalar (s ^ 2) =
      Q.scalar (a ^ 2 - Q.discr * b ^ 2) := congrArg Q.scalar hs
  simp only [map_pow, map_sub, map_mul] at hscalar
  simp only [map_mul, map_add, map_ofNat]
  calc
    _ = (Q.scalar a + Q.scalar b * Q.theta + Q.scalar s) ^ 2 -
        (Q.scalar s ^ 2 - Q.scalar a ^ 2 +
          Q.scalar Q.discr * Q.scalar b ^ 2) -
        Q.scalar b ^ 2 * (Q.theta ^ 2 - Q.scalar Q.discr) := by ring
    _ = _ := by rw [hscalar, Q.theta_sq]; ring

/-- One of the two signs gives a nonzero scalar certificate. The witness
is a literal formula, rather than a search through products. -/
theorem quadratic_norm_square_descent
    (Q : QuadraticBasisPresentation F K)
    (htwo : (2 : F) ≠ 0) (a b s : F)
    (hγ : Q.scalar a + Q.scalar b * Q.theta ≠ 0)
    (hs : s ^ 2 = a ^ 2 - Q.discr * b ^ 2) :
    ∃ κ : F, ∃ ρ : K, κ ≠ 0 ∧ ρ ≠ 0 ∧
      (Q.scalar a + Q.scalar b * Q.theta) * Q.scalar κ = ρ ^ 2 := by
  have htwoK : (2 : K) ≠ 0 := by
    intro h
    apply htwo
    apply quadratic_basis_scalar_injective Q
    simpa only [map_ofNat, map_zero] using h
  have hchoose :
      Q.scalar a + Q.scalar b * Q.theta + Q.scalar s ≠ 0 ∨
      Q.scalar a + Q.scalar b * Q.theta + Q.scalar (-s) ≠ 0 := by
    by_cases hp : Q.scalar a + Q.scalar b * Q.theta + Q.scalar s = 0
    · right
      intro hm
      apply hγ
      have hz : (2 : K) * (Q.scalar a + Q.scalar b * Q.theta) = 0 := by
        simp only [map_neg] at hm
        calc
          _ = (Q.scalar a + Q.scalar b * Q.theta + Q.scalar s) +
              (Q.scalar a + Q.scalar b * Q.theta + -Q.scalar s) := by ring
          _ = 0 := by rw [hp, hm]; ring
      exact (mul_eq_zero.mp hz).resolve_left htwoK
    · exact Or.inl hp
  have hbuild : ∀ t : F, t ^ 2 = a ^ 2 - Q.discr * b ^ 2 →
      Q.scalar a + Q.scalar b * Q.theta + Q.scalar t ≠ 0 →
      ∃ κ : F, ∃ ρ : K, κ ≠ 0 ∧ ρ ≠ 0 ∧
        (Q.scalar a + Q.scalar b * Q.theta) * Q.scalar κ = ρ ^ 2 := by
    intro t ht hρ
    have hc := quadratic_norm_descent_identity Q a b t ht
    refine ⟨2 * (a + t), _, ?_, hρ, hc⟩
    intro hκ
    rw [hκ, map_zero, mul_zero] at hc
    exact (pow_ne_zero 2 hρ) hc.symm
  rcases hchoose with hp | hm
  · exact hbuild s hs hp
  · exact hbuild (-s) (by simpa using hs) hm

/-- Descent certificates preserve precisely the square predicate. -/
theorem square_descent_certificate_iff (γ κ ρ : K)
    (hκ : κ ≠ 0) (hρ : ρ ≠ 0) (hc : γ * κ = ρ ^ 2) :
    (∃ y : K, y ^ 2 = γ) ↔ ∃ z : K, z ^ 2 = κ := by
  constructor
  · rintro ⟨y, hy⟩
    have hy0 : y ≠ 0 := by
      intro hz
      rw [hz, zero_pow (by decide : 2 ≠ 0)] at hy
      rw [← hy, zero_mul] at hc
      exact (pow_ne_zero 2 hρ) hc.symm
    refine ⟨ρ / y, ?_⟩
    rw [div_pow, ← hc, ← hy]
    field_simp [hy0]
  · rintro ⟨z, hz⟩
    have hz0 : z ≠ 0 := by
      intro heq
      apply hκ
      rw [← hz, heq]
      ring
    refine ⟨ρ / z, ?_⟩
    rw [div_pow, ← hc, hz]
    exact mul_div_cancel_right₀ γ hκ

/-- Certificates multiply while retaining the shared finite index set. -/
theorem quadratic_descent_product_certificate {I : Type*}
    (Q : QuadraticBasisPresentation F K) (S : Finset I)
    (γ ρ : I → K) (κ : I → F)
    (hc : ∀ i ∈ S, γ i * Q.scalar (κ i) = (ρ i) ^ 2) :
    (∏ i ∈ S, γ i) * Q.scalar (∏ i ∈ S, κ i) =
      (∏ i ∈ S, ρ i) ^ 2 := by
  simp only [map_prod]
  rw [← Finset.prod_mul_distrib]
  calc
    _ = ∏ i ∈ S, (ρ i) ^ 2 := Finset.prod_congr rfl hc
    _ = _ := Finset.prod_pow S 2 ρ

/-- COMPLETE second-pass kernel criterion: all subsets at once. Once the
first-pass basis rows have norm-square descent certificates, one rational
squareclass calculation with the discriminant describes their entire
quadratic squareclass kernel. -/
theorem quadratic_two_pass_kernel_iff {I : Type*}
    (Q : QuadraticBasisPresentation F K)
    (htwo : (2 : F) ≠ 0) (hD : Q.discr ≠ 0) (S : Finset I)
    (γ ρ : I → K) (κ : I → F)
    (hκ : ∀ i ∈ S, κ i ≠ 0) (hρ : ∀ i ∈ S, ρ i ≠ 0)
    (hc : ∀ i ∈ S, γ i * Q.scalar (κ i) = (ρ i) ^ 2) :
    (∃ y : K, y ^ 2 = ∏ i ∈ S, γ i) ↔
      (∃ q : F, q ^ 2 = ∏ i ∈ S, κ i) ∨
      ∃ q : F, q ^ 2 = (∏ i ∈ S, κ i) / Q.discr := by
  have hκprod : Q.scalar (∏ i ∈ S, κ i) ≠ 0 := by
    intro hz
    have heq : (∏ i ∈ S, κ i) = 0 :=
      quadratic_basis_scalar_injective Q (by simpa using hz)
    exact (Finset.prod_ne_zero_iff.mpr hκ) heq
  have hρprod : (∏ i ∈ S, ρ i) ≠ 0 := Finset.prod_ne_zero_iff.mpr hρ
  exact (square_descent_certificate_iff _ _ _ hκprod hρprod
    (quadratic_descent_product_certificate Q S γ ρ κ hc)).trans
      (quadratic_basis_scalar_square_iff Q htwo hD _)

/-- The second branch is the extra discriminant column of the rational
matrix: multiplying by D and dividing by D give the same squareclass. -/
theorem quadratic_discriminant_column_iff (D z : F) (hD : D ≠ 0) :
    (∃ q : F, q ^ 2 = z / D) ↔ ∃ q : F, q ^ 2 = z * D := by
  constructor
  · rintro ⟨q, hq⟩
    refine ⟨q * D, ?_⟩
    rw [mul_pow, hq]
    field_simp
  · rintro ⟨q, hq⟩
    refine ⟨q / D, ?_⟩
    rw [div_pow, hq]
    field_simp

/-- The exact augmented-matrix form of the second pass. Its only extra
column is the discriminant, with exponent zero or one. -/
theorem quadratic_two_pass_augmented_kernel_iff {I : Type*}
    (Q : QuadraticBasisPresentation F K)
    (htwo : (2 : F) ≠ 0) (hD : Q.discr ≠ 0) (S : Finset I)
    (γ ρ : I → K) (κ : I → F)
    (hκ : ∀ i ∈ S, κ i ≠ 0) (hρ : ∀ i ∈ S, ρ i ≠ 0)
    (hc : ∀ i ∈ S, γ i * Q.scalar (κ i) = (ρ i) ^ 2) :
    (∃ y : K, y ^ 2 = ∏ i ∈ S, γ i) ↔
      (∃ q : F, q ^ 2 = ∏ i ∈ S, κ i) ∨
      ∃ q : F, q ^ 2 = (∏ i ∈ S, κ i) * Q.discr := by
  rw [quadratic_two_pass_kernel_iff Q htwo hD S γ ρ κ hκ hρ hc]
  exact or_congr Iff.rfl (quadratic_discriminant_column_iff _ _ hD)

/-- Literal output root for an acquired rational relation. In the binary
matrix, f is zero or one; the identity holds for every natural f. -/
theorem quadratic_two_pass_root {I : Type*}
    (Q : QuadraticBasisPresentation F K) (S : Finset I)
    (γ ρ : I → K) (κ : I → F) (q : F) (f : ℕ)
    (hq0 : q ≠ 0)
    (hc : ∀ i ∈ S, γ i * Q.scalar (κ i) = (ρ i) ^ 2)
    (hq : q ^ 2 = (∏ i ∈ S, κ i) * Q.discr ^ f) :
    ((∏ i ∈ S, ρ i) * Q.theta ^ f / Q.scalar q) ^ 2 =
      ∏ i ∈ S, γ i := by
  have hqK : Q.scalar q ≠ 0 := by
    intro hz
    apply hq0
    exact quadratic_basis_scalar_injective Q (by simpa using hz)
  have htheta : (Q.theta ^ f) ^ 2 = Q.scalar (Q.discr ^ f) := by
    rw [← pow_mul, Nat.mul_comm f 2, pow_mul, Q.theta_sq, map_pow]
  have hqmap : (Q.scalar q) ^ 2 =
      Q.scalar (∏ i ∈ S, κ i) * Q.scalar (Q.discr ^ f) := by
    simpa only [map_pow, map_mul] using congrArg Q.scalar hq
  rw [div_pow, mul_pow, htheta,
    ← quadratic_descent_product_certificate Q S γ ρ κ hc]
  calc
    _ = (∏ i ∈ S, γ i) *
        (Q.scalar (∏ i ∈ S, κ i) * Q.scalar (Q.discr ^ f)) /
          (Q.scalar q) ^ 2 := by ring
    _ = _ := by rw [← hqmap]; exact mul_div_cancel_right₀ _ (pow_ne_zero 2 hqK)

#print axioms quadratic_basis_square_coordinates
#print axioms quadratic_basis_coordinates_unique
#print axioms quadratic_basis_scalar_injective
#print axioms quadratic_basis_discriminant_nonsquare
#print axioms quadratic_basis_discriminant_ne_zero
#print axioms quadratic_basis_square_iff
#print axioms quadratic_basis_square_has_square_norm
#print axioms quadratic_basis_scalar_square_iff
#print axioms quadratic_norm_descent_identity
#print axioms quadratic_norm_square_descent
#print axioms square_descent_certificate_iff
#print axioms quadratic_descent_product_certificate
#print axioms quadratic_two_pass_kernel_iff
#print axioms quadratic_discriminant_column_iff
#print axioms quadratic_two_pass_augmented_kernel_iff
#print axioms quadratic_two_pass_root

end SemiprimeDiscussion
