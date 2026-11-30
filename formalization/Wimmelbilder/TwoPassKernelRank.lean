import Wimmelbilder.QuadraticSquareClassDeficit

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact rank accounting for an augmented second squareclass pass.
The first domain is the original coordinate space. The second domain is
its actual first-pass kernel with one extra scalar column. A nonzero
vertical column makes the original-coordinate projection injective;
the required kernel equivalence and rank identities are derived here.
Arithmetic identification of these maps and source frequency are separate. -/

variable {F U V : Type*} [Field F]
  [AddCommGroup U] [Module F U] [AddCommGroup V] [Module F V]
  {k : ℕ}

/-- Forget the augmented scalar coordinate and retain the actual original
coordinates of an element in the second-pass kernel. -/
def twoPassKernelProjection
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V) :
    C.ker →ₗ[F] (Fin k → F) where
  toFun z := z.val.1.val
  map_add' := by intros; rfl
  map_smul' := by intros; rfl

/-- The nonzero discriminant column rules out a nonzero vertical vector
in the kernel. Projection injectivity is a conclusion, not a premise. -/
theorem two_pass_kernel_projection_injective
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) :
    Function.Injective (twoPassKernelProjection A C) := by
  have hzero : ∀ z : C.ker, twoPassKernelProjection A C z = 0 → z = 0 := by
    intro z hz
    have hw : z.val.1 = 0 := Subtype.ext hz
    have hpair : z.val = (0, z.val.2) := Prod.ext hw rfl
    have hc : C (0, z.val.2) = 0 := by
      rw [← hpair]
      exact LinearMap.mem_ker.mp z.property
    have hsm : z.val.2 • C (0, 1) = 0 := by
      calc
        _ = C (z.val.2 • (0, 1)) := (C.map_smul _ _).symm
        _ = C (0, z.val.2) := by simp
        _ = 0 := hc
    have hs : z.val.2 = 0 := (smul_eq_zero.mp hsm).resolve_right hcol
    apply Subtype.ext
    exact Prod.ext hw hs
  intro x y hxy
  apply sub_eq_zero.mp
  apply hzero
  rw [map_sub, hxy, sub_self]

/-- Explicit equivalence with the actual projected kernel subspace. -/
noncomputable def twoPassKernelEquiv
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) :
    C.ker ≃ₗ[F] (twoPassKernelProjection A C).range :=
  LinearEquiv.ofInjective (twoPassKernelProjection A C)
    (two_pass_kernel_projection_injective A C hcol)

/-- Exact two-pass rank sum, including the augmented discriminant column. -/
theorem two_pass_kernel_rank_sum
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) :
    Module.finrank F (twoPassKernelProjection A C).range +
      Module.finrank F A.range + Module.finrank F C.range = k + 1 := by
  have hA := A.finrank_range_add_finrank_ker
  have hC := C.finrank_range_add_finrank_ker
  have he := (twoPassKernelEquiv A C hcol).finrank_eq
  simp only [Module.finrank_pi, Fintype.card_fin] at hA
  simp only [Module.finrank_prod, Module.finrank_self] at hC
  omega

/-- A nonzero original parity exists exactly when the two acquired ranks
sum to less than the augmented input dimension. -/
theorem two_pass_kernel_nonzero_iff
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) :
    (twoPassKernelProjection A C).range ≠ ⊥ ↔
      Module.finrank F A.range + Module.finrank F C.range < k + 1 := by
  have hsum := two_pass_kernel_rank_sum A C hcol
  have hz : Module.finrank F (twoPassKernelProjection A C).range = 0 ↔
      (twoPassKernelProjection A C).range = ⊥ := Submodule.finrank_eq_zero
  constructor
  · intro h
    have hn : Module.finrank F (twoPassKernelProjection A C).range ≠ 0 :=
      fun he => h (hz.mp he)
    omega
  · intro h he
    have hn := hz.mpr he
    omega

/-- A seed projection may discard helper-only directions. Its exact
kernel dimension is charged in the rank sum rather than silently removed. -/
theorem two_pass_projected_kernel_rank_sum
    {H : Type*} [AddCommGroup H] [Module F H]
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) (P : (Fin k → F) →ₗ[F] H) :
    Module.finrank F (P.comp (twoPassKernelProjection A C)).range +
      Module.finrank F (P.comp (twoPassKernelProjection A C)).ker +
      Module.finrank F A.range + Module.finrank F C.range = k + 1 := by
  have hsum := two_pass_kernel_rank_sum A C hcol
  have he := (twoPassKernelEquiv A C hcol).finrank_eq
  have hP := LinearMap.finrank_range_add_finrank_ker (K := F)
    (V := C.ker) (V₂ := H) (P.comp (twoPassKernelProjection A C))
  omega

/-- Exact useful-parity criterion after the supplied seed projection. -/
theorem two_pass_projected_kernel_nonzero_iff
    {H : Type*} [AddCommGroup H] [Module F H]
    (A : (Fin k → F) →ₗ[F] U) (C : (A.ker × F) →ₗ[F] V)
    (hcol : C (0, 1) ≠ 0) (P : (Fin k → F) →ₗ[F] H) :
    (P.comp (twoPassKernelProjection A C)).range ≠ ⊥ ↔
      Module.finrank F (P.comp (twoPassKernelProjection A C)).ker +
        Module.finrank F A.range + Module.finrank F C.range < k + 1 := by
  have hsum := two_pass_projected_kernel_rank_sum A C hcol P
  have hz : Module.finrank F (P.comp (twoPassKernelProjection A C)).range = 0 ↔
      (P.comp (twoPassKernelProjection A C)).range = ⊥ := Submodule.finrank_eq_zero
  constructor
  · intro h
    have hn : Module.finrank F (P.comp (twoPassKernelProjection A C)).range ≠ 0 :=
      fun he => h (hz.mp he)
    omega
  · intro h he
    have hn := hz.mpr he
    omega

section Pooled

variable {W H S : Type*}
  [AddCommGroup W] [Module F W] [FiniteDimensional F W]
  [AddCommGroup H] [Module F H] [FiniteDimensional F H]
  [AddCommGroup S] [Module F S]

/-- The useful-coordinate projection for a pooled augmented map. -/
def pooledKernelProjection (C : (W × H) →ₗ[F] S) : C.ker →ₗ[F] W where
  toFun z := z.val.1
  map_add' := by intros; rfl
  map_smul' := by intros; rfl

/-- The actual helper-column map, with no independence hypothesis. -/
def pooledHelperMap (C : (W × H) →ₗ[F] S) : H →ₗ[F] S where
  toFun h := C (0, h)
  map_add' := by
    intro a b
    simpa using C.map_add (0, a) (0, b)
  map_smul' := by
    intro a h
    simpa using C.map_smul a (0, h)

/-- A vertical vector in the full kernel is exactly a helper relation.
Both directions use the actual coordinate pair; no kernel dimension or
pre-existing equivalence is supplied. -/
def pooledKernelVerticalEquiv (C : (W × H) →ₗ[F] S) :
    (pooledKernelProjection C).ker ≃ₗ[F] (pooledHelperMap C).ker where
  toFun z := ⟨z.val.val.2, by
    have hz : z.val.val.1 = 0 := LinearMap.mem_ker.mp z.property
    have hpair : z.val.val = (0, z.val.val.2) := Prod.ext hz rfl
    change C (0, z.val.val.2) = 0
    rw [← hpair]
    exact LinearMap.mem_ker.mp z.val.property⟩
  invFun h := ⟨⟨(0, h.val), h.property⟩, rfl⟩
  left_inv z := by
    apply Subtype.ext
    apply Subtype.ext
    exact Prod.ext (LinearMap.mem_ker.mp z.property).symm rfl
  right_inv h := by
    apply Subtype.ext
    rfl
  map_add' := by
    intros
    apply Subtype.ext
    rfl
  map_smul' := by
    intros
    apply Subtype.ext
    rfl

/-- Complete pooled rank ledger. Dependent helper columns contribute
their actual rank, not their number and not the full kernel dimension. -/
theorem pooled_kernel_rank_sum (C : (W × H) →ₗ[F] S) :
    Module.finrank F (pooledKernelProjection C).range +
      Module.finrank F C.range =
        Module.finrank F W + Module.finrank F (pooledHelperMap C).range := by
  have hC := C.finrank_range_add_finrank_ker
  have hP := LinearMap.finrank_range_add_finrank_ker (K := F)
    (V := C.ker) (V₂ := W) (pooledKernelProjection C)
  have hD := (pooledHelperMap C).finrank_range_add_finrank_ker
  have he := (pooledKernelVerticalEquiv C).finrank_eq
  simp only [Module.finrank_prod] at hC
  omega

/-- Exact useful-parity criterion for the pooled map, allowing arbitrary
relations among the helper columns. -/
theorem pooled_kernel_nonzero_iff (C : (W × H) →ₗ[F] S) :
    (pooledKernelProjection C).range ≠ ⊥ ↔
      Module.finrank F C.range <
        Module.finrank F W + Module.finrank F (pooledHelperMap C).range := by
  have hsum := pooled_kernel_rank_sum C
  have hz : Module.finrank F (pooledKernelProjection C).range = 0 ↔
      (pooledKernelProjection C).range = ⊥ := Submodule.finrank_eq_zero
  constructor
  · intro h
    have hn : Module.finrank F (pooledKernelProjection C).range ≠ 0 :=
      fun he => h (hz.mp he)
    omega
  · intro h he
    have hn := hz.mpr he
    omega

end Pooled

#print axioms two_pass_kernel_projection_injective
#print axioms two_pass_kernel_rank_sum
#print axioms two_pass_kernel_nonzero_iff
#print axioms two_pass_projected_kernel_rank_sum
#print axioms two_pass_projected_kernel_nonzero_iff
#print axioms pooled_kernel_rank_sum
#print axioms pooled_kernel_nonzero_iff

end SemiprimeDiscussion
