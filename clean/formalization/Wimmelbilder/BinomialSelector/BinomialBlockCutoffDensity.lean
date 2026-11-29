import Wimmelbilder.BinomialSelector.SemiprimeThinBinomialBand
import Mathlib.Order.Interval.Finset.Nat

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual binomial block values have no adjacent zeros. Counting their
floor-indexed cutoffs gives the finite core of a public cutoff sampler.
The Frobenius identification with the semiprime prefix is separate. -/

def alternatingBinomialBlock (R : Type*) [CommRing R] (q j : ℕ) : R :=
  1 - (-1) ^ j * ((q - 1).choose j : R)

theorem alternating_binomial_block_zero (R : Type*) [CommRing R] (q : ℕ) :
    alternatingBinomialBlock R q 0 = 0 := by
  simp [alternatingBinomialBlock]

theorem alternating_binomial_block_one (R : Type*) [CommRing R]
    {q : ℕ} (hq : 0 < q) : alternatingBinomialBlock R q 1 = (q : R) := by
  simp only [alternatingBinomialBlock, pow_one, Nat.choose_one_right]
  calc
    1 - (-1 : R) * ↑(q - 1) = ↑(q - 1) + 1 := by ring
    _ = (q : R) := by
      simpa only [Nat.cast_add, Nat.cast_one] using
        congrArg (fun n : ℕ => (n : R)) (Nat.sub_add_cancel hq)

theorem alternating_binomial_block_recurrence (R : Type*) [CommRing R]
    {q : ℕ} (hq : 0 < q) (j : ℕ) :
    (q : R) * (1 - alternatingBinomialBlock R q j) =
      (j + 1 : ℕ) * (alternatingBinomialBlock R q (j + 1) -
        alternatingBinomialBlock R q j) := by
  have hn := Nat.add_one_mul_choose_eq (q - 1) j
  rw [Nat.sub_add_cancel hq] at hn
  have hid := congrArg (fun n : ℕ => (n : R)) hn
  simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_one] at hid
  have hpas : (q.choose (j + 1) : R) =
      ((q - 1).choose j : R) + ((q - 1).choose (j + 1) : R) := by
    rw [← Nat.cast_add, ← Nat.choose_succ_succ, Nat.succ_eq_add_one,
      Nat.sub_add_cancel hq]
  calc
    (q : R) * (1 - alternatingBinomialBlock R q j) =
        (-1) ^ j * ((q : R) * ((q - 1).choose j : R)) := by
      unfold alternatingBinomialBlock
      ring
    _ = (-1) ^ j * ((q.choose (j + 1) : R) * ((j : R) + 1)) := by rw [hid]
    _ = (j + 1 : ℕ) * (alternatingBinomialBlock R q (j + 1) -
        alternatingBinomialBlock R q j) := by
      rw [hpas]
      simp only [alternatingBinomialBlock, pow_succ, Nat.cast_add, Nat.cast_one]
      ring

theorem alternating_binomial_blocks_no_adjacent_zero (R : Type*) [CommRing R]
    {q : ℕ} (hq : 0 < q) (hqR : (q : R) ≠ 0) (j : ℕ) :
    ¬ (alternatingBinomialBlock R q j = 0 ∧
      alternatingBinomialBlock R q (j + 1) = 0) := by
  rintro ⟨h0, h1⟩
  have h := alternating_binomial_block_recurrence R hq j
  rw [h0, h1] at h
  exact hqR (by simpa using h)

noncomputable def goodBinomialBlockCutoffs (R : Type*) [CommRing R]
    (p q S : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 S).filter
    (fun b => alternatingBinomialBlock R q (b / p) ≠ 0)

theorem bad_binomial_cutoff_shift_is_good (R : Type*) [CommRing R]
    {p q S b : ℕ} (hp : 0 < p) (hq : 0 < q) (hqR : (q : R) ≠ 0)
    (hbp : p ≤ b) (hbS : b ≤ S)
    (hbad : alternatingBinomialBlock R q (b / p) = 0) :
    b - p ∈ goodBinomialBlockCutoffs R p q S := by
  classical
  have hne : b ≠ p := by
    intro heq
    rw [heq, Nat.div_self hp, alternating_binomial_block_one R hq] at hbad
    exact hqR hbad
  have hgood : alternatingBinomialBlock R q ((b - p) / p) ≠ 0 := by
    intro hprev
    apply alternating_binomial_blocks_no_adjacent_zero R hq hqR ((b - p) / p)
    refine ⟨hprev, ?_⟩
    rwa [← Nat.div_eq_sub_div hp hbp]
  exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, by omega⟩, hgood⟩

theorem binomial_cutoff_eligible_card_le_twice_good (R : Type*) [CommRing R]
    {p q S : ℕ} (hp : 0 < p) (hq : 0 < q) (hqR : (q : R) ≠ 0) :
    S + 1 - p ≤ 2 * (goodBinomialBlockCutoffs R p q S).card := by
  classical
  let bad := (Finset.Icc p S).filter
    (fun b => alternatingBinomialBlock R q (b / p) = 0)
  have hmaps : Set.MapsTo (fun b => b - p) bad (goodBinomialBlockCutoffs R p q S) := by
    intro b hb
    obtain ⟨hbI, hbad⟩ := Finset.mem_filter.mp hb
    obtain ⟨hbp, hbS⟩ := Finset.mem_Icc.mp hbI
    exact bad_binomial_cutoff_shift_is_good R hp hq hqR hbp hbS hbad
  have hinj : Set.InjOn (fun b => b - p) bad := by
    intro b hb c hc heq
    change b - p = c - p at heq
    have hbp := (Finset.mem_Icc.mp (Finset.mem_filter.mp hb).1).1
    have hcp := (Finset.mem_Icc.mp (Finset.mem_filter.mp hc).1).1
    omega
  have hbadcard := Finset.card_le_card_of_injOn (fun b => b - p) hmaps hinj
  have hgoodcard : ((Finset.Icc p S).filter
      (fun b => ¬ alternatingBinomialBlock R q (b / p) = 0)).card ≤
      (goodBinomialBlockCutoffs R p q S).card := by
    apply Finset.card_le_card
    intro b hb
    obtain ⟨hbI, hbV⟩ := Finset.mem_filter.mp hb
    obtain ⟨hbp, hbS⟩ := Finset.mem_Icc.mp hbI
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, hbS⟩, hbV⟩
  have hpart := Finset.card_filter_add_card_filter_not (s := Finset.Icc p S)
    (fun b => alternatingBinomialBlock R q (b / p) = 0)
  rw [Nat.card_Icc] at hpart
  change bad.card + _ = S + 1 - p at hpart
  omega

theorem binomial_first_positive_block_card (R : Type*) [CommRing R]
    {p q S : ℕ} (hp : 0 < p) (hq : 0 < q) (hqR : (q : R) ≠ 0)
    (hS : 2 * p ≤ S) :
    p ≤ (goodBinomialBlockCutoffs R p q S).card := by
  classical
  have hsub : Finset.Icc p (2 * p - 1) ⊆ goodBinomialBlockCutoffs R p q S := by
    intro b hb
    obtain ⟨hblo, hbhi⟩ := Finset.mem_Icc.mp hb
    have hdiv : b / p = 1 :=
      Nat.div_eq_of_lt_le (by omega) (by omega)
    refine Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, by omega⟩, ?_⟩
    simpa [hdiv, alternating_binomial_block_one R hq] using hqR
  have hc := Finset.card_le_card hsub
  rw [Nat.card_Icc] at hc
  omega

theorem binomial_cutoff_one_third_density (R : Type*) [CommRing R]
    {p q S : ℕ} (hp : 0 < p) (hq : 0 < q) (hqR : (q : R) ≠ 0)
    (hS : 2 * p ≤ S) :
    S ≤ 3 * (goodBinomialBlockCutoffs R p q S).card := by
  have hpair := binomial_cutoff_eligible_card_le_twice_good R hp hq hqR (S := S)
  have hfirst := binomial_first_positive_block_card R hp hq hqR hS
  omega

theorem binomial_cutoff_endpoint_or_density (R : Type*) [CommRing R]
    {p q S : ℕ} (hp : 0 < p) (hq : 0 < q) (hqR : (q : R) ≠ 0)
    (hpS : p ≤ S) :
    alternatingBinomialBlock R q (S / p) ≠ 0 ∨
      S ≤ 3 * (goodBinomialBlockCutoffs R p q S).card := by
  by_cases hS : 2 * p ≤ S
  · exact Or.inr (binomial_cutoff_one_third_density R hp hq hqR hS)
  · left
    have hdiv : S / p = 1 := Nat.div_eq_of_lt_le (by omega) (by omega)
    simpa [hdiv, alternating_binomial_block_one R hq] using hqR

#print axioms alternating_binomial_block_zero
#print axioms alternating_binomial_block_one
#print axioms alternating_binomial_block_recurrence
#print axioms alternating_binomial_blocks_no_adjacent_zero
#print axioms bad_binomial_cutoff_shift_is_good
#print axioms binomial_cutoff_eligible_card_le_twice_good
#print axioms binomial_first_positive_block_card
#print axioms binomial_cutoff_one_third_density
#print axioms binomial_cutoff_endpoint_or_density

end SemiprimeDiscussion
