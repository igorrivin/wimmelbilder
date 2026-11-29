import Wimmelbilder.BinomialSelector.ProgressionCofactorChildren
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Degree.Domain
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open Polynomial

/-! Actual Lagrange cofactors on a finite grid, their normalization and
quotient-index readout. No selector acquisition algorithm is assumed. -/

private theorem selector_linear_factor {F : Type*} [Field F]
    (p : F[X]) (a : F) : X - C a ∣ p - C (p.eval a) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    convert dvd_add hp hq using 1
    simp [Polynomial.eval_add, map_add]
    ring
  | monomial n b =>
    rw [← C_mul_X_pow_eq_monomial]
    have hpow (n : ℕ) : X - C a ∣ (X : F[X]) ^ n - (C a) ^ n := by
      induction n with
      | zero => simp
      | succ n ih =>
        obtain ⟨q, hq⟩ := ih
        refine ⟨X * q + (C a) ^ n, ?_⟩
        calc
          (X : F[X]) ^ (n + 1) - (C a) ^ (n + 1) =
              X * (X ^ n - (C a) ^ n) + (X - C a) * (C a) ^ n := by ring
          _ = _ := by rw [hq]; ring
    obtain ⟨q, hq⟩ := hpow n
    refine ⟨C b * q, ?_⟩
    simp only [Polynomial.eval_mul, Polynomial.eval_pow,
      Polynomial.eval_C, Polynomial.eval_X, map_mul, map_pow]
    calc
      C b * X ^ n - C b * (C a) ^ n = C b * (X ^ n - (C a) ^ n) := by ring
      _ = _ := by rw [hq]; ring

private theorem selector_root_count {I F : Type*} [DecidableEq I] [Field F]
    (s : Finset I) (v : I → F) (hv : Set.InjOn v s)
    (p : F[X]) (hp : p ≠ 0) (hz : ∀ i ∈ s, p.eval (v i) = 0) :
    s.card ≤ p.natDegree := by
  induction s using Finset.induction_on generalizing p with
  | empty => simp
  | @insert i s hi ih =>
    have hroot := selector_linear_factor p (v i)
    rw [hz i (Finset.mem_insert_self _ _), map_zero, sub_zero] at hroot
    obtain ⟨q, hq⟩ := hroot
    have hq0 : q ≠ 0 := by intro h; apply hp; simp [hq, h]
    have hqs : ∀ j ∈ s, q.eval (v j) = 0 := by
      intro j hj
      have h := hz j (Finset.mem_insert_of_mem hj)
      rw [hq, Polynomial.eval_mul, Polynomial.eval_sub,
        Polynomial.eval_X, Polynomial.eval_C] at h
      apply (mul_eq_zero.mp h).resolve_left
      intro he
      have heq := hv (Finset.mem_insert_of_mem hj) (Finset.mem_insert_self _ _)
        (sub_eq_zero.mp he)
      exact hi (heq ▸ hj)
    have hb := ih (hv.mono (by intro j hj; exact Finset.mem_insert_of_mem hj)) q hq0 hqs
    rw [Finset.card_insert_of_notMem hi, hq,
      Polynomial.natDegree_mul (X_sub_C_ne_zero _) hq0, natDegree_X_sub_C]
    omega

noncomputable def selectorCofactor {I F : Type*} [DecidableEq I] [Field F]
    (s : Finset I) (v : I → F) (i : I) : F[X] :=
  ∏ j ∈ s.erase i, (X - C (v j))

noncomputable def normalizedSelectorBasis {I F : Type*} [DecidableEq I] [Field F]
    (s : Finset I) (v : I → F) (i : I) : F[X] :=
  C ((∏ j ∈ s.erase i, (v i - v j))⁻¹) * selectorCofactor s v i

theorem normalizedSelectorBasis_at_node {I F : Type*}
    [DecidableEq I] [Field F] (s : Finset I) (v : I → F)
    (hv : Set.InjOn v s) {i j : I} (hi : i ∈ s) (hj : j ∈ s) :
    (normalizedSelectorBasis s v i).eval (v j) = if i = j then 1 else 0 := by
  by_cases hij : i = j
  · subst j
    have hn : (∏ k ∈ s.erase i, (v i - v k)) ≠ 0 := by
      apply Finset.prod_ne_zero_iff.mpr
      intro k hk
      apply sub_ne_zero.mpr
      intro he
      exact (Finset.mem_erase.mp hk).1 (hv (Finset.mem_erase.mp hk).2 hi he.symm)
    simp [normalizedSelectorBasis, selectorCofactor, Polynomial.eval_prod, hn]
  · have hz : (selectorCofactor s v i).eval (v j) = 0 := by
      rw [selectorCofactor, Polynomial.eval_prod]
      apply Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨Ne.symm hij, hj⟩)
      simp
    simp [normalizedSelectorBasis, hz, hij]

private theorem selector_cofactor_degree {I F : Type*}
    [DecidableEq I] [Field F] (s : Finset I) (v : I → F) :
    (∏ j ∈ s, (X - C (v j))).natDegree ≤ s.card := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih =>
    rw [Finset.prod_insert hj, Finset.card_insert_of_notMem hj]
    exact (Polynomial.natDegree_mul_le).trans (by rw [natDegree_X_sub_C]; omega)

theorem normalizedSelectorBasis_sum {I F : Type*}
    [DecidableEq I] [Field F] (s : Finset I) (v : I → F)
    (hv : Set.InjOn v s) (hs : s.Nonempty) :
    ∑ i ∈ s, normalizedSelectorBasis s v i = 1 := by
  have hdegree (t : Finset I) (ht : t ⊆ s) :
      (∑ i ∈ t, normalizedSelectorBasis s v i).natDegree ≤ s.card - 1 := by
    induction t using Finset.induction_on with
    | empty => simp
    | @insert i t hi ih =>
      rw [Finset.sum_insert hi]
      apply (Polynomial.natDegree_add_le _ _).trans
      apply max_le
      · unfold normalizedSelectorBasis
        apply Polynomial.natDegree_mul_le.trans
        have hc := selector_cofactor_degree (s.erase i) v
        rw [Finset.card_erase_of_mem (ht (Finset.mem_insert_self _ _))] at hc
        simpa [selectorCofactor] using hc
      · exact ih (fun j hj => ht (Finset.mem_insert_of_mem hj))
  have hz (i : I) (hi : i ∈ s) :
      (∑ j ∈ s, normalizedSelectorBasis s v j).eval (v i) = 1 := by
    simp only [Polynomial.eval_finsetSum]
    rw [Finset.sum_eq_single i]
    · simpa using normalizedSelectorBasis_at_node s v hv hi hi
    · intro j hj hji
      simpa [hji] using normalizedSelectorBasis_at_node s v hv hj hi
    · exact fun h => (h hi).elim
  apply sub_eq_zero.mp
  by_contra hn
  have hb := selector_root_count s v hv
    ((∑ i ∈ s, normalizedSelectorBasis s v i) - 1) hn
    (fun i hi => by simp [hz i hi])
  have hd := (Polynomial.natDegree_sub_le
    (∑ i ∈ s, normalizedSelectorBasis s v i) 1).trans
    (max_le (hdegree s (Finset.Subset.refl _)) (by simp))
  have hp : 0 < s.card := Finset.card_pos.mpr hs
  omega

noncomputable def progressionQuotientSelector {F : Type*} [Field F]
    (ell d : ℕ) : F[X] :=
  -∑ i ∈ Finset.range ell,
    C ((i / d : ℕ) : F) *
      normalizedSelectorBasis (Finset.range ell) (fun j : ℕ => -(j : F)) i

theorem progressionQuotientSelector_at_index {F : Type*} [Field F]
    (ell d : ℕ)
    (hgrid : Set.InjOn (fun j : ℕ => -(j : F)) (Finset.range ell))
    {i : ℕ} (hi : i < ell) :
    (progressionQuotientSelector (F := F) ell d).eval (-(i : F)) =
      -((i / d : ℕ) : F) := by
  unfold progressionQuotientSelector
  rw [Polynomial.eval_neg, Polynomial.eval_finsetSum]
  congr 1
  rw [Finset.sum_eq_single i]
  · rw [Polynomial.eval_mul, Polynomial.eval_C,
      normalizedSelectorBasis_at_node _ _ hgrid
        (Finset.mem_range.mpr hi) (Finset.mem_range.mpr hi)]
    simp
  · intro j hj hji
    rw [Polynomial.eval_mul, normalizedSelectorBasis_at_node _ _ hgrid
      hj (Finset.mem_range.mpr hi)]
    simp [hji]
  · exact fun h => (h (Finset.mem_range.mpr hi)).elim

theorem progressionQuotientSelector_children {F : Type*} [Field F]
    (a : F) (d m : ℕ) (hd : 0 < d)
    (hgrid : Set.InjOn (fun j : ℕ => -(j : F)) (Finset.range (d * m)))
    {i : ℕ} (hi : i < d * m) (ha : a + (i : F) = 0) :
    let z := (progressionQuotientSelector (F := F) (d * m) d).eval a
    progressionPrefix (a - (d : F) * z) 1 d = 0 ∧
      progressionPrefix z 1 m = 0 := by
  have hai : a = -(i : F) := eq_neg_of_add_eq_zero_left ha
  have hz := progressionQuotientSelector_at_index (d * m) d hgrid hi
  dsimp
  rw [hai, hz]
  constructor
  · unfold progressionPrefix
    apply Finset.prod_eq_zero (Finset.mem_range.mpr (Nat.mod_lt i hd))
    have hdiv : i % d + d * (i / d) = i := Nat.mod_add_div i d
    have hc := congrArg (fun k : ℕ => (k : F)) hdiv
    push_cast at hc
    simp only [one_mul]
    rw [← hc]
    ring
  · unfold progressionPrefix
    apply Finset.prod_eq_zero (Finset.mem_range.mpr ((Nat.div_lt_iff_lt_mul hd).mpr
      (by simpa [Nat.mul_comm] using hi)))
    simp

theorem progressionQuotientSelector_binary_residual {F : Type*} [Field F]
    (m : ℕ)
    (hgrid : Set.InjOn (fun j : ℕ => -(j : F)) (Finset.range (2 * m)))
    {i : ℕ} (hi : i < 2 * m) :
    -(i : F) - 2 *
      (progressionQuotientSelector (F := F) (2 * m) 2).eval (-(i : F)) =
      -((i % 2 : ℕ) : F) := by
  rw [progressionQuotientSelector_at_index _ _ hgrid hi]
  have hc := congrArg (fun k : ℕ => (k : F)) (Nat.mod_add_div i 2)
  push_cast at hc
  rw [← hc]
  ring

theorem progressionQuotientSelector_binary_sign {F : Type*} [Field F]
    (m : ℕ)
    (hgrid : Set.InjOn (fun j : ℕ => -(j : F)) (Finset.range (2 * m)))
    {i : ℕ} (hi : i < 2 * m) :
    1 + 2 * (-(i : F)) - 4 *
      (progressionQuotientSelector (F := F) (2 * m) 2).eval (-(i : F)) =
      (-1 : F) ^ i := by
  have hr := progressionQuotientSelector_binary_residual m hgrid hi
  calc
    1 + 2 * (-(i : F)) - 4 *
        (progressionQuotientSelector (F := F) (2 * m) 2).eval (-(i : F)) =
        1 + 2 * (-(i : F) - 2 *
          (progressionQuotientSelector (F := F) (2 * m) 2).eval (-(i : F))) := by ring
    _ = 1 + 2 * (-((i % 2 : ℕ) : F)) := by rw [hr]
    _ = (-1 : F) ^ i := by
      rw [neg_one_pow_eq_pow_mod_two i]
      have hm : i % 2 = 0 ∨ i % 2 = 1 := by omega
      rcases hm with hm | hm
      · simp [hm]
      · simp [hm]; ring

#print axioms normalizedSelectorBasis_at_node
#print axioms normalizedSelectorBasis_sum
#print axioms progressionQuotientSelector_at_index
#print axioms progressionQuotientSelector_children
#print axioms progressionQuotientSelector_binary_residual
#print axioms progressionQuotientSelector_binary_sign

end SemiprimeDiscussion
