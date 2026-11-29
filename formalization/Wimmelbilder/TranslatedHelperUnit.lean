import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

private theorem translated_linear_factor {R : Type*} [CommRing R]
    (F : R[X]) (a : R) : X - C a ∣ F - C (F.eval a) := by
  induction F using Polynomial.induction_on' with
  | add F G hF hG =>
    convert dvd_add hF hG using 1
    simp only [Polynomial.eval_add, map_add]
    ring
  | monomial n b =>
    rw [← C_mul_X_pow_eq_monomial]
    have hpow (n : ℕ) : X - C a ∣ (X : R[X]) ^ n - (C a) ^ n := by
      induction n with
      | zero => simp
      | succ n ih =>
        obtain ⟨Q, hQ⟩ := ih
        refine ⟨X * Q + (C a) ^ n, ?_⟩
        calc
          (X : R[X]) ^ (n + 1) - (C a) ^ (n + 1) =
              X * (X ^ n - (C a) ^ n) + (X - C a) * (C a) ^ n := by ring
          _ = _ := by rw [hQ]; ring
    obtain ⟨Q, hQ⟩ := hpow n
    refine ⟨C b * Q, ?_⟩
    simp only [Polynomial.eval_mul, Polynomial.eval_pow,
      Polynomial.eval_C, Polynomial.eval_X, map_mul, map_pow]
    calc
      C b * X ^ n - C b * (C a) ^ n = C b * (X ^ n - (C a) ^ n) := by ring
      _ = _ := by rw [hQ]; ring

/-- The actual linear-factor quotient exists over any commutative ring. -/
theorem translated_polynomial_quotient {R : Type*} [CommRing R]
    (F : R[X]) (t : R) :
    ∃ Q : R[X], F - C (F.eval (-t)) = (X + C t) * Q := by
  have h := translated_linear_factor F (-t)
  obtain ⟨Q, hQ⟩ := h
  exact ⟨Q, by simpa only [map_neg, sub_neg_eq_add] using hQ⟩

/-- The literal completion polynomial, with no field or irreducibility premise. -/
noncomputable def translatedCompletion {R : Type*} [CommRing R]
    (H P : R[X]) (t : R) : R[X] := X * (X + C t) * H + P

/-- At the translated point the entire completion term vanishes. -/
theorem translated_completion_eval {R : Type*} [CommRing R]
    (H P : R[X]) (t : R) :
    (translatedCompletion H P t).eval (-t) = P.eval (-t) := by
  simp [translatedCompletion]

/-- A signed scalar value acquires a quotient and an explicit inverse at every
actual root. Neither the quotient nor unit membership is assumed. -/
theorem translated_polynomial_unit_inverse {R : Type*} [CommRing R]
    (F : R[X]) (j ε : R) (hε : ε ^ 2 = 1)
    (hvalue : F.eval (-j) = ε) :
    ∃ Q : R[X], F - C ε = (X + C j) * Q ∧
      ∀ α : R, F.eval α = 0 →
        (α + j) * (-ε * Q.eval α) = 1 ∧ IsUnit (α + j) := by
  obtain ⟨Q, hQ⟩ := translated_polynomial_quotient F j
  rw [hvalue] at hQ
  refine ⟨Q, hQ, ?_⟩
  intro α hroot
  have he := congrArg (fun F : R[X] => F.eval α) hQ
  simp only [Polynomial.eval_sub, Polynomial.eval_C, Polynomial.eval_mul,
    Polynomial.eval_add, Polynomial.eval_X, hroot, zero_sub] at he
  have hinv : (α + j) * (-ε * Q.eval α) = 1 := by
    calc
      (α + j) * (-ε * Q.eval α) = (-ε) * ((α + j) * Q.eval α) := by ring
      _ = (-ε) * (-ε) := by rw [← he]
      _ = ε ^ 2 := by ring
      _ = 1 := hε
  refine ⟨hinv, ?_⟩
  refine ⟨⟨α + j, -ε * Q.eval α, hinv, ?_⟩, rfl⟩
  simpa only [mul_comm] using hinv

/-- The actual specialization has image one either directly at t=0 or after
squaring at t=-2. This requires no field or characteristic restriction. -/
theorem translated_helper_specialization {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (α t : R) (hα : φ α = 1) :
    (φ t = 0 → φ (α + t) = 1) ∧
      (φ t = -2 → φ ((α + t) ^ 2) = 1) := by
  constructor
  · intro ht
    simp [hα, ht]
  · intro ht
    calc
      φ ((α + t) ^ 2) = (φ α + φ t) ^ 2 := by simp
      _ = 1 := by rw [hα, ht]; ring

/-- The actual inverse at a translate shifted by a killed scalar normalizes
the first translate to image one. No image-one conclusion is assumed. -/
theorem translated_pair_kernel_image {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (α j N v : R)
    (hN : φ N = 0) (hinv : (α + j + N) * v = 1) :
    φ ((α + j) * v) = 1 := by
  calc
    φ ((α + j) * v) = φ ((α + j + N) * v) := by simp [hN]
    _ = 1 := by rw [hinv, map_one]

#print axioms translated_polynomial_quotient
#print axioms translated_completion_eval
#print axioms translated_polynomial_unit_inverse
#print axioms translated_helper_specialization
#print axioms translated_pair_kernel_image

end SemiprimeDiscussion
