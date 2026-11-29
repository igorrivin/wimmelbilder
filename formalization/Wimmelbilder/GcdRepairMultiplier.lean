import Mathlib.Data.Int.GCD
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- The common divisor of the actual affine edges divides their slope
difference, without a coprimality or cancellation premise. -/
theorem gcd_repair_slope_divisor (a h h' d : ℤ)
    (hd : d ∣ a * h + 1) (hd' : d ∣ a * h' + 1) :
    d ∣ h - h' := by
  obtain ⟨u, hu⟩ := hd
  obtain ⟨v, hv⟩ := hd'
  refine ⟨h * v - h' * u, ?_⟩
  calc
    h - h' = h * (a * h' + 1) - h' * (a * h + 1) := by ring
    _ = d * (h * v - h' * u) := by rw [hu, hv]; ring

/-- Every new edge divisor is coprime to the actual accumulated divisor C. -/
theorem gcd_repair_fresh_gcd (a h C d : ℤ)
    (hC : C ∣ a) (hd : d ∣ a * h + 1) : Int.gcd d C = 1 := by
  obtain ⟨t, ht⟩ := hC
  obtain ⟨w, hw⟩ := hd
  apply Int.gcd_eq_one_iff.mpr
  intro z hzd hzC
  obtain ⟨u, hu⟩ := hzd
  obtain ⟨v, hv⟩ := hzC
  refine ⟨u * w - v * t * h, ?_⟩
  calc
    1 = (a * h + 1) - a * h := by ring
    _ = z * (u * w - v * t * h) := by rw [hw, ht, hu, hv]; ring

/-- The literal update C*d preserves the fixed divisor bound. Fresh
coprimality is derived from the edge and C|a, not assumed. -/
theorem gcd_repair_update_divisor (a h C d Δ : ℤ)
    (hC : C ∣ a) (hd : d ∣ a * h + 1)
    (hCΔ : C ∣ Δ) (hdΔ : d ∣ Δ) : C * d ∣ Δ := by
  have hg : Int.gcd C d = 1 := by
    rw [Int.gcd_comm]
    exact gcd_repair_fresh_gcd a h C d hC hd
  have hb := Int.gcd_eq_gcd_ab C d
  rw [hg, Int.natCast_one] at hb
  obtain ⟨u, hu⟩ := hCΔ
  obtain ⟨v, hv⟩ := hdΔ
  refine ⟨Int.gcdA C d * v + Int.gcdB C d * u, ?_⟩
  calc
    Δ = (C * Int.gcdA C d + d * Int.gcdB C d) * Δ := by rw [← hb]; ring
    _ = (C * Int.gcdA C d) * (d * v) +
        (d * Int.gcdB C d) * (C * u) := by
      rw [add_mul]
      congr 1
      · rw [hv]
      · rw [hu]
    _ = C * d * (Int.gcdA C d * v + Int.gcdB C d * u) := by ring

/-- A nonunit positive repair factor at least doubles a positive accumulator. -/
theorem gcd_repair_doubles (C d : ℤ) (hC : 0 < C) (hd : 1 < d) :
    2 * C ≤ C * d := by
  have hd2 : 2 ≤ d := Int.add_one_le_iff.mpr hd
  calc
    2 * C = C * 2 := by ring
    _ ≤ C * d := mul_le_mul_of_nonneg_left hd2 (le_of_lt hC)

/-- An actual finite multiplicative repair trace has the claimed power
lower bound and fixed-divisor upper bound. Logarithms and running-time
interpretations remain ordinary consequences of this finite statement. -/
theorem gcd_repair_trace_bound (C : ℕ → ℤ) (t : ℕ) (Δ : ℤ)
    (h0 : C 0 = 1)
    (hstep : ∀ i < t, ∃ d : ℤ, 1 < d ∧ C (i + 1) = C i * d)
    (hdiv : C t ∣ Δ) (hΔ : 0 < Δ) :
    (2 : ℤ) ^ t ≤ C t ∧ C t ≤ Δ := by
  have hbound : ∀ n, n ≤ t → (2 : ℤ) ^ n ≤ C n := by
    intro n
    induction n with
    | zero => intro hn; simp [h0]
    | succ n ih =>
      intro hn
      have hnlt : n < t := Nat.lt_of_succ_le hn
      obtain ⟨d, hd, he⟩ := hstep n hnlt
      have hp := ih (Nat.le_trans (Nat.le_succ n) hn)
      have hpos : 0 < C n := lt_of_lt_of_le (pow_pos (by norm_num) n) hp
      have hdouble := gcd_repair_doubles (C n) d hpos hd
      rw [he, pow_succ]
      nlinarith
  exact ⟨hbound t (Nat.le_refl t), Int.le_of_dvd hΔ hdiv⟩

#print axioms gcd_repair_slope_divisor
#print axioms gcd_repair_fresh_gcd
#print axioms gcd_repair_update_divisor
#print axioms gcd_repair_doubles
#print axioms gcd_repair_trace_bound

end SemiprimeDiscussion
