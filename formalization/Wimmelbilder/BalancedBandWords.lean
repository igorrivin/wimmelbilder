import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The central count for literal finite words, obtained by reflection and
finite Cauchy--Schwarz. No prime population or density hypothesis occurs. -/

abbrev BandWord (k W : ℕ) := Fin k → Fin (W + 1)

def bandWordWeight {k W : ℕ} (v : BandWord k W) : ℕ :=
  ∑ i, (v i).val

def bandWordReflect {k W : ℕ} (v : BandWord k W) : BandWord k W :=
  fun i => ⟨W - (v i).val, by omega⟩

/-- Reflection is the actual coordinatewise natural subtraction involution. -/
theorem band_word_reflect_involutive {k W : ℕ} (v : BandWord k W) :
    bandWordReflect (bandWordReflect v) = v := by
  funext i
  apply Fin.ext
  have hi := (v i).isLt
  dsimp [bandWordReflect]
  omega

/-- Each word and its reflection have complementary total weights. -/
theorem band_word_reflect_weight {k W : ℕ} (v : BandWord k W) :
    bandWordWeight v + bandWordWeight (bandWordReflect v) = k * W := by
  unfold bandWordWeight
  rw [← Finset.sum_add_distrib]
  calc
    _ = ∑ _ : Fin k, W := by
      apply Finset.sum_congr rfl
      intro i _
      have hi := (v i).isLt
      dsimp [bandWordReflect]
      omega
    _ = k * W := by simp

private theorem band_word_weight_le {k W : ℕ} (v : BandWord k W) :
    bandWordWeight v ≤ k * W := by
  calc
    _ ≤ ∑ _ : Fin k, W := by
      apply Finset.sum_le_sum
      intro i _
      exact Nat.le_of_lt_succ (v i).isLt
    _ = _ := by simp

def sameWeightBandPairs (k W : ℕ) : Finset (BandWord k W × BandWord k W) :=
  Finset.univ.filter fun p => bandWordWeight p.1 = bandWordWeight p.2

def balancedBandPairs (k W : ℕ) : Finset (BandWord k W × BandWord k W) :=
  Finset.univ.filter fun p => bandWordWeight p.1 + bandWordWeight p.2 = k * W

def balancedBandPairEquiv (k W : ℕ) :
    {p : BandWord k W × BandWord k W //
      bandWordWeight p.1 = bandWordWeight p.2} ≃
    {p : BandWord k W × BandWord k W //
      bandWordWeight p.1 + bandWordWeight p.2 = k * W} where
  toFun p := ⟨(p.val.1, bandWordReflect p.val.2), by
    simpa only [p.property] using band_word_reflect_weight p.val.2⟩
  invFun p := ⟨(p.val.1, bandWordReflect p.val.2), by
    have h := band_word_reflect_weight p.val.2
    have hp := p.property
    dsimp at hp ⊢
    omega⟩
  left_inv p := by
    apply Subtype.ext
    exact Prod.ext rfl (band_word_reflect_involutive p.val.2)
  right_inv p := by
    apply Subtype.ext
    exact Prod.ext rfl (band_word_reflect_involutive p.val.2)

/-- Reflection of the second word bijects equal-weight pairs with balanced pairs. -/
theorem balanced_band_pairs_card (k W : ℕ) :
    (balancedBandPairs k W).card = (sameWeightBandPairs k W).card := by
  classical
  have h := Fintype.card_congr (balancedBandPairEquiv k W)
  simpa [balancedBandPairs, sameWeightBandPairs, Fintype.card_subtype] using h.symm

private theorem band_same_fiber_count {X C : Type*}
    [Fintype X] [Fintype C] [DecidableEq C] (c : X → C) :
    (Fintype.card X) ^ 2 ≤ Fintype.card C *
      (Finset.univ.filter fun u : X × X => c u.1 = c u.2).card := by
  classical
  let a (g : C) := (Finset.univ.filter fun u : X => c u = g).card
  have ha : (∑ g : C, a g) = Fintype.card X := by
    simpa [a] using Finset.sum_card_fiberwise_eq_card_filter
      (Finset.univ : Finset X) Finset.univ c
  have hp : (Finset.univ.filter fun u : X × X => c u.1 = c u.2).card =
      ∑ g : C, a g ^ 2 := by
    have hs (u : X × X) :
        (if c u.1 = c u.2 then 1 else 0 : ℕ) =
          ∑ g : C, (if c u.1 = g then 1 else 0) *
            (if c u.2 = g then 1 else 0) := by
      simp [eq_comm]
    simp_rw [Finset.card_filter, hs]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro g _
    rw [Fintype.sum_prod_type]
    simp only [a, Finset.card_filter, pow_two, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_comm
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun g : C => (1 : ℕ)) a
  simpa [ha, ← hp] using hc

/-- A derived central coefficient lower bound, including zero word length and width. -/
theorem balanced_band_word_count (k W : ℕ) :
    (W + 1) ^ (2 * k) ≤ (k * W + 1) * (balancedBandPairs k W).card := by
  classical
  let c (v : BandWord k W) : Fin (k * W + 1) :=
    ⟨bandWordWeight v, Nat.lt_succ_of_le (band_word_weight_le v)⟩
  have h := band_same_fiber_count c
  have hp : (Finset.univ.filter fun u : BandWord k W × BandWord k W =>
      c u.1 = c u.2) = sameWeightBandPairs k W := by
    ext u
    simp [sameWeightBandPairs, c, Fin.ext_iff]
  rw [hp, ← balanced_band_pairs_card k W] at h
  simpa [BandWord, Fintype.card_fun, ← pow_mul, Nat.mul_comm] using h

#print axioms band_word_reflect_involutive
#print axioms band_word_reflect_weight
#print axioms balanced_band_pairs_card
#print axioms balanced_band_word_count

end SemiprimeDiscussion
