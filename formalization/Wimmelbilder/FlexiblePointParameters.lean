import Wimmelbilder.PlantedPointParameters

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact integer bounds for the degree-flexible one-point source.
No expected-work, smooth-number supply or source-composition assertion is
formalized here. The supplied dyadic lower bound is the elementary consequence
of the ordinary definition of the bit length of the actual shell endpoint. -/

/-- The literal adaptive cutoff is below the rational cutoff, and its
prescribed power is below the actual endpoint. Neither desired inequality
is an input assumption. -/
theorem flexible_point_adaptive_shell (X k h eB : ℕ)
    (hlower : 2 ^ (k - 1) ≤ X) :
    2 ^ min eB ((k - 1) / h) ≤ 2 ^ eB ∧
      (2 ^ min eB ((k - 1) / h)) ^ h ≤ X := by
  constructor
  · exact Nat.pow_le_pow_right (by decide) (Nat.min_le_left _ _)
  · have hexp : min eB ((k - 1) / h) * h ≤ k - 1 :=
      (Nat.mul_le_mul_right h (Nat.min_le_right _ _)).trans
        (Nat.div_mul_le_self (k - 1) h)
    rw [← pow_mul]
    exact (Nat.pow_le_pow_right (by decide) hexp).trans hlower

/-- Two acquired integer exponent bounds prove the lower smoothness guard
for the actual minimum cutoff. In particular there is no assumed bound on
the selected minimum or its power. -/
theorem flexible_point_shell_lower (k h eB j : ℕ)
    (hh : 0 < h) (hpow : k ^ 4 ≤ 2 ^ j)
    (hbase : j ≤ eB) (hendpoint : j * h ≤ k - 1) :
    k ^ 4 ≤ 2 ^ min eB ((k - 1) / h) := by
  have hdiv : j ≤ (k - 1) / h :=
    (Nat.le_div_iff_mul_le hh).2 hendpoint
  exact hpow.trans (Nat.pow_le_pow_right (by decide) (Nat.le_min.mpr ⟨hbase, hdiv⟩))

/-- The actual degree-dependent floor yields a uniform bound for both
rational factor operands. Positivity and d ≤ n are finite program guards;
the coordinate-size and probability arguments remain ordinary. -/
theorem flexible_point_operand_bound (n d : ℕ)
    (hd : 0 < d) (hdn : d ≤ n) :
    6 * ((n - 5) / (9008 * d) - 1) ≤ n / d ∧
      3 + n / d + 6 * ((n - 5) / (9008 * d) - 1) ≤ 8 * (n / d) := by
  let e := (n - 5) / (9008 * d) - 1
  have hfloor : e * (9008 * d) ≤ n := by
    calc
      e * (9008 * d) ≤ ((n - 5) / (9008 * d)) * (9008 * d) :=
        Nat.mul_le_mul_right _ (Nat.sub_le _ _)
      _ ≤ n - 5 := Nat.div_mul_le_self _ _
      _ ≤ n := Nat.sub_le _ _
  have hsmall : (6 * e) * d ≤ n := by
    calc
      (6 * e) * d ≤ (9008 * e) * d := by
        exact Nat.mul_le_mul_right d (Nat.mul_le_mul_right e (by decide))
      _ = e * (9008 * d) := by ring
      _ ≤ n := hfloor
  have he : 6 * e ≤ n / d := (Nat.le_div_iff_mul_le hd).2 hsmall
  have hq : 1 ≤ n / d := (Nat.le_div_iff_mul_le hd).2 (by simpa using hdn)
  change 6 * e ≤ n / d ∧ 3 + n / d + 6 * e ≤ 8 * (n / d)
  exact ⟨he, by omega⟩

#print axioms flexible_point_adaptive_shell
#print axioms flexible_point_shell_lower
#print axioms flexible_point_operand_bound

end SemiprimeDiscussion
