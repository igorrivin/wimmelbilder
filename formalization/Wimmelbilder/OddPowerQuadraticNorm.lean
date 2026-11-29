import Wimmelbilder.MixedQuadraticNorm
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Int.GCD

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- The actual two-coordinate norm for beta^2 - p*t*beta - p = 0. -/
def ramifiedQuadraticNorm {R : Type*} [CommRing R] (p t a b : R) : R :=
  a ^ 2 + p * t * a * b - p * b ^ 2

section Ring
variable {R : Type*} [CommRing R]

theorem ramified_norm_model (p t a b : R) :
    ramifiedQuadraticNorm p t a b = mixedPairNorm (-(p * t)) (-p) (a, b) := by
  simp only [ramifiedQuadraticNorm, mixedPairNorm]
  ring

/-- The concrete generator beta has norm -p, while 1+t*beta has norm one. -/
theorem ramified_generator_norms (p t : R) :
    ramifiedQuadraticNorm p t 0 1 = -p ∧
      ramifiedQuadraticNorm p t 1 t = 1 := by
  simp only [ramifiedQuadraticNorm]
  constructor <;> ring

private theorem odd_power_scale (p : R) (j : ℕ) :
    p * (p ^ j) ^ 2 = p ^ (2 * j + 1) := by
  rw [← pow_mul, Nat.mul_comm j 2, pow_succ]
  ring

/-- The initialized odd-power change of generator, including an actual
    inverse for alpha and the exact square relation for alpha-1. -/
theorem odd_power_initialized_generator (p beta : R) (j : ℕ)
    (hb : beta ^ 2 = p ^ (j + 1) * beta + p) :
    let alpha := 1 + p ^ j * beta
    alpha ^ 2 - (p ^ (2 * j + 1) + 2) * alpha + 1 = 0 ∧
      alpha * (1 + p ^ (2 * j + 1) - p ^ j * beta) = 1 ∧
      (alpha - 1) ^ 2 = p ^ (2 * j + 1) * alpha := by
  dsimp only
  have hbeta : beta ^ 2 - p * p ^ j * beta - p = 0 := by
    rw [hb, pow_succ']
    ring
  have hscale := odd_power_scale p j
  rw [← hscale]
  constructor
  · calc
      _ = (p ^ j) ^ 2 * (beta ^ 2 - p * p ^ j * beta - p) := by ring
      _ = 0 := by rw [hbeta, mul_zero]
  constructor
  · calc
      _ = 1 - (p ^ j) ^ 2 * (beta ^ 2 - p * p ^ j * beta - p) := by ring
      _ = 1 := by rw [hbeta, mul_zero, sub_zero]
  · apply sub_eq_zero.mp
    calc
      _ = (p ^ j) ^ 2 * (beta ^ 2 - p * p ^ j * beta - p) := by ring
      _ = 0 := by rw [hbeta, mul_zero]

/-- Scaling both literal coordinates scales the norm by the square. -/
theorem ramified_norm_scale (p t z a b : R) :
    ramifiedQuadraticNorm p t (z * a) (z * b) =
      z ^ 2 * ramifiedQuadraticNorm p t a b := by
  simp only [ramifiedQuadraticNorm]
  ring

end Ring

private theorem norm_prime_dvd_of_square (p : ℕ) (hp : p.Prime) (a : ℤ)
    (ha : (p : ℤ) ∣ a ^ 2) : (p : ℤ) ∣ a := by
  apply Int.ofNat_dvd_left.mpr
  apply hp.dvd_of_dvd_pow (n := 2)
  simpa only [Int.natAbs_pow] using Int.ofNat_dvd_left.mp ha

/-- Divisibility of the actual norm by p^2 forces p into both coordinates.
    No valuation or coordinate-divisibility conclusion is assumed. -/
theorem ramified_norm_square_dvd_coordinates (p : ℕ) (hp : p.Prime)
    (t a b : ℤ) (hn : (p : ℤ) ^ 2 ∣ ramifiedQuadraticNorm (p : ℤ) t a b) :
    (p : ℤ) ∣ a ∧ (p : ℤ) ∣ b := by
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hpn : (p : ℤ) ∣ ramifiedQuadraticNorm (p : ℤ) t a b :=
    (show (p : ℤ) ∣ (p : ℤ) ^ 2 from ⟨p, by ring⟩).trans hn
  have hasq : (p : ℤ) ∣ a ^ 2 := by
    obtain ⟨z, hz⟩ := hpn
    refine ⟨z - t * a * b + b ^ 2, ?_⟩
    calc
      a ^ 2 = ramifiedQuadraticNorm (p : ℤ) t a b -
        (p : ℤ) * (t * a * b - b ^ 2) := by
          simp only [ramifiedQuadraticNorm]; ring
      _ = _ := by rw [hz]; ring
  have ha := norm_prime_dvd_of_square p hp a hasq
  refine ⟨ha, ?_⟩
  obtain ⟨a0, rfl⟩ := ha
  have hnorm : ramifiedQuadraticNorm (p : ℤ) t ((p : ℤ) * a0) b =
      (p : ℤ) * ((p : ℤ) * a0 ^ 2 + (p : ℤ) * t * a0 * b - b ^ 2) := by
    simp only [ramifiedQuadraticNorm]; ring
  rw [hnorm, pow_two] at hn
  have hmid := (Int.mul_dvd_mul_iff_left hp0).mp hn
  have hbsq : (p : ℤ) ∣ b ^ 2 := by
    obtain ⟨z, hz⟩ := hmid
    refine ⟨a0 ^ 2 + t * a0 * b - z, ?_⟩
    calc
      b ^ 2 = (p : ℤ) * (a0 ^ 2 + t * a0 * b) -
        ((p : ℤ) * a0 ^ 2 + (p : ℤ) * t * a0 * b - b ^ 2) := by ring
      _ = _ := by rw [hz]; ring
  exact norm_prime_dvd_of_square p hp b hbsq

/-- Repeated exact coordinate division clears every square prime-power
    denominator in the norm, not just the first one. -/
theorem ramified_norm_power_dvd_coordinates (p : ℕ) (hp : p.Prime)
    (t : ℤ) (r : ℕ) (a b : ℤ)
    (hn : (p : ℤ) ^ (2 * r) ∣ ramifiedQuadraticNorm (p : ℤ) t a b) :
    (p : ℤ) ^ r ∣ a ∧ (p : ℤ) ^ r ∣ b := by
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  induction r generalizing a b with
  | zero => simp
  | succ r ih =>
    have he : (p : ℤ) ^ (2 * (r + 1)) =
        (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * r) := by
      rw [Nat.mul_add, Nat.mul_one, pow_add]
      ring
    have hp2 : (p : ℤ) ^ 2 ∣ (p : ℤ) ^ (2 * (r + 1)) :=
      ⟨(p : ℤ) ^ (2 * r), he⟩
    obtain ⟨ha, hb⟩ := ramified_norm_square_dvd_coordinates p hp t a b (hp2.trans hn)
    obtain ⟨a0, rfl⟩ := ha
    obtain ⟨b0, rfl⟩ := hb
    rw [he, ramified_norm_scale] at hn
    have hsmall := (Int.mul_dvd_mul_iff_left (pow_ne_zero 2 hp0)).mp hn
    obtain ⟨ha0, hb0⟩ := ih a0 b0 hsmall
    constructor
    · obtain ⟨z, hz⟩ := ha0
      exact ⟨z, by rw [hz, pow_succ']; ring⟩
    · obtain ⟨z, hz⟩ := hb0
      exact ⟨z, by rw [hz, pow_succ']; ring⟩

/-- Applied to a cleared norm numerator, the theorem returns the literal
    integer coordinates after division by the common prime-power denominator. -/
theorem ramified_norm_denominator_coordinates (p : ℕ) (hp : p.Prime)
    (t a b u : ℤ) (r : ℕ)
    (hn : ramifiedQuadraticNorm (p : ℤ) t a b = u * (p : ℤ) ^ (2 * r)) :
    ∃ a0 b0 : ℤ, a = (p : ℤ) ^ r * a0 ∧ b = (p : ℤ) ^ r * b0 := by
  have hd : (p : ℤ) ^ (2 * r) ∣ ramifiedQuadraticNorm (p : ℤ) t a b :=
    ⟨u, by rw [hn]; ring⟩
  obtain ⟨⟨a0, ha0⟩, ⟨b0, hb0⟩⟩ :=
    ramified_norm_power_dvd_coordinates p hp t r a b hd
  exact ⟨a0, b0, ha0, hb0⟩

#print axioms ramified_norm_model
#print axioms ramified_generator_norms
#print axioms odd_power_initialized_generator
#print axioms ramified_norm_scale
#print axioms ramified_norm_square_dvd_coordinates
#print axioms ramified_norm_power_dvd_coordinates
#print axioms ramified_norm_denominator_coordinates

end SemiprimeDiscussion
