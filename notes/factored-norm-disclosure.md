# Disclosing the factored norm of a private class half

The actual raw ideal source supplies a factored norm as private metadata.
Publishing that norm, together with the public class square, permits
complete reconstruction of its possible ideal orientations in polynomial
mean work. It does not usually leave an independently useful half:
under this source, the probability of any alternative orientation with
the same square is at most

$$
\Delta^{-1/8+o(1)}.
$$

This note proves both statements for this particular disclosure. It
does not bound arbitrary partial certificates or arbitrary class-halving
algorithms, and it does not bound earlier proper-factor discoveries.

## 1. The exact disclosed data and reconstruction

Fix a negative quadratic-order discriminant $`D`$, with
$`\Delta=|D|\ge15`$, and use the
[raw class source](raw-ideal-class-source.md), with its
[arbitrary-order extension](quadratic-order-general-inputs.md#2-the-raw-class-source-is-unchanged).
Write $`Q=2^s`$, where

$$
(100\Delta)^{20}\le Q<2(100\Delta)^{20}.
$$

Every primitive integral ideal $`I`$ of norm
$`q\in[Q,2Q)`$ coprime to $`D`$ has exactly the raw mass

$$
\frac1{2Q(s+1)}.
$$

Its complete factorization of $`q`$ is already supplied by the
factored-integer generator. At each prime power dividing $`q`$, the
ideal chooses one of the two unramified split orientations. Thus there
are exactly $`2^{\omega(q)}`$ primitive ideals of this norm when
all its primes split, and none otherwise.

Let $`Y=[I]^2`$ be the canonical public square. The proposed additional
disclosure is only $`q`$ and its factor record. The public reconstruction
algorithm enumerates all $`2^{\omega(q)}`$ orientations, reduces each
ideal $`J`$, and retains the list

$$
\mathcal L_D(q,Y)=
\{J:\ \mathrm N J=q,\ J\text{ primitive},\ [J]^2=Y\}.
$$

All local roots are acquired modulo the known prime powers of $`q`$.
Composition, reduction, and comparison of canonical forms have polynomial
written bit cost. No factorization of $`N`$ or $`D`$ is used.

In the unpreempted reference source, conditional on $`D,q,Y`$, the
original ideal is exactly uniform on this list: its raw mass was the
same for every ideal. A further guard depending only on the public
square preserves this assertion. After the disclosure, this list replaces
the full $`\mathrm{Cl}(D)[2]`$ fiber. Its class multiplicities must not
be silently replaced by a uniform law on that whole group.

## 2. The complete enumeration has polynomial mean work

The raw probability of a particular norm $`q`$ is at most

$$
\frac{2^{\omega(q)}}{2Q(s+1)}.
$$

Consequently the mean number of orientations enumerated per raw trial
is at most

$$
\frac1{2Q(s+1)}\sum_{q<2Q}4^{\omega(q)}
\le\frac{(1+\log(2Q))^3}{s+1}.
$$

For the inequality, $`4^{\omega(q)}\le d_4(q)`$, since at every
positive prime exponent the fourfold divisor function has value at
least four. Also

$$
\sum_{q\le X}d_4(q)
\le X\left(\sum_{a\le X}\frac1a\right)^3
\le X(1+\log X)^3.
$$

Thus enumeration adds polynomial conditional mean bit work per raw
trial. Conditioning on completion of the
[two-order guarded source](all-order-class-source.md) costs only its
proved polynomial reciprocal acceptance rate. The full source followed
by this reconstruction therefore still has polynomial mean work,
including rejected trials. This calculation does not assume independence
between a trial's work and its outcome.

## 3. An alternative orientation is a fourth-torsion subproduct

Two primitive ideals $`I,J`$ of the same unramified norm differ by
flipping a set of complete prime-power orientations. Write

$$
I=A B,\qquad J=A\overline B,
\qquad \gcd(\mathrm N A,\mathrm N B)=1.
$$

Then

$$
[J][I]^{-1}=[B]^{-2},\qquad
[J]^2=[I]^2\ \Longleftrightarrow\ [B]^4=1.
$$

The empty flip $`B=\mathcal O_D`$ is the original ideal and is
excluded throughout the collision count. A useful alternative class
requires, in addition, that $`[B]^2`$ be a factor-producing ambiguous
class. Counting all nonempty flips with $`[B]^4=1`$ is therefore an
upper bound for useful alternatives.

Every such $`B`$ has a substantial norm. Put $`b=\mathrm N B>1`$.
Since $`[B]^4=1`$, there is an $`\alpha\in\mathcal O_D`$ with

$$
B^4=\alpha\mathcal O_D,\qquad
\mathrm N\alpha=b^4.
$$

The generator is integral because the principal ideal is integral.
It cannot be rational: at any prime dividing $`b`$, the unramified
primitive ideal $`B`$ has positive valuation at just one of the two
conjugate prime ideals. A rational principal ideal has equal valuations
at both. Every nonrational element of $`\mathcal O_D`$ has norm at
least $`\Delta/4`$. Hence

$$
b\ge Y_0=(\Delta/4)^{1/4}.
$$

This uses only unramified ideal factorization away from $`D`$ and is
valid for nonmaximal orders.

## 4. Counting the collisions under the actual raw law

For each fixed ideal class, the lattice estimate in the raw-source
proof bounds its primitive unramified ideals with norm in $`[T,2T)`$
by

$$
\frac{\pi T}{\sqrt\Delta}+22\sqrt T+4.
$$

Indeed the corresponding vector annulus has area
$`2\pi T/\sqrt\Delta`$ and error at most $`44\sqrt T+8`$;
division by the two units gives the stated upper bound. Dropping the
primitive and norm-coprimality restrictions only increases the count.

Cover $`[Y_0,2Q)`$ by at most $`s+2`$ consecutive dyadic annuli
starting at $`Y_0`$. In each class this gives

$$
\sum_{Y_0\le\mathrm N B<2Q}\frac1{\mathrm N B}
\le \frac{\pi(s+2)}{\sqrt\Delta}
       +\frac{76}{\sqrt{Y_0}}+\frac8{Y_0},
$$

using $`22/(1-2^{-1/2})<76`$ and $`4/(1-1/2)=8`$.
There are at most

$$
|\mathrm{Cl}(D)[4]|\le|\mathrm{Cl}(D)[2]|^2
\le2^{2\omega(\Delta)+2}
$$

classes to sum over. The last inequality is the arbitrary-order torsion
bound used in the [public size guard](all-order-class-source.md#4-an-effective-public-size-guard).

For a fixed $`B`$ of norm $`b`$, the actual complementary ideals
$`A`$ are primitive and unramified. At norm $`a`$ their number is
at most $`2^{\omega(a)}`$. Extending this numerical majorant to all
positive integers $`a\le2Q/b`$ gives

$$
\sum_{a\le2Q/b}2^{\omega(a)}
\le\frac{2Q}{b}(1+\log(2Q)).
$$

This drops the restriction $`\gcd(a,b)=1`$ and the lower-norm bound;
the extended numerical sum also includes ineligible integers. It does
not assert an orientation count for ramified or noninvertible ideals.
Each pair $`(A,B)`$ determines at most one original ideal $`I`$.
Dividing by its raw mass denominator and applying the
union bound, the probability of any different orientation with the
same square is at most

$$
\frac{1+\log(2Q)}{s+1}\,
|\mathrm{Cl}(D)[4]|
\left(
\frac{\pi(s+2)}{\sqrt\Delta}
+\frac{76}{\sqrt{Y_0}}+\frac8{Y_0}
\right).
$$

The prefactor is less than two. Since
$`\omega(\Delta)=O(\log\Delta/\log\log\Delta)`$ and
$`s=O(\log\Delta)`$, this is $`\Delta^{-1/8+o(1)}`$.
An effective version replaces $`\omega(\Delta)`$ by the computable
cutoff $`K`$ in the public-size-guard note; it does not factor
the discriminant.

For the two-order source, $`N\le\Delta\le12N`$. Its guarded raw
completion rate is at least $`1/(163840n^4)`$. Dividing the raw
collision bound by that rate therefore gives

$$
\Pr\bigl(|\mathcal L_D(q,Y)|>1
       \mid\text{completed guarded source}\bigr)
\le N^{-1/8+o(1)}.
$$

The bound is on distinct oriented ideals, so it also bounds distinct
half classes and factor-producing alternatives. It concerns the
unpreempted reference law. Earlier proper factors remain separate;
deleting their paths does not justify reasserting a conditional fiber
law.

Thus the norm disclosure enables a paid reconstruction, but usually
identifies the original orientation rather than preserving useful
ambiguity. Factoring its already-factored norm again, or treating its
orientation list as the old full square-root fiber, cannot supply the
missing source rate. Other disclosures and other half-acquisition
algorithms are not covered by this calculation.

The enumeration, ideal arguments and probability calculation here are
ordinary proofs. The existing finite
[prime-divisor cutoff](../formalization/Wimmelbilder/PrimeDivisorCutoff.lean)
supplies only the elementary cardinality bound used to majorize
$`\omega(\Delta)`$.
