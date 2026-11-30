import Wimmelbilder.OddAnnihilatorCertificate
import Wimmelbilder.BroadSquareCofactor

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Literal torsion translation and finite character counting.
The field character sums, Hasse bound, elliptic group arguments,
sampling law and odd-annihilator acquisition remain ordinary. -/

/-- The chord through (0,0) sends a nonzero abscissa x to B/x. -/
theorem odd_order_torsion_translation {R : Type*} [CommRing R]
    (a b x y z : R) (hy : y ^ 2 = oddCertificateCurve a b x)
    (hz : x * z = 1) :
    (y * z) ^ 2 - a - x = b * z := by
  calc
    (y * z) ^ 2 - a - x = y ^ 2 * z ^ 2 - a - x := by ring
    _ = oddCertificateCurve a b x * z ^ 2 - a - x := by rw [hy]
    _ = (x + a) * (x * z) ^ 2 + b * z * (x * z) - a - x := by
      dsimp [oddCertificateCurve]; ring
    _ = b * z := by rw [hz]; ring

private theorem signed_weight (u v : ℤ)
    (hu : u = -1 ∨ u = 0 ∨ u = 1)
    (hv : v = -1 ∨ v = 0 ∨ v = 1)
    (huz : u = 0 → v = 0 ∨ v = 1)
    (hvz : v = 0 → u = 0 ∨ u = 1) :
    4 * (if u = -1 ∧ v = -1 then (1 : ℤ) else 0) +
        (if u = 0 ∧ v = 0 then (1 : ℤ) else 0) =
      1 - u - v + u * v := by
  rcases hu with hu | hu | hu <;>
    rcases hv with hv | hv | hv <;>
    subst u <;> subst v <;> norm_num at *

/-- The actual double-nonsquare count includes exactly one correction
per common zero. The zero guards exclude a zero paired with a negative
character; they are supplied by the actual two polynomial equations. -/
theorem odd_order_character_count {I : Type*}
    (s : Finset I) (b d : I → ℤ)
    (hb : ∀ i ∈ s, b i = -1 ∨ b i = 0 ∨ b i = 1)
    (hd : ∀ i ∈ s, d i = -1 ∨ d i = 0 ∨ d i = 1)
    (hbz : ∀ i ∈ s, b i = 0 → d i = 0 ∨ d i = 1)
    (hdz : ∀ i ∈ s, d i = 0 → b i = 0 ∨ b i = 1) :
    4 * ((s.filter (fun i => b i = -1 ∧ d i = -1)).card : ℤ) +
        ((s.filter (fun i => b i = 0 ∧ d i = 0)).card : ℤ) =
      (s.card : ℤ) - (∑ i ∈ s, b i) - (∑ i ∈ s, d i) +
        ∑ i ∈ s, b i * d i := by
  classical
  have hbad : (∑ i ∈ s, if b i = -1 ∧ d i = -1 then (1 : ℤ) else 0) =
      ((s.filter (fun i => b i = -1 ∧ d i = -1)).card : ℤ) := by simp
  have hzero : (∑ i ∈ s, if b i = 0 ∧ d i = 0 then (1 : ℤ) else 0) =
      ((s.filter (fun i => b i = 0 ∧ d i = 0)).card : ℤ) := by simp
  have hs : (∑ i ∈ s,
        (4 * (if b i = -1 ∧ d i = -1 then (1 : ℤ) else 0) +
          (if b i = 0 ∧ d i = 0 then (1 : ℤ) else 0))) =
      ∑ i ∈ s, (1 - b i - d i + b i * d i) := by
    apply Finset.sum_congr rfl
    intro i hi
    exact signed_weight (b i) (d i) (hb i hi) (hd i hi) (hbz i hi) (hdz i hi)
  simpa only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, hbad, hzero, Finset.sum_const,
    nsmul_eq_mul, mul_one] using hs

#print axioms odd_order_torsion_translation
#print axioms odd_order_character_count

end SemiprimeDiscussion
