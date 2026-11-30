import Wimmelbilder.OddOrderCharacterCount

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite commutative-ring and combinatorial identities for the 32-fold
rational prescribed-point curve source, its explicit membership in `2E`,
its general 2-torsion pre-halving witness, its three sign-flipping fiber
involutions (`σ1`, `σ2`, `σ3`), all `2`-Sylow doubling-ladder square-root
readouts, and the non-independent symmetric-difference/union capture identity.

This companion is checked separately from the registered umbrella; its
verification receipt is recorded in the accompanying formalization note.
Finite-field orbit counting,
Hasse surjectivity, and probability/complexity bounds remain ordinary proofs in
`notes/full-two-sylow-annihilator-capture.md`. -/

/-- The rational circle parameterization satisfies `1 - (2t/(1+t^2))^2 = ((1-t^2)/(1+t^2))^2`. -/
theorem two_sylow_circle_identity {R : Type*} [CommRing R]
    (t z : R) (hz : (1 + t ^ 2) * z = 1) :
    1 - (2 * t * z) ^ 2 = ((1 - t ^ 2) * z) ^ 2 := by
  calc
    1 - (2 * t * z) ^ 2 = ((1 + t ^ 2) * z) ^ 2 - (2 * t * z) ^ 2 := by
      rw [hz]; ring
    _ = ((1 - t ^ 2) * z) ^ 2 := by ring

/-- The constructed public point `(h1^2, Y0)` lies on `y^2 = x^3 + A x^2 + B x`. -/
theorem two_sylow_prescribed_curve_point {R : Type*} [CommRing R]
    (h1 t1 t2 z1 z2 : R)
    (hz1 : (1 + t1 ^ 2) * z1 = 1)
    (hz2 : (1 + t2 ^ 2) * z2 = 1) :
    let r0 := h1 ^ 2
    let s := 2 * t1 * z1
    let r := 2 * t2 * z2
    let y0 := h1 ^ 3 * ((1 - t1 ^ 2) * z1) * ((1 - t2 ^ 2) * z2)
    let a := -r0 * (s ^ 2 + r ^ 2)
    let b := r0 ^ 2 * s ^ 2 * r ^ 2
    y0 ^ 2 = oddCertificateCurve a b r0 := by
  have hs := two_sylow_circle_identity t1 z1 hz1
  have hr := two_sylow_circle_identity t2 z2 hz2
  dsimp [oddCertificateCurve]
  calc
    (h1 ^ 3 * ((1 - t1 ^ 2) * z1) * ((1 - t2 ^ 2) * z2)) ^ 2 =
        h1 ^ 6 * ((1 - t1 ^ 2) * z1) ^ 2 * ((1 - t2 ^ 2) * z2) ^ 2 := by ring
    _ = h1 ^ 6 * (1 - (2 * t1 * z1) ^ 2) * (1 - (2 * t2 * z2) ^ 2) := by
      rw [← hs, ← hr]
    _ = (h1 ^ 2) ^ 3 + -(h1 ^ 2 * ((2 * t1 * z1) ^ 2 + (2 * t2 * z2) ^ 2)) * (h1 ^ 2) ^ 2 +
        (h1 ^ 2) ^ 2 * (2 * t1 * z1) ^ 2 * (2 * t2 * z2) ^ 2 * h1 ^ 2 := by ring
    _ = _ := by ring

/-- Both `B` and the quadratic discriminant `A^2 - 4B` are explicit squares. -/
theorem two_sylow_constant_and_discriminant_squares {R : Type*} [CommRing R]
    (r0 s r : R) :
    r0 ^ 2 * s ^ 2 * r ^ 2 = (r0 * s * r) ^ 2 ∧
      (-r0 * (s ^ 2 + r ^ 2)) ^ 2 - 4 * (r0 ^ 2 * s ^ 2 * r ^ 2) =
        (r0 * (s ^ 2 - r ^ 2)) ^ 2 := by
  constructor <;> ring

/-- Exact factorization of `s^2 - r^2` isolating the four excluded values `±t1, ±t1⁻¹`. -/
theorem two_sylow_discriminant_factored {R : Type*} [CommRing R]
    (t1 t2 z1 z2 : R)
    (hz1 : (1 + t1 ^ 2) * z1 = 1)
    (hz2 : (1 + t2 ^ 2) * z2 = 1) :
    (2 * t1 * z1) ^ 2 - (2 * t2 * z2) ^ 2 =
      4 * (t1 - t2) * (t1 + t2) * (1 - t1 * t2) * (1 + t1 * t2) * z1 ^ 2 * z2 ^ 2 := by
  calc
    (2 * t1 * z1) ^ 2 - (2 * t2 * z2) ^ 2 =
        (2 * t1 * z1) ^ 2 * ((1 + t2 ^ 2) * z2) ^ 2 -
          (2 * t2 * z2) ^ 2 * ((1 + t1 ^ 2) * z1) ^ 2 := by
      rw [hz1, hz2]; ring
    _ = 4 * (t1 - t2) * (t1 + t2) * (1 - t1 * t2) * (1 + t1 * t2) * z1 ^ 2 * z2 ^ 2 := by
      ring

/-- Explicit pre-halving witness `Q0 = (u0, v0)` proving `Q0 ∈ E` and `[2]Q0 = (w1^2, w1*w2*w3)`. -/
theorem two_sylow_explicit_prehalving {R : Type*} [CommRing R]
    (w1 w2 w3 z : R) :
    let e2 := w1 ^ 2 - w2 ^ 2
    let e3 := w1 ^ 2 - w3 ^ 2
    let a := -(e2 + e3)
    let b := e2 * e3
    let u0 := w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3
    let v0 := (w1 + w2) * (w1 + w3) * (w2 + w3)
    v0 ^ 2 = oddCertificateCurve a b u0 ∧
      (2 * v0 * z = 1 →
        ((3 * u0 ^ 2 + 2 * a * u0 + b) * z) ^ 2 - a - 2 * u0 = w1 ^ 2 ∧
          ((3 * u0 ^ 2 + 2 * a * u0 + b) * z) * (u0 - w1 ^ 2) - v0 = w1 * w2 * w3) := by
  dsimp [oddCertificateCurve]
  refine ⟨by ring, ?_⟩
  intro hz
  have hub : (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 -
      (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2) =
      2 * w1 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) := by ring
  have hv2 : ((w1 + w2) * (w1 + w3) * (w2 + w3)) ^ 2 =
      (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 3 +
        -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) *
          (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 +
        (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2) *
          (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) := by ring
  have hx := odd_certificate_doubling_square
    (-((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)))
    ((w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2))
    (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3)
    ((w1 + w2) * (w1 + w3) * (w2 + w3))
    z hv2 hz
  constructor
  · calc
      ((3 * (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 +
            2 * -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) *
              (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) +
            (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2)) * z) ^ 2 -
          -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) -
          2 * (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) =
          (((w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 -
              (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2)) * z) ^ 2 := hx
      _ = (2 * w1 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * z) ^ 2 := by rw [hub]
      _ = w1 ^ 2 * (2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * z) ^ 2 := by ring
      _ = w1 ^ 2 := by rw [hz]; ring
  · have hy_num : (3 * (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 +
          2 * -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) *
            (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) +
          (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2)) *
        ((w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) - w1 ^ 2) =
        2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) ^ 2 +
          2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * (w1 * w2 * w3) := by ring
    calc
      ((3 * (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 +
            2 * -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) *
              (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) +
            (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2)) * z) *
          ((w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) - w1 ^ 2) -
          (w1 + w2) * (w1 + w3) * (w2 + w3) =
          ((3 * (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) ^ 2 +
              2 * -((w1 ^ 2 - w2 ^ 2) + (w1 ^ 2 - w3 ^ 2)) *
                (w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) +
              (w1 ^ 2 - w2 ^ 2) * (w1 ^ 2 - w3 ^ 2)) *
            ((w1 ^ 2 + w1 * w2 + w1 * w3 + w2 * w3) - w1 ^ 2)) * z -
            (w1 + w2) * (w1 + w3) * (w2 + w3) := by ring
      _ = (2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) ^ 2 +
            2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * (w1 * w2 * w3)) * z -
            (w1 + w2) * (w1 + w3) * (w2 + w3) := by rw [hy_num]
      _ = ((w1 + w2) * (w1 + w3) * (w2 + w3)) *
            (2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * z - 1) +
            (w1 * w2 * w3) * (2 * ((w1 + w2) * (w1 + w3) * (w2 + w3)) * z) := by ring
      _ = w1 * w2 * w3 := by rw [hz]; ring

/-- Coordinate witness `Q* = (e1 + z2*z3, z2*z3*(z2+z3))` doubling to `(e1, 0)`
when the displayed tangent denominator is invertible. The ordinary proof uses
distinct roots over an odd field to interpret this as exact order four. -/
theorem two_sylow_torsion_prehalving {R : Type*} [CommRing R]
    (e1 z2 z3 z : R) :
    let e2 := e1 - z2 ^ 2
    let e3 := e1 - z3 ^ 2
    let c2 := -(e1 + e2 + e3)
    let c4 := e1 * e2 + e1 * e3 + e2 * e3
    let u := e1 + z2 * z3
    let v := z2 * z3 * (z2 + z3)
    v ^ 2 = (u - e1) * (u - e2) * (u - e3) ∧
      (2 * v * z = 1 →
        ((3 * u ^ 2 + 2 * c2 * u + c4) * z) ^ 2 - c2 - 2 * u = e1 ∧
          ((3 * u ^ 2 + 2 * c2 * u + c4) * z) * (u - e1) - v = 0) := by
  dsimp
  refine ⟨by ring, ?_⟩
  intro hz
  have hslope : (3 * (e1 + z2 * z3) ^ 2 +
        2 * -(e1 + (e1 - z2 ^ 2) + (e1 - z3 ^ 2)) * (e1 + z2 * z3) +
        (e1 * (e1 - z2 ^ 2) + e1 * (e1 - z3 ^ 2) + (e1 - z2 ^ 2) * (e1 - z3 ^ 2))) * z =
      z2 + z3 := by
    have hnum : 3 * (e1 + z2 * z3) ^ 2 +
          2 * -(e1 + (e1 - z2 ^ 2) + (e1 - z3 ^ 2)) * (e1 + z2 * z3) +
          (e1 * (e1 - z2 ^ 2) + e1 * (e1 - z3 ^ 2) + (e1 - z2 ^ 2) * (e1 - z3 ^ 2)) =
        2 * (z2 * z3 * (z2 + z3)) * (z2 + z3) := by ring
    calc
      (3 * (e1 + z2 * z3) ^ 2 +
            2 * -(e1 + (e1 - z2 ^ 2) + (e1 - z3 ^ 2)) * (e1 + z2 * z3) +
            (e1 * (e1 - z2 ^ 2) + e1 * (e1 - z3 ^ 2) + (e1 - z2 ^ 2) * (e1 - z3 ^ 2))) * z =
          (2 * (z2 * z3 * (z2 + z3)) * (z2 + z3)) * z := by rw [hnum]
      _ = (z2 + z3) * (2 * (z2 * z3 * (z2 + z3)) * z) := by ring
      _ = z2 + z3 := by rw [hz]; ring
  rw [hslope]
  constructor <;> ring

/-- Involution `σ1: (h1, t1) ↦ (-h1, t1⁻¹)` preserves `R, s, Y0` while negating `h1`. -/
theorem two_sylow_involution_sigma1 {R : Type*} [CommRing R]
    (h1 t1 it1 z1 z1' u2 : R)
    (hit1 : t1 * it1 = 1)
    (hz1 : (1 + t1 ^ 2) * z1 = 1)
    (hz1' : (1 + it1 ^ 2) * z1' = 1) :
    (-h1) ^ 2 = h1 ^ 2 ∧
      2 * it1 * z1' = 2 * t1 * z1 ∧
      (-h1) ^ 3 * ((1 - it1 ^ 2) * z1') * u2 =
        h1 ^ 3 * ((1 - t1 ^ 2) * z1) * u2 := by
  have hz_rel : z1' = t1 ^ 2 * z1 := by
    calc
      z1' = z1' * ((1 + t1 ^ 2) * z1) := by rw [hz1]; ring
      _ = ((t1 * it1) ^ 2 + t1 ^ 2) * z1' * z1 := by rw [hit1]; ring
      _ = t1 ^ 2 * ((1 + it1 ^ 2) * z1') * z1 := by ring
      _ = t1 ^ 2 * z1 := by rw [hz1']; ring
  refine ⟨by ring, ?_, ?_⟩
  · calc
      2 * it1 * z1' = 2 * it1 * (t1 ^ 2 * z1) := by rw [hz_rel]
      _ = 2 * (t1 * it1) * t1 * z1 := by ring
      _ = 2 * t1 * z1 := by rw [hit1]; ring
  · have hu_rel : (1 - it1 ^ 2) * z1' = -((1 - t1 ^ 2) * z1) := by
      calc
        (1 - it1 ^ 2) * z1' = (1 - it1 ^ 2) * (t1 ^ 2 * z1) := by rw [hz_rel]
        _ = (t1 ^ 2 - (t1 * it1) ^ 2) * z1 := by ring
        _ = -((1 - t1 ^ 2) * z1) := by rw [hit1]; ring
    rw [hu_rel]
    ring

/-- Involution `σ2: t1 ↦ -t1` preserves `R, Y0, A, B` while negating `hB` and `hB/h1`. -/
theorem two_sylow_involution_sigma2 {R : Type*} [CommRing R]
    (h1 t1 z1 r u2 : R) :
    let r0 := h1 ^ 2
    let s := 2 * t1 * z1
    let s' := 2 * (-t1) * z1
    h1 ^ 3 * ((1 - (-t1) ^ 2) * z1) * u2 = h1 ^ 3 * ((1 - t1 ^ 2) * z1) * u2 ∧
      -r0 * (s' ^ 2 + r ^ 2) = -r0 * (s ^ 2 + r ^ 2) ∧
      r0 ^ 2 * s' ^ 2 * r ^ 2 = r0 ^ 2 * s ^ 2 * r ^ 2 ∧
      r0 * s' * r = -(r0 * s * r) ∧
      h1 * s' * r = -(h1 * s * r) := by
  dsimp
  refine ⟨by ring, by ring, by ring, by ring, by ring⟩

/-- Involution `σ3: (t1, t2) ↦ (t2, t1)` preserves `R, Y0, A, B` while negating `hΔ`. -/
theorem two_sylow_involution_sigma3 {R : Type*} [CommRing R]
    (h1 s r u1 u2 : R) :
    let r0 := h1 ^ 2
    h1 ^ 3 * u2 * u1 = h1 ^ 3 * u1 * u2 ∧
      -r0 * (r ^ 2 + s ^ 2) = -r0 * (s ^ 2 + r ^ 2) ∧
      r0 ^ 2 * r ^ 2 * s ^ 2 = r0 ^ 2 * s ^ 2 * r ^ 2 ∧
      r0 * (r ^ 2 - s ^ 2) = -(r0 * (s ^ 2 - r ^ 2)) := by
  dsimp
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- Any nonzero `2`-torsion root `x^2 + A x + B = 0` yields a square root `2x + A` of `A^2 - 4B`. -/
theorem two_sylow_nonzero_torsion_discriminant_root {R : Type*} [CommRing R]
    (a b x : R) (hx : x ^ 2 + a * x + b = 0) :
    (2 * x + a) ^ 2 = a ^ 2 - 4 * b := by
  calc
    (2 * x + a) ^ 2 = 4 * (x ^ 2 + a * x + b) + (a ^ 2 - 4 * b) := by ring
    _ = a ^ 2 - 4 * b := by rw [hx]; ring

/-- At `e ≥ 2` on `(0,0)`, doubling `C_{e-2} = (u, v)` to `(0,0)` forces `(u^2 - B)^2 = 0`. -/
theorem two_sylow_zero_torsion_predecessor {R : Type*} [CommRing R]
    (a b u v z : R)
    (hy : v ^ 2 = oddCertificateCurve a b u)
    (hz : 2 * v * z = 1)
    (hx0 : ((3 * u ^ 2 + 2 * a * u + b) * z) ^ 2 - a - 2 * u = 0) :
    (u ^ 2 - b) ^ 2 = 0 := by
  have hd := odd_certificate_doubling_square a b u v z hy hz
  have hsq : ((u ^ 2 - b) * z) ^ 2 = 0 := by rw [← hd, hx0]
  calc
    (u ^ 2 - b) ^ 2 = (u ^ 2 - b) ^ 2 * (2 * v * z) ^ 2 := by rw [hz]; ring
    _ = (2 * v) ^ 2 * ((u ^ 2 - b) * z) ^ 2 := by ring
    _ = 0 := by rw [hsq]; ring

/-- At `e = 1` on `(0,0)`, doubling a half-point of `P + (0,0)` recovers a root of `B / R`. -/
theorem two_sylow_shifted_zero_torsion_readout {R : Type*} [CommRing R]
    (a b r0 zr u' v' zv : R)
    (hcur : v' ^ 2 = oddCertificateCurve a b u')
    (hzv : 2 * v' * zv = 1)
    (hzr : r0 * zr = 1)
    (hdouble : ((3 * u' ^ 2 + 2 * a * u' + b) * zv) ^ 2 - a - 2 * u' = b * zr) :
    (((u' ^ 2 - b) * zv) * r0) ^ 2 = b * r0 := by
  have hd := odd_certificate_doubling_square a b u' v' zv hcur hzv
  have hsq : ((u' ^ 2 - b) * zv) ^ 2 = b * zr := by rw [← hd, hdouble]
  calc
    (((u' ^ 2 - b) * zv) * r0) ^ 2 = ((u' ^ 2 - b) * zv) ^ 2 * r0 ^ 2 := by ring
    _ = (b * zr) * r0 ^ 2 := by rw [hsq]
    _ = b * r0 * (r0 * zr) := by ring
    _ = b * r0 := by rw [hzr]; ring

private theorem union_capture_indicator (u v : ℤ)
    (hu : u = 0 ∨ u = 1)
    (hv : v = 0 ∨ v = 1) :
    2 * (if (u = 1 ∧ v = 0) ∨ (u = 0 ∧ v = 1) then (1 : ℤ) else 0) +
        (if u = 1 ∧ v = 1 then (1 : ℤ) else 0) =
      (if u = 1 ∨ v = 1 then (1 : ℤ) else 0) +
        (if (u = 1 ∧ v = 0) ∨ (u = 0 ∧ v = 1) then (1 : ℤ) else 0) := by
  rcases hu with hu | hu <;>
    rcases hv with hv | hv <;>
    subst u <;> subst v <;> norm_num

/-- Non-independent finite union identity `2|S_p Δ S_q| + |S_p ∩ S_q| = |S_p ∪ S_q| + |S_p Δ S_q|`. -/
theorem two_sylow_union_capture_count {I : Type*}
    (s : Finset I) (sp sq : I → ℤ)
    (hp : ∀ i ∈ s, sp i = 0 ∨ sp i = 1)
    (hq : ∀ i ∈ s, sq i = 0 ∨ sq i = 1) :
    2 * ((s.filter (fun i => (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1))).card : ℤ) +
        ((s.filter (fun i => sp i = 1 ∧ sq i = 1)).card : ℤ) =
      ((s.filter (fun i => sp i = 1 ∨ sq i = 1)).card : ℤ) +
        ((s.filter (fun i => (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1))).card : ℤ) := by
  classical
  have hxor : (∑ i ∈ s, if (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1) then (1 : ℤ) else 0) =
      ((s.filter (fun i => (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1))).card : ℤ) := by simp
  have hand : (∑ i ∈ s, if sp i = 1 ∧ sq i = 1 then (1 : ℤ) else 0) =
      ((s.filter (fun i => sp i = 1 ∧ sq i = 1)).card : ℤ) := by simp
  have hor : (∑ i ∈ s, if sp i = 1 ∨ sq i = 1 then (1 : ℤ) else 0) =
      ((s.filter (fun i => sp i = 1 ∨ sq i = 1)).card : ℤ) := by simp
  have hsum : (∑ i ∈ s,
        (2 * (if (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1) then (1 : ℤ) else 0) +
          (if sp i = 1 ∧ sq i = 1 then (1 : ℤ) else 0))) =
      ∑ i ∈ s,
        ((if sp i = 1 ∨ sq i = 1 then (1 : ℤ) else 0) +
          (if (sp i = 1 ∧ sq i = 0) ∨ (sp i = 0 ∧ sq i = 1) then (1 : ℤ) else 0)) := by
    apply Finset.sum_congr rfl
    intro i hi
    exact union_capture_indicator (sp i) (sq i) (hp i hi) (hq i hi)
  simpa only [Finset.sum_add_distrib, ← Finset.mul_sum, hxor, hand, hor] using hsum

#print axioms two_sylow_circle_identity
#print axioms two_sylow_prescribed_curve_point
#print axioms two_sylow_constant_and_discriminant_squares
#print axioms two_sylow_discriminant_factored
#print axioms two_sylow_explicit_prehalving
#print axioms two_sylow_torsion_prehalving
#print axioms two_sylow_involution_sigma1
#print axioms two_sylow_involution_sigma2
#print axioms two_sylow_involution_sigma3
#print axioms two_sylow_nonzero_torsion_discriminant_root
#print axioms two_sylow_zero_torsion_predecessor
#print axioms two_sylow_shifted_zero_torsion_readout
#print axioms two_sylow_union_capture_count

end SemiprimeDiscussion
