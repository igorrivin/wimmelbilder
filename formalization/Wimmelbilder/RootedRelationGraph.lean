import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.NormNum

namespace SemiprimeDiscussion

/-- Join two unreduced root-path certificates across a verified graph edge.
No logarithms or cancellation of a common exponent are used. -/
theorem rooted_edge_power_equality {G : Type*} [Group G]
    (u x y : G) (A B C D a b : ℕ)
    (hx : u ^ A = x ^ B) (hy : u ^ C = y ^ D)
    (hedge : x ^ a = y ^ b) :
    u ^ (A * a * D) = u ^ (C * b * B) := by
  calc
    u ^ (A * a * D) = ((u ^ A) ^ a) ^ D := by simp only [pow_mul]
    _ = ((x ^ B) ^ a) ^ D := by rw [hx]
    _ = (x ^ a) ^ (B * D) := by
      simp only [← pow_mul]
      congr 1
      ac_rfl
    _ = (y ^ b) ^ (B * D) := by rw [hedge]
    _ = (y ^ D) ^ (b * B) := by
      simp only [← pow_mul]
      congr 1
      ac_rfl
    _ = (u ^ C) ^ (b * B) := by rw [← hy]
    _ = u ^ (C * b * B) := by simp only [← pow_mul, Nat.mul_assoc]

/-- A symmetric natural difference avoids choosing a sign in the compiler. -/
def rootedExponentGap (L R : ℕ) : ℕ := (L - R) + (R - L)

theorem rooted_gap_annihilates {G : Type*} [Group G]
    (u : G) (L R : ℕ) (heq : u ^ L = u ^ R) :
    u ^ rootedExponentGap L R = 1 := by
  rcases le_total L R with h | h
  · simp only [rootedExponentGap, Nat.sub_eq_zero_of_le h, zero_add]
    rw [pow_sub u h, ← heq, mul_inv_cancel]
  · simp only [rootedExponentGap, Nat.sub_eq_zero_of_le h, add_zero]
    rw [pow_sub u h, heq, mul_inv_cancel]

theorem rooted_gap_pos (L R : ℕ) (hne : L ≠ R) :
    0 < rootedExponentGap L R := by
  unfold rootedExponentGap
  omega

/-- A mismatched edge gives a positive relation for the original root. -/
theorem rooted_edge_certificate {G : Type*} [Group G]
    (u x y : G) (A B C D a b : ℕ)
    (hx : u ^ A = x ^ B) (hy : u ^ C = y ^ D)
    (hedge : x ^ a = y ^ b)
    (hne : A * a * D ≠ C * b * B) :
    0 < rootedExponentGap (A * a * D) (C * b * B) ∧
      u ^ rootedExponentGap (A * a * D) (C * b * B) = 1 := by
  exact ⟨rooted_gap_pos _ _ hne,
    rooted_gap_annihilates u _ _ (rooted_edge_power_equality u x y A B C D a b hx hy hedge)⟩

/-- Common powers cannot be cancelled in an arbitrary group. In a commutative
    group their discrepancy is instead a certified root of unity. -/
theorem cancellation_defect_annihilates {G : Type*} [CommGroup G]
    (u x : G) (g a b : ℕ) (hcert : u ^ (g * a) = x ^ (g * b)) :
    (u ^ a / x ^ b) ^ g = 1 := by
  rw [div_pow, ← pow_mul, ← pow_mul]
  rw [Nat.mul_comm a g, Nat.mul_comm b g, hcert]
  rw [div_eq_mul_inv, mul_inv_cancel]

/-- The gcd-normalized ratio is retained as a torsion witness, never silently
    replaced by one. This specializes the defect identity to stored path pairs. -/
theorem gcd_cancellation_defect {G : Type*} [CommGroup G]
    (u x : G) (A B : ℕ) (hcert : u ^ A = x ^ B) :
    (u ^ (A / Nat.gcd A B) / x ^ (B / Nat.gcd A B)) ^ Nat.gcd A B = 1 := by
  apply cancellation_defect_annihilates
  simpa only [Nat.mul_div_cancel' (Nat.gcd_dvd_left A B),
    Nat.mul_div_cancel' (Nat.gcd_dvd_right A B)] using hcert

#print axioms rooted_edge_power_equality
#print axioms rooted_gap_annihilates
#print axioms rooted_gap_pos
#print axioms rooted_edge_certificate
#print axioms cancellation_defect_annihilates
#print axioms gcd_cancellation_defect

end SemiprimeDiscussion
