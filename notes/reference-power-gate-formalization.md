# Lean scope for the two reference powers

[ReferencePowerGate.lean](../formalization/Wimmelbilder/ReferencePowerGate.lean)
checks four finite statements used by the
[two-power construction](reference-power-gate.md).

1. `reference_power_unit_identity` proves the literal inverse and
   numerator identities when $q=l^2+2D$. In particular, the product
   of $1-DqA$ and $1+Dl^2A$ is $1-D^2A(2+l^2qA)$.
2. `reference_power_unit_at_zero` derives an actual `IsUnit` witness
   and the equation $(1-DqA)l^2=q$ at an actual zero of
   $2+l^2qA$. The inverse is displayed explicitly.
3. `reference_power_derivative_shift` differentiates the actual
   polynomials $2+L^4HG$ and $2+L^2HG$. At a point where
   $L=L'=1$ and $HG=-2$, their derivative values differ by $-4$.
4. `reference_power_gcd_gate` proves that $\gcd(b,N)=1$ when $N$
   is an odd integer, $N\mid a$, and $N\mid b-a+4$. Its proof
   supplies an explicit integer Bezout combination, without factoring
   $N$ or assuming the desired coprimality.

The first three statements hold over arbitrary commutative rings;
the last is an integer statement. They do not assert Eisenstein
irreducibility, the real-sign or dyadic square conditions, a random
source law, global square acquisition, or an expected running time.
Those are ordinary arguments in the linked construction and its
source notes. The statement about the integer gcd is the branch
needed when the first derivative vanishes modulo $N$; the other gcd
branches and their factor interpretation remain ordinary.

The first cached check, session 7082, stopped at an unavailable
`linear_combination` tactic in the final proof. Replacing that step
with explicit ring equalities required no additional dependency and
changed no statement. The revised check, session 23003, passed with
exit zero for the new target and the unchanged 290-module umbrella.
All four reports use only subsets of `propext`, `Classical.choice`,
and `Quot.sound`; the successful log has no warnings or admissions.

Source SHA-256:
`66eaba591e26c0e1e5c72ad9c5c5ac7b8d99154c517f89ec6224084400daa939`.
The successful log is
`/private/tmp/wimmelbilder-reference-power-gate-final-check.log`,
SHA-256
`e068b2bb9cfdb001e22fade4bd506e635a507a337d78ec4c01afb8a0c64030ac`.
The check used the pinned Lean 4.35.0 installation, existing pinned
packages and the existing derivative overlay. No numerical experiment,
dependency download or fresh dependency build was performed.

After registration, session 90926 checked the 291-module umbrella
alone with exit zero. The unchanged new target was not rerun.
The registration log is
`/private/tmp/wimmelbilder-stage339-registered-umbrella-check.log`.
