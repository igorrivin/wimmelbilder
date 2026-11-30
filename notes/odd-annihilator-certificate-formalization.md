# Finite identities for the odd-annihilator certificate

[OddAnnihilatorCertificate.lean](../formalization/Wimmelbilder/OddAnnihilatorCertificate.lean)
checks the two polynomial identities used in the
[odd-annihilator reader](odd-annihilator-square-certificate.md).
Both hold over an arbitrary commutative ring.

The export `odd_certificate_prescribed_point` derives
$r^3+Ar^2+Br=1$ from the acquired coefficient equation
$rB=1-r^3-Ar^2$. This verifies the literal point $(r,1)$.

The export `odd_certificate_doubling_square` uses
$y^2=x^3+Ax^2+Bx$ and an actual inverse $2yz=1$ to derive

$$
 ((3x^2+2Ax+B)z)^2-A-2x=((x^2-B)z)^2.
$$

It proves the numerator identity by ring normalization, then
substitutes the denominator inverse. The square-certificate
equality is a conclusion, not a premise.

Nonsingularity, the elliptic group law, the scalar computation,
the implication from an odd annihilator to a half-point, inverse
acquisition, the source and saved-root laws, and all complexity
and probability statements remain ordinary proofs. These exports
do not assert the existence or acquisition of an odd annihilator.

## Validation

Cached target check **57929** exited **0**, checking only the new
module and the unchanged 316-module umbrella with Lean 4.35.0
and the pinned local dependencies. The two reports are respectively
`[propext]` and `[propext, Quot.sound]`.
The saved log is `/private/tmp/wimmelbilder-odd-certificate-check.log`.
No dependency build, download or numerical observation was performed.
The module imports the already checked `ConicCubicSource`.

After registration as module 317, umbrella-only check **52722**
exited **0**, importing the existing checked artifacts. The log is
`/private/tmp/wimmelbilder-odd-certificate-umbrella-check.log`.
It did not recheck the target or build dependencies.
