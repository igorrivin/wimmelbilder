# Checked polynomial inverses for normalized units

[`NormalizedRatioUnits.lean`](../formalization/Wimmelbilder/NormalizedRatioUnits.lean)
checks seven statements over an arbitrary commutative ring. They apply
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

The [complete quadratic catalogue](complete-normalized-quadratic-atoms.md)
uses three further statements. A catalogue numerator need not already
be a factor of the original completion product.

5. `normalized_offset_identity` derives

   $$
        (1-DA)R=Q-D(\ell+RA)
   $$

   from the actual difference identity $Q-R=\ell D$.
   In the catalogue, $R=L_0^2$, $Q=q_C$, $\ell=2$.
6. `normalized_coordinate_inverse` takes actual finite coordinate
   elements $b_i$, with $b_{i_0}=1$, the integer multiplication
   coordinates $ub_j=\sum_i M_{ij}b_i$, and an integer column
   $v$ satisfying $Mv=e_{i_0}$. By expanding and exchanging
   the literal finite sums, it proves

   $$
                         u\left(\sum_jv_jb_j\right)=1.
   $$

   The inverse-element equality is derived, not supplied. Linear
   independence of the coordinate elements is unnecessary for this
   finite implication.
7. `normalized_coordinate_isUnit` constructs the actual unit with
   the integral-coordinate inverse just proved.

The norm-resultant identity, automatic evenness of the catalogue
coefficients, norm $\pm1$, and acquisition of the inverse column
from an integer adjugate remain ordinary arguments. The finite core
uses the actual column certificate produced by that computation;
it does not assume the final unit conclusion.

The [source construction](normalized-helper-ratio-source.md) supplies
these polynomial identities for its seed and helper factors. Choosing
the integral coefficients, proving Eisenstein irreducibility, preserving
the conditional root law, acquiring relation lattices and bounding bit
work remain ordinary mathematics. No positive relation-rank or useful
source-rate assertion is formalized by this module.

The original cached Lean 4.35.0 check passed on its first attempt with the
unchanged 283-module umbrella. All four axiom reports list only
`propext` and `Quot.sound`. No numerical observation or fresh
dependency build was run.

The extended source passed its first changed-target check, session
12810, with the unchanged 285-module umbrella. The seven reports
contain only the standard axioms; the two coordinate statements
also use `Classical.choice`. The log is
`/private/tmp/wimmelbilder-normalized-catalogue-inverse-check.log`.
No warning, error, numerical observation or new dependency build
occurred in this extension check. The original four statements
and proofs are unchanged.
