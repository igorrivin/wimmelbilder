import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Monic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Literal binary-form corrections for an incremental record compiler.
Every evaluation is a ring homomorphism; no point coordinate is inverted.
The exponent `e + 1` is the positive degree of the correcting seed. -/

abbrev IncrementalBinaryForm (R : Type*) [CommRing R] := MvPolynomial (Fin 2) R

noncomputable def incrementalValue {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (x y : S) : IncrementalBinaryForm R →+* S :=
  MvPolynomial.eval₂Hom φ (fun i => if i = 0 then x else y)

noncomputable def incrementalLinear {R : Type*} [CommRing R]
    (u v : R) : IncrementalBinaryForm R :=
  MvPolynomial.C u * MvPolynomial.X 0 + MvPolynomial.C v * MvPolynomial.X 1

noncomputable def incrementalLine {R : Type*} [CommRing R]
    (a b : R) : IncrementalBinaryForm R := incrementalLinear b (-a)

noncomputable def incrementalKernel {R I : Type*} [CommRing R]
    (s : Finset I) (a b : I → R) : IncrementalBinaryForm R :=
  ∏ i ∈ s, incrementalLine (a i) (b i)

noncomputable def incrementalSeed {R : Type*} [CommRing R]
    (a b u v u₀ v₀ k : R) (e : ℕ) : IncrementalBinaryForm R :=
  incrementalLinear u v ^ (e + 1) + MvPolynomial.C k *
    incrementalLine a b * incrementalLinear u₀ v₀ ^ e

noncomputable def incrementalUpdate {R I : Type*} [CommRing R]
    (s : Finset I) (a b : I → R) (F S : IncrementalBinaryForm R) (t : R) :
    IncrementalBinaryForm R :=
  F + MvPolynomial.C (2 * t) * incrementalKernel s a b * MvPolynomial.X 1 * S

private theorem incremental_value_linear {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (x y : S) (u v : R) :
    incrementalValue φ x y (incrementalLinear u v) = φ u * x + φ v * y := by
  simp [incrementalValue, incrementalLinear]

private theorem incremental_value_line {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (x y : S) (a b : R) :
    incrementalValue φ x y (incrementalLine a b) = φ b * x - φ a * y := by
  simp [incrementalLine, incremental_value_linear, sub_eq_add_neg]

/-- The literal seed has value one at the new primitive point and value zero
at the modular anchor. The second conclusion uses only the displayed Bezout
and scalar-correction equations, not an inverse of either point coordinate. -/
theorem incremental_seed_values {R S : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (a b u v u₀ v₀ k : R) (r Q : S) (e : ℕ)
    (hpoint : u * a + v * b = 1)
    (hanchor : φ u₀ * r + φ v₀ * Q = 1)
    (hcorrection : φ k * (φ a * Q - φ b * r) = (φ u * r + φ v * Q) ^ (e + 1)) :
    incrementalValue (RingHom.id R) a b (incrementalSeed a b u v u₀ v₀ k e) = 1 ∧
      incrementalValue φ r Q (incrementalSeed a b u v u₀ v₀ k e) = 0 := by
  constructor
  · simp only [incrementalSeed, map_add, map_mul, map_pow,
      incremental_value_linear, incremental_value_line, RingHom.id_apply]
    simp [hpoint, mul_comm b a]
  · simp only [incrementalSeed, map_add, map_mul, map_pow,
      incremental_value_linear, incremental_value_line]
    simp only [incrementalValue, MvPolynomial.eval₂Hom_C] at *
    rw [hanchor, one_pow, mul_one]
    linear_combination -hcorrection

/-- Exact divisibility of the new target by `2 b ∏ Dᵢ` supplies the update
coefficient. The constructed update acquires that value, preserves every old
value, and preserves the anchor evaluation through any coefficient map. -/
theorem incremental_update_records {R S I : Type*} [CommRing R] [CommRing S]
    [DecidableEq I] (φ : R →+* S) (s : Finset I) (aᵢ bᵢ : I → R)
    (F : IncrementalBinaryForm R) (a b u v u₀ v₀ k t target : R)
    (r Q : S) (e : ℕ)
    (hpoint : u * a + v * b = 1)
    (hanchor : φ u₀ * r + φ v₀ * Q = 1)
    (hcorrection : φ k * (φ a * Q - φ b * r) = (φ u * r + φ v * Q) ^ (e + 1))
    (htarget : incrementalValue (RingHom.id R) a b F +
      2 * t * (∏ i ∈ s, (bᵢ i * a - aᵢ i * b)) * b = target) :
    let F' := incrementalUpdate s aᵢ bᵢ F (incrementalSeed a b u v u₀ v₀ k e) t
    (∀ i ∈ s, incrementalValue (RingHom.id R) (aᵢ i) (bᵢ i) F' =
      incrementalValue (RingHom.id R) (aᵢ i) (bᵢ i) F) ∧
      incrementalValue (RingHom.id R) a b F' = target ∧
      incrementalValue φ r Q F' = incrementalValue φ r Q F := by
  dsimp only
  obtain ⟨hp, hr⟩ := incremental_seed_values φ a b u v u₀ v₀ k r Q e
    hpoint hanchor hcorrection
  refine ⟨?_, ?_, ?_⟩
  · intro i hi
    have hz : incrementalValue (RingHom.id R) (aᵢ i) (bᵢ i)
        (incrementalKernel s aᵢ bᵢ) = 0 := by
      rw [incrementalKernel, map_prod]
      apply Finset.prod_eq_zero hi
      simp [incremental_value_line, mul_comm]
    simp [incrementalUpdate, hz]
  · have hK : incrementalValue (RingHom.id R) a b (incrementalKernel s aᵢ bᵢ) =
        ∏ i ∈ s, (bᵢ i * a - aᵢ i * b) := by
      simp only [incrementalKernel, map_prod, incremental_value_line, RingHom.id_apply]
    have hc (c : R) : incrementalValue (RingHom.id R) a b (MvPolynomial.C c) = c := by
      simp [incrementalValue]
    have hy : incrementalValue (RingHom.id R) a b (MvPolynomial.X 1) = b := by
      simp [incrementalValue]
    simpa only [incrementalUpdate, map_add, map_mul, hc, hK, hy, hp, mul_one] using htarget
  · simp [incrementalUpdate, hr]

/-- The factor two preserves the entire polynomial after any characteristic-two
coefficient map; the literal Y factor preserves its whole X-axis restriction. -/
theorem incremental_update_parity_and_axis {R S I : Type*} [CommRing R] [CommRing S]
    (φ : R →+* S) (s : Finset I) (a b : I → R) (F U : IncrementalBinaryForm R)
    (t : R) (htwo : φ 2 = 0) :
    MvPolynomial.map φ (incrementalUpdate s a b F U t) = MvPolynomial.map φ F ∧
      incrementalValue (Polynomial.C : R →+* Polynomial R) Polynomial.X 0
        (incrementalUpdate s a b F U t) =
      incrementalValue (Polynomial.C : R →+* Polynomial R) Polynomial.X 0 F := by
  constructor
  · simp [incrementalUpdate, htwo]
  · simp [incrementalUpdate, incrementalValue]

noncomputable def incrementalDehom {R : Type*} [CommRing R] :
    IncrementalBinaryForm R →+* Polynomial R :=
  incrementalValue Polynomial.C Polynomial.X 1

private theorem incremental_dehom_linear_degree {R : Type*} [CommRing R] (u v : R) :
    (incrementalDehom (incrementalLinear u v)).natDegree ≤ 1 := by
  rw [incrementalDehom, incremental_value_linear]
  simp only [mul_one]
  apply Polynomial.natDegree_add_le_of_degree_le
  · exact (Polynomial.natDegree_C_mul_le _ _).trans Polynomial.natDegree_X_le
  · simp

private theorem incremental_dehom_seed_degree {R : Type*} [CommRing R]
    (a b u v u₀ v₀ k : R) (e : ℕ) :
    (incrementalDehom (incrementalSeed a b u v u₀ v₀ k e)).natDegree ≤ e + 1 := by
  rw [incrementalSeed, map_add, map_mul, map_mul, map_pow, map_pow]
  apply Polynomial.natDegree_add_le_of_degree_le
  · simpa only [mul_one] using Polynomial.natDegree_pow_le_of_le (e + 1)
      (incremental_dehom_linear_degree u v)
  · have hlin : (incrementalDehom (incrementalLine a b)).natDegree ≤ 1 :=
      incremental_dehom_linear_degree b (-a)
    have hpow : (incrementalDehom (incrementalLinear u₀ v₀) ^ e).natDegree ≤ e := by
      simpa only [mul_one] using Polynomial.natDegree_pow_le_of_le e
        (incremental_dehom_linear_degree u₀ v₀)
    have hc : incrementalDehom (MvPolynomial.C k) = Polynomial.C k := by
      simp [incrementalDehom, incrementalValue]
    rw [hc, mul_assoc]
    exact (Polynomial.natDegree_C_mul_le _ _).trans
      (Polynomial.natDegree_mul_le.trans ((Nat.add_le_add hlin hpow).trans (by omega)))

/-- The actual correction has dehomogenized degree strictly below
`|s| + e + 2`. Thus it preserves both the monicity and exact degree of an
input of that degree. This is the leading-coefficient effect of the Y factor. -/
theorem incremental_update_monic {R I : Type*} [CommRing R] [Nontrivial R]
    (s : Finset I) (aᵢ bᵢ : I → R) (F : IncrementalBinaryForm R)
    (a b u v u₀ v₀ k t : R) (e : ℕ)
    (hmonic : (incrementalDehom F).Monic)
    (hdegree : (incrementalDehom F).natDegree = s.card + e + 2) :
    let F' := incrementalUpdate s aᵢ bᵢ F (incrementalSeed a b u v u₀ v₀ k e) t
    (incrementalDehom F').Monic ∧
      (incrementalDehom F').natDegree = s.card + e + 2 := by
  let K := incrementalDehom (incrementalKernel s aᵢ bᵢ)
  let U := incrementalDehom (incrementalSeed a b u v u₀ v₀ k e)
  have hK : K.natDegree ≤ s.card := by
    dsimp [K, incrementalKernel]
    rw [map_prod]
    apply (Polynomial.natDegree_prod_le _ _).trans
    calc
      (∑ i ∈ s, (incrementalDehom (incrementalLine (aᵢ i) (bᵢ i))).natDegree)
          ≤ ∑ _i ∈ s, 1 := Finset.sum_le_sum (fun i _ =>
            incremental_dehom_linear_degree (bᵢ i) (-aᵢ i))
      _ = s.card := by simp
  have hU : U.natDegree ≤ e + 1 := incremental_dehom_seed_degree a b u v u₀ v₀ k e
  have hsmall : (Polynomial.C (2 * t) * K * U).natDegree <
      (incrementalDehom F).natDegree := by
    rw [hdegree, mul_assoc]
    exact lt_of_le_of_lt ((Polynomial.natDegree_C_mul_le _ _).trans
      (Polynomial.natDegree_mul_le.trans (Nat.add_le_add hK hU))) (by omega)
  have heq : incrementalDehom
      (incrementalUpdate s aᵢ bᵢ F (incrementalSeed a b u v u₀ v₀ k e) t) =
      incrementalDehom F + Polynomial.C (2 * t) * K * U := by
    simp [incrementalUpdate, incrementalDehom, incrementalValue, K, U]
  dsimp only
  rw [heq]
  exact ⟨hmonic.add_of_left (Polynomial.degree_lt_degree hsmall),
    (Polynomial.natDegree_add_eq_left_of_natDegree_lt hsmall).trans hdegree⟩

#print axioms incremental_seed_values
#print axioms incremental_update_records
#print axioms incremental_update_parity_and_axis
#print axioms incremental_update_monic

end SemiprimeDiscussion
