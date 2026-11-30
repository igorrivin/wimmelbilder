import Wimmelbilder.ConicCubicSource

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite arithmetic for a curve with a prescribed point and its
doubling square certificate. The elliptic group, odd-annihilator
acquisition and conditional saved-root law are not asserted here. -/

def oddCertificateCurve {R : Type*} [CommRing R] (a b x : R) : R :=
  x ^ 3 + a * x ^ 2 + b * x

/-- The publicly constructed coefficient gives the literal point (r,1). -/
theorem odd_certificate_prescribed_point {R : Type*} [CommRing R]
    (r a b : R) (hb : r * b = 1 - r ^ 3 - a * r ^ 2) :
    oddCertificateCurve a b r = 1 := by
  calc
    oddCertificateCurve a b r = r ^ 3 + a * r ^ 2 + r * b := by
      dsimp [oddCertificateCurve]; ring
    _ = 1 := by rw [hb]; ring

/-- The literal doubling abscissa is the displayed square whenever
the actual curve equation and inverse of 2y are supplied. -/
theorem odd_certificate_doubling_square {R : Type*} [CommRing R]
    (a b x y z : R) (hy : y ^ 2 = oddCertificateCurve a b x)
    (hz : 2 * y * z = 1) :
    ((3 * x ^ 2 + 2 * a * x + b) * z) ^ 2 - a - 2 * x =
      ((x ^ 2 - b) * z) ^ 2 := by
  have hpoly : (3 * x ^ 2 + 2 * a * x + b) ^ 2 =
      (x ^ 2 - b) ^ 2 + 4 * y ^ 2 * (a + 2 * x) := by
    rw [hy]
    dsimp [oddCertificateCurve]
    ring
  calc
    ((3 * x ^ 2 + 2 * a * x + b) * z) ^ 2 - a - 2 * x =
        (3 * x ^ 2 + 2 * a * x + b) ^ 2 * z ^ 2 - a - 2 * x := by ring
    _ = ((x ^ 2 - b) ^ 2 + 4 * y ^ 2 * (a + 2 * x)) * z ^ 2 - a - 2 * x := by
      rw [hpoly]
    _ = ((x ^ 2 - b) * z) ^ 2 + (a + 2 * x) * ((2 * y * z) ^ 2 - 1) := by ring
    _ = ((x ^ 2 - b) * z) ^ 2 := by rw [hz]; ring

#print axioms odd_certificate_prescribed_point
#print axioms odd_certificate_doubling_square

end SemiprimeDiscussion
