import Wimmelbilder.BilinearCharacterSum
import Wimmelbilder.AffineCaseSplit

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual integer Walsh coefficients on a binary cube. Orthogonality
is obtained from the finite translation argument and the explicit
coordinate witness for a nonzero dot product. Only inversion at zero
is needed for the acquired marginal-mask obstruction. -/

def binaryTraceSign : AddChar (ZMod 2) ℤ where
  toFun x := if x = 0 then 1 else -1
  map_zero_eq_one' := by simp
  map_add_eq_mul' := by
    intro x y
    have h : ∀ x y : ZMod 2,
        (if x + y = 0 then (1 : ℤ) else -1) =
          (if x = 0 then (1 : ℤ) else -1) *
          (if y = 0 then (1 : ℤ) else -1) := by decide
    exact h x y

private def binaryTraceCharacter {h : ℕ} (u : Fin h → ZMod 2) :
    AddChar (Fin h → ZMod 2) ℤ where
  toFun e := binaryTraceSign (binaryDot u e)
  map_zero_eq_one' := by simp
  map_add_eq_mul' x y := by
    rw [map_add, binaryTraceSign.map_add_eq_mul]

def binaryTraceWalsh {h : ℕ} (n : (Fin h → ZMod 2) → ℤ)
    (e : Fin h → ZMod 2) : ℤ :=
  ∑ u, n u * binaryTraceSign (binaryDot u e)

private theorem binary_trace_character_trivial_iff {h : ℕ}
    (u : Fin h → ZMod 2) :
    (∀ e, binaryTraceCharacter u e = 1) ↔ u = 0 := by
  constructor
  · intro ht
    by_contra hu
    obtain ⟨e, he⟩ := binary_dot_hits_one u hu
    have ht' := ht e
    change binaryTraceSign (binaryDot u e) = 1 at ht'
    rw [he] at ht'
    norm_num [binaryTraceSign] at ht'
  · intro hu e
    subst u
    simp [binaryTraceCharacter, binaryDot, binaryTraceSign]

/-- Orthogonality of the literal binary sign/dot-product character. -/
theorem binary_trace_mask_orthogonality {h : ℕ} (u : Fin h → ZMod 2) :
    (∑ e : Fin h → ZMod 2, binaryTraceSign (binaryDot u e)) =
      if u = 0 then (2 : ℤ) ^ h else 0 := by
  classical
  have hs := finite_character_sum (binaryTraceCharacter u)
  simp only [binary_trace_character_trivial_iff] at hs
  simpa [binaryTraceCharacter, Fintype.card_fun] using hs

private theorem binary_trace_walsh_zero {h : ℕ}
    (n : (Fin h → ZMod 2) → ℤ) :
    binaryTraceWalsh n 0 = ∑ u, n u := by
  simp [binaryTraceWalsh, binaryDot, binaryTraceSign]

/-- Summing the actual Walsh coefficients recovers the zero count. -/
theorem binary_trace_mask_inversion_zero {h : ℕ}
    (n : (Fin h → ZMod 2) → ℤ) :
    (∑ e, binaryTraceWalsh n e) = (2 : ℤ) ^ h * n 0 := by
  classical
  unfold binaryTraceWalsh
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, binary_trace_mask_orthogonality]
  simp [mul_ite, mul_comm]

/-- Vanishing at every nonzero mask forces actual integer divisibility
of the total marginal count. Nonnegative counts are not needed. -/
theorem binary_trace_mask_total_dvd {h : ℕ}
    (n : (Fin h → ZMod 2) → ℤ)
    (hvanish : ∀ e : Fin h → ZMod 2, e ≠ 0 → binaryTraceWalsh n e = 0) :
    (2 : ℤ) ^ h ∣ ∑ u, n u := by
  classical
  have hsum : (∑ e, binaryTraceWalsh n e) = binaryTraceWalsh n 0 := by
    apply Finset.sum_eq_single 0
    · intro e _ he
      exact hvanish e he
    · simp
  refine ⟨n 0, ?_⟩
  rw [← binary_trace_walsh_zero n, ← hsum]
  exact binary_trace_mask_inversion_zero n

/-- Failure of that divisibility acquires a nonzero mask with nonzero
Walsh coefficient; no successful mask or Fourier-rank premise is supplied. -/
theorem binary_trace_mask_exists {h : ℕ}
    (n : (Fin h → ZMod 2) → ℤ)
    (hnot : ¬ (2 : ℤ) ^ h ∣ ∑ u, n u) :
    ∃ e : Fin h → ZMod 2, e ≠ 0 ∧ binaryTraceWalsh n e ≠ 0 := by
  classical
  by_contra hn
  apply hnot
  apply binary_trace_mask_total_dvd n
  intro e he
  by_contra hne
  exact hn ⟨e, he, hne⟩

#print axioms binary_trace_mask_orthogonality
#print axioms binary_trace_mask_inversion_zero
#print axioms binary_trace_mask_total_dvd
#print axioms binary_trace_mask_exists

end SemiprimeDiscussion
