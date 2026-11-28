import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Finset.Card
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact lifts of a reduced first-moment congruence. The common divisor,
coprimality and reduced solution are supplied. Extracting their valuations,
acquiring moments and choosing useful partitions are separate operations. -/

def momentScaleLifts (q d r : ℕ) : Finset ℕ :=
  (Finset.range d).image (fun j => r + q * j)

theorem moment_scale_lift_bound (q d r j : ℕ) (hr : r < q) (hj : j < d) :
    r + q * j < q * d := by
  calc
    r + q * j < q + q * j := Nat.add_lt_add_right hr _
    _ = q * (j + 1) := by simp [Nat.mul_add, Nat.add_comm]
    _ ≤ q * d := Nat.mul_le_mul_left q (by omega)

theorem moment_scale_lift_remainder (q r j : ℕ) (hr : r < q) :
    (r + q * j) % q = r := by
  simp [Nat.add_mod, Nat.mod_eq_of_lt hr]

theorem moment_scale_lifts_card (q d r : ℕ) (hq : 0 < q) :
    (momentScaleLifts q d r).card = d := by
  have hinj : Function.Injective (fun j : ℕ => r + q * j) := by
    intro i j hij
    exact Nat.eq_of_mul_eq_mul_left hq (Nat.add_left_cancel hij)
  rw [momentScaleLifts, Finset.card_image_of_injective _ hinj, Finset.card_range]

theorem moment_scale_lifts_iff (q d r g : ℕ) (hq : 0 < q) (hr : r < q) :
    g ∈ momentScaleLifts q d r ↔ g < q * d ∧ g % q = r := by
  constructor
  · intro hg
    obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hg
    exact ⟨moment_scale_lift_bound q d r j hr (Finset.mem_range.mp hj),
      moment_scale_lift_remainder q r j hr⟩
  · rintro ⟨hg, hmod⟩
    have hj : g / q < d := by
      apply (Nat.div_lt_iff_lt_mul hq).mpr
      simpa [Nat.mul_comm] using hg
    apply Finset.mem_image.mpr
    refine ⟨g / q, Finset.mem_range.mpr hj, ?_⟩
    have he := Nat.mod_add_div g q
    simpa only [hmod] using he

theorem moment_scale_lifts_odd (q d r g : ℕ)
    (hq : q % 2 = 0) (hr : r % 2 = 1)
    (hg : g ∈ momentScaleLifts q d r) : g % 2 = 1 := by
  obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hg
  simp [Nat.add_mod, Nat.mul_mod, hq, hr]

theorem scaled_moment_congruence_iff (q d a b g : ℕ) (hd : 0 < d) :
    Nat.ModEq (q * d) (g * (d * a)) (d * b) ↔
      Nat.ModEq q (g * a) b := by
  simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using
    (Nat.ModEq.mul_left_cancel_iff' (a := g * a) (b := b)
      (c := d) (m := q) (Nat.ne_of_gt hd))

theorem reduced_moment_congruence_iff (q a b g r : ℕ)
    (hcoprime : Nat.gcd q a = 1) (hr : Nat.ModEq q (r * a) b) :
    Nat.ModEq q (g * a) b ↔ Nat.ModEq q g r := by
  constructor
  · intro hg
    exact Nat.ModEq.cancel_right_of_coprime hcoprime (hg.trans hr.symm)
  · intro hg
    exact (hg.mul_right a).trans hr

/-- This is the exact solution set, not merely a necessary list. Its
cardinality is d and it consists of odd residues when q is even and r odd.
In the dyadic specialization these residues are units. -/
theorem moment_congruence_iff_lift (q d a b g r : ℕ)
    (hq : 0 < q) (hd : 0 < d) (hr : r < q) (hg : g < q * d)
    (hcoprime : Nat.gcd q a = 1) (hresidue : Nat.ModEq q (r * a) b) :
    Nat.ModEq (q * d) (g * (d * a)) (d * b) ↔
      g ∈ momentScaleLifts q d r := by
  rw [scaled_moment_congruence_iff q d a b g hd,
    reduced_moment_congruence_iff q a b g r hcoprime hresidue,
    moment_scale_lifts_iff q d r g hq hr]
  simp only [Nat.ModEq, Nat.mod_eq_of_lt hr, hg, true_and]

theorem dyadic_moment_lifts_card (n t r : ℕ) :
    (momentScaleLifts (2 ^ (n - t)) (2 ^ t) r).card = 2 ^ t := by
  exact moment_scale_lifts_card _ _ _ (Nat.two_pow_pos _)

theorem dyadic_moment_modulus (n t : ℕ) (ht : t ≤ n) :
    2 ^ (n - t) * 2 ^ t = 2 ^ n := by
  rw [← pow_add, Nat.sub_add_cancel ht]

#print axioms moment_scale_lift_bound
#print axioms moment_scale_lift_remainder
#print axioms moment_scale_lifts_card
#print axioms moment_scale_lifts_iff
#print axioms moment_scale_lifts_odd
#print axioms scaled_moment_congruence_iff
#print axioms reduced_moment_congruence_iff
#print axioms moment_congruence_iff_lift
#print axioms dyadic_moment_lifts_card
#print axioms dyadic_moment_modulus

end SemiprimeDiscussion
