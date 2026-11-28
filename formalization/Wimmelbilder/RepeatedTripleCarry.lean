import Wimmelbilder.SingleCarryBoxGeometry

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual modular scale-three carry path. The base requires a canonical
integer residue; each successor tests the unique odd quotient branch before
continuing at the actual modular image. -/

def tripleCarryStep (K x : ℤ) : ℤ := (3 * x) % K

def tripleCarryGate (K x : ℤ) : Prop := K ≤ 3 * x ∧ 3 * x < 2 * K

instance (K x : ℤ) : Decidable (tripleCarryGate K x) :=
  inferInstanceAs (Decidable (K ≤ 3*x ∧ 3*x < 2*K))

def tripleCarryPath (K : ℤ) : ℕ → ℤ → Prop
  | 0, x => 0 ≤ x ∧ x < K
  | m + 1, x => tripleCarryGate K x ∧ tripleCarryPath K m (tripleCarryStep K x)

instance (K : ℤ) (m : ℕ) (x : ℤ) : Decidable (tripleCarryPath K m x) := by
  induction m generalizing x with
  | zero => exact inferInstanceAs (Decidable (0 ≤ x ∧ x < K))
  | succ m ih =>
    change Decidable (tripleCarryGate K x ∧ tripleCarryPath K m (tripleCarryStep K x))
    letI := ih (tripleCarryStep K x)
    infer_instance

def tripleCarryEnd (K : ℤ) : ℕ → ℤ → ℤ
  | 0, x => x
  | m + 1, x => tripleCarryEnd K m (tripleCarryStep K x)

theorem triple_carry_gate_is_carry (K x : ℤ) (hK : 0 < K)
    (hx : 0 ≤ x) (hxK : x < K) :
    (3*x/K) % 2 = 1 ↔ tripleCarryGate K x := by
  have hq0 : 0 ≤ 3*x/K := Int.ediv_nonneg (by omega) (by omega)
  have hq3 : 3*x/K < 3 := (Int.ediv_lt_iff_lt_mul hK).mpr (by omega)
  have heq : (3*x/K) % 2 = 1 ↔ 3*x/K = 1 := by omega
  rw [heq, Int.ediv_eq_iff_of_pos hK]
  simp only [one_mul, tripleCarryGate]
  omega

theorem triple_carry_step_on_gate (K x : ℤ) (h : tripleCarryGate K x) :
    tripleCarryStep K x = 3 * x - K := by
  have hr : (3 * x - K) % K = 3 * x - K :=
    Int.emod_eq_of_lt (by rcases h with ⟨h₁, h₂⟩; omega)
      (by rcases h with ⟨h₁, h₂⟩; omega)
  simpa [tripleCarryStep, Int.sub_emod] using hr

theorem triple_carry_gate_centered (K x : ℤ) :
    tripleCarryGate K x ↔ -K ≤ 3 * (2 * x - K) ∧ 3 * (2 * x - K) < K := by
  unfold tripleCarryGate
  omega

theorem scaled_centered_interval_implies_interval (K s y : ℤ)
    (_hK : 0 < K) (hs : 1 ≤ s)
    (h : -K ≤ s * y ∧ s * y < K) : -K ≤ y ∧ y < K := by
  constructor
  · by_contra hy
    have hy' : y < -K := lt_of_not_ge hy
    have hh : 0 ≤ (s - 1) * (-y) := mul_nonneg (by omega) (by omega)
    nlinarith [h.1]
  · by_contra hy
    have hy' : K ≤ y := le_of_not_gt hy
    have hh : 0 ≤ (s - 1) * y := mul_nonneg (by omega) (by omega)
    nlinarith [h.2]

theorem triple_power_positive (m : ℕ) : 1 ≤ (3 : ℤ)^m := by
  exact one_le_pow₀ (by omega)

theorem triple_carry_path_centered (K : ℤ) (hK : 0 < K) (m : ℕ) (x : ℤ) :
    tripleCarryPath K m x ↔
      -K ≤ (3 : ℤ)^m * (2*x-K) ∧ (3 : ℤ)^m * (2*x-K) < K := by
  induction m generalizing x with
  | zero => simp only [tripleCarryPath, pow_zero, one_mul]; omega
  | succ m ih =>
    have hid : (3 : ℤ)^m * (2*(3*x-K)-K) =
        (3 : ℤ)^(m+1) * (2*x-K) := by rw [pow_succ]; ring
    constructor
    · rintro ⟨hg, hp⟩
      rw [triple_carry_step_on_gate K x hg, ih, hid] at hp
      exact hp
    · intro h
      have hy : -K ≤ (3 : ℤ)^m * (3*(2*x-K)) ∧
          (3 : ℤ)^m * (3*(2*x-K)) < K := by
        simpa only [pow_succ, mul_assoc] using h
      have hg : tripleCarryGate K x :=
        (triple_carry_gate_centered K x).mpr
          (scaled_centered_interval_implies_interval K ((3 : ℤ)^m)
            (3*(2*x-K)) hK (triple_power_positive m) hy)
      refine ⟨hg, ?_⟩
      rw [triple_carry_step_on_gate K x hg, ih, hid]
      exact h

theorem triple_carry_end_centered (K : ℤ) (m : ℕ) (x : ℤ)
    (h : tripleCarryPath K m x) :
    2 * tripleCarryEnd K m x - K = (3 : ℤ)^m * (2*x-K) := by
  induction m generalizing x with
  | zero => simp [tripleCarryEnd]
  | succ m ih =>
    obtain ⟨hg, hp⟩ := h
    simp only [tripleCarryEnd]
    rw [ih _ hp, triple_carry_step_on_gate K x hg, pow_succ]
    ring

theorem triple_carry_end_in_range (K : ℤ) (m : ℕ) (x : ℤ)
    (h : tripleCarryPath K m x) :
    0 ≤ tripleCarryEnd K m x ∧ tripleCarryEnd K m x < K := by
  induction m generalizing x with
  | zero => exact h
  | succ m ih => exact ih _ h.2

theorem triple_carry_path_nested (K : ℤ) (hK : 0 < K) (m : ℕ) (x : ℤ)
    (h : tripleCarryPath K (m+1) x) : tripleCarryPath K m x := by
  rw [triple_carry_path_centered K hK] at h ⊢
  have heq : (3 : ℤ)^(m+1)*(2*x-K) = 3*((3 : ℤ)^m*(2*x-K)) := by
    rw [pow_succ]; ring
  rw [heq] at h
  exact scaled_centered_interval_implies_interval K 3
    ((3 : ℤ)^m*(2*x-K)) hK (by omega) h

theorem triple_carry_path_doubled_center (H : ℤ) (hH : 0 < H)
    (m : ℕ) (x : ℤ) :
    tripleCarryPath (2*H) m x ↔
      -H ≤ (3 : ℤ)^m*(x-H) ∧ (3 : ℤ)^m*(x-H) < H := by
  rw [triple_carry_path_centered (2*H) (by omega)]
  have heq : (3 : ℤ)^m*(2*x-2*H) = 2*((3 : ℤ)^m*(x-H)) := by ring
  rw [heq]
  omega

/-- Once the expansion exceeds the half modulus, the only possible integer
source is its center. In the dyadic odd-residue application this center is
even, so there is no surviving source. -/
theorem triple_carry_path_large_power (H : ℤ) (hH : 0 < H)
    (m : ℕ) (x : ℤ) (hs : H < (3 : ℤ)^m)
    (hp : tripleCarryPath (2*H) m x) : x = H := by
  have h := (triple_carry_path_doubled_center H hH m x).mp hp
  by_contra hx
  rcases lt_or_gt_of_ne hx with hx | hx
  · have hd : x-H ≤ -1 := by omega
    have hh : 0 ≤ (3 : ℤ)^m * (-(x-H)-1) :=
      mul_nonneg (by have := triple_power_positive m; omega) (by omega)
    nlinarith [h.1]
  · have hd : 1 ≤ x-H := by omega
    have hh : 0 ≤ (3 : ℤ)^m * ((x-H)-1) :=
      mul_nonneg (by have := triple_power_positive m; omega) (by omega)
    nlinarith [h.2]

theorem triple_carry_nearest_sources (H : ℤ) (hH : 0 < H)
    (m : ℕ) (hs : (3 : ℤ)^m < H) :
    tripleCarryPath (2*H) m (H-1) ∧ tripleCarryPath (2*H) m (H+1) := by
  rw [triple_carry_path_doubled_center H hH,
    triple_carry_path_doubled_center H hH]
  have hp := triple_power_positive m
  constructor <;> constructor <;> nlinarith

theorem triple_carry_modulus_two (m : ℕ) : tripleCarryPath 2 m 1 := by
  induction m with
  | zero => norm_num [tripleCarryPath]
  | succ m ih =>
    simpa [tripleCarryPath, tripleCarryGate, tripleCarryStep] using ih

theorem triple_carry_odd_strict_center (H : ℤ) (hH : 0 < H) (he : Even H)
    (m : ℕ) (x : ℤ) (hx : Odd x) :
    tripleCarryPath (2*H) m x ↔
      -H < (3 : ℤ)^m*(x-H) ∧ (3 : ℤ)^m*(x-H) < H := by
  rw [triple_carry_path_doubled_center H hH]
  have ho : Odd ((3 : ℤ)^m * (x-H)) :=
    ((show Odd (3 : ℤ) by decide).pow).mul (hx.sub_even he)
  obtain ⟨a, ha⟩ := ho
  obtain ⟨b, hb⟩ := he
  omega

theorem triple_carry_odd_nonempty_iff (H : ℤ) (hH : 0 < H) (he : Even H)
    (m : ℕ) :
    (∃ x : ℤ, Odd x ∧ tripleCarryPath (2*H) m x) ↔ (3 : ℤ)^m < H := by
  constructor
  · rintro ⟨x, hx, hp⟩
    by_contra hs
    have hpo : Odd ((3 : ℤ)^m) := (show Odd (3 : ℤ) by decide).pow
    obtain ⟨a, ha⟩ := hpo
    obtain ⟨b, hb⟩ := he
    have hlt : H < (3 : ℤ)^m := by omega
    have hc := triple_carry_path_large_power H hH m x hlt hp
    obtain ⟨c, hcx⟩ := hx
    omega
  · intro hs
    refine ⟨H+1, ?_, (triple_carry_nearest_sources H hH m hs).2⟩
    obtain ⟨b, hb⟩ := he
    exact ⟨b, by omega⟩

theorem triple_carry_odd_reflection (H : ℤ) (hH : 0 < H) (he : Even H)
    (m : ℕ) (x : ℤ) (hx : Odd x) :
    tripleCarryPath (2*H) m (2*H-x) ↔ tripleCarryPath (2*H) m x := by
  have hr : Odd (2*H-x) := by
    obtain ⟨a, ha⟩ := hx
    exact ⟨H-a-1, by omega⟩
  rw [triple_carry_odd_strict_center H hH he m _ hr,
    triple_carry_odd_strict_center H hH he m _ hx]
  have heq : (3 : ℤ)^m*(2*H-x-H) = -((3 : ℤ)^m*(x-H)) := by ring
  rw [heq]
  omega

theorem triple_carry_end_reflection (H : ℤ) (hH : 0 < H) (he : Even H)
    (m : ℕ) (x : ℤ) (hx : Odd x) (hp : tripleCarryPath (2*H) m x) :
    tripleCarryEnd (2*H) m (2*H-x) = 2*H-tripleCarryEnd (2*H) m x := by
  have hr := (triple_carry_odd_reflection H hH he m x hx).mpr hp
  have h₁ := triple_carry_end_centered (2*H) m x hp
  have h₂ := triple_carry_end_centered (2*H) m (2*H-x) hr
  have heq : (3 : ℤ)^m*(2*(2*H-x)-2*H) = -((3 : ℤ)^m*(2*x-2*H)) := by ring
  rw [heq] at h₂
  omega

/-- The forward-residue gated pullback, which is the transpose of the
pushforward carry operator on a finite canonical odd-residue domain. -/
def tripleCarryPull {V : Type*} [Zero V] (K : ℤ) (f : ℤ → V) (x : ℤ) : V :=
  if tripleCarryGate K x then f (tripleCarryStep K x) else 0

def tripleCarryPullPow {V : Type*} [Zero V] (K : ℤ) :
    ℕ → (ℤ → V) → (ℤ → V)
  | 0, f => f
  | m+1, f => tripleCarryPull K (tripleCarryPullPow K m f)

theorem triple_carry_pull_power {V : Type*} [Zero V] (K : ℤ)
    (m : ℕ) (f : ℤ → V) (x : ℤ) (hx : 0 ≤ x ∧ x < K) :
    tripleCarryPullPow K m f x =
      if tripleCarryPath K m x then f (tripleCarryEnd K m x) else 0 := by
  induction m generalizing x with
  | zero => simp [tripleCarryPullPow, tripleCarryPath, tripleCarryEnd, hx]
  | succ m ih =>
    by_cases hg : tripleCarryGate K x
    · have hr : 0 ≤ tripleCarryStep K x ∧ tripleCarryStep K x < K := by
        rw [triple_carry_step_on_gate K x hg]
        rcases hg with ⟨h₁, h₂⟩
        omega
      simp only [tripleCarryPullPow, tripleCarryPull,
        tripleCarryPath, tripleCarryEnd, hg, true_and]
      exact ih _ hr
    · simp [tripleCarryPullPow, tripleCarryPull, tripleCarryPath, hg]

#print axioms triple_carry_gate_is_carry
#print axioms triple_carry_step_on_gate
#print axioms triple_carry_gate_centered
#print axioms scaled_centered_interval_implies_interval
#print axioms triple_power_positive
#print axioms triple_carry_path_centered
#print axioms triple_carry_end_centered
#print axioms triple_carry_end_in_range
#print axioms triple_carry_path_nested
#print axioms triple_carry_path_doubled_center
#print axioms triple_carry_path_large_power
#print axioms triple_carry_nearest_sources
#print axioms triple_carry_modulus_two
#print axioms triple_carry_odd_strict_center
#print axioms triple_carry_odd_nonempty_iff
#print axioms triple_carry_odd_reflection
#print axioms triple_carry_end_reflection
#print axioms triple_carry_pull_power

end SemiprimeDiscussion
