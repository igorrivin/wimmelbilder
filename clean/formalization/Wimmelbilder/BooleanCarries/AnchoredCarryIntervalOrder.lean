import Wimmelbilder.BooleanCarries.RetainedCarryRowAddition
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual anchored carry endpoints and their ordered-selector regime.
The quotient is the natural product quotient, not an unconstrained
supplied carry. Counting algorithms and arbitrary suffix contractions
are outside these finite arithmetic statements. -/

def anchoredBlockEndpoint (q z a₀ b : ℕ) : ℕ :=
  z * b + a₀ * b / q

theorem anchored_low_product_split (q v a₀ b : ℕ)
    (hv : v < q) (hmod : Nat.ModEq q (a₀ * b) v) :
    q * (a₀ * b / q) + v = a₀ * b := by
  have hr : (a₀ * b) % q = v := by
    change (a₀ * b) % q = v % q at hmod
    exact hmod.trans (Nat.mod_eq_of_lt hv)
  have hd := Nat.mod_add_div (a₀ * b) q
  omega

theorem anchored_low_quotient_lt (q a₀ b : ℕ)
    (hq : 0 < q) (ha : a₀ < q) (hb : 0 < b) :
    a₀ * b / q < b := by
  apply (Nat.div_lt_iff_lt_mul hq).mpr
  nlinarith [Nat.mul_lt_mul_of_pos_right ha hb]

theorem anchored_block_endpoint_equation (q v z a₀ b : ℕ)
    (hv : v < q) (hmod : Nat.ModEq q (a₀ * b) v) :
    q * anchoredBlockEndpoint q z a₀ b + v = (q * z + a₀) * b := by
  have hd := anchored_low_product_split q v a₀ b hv hmod
  unfold anchoredBlockEndpoint
  nlinarith

/-- The full natural row equation forces precisely the acquired affine
endpoint. No quotient multiplicity or additional solution is omitted. -/
theorem anchored_block_endpoint_iff (q v z a₀ b C : ℕ)
    (hq : 0 < q) (hv : v < q) (hmod : Nat.ModEq q (a₀ * b) v) :
    (q * C + v = (q * z + a₀) * b) ↔
      C = anchoredBlockEndpoint q z a₀ b := by
  have he := anchored_block_endpoint_equation q v z a₀ b hv hmod
  constructor
  · intro h
    exact Nat.eq_of_mul_eq_mul_left hq (Nat.add_right_cancel (h.trans he.symm))
  · rintro rfl
    exact he

theorem anchored_block_endpoint_guard (q v z a₀ b : ℕ)
    (hv : v < q) (ha : 0 < q * z + a₀) (hb : b < q)
    (hmod : Nat.ModEq q (a₀ * b) v) :
    anchoredBlockEndpoint q z a₀ b < q * z + a₀ := by
  have he := anchored_block_endpoint_equation q v z a₀ b hv hmod
  have hm := Nat.mul_lt_mul_of_pos_left hb ha
  nlinarith

/-- The genuine product quotient is below b, which makes widely spaced
high words order endpoints by the odd selector, despite inversion of the
low multiplicand word. -/
theorem anchored_block_endpoint_lt_of_gap (q z a₀ a₁ b b' : ℕ)
    (hq : 0 < q) (hz : q ≤ 2 * z) (ha : a₀ < q)
    (hb : 0 < b) (hbq : b < q) (hgap : b + 2 ≤ b') :
    anchoredBlockEndpoint q z a₀ b < anchoredBlockEndpoint q z a₁ b' := by
  have hd := anchored_low_quotient_lt q a₀ b hq ha hb
  have hmul := Nat.mul_le_mul_left z hgap
  unfold anchoredBlockEndpoint
  calc
    z * b + a₀ * b / q < z * b + q := Nat.add_lt_add_left (hd.trans hbq) _
    _ ≤ z * b + 2 * z := Nat.add_le_add_left hz _
    _ = z * (b + 2) := by ring
    _ ≤ z * b' := hmul
    _ ≤ z * b' + a₁ * b' / q := Nat.le_add_right _ _

theorem anchored_block_endpoint_lt_of_odd (q z a₀ a₁ b b' : ℕ)
    (hq : 0 < q) (hz : q ≤ 2 * z) (ha : a₀ < q)
    (hbq : b < q) (hb : b % 2 = 1) (hb' : b' % 2 = 1) (hbb : b < b') :
    anchoredBlockEndpoint q z a₀ b < anchoredBlockEndpoint q z a₁ b' := by
  apply anchored_block_endpoint_lt_of_gap q z a₀ a₁ b b' hq hz ha
  · omega
  · exact hbq
  · omega

/-- A leading-one high word in the m≥2t regime supplies the actual
ordering inequality q≤2z. -/
theorem anchored_leading_high_word_order (m t z : ℕ)
    (ht : 0 < t) (hm : 2 * t ≤ m) (hz : 2 ^ (m - t - 1) ≤ z) :
    2 ^ t ≤ 2 * z := by
  have he : m - t = (m - t - 1) + 1 := by omega
  calc
    2 ^ t ≤ 2 ^ (m - t) := Nat.pow_le_pow_right (by omega) (by omega)
    _ = 2 ^ ((m - t - 1) + 1) := congrArg (fun j : ℕ => 2 ^ j) he
    _ = 2 * 2 ^ (m - t - 1) := by rw [pow_succ, Nat.mul_comm]
    _ ≤ 2 * z := Nat.mul_le_mul_left 2 hz

/-- The actual guarded suffix equation is exactly remainder plus quotient.
This retains the modulus a rather than replacing it by an interval. -/
theorem anchored_suffix_quotient_remainder_iff (a w C B : ℕ)
    (ha : 0 < a) (hC : C < a) :
    (w = C + a * B) ↔ (C = w % a ∧ B = w / a) := by
  constructor
  · intro h
    have hr : w % a = C := by
      rw [h]
      simp [Nat.add_mod, Nat.mod_eq_of_lt hC]
    have hd := Nat.mod_add_div w a
    refine ⟨hr.symm, ?_⟩
    apply Nat.eq_of_mul_eq_mul_left ha
    omega
  · rintro ⟨rfl, rfl⟩
    exact (Nat.mod_add_div w a).symm

/-- Inversion times the fixed public unit is an actual involution. Thus
selector-order unranking does not repeat multiplicand residues. -/
def anchoredInverseResidueEquiv {G : Type*} [CommGroup G] (v : G) : G ≃ G where
  toFun b := v * b⁻¹
  invFun a := v * a⁻¹
  left_inv b := by simp [mul_inv_rev]
  right_inv a := by simp [mul_inv_rev]

theorem anchored_inverse_residue_relation {G : Type*} [CommGroup G]
    (v a b : G) : a * b = v ↔ a = anchoredInverseResidueEquiv v b := by
  change a * b = v ↔ a = v * b⁻¹
  constructor
  · intro h
    rw [← h]
    simp [mul_assoc]
  · rintro rfl
    simp [mul_assoc]

theorem anchored_inverse_residue_image_card {G : Type*} [CommGroup G]
    [DecidableEq G] (v : G) (B : Finset G) :
    (B.image (anchoredInverseResidueEquiv v)).card = B.card := by
  exact Finset.card_image_of_injective B (anchoredInverseResidueEquiv v).injective

#print axioms anchored_low_product_split
#print axioms anchored_low_quotient_lt
#print axioms anchored_block_endpoint_equation
#print axioms anchored_block_endpoint_iff
#print axioms anchored_block_endpoint_guard
#print axioms anchored_block_endpoint_lt_of_gap
#print axioms anchored_block_endpoint_lt_of_odd
#print axioms anchored_leading_high_word_order
#print axioms anchored_suffix_quotient_remainder_iff
#print axioms anchored_inverse_residue_relation
#print axioms anchored_inverse_residue_image_card

end SemiprimeDiscussion
