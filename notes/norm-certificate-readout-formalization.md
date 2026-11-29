# Lean scope for direct norm-certificate readout

[NormCertificateReadout.lean](../formalization/Wimmelbilder/NormCertificateReadout.lean)
checks three finite arithmetic statements. They apply to the
[strict pair norm](pair-norm-completion.md) and to the weighted
form of the [bounded-cofactor certificate](bounded-norm-cofactor.md).

1. `norm_bezout_denominator_inverse` starts with actual elements of
   a commutative ring satisfying $a^2=qb^2$ and $au+bv=1$.
   It derives the literal inverse

   $$
                b(qbu^2+2auv+bv^2)=1.
   $$

   No field, reduced-ring or squarefree-modulus premise is used.
2. `norm_certificate_derivative` starts with the actual polynomial
   identity $EA^2-OB^2=HF$ and a supplied zero $F(x)=0$.
   It differentiates that identity and proves

   $$
   H(x)F'(x)=E'(x)A(x)^2+2E(x)A(x)A'(x)
             -O'(x)B(x)^2-2O(x)B(x)B'(x).
   $$

   The term $H'(x)F(x)$ vanishes by the supplied zero. No
   derivative formula or Bezout relation is assumed.
3. `norm_certificate_readout` uses that same polynomial identity,
   the zero, and actual inverses $E(x)e_i=1$ and
   $(H(x)F'(x))d_i=1$. It derives a concrete inverse $b_i$ with

   $$
             B(x)b_i=1,\qquad (A(x)b_i)^2=e_iO(x).
   $$

   The proof derives $A(x)^2=e_iO(x)B(x)^2$, constructs a Bezout
   relation from the full derivative, and applies the first theorem.
   It does not assume that $B(x)$ is a unit or supply the desired
   square root as an input.

All three statements hold over arbitrary commutative rings. For the
product norm use $E=1$ and $O=Q$. For a single ratio use
$E=q_C$ and $O=q_D$. The actual source has a unit derivative
modulo $N$ and unit image of $q_C$; the additional cofactor inverse
remains a genuine hypothesis of this direct readout.

The module does not construct a norm certificate, prove the
bounded-cofactor existence or uniqueness theorem, clear arbitrary
rational coefficient denominators, or acquire a cofactor inverse.
It does not claim that a canonical linear cofactor is a unit modulo
$N$. The existing field-root and derivative-multiplier readout
remain available when a direct cofactor inverse is unavailable.
All source-distribution, factor-extraction probability and bit-cost
arguments remain ordinary.

The first cached check, session 97933, stopped in the derivative
proof because the remaining first powers were not simplified.
Adding the explicit `pow_one` simplification changed no statement
or import. The corrected check, session 22471, passed the changed
target and the unchanged 294-module umbrella with exit zero and
no warnings. The first export reports only `propext`; the other
two report `propext`, `Classical.choice`, and `Quot.sound`.

Final source SHA-256:
`c3d7357d8d84620c70255e8937f5563eb2f8a65af1566822e75cb820be9718ff`.
The successful log is
`/private/tmp/wimmelbilder-norm-certificate-readout-final-check.log`,
SHA-256
`b1b21df7f2f6c661961ce248ae085978da8d2c7ae4020b7f24f82375ace19499`.
The first log is retained at
`/private/tmp/wimmelbilder-norm-certificate-readout-check.log`,
SHA-256
`6b494c9b0b2fcd5d5884ee569b7f9ef46424cf2421d1cec9eff1b659fa3bc52d`.

The checks used pinned Lean 4.35.0, the existing pinned package
artifacts and derivative overlay. No numerical experiment,
dependency download or fresh dependency build was performed.

After registration, the 295-module umbrella passed the umbrella-only
cached check with exit zero. The unchanged new proofs were not
rerun. The log is
`/private/tmp/wimmelbilder-stage344-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
