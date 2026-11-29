import Wimmelbilder.TwoPointCoefficientKernel
import Wimmelbilder.TranslatedHelperUnit
import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial
open scoped BigOperators

/-! Integral binary forms in acquired unimodular coordinates. The
two actual values force the missing linear coefficient divisibility;
the transformed quotient and its endpoint coefficients are derived.
Coordinate acquisition and the number-field interpretation are not
assumed to be formalized here. -/

def commonBinaryValue {R : Type*} [CommRing R]
    (h : ℕ → R) (d : ℕ) (x y : R) : R :=
  ∑ j ∈ Finset.range (d + 1), h j * x ^ (d - j) * y ^ j

noncomputable def commonValueTransform
    (h : ℕ → ℤ) (d : ℕ) (u D : ℤ) : ℤ[X] :=
  commonBinaryValue (fun j => C (h j)) d (1 - C u * X) (-C D * X)

private theorem common_binary_tail {R : Type*} [CommRing R]
    (h : ℕ → R) (d : ℕ) (hd : 2 ≤ d) (x y : R) :
    commonBinaryValue h d x y =
      h 0 * x ^ d + h 1 * x ^ (d - 1) * y +
        y ^ 2 * ∑ j ∈ Finset.range (d - 1),
          h (j + 2) * x ^ (d - (j + 2)) * y ^ j := by
  unfold commonBinaryValue
  rw [show d + 1 = 2 + (d - 1) by omega, Finset.sum_range_add]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero,
    Nat.sub_zero, pow_zero, mul_one, zero_add, pow_one]
  rw [Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro j _hj
  rw [show 2 + j = j + 2 by omega, pow_add]
  ring

/-- The literal two values and an acquired modular inverse force the
linear coefficient divisibility; it is not supplied as a premise. -/
theorem common_value_linear_divisibility
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (u D v a b ui ub : ℤ)
    (hunit : u * ui + v * ub = 1)
    (hD : v ∣ D ^ 2) (hzero : h 0 = a * v)
    (hvalue : commonBinaryValue h d u D = b * v) :
    v ∣ D * h 1 := by
  obtain ⟨w, hw⟩ := hD
  let T := ∑ j ∈ Finset.range (d - 1),
    h (j + 2) * u ^ (d - (j + 2)) * D ^ j
  have he := common_binary_tail h d hd u D
  rw [hzero, hvalue, hw] at he
  have hlin : v ∣ (D * h 1) * u ^ (d - 1) := by
    refine ⟨b - a * u ^ (d - 1 + 1) - w * T, ?_⟩
    have hd' : d - 1 + 1 = d := by omega
    rw [hd']
    dsimp [T] at *
    nlinarith only [he]
  have hu : Int.ModEq v (u * ui) 1 := by
    apply Int.modEq_iff_dvd.mpr
    exact ⟨ub, by linarith only [hunit]⟩
  have hp := hu.pow (d - 1)
  rw [Int.modEq_iff_dvd] at hp
  simp only [one_pow, mul_pow] at hp
  obtain ⟨w', hw'⟩ := hp
  obtain ⟨z, hz⟩ := hlin
  refine ⟨z * ui ^ (d - 1) + D * h 1 * w', ?_⟩
  calc
    D * h 1 = (D * h 1) *
        (u ^ (d - 1) * ui ^ (d - 1) + v * w') := by
          have hh : u ^ (d - 1) * ui ^ (d - 1) + v * w' = 1 := by
            linarith only [hw']
          rw [hh, mul_one]
    _ = ((D * h 1) * u ^ (d - 1)) * ui ^ (d - 1) +
        v * (D * h 1 * w') := by ring
    _ = v * (z * ui ^ (d - 1) + D * h 1 * w') := by rw [hz]; ring

private theorem common_linear_degree (a b : ℤ) :
    (C a + C b * X : ℤ[X]).natDegree ≤ 1 := by
  apply natDegree_add_le_of_degree_le
  · simp
  · exact natDegree_mul_le.trans (by simp)

private theorem common_power_bound (p : ℤ[X]) (hp : p.natDegree ≤ 1)
    (n : ℕ) : (p ^ n).natDegree ≤ n := by
  exact natDegree_pow_le.trans (by simpa using Nat.mul_le_mul_left n hp)

private theorem common_power_top (p : ℤ[X]) (hp : p.natDegree ≤ 1)
    (n : ℕ) : (p ^ n).coeff n = p.coeff 1 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, coeff_mul_add_eq_of_natDegree_le (common_power_bound p hp n) hp,
      ih, pow_succ]

private theorem common_constant_degree (a : ℤ) (p : ℤ[X]) :
    (C a * p).natDegree ≤ p.natDegree := by
  exact natDegree_mul_le.trans (by simp)

private theorem common_sum_degree (s : Finset ℕ) (p : ℕ → ℤ[X]) (d : ℕ)
    (hp : ∀ j ∈ s, (p j).natDegree ≤ d) :
    (∑ j ∈ s, p j).natDegree ≤ d := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih =>
    rw [Finset.sum_insert hj]
    exact natDegree_add_le_of_degree_le (hp j (Finset.mem_insert_self _ _))
      (ih (by intro i hi; exact hp i (Finset.mem_insert_of_mem hi)))

private theorem common_transform_bounds
    (h : ℕ → ℤ) (d : ℕ) (u D : ℤ) :
    (commonValueTransform h d u D).natDegree ≤ d ∧
      (commonValueTransform h d u D).coeff d =
        (-1 : ℤ) ^ d * commonBinaryValue h d u D := by
  let L : ℤ[X] := 1 - C u * X
  let M : ℤ[X] := -C D * X
  have hL : L.natDegree ≤ 1 := by
    simpa [L, sub_eq_add_neg, map_neg] using common_linear_degree 1 (-u)
  have hM : M.natDegree ≤ 1 := by
    simpa [M, map_neg] using common_linear_degree 0 (-D)
  have hterm (j : ℕ) (hj : j ∈ Finset.range (d + 1)) :
      (C (h j) * L ^ (d - j) * M ^ j).natDegree ≤ d := by
    have hjd : j ≤ d := by have := Finset.mem_range.mp hj; omega
    have h₁ := common_power_bound L hL (d - j)
    have h₂ := common_power_bound M hM j
    apply natDegree_mul_le.trans
    have h₀ : (C (h j) * L ^ (d - j)).natDegree ≤ d - j :=
      (common_constant_degree _ _).trans h₁
    exact (Nat.add_le_add h₀ h₂).trans (by omega)
  constructor
  · exact common_sum_degree (Finset.range (d + 1)) _ d hterm
  · change (∑ j ∈ Finset.range (d + 1),
      C (h j) * L ^ (d - j) * M ^ j).coeff d = _
    rw [finsetSum_coeff, commonBinaryValue, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j hj
    have hjd : j ≤ d := by have := Finset.mem_range.mp hj; omega
    have hc := coeff_mul_add_eq_of_natDegree_le
        ((common_constant_degree (h j) _).trans (common_power_bound L hL (d - j)))
        (common_power_bound M hM j)
    rw [Nat.sub_add_cancel hjd] at hc
    rw [hc, coeff_C_mul,
      common_power_top L hL, common_power_top M hM]
    have he : L.coeff 1 = -u := by
      change ((C 1 - C u * X : ℤ[X]).coeff 1) = -u
      simp [coeff_one]
    have he' : M.coeff 1 = -D := by simp [M]
    rw [he, he']
    have hs : (-u) ^ (d - j) * (-D) ^ j =
        (-1 : ℤ) ^ d * (u ^ (d - j) * D ^ j) := by
      calc
        _ = ((-1 : ℤ) ^ (d - j) * (-1) ^ j) *
            (u ^ (d - j) * D ^ j) := by
              rw [show -u = (-1 : ℤ) * u by ring,
                show -D = (-1 : ℤ) * D by ring]
              simp only [mul_pow]
              ring
        _ = _ := by rw [← pow_add, Nat.sub_add_cancel hjd]
    calc
      h j * (-u) ^ (d - j) * (-D) ^ j =
          h j * ((-u) ^ (d - j) * (-D) ^ j) := by ring
      _ = _ := by rw [hs]; ring

/-- The actual transformed binary form has an integral quotient. Its
degree and both endpoint coefficients are derived from the two values. -/
theorem common_value_binary_quotient
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (u D v a b ui ub : ℤ) (hv : v ≠ 0)
    (hunit : u * ui + v * ub = 1)
    (hD : v ∣ D ^ 2) (hzero : h 0 = a * v)
    (hvalue : commonBinaryValue h d u D = b * v) :
    ∃ Q : ℤ[X], commonValueTransform h d u D = C v * Q ∧
      Q.natDegree ≤ d ∧ Q.coeff 0 = a ∧ Q.coeff d = (-1 : ℤ) ^ d * b := by
  obtain ⟨w₁, hw₁⟩ := common_value_linear_divisibility
    h d hd u D v a b ui ub hunit hD hzero hvalue
  obtain ⟨w₂, hw₂⟩ := hD
  let L : ℤ[X] := 1 - C u * X
  let T : ℤ[X] := ∑ j ∈ Finset.range (d - 1),
    C (h (j + 2)) * L ^ (d - (j + 2)) * (-C D * X) ^ j
  let Q : ℤ[X] := C a * L ^ d - C w₁ * L ^ (d - 1) * X + C w₂ * X ^ 2 * T
  have hfactor : commonValueTransform h d u D = C v * Q := by
    have he := common_binary_tail (fun j => C (h j)) d hd L (-C D * X)
    change commonValueTransform h d u D = _ at he
    calc
      commonValueTransform h d u D =
          C (h 0) * L ^ d - C (D * h 1) * L ^ (d - 1) * X +
            C (D ^ 2) * X ^ 2 * T := by
              rw [he]
              dsimp [T]
              simp only [map_mul, map_pow]
              ring
      _ = C v * Q := by
        rw [hzero, hw₁, hw₂]
        dsimp [Q]
        simp only [map_mul]
        ring
  have hQdegree : Q.natDegree ≤ d := by
    by_cases hq : Q = 0
    · rw [hq]
      simp
    by_contra hn
    have hlt : d < Q.natDegree := lt_of_not_ge hn
    have hz : (commonValueTransform h d u D).coeff Q.natDegree = 0 :=
      coeff_eq_zero_of_natDegree_lt ((common_transform_bounds h d u D).1.trans_lt hlt)
    rw [hfactor, coeff_C_mul, coeff_natDegree] at hz
    exact mul_ne_zero hv (leadingCoeff_ne_zero.mpr hq) hz
  have hQzero : Q.coeff 0 = a := by
    rw [coeff_zero_eq_eval_zero]
    simp [Q, L]
  have hQtop : Q.coeff d = (-1 : ℤ) ^ d * b := by
    have ht := (common_transform_bounds h d u D).2
    rw [hfactor, coeff_C_mul, hvalue] at ht
    apply mul_left_cancel₀ hv
    calc
      v * Q.coeff d = (-1 : ℤ) ^ d * (b * v) := ht
      _ = v * ((-1 : ℤ) ^ d * b) := by ring
  exact ⟨Q, hfactor, hQdegree, hQzero, hQtop⟩

/-- Equal normalized values one produce a signed monic integral
polynomial and a literal inverse at each root of its image. -/
theorem common_value_unit_polynomial
    (h : ℕ → ℤ) (d : ℕ) (hd : 2 ≤ d)
    (u D v ui ub : ℤ) (hv : v ≠ 0)
    (hunit : u * ui + v * ub = 1)
    (hD : v ∣ D ^ 2) (hzero : h 0 = v)
    (hvalue : commonBinaryValue h d u D = v) :
    ∃ Q I : ℤ[X], commonValueTransform h d u D = C v * Q ∧
      Q.coeff 0 = 1 ∧ (C ((-1 : ℤ) ^ d) * Q).Monic ∧
      Q - 1 = X * I ∧
      ∀ (R : Type*) [CommRing R] (φ : ℤ →+* R) (x : R),
        (Q.map φ).eval x = 0 →
          x * (-(I.map φ).eval x) = 1 ∧ IsUnit x := by
  obtain ⟨Q, hf, hdeg, hz, ht⟩ := common_value_binary_quotient
    h d hd u D v 1 1 ui ub hv hunit hD (by simpa using hzero) (by simpa using hvalue)
  simp only [mul_one] at ht
  have hmonic : (C ((-1 : ℤ) ^ d) * Q).Monic := by
    apply monic_of_natDegree_le_of_coeff_eq_one d
      ((common_constant_degree _ _).trans hdeg)
    rw [coeff_C_mul, ht, ← mul_pow]
    simp
  obtain ⟨I, hI⟩ := translated_polynomial_quotient Q 0
  have hval : Q.eval 0 = 1 := by simpa only [coeff_zero_eq_eval_zero] using hz
  simp only [neg_zero, hval, C_1, C_0, add_zero] at hI
  refine ⟨Q, I, hf, hz, hmonic, hI, ?_⟩
  intro R _inst φ x hroot
  have he := congrArg (fun P : ℤ[X] => (P.map φ).eval x) hI
  simp only [Polynomial.map_sub, Polynomial.map_one, Polynomial.map_mul,
    Polynomial.map_X, eval_sub, eval_one, eval_mul, eval_X, hroot, zero_sub] at he
  have hi : x * (-(I.map φ).eval x) = 1 := by
    calc
      x * (-(I.map φ).eval x) = -(x * (I.map φ).eval x) := by ring
      _ = 1 := by rw [← he]; ring
  refine ⟨hi, ⟨⟨x, -(I.map φ).eval x, hi, ?_⟩, rfl⟩⟩
  simpa only [mul_comm] using hi

#print axioms common_value_linear_divisibility
#print axioms common_value_binary_quotient
#print axioms common_value_unit_polynomial

end SemiprimeDiscussion
