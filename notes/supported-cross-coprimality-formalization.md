# Simultaneous cross coprimality: finite formalization scope

The checked source is
[SupportedCrossCoprimality.lean](../formalization/Wimmelbilder/SupportedCrossCoprimality.lean).
It proves the integer coprimality step used in the
[two-supported exponent source](two-supported-exponent-source.md).
The argument begins with the actual cross differences and ends with
coprimality of the actual finite products and a computed inverse
coefficient. It does not assume the desired pair or product coprimality.

For integers $a,w,v$, the premise $w-v+1\mid a$ supplies an integer $k$
with $a=(w-v+1)k$. The first checked identity is

$$
 (1-aw+kw^2)(aw+1)-kw^2\bigl(a(v-1)+1\bigr)=1.
$$

This literal Bézout identity is proved over any commutative ring from
the displayed equality for $a$, including rings with zero divisors.
Its integer specialization proves

$$
                 \gcd(aw+1,\ a(v-1)+1)=1.
$$

For finite sets $S,T$, integer arrays $w_i,v_j$, and the hypotheses
$w_i-v_j+1\mid a$ for all $i\in S,j\in T$, induction on the actual
products then proves

$$
 \gcd\left(\prod_{i\in S}(aw_i+1),
           \prod_{j\in T}(a(v_j-1)+1)\right)=1.
$$

A further theorem derives the same conclusion from
$w_i-v_j+1\mid L$ for every cross pair and $L\mid a$. The common
multiple need not be least. Applying this with $S=T$ and the same array
on both sides proves the source's literal statement

$$
 b_i=aw_i+1,\qquad
 B=\prod_{i\in S}b_i,\qquad
 C=\prod_{i\in S}(b_i-a),\qquad
                         \gcd(B,C)=1.
$$

Finally, the checked source uses the actual extended-gcd coefficients
from `Int.gcdA` and `Int.gcdB`. With
$T=-\mathrm{gcdA}(B,C)$, their identity and the derived gcd give

$$
                           C\mid TB+1.
$$

Thus the first congruence for the second CRT has a verified computed
coefficient, rather than an assumed inverse oracle. This $T$ is an
integer coefficient; the theorem does not claim that it is positive,
canonical, or simultaneously in a prescribed residue class modulo $N$.

These are the six reported statements: the explicit ring certificate;
the derived integer pair gcd; the finite cross-product gcd; its
common-multiple specialization; the literal shifted-product gcd; and
the extended-gcd inverse congruence. The private finite-product lemmas
also have kernel-checked proofs. Empty finite sets, repeated integer
array values, and zero or negative $a,L$ are allowed whenever the
stated divisibilities hold. Neither distinctness nor positivity is
silently used. There are no new instances.

The ordinary source proof still acquires the nonzero cross differences,
their lcm and its coprimality with $N$, both simultaneous CRT lifts,
coefficient-height bounds, the public square source and its private-root
law. Finite polynomial interpolation has its
[separate checked scope](supported-exponent-interpolation-formalization.md).
The present module proves no source probability, runtime, signature,
global-unit rank, useful-model admission or complete factoring bound.

Validation used the pinned cached checker for this target and the
unchanged registered 269-module umbrella. The first check, session
`44714`, exited zero. All six reports use only subsets of `propext`,
`Classical.choice` and `Quot.sound`; there were no warnings, admissions,
fresh dependency builds or numerical experiments. The durable log is
`/private/tmp/wimmelbilder-supported-cross-coprimality-check.log`, with
SHA-256 `1d1b5d6e05a58729af20858540bfdc77287da39e6fc1cc2228daadc22dedbef1`.
The checked source SHA-256 is
`fb6214e30ea3438ea3b3d25fab9c46174191ff3601051045a0d9ec93fce33729`.

After registration as module **270**, session **83460** checked the
updated umbrella and exited zero. The unchanged target was not rerun.
The saved log is
`/private/tmp/wimmelbilder-cross-coprimality-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
No dependency was fetched or rebuilt and no numerical observation ran.
