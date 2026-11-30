import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.LinearCombination

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An integer carry construction for a prescribed homogeneous value.
The coefficient list is ordered from the highest power of the first
coordinate to the final constant coefficient.  Height and bit-cost
bounds remain ordinary proofs. -/

/-- The literal residue digit acquires an exact integer carry and lies
in the nonnegative residue interval.  No divisibility is assumed. -/
theorem homogeneous_carry_step (a b u v t : ℤ) (k : ℕ)
    (hb : 0 < b) (hbez : u * a + v * b = 1) :
    let c := (t * u ^ k) % b
    let q := (t - c * a ^ k) / b
    0 ≤ c ∧ c < b ∧ t = c * a ^ k + b * q := by
  dsimp only
  refine ⟨Int.emod_nonneg _ (ne_of_gt hb), Int.emod_lt_of_pos _ hb, ?_⟩
  have hu : Int.ModEq b (u * a) 1 := by
    apply Int.modEq_iff_dvd.mpr
    refine ⟨v, ?_⟩
    linear_combination -hbez
  have hr : Int.ModEq b (((t * u ^ k) % b) * a ^ k) t := by
    calc
      ((t * u ^ k) % b) * a ^ k ≡ (t * u ^ k) * a ^ k [ZMOD b] :=
        (Int.mod_modEq (t * u ^ k) b).mul_right (a ^ k)
      _ ≡ t [ZMOD b] := by
        simpa only [mul_pow, one_pow, mul_one, mul_assoc] using
          (hu.pow k).mul_left t
  have hq := Int.mul_ediv_cancel_of_dvd hr.dvd
  linear_combination -hq

def homogeneousCarryCoefficients (a b u : ℤ) : ℕ → ℤ → List ℤ
  | 0, t => [t]
  | e + 1, t =>
      let c := (t * u ^ (e + 1)) % b
      c :: homogeneousCarryCoefficients a b u e ((t - c * a ^ (e + 1)) / b)

/-- For a list of length `e+1`, this is the literal homogeneous sum
`c₀ a^e + c₁ a^(e-1) b + ... + cₑ b^e`. -/
def homogeneousCarryValue (a b : ℤ) : List ℤ → ℤ
  | [] => 0
  | c :: cs => c * a ^ cs.length + b * homogeneousCarryValue a b cs

/-- Recursing the acquired integer carry produces exactly `e+1`
coefficients whose actual homogeneous evaluation is the given target. -/
theorem homogeneous_carry_coefficients (a b u v : ℤ)
    (hb : 0 < b) (hbez : u * a + v * b = 1) (e : ℕ) (t : ℤ) :
    (homogeneousCarryCoefficients a b u e t).length = e + 1 ∧
      homogeneousCarryValue a b (homogeneousCarryCoefficients a b u e t) = t := by
  induction e generalizing t with
  | zero => simp [homogeneousCarryCoefficients, homogeneousCarryValue]
  | succ e ih =>
      let c := (t * u ^ (e + 1)) % b
      let q := (t - c * a ^ (e + 1)) / b
      have hrec := ih q
      have hstep := (homogeneous_carry_step a b u v t (e + 1) hb hbez).2.2
      change (c :: homogeneousCarryCoefficients a b u e q).length = e + 1 + 1 ∧ _
      constructor
      · simp only [List.length_cons, hrec.1]
      · change c * a ^ (homogeneousCarryCoefficients a b u e q).length +
          b * homogeneousCarryValue a b (homogeneousCarryCoefficients a b u e q) = t
        rw [hrec.1, hrec.2]
        exact hstep.symm

#print axioms homogeneous_carry_step
#print axioms homogeneous_carry_coefficients

end SemiprimeDiscussion
