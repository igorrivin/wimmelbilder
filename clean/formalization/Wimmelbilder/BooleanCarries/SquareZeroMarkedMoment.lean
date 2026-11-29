import Wimmelbilder.BooleanCarries.SquareZeroContraction

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-- A common square-zero mark retains exactly the sum of its local labels. -/
theorem square_zero_marked_product
    {I K : Type*} [DecidableEq I] [CommRing K]
    (s : Finset I) (epsilon : K) (d : I → K) (he : epsilon ^ 2 = 0) :
    (∏ i ∈ s, (1 + epsilon * d i)) = 1 + epsilon * ∑ i ∈ s, d i := by
  have hz : ∀ i ∈ s, ∀ j ∈ s, i ≠ j →
      (epsilon * d i) * (epsilon * d j) = 0 := by
    intro i hi j hj hij
    calc
      _ = epsilon ^ 2 * (d i * d j) := by ring
      _ = 0 := by rw [he, zero_mul]
  simpa only [Finset.prod_const_one, mul_one, ← Finset.mul_sum] using
    square_zero_product_expansion s (fun _ => (1 : K))
      (fun i => epsilon * d i) hz

/-- All marks may depend on the same complete assignment. The contraction
retains its original mass and its weighted first marked moment. -/
theorem square_zero_marked_weighted_contraction
    {I Assignment K : Type*} [DecidableEq I] [CommRing K]
    (s : Finset I) (assignments : Finset Assignment)
    (epsilon : K) (w : Assignment → K) (d : I → Assignment → K)
    (he : epsilon ^ 2 = 0) :
    (∑ omega ∈ assignments, w omega * ∏ i ∈ s, (1 + epsilon * d i omega)) =
      (∑ omega ∈ assignments, w omega) +
        epsilon * ∑ omega ∈ assignments, w omega * ∑ i ∈ s, d i omega := by
  calc
    _ = ∑ omega ∈ assignments,
        (w omega + epsilon * (w omega * ∑ i ∈ s, d i omega)) := by
      apply Finset.sum_congr rfl
      intro omega homega
      rw [square_zero_marked_product s epsilon (fun i => d i omega) he]
      ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum]

/-- Marking the actual local factors gives the same global first moment;
there is no division by a local entry or by the base contraction. -/
theorem square_zero_marked_local_contraction
    {I Assignment K : Type*} [DecidableEq I] [CommRing K]
    (s : Finset I) (assignments : Finset Assignment)
    (epsilon : K) (a d : I → Assignment → K) (he : epsilon ^ 2 = 0) :
    (∑ omega ∈ assignments, ∏ i ∈ s, (a i omega * (1 + epsilon * d i omega))) =
      (∑ omega ∈ assignments, ∏ i ∈ s, a i omega) +
        epsilon * ∑ omega ∈ assignments,
          (∏ i ∈ s, a i omega) * ∑ i ∈ s, d i omega := by
  simp only [Finset.prod_mul_distrib]
  exact square_zero_marked_weighted_contraction s assignments epsilon
    (fun omega => ∏ i ∈ s, a i omega) d he

/-- Concrete square-zero corrections in the actual ring modulo R squared.
The algebraic statement also includes R = 0. -/
theorem zmod_square_mark_product_zero (R : ℕ) (b c : ZMod (R ^ 2)) :
    ((R : ZMod (R ^ 2)) * b) * ((R : ZMod (R ^ 2)) * c) = 0 := by
  have hz : (R : ZMod (R ^ 2)) ^ 2 = 0 := by
    calc
      _ = ((R ^ 2 : ℕ) : ZMod (R ^ 2)) := (Nat.cast_pow R 2).symm
      _ = 0 := ZMod.natCast_self (R ^ 2)
  calc
    _ = (R : ZMod (R ^ 2)) ^ 2 * (b * c) := by ring
    _ = 0 := by rw [hz, zero_mul]

/-- The marked local contraction specialized to the public numerical
modulus R squared, without a supplied nilpotence premise. -/
theorem zmod_square_marked_contraction
    {I Assignment : Type*} [DecidableEq I]
    (R : ℕ) (s : Finset I) (assignments : Finset Assignment)
    (a d : I → Assignment → ZMod (R ^ 2)) :
    (∑ omega ∈ assignments, ∏ i ∈ s,
        (a i omega * (1 + (R : ZMod (R ^ 2)) * d i omega))) =
      (∑ omega ∈ assignments, ∏ i ∈ s, a i omega) +
        (R : ZMod (R ^ 2)) * ∑ omega ∈ assignments,
          (∏ i ∈ s, a i omega) * ∑ i ∈ s, d i omega := by
  apply square_zero_marked_local_contraction
  simpa only [mul_one, pow_two] using zmod_square_mark_product_zero R 1 1

/-- The low digit does not affect the quotient digit. -/
theorem marked_nat_digit {R c m : ℕ} (hR : 0 < R) (hc : c < R) :
    (c + R * m) / R = m := by
  rw [Nat.add_mul_div_left c m hR, Nat.div_eq_of_lt hc, zero_add]

/-- Both digits being below the base prevents wraparound modulo R squared. -/
theorem marked_nat_no_wrap {R c m : ℕ} (hc : c < R) (hm : m < R) :
    (c + R * m) % (R ^ 2) = c + R * m := by
  apply Nat.mod_eq_of_lt
  calc
    c + R * m < R + R * m := Nat.add_lt_add_right hc _
    _ = R * (m + 1) := by ring
    _ ≤ R * R := Nat.mul_le_mul_left R (Nat.succ_le_of_lt hm)
    _ = R ^ 2 := by rw [pow_two]

/-- Reading the canonical representative of the actual marked residue
recovers the high digit, rather than assuming a lifted integer answer. -/
theorem marked_zmod_digit {R c m : ℕ}
    (hR : 0 < R) (hc : c < R) (hm : m < R) :
    ((c : ZMod (R ^ 2)) + (R : ZMod (R ^ 2)) * (m : ZMod (R ^ 2))).val / R = m := by
  rw [← Nat.cast_mul, ← Nat.cast_add, ZMod.val_natCast,
    marked_nat_no_wrap hc hm]
  exact marked_nat_digit hR hc

#print axioms square_zero_marked_product
#print axioms square_zero_marked_weighted_contraction
#print axioms square_zero_marked_local_contraction
#print axioms zmod_square_mark_product_zero
#print axioms zmod_square_marked_contraction
#print axioms marked_nat_digit
#print axioms marked_nat_no_wrap
#print axioms marked_zmod_digit

end SemiprimeDiscussion
