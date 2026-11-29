import Wimmelbilder.NormCertificateReadout
import Wimmelbilder.TranslatedHelperUnit

namespace SemiprimeDiscussion

open Polynomial
set_option autoImplicit false

/-! The actual first-order Taylor quotient controls a parent derivative
from two value congruences. All modular inverses below are literal
integer Bezout certificates; no simple-root conclusion is assumed. -/

/-- Acquire the second-order remainder from two actual linear-factor
divisions and formal differentiation, over any commutative ring. -/
theorem parent_root_taylor_quotient {R : Type*} [CommRing R]
    (F : R[X]) (s : R) :
    ∃ Q : R[X],
      F - C (F.eval s) - C (F.derivative.eval s) * (X - C s) =
        (X - C s) ^ 2 * Q := by
  obtain ⟨P, hP⟩ := translated_polynomial_quotient F (-s)
  simp only [neg_neg, map_neg, ← sub_eq_add_neg] at hP
  have hd := congrArg (fun p : R[X] => p.derivative.eval s) hP
  simp only [derivative_sub, derivative_C, derivative_mul, derivative_X,
    eval_sub, eval_mul, eval_add, eval_X, eval_C,
    sub_zero, sub_self, one_mul, zero_mul, add_zero] at hd
  obtain ⟨Q, hQ⟩ := translated_polynomial_quotient P (-s)
  simp only [neg_neg, map_neg, ← sub_eq_add_neg] at hQ
  refine ⟨Q, ?_⟩
  calc
    F - C (F.eval s) - C (F.derivative.eval s) * (X - C s) =
        (X - C s) * (P - C (P.eval s)) := by rw [hP, hd]; ring
    _ = (X - C s) ^ 2 * Q := by rw [hQ]; ring

private theorem parent_root_taylor_eval {R : Type*} [CommRing R]
    (F : R[X]) (s x : R) :
    ∃ q : R, F.eval x = F.eval s +
      (x - s) * F.derivative.eval s + (x - s) ^ 2 * q := by
  obtain ⟨Q, hQ⟩ := parent_root_taylor_quotient F s
  have he := congrArg (fun p : R[X] => p.eval x) hQ
  simp only [eval_sub, eval_mul, eval_C, eval_pow, eval_X] at he
  refine ⟨Q.eval x, ?_⟩
  calc
    F.eval x = ((x - s) ^ 2 * Q.eval x +
        F.derivative.eval s * (x - s)) + F.eval s :=
      eq_add_of_sub_eq (eq_add_of_sub_eq he)
    _ = _ := by ring

/-- Actual congruences for the two points, their gap and their values
derive both the parent root and its scaled derivative congruence.
The modulus need not be prime; only cancellation and the supplied
inverse of delta are used. -/
theorem parent_root_two_value_congruence
    (F : ℤ[X]) (l s x₁ x₂ δ η z₁ z₂ δi δb : ℤ)
    (hl : l ≠ 0) (hδ : δ * δi + l * δb = 1)
    (hx₁ : l ∣ x₁ - s) (hx₂ : l ∣ x₂ - s)
    (hgap : l ^ 2 ∣ x₁ - x₂ - l * δ * η)
    (hv₁ : l ^ 2 ∣ F.eval x₁ - l * δ * z₁)
    (hv₂ : l ^ 2 ∣ F.eval x₂ - l * δ * z₂) :
    l ∣ F.eval s ∧
      l ∣ η * F.derivative.eval s - (z₁ - z₂) := by
  obtain ⟨u₁, hu₁⟩ := hx₁
  obtain ⟨u₂, hu₂⟩ := hx₂
  obtain ⟨v₁, hv₁⟩ := hv₁
  obtain ⟨v₂, hv₂⟩ := hv₂
  obtain ⟨w, hw⟩ := hgap
  obtain ⟨q₁, hq₁⟩ := parent_root_taylor_eval F s x₁
  obtain ⟨q₂, hq₂⟩ := parent_root_taylor_eval F s x₂
  let D := F.derivative.eval s
  let E := η * D - (z₁ - z₂)
  let T := v₁ - v₂ - w * D - u₁ ^ 2 * q₁ + u₂ ^ 2 * q₂
  have hx : x₁ - x₂ = l * (u₁ - u₂) := by
    nlinarith only [hu₁, hu₂]
  have hdiff : F.eval x₁ - F.eval x₂ =
      (x₁ - x₂) * D + l ^ 2 * (u₁ ^ 2 * q₁ - u₂ ^ 2 * q₂) := by
    rw [hq₁, hq₂, hu₁, hu₂, hx]
    dsimp [D]
    ring
  have hscaled : l * (δ * E) = l * (l * T) := by
    have hg : x₁ - x₂ = l ^ 2 * w + l * δ * η := eq_add_of_sub_eq hw
    have he₁ : F.eval x₁ = l ^ 2 * v₁ + l * δ * z₁ := eq_add_of_sub_eq hv₁
    have he₂ : F.eval x₂ = l ^ 2 * v₂ + l * δ * z₂ := eq_add_of_sub_eq hv₂
    rw [hg, he₁, he₂] at hdiff
    dsimp [E, T]
    nlinarith only [hdiff]
  have hc : δ * E = l * T := mul_left_cancel₀ hl hscaled
  constructor
  · refine ⟨δ * z₁ + l * v₁ - u₁ * D - l * u₁ ^ 2 * q₁, ?_⟩
    have he₁ : F.eval x₁ = l ^ 2 * v₁ + l * δ * z₁ := eq_add_of_sub_eq hv₁
    rw [hu₁, he₁] at hq₁
    dsimp [D]
    nlinarith only [hq₁]
  · refine ⟨T * δi + δb * E, ?_⟩
    change E = _
    calc
      E = (δ * δi + l * δb) * E := by rw [hδ, one_mul]
      _ = (δ * E) * δi + l * (δb * E) := by ring
      _ = l * (T * δi + δb * E) := by rw [hc]; ring

/-- An actual inverse of the gap factor yields the normalized derivative
and equivalence of simplicity with the target-residue inequality. -/
theorem parent_root_simple_iff
    (F : ℤ[X]) (l s x₁ x₂ δ η z₁ z₂ δi δb ηi ηb : ℤ)
    (hl : l ≠ 0) (hδ : δ * δi + l * δb = 1)
    (hη : η * ηi + l * ηb = 1)
    (hx₁ : l ∣ x₁ - s) (hx₂ : l ∣ x₂ - s)
    (hgap : l ^ 2 ∣ x₁ - x₂ - l * δ * η)
    (hv₁ : l ^ 2 ∣ F.eval x₁ - l * δ * z₁)
    (hv₂ : l ^ 2 ∣ F.eval x₂ - l * δ * z₂) :
    l ∣ F.eval s ∧
      l ∣ F.derivative.eval s - ηi * (z₁ - z₂) ∧
      (¬ l ∣ F.derivative.eval s ↔ ¬ l ∣ z₁ - z₂) := by
  obtain ⟨hroot, v, hv⟩ := parent_root_two_value_congruence
    F l s x₁ x₂ δ η z₁ z₂ δi δb hl hδ hx₁ hx₂ hgap hv₁ hv₂
  have hn : l ∣ F.derivative.eval s - ηi * (z₁ - z₂) := by
    refine ⟨ηi * v + ηb * F.derivative.eval s, ?_⟩
    calc
      F.derivative.eval s - ηi * (z₁ - z₂) =
          (η * ηi + l * ηb) * F.derivative.eval s -
            ηi * (z₁ - z₂) := by rw [hη, one_mul]
      _ = ηi * (η * F.derivative.eval s - (z₁ - z₂)) +
          l * (ηb * F.derivative.eval s) := by ring
      _ = _ := by rw [hv]; ring
  refine ⟨hroot, hn, ?_⟩
  have hdvd : l ∣ F.derivative.eval s ↔ l ∣ z₁ - z₂ := by
    constructor
    · rintro ⟨w, hw⟩
      refine ⟨η * w - v, ?_⟩
      rw [hw] at hv
      nlinarith only [hv]
    · rintro ⟨w, hw⟩
      obtain ⟨v', hv'⟩ := hn
      refine ⟨v' + ηi * w, ?_⟩
      rw [hw] at hv'
      nlinarith only [hv']
  exact not_congr hdvd

/-- The literal choices u and 3u, and their squares, each avoid any
single forbidden residue in at least one case in odd characteristic. -/
theorem parent_root_two_choice_separation {K : Type*} [Field K]
    (u a : K) (hu : u ≠ 0) (h2 : (2 : K) ≠ 0) :
    (u ≠ a ∨ 3 * u ≠ a) ∧
      (u ^ 2 ≠ a ∨ (3 * u) ^ 2 ≠ a) := by
  have hlinear : 3 * u ≠ u := by
    intro he
    have hz : (2 : K) * u = 0 := by
      calc
        (2 : K) * u = 3 * u - u := by ring
        _ = 0 := by rw [he, sub_self]
    exact mul_ne_zero h2 hu hz
  have h8 : (8 : K) ≠ 0 := by
    have h := pow_ne_zero 3 h2
    norm_num only at h
    exact h
  have hsquare : (3 * u) ^ 2 ≠ u ^ 2 := by
    intro he
    have hz : (8 : K) * u ^ 2 = 0 := by
      calc
        (8 : K) * u ^ 2 = (3 * u) ^ 2 - u ^ 2 := by ring
        _ = 0 := by rw [he, sub_self]
    exact mul_ne_zero h8 (pow_ne_zero 2 hu) hz
  constructor
  · by_cases h : u = a
    · exact Or.inr (by simpa only [← h] using hlinear)
    · exact Or.inl h
  · by_cases h : u ^ 2 = a
    · exact Or.inr (by simpa only [← h] using hsquare)
    · exact Or.inl h

#print axioms parent_root_taylor_quotient
#print axioms parent_root_two_value_congruence
#print axioms parent_root_simple_iff
#print axioms parent_root_two_choice_separation

end SemiprimeDiscussion
