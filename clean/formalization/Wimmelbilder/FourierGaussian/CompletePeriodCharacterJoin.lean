import Wimmelbilder.FourierGaussian.BilinearCharacterSum
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! A complete-period input is represented by q distinct copies of the
finite residue ring and one additional zero residue. The input labels
are retained: the representation is not a set that discards repeats.
The integer-interval bijection and CRT application are separate. -/

abbrev CompletePeriodIndex (q : ℕ) (R : Type*) := (Fin q × R) ⊕ Unit

def completePeriodResidue {q : ℕ} {R : Type*} [Zero R] :
    CompletePeriodIndex q R → R
  | Sum.inl (_, r) => r
  | Sum.inr _ => 0

/-- Sum the actual labelled copies; the extra zero is counted once. -/
theorem complete_period_sum {R K : Type*} [Zero R] [Fintype R]
    [CommRing K] (q : ℕ) (f : R → K) :
    (∑ j : CompletePeriodIndex q R, f (completePeriodResidue j)) =
      (q : K) * (∑ r : R, f r) + f 0 := by
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
  simp [completePeriodResidue, nsmul_eq_mul]

section Ring
variable {R K : Type*} [CommRing R] [Fintype R] [DecidableEq R]
  [CommRing K] [IsDomain K]

/-- A complete-period linear phase is a constant plus its exact zero-frequency spike. -/
theorem complete_period_character_sum (χ : AddChar R K)
    (hχ : ∀ x : R, χ x = 1 ↔ x = 0) (q : ℕ) (t : R) :
    (∑ j : CompletePeriodIndex q R, χ (t * completePeriodResidue j)) =
      1 + if t = 0 then (q : K) * (Fintype.card R : K) else 0 := by
  rw [complete_period_sum q (fun r => χ (t * r)), faithful_character_scalar_sum χ hχ]
  by_cases ht : t = 0 <;> simp [ht, add_comm]

/-- The full affine bilinear join, with every original input label and weight retained. -/
theorem weighted_complete_period_join {I : Type*} [Fintype I]
    (χ : AddChar R K) (hχ : ∀ x : R, χ x = 1 ↔ x = 0)
    (q : ℕ) (p : I → R) (w : I → K) (a b c d : R) :
    (∑ i : I, ∑ j : CompletePeriodIndex q R,
      w i * χ (a * p i * completePeriodResidue j + b * p i +
        c * completePeriodResidue j + d)) =
      χ d * ((∑ i : I, w i * χ (b * p i)) +
        (q : K) * (Fintype.card R : K) *
          ∑ i : {i : I // a * p i = -c}, w i.1 * χ (b * p i.1)) := by
  classical
  have hi (i : I) :
      (∑ j : CompletePeriodIndex q R,
        w i * χ (a * p i * completePeriodResidue j + b * p i +
          c * completePeriodResidue j + d)) =
      χ d * (w i * χ (b * p i)) *
        (1 + if a * p i = -c then (q : K) * (Fintype.card R : K) else 0) := by
    have he (r : R) : a * p i * r + b * p i + c * r + d =
        d + b * p i + (a * p i + c) * r := by ring
    simp_rw [he, χ.map_add_eq_mul]
    rw [← Finset.mul_sum, ← Finset.mul_sum, complete_period_character_sum χ hχ]
    have hz : a * p i + c = 0 ↔ a * p i = -c :=
      add_eq_zero_iff_eq_neg
    simp only [hz]
    ring
  simp_rw [hi, mul_add, mul_one]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum]
  have hs :
      (∑ i : I, χ d * (w i * χ (b * p i)) *
        (if a * p i = -c then (q : K) * (Fintype.card R : K) else 0)) =
      χ d * ((q : K) * (Fintype.card R : K)) *
        ∑ i : {i : I // a * p i = -c}, w i.1 * χ (b * p i.1) := by
    simp_rw [mul_ite, mul_zero]
    rw [← Finset.sum_filter]
    rw [Finset.sum_subtype (p := fun i : I => a * p i = -c) _ (by simp)]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [hs]
  ring

/-- The unweighted rectangle is an instance of the actual weighted join. -/
theorem complete_period_affine_join {I : Type*} [Fintype I]
    (χ : AddChar R K) (hχ : ∀ x : R, χ x = 1 ↔ x = 0)
    (q : ℕ) (p : I → R) (a b c d : R) :
    (∑ i : I, ∑ j : CompletePeriodIndex q R,
      χ (a * p i * completePeriodResidue j + b * p i +
        c * completePeriodResidue j + d)) =
      χ d * ((∑ i : I, χ (b * p i)) +
        (q : K) * (Fintype.card R : K) *
          ∑ i : {i : I // a * p i = -c}, χ (b * p i.1)) := by
  simpa using weighted_complete_period_join χ hχ q p (fun _ => 1) a b c d

end Ring

/-- Composite moduli are allowed; there is no division by the period length. -/
theorem zmod_complete_period_affine_join {M : ℕ} [NeZero M]
    {K I : Type*} [CommRing K] [IsDomain K] [Fintype I]
    (χ : AddChar (ZMod M) K) (hχ : ∀ x : ZMod M, χ x = 1 ↔ x = 0)
    (q : ℕ) (p : I → ZMod M) (a b c d : ZMod M) :
    (∑ i : I, ∑ j : CompletePeriodIndex q (ZMod M),
      χ (a * p i * completePeriodResidue j + b * p i +
        c * completePeriodResidue j + d)) =
      χ d * ((∑ i : I, χ (b * p i)) +
        (q : K) * (M : K) *
          ∑ i : {i : I // a * p i = -c}, χ (b * p i.1)) := by
  simpa using complete_period_affine_join χ hχ q p a b c d

#print axioms complete_period_sum
#print axioms complete_period_character_sum
#print axioms weighted_complete_period_join
#print axioms complete_period_affine_join
#print axioms zmod_complete_period_affine_join

end SemiprimeDiscussion
