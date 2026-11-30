import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
Finite separation and explicit factor-product bounds over a linearly ordered
field.  The real factorization and its connection with a number-field signature
remain inputs to the ordinary application; no existence of roots is assumed
to have been proved here.
-/

namespace SemiprimeDiscussion

open scoped BigOperators

variable {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- Fewer centers than separated samples leave a sample outside every open
half-separation neighborhood.  The center assignment is derived by choice. -/
theorem separated_sample_avoids_centers
    {I J : Type*} [Fintype I] [Fintype J]
    (t : I → R) (c : J → R) (η : R)
    (hcard : Fintype.card J < Fintype.card I)
    (hsep : ∀ i j, i ≠ j → η ≤ |t i - t j|) :
    ∃ i, ∀ j, η / 2 ≤ |t i - c j| := by
  classical
  by_contra h
  have hex : ∀ i, ∃ j, |t i - c j| < η / 2 := by
    intro i
    by_contra hi
    apply h
    refine ⟨i, fun j => le_of_not_gt ?_⟩
    exact fun hj => hi ⟨j, hj⟩
  let k : I → J := fun i => Classical.choose (hex i)
  have hk : ∀ i, |t i - c (k i)| < η / 2 :=
    fun i => Classical.choose_spec (hex i)
  have hinj : Function.Injective k := by
    intro i j hij
    by_contra hne
    have hi := hk i
    have hj := hk j
    rw [← hij] at hj
    have ht := abs_sub_le (t i) (c (k i)) (t j)
    rw [abs_sub_comm (c (k i)) (t j)] at ht
    have hs := hsep i j hne
    linarith
  have hc := Fintype.card_le_of_injective k hinj
  omega

def centerFactoredValue {g : ℕ} (A r : R) (u v : Fin g → R) (x : R) : R :=
  A * (x - r) * ∏ j, ((x - u j) ^ 2 + v j ^ 2)

def centerHomogeneousValue {g : ℕ} (A r : R) (u v : Fin g → R)
    (a b : R) : R :=
  A * (a - r * b) * ∏ j, ((a - u j * b) ^ 2 + (v j * b) ^ 2)

private theorem factored_value_lower_bound
    {g : ℕ} (A r : R) (u v : Fin g → R) (x s : R) (hs : 0 ≤ s)
    (hr : s ≤ |x - r|) (hu : ∀ j, s ≤ |x - u j|) :
    |A| * s ^ (2 * g + 1) ≤ |centerFactoredValue A r u v x| := by
  have hq : ∀ j, s ^ 2 ≤ (x - u j) ^ 2 + v j ^ 2 := by
    intro j
    have hp := pow_le_pow_left₀ hs (hu j) 2
    rw [sq_abs] at hp
    nlinarith [sq_nonneg (v j)]
  have hprod : s ^ (2 * g) ≤ ∏ j, ((x - u j) ^ 2 + v j ^ 2) := by
    calc
      s ^ (2 * g) = (s ^ 2) ^ g := by rw [pow_mul]
      _ = ∏ j : Fin g, s ^ 2 := by simp
      _ ≤ _ := Finset.prod_le_prod₀ (fun _ _ => sq_nonneg s) (fun j _ => hq j)
  have hnonneg : 0 ≤ ∏ j, ((x - u j) ^ 2 + v j ^ 2) :=
    Finset.prod_nonneg (fun j _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
  have hmul : s * s ^ (2 * g) ≤
      |x - r| * ∏ j, ((x - u j) ^ 2 + v j ^ 2) :=
    mul_le_mul hr hprod (pow_nonneg hs _) (abs_nonneg _)
  calc
    |A| * s ^ (2 * g + 1) = |A| * (s * s ^ (2 * g)) := by rw [pow_succ]; ring
    _ ≤ |A| * (|x - r| * ∏ j, ((x - u j) ^ 2 + v j ^ 2)) :=
      mul_le_mul_of_nonneg_left hmul (abs_nonneg A)
    _ = |centerFactoredValue A r u v x| := by
      rw [centerFactoredValue, abs_mul, abs_mul, abs_of_nonneg hnonneg]
      ring

/-- Among `g+2` separated samples, the displayed degree-`2g+1` product has
one value at least the leading coefficient times the half-gap power. -/
theorem separated_factored_value_bound
    (g : ℕ) (A r : R) (u v : Fin g → R) (t : Fin (g + 2) → R)
    (η : R) (hη : 0 < η)
    (hsep : ∀ i j, i ≠ j → η ≤ |t i - t j|) :
    ∃ i, |A| * (η / 2) ^ (2 * g + 1) ≤
      |centerFactoredValue A r u v (t i)| := by
  let c : Fin (g + 1) → R := Fin.cases r u
  obtain ⟨i, hi⟩ := separated_sample_avoids_centers t c η (by simp) hsep
  refine ⟨i, factored_value_lower_bound A r u v (t i) (η / 2)
    (by linarith) ?_ ?_⟩
  · simpa [c] using hi 0
  · intro j
    simpa [c] using hi j.succ

private theorem homogeneous_distance_bound
    (a b c V s : R) (hV : 0 < V) (hb : V ≤ b) (hs : 0 ≤ s)
    (hd : s ≤ |a / b - c|) : V * s ≤ |a - c * b| := by
  have hbpos : 0 < b := lt_of_lt_of_le hV hb
  have he : b * (a / b - c) = a - c * b := by
    field_simp [ne_of_gt hbpos]
  calc
    V * s ≤ b * s := mul_le_mul_of_nonneg_right hb hs
    _ ≤ b * |a / b - c| := mul_le_mul_of_nonneg_left hd (le_of_lt hbpos)
    _ = |a - c * b| := by rw [← he, abs_mul, abs_of_pos hbpos]

/-- The literal homogeneous product at `g+2` separated slopes cannot have a
common small absolute value.  The leading-coefficient factor is retained,
then removed using the actual nonzero integer coefficient. -/
theorem separated_homogeneous_integer_bound
    (g : ℕ) (A : ℤ) (hA : A ≠ 0) (r : R) (u v : Fin g → R)
    (a b : Fin (g + 2) → R) (V η M : R) (hV : 0 < V) (hη : 0 < η)
    (hb : ∀ i, V ≤ b i)
    (hsep : ∀ i j, i ≠ j → η ≤ |a i / b i - a j / b j|)
    (hcommon : ∀ i, |centerHomogeneousValue (A : R) r u v (a i) (b i)| = M) :
    |(A : R)| * (V * η / 2) ^ (2 * g + 1) ≤ M ∧
      (V * η / 2) ^ (2 * g + 1) ≤ M := by
  let c : Fin (g + 1) → R := Fin.cases r u
  obtain ⟨i, hi⟩ := separated_sample_avoids_centers
    (fun i => a i / b i) c η (by simp) hsep
  have hs : 0 ≤ η / 2 := by linarith
  have hr : V * (η / 2) ≤ |a i - r * b i| :=
    homogeneous_distance_bound _ _ _ _ _ hV (hb i) hs (by simpa [c] using hi 0)
  have hu : ∀ j, V * (η / 2) ≤ |a i - (u j * b i)| := by
    intro j
    exact homogeneous_distance_bound _ _ _ _ _ hV (hb i) hs
      (by simpa [c] using hi j.succ)
  have hbound := factored_value_lower_bound (A : R) (r * b i)
    (fun j => u j * b i) (fun j => v j * b i) (a i) (V * (η / 2))
    (mul_nonneg (le_of_lt hV) hs) hr hu
  change |(A : R)| * (V * (η / 2)) ^ (2 * g + 1) ≤
    |centerHomogeneousValue (A : R) r u v (a i) (b i)| at hbound
  rw [hcommon i] at hbound
  have hfirst : |(A : R)| * (V * η / 2) ^ (2 * g + 1) ≤ M := by
    simpa only [mul_div_assoc] using hbound
  have hAint : (1 : ℤ) ≤ |A| := by
    have := abs_pos.mpr hA
    omega
  have hAone : (1 : R) ≤ |(A : R)| := by exact_mod_cast hAint
  refine ⟨hfirst, ?_⟩
  calc
    (V * η / 2) ^ (2 * g + 1) = 1 * (V * η / 2) ^ (2 * g + 1) := by rw [one_mul]
    _ ≤ |(A : R)| * (V * η / 2) ^ (2 * g + 1) :=
      mul_le_mul_of_nonneg_right hAone
        (pow_nonneg (div_nonneg (mul_nonneg (le_of_lt hV) (le_of_lt hη)) (by norm_num)) _)
    _ ≤ M := hfirst

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.separated_sample_avoids_centers
#print axioms SemiprimeDiscussion.separated_factored_value_bound
#print axioms SemiprimeDiscussion.separated_homogeneous_integer_bound
