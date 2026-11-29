import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The explicit gap and finite root-index bound used for complex cubic
unit extraction, together with actual odd/even power readout identities.
Number-field embeddings, unit integrality, root acquisition and runtime
remain ordinary mathematics. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The actual norm-product inequalities force a fixed real gap. -/
theorem cubic_unit_real_gap (e d : K) (he : 1 < e) (hd : d < 4)
    (hproduct : 1 ≤ (e - 1) * d) : 5 / 4 < e := by
  have hstrict : (e - 1) * d < (e - 1) * 4 :=
    mul_lt_mul_of_pos_left hd (sub_pos.mpr he)
  linarith

/-- Four powers of the gap already exceed two. -/
theorem cubic_unit_fourth_power_gap (e : K) (he : 5 / 4 < e) : 2 < e ^ 4 := by
  have he2 : (5 / 4 : K) ^ 2 < e ^ 2 := by
    nlinarith [sq_nonneg (e - 5 / 4)]
  have he4 : ((5 / 4 : K) ^ 2) ^ 2 < (e ^ 2) ^ 2 := by
    nlinarith [sq_nonneg (e ^ 2 - (5 / 4 : K) ^ 2)]
  norm_num at he4
  nlinarith [he4]

/-- A supplied unit below 2^H can have only these finitely many root
indices. The bound is derived from actual powers, not a supplied index. -/
theorem cubic_unit_root_index_bound (e U : K) (k H : ℕ)
    (he : 5 / 4 < e) (hH : 0 < H)
    (hpower : e ^ k = U) (hsize : U < 2 ^ H) : k < 4 * H := by
  have he1 : 1 ≤ e := by linarith
  have hfour := cubic_unit_fourth_power_gap e he
  have hstrict : (2 : K) ^ H < (e ^ 4) ^ H :=
    pow_lt_pow_left₀ hfour (by norm_num) (Nat.ne_of_gt hH)
  by_contra hn
  have hkn : 4 * H ≤ k := by omega
  have hmono : e ^ (4 * H) ≤ e ^ k := pow_le_pow_right₀ he1 hkn
  rw [pow_mul, hpower] at hmono
  exact (not_lt_of_ge hmono) (hsize.trans hstrict)

/-- The norm-product gap and the power-size cap combine directly. -/
theorem cubic_unit_norm_root_index_bound (e d U : K) (k H : ℕ)
    (he : 1 < e) (hd : d < 4) (hproduct : 1 ≤ (e - 1) * d)
    (hH : 0 < H) (hpower : e ^ k = U) (hsize : U < 2 ^ H) :
    k < 4 * H :=
  cubic_unit_root_index_bound e U k H (cubic_unit_real_gap e d he hd hproduct)
    hH hpower hsize

end OrderedField

section Ring
variable {R : Type*} [CommRing R]

/-- Odd root-index transport works in a composite residue ring: its
only inversion is the inverse of the supplied actual unit. -/
theorem cubic_unit_odd_root_transport (e : Rˣ) (h : R) (j : ℕ)
    (hh : h ^ 2 = (e : R) ^ (2 * j + 1)) :
    (h * ((e⁻¹ : Rˣ) : R) ^ j) ^ 2 = (e : R) := by
  have hc : (e : R) ^ j * ((e⁻¹ : Rˣ) : R) ^ j = 1 := by
    rw [← mul_pow]
    simp
  have hp : (e : R) ^ (2 * j + 1) = (e : R) * ((e : R) ^ j) ^ 2 := by
    rw [show 2 * j + 1 = j + j + 1 by omega, pow_succ, pow_add]
    ring
  calc
    (h * ((e⁻¹ : Rˣ) : R) ^ j) ^ 2 =
        h ^ 2 * (((e⁻¹ : Rˣ) : R) ^ j) ^ 2 := by ring
    _ = (e : R) * ((e : R) ^ j * ((e⁻¹ : Rˣ) : R) ^ j) ^ 2 := by
      rw [hh, hp]
      ring
    _ = (e : R) := by rw [hc]; ring

/-- Even root indices give an explicit square root of the original
unit image without any division or domain assumption. -/
theorem cubic_unit_even_root_readout (e U : R) (j : ℕ)
    (hpower : e ^ (2 * j) = U) : (e ^ j) ^ 2 = U := by
  rw [← pow_mul, Nat.mul_comm j 2]
  exact hpower

end Ring

#print axioms cubic_unit_real_gap
#print axioms cubic_unit_fourth_power_gap
#print axioms cubic_unit_root_index_bound
#print axioms cubic_unit_norm_root_index_bound
#print axioms cubic_unit_odd_root_transport
#print axioms cubic_unit_even_root_readout

end SemiprimeDiscussion
