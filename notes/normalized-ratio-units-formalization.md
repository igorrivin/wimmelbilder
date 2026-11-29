# Checked polynomial inverses for normalized units

[`NormalizedRatioUnits.lean`](../formalization/Wimmelbilder/NormalizedRatioUnits.lean)
checks four statements over an arbitrary commutative ring. They apply
directly in an integral polynomial quotient, including a number-field
order, without any ideal factorization or division operation.

Write $F=\ell+L_0L_iA$ and supply the actual identity
$L_i-L_0=\ell D$. Define

$$
                 U=1-DL_iA,\qquad V=1+DL_0A.
$$

1. `normalized_ratio_identities` derives both $UV=1-D^2AF$
   and $UL_0=L_i-DF$ from the displayed difference identity.
2. `normalized_ratio_at_zero` derives $UV=1$ and $UL_0=L_i$
   whenever the actual completion $F$ vanishes in the ring.
3. `normalized_ratio_isUnit` constructs a unit with value $U$
   and inverse $V$. Being a unit is a conclusion, not an input.
4. `normalized_ratio_specialization` proves that a ring map sending
   $L_0$ to one and $L_i$ to $r$ sends the acquired unit to $r$.

The [source construction](normalized-helper-ratio-source.md) supplies
these polynomial identities for its seed and helper factors. Choosing
the integral coefficients, proving Eisenstein irreducibility, preserving
the conditional root law, acquiring relation lattices and bounding bit
work remain ordinary mathematics. No positive relation-rank or useful
source-rate assertion is formalized by this module.

The cached Lean 4.35.0 check passed on its first attempt with the
unchanged 283-module umbrella. All four axiom reports list only
`propext` and `Quot.sound`. No numerical observation or fresh
dependency build was run.
