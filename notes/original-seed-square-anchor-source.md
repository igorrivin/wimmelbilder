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
Every one of these atoms is individually a square at all dyadic places,
so its quadratic extension is everywhere unramified. Public root signs
and an exact derivative CRT also make the anchor class trivial under
every character supplied by these atoms. This controls the acquired
characters; it does not exhaust the quadratic class characters or
acquire a class half.
Preparation has polynomial expected bit cost, with no integer-factorer
calls except trial division of polynomially bounded integers. Original
helper box/carry probes, and the short-square transition below, use
$`O(\sqrt n \mathrm{polylog}(n))`$-bit recursive operands. This is
an acquired source and transition, not a useful-hit or stopping theorem.

## 1. Deterministic points and all parameters

Put $`m_b=\mathrm{bitlength}(n)`$, $`V=n^8`$, $`B=\lceil\sqrt n\rceil`$,
$`d_0=\lceil n/B\rceil`$, $`M=\lfloor N^{1/d_0}\rfloor`$, and
$`1\le m\le C_0m_b`$. Acquire a prime $`3M/4<Q\le M`$ with $`Q\equiv3\pmod4`$ and gcd-test
it against $`N`$. Choose any integer $`Q/2<r<Q`$, for example
$`r=(Q+1)/2`$, and set $`g=r/Q`$. Acquire a prime $`V/2<b\le V`$
with $`b\equiv Q\pmod8`$, and gcd-test it against $`N`$.
A nonunit prime gives a proper factor.

Here the fixed progression supply follows from the already proved
[smoothed prime-ideal estimate](smoothed-prime-ideal-estimate.md), using
its [published zero-free verification](dedekind-zeta-verification.md).
For the three nonprincipal characters of conductor four or eight, the
Euler factors identify $`W_\chi=W_{K_\chi}-W_{\mathbb Q}`$, for
$`K_\chi=\mathbb Q(i),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{-2})`$.
The principal character removes only the powers of two. The explicit
constant 20 in that estimate and character orthogonality give
$`|W_{q,a}(x)-x/(6\varphi(q))|\le128x^{31/32}`$ for $`q=4,8`$,
where $`W_{q,a}`$ is the sum over $`p^j\equiv a\pmod q`$ weighted
by $`\log p\cdot w(p^j/x)`$ and $`w(u)=u(1-u)`$ on $`[0,1]`$.

For $`t=(3/4,7/8,1)`$ and $`c=(1,-2,1)`$, the combination
$`\sum_jc_jt_j^2W_{q,a}(t_jX)`$ has nonnegative weight supported in
$`(3/4,1)`$, bounded by $`1/8`$, main term $`7X/(512\varphi(q))`$,
and error at most $`512X^{31/32}`$. Higher prime powers contribute
at most $`\sqrt X\log X/8`$. At $`X\ge2^{640}`$ these two errors
are each at most $`X/2048`$, leaving at least $`5X/2048`$ from primes.
Since each prime contributes at most $`\log X/8`$, in particular

$$
\left|\lbrace 3X/4<p<X:p\equiv a\pmod q\rbrace\right|
\ge \frac{X}{512\log X}\qquad(q=4,8).
$$

Require $`M,V\ge2^{640}`$. Apply this bound at $`M`$ to $`Q\equiv3\pmod4`$,
and at $`V`$ to $`b\equiv Q\pmod8`$; the latter prime lies in the
smaller allowed interval $`(3V/4,V)`$. Exact uniform integer draws,
residue tests and deterministic primality tests have logarithmic mean
trial counts, including all failures. For $`b`$, even trial division
is polynomial since $`V=n^8`$. These effective fixed numerical guards
are covered by the finite-input fallback below.

Put $`L_0=b(g-1/8)`$ and reserve the disjoint slots

$$
\mathcal I_i=\left[L_0+\frac{ib}{32m},
L_0+\frac{ib}{32m}+\frac{b}{128m}\right],\qquad 0\le i<m.
$$

In each slot scan the integers in the residue class
$`a\equiv Q^{-1}(br-96)\pmod{128}`$. Retain the first for which

$$
g_i=(br-Qa)/32,\qquad
\gcd\left(g_i,\prod_{j<i}g_j\right)=1,
$$

and call it $`a_i`$. Each candidate has $`g_i\equiv3\pmod4`$.
As $`a`$ increases by 128, $`g_i`$ decreases by $`4Q`$. This step
is coprime to the product of the previous odd $`g_j`$, since
$`32g_j\equiv br\ne0\pmod Q`$. Each prime of that product
therefore excludes exactly one residue of the scan index.

The proved [uniform consecutive-search bound](short-residue-record-refinement.md#1-the-uniform-consecutive-search-bound)
finds a passing candidate in
$`O((1+m(B+\log V))^4)=O(n^2\mathrm{polylog}(n))`$ trials.
Indeed the number of relevant primes is at most
$`\sum_{j<i}\log_2g_j=O(m(B+\log V))`$; their factorization is
not needed for the gcd tests. Each slot has
$`\Omega(n^8/m)`$ candidates, so all scans succeed eventually,
uniformly for fixed $`C_0`$. Require $`V\ge65536m`$ and scan
only inside the actual slot. An exhausted slot uses the finite-input
fallback below. Only finitely many inputs can exhaust a slot, and
the scan itself has polynomial cost. The algorithm needs no sieve
constant as input.

Use $`P_i=(a_i,b)`$, $`G=QX-rY`$, $`L_i=bX-a_iY`$,
$`G_i=rb-Qa_i=32g_i=-G(P_i)`$, and $`L=\prod_iL_i`$.
The slots give

$$
0<a_i<b,\quad 3bQ/32<G_i\le bQ/8,\quad
|a_i/b-a_j/b|\ge3/(128m)>1/(64m)\quad(i\ne j),
\qquad D_{ji}:=L_j(P_i)=b(a_i-a_j).
$$

Thus the points are primitive, have one coordinate cell modulo 128,
and satisfy $`G_i\equiv96\pmod{128}`$. Their odd parts $`g_i`$ are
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
M_i=32b\prod_{j<i}|D_{ji}|,\quad X_i=M_i^{c_{\rm AP}},\quad
S_{\max}=\max_i M_i^\sigma,\quad
\lambda=L(E)=\prod_iG_i,\quad C=32Q\lambda^2,\quad Z_{\max}=C^\sigma,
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
S_{\max}^2\le b^d,\qquad 96b^{4m-2}\le b^{d-1}.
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

Also retain $`d_0\ge3`$, $`M,V\ge2^{640}`$, and the displayed geometry
guards. The excluded finite input range, depending only on $`C_0`$ and
the effective AP constant, uses independent trial-division fallback.
No guard failure invokes an unchanged-input recursive call.

## 2. Short square values and jets without an anchor constraint

First acquire the coefficient residue class that will make each atom a
dyadic square. Sample a monic irreducible $`\bar h_0\in\mathbb F_2[Z]`$
of degree $`d`$ and constant coefficient one. The elementary count and
modular-power tests in
[the carry compiler](incremental-low-height-records.md#2-a-short-initial-polynomial-with-prescribed-anchor-residues)
give mean at most $`d`$ trials and polynomial work. Let $`h_0`$ be its
zero-one lift and form the finite free algebra

$$
\mathcal A=(\mathbb Z/32\mathbb Z)[\beta]/(h_0(\beta)),\qquad
u=(a_0-\beta^2)b^{-1}.
$$

The element $`\beta`$ is a unit because $`h_0(0)=1`$. Compute the
multiplication matrix of $`u`$ and its actual monic characteristic
polynomial $`f_0(T)`$ modulo 32. This uses an integer division-free or
fraction-free characteristic-polynomial algorithm on matrix entries
lifted to $`0,\ldots,31`$, followed by reduction. It never divides by
an even residue. The intermediate characteristic coefficients have
$`O(d\log(d+1))`$ bits.

Modulo two, $`\bar u=a_0+\bar\beta^2`$ generates the full field:
Frobenius and translation by an element of $`\mathbb F_2`$ preserve
its generated field. Thus $`\bar f_0`$ is irreducible. The matrix of
$`1,u,\ldots,u^{d-1}`$ has odd determinant. Invert it modulo 32 to
acquire $`Z_0(T)`$, of degree below $`d`$, with $`Z_0(u)=\beta`$.
Cayley--Hamilton and this power matrix give the explicit isomorphism

$$
(\mathbb Z/32\mathbb Z)[T]/(f_0)\simeq\mathcal A,\qquad
T\longmapsto u,\qquad Z_0(u)^2=a_0-bu.
$$

Lift the lower coefficients of $`f_0`$ to $`0,\ldots,31`$ and its
leading coefficient to one, and homogenize to obtain the initial $`F`$.
Its coefficient norm is at most $`31d+1`$. All these operations are polynomial.
Taking multiplication determinants in $`\mathcal A`$ gives, for every
point in the common cell,

$$
F(P_i)\equiv\mathrm{Nm}(a_i-bu)
 =\mathrm{Nm}(\beta)^2=h_0(0)^2=1\pmod{32}.
$$

No additional parity adjustment is used. Every subsequent correction
will be divisible by 32, preserving this entire polynomial residue
class, not just its reduction modulo two.

At stage $`i`$, acquire a unit square root of $`F(P_i)`$ modulo $`M_i`$.
Only the known factors of $`b,D_{ji}`$ occur. At a prime dividing $`b`$,
monicity gives the root $`a_i^{d/2}`$. At an odd determinant prime not
dividing $`b`$, homogeneity transports the root from an earlier exact
square value. Hensel lifting gives the full exponent in $`M_i`$.
The preserved mod-32 polynomial makes every current point value one
modulo 32; ordinary bit lifting therefore handles the full two-power.
It need not preserve an arbitrary initial choice of square root modulo 32.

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
H_i(P_i)=\frac{s_i^2-F(P_i)}{32bL_{<i}(P_i)},\quad
\deg H_i=d-i-1,\quad F\leftarrow F+32L_{<i}YH_i.
$$

The formula preserves old values, monicity and the full reduction
modulo 32, including the acquired dyadic invariant.
The carry estimate used throughout is
$`\lVert H\rVert_1\le |H(a,b)|/b^e+2eb`$ for degree $`e`$ and primitive
$`0<a\le b`$; it is an explicit digit algorithm, not a lattice oracle.

Next acquire short exact jets with corrections
$`32LL_{<i}YH_i`$, of carry degree $`d-m-i-1`$. The signed derivative
multiplier at $`P_i`$ is

$$
K_i=32b^2\prod_{j\ne i}D_{ji}\prod_{j<i}D_{ji}.
$$

It is coprime to $`s_i`$. Among the least positive derivative residue
modulo $`|K_i|`$ and its next two translates, one is coprime to $`s_i`$:
each of its at most two primes forbids at most one candidate. This
acquires $`0<D_i\le3|K_i|`$ and sets $`F_X(P_i)=D_i`$ exactly.
All earlier jets and all values survive. Since
$`|K_i|\le32b^{4m-2}`$, the guards give
$`s_i^2/b^d\le1`$ and $`D_i/b^{d-1}\le1`$.
The carry estimate bounds each new coefficient bit length by the
previous one plus $`O((d+m)\log V+\log S_{\max}+\log d)`$.
The $`2m`$ updates therefore have polynomial written size. Section 4
compresses their final height in one operation.

## 3. Composite square-root CRT and the square anchor

The point construction makes the following factors pairwise coprime:

$$
C=32Q\lambda^2=2^{10m+5}Q\prod_i g_i^2.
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

At two, $`E\equiv(Q/b)P_i\pmod{32}`$ and $`Q/b\equiv1\pmod8`$
give $`F(E)=1\pmod8`$. Bit lifting supplies a root modulo
$`2^{10m+5}`$; fix one such root. At $`Q`$, the two available roots
are $`\pm r^{d/2}`$. After fixing the dyadic and odd $`g_i^2`$
components, use these two choices in CRT and retain the one for which

$$
\left(\frac{2Q}{a_{\ast}}\right)=1,\qquad
0<a_{\ast}<C.
$$

This succeeds without any unknown character computation. For an odd
unit $`a`$, reciprocity gives
$`(2Q/a)=(-2/a)(a/Q)`$ because $`Q\equiv3\pmod4`$. The first factor
is fixed by the dyadic component; switching the root modulo $`Q`$
negates the second. Integer CRT therefore acquires all certificates

$$
\left(\frac{a_{\ast}}{g_i}\right)=1\quad(0\le i<m),
\qquad \left(\frac{2Q}{a_{\ast}}\right)=1.
$$

Since $`\gcd(N,C)=1`$, sample $`z\equiv a_{\ast}N^{-1}\pmod C`$ by the
blind AP sampler. Then $`Z_{\max}/2<z\le Z_{\max}`$, $`\Omega(z)\le2`$, and
every known prime of $`z`$ exceeds $`C>S_{\max}`$. Gcd-test them against
$`N`$. They avoid $`Q,L(E)`$ and all target support. Put $`W=N^2z^2`$;
then $`W=F(E)\pmod C`$ and $`W\le Q^d`$.
The sampler's bound is uniform over this selected unit class. Since
$`Nz\equiv a_{\ast}\pmod C`$, reciprocity gives the individual signs

$$
\left(\frac{-g_i}{Nz}\right)=\left(\frac{Nz}{g_i}\right)
 =\left(\frac{a_{\ast}}{g_i}\right)=1,
\qquad \left(\frac{2Q}{Nz}\right)
 =\left(\frac{2Q}{a_{\ast}}\right)=1.
$$

Here the first identity uses $`g_i\equiv3\pmod4`$. The second uses
that this Jacobi character depends only on the odd argument modulo
$`8Q`$, which divides $`C`$. All denominator gcds are one; repeated
prime factors of $`N,z,g_i`$ are permitted.

Set $`e=d-2m-1`$. Carry the exact integer
$`(W-F(E))/(32Q\lambda^2)`$ at $`E`$ in degree $`e`$, and add
$`32L^2YH`$. Every point value and jet, monicity and the mod-32 residue
survive. This feasibility carry has polynomial written size; the final
height bound will not depend on its intermediate coefficients.

For the derivative use $`32GL^2YH_1`$, with degree $`d-2m-2`$.
Its exact increment in $`F_X(E)`$ is $`M_EH_1(E)`$, where
$`M_E=32Q^2\lambda^2=QC`$. The moduli $`M_E,N,z`$ are pairwise
coprime, so exact integer CRT acquires $`0<D_E<NzM_E`$ with

$$
D_E\equiv F_X(E)\pmod{M_E},\qquad
D_E\equiv R^{-1}\pmod N,\qquad D_E\equiv1\pmod z.
$$

Carry the signed integer $`H_1(E)=(D_E-F_X(E))/M_E`$. This sets
$`F_X(E)=D_E`$ exactly and acquires its unit gates at $`N,z`$. Moreover,

$$
\frac{D_E}{Q^{d-1}}
\lt\frac{Q^2}{NC^{\sigma-1}}\lt1.
$$

Indeed $`Q^d\ge N^2C^{2\sigma}`$, $`z\le C^\sigma`$,
$`\sigma\ge2`$, $`C\ge32Q`$, and $`Q<N`$. The carry accepts
signed integers and has polynomial written cost. It preserves the
square anchor and every old jet. No derivative or carry coefficient
requires factorization. Finally $`R`$ is an actual unit square modulo
$`N`$, so the acquired derivative also satisfies

$$
\left(\frac{D_E}{Nz}\right)
 =\left(\frac{R^{-1}}{N}\right)\left(\frac{1}{z}\right)=1.
$$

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

Round each coefficient of $`H`$ to a nearest multiple of 32, $`32z_j`$,
with a fixed tie rule, and put $`Z(T)=\sum_jz_jT^j`$. The integer polynomial

$$
f_c=f_*-32PZ=(T^d+R_0)+P(H-32Z)
$$

preserves every exact value and first derivative, monicity, and the
entire reduction modulo 32. Indeed $`\deg H\le d-k-1`$, and $`P`$ has a double zero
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
by $`2`$ and $`d+1`$. Thus, since every coefficient of $`H-32Z`$
has absolute value at most 16,

$$
A:=\lVert f_c\rVert_1
\le1+(m+1)(2d+4+8m/\varepsilon)(2/\varepsilon)^{2m}
       +16(d-k)(2Q)^2(2V)^{2m}.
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
f_+=f_c+32C_+P(1+T^{d-2m-4}).
$$

The pointwise Taylor and tail proof in
[the short-jet note](short-jet-complex-record-source.md#4-an-explicit-positive-correction-on-the-whole-real-line)
already proves positivity with multiplier two; the larger nonnegative
correction displayed here makes $`f_+`$ positive as well. Its degree is
$`d-2`$, and it has double zeros at every node. All values, jets, monicity and
the full mod-32 polynomial survive, including binary irreducibility. With $`H_+=\lVert f_+\rVert_1`$,
$`H_+\le A+64C_+(2Q)^2(2V)^{2m}`$.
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

The integral divided difference

$$
W_0(T)=\frac{N^2z^2-Q^df_+(T)}{r-QT}
$$

satisfies $`(r-Q\alpha)W_0(\alpha)=N^2z^2`$ and
$`W_0(g)=F_X(E)=D_E=R^{-1}\pmod N`$. It has an even principal ideal,
$`(W_0)=((Nz)J^{-1})^2`$, and polynomial written height, for example
$`\lVert W_0\rVert_1\le dH_+Q^{d-1}`$. Its norm is not a short callback operand.

The preserved finite algebra proves individual dyadic squarehood, not
only that of ratios. In the final written order $`\mathcal O=\mathbb Z[\alpha]`$,

$$
\xi_i\equiv Z_0(\alpha)^2\pmod{32\mathcal O}
\qquad(0\le i<m).
$$

The residue of $`Z_0(\alpha)`$ corresponds to the nonzero element
$`\bar\beta`$, so it is a unit at every dyadic place. Dividing by its
square leaves an element of $`1+32\mathcal O_{K,2}`$, hence an actual
local square by $`v(32)>2v(2)`$. For the anchor, the exact identity
$`r-Q\alpha=(Q/b)\xi_0+G_0/b`$, together with $`32\mid G_0`$ and
$`Q/b\equiv1\pmod8`$, gives the same conclusion. A finite scan acquires
$`c^2=Q/b\pmod{32}`$, and $`cZ_0(\alpha)`$ is its unit square root
modulo 32. Consequently $`W_0=(Nz)^2/(r-Q\alpha)`$ is also a local
square at every dyadic place. An explicit finite certificate is
$`(Nz)(cZ_0)^{-1}`$ in the same mod-32 algebra.

All these atoms have even valuations at finite primes by their actual
ideal-square certificates, so at odd primes their quadratic extensions
are unramified. There are no real places. Thus all $`m+1`$ squareclasses
$`\xi_0,\ldots,\xi_{m-1},W_0`$ lie in the everywhere-unramified Kummer
group. The ordinary
[Hilbert class-field and Artin correspondence, Milne, Theorem 0.4
and Chapter V, Section 3](https://www.jmilne.org/math/CourseNotes/CFT.pdf)
identifies this group with $`\mathrm{Hom}(\mathrm{Cl}(\mathcal O_K),\lbrace\pm1\rbrace)`$.
Its dimension is the two-class rank
$`\dim_{\mathbb F_2}\mathrm{Cl}(\mathcal O_K)[2]`$. There is no additional
Dirichlet-unit-rank term: units meeting these same local conditions
already belong to this group. This does not bound the actual two-class
rank by $`m`$ or supply an original-coordinate relation.

The root signs also control the characters of these individual atoms
at the anchor class. Pull these class characters back to
$`\mathrm{Pic}(\mathcal O)`$ by extension of invertible ideals. At every
$`p\mid Nz`$, the simple anchor root splits off a $`\mathbb Z_p`$ branch
of the local order. The ideal $`J`$ has exponent $`v_p(Nz)`$ on this
degree-one branch and is a unit on the others. Possible index
divisibility on other branches does not alter the calculation.
The helper residue on that branch is $`-G_i/Q=-32g_i/Q`$, and the
residue of $`W_0`$ is $`D_E`$. Therefore

$$
\chi_{\xi_i}(J)=\left(\frac{-32Qg_i}{Nz}\right)
 =\left(\frac{2Q}{Nz}\right)\left(\frac{-g_i}{Nz}\right)=1,
\qquad
\chi_{W_0}(J)=\left(\frac{D_E}{Nz}\right)=1.
$$

These identities include repeated prime factors of $`Nz`$ through
the ordinary Jacobi exponents. They are acquired without factoring
$`N`$. The sign control covers the supplied characters and their
products; they need not exhaust all quadratic class characters.
It does not assert membership of $`[J]`$ in twice the full Picard
group or construct a class half. No class group or maximal order is
computed, and this local and class-field argument is an ordinary
proof, separate from the two finite Lean identities below.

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
