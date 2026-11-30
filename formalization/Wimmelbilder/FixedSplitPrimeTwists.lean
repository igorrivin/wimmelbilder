import Mathlib.Data.Int.GCD
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite arithmetic for two explicit twists with a fixed split prime
three. The final theorem is a direct parity obstruction to a primitive
integer norm point; no ideal-class statement or sampling law is assumed. -/

def fixedSplitPrimeTwist0 (n : ℕ) : ℕ := (5 * n) % 12

def fixedSplitPrimeTwist1 (n : ℕ) : ℕ := fixedSplitPrimeTwist0 n + 12

/-- Coprimality with six derives both actual twist choices, their
primality except for the allowed value one, and the two product residues. -/
theorem fixed_split_prime_twist_pair (n : ℕ) (hcop : Nat.gcd n 6 = 1) :
    (fixedSplitPrimeTwist0 n = 1 ∨ fixedSplitPrimeTwist0 n = 5 ∨
      fixedSplitPrimeTwist0 n = 7 ∨ fixedSplitPrimeTwist0 n = 11) ∧
    (fixedSplitPrimeTwist1 n = 13 ∨ fixedSplitPrimeTwist1 n = 17 ∨
      fixedSplitPrimeTwist1 n = 19 ∨ fixedSplitPrimeTwist1 n = 23) ∧
    (fixedSplitPrimeTwist0 n * n) % 12 = 5 ∧
    (fixedSplitPrimeTwist1 n * n) % 12 = 5 ∧
    (fixedSplitPrimeTwist0 n = 1 ∨ Nat.Prime (fixedSplitPrimeTwist0 n)) ∧
    Nat.Prime (fixedSplitPrimeTwist1 n) ∧
    0 < fixedSplitPrimeTwist0 n ∧ fixedSplitPrimeTwist1 n ≤ 23 := by
  have htwo : ¬ 2 ∣ n := by
    intro hn
    have hh := Nat.dvd_gcd hn (by decide : 2 ∣ 6)
    rw [hcop] at hh
    norm_num at hh
  have hthree : ¬ 3 ∣ n := by
    intro hn
    have hh := Nat.dvd_gcd hn (by decide : 3 ∣ 6)
    rw [hcop] at hh
    norm_num at hh
  have htwo' : n % 2 ≠ 0 := fun hh => htwo (Nat.dvd_of_mod_eq_zero hh)
  have hthree' : n % 3 ≠ 0 := fun hh => hthree (Nat.dvd_of_mod_eq_zero hh)
  have hn : n % 12 = 1 ∨ n % 12 = 5 ∨ n % 12 = 7 ∨ n % 12 = 11 := by omega
  rcases hn with hn | hn | hn | hn <;>
    norm_num [fixedSplitPrimeTwist0, fixedSplitPrimeTwist1, Nat.mul_mod, hn] <;> decide

/-- The literal coefficients `(3,2,c)` have the required discriminant. -/
theorem fixed_split_prime_form_discriminant (M c : ℤ) (hc : M + 1 = 3 * c) :
    2 ^ 2 - 4 * 3 * c = -4 * M := by linarith

/-- If `M` is one modulo four, every integer solution of this norm
equation has all three coordinates even. A primitive nonzero solution
is therefore impossible. -/
theorem fixed_split_prime_norm_even (M x y z : ℤ) (hM : M % 4 = 1)
    (hpoint : x ^ 2 + M * y ^ 2 = 3 * z ^ 2) :
    2 ∣ x ∧ 2 ∣ y ∧ 2 ∣ z := by
  have heq := congrArg (fun w : ℤ => w % 4) hpoint
  have hx : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  have hy : y % 4 = 0 ∨ y % 4 = 1 ∨ y % 4 = 2 ∨ y % 4 = 3 := by omega
  have hz : z % 4 = 0 ∨ z % 4 = 1 ∨ z % 4 = 2 ∨ z % 4 = 3 := by omega
  have hpar : x % 2 = 0 ∧ y % 2 = 0 ∧ z % 2 = 0 := by
    rcases hx with hx | hx | hx | hx <;>
      rcases hy with hy | hy | hy | hy <;>
      rcases hz with hz | hz | hz | hz <;>
      norm_num [pow_two, Int.add_emod, Int.mul_emod, hM, hx, hy, hz] at heq <;> omega
  exact ⟨Int.dvd_of_emod_eq_zero hpar.1,
    Int.dvd_of_emod_eq_zero hpar.2.1, Int.dvd_of_emod_eq_zero hpar.2.2⟩

#print axioms fixed_split_prime_twist_pair
#print axioms fixed_split_prime_form_discriminant
#print axioms fixed_split_prime_norm_even

end SemiprimeDiscussion
