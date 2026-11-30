# A public square anchor retaining an original root fiber

The [finite-quotient probe](finite-quotient-ideal-probes.md) later
acquires a first-layer element directly from an updated small-norm HNF
ideal, without restoring its original linear presentation. The
[certified block procedure](certified-block-ideal-reduction.md) searches
an explicit same-order cone for smaller retained representatives.
These are bounded operations; a useful original-row hit and a complete
stopping law remain separate obligations.

This working component gives an explicit public construction. Fix $`C_0>0`$. The input is an odd composite $`N`$ of
$`n`$ bits, a public unit $`R\pmod N`$, and a retained private root
$`h^2=R\pmod N`$. The construction uses only $`R`$, not $`h`$.
Any supplied conditional root-fiber law is therefore preserved; for
distinct odd semiprimes this includes the full four-root law.

The result is a monic irreducible, totally complex field with one
integral atom of image $`R^{-1}`$, and $`m`$ square-ideal helper records.
Public root signs also make the anchor class trivial under every
unramified quadratic character supplied by a ratio of two helpers.
This controls these explicit characters; it does not acquire a class half.
Preparation has polynomial expected bit cost, with no integer-factorer
calls except trial division of polynomially bounded integers. Original
helper box/carry probes, and the short-square transition below, use
$`O(\sqrt n \mathrm{polylog}(n))`$-bit recursive operands. This is
an acquired source and transition, not a useful-hit or stopping theorem.

## 1. Deterministic points and all parameters

Put $`m_b=\mathrm{bitlength}(n)`$, $`V=n^8`$, $`B=\lceil\sqrt n\rceil`$,
$`d_0=\lceil n/B\rceil`$, $`M=\lfloor N^{1/d_0}\rfloor`$, and
$`1\le m\le C_0m_b`$. Acquire a prime $`3M/4<Q\le M`$ and gcd-test
it against $`N`$. The effective prime-interval calculation in
[the existing source](square-rational-cofactor-point-source.md#2-prime-supply-and-character-estimates)
applies at $`M\ge2^{200}`$; uniform integer draws and deterministic
primality tests have $`O(\log M)`$ mean trials. Choose any integer
$`Q/2<r<Q`$, for example $`r=(Q+1)/2`$, and set $`g=r/Q`$.
Acquire a prime $`V/2<b\le V`$ by trial division and gcd-test it against
$`N`$. Bertrand's theorem supplies one; this entire search is polynomial
in $`n`$, since $`V=n^8`$. A nonunit prime gives a proper factor.

Put $`L_0=b(g-1/8)`$ and reserve the disjoint slots

$$
\mathcal I_i=\left[L_0+\frac{ib}{32m},
L_0+\frac{ib}{32m}+\frac{b}{128m}\right],\qquad 0\le i<m.
$$

In each slot scan the integers in the residue class
$`a\equiv Q^{-1}(br-24)\pmod{32}`$. Retain the first for which

$$
g_i=(br-Qa)/8,\qquad
\gcd\left(g_i,\prod_{j<i}g_j\right)=1,
$$

and call it $`a_i`$. Each candidate has $`g_i\equiv3\pmod4`$.
As $`a`$ increases by 32, $`g_i`$ decreases by $`4Q`$. This step
is coprime to the product of the previous odd $`g_j`$, since
$`8g_j\equiv br\ne0\pmod Q`$. Each prime of that product
therefore excludes exactly one residue of the scan index.

The proved [uniform consecutive-search bound](short-residue-record-refinement.md#1-the-uniform-consecutive-search-bound)
finds a passing candidate in
$`O((1+m(B+\log V))^4)=O(n^2\mathrm{polylog}(n))`$ trials.
Indeed the number of relevant primes is at most
$`\sum_{j<i}\log_2g_j=O(m(B+\log V))`$; their factorization is
not needed for the gcd tests. Each slot has
$`\Omega(n^8/m)`$ candidates, so all scans succeed eventually,
uniformly for fixed $`C_0`$. Require $`V\ge16384m`$ and scan
only inside the actual slot. An exhausted slot uses the finite-input
fallback below. Only finitely many inputs can exhaust a slot, and
the scan itself has polynomial cost. The algorithm needs no sieve
constant as input.

Use $`P_i=(a_i,b)`$, $`G=QX-rY`$, $`L_i=bX-a_iY`$,
$`G_i=rb-Qa_i=8g_i=-G(P_i)`$, and $`L=\prod_iL_i`$.
The slots give

$$
0<a_i<b,\quad 3bQ/32<G_i\le bQ/8,\quad
|a_i/b-a_j/b|\ge3/(128m)>1/(64m)\quad(i\ne j),
\qquad D_{ji}:=L_j(P_i)=b(a_i-a_j).
$$

Thus the points are primitive, have one coordinate cell modulo 32,
and satisfy $`G_i\equiv24\pmod{32}`$. Their odd parts $`g_i`$ are
pairwise coprime. The anchor is separated from every point by
$`g-a_i/b>1/16`$. Put $`\varepsilon=1/(64m)`$.
Trial-factor the actual positive differences $`|a_i-a_j|\le V`$.
Together with the known prime $`b`$, these supply every nonzero
determinant factor list in polynomial work. Never factor $`G_i`$.
Test $`\gcd(G_i,N)`$ and $`\gcd(D_{ji},N)`$. The guards
$`QV<N`$, $`2V^2<N`$, and $`V<Q`$ ensure every nonunit gcd is proper.
On the remaining branch all these numbers and $`Q,b`$ are $`N`$-units.

Fix the effective AP exponent $`c_{\rm AP}\ge32`$ from the proved
[blind one-or-two-prime sampler](two-prime-target-record-source.md#2-a-blind-one-or-two-prime-sampler),
and write $`\sigma=2c_{\rm AP}`$. Its constants come from the effective
Thorner--Zaman theorem, not an ineffective exceptional-zero estimate.
Before choosing a polynomial, compute

$$
M_i=2b\prod_{j<i}|D_{ji}|,\quad X_i=M_i^{c_{\rm AP}},\quad
S_{\max}=\max_i M_i^\sigma,\quad
\lambda=L(E)=\prod_iG_i,\quad C=2Q\lambda^2,\quad Z_{\max}=C^\sigma,
\quad \mathcal L=\sum_i\mathrm{bitlength}(G_i).
$$

Require $`C>\max(3,S_{\max})`$ and, for every $`i`$,

$$
384\mathcal L M_i \mathrm{bitlength}(X_i)^2\le X_i.
$$

Choose the least even $`d`$ satisfying

$$
Q^d\ge N^2Z_{\max}^2.
$$

Also retain the executable guards

$$
S_{\max}^2\le b^d,\qquad 6b^{4m-2}\le b^{d-1}.
$$

They bound the normalized point values and jets used below. Both are
eventual under the stated schedule, since their logarithms on the left
are $`O(m\log n)`$, while $`d\log b=\Theta(\sqrt n\log n)`$.

The other degree guards follow. Each $`G_i>Q`$, so
$`C>Q^{2m+1}`$ and $`Z_{\max}\ge Q^{m+2}`$.
Consequently $`d\ge2m+4`$ and
$`Q^{d-2m-2}\ge N^2Q^2\ge3N`$.

This degree is chosen before the polynomial or $`z`$ exists. All these
guards are executable and eventual uniformly for $`m\le C_0m_b`$.
Indeed $`\log_2Q=B+O(1)`$, $`\log C=O(m(B+\log V))`$, and

$$
d=2n/B+O(n/B^2+m+m\log V/B+1)=O(\sqrt n).
$$

Also retain $`d_0\ge3`$, $`M\ge2^{200}`$, and the displayed geometry
guards. The excluded finite input range, depending only on $`C_0`$ and
the effective AP constant, uses independent trial-division fallback.
No guard failure invokes an unchanged-input recursive call.

## 2. Short square values and jets without an anchor constraint

Sample a monic binary irreducible polynomial of degree $`d`$ with
constant coefficient one. The elementary count and deterministic
modular-power tests in
[the carry compiler](incremental-low-height-records.md#2-a-short-initial-polynomial-with-prescribed-anchor-residues)
give mean at most $`d`$ trials and polynomial bit work. For its zero-one
homogeneous lift $`F_h`$, scan $`t=0,1,2,3`$ so that
$`F=F_h+2tY^d`$ has $`F(P_0)=1\pmod8`$. This works since $`b`$ is odd,
$`d`$ is even, and $`F_h(P_0)`$ is odd. Initially $`\lVert F\rVert_1\le d+7`$.

At stage $`i`$, acquire a unit square root of $`F(P_i)`$ modulo $`M_i`$.
Only the known factors of $`b,D_{ji}`$ occur. At a prime dividing $`b`$,
monicity gives the root $`a_i^{d/2}`$. At an odd determinant prime not
dividing $`b`$, homogeneity transports the root from an earlier exact
square value. Hensel lifting gives the full exponent in $`M_i`$.
All points have the same coordinates modulo eight, so their current
values are one modulo eight; ordinary bit lifting handles two.

Apply the blind AP sampler in this unit class modulo $`M_i`$, but reject
any returned prime dividing $`\prod_jG_j`$. This needs gcds, not that
product's factorization. There are at most $`\mathcal L`$ bad primes.
Write $`Y_i=X_i^2`$. Because $`M_i`$ is even, the one-prime
branch has point mass $`2M_i/Y_i`$, and the raw first candidate in the
two-prime branch has point mass $`2/X_i`$. Conditional on that candidate,
the second progression has at least $`x/(2M_i)-1\ge x/(4M_i)`$
integers, where $`X_i\le x\lt2X_i`$. Its point mass is therefore at
most $`4M_i/X_i`$. Including the fair coin, the whole raw removed mass is
at most

$$
\mathcal L\left(\frac{M_i}{Y_i}+\frac1{X_i}
                         +\frac{2M_i}{X_i}\right)
\le\frac{3\mathcal L M_i}{X_i}.
$$

The displayed finite guard and the
unfiltered success bound $`1/(64\log^2X_i)`$ leave success at least
$`1/(128\log^2X_i)`$. No prime equidistribution or uniform output law
is asserted. Gcd-test each returned prime against $`N`$; nonunits are proper.

The acquired list has $`\Omega(s_i)\le2`$, $`s_i\le M_i^\sigma`$,
$`s_i^2=F(P_i)\pmod{M_i}`$, and $`\gcd(s_i,\prod G_j)=1`$.
Its primes exceed $`X_i/2>2V^2`$, so they avoid all current and future
$`b,D`$ support as well. Here $`\log s_i=O(m\log n)`$.

With $`L_{<i}=\prod_{j<i}L_j`$, use the literal integer carry to acquire

$$
H_i(P_i)=\frac{s_i^2-F(P_i)}{2bL_{<i}(P_i)},\quad
\deg H_i=d-i-1,\quad F\leftarrow F+2L_{<i}YH_i.
$$

The formula preserves old values, monicity and reduction modulo two.
The common mod-eight cell preserves the required dyadic invariant.
The carry estimate used throughout is
$`\lVert H\rVert_1\le |H(a,b)|/b^e+2eb`$ for degree $`e`$ and primitive
$`0<a\le b`$; it is an explicit digit algorithm, not a lattice oracle.

Next acquire short exact jets with corrections
$`2LL_{<i}YH_i`$, of carry degree $`d-m-i-1`$. The signed derivative
multiplier at $`P_i`$ is

$$
K_i=2b^2\prod_{j\ne i}D_{ji}\prod_{j<i}D_{ji}.
$$

It is coprime to $`s_i`$. Among the least positive derivative residue
modulo $`|K_i|`$ and its next two translates, one is coprime to $`s_i`$:
each of its at most two primes forbids at most one candidate. This
acquires $`0<D_i\le3|K_i|`$ and sets $`F_X(P_i)=D_i`$ exactly.
All earlier jets and all values survive. Since
$`|K_i|\le2b^{4m-2}`$, the guards give
$`s_i^2/b^d\le1`$ and $`D_i/b^{d-1}\le1`$.
The carry estimate bounds each new coefficient bit length by the
previous one plus $`O((d+m)\log V+\log S_{\max}+\log d)`$.
The $`2m`$ updates therefore have polynomial written size. Section 4
compresses their final height in one operation.

## 3. Composite square-root CRT and the square anchor

The point construction makes the following factors pairwise coprime:

$$
C=2Q\lambda^2=2^{6m+1}Q\prod_i g_i^2.
$$

Acquire a unit square root $`a_{\ast}^2=F(E)\pmod C`$ directly on
these factors; no common-support stripping is needed. For each odd
composite $`g_i`$, homogeneity gives the unit root
$`t=(Q/b)^{d/2}s_i\pmod{g_i}`$. With an integer representative, set

$$
t'=t+g_i\left(\frac{F(E)-t^2}{g_i}(2t)^{-1}\bmod g_i\right).
$$

Direct squaring proves that this is a root modulo $`g_i^2`$.
Compute its Jacobi symbol modulo $`g_i`$ by Euclid. Since
$`g_i\equiv3\pmod4`$, exactly one of $`t'`$ and $`-t'`$ has
Jacobi symbol $`+1`$. Select it. This needs no factorization of
$`g_i`$ and works even when it is not squarefree.

At two, homogeneity and the common coordinate cell give
$`F(E)=1\pmod8`$; bit lifting supplies a root modulo $`2^{6m+1}`$.
Use $`r^{d/2}\pmod Q`$ for the last component. Integer CRT gives
the unit root with the additional certificates

$$
\left(\frac{a_{\ast}}{g_i}\right)=1\qquad(0\le i<m).
$$

Since $`\gcd(N,C)=1`$, sample $`z\equiv a_{\ast}N^{-1}\pmod C`$ by the
blind AP sampler. Then $`Z_{\max}/2<z\le Z_{\max}`$, $`\Omega(z)\le2`$, and
every known prime of $`z`$ exceeds $`C>S_{\max}`$. Gcd-test them against
$`N`$. They avoid $`Q,L(E)`$ and all target support. Put $`W=N^2z^2`$;
then $`W=F(E)\pmod C`$ and $`W\le Q^d`$.
The sampler's bound is uniform over this selected unit class. Moreover
$`Nz\equiv a_{\ast}\pmod{g_i}`$. For distinct $`j,k`$, quadratic
reciprocity for Jacobi symbols gives

$$
\left(\frac{G_jG_k}{Nz}\right)
=\left(\frac{g_jg_k}{Nz}\right)
=\left(\frac{Nz}{g_jg_k}\right)
=\left(\frac{a_{\ast}}{g_j}\right)
 \left(\frac{a_{\ast}}{g_k}\right)=1.
$$

Here $`G_jG_k=64g_jg_k`$ and $`g_jg_k\equiv1\pmod4`$,
so no condition on $`Nz\pmod4`$ is needed. All denominators are
odd and all numerator-denominator gcds are one.

Set $`e=d-2m-1`$. Carry the exact integer
$`(W-F(E))/(2Q\lambda^2)`$ at $`E`$ in degree $`e`$, and add
$`2L^2YH`$. Every point value and jet, monicity and parity survive.
All integers in this feasibility carry have polynomial bit length;
the final height bound will not depend on its intermediate coefficients.

For the derivative use $`2GL^2YH_1`$, with degree $`d-2m-2`$.
Its exact increment in $`F_X(E)`$ is $`M_EH_1(E)`$, where
$`M_E=2Q^2\lambda^2=QC`$. Since $`\gcd(M_E,N)=1`$, CRT acquires
$`0<D_E^{(0)}<NM_E`$ in the two classes

$$
D_E^{(0)}\equiv F_X(E)\pmod{M_E},\qquad
D_E^{(0)}\equiv R^{-1}\pmod N.
$$

Among $`D_E^{(0)},D_E^{(0)}+NM_E,D_E^{(0)}+2NM_E`$, one is a unit
at every prime of $`z`$: each of at most two primes forbids one
candidate, since the step $`NM_E`$ is a unit and these primes exceed
three. Call the selected value $`D_E`$ and carry the signed integer
$`H_1(E)=(D_E-F_X(E))/M_E`$. Then $`F_X(E)=D_E`$ exactly,
$`0<D_E<3NQC`$, and

$$
\frac{D_E}{Q^{d-1}}
\lt\frac{3Q^2}{NC^{2\sigma-1}}
\le\frac{3}{8NQ}\lt1.
$$

Here $`Q^d\ge N^2C^{2\sigma}`$, $`C\ge2Q`$ and $`\sigma\ge2`$.
The primitive-point carry accepts signed integers and has polynomial
written cost even if the intermediate quotient is large.
This preserves $`F(E)=N^2z^2`$ and every old jet. No derivative,
carry coefficient, or $`z`$-support integer requires factorization.

## 4. Positivity, ideal certificates and legal original readout

First compress the feasible polynomial globally. Write
$`f_*(T)=F(T,1)`$, $`k=2m+2`$, and

$$
P(T)=(QT-r)^2\prod_i(bT-a_i)^2.
$$

Compute exact quotient and remainder over $`\mathbb Q`$:

$$
f_*(T)-T^d=P(T)H(T)+R_0(T),\qquad \deg R_0\lt k.
$$

Round each coefficient of $`H`$ to a nearest even integer $`2z_j`$,
with a fixed tie rule, and put $`Z(T)=\sum_jz_jT^j`$. The integer polynomial

$$
f_c=f_*-2PZ=(T^d+R_0)+P(H-2Z)
$$

preserves every exact value and first derivative, monicity, and reduction
modulo two. Indeed $`\deg H\le d-k-1`$, and $`P`$ has a double zero
at every node. This is a change of the defining polynomial during
compilation; no isomorphism of the intermediate number fields is asserted.

Here is a direct bound on the computed remainder. At the $`m+1`$ nodes
$`x_j\in\lbrace g,a_0/b,\ldots,a_{m-1}/b\rbrace`$, define
$`\ell_j(T)=\prod_{h\ne j}(T-x_h)/(x_j-x_h)`$.
Their separation gives $`\lVert\ell_j\rVert_1\le(2/\varepsilon)^m`$
and $`|\ell_j'(x_j)|\le m/\varepsilon`$.
The Hermite value and derivative cardinal polynomials are
$`(1-2\ell_j'(x_j)(T-x_j))\ell_j^2`$ and
$`(T-x_j)\ell_j^2`$. Their norms are at most
$`(1+4m/\varepsilon)(2/\varepsilon)^{2m}`$ and
$`2(2/\varepsilon)^{2m}`$, respectively.
Every normalized value and derivative of $`f_*`$ has absolute value
at most one. The data of $`R_0`$ are those of $`f_*-T^d`$, bounded
by $`2`$ and $`d+1`$. Thus, since every coefficient of $`H-2Z`$
has absolute value at most one,

$$
A:=\lVert f_c\rVert_1
\le1+(m+1)(2d+4+8m/\varepsilon)(2/\varepsilon)^{2m}
       +(d-k)(2Q)^2(2V)^{2m}.
$$

We used $`\lVert P\rVert_1\le(2Q)^2(2V)^{2m}`$.
Consequently $`\log A=O(B+m\log V+m\log m+\log d)`$.
The algorithm only needs rational polynomial division and exact rational
rounding; the Hermite formula proves its bound. Division has at most
$`d`$ steps and denominators bounded by powers of the integer leading
coefficient of $`P`$, so its entire written bit cost is polynomial.

Apply the existing sparse positivity proof with nodes $`a_i/b,g`$,
point jets $`D_i`$, anchor value $`W/Q^d>0`$, and height $`A`$.
Explicitly, put $`B_g=\max(1,\lceil Q^d/W\rceil)`$,
$`T_{\ast} =\max(1,\max_iD_i^2,d^2A^2B_g)`$,
$`M_2=d^2A\cdot2^{2m+2}`$, and

$$
C_+=\max\lbrace (T_{\ast}+M_2)(2/\varepsilon)^{2m},
                 4^{m+1}(A+1)^2\rbrace,\qquad
f_+=f_c+2C_+P(1+T^{d-2m-4}).
$$

The pointwise Taylor and tail proof in
[the short-jet note](short-jet-complex-record-source.md#4-an-explicit-positive-correction-on-the-whole-real-line)
makes $`f_+`$ positive on the whole real line. Its correction has degree
$`d-2`$ and double zeros at every node. All values, jets, monicity and
binary irreducibility survive. With $`H_+=\lVert f_+\rVert_1`$,
$`H_+\le A+4C_+(2Q)^2(2V)^{2m}`$.
The common output interval now controls the anchor sharply. Minimality
of the prechosen even degree and $`z>Z_{\max}/2`$ give

$$
Q^d<N^2Z_{\max}^2Q^2,\qquad
\frac{Q^d}{N^2z^2}<4Q^2,\qquad B_g\le4Q^2.
$$

Thus $`\log B_g=O(B)`$ and
$`\log H_+=O(B+m\log V+m\log m+\log d)`$.
This global compression removes the quadratic-in-$`m`$ height recurrence.
The sparse weight has norm two;
there is no expanded-binomial $`O(d)`$ loss in this logarithm.

Let $`\alpha`$ be the root in the final field. The unchanged values
and simple derivative gates give the actual written-order certificates
$`J_i^2=(\xi_i)`$, $`\xi_i=a_i-b\alpha`$, $`\mathrm{Nm}(\xi_i)=s_i^2`$.
Likewise $`J=(Nz,\alpha-q)`$, with $`q=rQ^{-1}\pmod{(Nz)^2}`$,
is invertible and $`J^2=(r-Q\alpha)`$. The gates at $`N`$ and the
known primes of $`z`$ suffice; no factorization of $`N`$ is needed.

The root signs control genuine class characters. For distinct $`j,k`$,
put $`u_{jk}=\xi_j/\xi_k`$. Its ideal valuations are even. At primes
above two the $`\xi_i`$ are units, and the common mod-32 cell gives
$`u_{jk}\in1+32\mathcal O_{K,2}`$, a local square by Hensel's
inequality. There are no real places. Thus
$`K(\sqrt{u_{jk}})/K`$ is everywhere unramified, possibly trivial.
The [Hilbert class-field and Artin correspondence, Milne, Theorem 0.4
and Chapter V, Section 3](https://www.jmilne.org/math/CourseNotes/CFT.pdf)
gives a quadratic character of $`\mathrm{Cl}(\mathcal O_K)`$;
pull it back to $`\mathrm{Pic}(\mathbb Z[\alpha])`$ by extension
of invertible ideals. No class group or maximal order is computed.

At every $`p\mid Nz`$, the simple anchor root splits off a
$`\mathbb Z_p`$ branch of the local order. The ideal $`J`$ has
exponent $`v_p(Nz)`$ on this degree-one branch and is a unit on
the others. Possible index divisibility on other branches does not
alter it. The ratio reduces there to $`G_j/G_k`$, so its Frobenius
sign yields

$$
\chi_{jk}(J)=\prod_{p\mid Nz}
\left(\frac{G_jG_k}{p}\right)^{v_p(Nz)}
=\left(\frac{G_jG_k}{Nz}\right)=1.
$$

The equality is computable without factoring $`N`$. A value $`-1`$
would have obstructed $`[J]\in2\mathrm{Pic}(\mathbb Z[\alpha])`$.
The sign selection eliminates all these helper-ratio characters and
their products. They need not be all quadratic class characters, so
this does not assert membership in twice the full Picard group or
construct a class half. The character interpretation is an ordinary
proof, separate from the two finite Lean identities below.

The integral divided difference

$$
W_0(T)=\frac{N^2z^2-Q^df_+(T)}{r-QT}
$$

satisfies $`(r-Q\alpha)W_0(\alpha)=N^2z^2`$ and
$`W_0(g)=F_X(E)=R^{-1}\pmod N`$. It has an even principal ideal,
$`(W_0)=((Nz)J^{-1})^2`$, and polynomial written height, for example
$`\lVert W_0\rVert_1\le dH_+Q^{d-1}`$. Its norm is not a short callback operand.
If an integral product of these atoms has a global square root $`y`$,
then $`y`$ is integral. The trace numerator
$`S(T)=\mathrm{Tr}(y f_+(T)/(T-\alpha))\in\mathbb Z[T]`$ satisfies
$`S(\alpha)=f_+'(\alpha)y`$. Hence $`y(g)=S(g)/f_+'(g)`$ is legal:
$`f_+'(g)=Q^{1-d}R^{-1}`$ is a unit modulo $`N`$. No $`N`$ inverse is used.

## 5. Actual smaller states, invoice and remaining stopping question

Every nonzero box norm is at most $`H_+V^d`$. At an original helper,
the acquired carry degree is $`\tau=\min\lbrace t\ge1:b^t\ge s_i\rbrace=O(m)`$,
with norm bound $`H_+^\tau(1+2\tau b)^d`$. The refined height gives

$$
\tau\log H_+ + d\log(1+2\tau b)
 =O\bigl(mB+m^2\log(mn)+d\log(nm)\bigr).
$$

Thus both box and original helper carry operands have
$`O(\sqrt n\log n)`$ bits for $`m\le C_0m_b`$. Their residual norms
are integers after the known ideal divisor is removed. Rational carry
numerators are at most $`M^\tau(1+2\tau b)`$ in absolute value.
Keep $`\tau<d`$ and each literal bitlength bound at most $`\lfloor n/512\rfloor`$
before a recursive call; these guards are eventual. No small-presentation
claim for an arbitrary subsequent HNF ideal is imported.

There is also an actual transition whenever a public-only field computation
finds $`y^2=W_0(\alpha)\prod_i\xi_i^{e_i}`$ with binary $`e_i`$.
For $`k=\sum_i e_i`$, retain privately

$$
h'=h\cdot y(g)Q^{\lceil k/2\rceil},\qquad
(h')^2=U:=Q^{k\bmod2}\prod_i(-G_i)^{e_i}\pmod N.
$$

The signed integer $`U\ne0`$ is an $`N`$-unit with
$`\mathrm{bitlength}(|U|)=O(m(B+\log V))`$. Its complete factorization
is therefore a legitimate call to the new smaller-input algorithm.
The multiplier from $`h`$ to $`h'`$ is public and a unit, so it permutes
the full retained root fiber even conditional on the public history.
No individual helper image needed a saved root. If $`U`$ is a positive
integer square (equivalently the helper rational product is a square),
its known root divided by $`y(g)Q^{\lceil k/2\rceil}`$ is a public root
of $`R`$, enabling the usual comparison with $`h`$.

Alternatively, for $`N=pq`$ with distinct odd primes and fresh
conditionally uniform four-root fibers, hold $`Q,r,P_i`$ fixed across
original-root epochs.
Every admitted transition has its $`U`$ in one known pool of size at
most $`2^m`$, polynomial for $`m\le C_0m_b`$. The existing
[finite-image comparison](torsion-image-pooling.md#4-dictionary-algorithm-and-conditional-root-law)
then applies to the retained full-fiber roots $`h'`$: no factorization
of $`U`$ or rational-zero condition is needed for this collision use.
It costs polynomially many admitted models, not a proved polynomial
number of attempts to acquire those original-row hits.

All preparation operations and their rejected AP/primality trials have
polynomial expected work, including all point-selection gcd scans.
Only polynomial-size $`b,a_i-a_j`$ are trial
factored; $`G_i`$ are never factored, and target and $`z`$ factor lists
come from the samplers. For a polynomial number of the stated probes
and transitions, the complete invoice is
$`\mathrm{poly}(n)(1+\overline T_{\rm new}(O(\sqrt n\log n)))`$.
This includes the published
[complete supplied-element square-kernel reader](polynomial-number-field-square-kernel.md):
the field degree and the total written atom input here are polynomial.
Additional candidate acquisition and any larger callback remain charged;
the reader does not create omitted candidates.
All new counting, CRT, height and analytic sampler inputs here are ordinary
proofs; existing finite compiler identities are reused without claiming
their formalization proves this source law.
The two new identities in
[DividedDifferenceSeed](../formalization/Wimmelbilder/DividedDifferenceSeed.lean)
check the derivative calibration and inverse-seed root readout. Their
[formal scope and verification](original-seed-square-anchor-formalization.md)
are separate from the ordinary source and cost proof.

The construction has not proved an original-row hit, a useful relation
rate, or termination. In particular, a short $`U`$ still has modulus
$`N`$: the next operator is not yet shown to cost only its bitlength.
This exact missing composition is distinct from the paid source and
the paid, fiber-preserving short-square transition above.
