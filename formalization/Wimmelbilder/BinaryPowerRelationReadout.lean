import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

section Group
variable {G : Type*} [CommGroup G]

private theorem binary_odd_power_expansion (x : G) (j : ℕ) :
    x ^ (2 * j + 1) = x * (x ^ 2) ^ j := by
  rw [pow_succ, pow_mul, mul_comm]

private theorem binary_odd_root_square (w y : G) (j : ℕ)
    (hy : y ^ 2 = w ^ (2 * j + 1)) : (y / w ^ j) ^ 2 = w := by
  have hp : (w ^ j) ^ 2 = w ^ (2 * j) := by
    rw [← pow_mul, Nat.mul_comm j 2]
  rw [div_pow, hy, hp, pow_succ]
  exact mul_div_cancel_left _ _

/-- Removing the literal odd factor of an annihilating exponent gives
an actual power-of-two relation. No order or subgroup conclusion is assumed. -/
theorem binary_power_relation_reduction (w : G) (r j : ℕ)
    (hw : w ^ (2 ^ r * (2 * j + 1)) = 1) :
    (w ^ (2 * j + 1)) ^ (2 ^ r) = 1 := by
  rw [← pow_mul, Nat.mul_comm (2 * j + 1) (2 ^ r)]
  exact hw

/-- Odd powers carry the full square-root fiber bijectively. The inverse
uses the original public value w, not a selected root of it. -/
def binaryPowerOddSquareFiberEquiv (w : G) (j : ℕ) :
    {x : G // x ^ 2 = w} ≃ {y : G // y ^ 2 = w ^ (2 * j + 1)} where
  toFun x := ⟨x.val ^ (2 * j + 1), by
    calc
      (x.val ^ (2 * j + 1)) ^ 2 = (x.val ^ 2) ^ (2 * j + 1) := by
        simp only [← pow_mul, Nat.mul_comm]
      _ = w ^ (2 * j + 1) := by rw [x.property]⟩
  invFun y := ⟨y.val / w ^ j, binary_odd_root_square w y.val j y.property⟩
  left_inv x := by
    apply Subtype.ext
    change x.val ^ (2 * j + 1) / w ^ j = x.val
    rw [binary_odd_power_expansion, x.property]
    exact mul_div_cancel_right _ _
  right_inv y := by
    apply Subtype.ext
    change (y.val / w ^ j) ^ (2 * j + 1) = y.val
    rw [binary_odd_power_expansion, binary_odd_root_square w y.val j y.property]
    exact div_mul_cancel _ _

/-- The literal binary recovery algorithm. A right result is an actual
residual power encountered by this recursion, not a supplied obstruction. -/
def binaryPowerRecover [DecidableEq G] (τ : G) : ℕ → G → G → Sum ℕ G
  | 0, _g, x =>
      if x = 1 then Sum.inl 0
      else if x = τ then Sum.inl 1 else Sum.inr x
  | m + 1, g, x =>
      if x ^ (2 ^ (m + 1)) = 1 then
        match binaryPowerRecover τ m (g ^ 2) x with
        | Sum.inl d => Sum.inl (2 * d)
        | Sum.inr u => Sum.inr u
      else if x ^ (2 ^ (m + 1)) = τ then
        match binaryPowerRecover τ m (g ^ 2) (x / g) with
        | Sum.inl d => Sum.inl (2 * d + 1)
        | Sum.inr u => Sum.inr u
      else Sum.inr (x ^ (2 ^ (m + 1)))

/-- Complete correctness of the actual recursive computation: it returns
a bounded discrete logarithm or a genuinely new involution. -/
theorem binary_power_recover_correct [DecidableEq G] (τ : G)
    (m : ℕ) (g x : G)
    (hg : g ^ (2 ^ m) = τ) (hx : x ^ (2 ^ (m + 1)) = 1) :
    match binaryPowerRecover τ m g x with
    | Sum.inl d => d < 2 ^ (m + 1) ∧ x = g ^ d
    | Sum.inr u => u ^ 2 = 1 ∧ u ≠ 1 ∧ u ≠ τ := by
  induction m generalizing g x with
  | zero =>
      have hge : g = τ := by simpa using hg
      have hxe : x ^ 2 = 1 := by simpa using hx
      by_cases h1 : x = 1
      · simp only [binaryPowerRecover, ite_eq_left h1]
        exact ⟨by decide, by simp [h1]⟩
      · by_cases ht : x = τ
        · simp only [binaryPowerRecover, ite_eq_right h1, ite_eq_left ht]
          exact ⟨by decide, by simpa using ht.trans hge.symm⟩
        · simp only [binaryPowerRecover, ite_eq_right h1, ite_eq_right ht]
          exact ⟨hxe, h1, ht⟩
  | succ m ih =>
      have hg' : (g ^ 2) ^ (2 ^ m) = τ := by
        calc
          (g ^ 2) ^ (2 ^ m) = g ^ (2 ^ (m + 1)) := by
            rw [← pow_mul, pow_succ, Nat.mul_comm 2 (2 ^ m)]
          _ = τ := hg
      have htop : (x ^ (2 ^ (m + 1))) ^ 2 = 1 := by
        calc
          (x ^ (2 ^ (m + 1))) ^ 2 = x ^ (2 ^ (m + 1 + 1)) := by
            rw [← pow_mul]
            exact congrArg (fun e : ℕ => x ^ e) (pow_succ 2 (m + 1)).symm
          _ = 1 := hx
      by_cases h1 : x ^ (2 ^ (m + 1)) = 1
      · have hi := ih (g ^ 2) x hg' h1
        cases hr : binaryPowerRecover τ m (g ^ 2) x with
        | inl d =>
            simp only [hr] at hi
            simp only [binaryPowerRecover, ite_eq_left h1, hr]
            constructor
            · have hb := hi.1
              rw [pow_succ (2 : ℕ) (m + 1)]
              omega
            · calc
                x = (g ^ 2) ^ d := hi.2
                _ = g ^ (2 * d) := by rw [pow_mul]
        | inr u =>
            simp only [hr] at hi
            simpa only [binaryPowerRecover, ite_eq_left h1, hr] using hi
      · by_cases ht : x ^ (2 ^ (m + 1)) = τ
        · have hx' : (x / g) ^ (2 ^ (m + 1)) = 1 := by
            rw [div_pow, ht, hg, div_self']
          have hi := ih (g ^ 2) (x / g) hg' hx'
          cases hr : binaryPowerRecover τ m (g ^ 2) (x / g) with
          | inl d =>
              simp only [hr] at hi
              simp only [binaryPowerRecover, ite_eq_right h1, ite_eq_left ht, hr]
              constructor
              · have hb := hi.1
                rw [pow_succ (2 : ℕ) (m + 1)]
                omega
              · calc
                  x = (x / g) * g := (div_mul_cancel x g).symm
                  _ = (g ^ 2) ^ d * g := by rw [hi.2]
                  _ = g ^ (2 * d + 1) := by
                    rw [← pow_mul]
                    exact (pow_succ g (2 * d)).symm
          | inr u =>
              simp only [hr] at hi
              simpa only [binaryPowerRecover, ite_eq_right h1, ite_eq_left ht, hr] using hi
        · simp only [binaryPowerRecover, ite_eq_right h1, ite_eq_right ht]
          exact ⟨htop, h1, ht⟩

/-- The actual square-root equation raises the top-power marker by one
level, and derives the next annihilating power as well. -/
theorem binary_power_square_root_upgrade (τ x z : G) (a : ℕ)
    (hτ : τ ^ 2 = 1) (hz : z ^ 2 = x) (hx : x ^ (2 ^ a) = τ) :
    z ^ (2 ^ (a + 1)) = τ ∧ z ^ (2 ^ (a + 2)) = 1 := by
  have ht : z ^ (2 ^ (a + 1)) = τ := by
    calc
      z ^ (2 ^ (a + 1)) = (z ^ 2) ^ (2 ^ a) := by
        rw [← pow_mul, pow_succ, Nat.mul_comm 2 (2 ^ a)]
      _ = τ := by rw [hz, hx]
  refine ⟨ht, ?_⟩
  calc
    z ^ (2 ^ (a + 2)) = (z ^ (2 ^ (a + 1))) ^ 2 := by
      rw [← pow_mul, show a + 2 = (a + 1) + 1 by omega, pow_succ]
    _ = 1 := by rw [ht, hτ]

/-- An actual recovered logarithm in the square of the retained generator
gives a known square root and an actual involution for comparison. -/
theorem binary_power_known_root_comparison (g x z : G) (d : ℕ)
    (hx : x = (g ^ 2) ^ d) (hz : z ^ 2 = x) :
    (g ^ d) ^ 2 = x ∧ (z / g ^ d) ^ 2 = 1 := by
  have hr : (g ^ d) ^ 2 = x := by
    rw [hx]
    simp only [← pow_mul, Nat.mul_comm]
  exact ⟨hr, by rw [div_pow, hz, hr, div_self']⟩

end Group

#print axioms binary_power_relation_reduction
#print axioms binaryPowerOddSquareFiberEquiv
#print axioms binary_power_recover_correct
#print axioms binary_power_square_root_upgrade
#print axioms binary_power_known_root_comparison

end SemiprimeDiscussion
