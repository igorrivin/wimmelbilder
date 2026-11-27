import Mathlib.Algebra.Module.Basic

namespace SemiprimeDiscussion

/-! The nilpotent lifting step used when passing from a quotient modulo a
    nilpotent scalar to the original module. This does not assert any
    flatness criterion, finite-generation hypothesis, or algorithmic cost. -/

/-- Every power of a surjective scalar action remains surjective. No
    additive structure or commutativity of the scalar monoid is needed. -/
theorem surjective_smul_pow
    {K M : Type*} [Monoid K] [MulAction K M]
    (c : K) (onto : Function.Surjective (fun x : M => c • x))
    (e : ℕ) : Function.Surjective (fun x : M => c ^ e • x) := by
  induction e with
  | zero =>
      intro x
      exact ⟨x, by simp⟩
  | succ e ih =>
      intro x
      obtain ⟨y, hy⟩ := onto x
      obtain ⟨z, hz⟩ := ih y
      refine ⟨z, ?_⟩
      change c ^ (e + 1) • z = x
      change c • y = x at hy
      change c ^ e • z = y at hz
      rw [pow_succ', mul_smul, hz, hy]

/-- If a nilpotent scalar acts surjectively on a module, every module
    element is zero. In particular, `M = c M` and `c ^ e = 0` force `M = 0`.
    The exponent need not be positive: the degenerate `e = 0` case is valid. -/
theorem nilpotent_surjective_smul_eq_zero
    {K M : Type*} [Semiring K] [AddCommMonoid M] [Module K M]
    (c : K) (e : ℕ) (nilpotent : c ^ e = 0)
    (onto : Function.Surjective (fun x : M => c • x)) :
    ∀ x : M, x = 0 := by
  intro x
  obtain ⟨y, hy⟩ := surjective_smul_pow c onto e x
  calc
    x = c ^ e • y := hy.symm
    _ = 0 := by rw [nilpotent, zero_smul]

#print axioms surjective_smul_pow
#print axioms nilpotent_surjective_smul_eq_zero

end SemiprimeDiscussion
