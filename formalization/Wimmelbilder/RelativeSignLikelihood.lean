import Wimmelbilder.RelativeSignMass

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite extraction under a likelihood cap relative to an actual
baseline label law. The label set may be large: the bound uses the
normalized baseline weights, rather than its cardinality. A source
algorithm must separately prove the displayed joint-weight cap. -/

/-- Baseline normalization and the actual surjective label maps derive
the dimension inequality. No nonempty-label or fiber-size premise is
needed. -/
theorem relative_sign_likelihood_dimension {k u : ℕ} {A : Type*} [Fintype A]
    (pi : A → ℚ) (hpi : ∀ a, 0 ≤ pi a) (hpi_total : ∑ a, pi a = 1)
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : ∀ a, Function.Surjective (L a)) :
    u ≤ k := by
  classical
  have hpositive : (0 : ℚ) < ∑ a, pi a := by
    rw [hpi_total]
    norm_num
  obtain ⟨a, _ha, _hpositive⟩ :=
    (Finset.sum_pos_iff_of_nonneg (fun a _ha => hpi a)).mp hpositive
  exact (relative_sign_fiber_card (L a) (hL a) 0).1

/-- A joint likelihood cap K times the baseline/uniform-sign law
bounds the total failure mass by K/2^u. The binary fibers are derived
from surjectivity; neither their cardinalities nor a label count are
assumptions. Total joint mass need not equal one. -/
theorem relative_sign_likelihood_failure_bound
    {k u : ℕ} {A : Type*} [Fintype A]
    (pi : A → ℚ) (hpi : ∀ a, 0 ≤ pi a) (hpi_total : ∑ a, pi a = 1)
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : ∀ a, Function.Surjective (L a))
    (t : A → RelativeSigns u) (w : A → RelativeSigns k → ℚ) (K : ℚ)
    (hw : ∀ a x, 0 ≤ w a x)
    (hcap : ∀ a x, w a x ≤ K * pi a / (2 : ℚ) ^ k) :
    0 ≤ ∑ a, relativeFailureMass (L a) (t a) (w a) ∧
      (∑ a, relativeFailureMass (L a) (t a) (w a)) ≤ K / (2 : ℚ) ^ u := by
  classical
  have huk := relative_sign_likelihood_dimension pi hpi hpi_total L hL
  have hpower : (2 : ℚ) ^ k = (2 : ℚ) ^ u * (2 : ℚ) ^ (k - u) := by
    rw [← pow_add, Nat.add_sub_of_le huk]
  have hcancel (a : A) :
      (2 : ℚ) ^ (k - u) * (K * pi a / (2 : ℚ) ^ k) =
        (K / (2 : ℚ) ^ u) * pi a := by
    rw [hpower]
    calc
      _ = ((2 : ℚ) ^ (k - u) / (2 : ℚ) ^ (k - u)) *
          ((K / (2 : ℚ) ^ u) * pi a) := by
        simp only [div_eq_mul_inv, mul_inv_rev]
        ac_rfl
      _ = _ := by rw [div_self (by positivity : (2 : ℚ) ^ (k - u) ≠ 0), one_mul]
  have hlabel (a : A) :
      0 ≤ relativeFailureMass (L a) (t a) (w a) ∧
        relativeFailureMass (L a) (t a) (w a) ≤ (K / (2 : ℚ) ^ u) * pi a := by
    have hbound := relative_sign_failure_mass_bound (L a) (hL a) (t a)
      (w a) (K * pi a / (2 : ℚ) ^ k) (hw a) (hcap a)
    exact ⟨hbound.1, hbound.2.trans_eq (hcancel a)⟩
  constructor
  · exact Finset.sum_nonneg (fun a _ha => (hlabel a).1)
  · calc
      (∑ a, relativeFailureMass (L a) (t a) (w a)) ≤
          ∑ a, (K / (2 : ℚ) ^ u) * pi a :=
        Finset.sum_le_sum (fun a _ha => (hlabel a).2)
      _ = (K / (2 : ℚ) ^ u) * ∑ a, pi a := by
        have hdist (S : Finset A) :
            (∑ a ∈ S, (K / (2 : ℚ) ^ u) * pi a) =
              (K / (2 : ℚ) ^ u) * ∑ a ∈ S, pi a := by
          induction S using Finset.induction_on with
          | empty => simp
          | @insert a S ha ih =>
              rw [Finset.sum_insert ha, Finset.sum_insert ha, ih, mul_add]
        exact hdist Finset.univ
      _ = K / (2 : ℚ) ^ u := by rw [hpi_total, mul_one]

/-- Literal success/failure partition for arbitrary joint weights.
This statement has no normalization or positivity hypothesis. -/
theorem relative_sign_likelihood_partition
    {k u : ℕ} {A : Type*} [Fintype A]
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (t : A → RelativeSigns u) (w : A → RelativeSigns k → ℚ) :
    (∑ a, relativeFailureMass (L a) (t a) (w a)) +
        (∑ a, relativeSuccessMass (L a) (t a) (w a)) =
      ∑ a, ∑ x, w a x := by
  classical
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro a _ha
  unfold relativeFailureMass relativeSuccessMass
  exact Finset.sum_filter_add_sum_filter_not _ _ _

/-- The extraction contribution is at least the actual admitted joint
mass minus the likelihood loss; no normalization of the admitted source
or independence between admission and labels is assumed. -/
theorem relative_sign_likelihood_success_bound
    {k u : ℕ} {A : Type*} [Fintype A]
    (pi : A → ℚ) (hpi : ∀ a, 0 ≤ pi a) (hpi_total : ∑ a, pi a = 1)
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : ∀ a, Function.Surjective (L a))
    (t : A → RelativeSigns u) (w : A → RelativeSigns k → ℚ) (K : ℚ)
    (hw : ∀ a x, 0 ≤ w a x)
    (hcap : ∀ a x, w a x ≤ K * pi a / (2 : ℚ) ^ k) :
    (∑ a, ∑ x, w a x) - K / (2 : ℚ) ^ u ≤
      ∑ a, relativeSuccessMass (L a) (t a) (w a) := by
  have hfail := (relative_sign_likelihood_failure_bound pi hpi hpi_total
    L hL t w K hw hcap).2
  have hpartition := relative_sign_likelihood_partition L t w
  linarith

/-- A lower bound on admission can be transferred without separately
conditioning the private signs on the chosen public label. -/
theorem relative_sign_likelihood_admission_bound
    {k u : ℕ} {A : Type*} [Fintype A]
    (pi : A → ℚ) (hpi : ∀ a, 0 ≤ pi a) (hpi_total : ∑ a, pi a = 1)
    (L : A → RelativeSigns k →ₗ[ZMod 2] RelativeSigns u)
    (hL : ∀ a, Function.Surjective (L a))
    (t : A → RelativeSigns u) (w : A → RelativeSigns k → ℚ) (K q : ℚ)
    (hw : ∀ a x, 0 ≤ w a x)
    (hcap : ∀ a x, w a x ≤ K * pi a / (2 : ℚ) ^ k)
    (hadmission : q ≤ ∑ a, ∑ x, w a x) :
    q - K / (2 : ℚ) ^ u ≤
      ∑ a, relativeSuccessMass (L a) (t a) (w a) := by
  have hsuccess := relative_sign_likelihood_success_bound pi hpi hpi_total
    L hL t w K hw hcap
  linarith

#print axioms relative_sign_likelihood_dimension
#print axioms relative_sign_likelihood_failure_bound
#print axioms relative_sign_likelihood_partition
#print axioms relative_sign_likelihood_success_bound
#print axioms relative_sign_likelihood_admission_bound

end SemiprimeDiscussion
