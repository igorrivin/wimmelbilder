import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite algebra and inequalities for the negative constant shift in
the determinant-target source. The sorted-node gap geometry is an explicit
premise below; positivity of the repaired form is derived from it. -/

section Ring
variable {R : Type*} [CommRing R] {m : ℕ}

def realSignKernel (a : Fin m → R) (x : R) : R := ∏ i, (x - a i)

def realSignTail (a c : Fin m → R) (x : R) : R :=
  ∑ i, c i * ∏ j ∈ Finset.univ.erase i, (x - a j)

def realSignCubic (q₂ q₁ q₀ x : R) : R :=
  x ^ 3 + q₂ * x ^ 2 + q₁ * x + q₀

def realSignForm (a c : Fin m → R) (q₂ q₁ q₀ x : R) : R :=
  realSignKernel a x * realSignCubic q₂ q₁ q₀ x + realSignTail a c x

private theorem realSign_kernel_node (a : Fin m → R) (i : Fin m) :
    realSignKernel a (a i) = 0 := by
  apply Finset.prod_eq_zero (Finset.mem_univ i)
  simp

private theorem realSign_form_node (a c : Fin m → R)
    (q₂ q₁ q₀ : R) (i : Fin m) :
    realSignForm a c q₂ q₁ q₀ (a i) =
      c i * ∏ j ∈ Finset.univ.erase i, (a i - a j) := by
  classical
  rw [realSignForm, realSign_kernel_node, zero_mul, zero_add]
  unfold realSignTail
  apply Finset.sum_eq_single i
  · intro j _ hji
    have hi : i ∈ Finset.univ.erase j :=
      Finset.mem_erase.mpr ⟨Ne.symm hji, Finset.mem_univ i⟩
    have hz : (∏ k ∈ Finset.univ.erase j, (a i - a k)) = 0 := by
      apply Finset.prod_eq_zero hi
      simp
    rw [hz, mul_zero]
  · simp

private theorem realSign_shift_identity (a c : Fin m → R)
    (q₂ q₁ q₀ D x : R) :
    realSignForm a c q₂ q₁ (q₀ - D) x =
      realSignForm a c q₂ q₁ q₀ x - D * realSignKernel a x := by
  unfold realSignForm realSignCubic
  ring

end Ring

/-- The literal integral constant shift preserves every prescribed value
and the evaluation at every integer argument modulo the input. -/
theorem determinant_centering_congruences {m : ℕ}
    (a c : Fin m → ℤ) (q₂ q₁ q₀ ell N K : ℤ) :
    (∀ i, realSignForm a c q₂ q₁ (q₀ - ell * N * K) (a i) =
      realSignForm a c q₂ q₁ q₀ (a i)) ∧
    (∀ x, Int.ModEq N
      (realSignForm a c q₂ q₁ (q₀ - ell * N * K) x)
      (realSignForm a c q₂ q₁ q₀ x)) := by
  constructor
  · intro i
    rw [realSign_shift_identity, realSign_kernel_node, mul_zero, sub_zero]
  · intro x
    apply Int.modEq_iff_dvd.mpr
    rw [realSign_shift_identity]
    refine ⟨ell * K * realSignKernel a x, ?_⟩
    ring

section OrderedField
variable {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
variable {m : ℕ}

def realSignShift [FloorRing R] (B C M : R) : ℤ :=
  ⌊(B + C) / M⌋ + 1

/-- The actual floor choice, rather than a supplied sufficient shift,
makes every value at most B strictly less than -C after subtraction. -/
theorem determinant_floor_shift [FloorRing R] (B C M y : R)
    (hM : 0 < M) (hy : y ≤ B) :
    y - M * (realSignShift B C M : R) < -C := by
  have h := Int.lt_floor_add_one ((B + C) / M)
  have hcast : (B + C) / M < (realSignShift B C M : R) := by
    simpa only [realSignShift, Int.cast_add, Int.cast_one] using h
  have hb := (div_lt_iff₀ hM).mp hcast
  nlinarith

/-- Nonnegative cubic coefficients supply both the endpoint upper bound
used by the shift and the lower bound used in the canonical-lift audit. -/
theorem determinant_cubic_bounds (q₂ q₁ q₀ x N : R)
    (h₂ : 0 ≤ q₂) (h₁ : 0 ≤ q₁) (h₀ : 0 ≤ q₀)
    (hx : 0 ≤ x) (hxN : x ≤ N) :
    x ^ 3 ≤ realSignCubic q₂ q₁ q₀ x ∧
      realSignCubic q₂ q₁ q₀ x ≤ realSignCubic q₂ q₁ q₀ N := by
  have hp₂ : x ^ 2 ≤ N ^ 2 := pow_le_pow_left₀ hx hxN 2
  have hp₃ : x ^ 3 ≤ N ^ 3 := pow_le_pow_left₀ hx hxN 3
  have ht₂ := mul_le_mul_of_nonneg_left hp₂ h₂
  have ht₁ := mul_le_mul_of_nonneg_left hxN h₁
  have hn₂ := mul_nonneg h₂ (sq_nonneg x)
  have hn₁ := mul_nonneg h₁ hx
  unfold realSignCubic
  constructor <;> linarith

omit [LinearOrder R] [IsStrictOrderedRing R] in
private theorem realSign_factorization (a c : Fin m → R)
    (q₂ q₁ q₀ x : R) (hn : ∀ i, x - a i ≠ 0) :
    realSignForm a c q₂ q₁ q₀ x =
      realSignKernel a x *
        (realSignCubic q₂ q₁ q₀ x + ∑ i, c i / (x - a i)) := by
  classical
  have hterm (i : Fin m) :
      c i * (∏ j ∈ Finset.univ.erase i, (x - a j)) =
        realSignKernel a x * (c i / (x - a i)) := by
    have hp := Finset.mul_prod_erase Finset.univ (fun j => x - a j)
      (Finset.mem_univ i)
    dsimp [realSignKernel]
    rw [← hp]
    field_simp [hn i]
  unfold realSignForm realSignTail
  simp_rw [hterm]
  rw [← Finset.mul_sum]
  ring

/-- The two incident signed residues are nonpositive, even arbitrarily
near the endpoints; all other terms are bounded using their actual
distance and coefficient bounds. No bound on the sum is assumed. -/
theorem determinant_signed_tail_bound (a c : Fin m → R)
    (x C : R) (l r : Fin m) (hC : 0 ≤ C)
    (hc : ∀ i, |c i| ≤ C)
    (hl : a l < x) (hr : x < a r)
    (hcl : c l ≤ 0) (hcr : 0 ≤ c r)
    (hsep : ∀ i, i ≠ l → i ≠ r → 1 ≤ |x - a i|) :
    (∑ i, c i / (x - a i)) ≤ (m : R) * C := by
  have hb (i : Fin m) : c i / (x - a i) ≤ C := by
    by_cases hil : i = l
    · subst i
      exact (div_nonpos_of_nonpos_of_nonneg hcl (sub_pos.mpr hl).le).trans hC
    by_cases hir : i = r
    · subst i
      exact (div_nonpos_of_nonneg_of_nonpos hcr (sub_neg.mpr hr).le).trans hC
    have hd := hsep i hil hir
    have hdpos : 0 < |x - a i| := lt_of_lt_of_le zero_lt_one hd
    calc
      c i / (x - a i) ≤ |c i / (x - a i)| := le_abs_self _
      _ = |c i| / |x - a i| := abs_div _ _
      _ ≤ C := (div_le_iff₀ hdpos).mpr (by nlinarith [hc i])
  calc
    (∑ i, c i / (x - a i)) ≤ ∑ _i : Fin m, C :=
      Finset.sum_le_sum (fun i _ => hb i)
    _ = (m : R) * C := by simp

/-- For every actual root, the explicit floor shift and signed-gap data
exclude a negative kernel; the literal interpolation values exclude a
zero kernel. The geometric premise specifies gaps, not form positivity. -/
theorem determinant_centered_root_positive [FloorRing R]
    (a c : Fin m → R) (q₂ q₁ q₀ N M C x : R)
    (h₂ : 0 ≤ q₂) (h₁ : 0 ≤ q₁) (h₀ : 0 ≤ q₀)
    (hM : 0 < M) (hC : 0 ≤ C) (hc : ∀ i, |c i| ≤ C)
    (htarget : ∀ i, 0 < c i * ∏ j ∈ Finset.univ.erase i, (a i - a j))
    (hgap : realSignKernel a x < 0 →
      0 ≤ x ∧ x ≤ N ∧ ∃ l r : Fin m,
        a l < x ∧ x < a r ∧ c l ≤ 0 ∧ 0 ≤ c r ∧
          ∀ i, i ≠ l → i ≠ r → 1 ≤ |x - a i|)
    (hroot : realSignForm a c q₂ q₁
      (q₀ - M * (realSignShift (realSignCubic q₂ q₁ q₀ N) ((m : R) * C) M : R))
      x = 0) :
    0 < realSignKernel a x := by
  classical
  have hn : ∀ i, x - a i ≠ 0 := by
    intro i hi
    have hxi : x = a i := sub_eq_zero.mp hi
    have ht := htarget i
    rw [hxi, realSign_form_node] at hroot
    linarith
  have hk : realSignKernel a x ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr (fun i _ => hn i)
  by_contra hpos
  have hneg : realSignKernel a x < 0 := lt_of_le_of_ne (le_of_not_gt hpos) hk
  obtain ⟨hx, hxN, l, r, hl, hr, hcl, hcr, hsep⟩ := hgap hneg
  have hq := (determinant_cubic_bounds q₂ q₁ q₀ x N h₂ h₁ h₀ hx hxN).2
  have hshift := determinant_floor_shift (realSignCubic q₂ q₁ q₀ N)
    ((m : R) * C) M (realSignCubic q₂ q₁ q₀ x) hM hq
  have htail := determinant_signed_tail_bound a c x C l r hC hc hl hr hcl hcr hsep
  have hinside : realSignCubic q₂ q₁
      (q₀ - M * (realSignShift (realSignCubic q₂ q₁ q₀ N) ((m : R) * C) M : R))
      x + ∑ i, c i / (x - a i) < 0 := by
    unfold realSignCubic at hshift ⊢
    linarith
  rw [realSign_factorization a c _ _ _ x hn] at hroot
  have hp := mul_pos_of_neg_of_neg hneg hinside
  linarith

/-- The even-sized aggregate has exactly the kernel's sign under an
actual ordered-field homomorphism. A negative image therefore excludes
a square; positivity after repair is not asserted to be sufficient. -/
theorem determinant_real_hom_sign {K : Type*} [CommRing K]
    (phi : K →+* R) (z : K) (a : Fin m → K) (hm : Even m) :
    phi (∏ i, (a i - z)) = realSignKernel (fun i => phi (a i)) (phi z) ∧
      (realSignKernel (fun i => phi (a i)) (phi z) < 0 →
        ¬ IsSquare (∏ i, (a i - z))) := by
  have heq : phi (∏ i, (a i - z)) =
      realSignKernel (fun i => phi (a i)) (phi z) := by
    rw [map_prod]
    simp only [map_sub]
    have he (i : Fin m) : phi (a i) - phi z = -(phi z - phi (a i)) := by ring
    simp_rw [he]
    rw [Finset.prod_neg]
    simp only [Finset.card_univ, Fintype.card_fin, hm.neg_one_pow, one_mul]
    rfl
  refine ⟨heq, ?_⟩
  intro hneg hs
  obtain ⟨w, hw⟩ := hs
  have hh := congrArg phi hw
  rw [map_mul, heq] at hh
  have hnon : 0 ≤ phi w * phi w := mul_self_nonneg _
  linarith

end OrderedField

#print axioms determinant_centering_congruences
#print axioms determinant_floor_shift
#print axioms determinant_cubic_bounds
#print axioms determinant_signed_tail_bound
#print axioms determinant_centered_root_positive
#print axioms determinant_real_hom_sign

end SemiprimeDiscussion
