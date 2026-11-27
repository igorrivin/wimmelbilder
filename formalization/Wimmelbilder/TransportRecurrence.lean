import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Group.Basic

namespace SemiprimeDiscussion

/-- The canonical unit transport weight for the coefficient indexed by `k`. -/
def transport_scale {G : Type*} [CommGroup G]
    (u v : G) (N r s k : ℕ) : G :=
  u ^ (k / r) * v ^ ((N - k) / s)

theorem transport_scale_zero {G : Type*} [CommGroup G]
    (u v : G) (N r s : ℕ) :
    transport_scale u v N r s 0 = v ^ (N / s) := by
  simp [transport_scale]

/-- Increasing a natural numerator changes the quotient at precisely its
    positive multiples of the denominator. -/
theorem transport_power_increment {G : Type*} [CommGroup G]
    (u : G) (a r : ℕ) :
    u ^ ((a + 1) / r) =
      u ^ (a / r) * (if r ∣ a + 1 then u else 1) := by
  rw [Nat.succ_div, pow_add]
  by_cases h : r ∣ a + 1 <;> simp [h]

/-- Decreasing a positive natural numerator removes one group factor exactly
    when that numerator was divisible by the denominator. -/
theorem transport_power_decrement {G : Type*} [CommGroup G]
    (v : G) (a s : ℕ) (ha : 0 < a) :
    v ^ ((a - 1) / s) =
      v ^ (a / s) * (if s ∣ a then v⁻¹ else 1) := by
  have ha' : a - 1 + 1 = a := by omega
  have hinc := transport_power_increment v (a - 1) s
  rw [ha'] at hinc
  by_cases h : s ∣ a
  · simp only [ite_eq_left h] at hinc ⊢
    rw [hinc]
    simp [mul_assoc]
  · simp only [ite_eq_right h, mul_one] at hinc ⊢
    exact hinc.symm

/-- One-step canonical transport.  The two possible boundary factors replace
    repeated exponentiation.  Natural subtraction is valid because `k < N`. -/
theorem transport_scale_succ {G : Type*} [CommGroup G]
    (u v : G) (N r s k : ℕ) (_hr : 0 < r) (_hs : 0 < s) (hk : k < N) :
    transport_scale u v N r s (k + 1) =
      transport_scale u v N r s k *
        (if r ∣ k + 1 then u else 1) *
        (if s ∣ N - k then v⁻¹ else 1) := by
  have hpos : 0 < N - k := by omega
  have hsub : N - (k + 1) = N - k - 1 := by omega
  simp only [transport_scale]
  rw [transport_power_increment, hsub, transport_power_decrement v (N - k) s hpos]
  simp only [mul_assoc, mul_left_comm, mul_comm]

#print axioms transport_scale_succ

end SemiprimeDiscussion
