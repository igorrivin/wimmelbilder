import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Literal commutative-ring identities for the three-prime conic source.
All denominators are accompanied by multiplicative inverse certificates,
so the statements apply in Z/NZ even when it has zero divisors. Prime
supply, chart-frequency bounds and complete source costs are not proved
in this file. -/

section

variable {R : Type*} [CommRing R]

def conicClusterDenominator (d1 d2 t : R) : R := d1 * t ^ 2 - d2

def conicClusterFirstNumerator (d1 d2 t : R) : R :=
  d1 * t ^ 2 - 2 * d1 * t + d2

def conicClusterSecondNumerator (d1 d2 t : R) : R :=
  -d1 * t ^ 2 + 2 * d2 * t - d2

/-- The uncancelled polynomial identity behind the forward chart. -/
theorem conic_cluster_numerator_identity (d1 d2 t : R) :
    d1 * conicClusterSecondNumerator d1 d2 t ^ 2 -
        d2 * conicClusterFirstNumerator d1 d2 t ^ 2 =
      (d1 - d2) * conicClusterDenominator d1 d2 t ^ 2 := by
  unfold conicClusterFirstNumerator conicClusterSecondNumerator conicClusterDenominator
  ring

/-- The forward chart satisfies the conic using its actual denominator inverse. -/
theorem conic_cluster_forward_equation (d1 d2 t dinv : R)
    (hD : conicClusterDenominator d1 d2 t * dinv = 1) :
    d1 * (conicClusterSecondNumerator d1 d2 t * dinv) ^ 2 -
        d2 * (conicClusterFirstNumerator d1 d2 t * dinv) ^ 2 = d1 - d2 := by
  calc
    _ = (d1 * conicClusterSecondNumerator d1 d2 t ^ 2 -
        d2 * conicClusterFirstNumerator d1 d2 t ^ 2) * dinv ^ 2 := by ring
    _ = (d1 - d2) * (conicClusterDenominator d1 d2 t * dinv) ^ 2 := by
      rw [conic_cluster_numerator_identity]
      ring
    _ = d1 - d2 := by rw [hD]; ring

/-- The line through (1,1) is recovered without any cancellation. -/
theorem conic_cluster_forward_line (d1 d2 t dinv : R)
    (hD : conicClusterDenominator d1 d2 t * dinv = 1) :
    conicClusterSecondNumerator d1 d2 t * dinv - 1 =
      t * (conicClusterFirstNumerator d1 d2 t * dinv - 1) := by
  calc
    _ = (conicClusterSecondNumerator d1 d2 t - conicClusterDenominator d1 d2 t) *
        dinv := by rw [sub_mul, hD]
    _ = t * ((conicClusterFirstNumerator d1 d2 t -
        conicClusterDenominator d1 d2 t) * dinv) := by
      unfold conicClusterFirstNumerator conicClusterSecondNumerator conicClusterDenominator
      ring
    _ = _ := by rw [sub_mul, hD]

/-- A square-only unit gate supplies the inverse of h1-1 for every root sign. -/
theorem conic_cluster_square_gate_inverse (h s : R)
    (hs : (h ^ 2 - 1) * s = 1) :
    (h - 1) * ((h + 1) * s) = 1 := by
  calc
    _ = (h ^ 2 - 1) * s := by ring
    _ = 1 := hs

/-- A line equation and the displayed inverse recover the unique parameter. -/
theorem conic_cluster_parameter_recovery (h1 h2 t j : R)
    (hline : h2 - 1 = t * (h1 - 1)) (hj : (h1 - 1) * j = 1) :
    (h2 - 1) * j = t := by
  rw [hline, mul_assoc, hj, mul_one]

/-- Two chart parameters producing the same eligible point must coincide. -/
theorem conic_cluster_parameter_unique (h1 h2 t u j : R)
    (ht : h2 - 1 = t * (h1 - 1)) (hu : h2 - 1 = u * (h1 - 1))
    (hj : (h1 - 1) * j = 1) : t = u := by
  exact (conic_cluster_parameter_recovery h1 h2 t j ht hj).symm.trans
    (conic_cluster_parameter_recovery h1 h2 u j hu hj)

/-- An arbitrary conic point reconstructs the two numerator equations using
only the actual inverse of h1-1. No integral-domain cancellation is used. -/
theorem conic_cluster_point_numerators (d1 d2 h1 h2 t j : R)
    (hc : d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2)
    (hline : h2 - 1 = t * (h1 - 1)) (hj : (h1 - 1) * j = 1) :
    conicClusterDenominator d1 d2 t * h1 = conicClusterFirstNumerator d1 d2 t ∧
      conicClusterDenominator d1 d2 t * h2 = conicClusterSecondNumerator d1 d2 t := by
  have hh2 : h2 = 1 + t * (h1 - 1) := by linear_combination hline
  have hpoly : (h1 - 1) * (conicClusterDenominator d1 d2 t * (h1 - 1) +
      2 * (d1 * t - d2)) = 0 := by
    calc
      _ = d1 * h2 ^ 2 - d2 * h1 ^ 2 - (d1 - d2) := by
        rw [hh2]
        unfold conicClusterDenominator
        ring
      _ = 0 := by rw [hc]; ring
  have hinner : conicClusterDenominator d1 d2 t * (h1 - 1) +
      2 * (d1 * t - d2) = 0 := by
    calc
      _ = ((h1 - 1) * j) * (conicClusterDenominator d1 d2 t * (h1 - 1) +
          2 * (d1 * t - d2)) := by rw [hj, one_mul]
      _ = j * ((h1 - 1) * (conicClusterDenominator d1 d2 t * (h1 - 1) +
          2 * (d1 * t - d2))) := by ring
      _ = 0 := by rw [hpoly, mul_zero]
  have hfirst : conicClusterDenominator d1 d2 t * h1 =
      conicClusterFirstNumerator d1 d2 t := by
    apply sub_eq_zero.mp
    calc
      _ = conicClusterDenominator d1 d2 t * (h1 - 1) +
          2 * (d1 * t - d2) := by
        unfold conicClusterFirstNumerator conicClusterDenominator
        ring
      _ = 0 := hinner
  refine ⟨hfirst, ?_⟩
  apply sub_eq_zero.mp
  calc
    _ = t * (conicClusterDenominator d1 d2 t * h1 -
        conicClusterFirstNumerator d1 d2 t) := by
      rw [hh2]
      unfold conicClusterFirstNumerator conicClusterSecondNumerator conicClusterDenominator
      ring
    _ = 0 := by rw [hfirst]; ring

/-- With an actual denominator inverse the reconstructed numerators recover
both original coordinates over the commutative ring. -/
theorem conic_cluster_point_coordinates (d1 d2 h1 h2 t j dinv : R)
    (hc : d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2)
    (hline : h2 - 1 = t * (h1 - 1)) (hj : (h1 - 1) * j = 1)
    (hD : conicClusterDenominator d1 d2 t * dinv = 1) :
    h1 = conicClusterFirstNumerator d1 d2 t * dinv ∧
      h2 = conicClusterSecondNumerator d1 d2 t * dinv := by
  have hn := conic_cluster_point_numerators d1 d2 h1 h2 t j hc hline hj
  constructor
  · calc
      h1 = (conicClusterDenominator d1 d2 t * dinv) * h1 := by rw [hD, one_mul]
      _ = (conicClusterDenominator d1 d2 t * h1) * dinv := by ring
      _ = _ := by rw [hn.1]
  · calc
      h2 = (conicClusterDenominator d1 d2 t * dinv) * h2 := by rw [hD, one_mul]
      _ = (conicClusterDenominator d1 d2 t * h2) * dinv := by ring
      _ = _ := by rw [hn.2]

/-- The base v is reconstructed from a square-only gate, and both shifted
root equations follow from the conic. -/
theorem conic_cluster_base_compatibility (d1 d2 h1 h2 s : R)
    (hc : d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2)
    (hs : (h1 ^ 2 - 1) * s = 1) :
    d1 = (d1 * s) * (h1 ^ 2 - 1) ∧
      d2 = (d1 * s) * (h2 ^ 2 - 1) := by
  have hcross : d1 * (h2 ^ 2 - 1) = d2 * (h1 ^ 2 - 1) := by
    linear_combination hc
  constructor
  · calc
      d1 = d1 * ((h1 ^ 2 - 1) * s) := by rw [hs, mul_one]
      _ = _ := by ring
  · symm
    calc
      _ = (d1 * (h2 ^ 2 - 1)) * s := by ring
      _ = (d2 * (h1 ^ 2 - 1)) * s := by rw [hcross]
      _ = d2 := by rw [mul_assoc, hs, mul_one]

/-- Literal shifted-root equations, without silently dividing by v. -/
theorem conic_cluster_shifted_roots (d1 d2 h1 h2 s : R)
    (hc : d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2)
    (hs : (h1 ^ 2 - 1) * s = 1) :
    (d1 * s) * h1 ^ 2 = d1 * s + d1 ∧
      (d1 * s) * h2 ^ 2 = d1 * s + d2 := by
  have hh := conic_cluster_base_compatibility d1 d2 h1 h2 s hc hs
  constructor
  · linear_combination -hh.1
  · linear_combination -hh.2

/-- The reconstructed base is unique among values satisfying the first root equation. -/
theorem conic_cluster_base_unique (d1 h1 v s : R)
    (hv : d1 = v * (h1 ^ 2 - 1)) (hs : (h1 ^ 2 - 1) * s = 1) :
    v = d1 * s := by
  rw [hv, mul_assoc, hs, mul_one]

/-- The exact denominator identity which prices all chart inversions. -/
theorem conic_cluster_denominator_identity (d1 d2 h1 h2 v t j : R)
    (h1v : d1 = v * (h1 ^ 2 - 1)) (h2v : d2 = v * (h2 ^ 2 - 1))
    (hline : h2 - 1 = t * (h1 - 1)) (hj : (h1 - 1) * j = 1) :
    conicClusterDenominator d1 d2 t = 2 * v * (h2 - 1) * (h2 - h1) * j := by
  have hscaled : conicClusterDenominator d1 d2 t * (h1 - 1) =
      2 * v * (h2 - 1) * (h2 - h1) := by
    calc
      _ = v * (h1 + 1) * (t * (h1 - 1)) ^ 2 -
          v * (h2 - 1) * (h2 + 1) * (h1 - 1) := by
        rw [conicClusterDenominator, h1v, h2v]
        ring
      _ = _ := by rw [← hline]; ring
  calc
    _ = conicClusterDenominator d1 d2 t * ((h1 - 1) * j) := by rw [hj, mul_one]
    _ = (conicClusterDenominator d1 d2 t * (h1 - 1)) * j := by ring
    _ = _ := by rw [hscaled]

/-- An explicit product of certified inverses is the denominator inverse. -/
theorem conic_cluster_denominator_inverse (d1 d2 h1 h2 v t j twoi vi h2i diffi : R)
    (hden : conicClusterDenominator d1 d2 t =
      2 * v * (h2 - 1) * (h2 - h1) * j)
    (hj : (h1 - 1) * j = 1) (htwo : (2 : R) * twoi = 1)
    (hv : v * vi = 1) (h2inv : (h2 - 1) * h2i = 1)
    (hdiff : (h2 - h1) * diffi = 1) :
    conicClusterDenominator d1 d2 t *
      (twoi * vi * h2i * diffi * (h1 - 1)) = 1 := by
  rw [hden]
  calc
    _ = (2 * twoi) * (v * vi) * ((h2 - 1) * h2i) *
        ((h2 - h1) * diffi) * ((h1 - 1) * j) := by ring
    _ = 1 := by rw [htwo, hv, h2inv, hdiff, hj]; ring

/-- Published shifted labels and any chosen roots of their squares satisfy
the same weighted conic, using only the actual inverse of the base. -/
theorem conic_cluster_root_square_compatibility (d1 d2 v u1 u2 vi h1 h2 : R)
    (hv : v * vi = 1) (hu1 : u1 = v + d1) (hu2 : u2 = v + d2)
    (hroot1 : h1 ^ 2 = u1 * vi) (hroot2 : h2 ^ 2 = u2 * vi) :
    d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2 := by
  rw [hroot1, hroot2, hu1, hu2]
  calc
    _ = (d1 - d2) * (v * vi) := by ring
    _ = _ := by rw [hv, mul_one]

/-- Full inverse-chart certificate derived from the square-only unit gate
and the three acquired difference inverses. All returned inverses are literal. -/
theorem conic_cluster_point_reconstruction (d1 d2 h1 h2 s d1i d2i ddi twoi : R)
    (hc : d1 * h2 ^ 2 - d2 * h1 ^ 2 = d1 - d2)
    (hs : (h1 ^ 2 - 1) * s = 1)
    (hd1 : d1 * d1i = 1) (hd2 : d2 * d2i = 1)
    (hdd : (d1 - d2) * ddi = 1) (htwo : (2 : R) * twoi = 1) :
    let v := d1 * s
    let j := (h1 + 1) * s
    let t := (h2 - 1) * j
    let vi := (h1 ^ 2 - 1) * d1i
    let h2i := (h2 + 1) * v * d2i
    let diffi := -v * (h2 + h1) * ddi
    let dinv := twoi * vi * h2i * diffi * (h1 - 1)
    (h1 - 1) * j = 1 ∧ v * vi = 1 ∧
      conicClusterDenominator d1 d2 t * dinv = 1 ∧
      h1 = conicClusterFirstNumerator d1 d2 t * dinv ∧
      h2 = conicClusterSecondNumerator d1 d2 t * dinv := by
  dsimp only
  let v := d1 * s
  let j := (h1 + 1) * s
  let t := (h2 - 1) * j
  let vi := (h1 ^ 2 - 1) * d1i
  let h2i := (h2 + 1) * v * d2i
  let diffi := -v * (h2 + h1) * ddi
  let dinv := twoi * vi * h2i * diffi * (h1 - 1)
  have hh := conic_cluster_base_compatibility d1 d2 h1 h2 s hc hs
  have hj : (h1 - 1) * j = 1 := conic_cluster_square_gate_inverse h1 s hs
  have hv : v * vi = 1 := by
    change (d1 * s) * ((h1 ^ 2 - 1) * d1i) = 1
    calc
      _ = (d1 * d1i) * ((h1 ^ 2 - 1) * s) := by ring
      _ = 1 := by rw [hd1, hs]; ring
  have h2inv : (h2 - 1) * h2i = 1 := by
    change (h2 - 1) * ((h2 + 1) * v * d2i) = 1
    calc
      _ = (v * (h2 ^ 2 - 1)) * d2i := by ring
      _ = 1 := by rw [← hh.2, hd2]
  have hdiff : (h2 - h1) * diffi = 1 := by
    change (h2 - h1) * (-v * (h2 + h1) * ddi) = 1
    calc
      _ = (v * (h1 ^ 2 - 1) - v * (h2 ^ 2 - 1)) * ddi := by ring
      _ = 1 := by rw [← hh.1, ← hh.2, hdd]
  have hline : h2 - 1 = t * (h1 - 1) := by
    change h2 - 1 = ((h2 - 1) * j) * (h1 - 1)
    calc
      _ = (h2 - 1) * ((h1 - 1) * j) := by rw [hj, mul_one]
      _ = _ := by ring
  have hden := conic_cluster_denominator_identity d1 d2 h1 h2 v t j
    hh.1 hh.2 hline hj
  have hD : conicClusterDenominator d1 d2 t * dinv = 1 :=
    conic_cluster_denominator_inverse d1 d2 h1 h2 v t j twoi vi h2i diffi
      hden hj htwo hv h2inv hdiff
  have hcoords := conic_cluster_point_coordinates d1 d2 h1 h2 t j dinv hc hline hj hD
  exact ⟨hj, hv, hD, hcoords.1, hcoords.2⟩

end

#print axioms conic_cluster_numerator_identity
#print axioms conic_cluster_forward_equation
#print axioms conic_cluster_forward_line
#print axioms conic_cluster_square_gate_inverse
#print axioms conic_cluster_parameter_recovery
#print axioms conic_cluster_parameter_unique
#print axioms conic_cluster_point_numerators
#print axioms conic_cluster_point_coordinates
#print axioms conic_cluster_base_compatibility
#print axioms conic_cluster_shifted_roots
#print axioms conic_cluster_base_unique
#print axioms conic_cluster_denominator_identity
#print axioms conic_cluster_denominator_inverse
#print axioms conic_cluster_root_square_compatibility
#print axioms conic_cluster_point_reconstruction

end SemiprimeDiscussion
