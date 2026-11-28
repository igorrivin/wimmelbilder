# Finite integer difference kernels: checked scope

The new module
[FiniteIntegerDifferenceKernel.lean](../formalization/Wimmelbilder/FiniteIntegerDifferenceKernel.lean)
checks the finite integer step used in the common-boundary argument of
[overlay boundaries and emergent directions](overlay-boundaries-and-emergent-directions.md).
It does not identify a characteristic-two difference kernel with a periodic
function space.

For an actual permutation $s$ of a finite type and an integer-valued
function $f$, define

$$
                 \Delta_s f(x)=f(sx)-f(x).
$$

The checked conclusions are

$$
 \sum_{j=0}^{r-1}\Delta_s f(s^j x)=f(s^r x)-f(x),
 \qquad
 \ker(\Delta_s^{r+1})=\ker\Delta_s
       =\{f:f(sx)=f(x)\text{ for every }x\}.
$$

The first equality is proved from the actual finite sum, without assuming
that $s$ has one orbit or supplying its cycle lengths. The kernel equality
also permits an empty domain. Its integer proof does not assume a final
zero-mean condition: if $d=\Delta_s f$ is $s$-invariant, permutation
reindexing gives

$$
 \sum_x d(x)^2
   =\sum_x d(x)(f(sx)-f(x))=0.
$$

Each square is nonnegative in the integers, so $d=0$. Induction removes
all further difference powers. This argument does not apply over
$\mathbb F_2$, where a nonzero difference operator can be nilpotent.

The seven reported declarations check zero preservation, actual orbit
telescoping, the square-sum identity, the second-kernel implication,
iteration on zero, equality of positive-power kernels, and the explicit
invariance characterization. No periodicity hypothesis is supplied to
obtain these conclusions.

## Ordinary dyadic application

Here is the elementary application, which is not itself instantiated in
this module. On a cyclic domain of size $P=2^m$, write $T$ for one-step
translation, $g_i=\gcd(d_i,P)$, and $g=\max_i g_i<P$. There is at least
one factor. Because the $g_i$ are powers of two, each $g_i$ divides $g$.
Consequently there is an integer $k_i\ge1$ with $k_i d_i\equiv g\pmod P$.
The checked geometric identity gives the operator identity

$$
 T^g-I=Q_i(T)(T^{d_i}-I),
 \qquad Q_i(T)=\sum_{j=0}^{k_i-1}T^{jd_i}.
$$

All these operators commute. Therefore, for $r$ factors,

$$
 (T^g-I)^r=
   \left(\prod_i Q_i(T)\right)\left(\prod_i(T^{d_i}-I)\right).
$$

If the product of differences kills an integer function, the checked
no-generalized-kernel theorem implies that $T^g-I$ kills it. Conversely,
one factor has $g_i=g$, and translation by $d_i$ has the same orbits as
translation by $g$; hence a $g$-periodic function lies in that factor's
kernel and therefore in the product's kernel. Reversing shift directions
or difference signs leaves these kernels unchanged. This proves the
integer periodic-kernel claim without a Fourier argument.

The congruence choices, polynomial-operator product identity, gcd/orbit
identification, and its application to the two integer sparse-boundary
expressions remain ordinary proofs. Likewise, the module does not prove
the odd modular collision decoder, the binary periodic tensor's zero
kernel value, overlap-graph acquisition, sparse support bounds, or any
runtime/progress assertion. In particular, it neither replaces integer
boundary coefficients by binary coefficients nor discards periodic
coordinates from a valued row.

## Validation

Target-only cached check, session **46606**, exited successfully. All seven
reported declarations use only the standard axioms `propext`,
`Classical.choice`, and `Quot.sound`, or a subset. The current registered
umbrella also checked unchanged. There were no warnings, fresh dependency
builds, or numerical observations. No registry or umbrella source was
edited for this target check.

Registration is complete. The updated 199-module umbrella passed session
71234, exit zero, against existing checked targets. That integration
check re-elaborated only the umbrella.
