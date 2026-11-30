import Mathlib.RingTheory.Norm.Defs
import Mathlib.Algebra.Group.Even
import Mathlib.Tactic.Ring
import Wimmelbilder.QuadraticSquareClassKernel

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Square roots descend through an actual odd-degree field extension.
The witness is the determinant norm divided by an explicit scalar power.
No separability, normality, or supplied norm oracle is assumed. The positive
odd `finrank` equation already excludes infinite-dimensional extensions. -/

variable {F K : Type*} [Field F] [Field K]
variable [Algebra F K]

/-- An explicit square root of an odd power gives a square root of the base. -/
theorem odd_power_square_root_pullback (r : ℕ) (γ : F) (hγ : γ ≠ 0)
    (s : F) (hs : s ^ 2 = γ ^ (2 * r + 1)) :
    (s / γ ^ r) ^ 2 = γ := by
  rw [div_pow]
  apply (div_eq_iff (pow_ne_zero 2 (pow_ne_zero r hγ))).mpr
  calc
    s ^ 2 = γ ^ (2 * r + 1) := hs
    _ = γ * (γ ^ r) ^ 2 := by
      rw [pow_succ, Nat.mul_comm 2 r, pow_mul]
      ring

/-- Applying the actual field norm to a square root of a scalar gives
the scalar raised to the extension degree. -/
theorem scalar_square_root_norm_square (γ : F) (β : K)
    (hβ : β ^ 2 = algebraMap F K γ) :
    Algebra.norm F β ^ 2 = γ ^ Module.finrank F K := by
  rw [← map_pow, hβ, Algebra.norm_algebraMap]

/-- For degree `2*r+1`, the norm gives an explicit square root downstairs.
The nonzero hypothesis is needed only for the displayed denominator. -/
theorem odd_degree_norm_square_root (r : ℕ)
    (hd : Module.finrank F K = 2 * r + 1)
    (γ : F) (hγ : γ ≠ 0) (β : K)
    (hβ : β ^ 2 = algebraMap F K γ) :
    (Algebra.norm F β / γ ^ r) ^ 2 = γ := by
  apply odd_power_square_root_pullback r γ hγ
  rw [scalar_square_root_norm_square γ β hβ, hd]

/-- An odd-degree field extension creates no new scalar square classes,
including for zero. This equivalence supplies roots in both directions. -/
theorem odd_degree_square_root_exists_iff (r : ℕ)
    (hd : Module.finrank F K = 2 * r + 1) (γ : F) :
    (∃ β : K, β ^ 2 = algebraMap F K γ) ↔ ∃ b : F, b ^ 2 = γ := by
  constructor
  · rintro ⟨β, hβ⟩
    by_cases hγ : γ = 0
    · exact ⟨0, by simp [hγ]⟩
    · exact ⟨Algebra.norm F β / γ ^ r,
        odd_degree_norm_square_root r hd γ hγ β hβ⟩
  · rintro ⟨b, hb⟩
    exact ⟨algebraMap F K b, by rw [← map_pow, hb]⟩

/-- Square-class injectivity in Mathlib's `IsSquare` notation. -/
theorem odd_degree_isSquare_algebraMap_iff (r : ℕ)
    (hd : Module.finrank F K = 2 * r + 1) (γ : F) :
    IsSquare (algebraMap F K γ) ↔ IsSquare γ := by
  simp only [isSquare_iff_exists_sq]
  constructor
  · rintro ⟨β, hβ⟩
    obtain ⟨b, hb⟩ := (odd_degree_square_root_exists_iff r hd γ).mp ⟨β, hβ.symm⟩
    exact ⟨b, hb.symm⟩
  · rintro ⟨b, hb⟩
    obtain ⟨β, hβ⟩ := (odd_degree_square_root_exists_iff r hd γ).mpr ⟨b, hb.symm⟩
    exact ⟨β, hβ.symm⟩

section QuadraticOverOdd

variable {L : Type*} [Field L]

/-- A square-norm quadratic adjunction over an odd-degree extension creates
no new square roots of scalars from the original base field. The quadratic
presentation is actual basis data, and the norm is the determinant norm. -/
theorem square_norm_quadratic_over_odd_scalar_square_iff
    (r : ℕ) (hd : Module.finrank F K = 2 * r + 1)
    (Q : QuadraticBasisPresentation K L) (htwo : (2 : K) ≠ 0)
    (hδ : Q.discr ≠ 0) (s : F) (hs : s ^ 2 = Algebra.norm F Q.discr)
    (γ : F) :
    (∃ y : L, y ^ 2 = Q.scalar (algebraMap F K γ)) ↔
      ∃ b : F, b ^ 2 = γ := by
  constructor
  · intro hy
    rcases (quadratic_basis_scalar_square_iff Q htwo hδ _).mp hy with h | h
    · exact (odd_degree_square_root_exists_iff r hd γ).mp h
    · obtain ⟨q, hq⟩ := h
      by_cases hγ : γ = 0
      · exact ⟨0, by simp [hγ]⟩
      · have hprod : q ^ 2 * Q.discr = algebraMap F K γ :=
          ((div_eq_iff hδ).mp hq.symm).symm
        have hn : (Algebra.norm F q * s) ^ 2 = γ ^ (2 * r + 1) := by
          calc
            _ = Algebra.norm F (q ^ 2 * Q.discr) := by
              rw [map_mul, map_pow, mul_pow, hs]
            _ = _ := by rw [hprod, Algebra.norm_algebraMap, hd]
        exact ⟨Algebra.norm F q * s / γ ^ r,
          odd_power_square_root_pullback r γ hγ _ hn⟩
  · rintro ⟨b, hb⟩
    exact ⟨Q.scalar (algebraMap F K b), by rw [← map_pow, ← map_pow, hb]⟩

end QuadraticOverOdd

#print axioms odd_power_square_root_pullback
#print axioms scalar_square_root_norm_square
#print axioms odd_degree_norm_square_root
#print axioms odd_degree_square_root_exists_iff
#print axioms odd_degree_isSquare_algebraMap_iff
#print axioms square_norm_quadratic_over_odd_scalar_square_iff

end SemiprimeDiscussion
