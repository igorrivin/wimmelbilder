import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

abbrev halfOpenResidueFiber (C q r : ℕ) :=
  {x : Fin (q * C) // x.val % C = r}

abbrev inclusiveResidueFiber (C q r : ℕ) :=
  {x : Fin (q * C + 1) // x.val % C = r}

private theorem residue_encoding_lt {C q r k : ℕ}
    (hr : r < C) (hk : k < q) : k * C + r < q * C := by
  calc
    k * C + r < k * C + C := Nat.add_lt_add_left hr _
    _ = (k + 1) * C := by ring
    _ ≤ q * C := Nat.mul_le_mul_right C (Nat.succ_le_of_lt hk)

private theorem residue_encoding_mod {C r k : ℕ} (hr : r < C) :
    (k * C + r) % C = r := by
  simp [Nat.add_mod, Nat.mod_eq_of_lt hr]

private theorem residue_encoding_div {C r k : ℕ}
    (hC : 0 < C) (hr : r < C) : (k * C + r) / C = k := by
  rw [Nat.add_comm, Nat.add_mul_div_right r k hC, Nat.div_eq_of_lt hr, zero_add]

/-- The actual quotient and remainder give a bijection on a half-open
window containing q complete residue periods. -/
def halfOpenResidueEquiv (C q r : ℕ) (hC : 0 < C) (hr : r < C) :
    halfOpenResidueFiber C q r ≃ Fin q where
  toFun x := ⟨x.val.val / C, (Nat.div_lt_iff_lt_mul hC).mpr x.val.isLt⟩
  invFun k := ⟨⟨k.val * C + r, residue_encoding_lt hr k.isLt⟩,
    residue_encoding_mod hr⟩
  left_inv x := by
    apply Subtype.ext
    apply Fin.ext
    change x.val.val / C * C + r = x.val.val
    calc
      _ = C * (x.val.val / C) + r := by rw [Nat.mul_comm]
      _ = C * (x.val.val / C) + x.val.val % C :=
        congrArg (fun z => C * (x.val.val / C) + z) x.property.symm
      _ = x.val.val := Nat.div_add_mod _ _
  right_inv k := by
    apply Fin.ext
    exact residue_encoding_div hC hr

private theorem inclusive_residue_quotient_lt {C q r x : ℕ}
    (hC : 0 < C) (hx : x < q * C + 1) (hm : x % C = r) :
    x / C < q + if r = 0 then 1 else 0 := by
  by_cases hr0 : r = 0
  · simp only [hr0, ite_true]
    apply (Nat.div_lt_iff_lt_mul hC).mpr
    calc
      x ≤ q * C := by omega
      _ < q * C + C := Nat.lt_add_of_pos_right hC
      _ = (q + 1) * C := by ring
  · simp only [hr0, ite_false, add_zero]
    apply (Nat.div_lt_iff_lt_mul hC).mpr
    have hne : x ≠ q * C := by
      intro he
      apply hr0
      simpa [he] using hm.symm
    omega

private theorem inclusive_residue_encoding_lt {C q r k : ℕ}
    (hr : r < C) (hk : k < q + if r = 0 then 1 else 0) :
    k * C + r < q * C + 1 := by
  by_cases hr0 : r = 0
  · simp only [hr0, ite_true] at hk
    have hm := Nat.mul_le_mul_right C (Nat.le_of_lt_succ hk)
    simpa only [hr0, add_zero] using Nat.lt_succ_of_le hm
  · simp only [hr0, ite_false, add_zero] at hk
    exact (residue_encoding_lt hr hk).trans (Nat.lt_succ_self _)

/-- Including the final endpoint adds exactly its zero-residue quotient;
the inverse map is still the actual integer k*C+r. -/
def inclusiveResidueEquiv (C q r : ℕ) (hC : 0 < C) (hr : r < C) :
    inclusiveResidueFiber C q r ≃ Fin (q + if r = 0 then 1 else 0) where
  toFun x := ⟨x.val.val / C, inclusive_residue_quotient_lt hC x.val.isLt x.property⟩
  invFun k := ⟨⟨k.val * C + r, inclusive_residue_encoding_lt hr k.isLt⟩,
    residue_encoding_mod hr⟩
  left_inv x := by
    apply Subtype.ext
    apply Fin.ext
    change x.val.val / C * C + r = x.val.val
    calc
      _ = C * (x.val.val / C) + r := by rw [Nat.mul_comm]
      _ = C * (x.val.val / C) + x.val.val % C :=
        congrArg (fun z => C * (x.val.val / C) + z) x.property.symm
      _ = x.val.val := Nat.div_add_mod _ _
  right_inv k := by
    apply Fin.ext
    exact residue_encoding_div hC hr

theorem half_open_residue_fiber_card (C q r : ℕ) (hC : 0 < C) (hr : r < C) :
    Fintype.card (halfOpenResidueFiber C q r) = q := by
  simpa using Fintype.card_congr (halfOpenResidueEquiv C q r hC hr)

theorem inclusive_residue_fiber_card (C q r : ℕ) (hC : 0 < C) (hr : r < C) :
    Fintype.card (inclusiveResidueFiber C q r) = q + if r = 0 then 1 else 0 := by
  simpa using Fintype.card_congr (inclusiveResidueEquiv C q r hC hr)

theorem inclusive_residue_fiber_bounds (C q r : ℕ) (hC : 0 < C) (hr : r < C) :
    q ≤ Fintype.card (inclusiveResidueFiber C q r) ∧
      Fintype.card (inclusiveResidueFiber C q r) ≤ q + 1 := by
  rw [inclusive_residue_fiber_card C q r hC hr]
  split_ifs <;> omega

private theorem residue_fiber_card_congr (m n C r : ℕ) (h : m = n) :
    Fintype.card {x : Fin m // x.val % C = r} =
      Fintype.card {x : Fin n // x.val % C = r} := by
  subst n
  rfl

/-- A single source digit leaves B^3 coefficients, with one additional
choice exactly in the zero residue class. -/
theorem four_digit_residue_card_base {B r : ℕ} (hB : 0 < B) (hr : r < B) :
    Fintype.card {x : Fin (B ^ 4 + 1) // x.val % B = r} =
      B ^ 3 + if r = 0 then 1 else 0 := by
  calc
    _ = Fintype.card (inclusiveResidueFiber B (B ^ 3) r) :=
      residue_fiber_card_congr _ _ _ _ (by ring)
    _ = _ := inclusive_residue_fiber_card B (B ^ 3) r hB hr

/-- An actual paired-digit residue leaves B^2 coefficients, with the
same single extra endpoint in its zero residue class. -/
theorem four_digit_residue_card_square {B r : ℕ} (hB : 0 < B) (hr : r < B ^ 2) :
    Fintype.card {x : Fin (B ^ 4 + 1) // x.val % (B ^ 2) = r} =
      B ^ 2 + if r = 0 then 1 else 0 := by
  calc
    _ = Fintype.card (inclusiveResidueFiber (B ^ 2) (B ^ 2) r) :=
      residue_fiber_card_congr _ _ _ _ (by ring)
    _ = _ := inclusive_residue_fiber_card (B ^ 2) (B ^ 2) r (Nat.pow_pos hB) hr

/-- A coefficient bounded by (B-1) times the carry bound preserves that
bound under the actual floor-division carry update. -/
theorem carry_step_le_of_coefficient_bound {B C k c : ℕ} (hB : 1 ≤ B)
    (hk : k ≤ C) (hc : c ≤ (B - 1) * C) : (k + c) / B ≤ C := by
  apply Nat.div_le_of_le_mul
  calc
    k + c ≤ C + (B - 1) * C := Nat.add_le_add hk hc
    _ = (B - 1 + 1) * C := by ring
    _ = B * C := by rw [Nat.sub_add_cancel hB]

/-- The rectangular restriction used for the tight carry fiber is
closed under the actual carry update. -/
theorem tight_rectangular_carry_step {B L k c : ℕ} (hB : 2 ≤ B)
    (hk : k < 2 * L * B) (hc : c < L * B ^ 2) :
    (k + c) / B < 2 * L * B := by
  apply (Nat.div_lt_iff_lt_mul (by omega : 0 < B)).mpr
  have hmul := Nat.mul_le_mul_left (L * B) hB
  have hfirst : 2 * L * B ≤ L * B ^ 2 := by
    calc
      _ = (L * B) * 2 := by ring
      _ ≤ (L * B) * B := hmul
      _ = L * B ^ 2 := by ring
  calc
    k + c < 2 * L * B + L * B ^ 2 := Nat.add_lt_add hk hc
    _ ≤ L * B ^ 2 + L * B ^ 2 := Nat.add_le_add_right hfirst _
    _ = (2 * L * B) * B := by ring

#print axioms halfOpenResidueEquiv
#print axioms inclusiveResidueEquiv
#print axioms half_open_residue_fiber_card
#print axioms inclusive_residue_fiber_card
#print axioms inclusive_residue_fiber_bounds
#print axioms four_digit_residue_card_base
#print axioms four_digit_residue_card_square
#print axioms carry_step_le_of_coefficient_bound
#print axioms tight_rectangular_carry_step

end SemiprimeDiscussion
