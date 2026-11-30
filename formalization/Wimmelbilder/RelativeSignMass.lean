import Wimmelbilder.AffineFiberParity
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual binary affine fibers and their mass under pointwise bounded
weights. Probability/source construction and the interpretation of a linear
constraint as a factorization failure event remain separate obligations. -/

private noncomputable def relativeTotalKernelEquiv
    {V W : Type*} [AddCommGroup V] [AddCommGroup W]
    (f : V →+ W) (hf : Function.Surjective f) : V ≃ W × f.ker where
  toFun x := ⟨f x, ⟨x - Classical.choose (hf (f x)), by
    change f (x - Classical.choose (hf (f x))) = 0
    rw [map_sub, Classical.choose_spec (hf (f x)), sub_self]⟩⟩
  invFun y := Classical.choose (hf y.1) + y.2.1
  left_inv x := by simp
  right_inv y := by
    obtain ⟨w, z⟩ := y
    have hz : f z.1 = 0 := z.2
    have hs : f (Classical.choose (hf w)) = w := Classical.choose_spec (hf w)
    apply Prod.ext
    · simp [map_add, hs, hz]
    · apply Subtype.ext
      simp [map_add, hs, hz]

abbrev RelativeSigns (k : ℕ) := Fin k → ZMod 2

/-- Literal mass of the specified affine equality. -/
noncomputable def relativeFailureMass {k u : ℕ}
    (L : RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (t : RelativeSigns u) (mu : RelativeSigns k → ℚ) : ℚ :=
  ∑ x ∈ Finset.univ.filter (fun x => L x = t), mu x

/-- Literal mass of the complementary event. -/
noncomputable def relativeSuccessMass {k u : ℕ}
    (L : RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (t : RelativeSigns u) (mu : RelativeSigns k → ℚ) : ℚ :=
  ∑ x ∈ Finset.univ.filter (fun x => L x ≠ t), mu x

/-- Surjectivity derives both the dimension inequality and the exact fiber
size; neither a cardinality nor a uniform-fiber premise is supplied. -/
theorem relative_sign_fiber_card {k u : ℕ}
    (L : RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : Function.Surjective L) (t : RelativeSigns u) :
    u ≤ k ∧
      (Finset.univ.filter (fun x : RelativeSigns k => L x = t)).card =
        2 ^ (k - u) := by
  classical
  have hsize : 2 ^ u ≤ 2 ^ k := by
    simpa [RelativeSigns] using Fintype.card_le_of_surjective L hL
  have huk : u ≤ k := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hsize
  have htotal : 2 ^ k = 2 ^ u * Fintype.card L.toAddMonoidHom.ker := by
    simpa [RelativeSigns] using
      Fintype.card_congr (relativeTotalKernelEquiv L.toAddMonoidHom hL)
  obtain ⟨x₀, hx₀⟩ := hL t
  have hfiber :
      (Finset.univ.filter (fun x : RelativeSigns k => L x = t)).card =
        Fintype.card L.toAddMonoidHom.ker := by
    simpa [affineSolutionFiber, Fintype.card_subtype] using
      Fintype.card_congr
        (affineFiberKernelEquiv L.toAddMonoidHom 0 t x₀ (by simpa using hx₀))
  have hpow : 2 ^ k = 2 ^ u * 2 ^ (k - u) := by
    rw [← pow_add, Nat.add_sub_of_le huk]
  have hker : Fintype.card L.toAddMonoidHom.ker = 2 ^ (k - u) := by
    exact Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 2 ^ u)
      (htotal.symm.trans hpow)
  exact ⟨huk, hfiber.trans hker⟩

/-- Unnormalized nonnegative weights suffice for the failure bound. -/
theorem relative_sign_failure_mass_bound {k u : ℕ}
    (L : RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : Function.Surjective L) (t : RelativeSigns u)
    (mu : RelativeSigns k → ℚ) (cap : ℚ)
    (hmu : ∀ x, 0 ≤ mu x) (hcap : ∀ x, mu x ≤ cap) :
    0 ≤ relativeFailureMass L t mu ∧
      relativeFailureMass L t mu ≤ (2 : ℚ) ^ (k - u) * cap := by
  classical
  constructor
  · exact Finset.sum_nonneg (fun x _ => hmu x)
  · unfold relativeFailureMass
    calc
      (∑ x ∈ Finset.univ.filter (fun x => L x = t), mu x) ≤
          ∑ _x ∈ Finset.univ.filter (fun x => L x = t), cap :=
        Finset.sum_le_sum (fun x _ => hcap x)
      _ = (2 : ℚ) ^ (k - u) * cap := by
        rw [Finset.sum_const, nsmul_eq_mul, (relative_sign_fiber_card L hL t).2]
        simp

/-- A cap with at most `c` bits of loss still gives success mass at least
one half when the actual surjective constraint has at least `c+1` rows. -/
theorem relative_sign_success_half {k u c : ℕ}
    (L : RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : Function.Surjective L) (t : RelativeSigns u)
    (mu : RelativeSigns k → ℚ) (cap : ℚ)
    (hmu : ∀ x, 0 ≤ mu x) (htotal : ∑ x, mu x = 1)
    (hcap : ∀ x, mu x ≤ cap)
    (hsmall : cap ≤ 1 / (2 : ℚ) ^ (k - c)) (hcu : c + 1 ≤ u) :
    (1 / 2 : ℚ) ≤ relativeSuccessMass L t mu := by
  classical
  have huk := (relative_sign_fiber_card L hL t).1
  have hexp : k - u + 1 ≤ k - c := by omega
  have hpow : 2 * (2 : ℚ) ^ (k - u) ≤ (2 : ℚ) ^ (k - c) := by
    have h := pow_le_pow_right₀ (by norm_num : (1 : ℚ) ≤ 2) hexp
    simpa [pow_succ, mul_comm] using h
  have hden : (0 : ℚ) < 2 ^ (k - c) := by positivity
  have hfrac : (2 : ℚ) ^ (k - u) / (2 : ℚ) ^ (k - c) ≤ 1 / 2 := by
    apply (div_le_iff₀ hden).mpr
    linarith
  have hfail := (relative_sign_failure_mass_bound L hL t mu cap hmu hcap).2
  have hhalf : relativeFailureMass L t mu ≤ 1 / 2 := by
    calc
      relativeFailureMass L t mu ≤ (2 : ℚ) ^ (k - u) * cap := hfail
      _ ≤ (2 : ℚ) ^ (k - u) * (1 / (2 : ℚ) ^ (k - c)) :=
        mul_le_mul_of_nonneg_left hsmall (by positivity)
      _ ≤ 1 / 2 := by simpa [div_eq_mul_inv] using hfrac
  have hpartition : relativeFailureMass L t mu + relativeSuccessMass L t mu = 1 := by
    unfold relativeFailureMass relativeSuccessMass
    rw [Finset.sum_filter_add_sum_filter_not, htotal]
  linarith

/-- Disclosure labels use their joint weights, without a separate
conditional point-mass assumption or normalization for each label. -/
theorem relative_sign_disclosed_failure_bound {k u : ℕ} {A : Type*}
    (S : Finset A)
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (t : A → RelativeSigns u) (w : A → RelativeSigns k → ℚ) (cap : ℚ)
    (hL : ∀ a ∈ S, Function.Surjective (L a))
    (hw : ∀ a ∈ S, ∀ x, 0 ≤ w a x)
    (hcap : ∀ a ∈ S, ∀ x, w a x ≤ cap) :
    0 ≤ ∑ a ∈ S, relativeFailureMass (L a) (t a) (w a) ∧
      (∑ a ∈ S, relativeFailureMass (L a) (t a) (w a)) ≤
        (S.card : ℚ) * (2 : ℚ) ^ (k - u) * cap := by
  constructor
  · exact Finset.sum_nonneg (fun a ha =>
      (relative_sign_failure_mass_bound (L a) (hL a ha) (t a) (w a) cap
        (hw a ha) (hcap a ha)).1)
  · calc
      (∑ a ∈ S, relativeFailureMass (L a) (t a) (w a)) ≤
          ∑ _a ∈ S, (2 : ℚ) ^ (k - u) * cap :=
        Finset.sum_le_sum (fun a ha =>
          (relative_sign_failure_mass_bound (L a) (hL a ha) (t a) (w a) cap
            (hw a ha) (hcap a ha)).2)
      _ = (S.card : ℚ) * (2 : ℚ) ^ (k - u) * cap := by
        rw [Finset.sum_const, nsmul_eq_mul, mul_assoc]

#print axioms relative_sign_fiber_card
#print axioms relative_sign_failure_mass_bound
#print axioms relative_sign_success_half
#print axioms relative_sign_disclosed_failure_bound

end SemiprimeDiscussion
