import Wimmelbilder.InverseInvolutionParity
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Weighted finite cancellation and a two-sheet readout criterion.
    All weights are in F₂. The arithmetic realization by lower-half odd
    residues, its fundamental domain, root acquisition, and the shared
    mask-basis algorithm are separate from these finite identities. -/

/-- An invariant weight on a finite involution retains exactly its
fixed-point contribution. The finite set itself is supplied. -/
theorem weighted_involution_fixed_sum
    {X : Type*} [DecidableEq X] (pool : Finset X) (g : X → X)
    (w : X → ZMod 2) (hinv : ∀ x, g (g x) = x)
    (hclosed : ∀ x ∈ pool, g x ∈ pool)
    (hweight : ∀ x ∈ pool, w (g x) = w x) :
    (∑ x ∈ pool, w x) = ∑ x ∈ pool.filter (fun x => g x = x), w x := by
  let moving := pool.filter (fun x => g x ≠ x)
  have hzero : (∑ x ∈ moving, w x) = 0 := by
    apply Finset.sum_involution (s := moving) (f := w) (fun x _ => g x)
    · intro x hx
      rw [hweight x (Finset.mem_filter.mp hx).1]
      exact CharTwo.add_self_eq_zero (w x)
    · intro x hx _
      exact (Finset.mem_filter.mp hx).2
    · intro x hx
      obtain ⟨hxpool, hne⟩ := Finset.mem_filter.mp hx
      apply Finset.mem_filter.mpr
      refine ⟨hclosed x hxpool, ?_⟩
      intro heq
      exact hne ((hinv x).symm.trans heq).symm
    · intro x _
      exact hinv x
  have hsplit := Finset.sum_filter_add_sum_filter_not pool (fun x => g x = x) w
  change (∑ x ∈ pool.filter (fun x => g x = x), w x) +
      (∑ x ∈ moving, w x) = ∑ x ∈ pool, w x at hsplit
  rw [hzero, add_zero] at hsplit
  exact hsplit.symm

/-- A symmetric finite binary matrix has the same total and diagonal sum.
This applies to weighted kernels, not only zero/one support counts. -/
theorem symmetric_binary_matrix_sum_diagonal
    {X : Type*} [DecidableEq X] (pool : Finset X)
    (Q : X → X → ZMod 2) (hsymm : ∀ a b, Q a b = Q b a) :
    (∑ a ∈ pool, ∑ b ∈ pool, Q a b) = ∑ a ∈ pool, Q a a := by
  have h := weighted_involution_fixed_sum (pool.product pool) Prod.swap
    (fun p : X × X => Q p.1 p.2) (fun p => Prod.swap_swap p)
    (fun p hp => by
      obtain ⟨ha, hb⟩ := Finset.mem_product.mp hp
      exact Finset.mem_product.mpr ⟨hb, ha⟩)
    (fun p _ => hsymm p.2 p.1)
  have hdiag : (pool.product pool).filter (fun p => Prod.swap p = p) = pool.diag := by
    ext p
    constructor
    · intro hp
      obtain ⟨hmem, hfix⟩ := Finset.mem_filter.mp hp
      exact Finset.mem_diag.mpr
        ⟨(Finset.mem_product.mp hmem).1, congrArg Prod.snd hfix⟩
    · intro hp
      obtain ⟨ha, hab⟩ := Finset.mem_diag.mp hp
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_product.mpr ⟨ha, hab ▸ ha⟩, ?_⟩
      exact Prod.ext hab.symm hab
  rw [hdiag, Finset.sum_diag] at h
  exact (Finset.sum_product' pool pool Q).symm.trans h

/-- Four-term rearrangement in F₂, used to transport symmetrization. -/
theorem binary_four_term_exchange (a b c d : ZMod 2)
    (h : a + b = c + d) : a + c = b + d := by
  have hexact : ∀ a b c d : ZMod 2, a + b = c + d → a + c = b + d := by
    decide
  exact hexact a b c d h

/-- Reflection invariance of the symmetrization, rather than of Q itself,
makes both same-sheet and crossed-sheet weights symmetric. -/
theorem symmetrized_invariance_sheet_symmetries
    {X : Type*} (tau : X → X) (hinv : ∀ a, tau (tau a) = a)
    (Q : X → X → ZMod 2)
    (hsym : ∀ a b, Q (tau a) (tau b) + Q (tau b) (tau a) = Q a b + Q b a) :
    (∀ a b, Q a b + Q (tau a) (tau b) = Q b a + Q (tau b) (tau a)) ∧
    (∀ a b, Q a (tau b) + Q (tau a) b = Q b (tau a) + Q (tau b) a) := by
  constructor
  · intro a b
    have h := binary_four_term_exchange _ _ _ _ (hsym a b)
    simpa only [add_comm] using h
  · intro a b
    have h := hsym a (tau b)
    simp only [hinv] at h
    have h' := binary_four_term_exchange _ _ _ _ h
    simpa only [add_comm] using h'

/-- The exact finite scalar expansion of two Boolean sheets. -/
theorem binary_two_sheet_scalar_sum (K0 K1 q00 q01 q10 q11 : ZMod 2) :
    (∑ s : ZMod 2, ∑ t : ZMod 2,
      (if s = t then K0 else K1) *
        (if s = 0 then (if t = 0 then q00 else q01)
         else (if t = 0 then q10 else q11))) =
      K0 * (q00 + q11) + K1 * (q01 + q10) := by
  have hexact : ∀ K0 K1 q00 q01 q10 q11 : ZMod 2,
      (∑ s : ZMod 2, ∑ t : ZMod 2,
        (if s = t then K0 else K1) *
          (if s = 0 then (if t = 0 then q00 else q01)
           else (if t = 0 then q10 else q11))) =
        K0 * (q00 + q11) + K1 * (q01 + q10) := by
    decide
  exact hexact K0 K1 q00 q01 q10 q11

/-- A supplied involution, symmetrized-Q invariant, and two symmetric
kernels give an exact diagonal readout for the actual two-sheet sum.
A geometric application separately identifies these kernels and a
fundamental domain; neither acquisition nor complexity is asserted here. -/
theorem two_sheet_symmetrized_weighted_readout
    {X : Type*} [DecidableEq X] (pool : Finset X)
    (tau : X → X) (hinv : ∀ a, tau (tau a) = a)
    (Q K0 K1 : X → X → ZMod 2)
    (hsym : ∀ a b, Q (tau a) (tau b) + Q (tau b) (tau a) = Q a b + Q b a)
    (hk0 : ∀ a b, K0 a b = K0 b a) (hk1 : ∀ a b, K1 a b = K1 b a) :
    (∑ a ∈ pool, ∑ b ∈ pool, ∑ s : ZMod 2, ∑ t : ZMod 2,
      (if s = t then K0 a b else K1 a b) *
        Q (if s = 0 then a else tau a) (if t = 0 then b else tau b)) =
      (∑ a ∈ pool, K0 a a * (Q a a + Q (tau a) (tau a))) +
      ∑ a ∈ pool, K1 a a * (Q a (tau a) + Q (tau a) a) := by
  have weights := symmetrized_invariance_sheet_symmetries tau hinv Q hsym
  have h0 := symmetric_binary_matrix_sum_diagonal pool
    (fun a b => K0 a b * (Q a b + Q (tau a) (tau b))) (by
      intro a b
      rw [hk0 a b, weights.1 a b])
  have h1 := symmetric_binary_matrix_sum_diagonal pool
    (fun a b => K1 a b * (Q a (tau b) + Q (tau a) b)) (by
      intro a b
      rw [hk1 a b, weights.2 a b])
  have hexpand : ∀ a b,
      (∑ s : ZMod 2, ∑ t : ZMod 2,
        (if s = t then K0 a b else K1 a b) *
          Q (if s = 0 then a else tau a) (if t = 0 then b else tau b)) =
        K0 a b * (Q a b + Q (tau a) (tau b)) +
          K1 a b * (Q a (tau b) + Q (tau a) b) := by
    intro a b
    have hQ : ∀ s t : ZMod 2,
        Q (if s = 0 then a else tau a) (if t = 0 then b else tau b) =
          if s = 0 then (if t = 0 then Q a b else Q a (tau b))
          else (if t = 0 then Q (tau a) b else Q (tau a) (tau b)) := by
      intro s t
      split_ifs <;> rfl
    simp_rw [hQ]
    exact binary_two_sheet_scalar_sum (K0 a b) (K1 a b)
      (Q a b) (Q a (tau b)) (Q (tau a) b) (Q (tau a) (tau b))
  simp_rw [hexpand]
  simp only [Finset.sum_add_distrib]
  exact congrArg₂ (fun x y : ZMod 2 => x + y) h0 h1

#print axioms weighted_involution_fixed_sum
#print axioms symmetric_binary_matrix_sum_diagonal
#print axioms binary_four_term_exchange
#print axioms symmetrized_invariance_sheet_symmetries
#print axioms binary_two_sheet_scalar_sum
#print axioms two_sheet_symmetrized_weighted_readout

end SemiprimeDiscussion
