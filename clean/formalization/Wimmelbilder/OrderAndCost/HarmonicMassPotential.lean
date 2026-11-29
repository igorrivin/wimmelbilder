import Wimmelbilder.OrderAndCost.ConditionalPotentialCost

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! An actual rational potential for positive integer candidate mass.
This finite sum is used in the analysis, not asserted to be acquired by an
algorithm. All finite history costs still require their explicit paid law. -/

def rationalMassHarmonic (M : ℕ) : ℚ :=
  ∑ i ∈ Finset.range M, 1 / ((i + 1 : ℕ) : ℚ)

def harmonicMassPotential (M : ℕ) : ℚ := rationalMassHarmonic M - 1

@[simp] theorem rational_mass_harmonic_zero : rationalMassHarmonic 0 = 0 := by
  simp [rationalMassHarmonic]

@[simp] theorem rational_mass_harmonic_one : rationalMassHarmonic 1 = 1 := by
  simp [rationalMassHarmonic]

/-- The exact tail of the finite harmonic sum. -/
theorem rational_mass_harmonic_add (m k : ℕ) :
    rationalMassHarmonic (m + k) = rationalMassHarmonic m +
      ∑ i ∈ Finset.range k, 1 / ((m + i + 1 : ℕ) : ℚ) := by
  simp only [rationalMassHarmonic, Finset.sum_range_add]

/-- Harmonic mass is nondecreasing on actual natural masses. -/
theorem rational_mass_harmonic_mono {m M : ℕ} (hm : m ≤ M) :
    rationalMassHarmonic m ≤ rationalMassHarmonic M := by
  have ht := rational_mass_harmonic_add m (M - m)
  rw [Nat.add_sub_of_le hm] at ht
  have hn : 0 ≤ ∑ i ∈ Finset.range (M - m), 1 / ((m + i + 1 : ℕ) : ℚ) :=
    Finset.sum_nonneg fun i _ => div_nonneg (by norm_num) (Nat.cast_nonneg _)
  linarith

/-- Each removed integer contributes at least 1/M. This includes the final
step to mass one and does not round a logarithm or a threshold potential. -/
theorem harmonic_mass_drop_dominates_fraction {m M : ℕ}
    (hM : 0 < M) (hm : m ≤ M) :
    ((M : ℚ) - (m : ℚ)) / (M : ℚ) ≤
      harmonicMassPotential M - harmonicMassPotential m := by
  have ht := rational_mass_harmonic_add m (M - m)
  rw [Nat.add_sub_of_le hm] at ht
  have hMq : (0 : ℚ) < M := by exact_mod_cast hM
  have hs : ∑ _i ∈ Finset.range (M - m), (1 : ℚ) / (M : ℚ) ≤
      ∑ i ∈ Finset.range (M - m), 1 / ((m + i + 1 : ℕ) : ℚ) := by
    apply Finset.sum_le_sum
    intro i hi
    have hi' := Finset.mem_range.mp hi
    have hden : (0 : ℚ) < ((m + i + 1 : ℕ) : ℚ) := by positivity
    apply (div_le_div_iff₀ hMq hden).mpr
    simp only [one_mul]
    exact_mod_cast (show m + i + 1 ≤ M by omega)
  have heq : (∑ _i ∈ Finset.range (M - m), (1 : ℚ) / (M : ℚ)) =
      ((M : ℚ) - (m : ℚ)) / (M : ℚ) := by
    simp [Nat.cast_sub hm, div_eq_mul_inv]
  rw [heq] at hs
  unfold harmonicMassPotential
  linarith

/-- The harmonic increment on a doubling is at most one. -/
theorem rational_mass_harmonic_double (m : ℕ) :
    rationalMassHarmonic (2 * m) ≤ rationalMassHarmonic m + 1 := by
  by_cases hm : m = 0
  · simp [hm]
  have hmpos : 0 < m := by omega
  have hmq : (0 : ℚ) < m := by exact_mod_cast hmpos
  have ht := rational_mass_harmonic_add m m
  have hs : (∑ i ∈ Finset.range m, 1 / ((m + i + 1 : ℕ) : ℚ)) ≤
      ∑ _i ∈ Finset.range m, (1 : ℚ) / (m : ℚ) := by
    apply Finset.sum_le_sum
    intro i _
    have hden : (0 : ℚ) < ((m + i + 1 : ℕ) : ℚ) := by positivity
    apply (div_le_div_iff₀ hden hmq).mpr
    simp only [one_mul]
    exact_mod_cast (show m ≤ m + i + 1 by omega)
  have heq : (∑ _i ∈ Finset.range m, (1 : ℚ) / (m : ℚ)) = 1 := by
    simp [div_eq_mul_inv, ne_of_gt hmq]
  rw [heq] at hs
  have he : 2 * m = m + m := by omega
  rw [he]
  linarith

/-- A bit-width bound is obtained by actual finite doubling. -/
theorem rational_mass_harmonic_pow_two (n : ℕ) :
    rationalMassHarmonic (2 ^ n) ≤ (n : ℚ) + 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
      have hd := rational_mass_harmonic_double (2 ^ n)
      have he : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [pow_succ]; omega
      rw [he]
      push_cast
      linarith

/-- Subtracting the unit baseline makes the potential zero at mass one. -/
theorem harmonic_mass_potential_bounds {M n : ℕ}
    (hpos : 1 ≤ M) (hwidth : M ≤ 2 ^ n) :
    0 ≤ harmonicMassPotential M ∧ harmonicMassPotential M ≤ (n : ℚ) := by
  have hlo := rational_mass_harmonic_mono hpos
  have hhi := (rational_mass_harmonic_mono hwidth).trans
    (rational_mass_harmonic_pow_two n)
  simp only [rational_mass_harmonic_one] at hlo
  unfold harmonicMassPotential
  constructor <;> linarith

/-- Actual nested masses dominate their fractional loss in every history
fiber, without substituting a ratio of marginal mean masses. -/
theorem finite_history_fractional_loss_le_harmonic_drop
    {Ω H : Type*} [DecidableEq H] (pool : Finset Ω) (history : Ω → H)
    (w : Ω → ℚ) (M next : Ω → ℕ) (h : H)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω)
    (hM : ∀ ω ∈ pool, 0 < M ω)
    (hnest : ∀ ω ∈ pool, next ω ≤ M ω) :
    finiteHistoryCost pool history w
        (fun ω => ((M ω : ℚ) - (next ω : ℚ)) / (M ω : ℚ)) h ≤
      finiteHistoryCost pool history w (fun ω => harmonicMassPotential (M ω)) h -
        finiteHistoryCost pool history w (fun ω => harmonicMassPotential (next ω)) h := by
  unfold finiteHistoryCost finiteWeightedCost
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro ω hω
  have hp := (Finset.mem_filter.mp hω).1
  simpa only [mul_sub] using mul_le_mul_of_nonneg_left
    (harmonic_mass_drop_dominates_fraction (hM ω hp) (hnest ω hp)) (hw ω hp)

/-- The fractional-loss premise on actual integer masses now gives the
finite total-cost bound with no supplied arbitrary potential or log lemma. -/
theorem finite_history_mass_cost_bound {Ω H : Type*} [DecidableEq H]
    (pool : Finset Ω) (history : ℕ → Ω → H) (w : Ω → ℚ)
    (C overhead : ℕ → Ω → ℚ) (M : ℕ → Ω → ℕ) (A : ℚ) (T n : ℕ)
    (hw : ∀ ω ∈ pool, 0 ≤ w ω) (hA : 0 ≤ A)
    (hpos : ∀ t ≤ T, ∀ ω ∈ pool, 1 ≤ M t ω)
    (hnest : ∀ t < T, ∀ ω ∈ pool, M (t + 1) ω ≤ M t ω)
    (hwidth : ∀ ω ∈ pool, M 0 ω ≤ 2 ^ n)
    (hlocal : ∀ t < T, ∀ h ∈ pool.image (history t),
      finiteHistoryCost pool (history t) w (C t) h ≤
        A * finiteHistoryCost pool (history t) w
          (fun ω => ((M t ω : ℚ) - (M (t + 1) ω : ℚ)) / (M t ω : ℚ)) h +
        finiteHistoryCost pool (history t) w (overhead t) h) :
    finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, C t ω) ≤
      A * (n : ℚ) * finiteAttemptMass pool w +
        finiteWeightedCost pool w (fun ω => ∑ t ∈ Finset.range T, overhead t ω) := by
  have hpotential : ∀ t < T, ∀ h ∈ pool.image (history t),
      finiteHistoryCost pool (history t) w (C t) h ≤
        A * (finiteHistoryCost pool (history t) w
          (fun ω => harmonicMassPotential (M t ω)) h -
        finiteHistoryCost pool (history t) w
          (fun ω => harmonicMassPotential (M (t + 1) ω)) h) +
        finiteHistoryCost pool (history t) w (overhead t) h := by
    intro t ht h hh
    have hd := finite_history_fractional_loss_le_harmonic_drop pool (history t)
      w (M t) (M (t + 1)) h hw (fun ω hω => by
        have := hpos t (by omega) ω hω; omega) (hnest t ht)
    exact (hlocal t ht h hh).trans (add_le_add
      (mul_le_mul_of_nonneg_left hd hA) le_rfl)
  have hterminal : ∀ ω ∈ pool, 0 ≤ harmonicMassPotential (M T ω) := by
    intro ω hω
    have hlo := rational_mass_harmonic_mono (hpos T le_rfl ω hω)
    simp only [rational_mass_harmonic_one] at hlo
    unfold harmonicMassPotential
    linarith
  have hcost := finite_history_total_cost_bound pool history w C
    (fun t ω => harmonicMassPotential (M t ω)) overhead A T hw hA hterminal hpotential
  have hinitial : finiteWeightedCost pool w (fun ω => harmonicMassPotential (M 0 ω)) ≤
      (n : ℚ) * finiteAttemptMass pool w := by
    unfold finiteWeightedCost finiteAttemptMass
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro ω hω
    simpa [mul_comm] using mul_le_mul_of_nonneg_left
      (harmonic_mass_potential_bounds (hpos 0 (by omega) ω hω) (hwidth ω hω)).2
      (hw ω hω)
  have hs := mul_le_mul_of_nonneg_left hinitial hA
  nlinarith

#print axioms rational_mass_harmonic_add
#print axioms rational_mass_harmonic_mono
#print axioms harmonic_mass_drop_dominates_fraction
#print axioms rational_mass_harmonic_double
#print axioms rational_mass_harmonic_pow_two
#print axioms harmonic_mass_potential_bounds
#print axioms finite_history_fractional_loss_le_harmonic_drop
#print axioms finite_history_mass_cost_bound

end SemiprimeDiscussion
